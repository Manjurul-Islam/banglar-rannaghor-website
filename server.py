"""Loopback-only Banglar Rannaghor server. BR_DB overrides the private SQLite path.
Behind a trusted HTTPS reverse proxy, set BR_ORIGIN to its exact public origin.
"""
import argparse
from collections import Counter
from contextlib import closing
import hashlib
import hmac
from http.cookies import SimpleCookie, CookieError
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mimetypes
import os
from pathlib import Path
import re
import secrets
import sqlite3
import threading
import time
from urllib.parse import unquote, urlsplit, quote

ROOT = Path(__file__).resolve().parent
TTL = 7 * 86400
COOKIE = 'br_session'
ROUNDS = 600000
ROUTES = {'signup','login','logout','session','password','saved','recover','membership','contact'}
PAGES = {'about','account','bangladeshi-kitchen','fridge','kitchen-guides','login','membership','post','recipes','recover','saved','signup','contact','privacy','terms'}
PLANS = {'bondhu','poribar'}
TOPICS = {'recipe','membership','account','other'}


class Problem(Exception):
    def __init__(self, status, message):
        self.status, self.message = status, message


def digest(text):
    return hashlib.sha256(text.encode()).digest()


def derive(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, ROUNDS)


def password_ok(text):
    if not 10 <= len(text) <= 128:
        raise Problem(400, 'Use a password of 10 to 128 characters.')


def email_key(text):
    key = text.strip().lower()
    if len(key) > 254 or not re.fullmatch(r"[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)+", key):
        raise Problem(400, 'Enter a valid email address.')
    return key


