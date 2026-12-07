# coding: utf-8
"""Check every built page over HTTP: internal links/assets resolve, anchors exist, no old-site references."""
import argparse, concurrent.futures, re, urllib.request, urllib.error
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote

P = Path(__file__).resolve().parents[1]
# Official outbound share composers and this deployment's canonical recipe URLs.
ALLOWED_HOSTS = {'www.youtube.com', 'www.instagram.com', 'www.w3.org', 'www.facebook.com', 'wa.me', 'pinterest.com', 'banglar-rannaghor.vercel.app'}
API = {'/api/login', '/api/logout', '/api/password', '/api/recover', '/api/signup'}


class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.urls = set(); self.ids = set(); self.frags = set(); self.ext = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d: self.ids.add(d['id'])
        for k in ('src', 'href', 'action'):
            v = d.get(k) or ''
            if v.startswith('/') and not v.startswith('//'): self.urls.add(v.split('#')[0].split('?')[0])
            elif v.startswith('#') and len(v) > 1 and tag == 'a': self.frags.add(v[1:])
            elif v.startswith('http'): self.ext.add(re.sub(r'^https?://([^/]+).*', r'\1', v))


def validate(base):
    pages = [f for f in P.rglob('*.html') if not {'tools', 'review'} & set(f.relative_to(P).parts)]
    urls, errors = set(), []
    for f in pages:
        t = Links(); t.feed(f.read_text(encoding='utf8')); urls |= t.urls
        if t.frags - t.ids: errors.append((str(f.relative_to(P)), f'missing anchors {t.frags - t.ids}'))
        if t.ext - ALLOWED_HOSTS: errors.append((str(f.relative_to(P)), f'external hosts {t.ext - ALLOWED_HOSTS}'))
        rel = '/' + str(f.relative_to(P)); urls.add(rel[:-10] if rel.endswith('/index.html') else rel)

    def fetch(path):
        try:
            with urllib.request.urlopen(urllib.request.Request(base + quote(path, safe='/%'), method='HEAD'), timeout=12) as r: return path, r.status
        except urllib.error.HTTPError as e: return path, e.code
        except Exception as e: return path, str(e)

    results = list(concurrent.futures.ThreadPoolExecutor(6).map(fetch, sorted(urls)))
    errors += [(p, s) for p, s in results if s != 200 and not (p == '/404.html' and s == 404) and not (p in API and s == 405)]
    print(f'{len(pages)} pages; {len(results)} internal paths; {len(errors)} problems'); print(*errors[:30], sep='\n')
    return not errors


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--base', default='http://127.0.0.1:8891')
    raise SystemExit(0 if validate(ap.parse_args().base) else 1)
