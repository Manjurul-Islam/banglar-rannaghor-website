# coding: utf-8
"""Download every remote recipe photo once into assets/recipes/ so the site has no runtime image host.
Resumable: existing files are skipped. Writes tools/image-map.json {remote_url: local_path}."""
import hashlib, json, time, concurrent.futures as cf, urllib.request as u, re
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageOps

P = Path(__file__).resolve().parents[1]
OUT = P / 'assets' / 'recipes'; OUT.mkdir(parents=True, exist_ok=True)
MAP = P / 'tools' / 'image-map.json'
rows = json.loads((P / 'tools' / 'archive-content.json').read_text(encoding='utf8'))
urls = sorted({r['r']['img'] for r in rows.values() if r.get('status') == 'local' and r['r'].get('img', '').startswith('https://')})
done = json.loads(MAP.read_text()) if MAP.exists() else {}


def fetch(url):
    if url in done and (P / done[url].lstrip('/')).exists():
        return url, done[url]
    name = hashlib.sha1(url.encode()).hexdigest()[:16] + '.webp'
    path = OUT / name
    if not path.exists():
        base = re.match(r'https://static\.wixstatic\.com/media/[^/]+', url)
        src = (base[0] + '/v1/fill/w_900,h_900,al_c,q_85/img.jpg') if base else url
        for attempt in range(3):
            try:
                data = u.urlopen(u.Request(src, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read()
                im = ImageOps.exif_transpose(Image.open(BytesIO(data))).convert('RGB'); im.thumbnail((760, 760))
                im.save(path, 'WEBP', quality=80, method=5); break
            except Exception as e:
                if attempt == 2: return url, None
                time.sleep(2 * (attempt + 1))
    return url, '/assets/recipes/' + name


with cf.ThreadPoolExecutor(4) as pool:
    for i, (url, local) in enumerate(pool.map(fetch, urls), 1):
        if local: done[url] = local
        if i % 50 == 0:
            MAP.write_text(json.dumps(done, indent=0)); print(i, '/', len(urls), flush=True)
MAP.write_text(json.dumps(done, indent=0))
missing = [x for x in urls if x not in done]
print('localized', len(done), 'of', len(urls), 'missing', len(missing))