class Site(ThreadingHTTPServer):
    def __init__(self, port, dbfile):
        self.dbfile = dbfile.expanduser().resolve()
        if self.dbfile == ROOT or ROOT in self.dbfile.parents:
            raise ValueError('BR_DB must be outside the site directory')
        self.dbfile.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        fd = os.open(self.dbfile, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
        try:
            os.fchmod(fd, 0o600)
        finally:
            os.close(fd)
        with closing(self.connect()) as db:
            db.executescript('''
                CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL, salt BLOB NOT NULL, verifier BLOB NOT NULL, recovery BLOB NOT NULL);
                CREATE TABLE IF NOT EXISTS sessions(token BLOB PRIMARY KEY, uid INTEGER NOT NULL REFERENCES users(id), expires INTEGER NOT NULL);
                CREATE INDEX IF NOT EXISTS session_owner ON sessions(uid);
                CREATE TABLE IF NOT EXISTS saved(uid INTEGER NOT NULL REFERENCES users(id), recipe TEXT NOT NULL, PRIMARY KEY(uid, recipe));
                CREATE TABLE IF NOT EXISTS memberships(uid INTEGER PRIMARY KEY REFERENCES users(id), plan TEXT NOT NULL, status TEXT NOT NULL, created INTEGER NOT NULL);
                CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY, created INTEGER NOT NULL, name TEXT NOT NULL, email TEXT NOT NULL, topic TEXT NOT NULL, body TEXT NOT NULL);
            ''')
        recipes = (ROOT / 'recipes.js').read_text(encoding='utf-8').splitlines()[0].strip().removeprefix('window.BR_RECIPES = ').removesuffix(';')
        self.ids = {r['id'] for r in json.loads(recipes)}
        archive = ROOT / 'archive-data.js'
        if archive.is_file():
            self.ids.update(r['id'] for r in json.loads(archive.read_text(encoding='utf-8').split('=', 1)[1].strip().removesuffix(';')))
        self.lock = threading.Lock()
        self.buckets = Counter()
        self.reset = 0
        super().__init__(('127.0.0.1', port), Handler)
        self.local_origin = f'http://127.0.0.1:{self.server_port}'
        public = os.getenv('BR_ORIGIN')
        if public and not re.fullmatch(r'https://[a-zA-Z0-9.-]+(?::[0-9]+)?', public):
            raise ValueError('BR_ORIGIN must be an HTTPS origin, without a trailing slash')
        self.secure = bool(public)
        self.origins = {public} if public else {self.local_origin, f'http://localhost:{self.server_port}'}

    def connect(self):
        db = sqlite3.connect(self.dbfile, timeout=5)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        return db

    def limit(self, ip, group, maximum):
        with self.lock:
            now = time.monotonic()
            if now >= self.reset:
                self.buckets.clear()
                self.reset = now + 60
            self.buckets[ip,group] += 1
            if self.buckets[ip,group] > maximum:
                raise Problem(429, 'Too many requests. Try again in a minute.')


class Handler(BaseHTTPRequestHandler):
    timeout = 10
    server_version = 'BanglarRannaghor'
    sys_version = ''

    def log_request(self, *args):
        pass  # Never log query strings or account data.

    def send_body(self, status, body, media, headers=()):
        self.send_response(status)
        self.send_header('Content-Type', media)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        for k, v in headers:
            self.send_header(k,v)
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)

    def reply(self, status, obj, cookie=None):
        headers = [('Cache-Control','no-store')]
        if cookie is not None:
            headers.append(('Set-Cookie', f'{COOKIE}={cookie}; Path=/; HttpOnly; SameSite=Strict; Max-Age={TTL if cookie else 0}' + ('; Secure' if self.server.secure else '')))
        self.send_body(status, json.dumps(obj).encode(), 'application/json; charset=utf-8', headers)

    def token(self):
        try:
            morsel = SimpleCookie(self.headers.get('Cookie', '')).get(COOKIE)
            if morsel and re.fullmatch('[A-Za-z0-9_-]{43}', morsel.value):
                return digest(morsel.value)
        except CookieError:
            pass
        return b''

    def payload(self):
        if self.headers.get_all('Origin') not in ([x] for x in self.server.origins):
            raise Problem(403, 'This request must come from this site.')
        if self.headers.get_content_type() != 'application/json':
            raise Problem(415, 'Send application/json.')
        lengths = self.headers.get_all('Content-Length') or []
        if self.headers.get('Transfer-Encoding') or len(lengths) != 1 or not re.fullmatch(r'\d{1,8}', lengths[0]):
            raise Problem(400, 'Invalid request length.')
        size = int(lengths[0])
        if size > 8192:
            raise Problem(413, 'Request too large.')
        try:
            data = json.loads(self.rfile.read(size).decode())
            if not isinstance(data,dict) or any(type(v) not in (str,bool) for v in data.values()):
                raise ValueError
            for v in data.values():
                if isinstance(v,str):
                    v.encode('utf-8')
        except (ValueError,RecursionError):
            raise Problem(400, 'Send a valid JSON object.')
        return data

    def api(self, route):
        try:
            if self.headers.get_all('Host') not in ([urlsplit(x).netloc] for x in self.server.origins):
                raise Problem(403, 'Unrecognized host.')
            if route not in ROUTES:
                raise Problem(404, 'Unknown endpoint.')
            read = self.command == 'GET'
            if not (read and route in ('session','saved','membership') or self.command == 'POST' and route != 'session'):
                raise Problem(405, 'Method not allowed.')
            data = {} if read else self.payload()
            if not read:
                self.server.limit(self.client_address[0], route, {'saved':120,'contact':5}.get(route, 12))
            with closing(self.server.connect()) as db, db:
                if not read:
                    db.execute('BEGIN IMMEDIATE')  # Serialize credential checks, rotation and session issuance.
                status, result, token = self.dispatch(db, route, data, read)
            self.reply(status, result, token)
        except Problem as e:
            self.reply(e.status, {'error':e.message})
        except sqlite3.Error:
            self.reply(503, {'error':'Account storage is temporarily unavailable.'})

    def dispatch(self, db, route, d, read):
        fields = {'signup':('name','email','password'), 'login':('email','password'), 'recover':('email','code','newPassword'),
                  'password':('currentPassword','newPassword'), 'saved':('id','saved') if not read else (),
                  'membership':('plan',) if not read else (), 'contact':('name','email','topic','message')}.get(route, ())
        if set(d) != set(fields) or any(type(d[k]) is not (bool if k == 'saved' else str) for k in fields):
            raise Problem(400, 'Invalid request fields.')
        token = self.token()
        now = int(time.time())
        user = db.execute('SELECT u.* FROM users u JOIN sessions s ON u.id=s.uid WHERE s.token=? AND s.expires>?',(token,now)).fetchone()
        if route == 'contact':
            name, body, topic = d['name'].strip(), d['message'].strip(), d['topic']
            if not 1 <= len(name) <= 80 or not name.isprintable():
                raise Problem(400, 'Enter your name (up to 80 characters).')
            if topic not in TOPICS:
                raise Problem(400, 'Choose a topic.')
            if not 10 <= len(body) <= 3000:
                raise Problem(400, 'Write a message of 10 to 3000 characters.')
            db.execute('INSERT INTO messages(created,name,email,topic,body) VALUES(?,?,?,?,?)',(now,name,email_key(d['email']),topic,body))
            return 201, {'ok':True}, None
        if route == 'session':
            return 200, {'user':self.public(user)}, None
        if route == 'logout':
            db.execute('DELETE FROM sessions WHERE token=?',(token,))
            return 200, {'user':None}, ''
        if route in ('saved','password','membership') and not user:
            raise Problem(401, 'Log in first.')
        if route == 'membership':
            if not read:
                if d['plan'] == 'none':
                    db.execute('DELETE FROM memberships WHERE uid=?',(user['id'],))
                elif d['plan'] in PLANS:
                    db.execute('INSERT INTO memberships(uid,plan,status,created) VALUES(?,?,?,?) ON CONFLICT(uid) DO UPDATE SET plan=excluded.plan',
                               (user['id'],d['plan'],'reserved',now))
                else:
                    raise Problem(400, 'Unknown plan.')
            row = db.execute('SELECT plan,status,created FROM memberships WHERE uid=?',(user['id'],)).fetchone()
            return 200, {'membership':dict(row) if row else None}, None
        if route == 'saved':
            if not read:
                key = d['id']
                if key not in self.server.ids:
                    raise Problem(400, 'Unknown recipe.')
                query = 'INSERT OR IGNORE INTO saved(uid,recipe) VALUES(?,?)' if d['saved'] else 'DELETE FROM saved WHERE uid=? AND recipe=?'
                db.execute(query,(user['id'],key))
            ids = [r[0] for r in db.execute('SELECT recipe FROM saved WHERE uid=? ORDER BY recipe',(user['id'],))]
            return 200, {'ids':ids}, None
        if 'email' in d:
            email = email_key(d['email'])
            user = db.execute('SELECT * FROM users WHERE email=?',(email,)).fetchone()
        code = None
        if route == 'signup':
            name = d['name'].strip()
            if not 1 <= len(name) <= 80 or not name.isprintable():
                raise Problem(400, 'Enter a name of 1 to 80 characters.')
            password_ok(d['password'])
            if user:
                raise Problem(409, 'Unable to create an account with this email.')
            salt, code = secrets.token_bytes(16), secrets.token_urlsafe(24)
            db.execute('INSERT INTO users(email,name,salt,verifier,recovery) VALUES(?,?,?,?,?)',
                       (email,name,salt,derive(d['password'],salt),digest(code)))
            user = db.execute('SELECT * FROM users WHERE email=?',(email,)).fetchone()
        elif route in ('login','password'):
            supplied = d['password' if route == 'login' else 'currentPassword']
            candidate = derive(supplied,user['salt'] if user else bytes(16))
            if not hmac.compare_digest(candidate,user['verifier'] if user else bytes(32)) or not user:
                raise Problem(401, 'Incorrect email or password.' if route == 'login' else 'Incorrect current password.')
        elif route == 'recover':
            if not hmac.compare_digest(digest(d['code']),user['recovery'] if user else bytes(32)) or not user:
                raise Problem(401, 'Incorrect email or recovery code.')
        if route in ('password','recover'):
            password_ok(d['newPassword'])
            salt = secrets.token_bytes(16)
            db.execute('UPDATE users SET salt=?, verifier=? WHERE id=?',(salt,derive(d['newPassword'],salt),user['id']))
            db.execute('DELETE FROM sessions WHERE uid=?',(user['id'],))
            if route == 'recover':
                code = secrets.token_urlsafe(24)
                db.execute('UPDATE users SET recovery=? WHERE id=?',(digest(code),user['id']))
                return 200, {'recoveryCode':code}, None
        fresh = secrets.token_urlsafe(32)
        db.execute('DELETE FROM sessions WHERE expires<=? OR token=?',(now,token))
        db.execute('INSERT INTO sessions(token,uid,expires) VALUES(?,?,?)',(digest(fresh),user['id'],now+TTL))
        result = {'user':self.public(user)}
        if code:
            result['recoveryCode'] = code
        return (201 if route == 'signup' else 200), result, fresh

    @staticmethod
    def public(user):
        return {k:user[k] for k in ('id','name','email')} if user else None

    def handle_route(self):
        raw = self.path.partition('?')[0]
        if raw.startswith('/api/') or raw == '/api':
            return self.api(raw[5:])
        if self.command not in ('GET','HEAD'):
            return self.reply(405, {'error':'Method not allowed.'})
        path = unquote(raw).strip('/')
        parts = path.split('/') if path else []
        safe = all(re.fullmatch(r'[A-Za-z0-9_\u0980-\u09ff-][A-Za-z0-9._\u0980-\u09ff-]*',p) for p in parts)
        file = ROOT.joinpath(*parts)
        if safe and (not parts or parts[0] in PAGES or parts[0] == 'assets' or len(parts)==1):
            if file.is_dir() and (not parts or parts[0] in PAGES):
                if not raw.endswith('/'):
                    query = self.path.partition('?')[2]
                    return self.send_body(301,b'', 'text/plain', [('Location','/'+quote(path)+'/'+('?' + query if query else ''))])
                file = file/'index.html'
            allowed = (file.name in ('index.html','404.html','favicon.ico','site.webmanifest') or len(parts)==1 and file.suffix in ('.css','.js') or
                       parts and parts[0]=='assets' and file.suffix in ('.txt','.webp','.woff2','.svg','.png','.jpg','.ico'))
            if allowed and file.resolve() == file and file.is_file():
                return self.send_body(200, file.read_bytes(), mimetypes.guess_type(file.name)[0] or 'application/octet-stream')
        self.send_body(404, (ROOT/'404.html').read_bytes(), 'text/html; charset=utf-8')

    do_GET = do_HEAD = do_POST = do_PUT = do_DELETE = do_PATCH = do_OPTIONS = handle_route


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8891)
    args = parser.parse_args()
    os.umask(0o077)
    default = Path.home()/'.local/share/banglar-rannaghor/accounts.sqlite3'
    with Site(args.port, Path(os.getenv('BR_DB') or default)) as site:
        print(site.local_origin, flush=True)
        site.serve_forever()
