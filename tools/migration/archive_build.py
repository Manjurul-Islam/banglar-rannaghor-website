"""Offline build interface: archive_records() yields (r,d) for complete local cards.
Run directly to refresh missing archive entries, never during a site build. The
normalized cache contains successful and terminal negative results. Delete an
entry to explicitly recheck. No image downloads or alternate access paths.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from collections import Counter
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import gzip
from html import unescape
import json
from pathlib import Path
import re
import threading
import time
from urllib import error, request, robotparser
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / 'tools/archive-content.json'
META = ROOT / 'archive-data.js'
BASE = 'https://www.banglarrannaghor.com'
UA = 'BRArchiveImporter/1.0'


def cached():
    return json.loads(CACHE.read_text()) if CACHE.exists() else {}


def archive_records():
    for slug, row in sorted(cached().items()):
        if row['status'] == 'local':
            assert row['r']['id'] == slug
            yield row['r'], row['d']


def save(rows):
    meta = [dict(slug=k, **{f: row['r'][f] for f in ('title','cat','img','id')})
            for k,row in sorted(rows.items()) if row['status']=='local']
    for path, data, prefix, suffix in [(CACHE, rows, '', '\n'), (META, meta, 'window.BR_ARCHIVE_LOCAL=', ';\n')]:
        tmp = path.with_suffix('.tmp')
        tmp.write_text(prefix+json.dumps(data, ensure_ascii=False,sort_keys=True,separators=(',',':'))+suffix,encoding='utf8')
        tmp.replace(path)


def text(x):
    return ' '.join(unescape(re.sub(r'<[^>]+>', ' ', x)).split()) if isinstance(x,str) else ''


def nodes(x):
    if isinstance(x, list):
        for i in x: yield from nodes(i)
    elif isinstance(x, dict):
        yield x
        yield from nodes(x.get('@graph'))


def kind(x,t):
    types=x.get('@type',[])
    return t in (types if isinstance(types,list) else [types])


def method(x):
    if isinstance(x,list):
        return [v for item in x for v in method(item)]
    if isinstance(x,dict): return method(x.get('itemListElement',x.get('text')))
    return [text(x)] if text(x) else []


def namekey(x): return ' '.join(re.findall(r'\w+',text(x).casefold()))


def extract(html, item):
    objects=[]
    for script in re.findall(r'''<script\b[^>]*\btype\s*=\s*["']application/ld\+json["'][^>]*>(.*?)</script\s*>''',html,re.I|re.S):
        try: objects.extend(nodes(json.loads(script)))
        except ValueError: continue
    recipes=[o for o in objects if kind(o,'Recipe')]
    def skip(reason): return {'status':'external','reason':reason}
    if len(recipes)!=1: return skip('no unique Recipe')
    recipe=recipes[0]; title=text(recipe.get('name')); slug=item['slug']
    urls=[o.get('url') for o in objects if kind(o,'BlogPosting') or kind(o,'Recipe')]
    if any(isinstance(u,str) and unquote(u.rstrip('/'))!=item['url'] for u in urls if u): return skip('source identity mismatch')
    ing=recipe.get('recipeIngredient'); steps=method(recipe.get('recipeInstructions'))
    if not steps and title:
        matches=[o for o in objects if kind(o,'HowTo') and namekey(o.get('name'))==namekey(title)]
        if len(matches)==1: steps=method(matches[0].get('step'))
    if not title or not isinstance(ing,list) or not ing or any(not text(i) for i in ing): return skip('missing structured ingredients')
    if not steps or (len(steps)==1 and re.search(r'\b(video|youtube|link below|see below)\b',steps[0],re.I)): return skip('missing structured method')
    img=recipe.get('image'); img=img[0] if isinstance(img,list) and img else img
    img=img.get('url') if isinstance(img,dict) else img
    if not isinstance(img,str) or urlsplit(img).hostname not in ('static.wixstatic.com','www.banglarrannaghor.com') or not img.startswith('https://'): img=''
    y=recipe.get('recipeYield',''); cat=recipe.get('recipeCategory','')
    r=dict(title=title,bn='',cat=text(cat[0] if isinstance(cat,list) and cat else cat),id=slug,url=item['url'],img=img,time=text(recipe.get('totalTime')))
    d=dict(ingredients=[text(i) for i in ing],steps=steps,description=text(recipe.get('description')),**{'yield':[text(v) for v in y] if isinstance(y,list) else text(y)})
    return {'status':'local','r':r,'d':d}


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None


def fetch(url,limit):
    req=request.Request(url,headers={'User-Agent':UA,'Accept-Encoding':'gzip'})
    with request.build_opener(NoRedirect).open(req,timeout=12) as resp:
        stream=gzip.GzipFile(fileobj=resp) if resp.headers.get('Content-Encoding')=='gzip' else resp
        body=stream.read(limit+1)
        if len(body)>limit: raise ValueError('document too large')
        return body.decode('utf8','replace')


def run(seconds):
    rows=cached(); save(rows)
    source=json.loads((ROOT/'content.js').read_text().split('=',1)[1].strip().rstrip(';'))['archive']
    todo=iter(i for i in source if i['slug'] not in rows)
    if len(rows)==len(source): return
    robots=robotparser.RobotFileParser(); rules=fetch(BASE+'/robots.txt',512000)
    if not re.search(r'^User-agent:',rules,re.I|re.M): raise RuntimeError('unrecognized robots.txt; stopping')
    robots.parse(rules.splitlines()); interval=max(0.35, robots.crawl_delay(UA) or 0)
    rate=robots.request_rate(UA)
    if rate: interval=max(interval,rate.seconds/rate.requests)
    lock=threading.Lock(); gate=[0.]; stopped=threading.Event(); deadline=time.monotonic()+seconds
    def work(i):
        slug=i['slug']; url=i['url']; expected=BASE+'/post/'+slug
        if url!=expected or any(c in slug for c in '/\\?#%') or slug in ('.','..'): raise ValueError('invalid source URL')
        target=quote(url,safe=':/-');
        if not robots.can_fetch(UA,target): return {'status':'external','reason':'robots disallow'}
        for attempt in range(3):
            while not stopped.is_set():
                with lock:
                    now=time.monotonic(); delay=gate[0]-now
                    if now>=deadline: return None
                    if delay<=0:
                        gate[0]=now+interval;break
                stopped.wait(min(delay,1))
            if stopped.is_set(): return None
            try:
                html=fetch(target,6_000_000)
                if re.search(r'<title[^>]*>\s*(?:Just a moment|Attention Required|Access Denied|Security Check|Captcha)|cf-chl-platform|challenge-form',html,re.I):
                    stopped.set(); raise RuntimeError('challenge; stopping')
                return extract(html,i)
            except error.HTTPError as ex:
                if ex.code in (401,403) or (ex.code==429 and attempt):
                    stopped.set();raise RuntimeError(f'HTTP {ex.code}; stopping') from ex
                if ex.code in (404,410) or 300<=ex.code<400: return {'status':'external','reason':f'HTTP {ex.code}'}
                if ex.code not in (429,500,502,503,504): stopped.set(); raise
                retry=ex.headers.get('Retry-After'); delay=2**(attempt+1)
                if retry:
                    try: delay=max(delay,int(retry) if retry.isdigit() else (parsedate_to_datetime(retry)-datetime.now(timezone.utc)).total_seconds())
                    except ValueError: stopped.set(); raise
                if delay>30: stopped.set();raise RuntimeError('long Retry-After; stopping')
                with lock: gate[0]=max(gate[0],time.monotonic()+delay)
            except (OSError,EOFError): stopped.wait(2**attempt)
        stopped.set();raise RuntimeError('repeated network errors; stopping')
    changed=0; pending={}
    try:
        with ThreadPoolExecutor(max_workers=4) as pool:
            while True:
                while not stopped.is_set() and len(pending)<4 and time.monotonic()<deadline:
                    i=next(todo,None)
                    if i is None:break
                    pending[pool.submit(work,i)]=i['slug']
                if not pending:break
                for fut in wait(pending,return_when=FIRST_COMPLETED).done:
                    slug=pending.pop(fut)
                    try: row=fut.result()
                    except Exception as ex: stopped.set(); print(slug,ex,flush=True);continue
                    if row: rows[slug]=row; changed+=1
                if changed>=12: save(rows);changed=0
    finally: save(rows)
    print(len(rows),'/',len(source),dict(Counter(v['status'] for v in rows.values())),flush=True)
    if stopped.is_set(): raise SystemExit(2)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--seconds',type=int,default=155)
    run(parser.parse_args().seconds)
