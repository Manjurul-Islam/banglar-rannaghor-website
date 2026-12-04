"""Exercise the real HTTP server, never the live port or account database."""
import http.client
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
ACCOUNT = dict(name='রিমা', email='RIMA@example.test', password='sample password one')


class AuthTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / 'server.py').is_file(), 'Local accounts server is missing')
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / 'accounts.sqlite3'
        env = dict(os.environ, BR_DB=str(self.db), BR_ORIGIN='')
        proc = subprocess.Popen([sys.executable, '-B', str(ROOT / 'server.py'), '--port', '0'],
                                env=env, stdout=subprocess.PIPE, text=True)
        self.addCleanup(proc.stdout.close)
        self.addCleanup(proc.wait)
        self.addCleanup(proc.terminate)
        self.origin = proc.stdout.readline().strip()
        self.port = int(self.origin.rsplit(':', 1)[1])

    def request(self, path, data=None, cookie='', **extra):
        conn = http.client.HTTPConnection('127.0.0.1', self.port, timeout=5)
        headers = {'Origin': self.origin, 'Content-Type': 'application/json', 'Cookie': cookie, **extra}
        try:
            conn.request('GET' if data is None else 'POST', path,
                         None if data is None else json.dumps(data), headers)
            res = conn.getresponse()
            body = res.read()
            if path.startswith('/api/'):
                body = json.loads(body)
                self.assertEqual(res.getheader('Cache-Control'), 'no-store')
                if res.status >= 400:
                    self.assertIsInstance(body['error'], str)
            return res.status, body, res.getheader('Set-Cookie', '')
        finally:
            conn.close()

    def test_anonymous(self):
        self.assertEqual(self.request('/api/session')[:2], (200, {'user': None}))

    def test_membership_and_contact(self):
        self.assertEqual(self.request('/api/membership')[0], 401)
        cookie = self.request('/api/signup', ACCOUNT)[2].split(';')[0]
        self.assertEqual(self.request('/api/membership', cookie=cookie)[1], {'membership': None})
        status, body, _ = self.request('/api/membership', {'plan': 'poribar'}, cookie=cookie)
        self.assertEqual((status, body['membership']['plan'], body['membership']['status']), (200, 'poribar', 'reserved'))
        self.assertEqual(self.request('/api/membership', {'plan': 'gold'}, cookie=cookie)[0], 400)
        self.assertEqual(self.request('/api/membership', {'plan': 'none'}, cookie=cookie)[1], {'membership': None})
        msg = dict(name='Rima', email='rima@example.test', topic='recipe', message='How long should mishti doi set?')
        self.assertEqual(self.request('/api/contact', msg)[0], 201)
        self.assertEqual(self.request('/api/contact', dict(msg, message='short'))[0], 400)
        self.assertEqual(self.request('/api/contact', dict(msg, topic='spam'))[0], 400)
        with sqlite3.connect(self.db) as db:
            self.assertEqual(db.execute('SELECT count(*) FROM messages').fetchone()[0], 1)

    def test_account_lifecycle(self):
        status, body, header = self.request('/api/signup', ACCOUNT)
        self.assertEqual(status, 201)
        user = body['user']
        self.assertEqual(user, dict(id=user['id'], name=ACCOUNT['name'], email='rima@example.test'))
        self.assertIn('HttpOnly', header)
        self.assertIn('SameSite=Strict', header)
        first = header.split(';')[0]
        self.assertEqual(self.request('/api/session', cookie=first)[1], {'user':user})
        self.assertEqual(self.request('/api/signup', ACCOUNT)[0], 409)
        login = {k: ACCOUNT[k] for k in ('email', 'password')}
        status, _, header = self.request('/api/login', login)
        self.assertEqual(status, 200)
        second = header.split(';')[0]
        self.assertNotEqual(first, second)
        change = dict(currentPassword=login['password'], newPassword='another password example')
        self.assertEqual(self.request('/api/password', change)[0], 401)
        self.assertEqual(self.request('/api/password', dict(change, currentPassword='wrong'), first)[0], 401)
        status, _, header = self.request('/api/password', change, first)
        self.assertEqual(status, 200)
        third = header.split(';')[0]
        for old in [first, second]:
            self.assertIsNone(self.request('/api/session', cookie=old)[1]['user'])
        self.assertEqual(self.request('/api/session', cookie=third)[1]['user'], user)
        self.assertEqual(self.request('/api/login', login)[0], 401)
        self.assertEqual(self.request('/api/login', dict(login, password=change['newPassword']))[0], 200)
        self.assertEqual(self.request('/api/logout', {}, third)[0], 200)
        self.assertIsNone(self.request('/api/session', cookie=third)[1]['user'])
        self.assertEqual(self.db.stat().st_mode & 0o777, 0o600)
        with sqlite3.connect(self.db) as db:
            dump = '\n'.join(db.iterdump())
        for secret in (change['newPassword'], login['password'], first.partition('=')[2]):
            self.assertNotIn(secret, dump)

    def test_saved_and_recovery(self):
        self.assertEqual(self.request('/api/saved')[0], 401)
        _, signup, header = self.request('/api/signup', ACCOUNT)
        cookie = header.split(';')[0]
        item = {'id':'akhni', 'saved':True}
        self.assertEqual(self.request('/api/saved', item)[0], 401)
        self.assertEqual(self.request('/api/saved', dict(item, id='unknown'), cookie)[0], 400)
        for _ in range(2):
            self.assertEqual(self.request('/api/saved', item, cookie)[:2], (200, {'ids':['akhni']}))
        _, _, other = self.request('/api/signup', dict(ACCOUNT, email='other@example.test'))
        self.assertEqual(self.request('/api/saved', cookie=other.split(';')[0])[1], {'ids':[]})
        recovery = dict(email=ACCOUNT['email'], code=signup['recoveryCode'], newPassword='a replacement password')
        self.assertEqual(self.request('/api/recover', dict(recovery, code='invalid'))[0], 401)
        status, result, _ = self.request('/api/recover', recovery)
        self.assertEqual(status, 200)
        self.assertNotEqual(result['recoveryCode'], recovery['code'])
        self.assertEqual(self.request('/api/recover', recovery)[0], 401)
        self.assertIsNone(self.request('/api/session', cookie=cookie)[1]['user'])
        _, body, header = self.request('/api/login', dict(email=ACCOUNT['email'], password=recovery['newPassword']))
        self.assertNotIn('recoveryCode', body)
        cookie = header.split(';')[0]
        self.assertEqual(self.request('/api/saved', cookie=cookie)[1], {'ids':['akhni']})
        self.assertEqual(self.request('/api/saved', dict(item, saved=False), cookie)[1], {'ids':[]})

    def test_advertised_minimum_and_storage(self):
        password = 'a!1234567Z'
        tokens, codes = [], []
        for email in ('one@example.test', 'two@example.test'):
            status, result, header = self.request('/api/signup', dict(ACCOUNT, email=email, password=password))
            self.assertEqual(status, 201)
            tokens.append(header.split(';')[0].partition('=')[2])
            codes.append(result['recoveryCode'])
        with sqlite3.connect(self.db) as db:
            salts = db.execute('SELECT salt,verifier FROM users').fetchall()
            self.assertNotEqual(salts[0][0], salts[1][0])
            self.assertNotEqual(salts[0][1], salts[1][1])
            dump = '\n'.join(db.iterdump())
            for secret in [password, *tokens, *codes]:
                self.assertNotIn(secret, dump)
            db.execute('UPDATE sessions SET expires=0')
        self.assertIsNone(self.request('/api/session', cookie='br_session='+tokens[0])[1]['user'])

    def test_archive_saved(self):
        _, _, header = self.request('/api/signup', ACCOUNT)
        slug = '1-pot-healthy-delicious-oats-khichuri-khichdi-recipe'
        self.assertEqual(self.request('/api/saved', dict(id=slug, saved=True), header.split(';')[0])[:2],
                         (200, {'ids':[slug]}))

    def test_request_checks(self):
        for changes, expected in [({'Origin':'https://elsewhere.test'},403), ({'Origin':''},403),
                                 ({'Content-Type':'text/plain'},415)]:
            self.assertEqual(self.request('/api/signup', ACCOUNT, **changes)[0], expected)
        for field, bad in [('email','invalid'), ('password','short'), ('name','   ')]:
            self.assertEqual(self.request('/api/signup', dict(ACCOUNT, **{field:bad}))[0], 400)
        self.assertEqual(self.request('/api/missing')[0], 404)

    def test_throttle(self):
        login = dict(email=ACCOUNT['email'], password=ACCOUNT['password'])
        for _ in range(15):
            status = self.request('/api/login', login)[0]
            if status == 429:
                break
            self.assertEqual(status, 401)
        self.assertEqual(status, 429)

    def test_static(self):
        self.assertEqual(self.request('/')[1], (ROOT/'index.html').read_bytes())
        for file in ROOT.glob('*'):
            if file.suffix in ('.css','.js'):
                self.assertEqual(self.request('/'+file.name)[:2], (200,file.read_bytes()))
        for path in ('/account/', '/recover/'):
            page = ROOT/path.strip('/')/'index.html'
            if page.exists():
                self.assertEqual(self.request(path)[:2], (200,page.read_bytes()))
        for path in ('/page-not-found', '/server.py', '/tools/auth_tests.py'):
            self.assertEqual(self.request(path)[:2], (404, (ROOT/'404.html').read_bytes()))


if __name__ == '__main__':
    unittest.main()
