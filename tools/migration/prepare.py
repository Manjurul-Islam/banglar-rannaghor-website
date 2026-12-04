# coding: utf-8
from pathlib import Path
import json, urllib.request as u, concurrent.futures as f, re, sys
from PIL import Image,ImageOps
from io import BytesIO
root=Path(__file__).resolve().parents[1]; assets=root/'assets'; assets.mkdir(exist_ok=True)
src=json.loads((Path.home()/'banglar-rannaghor-audit/landing-source.json').read_text()); base='https://www.banglarrannaghor.com/'
items=[('akhni','Sylheti Akhni','সিলেটি আখনি','sylheti-akhni','Rice','rice mutton lamb beef পোলাও akhni akhanee','1 hr 55 min'),('dal','Palong Shaak Dal','পালং শাক ডাল','palong-shaak-dal-recipe','Dal & Vegetables','spinach lentils vegetarian dal daal ডাল শাক',''),('salmon','Salmon Curry','স্যামন কারি','the-easiest-salmon-curry-recipe-under-10-minutes','Fish',' মাছ salmon quick fish',''),('shrimp','Shrimp Coconut Curry','নারকেল চিংড়ি','15-min-shrimp-coconut-curry-recipe','Fish','shrimp prawn mustard coconut quick চিংড়ি চিংড়ি',''),('butter','Butter Chicken','বাটার চিকেন','the-only-butter-chicken-recipe-you-ll-ever-need','Chicken','murgh makhani curry মুরগি বাটার চিকেন',''),('doi','Mishti Doi','মিষ্টি দই','mishti-doi-recipe-the-perfect-bengali-sweet-yogurt','Sweets','misti doi sweet yogurt dessert bogura বগুড়া দই',''),('marag','Mutton Marag With Shada Polao','','desi-style-mutton-marag-with-shada-polao','Rice','mutton rice pulao pulao pilau polao',''),('jollof','One-Pot Chicken Jollof Rice','','the-perfect-one-pot-chicken-jollof-rice','Chicken','one pot rice chicken jollof',''),('ghevar','Rabri Ghevar','','the-perfect-rabri-ghevar-recipe','Sweets','dessert rabri ghevar sweet',''),('naan','Roghni Naan','','roghni-naan-recipe-soft-pakistani-sesame-naan','Bread','sesame bread naan','')]
def read(url, ua='Mozilla/5.0'):return u.urlopen(u.Request(url,headers={'User-Agent':ua}),timeout=20).read()
def meta(slug):
 text=read(base+'post/'+slug).decode(); m=re.search(r'<meta[^>]+property=[\"\']og:image[\"\'][^>]+content=[\"\']([^\"\']+)',text)
 if not m:raise ValueError(slug)
 import html;return html.unescape(m.group(1))
def local(name,url,maxsize):
 match=re.search(r'https://static.wixstatic.com/media/[^/]+',url); origin=match[0] if match else url
 im=ImageOps.exif_transpose(Image.open(BytesIO(read(origin)))).convert('RGB'); orig=im.size; im.thumbnail((maxsize,maxsize),Image.Resampling.LANCZOS); im.save(assets/(name+'.webp'),quality=86,method=6); print(name,orig,im.size,flush=True)
def item(a):
 name,title,bn,slug,cat,keywords,time=a
 try:
  url=meta(slug);local(name,url,1440 if name=='doi' else 760);return dict(id=name,title=title,bn=bn,url=base+'post/'+slug,cat=cat,terms=keywords,time=time,img='assets/'+name+'.webp',source=url)
 except Exception as er: print('FAILED',name,er,flush=True)
with f.ThreadPoolExecutor(5) as pool:
 rows=[r for r in pool.map(item,items) if r]
local('table',next(x['og'] for x in src['pages'] if x['key']=='table'),1200)
local('family',next(x['imgs'][0][0] for x in src['pages'] if x['key']=='about'),850)
# Local Latin variable fonts, keeping the Bengali-family source separate because it is subsetted by script.
ua='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
for family,name,script in [('Bricolage+Grotesque:opsz,wght@12..96,400..800','bricolage','latin'),('DM+Sans:wght@400..700','dm-sans','latin'),('Noto+Sans+Bengali:wght@500','bengali','bengali')]:
 css=read('https://fonts.googleapis.com/css2?family='+family+'&display=swap',ua).decode(); urls=re.findall(r'/\* '+script+r' \*/\s*@font-face\s*\{[^}]*?url\(([^)]+)\)',css); assert urls,name;(assets/(name+'.woff2')).write_bytes(read(urls[0],ua));print(name,(assets/(name+'.woff2')).stat().st_size)
(root/'recipes.js').write_text('window.BR_RECIPES = '+json.dumps(rows,ensure_ascii=False,indent=2)+';\n'); assert all(x in [r['id'] for r in rows] for x in ['akhni','doi','dal','shrimp','butter','marag'])
