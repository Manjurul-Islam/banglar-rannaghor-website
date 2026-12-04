# coding: utf-8
from pathlib import Path
from html import escape as e
import json,re
from account_pages import account_nav,member_note,make_accounts,plans_url
from cookbook_design import enrich, contents
from kitchen_home import home_html, FOOTER_TOP
try:from archive_build import archive_records
except ImportError:archive_records=lambda:[]
P=Path(__file__).resolve().parents[1]
def jsdata(f):return json.loads((P/f).read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
recipes=jsdata('recipes.js'); data=jsdata('content.js') if (P/'content.js').exists() else {'recipes':{},'guides':{}}
old=(P/'tools/home.source.html').read_text(encoding='utf-8')
base='https://www.banglarrannaghor.com/'
paths={'#top':'/','#recipes':'/recipes/','#bangladeshi-kitchen':'/bangladeshi-kitchen/','#guides':'/kitchen-guides/',base+'blog':'/recipes/?view=archive',base+'post/bangladeshi-recipes':'/bangladeshi-kitchen/',base+'about':'/about/',base+'spice-glossary':'/kitchen-guides/spices/',base+'test-kitchen':'/kitchen-guides/techniques/',base+'meal-planning':'/kitchen-guides/meal-plan/'}
for r in recipes:paths[r['url']]='/post/'+r['url'].rsplit('/',1)[-1]+'/'
def icon(n):return f'<svg class="icon" aria-hidden="true"><use href="#i-{n}"/></svg>'
def button(href,title):return f'<a class="btn outline" href="{e(href)}">{e(title)} {icon("arrow")}</a>'
def local(t):
 t=re.sub(r'href="([^"]+)"',lambda m:'href="'+paths.get(m[1],m[1])+'"',t)
 return re.sub(r'((?:href|src)=")(assets/)',r'\1/\2',t)
head,rest=old.split('<body>',1); header,rest=rest.split('<main id="main">',1);home,footer=rest.split('</main>',1)
header=local(header).replace('<a class="skip"','<div id="site-loader" aria-hidden="true"><div class="loader-art"><svg viewBox="0 0 72 72" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M14 39h44M17 42c2 11 9 16 19 16s17-5 19-16M29 63h14"/><path class="steam" d="M28 32c-9-5 4-9-1-16m10 15c-7-5 4-10 0-18m9 19c-6-5 3-8 0-13"/></svg><span>Banglar Rannaghor</span></div></div>\n<a class="skip"')
footer=local(footer).replace('href="/" class="text-link">Back to Top','href="#top" class="text-link">Back to Top').replace('See You<br>in the Kitchen','Find a Recipe').replace('Find Your Next Recipe','Browse All Recipes').replace('Recipes you save are kept on this device.','Saved on this device.')
header=header.replace('<button class="icon-btn menu-trigger"',account_nav+'<button class="icon-btn menu-trigger"')
footer=footer.replace(plans_url,'/membership/').replace('>Membership</a>', '>Membership</a><a href="/login/">Log In</a><a href="/signup/">Sign Up</a>')
footer=footer.replace('<footer class="footer"><div class="wrap">','<footer class="footer scallop-top"><div class="wrap">'+FOOTER_TOP).replace('<h2>Find a Recipe</h2>','<h2>The kitchen <em>is open.</em></h2>')
def make(path,page,title,body,extra=''):
 h=re.sub('<title>.*?</title>',f'<title>{e(title if title.endswith("Banglar Rannaghor") else title+" | Banglar Rannaghor")}</title>',head)
 if page!='home':h=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+e(title+' on Banglar Rannaghor.'),h)
 h=local(h).replace('<link rel="stylesheet" href="styles.css?v=2">','<link rel="stylesheet" href="/styles.css?v=4"><link rel="stylesheet" href="/inner.css?v=5">')
 h=re.sub(r'<script defer src="recipes.js.*?</script>\s*<script defer src="app.js.*?</script>', '',h)
 h=h.replace('</head>','<script src="/loader.js?v=4"></script><script defer src="/recipes.js?v=1"></script><script defer src="/content.js?v=4"></script><script defer src="/site.js?v=5"></script></head>')
 archive_script='<script defer src="/archive-data.js?v=7"></script>' if (P/'archive-data.js').is_file() else ''
 h=h.replace('<script defer src="/site.js?v=5"></script>',archive_script+'<script defer src="/site.js?v=7"></script><script defer src="/account-ui.js?v=7"></script>')
 h=h.replace('</head>','<link rel="stylesheet" href="/account.css?v=1"><link rel="stylesheet" href="/cookbook.css?v=7"><link rel="stylesheet" href="/account-ui.css?v=7"><link rel="preload" href="/assets/fraunces-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/kitchen.css?v=2"></head>')
 h=h.replace('/site.js?v=7','/site.js?v=8')
 body=enrich(page,body)
 nav=header
 active={'recipes':'/recipes/','recipe':'/recipes/','heritage':'/bangladeshi-kitchen/','guides':'/kitchen-guides/','guide':'/kitchen-guides/'}.get(page)
 if page in ('membership','login','signup'):active=f'/{page}/'
 if active:nav=nav.replace(f'href="{active}"',f'href="{active}" aria-current="page"')
 f=P/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(h+f'<body data-page="{page}" {extra}>'+nav+'<main id="main">'+body+'</main>'+footer,encoding='utf-8')
def heading(title,copy='',chapter='',crumb='Home'):
 label=f'<span class="label">{e(chapter)}</span>' if chapter else ''
 intro=f'<p>{e(copy)}</p>' if copy else ''
 return f'<section class="page-head"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span>{e(crumb if crumb!="Home" else title)}</span></nav>{label}<h1>{e(title)}</h1>{intro}</div></section>'
# Homepage continues to be the editorial front cover, with a hand-edited four-item preview.
home=local(home).replace('Good Food.<br><span>From Home.</span>','Bangladeshi<br><span>Home Cooking</span>').replace('Bangladeshi recipes for everyday dinners, special occasions, and the meals you miss from home.','Make a pot of dal for dinner, or try the mishti doi you remember from home.').replace('The Bangladeshi Home Kitchen','Banglar Rannaghor').replace('What Are We Cooking?','Browse by Dish').replace('Start with what’s in the kitchen, or pick whatever sounds good.','Pick a category to see what you can cook.').replace('All Recipes</span>','All Picks</span>').replace('From the Recipe Box','Recipe Picks').replace('Full Recipe Archive','All Recipes').replace('/recipes/?view=archive','/recipes/').replace('Kitchen Know-How','Kitchen Guides').replace('Get to know the spices, learn a technique, or plan a few meals before the week gets busy.','Look up a spice or plan next week’s meals.').replace('Bhorta and dal on ordinary days. Sylheti akhni when there’s a crowd. Get to know the dishes we grew up cooking and the ones we still make at home.','Bhorta and dal on ordinary days. Sylheti akhni when there’s a crowd.').replace('id="recipe-search" role="search"','id="recipe-search" method="get" action="/recipes/" role="search"')
home=re.sub(r'<div class="stamp".*?</div>', '', home, count=1, flags=re.S)
home=home.replace('Pick a category to see what you can cook.','').replace('Make a pot of dal for dinner, or try the mishti doi you remember from home.','Find everyday dishes like palong shaak dal and special-occasion recipes like Sylheti akhni.')
make('index.html','home','Bangladeshi Recipes for Home Cooks',home_html(icon))
make('recipes/index.html','recipes','Recipes',heading('Recipes','Search for a dish or start with an ingredient.')+'''<section class="library wrap"><form class="toolbar" id="library-form" role="search"><label for="library-q">Search Recipes</label><div class="search"><input type="search" id="library-q" name="q" placeholder="Try mishti doi or spinach"><button class="btn primary">Search</button></div><label for="library-cat">Category</label><select id="library-cat" name="category"><option value="All">All Categories</option><option>Rice</option><option value="Fish">Fish &amp; Seafood</option><option>Dal &amp; Vegetables</option><option>Chicken</option><option>Sweets</option><option>Bread</option></select></form><nav class="library-tabs" aria-label="Recipe collections"><a id="tab-local" class="btn outline" href="/recipes/">Cook Here</a><a id="tab-archive" class="btn outline" href="/recipes/?view=archive">Original Archive</a></nav><div class="recipe-bar"><h2 id="library-count" tabindex="-1">Recipes</h2><a class="text-link" href="/recipes/" id="library-clear" hidden>Clear Search</a></div><p class="sr-only" id="library-status" role="status"></p><div id="library-grid" class="recipe-grid"></div><nav id="library-pages" class="pagination" aria-label="Recipe pages"></nav><noscript><p><a href="https://www.banglarrannaghor.com/blog">Open the original archive</a></p></noscript></section>''')
curated_slugs={r['url'].rsplit('/',1)[-1] for r in recipes}
all_records=[(r,data['recipes'].get(r['url'].rsplit('/',1)[-1],{})) for r in recipes]+[(r,d) for r,d in archive_records() if r['url'].rstrip('/').rsplit('/',1)[-1] not in curated_slugs]
for r,d in all_records:
 slug=r['url'].rstrip('/').rsplit('/',1)[-1]; img=r.get('img') or '';img=img if img.startswith(('https://','/')) else '/'+img
 ingredients=d.get('ingredients',[]); steps=d.get('steps',[])
 def line(s):return str(s).replace('—',', ').replace('–','–')
 if ingredients and steps:
  ing=''.join(f'<li><label class="ingredient-row"><input type="checkbox" data-ingredient="{i}"><span>{e(line(s))}</span></label></li>' for i,s in enumerate(ingredients))
  method=''.join(f'<li><span class="step-number" aria-hidden="true">{i+1:02}</span><p>{e(line(s))}</p></li>' for i,s in enumerate(steps))
  detail=f'<div class="recipe-body wrap" id="recipe-card"><section class="ingredient-panel" aria-labelledby="ingredients"><h2 id="ingredients">Ingredients</h2><ul>{ing}</ul><button type="button" class="text-link" id="reset-ingredients">Uncheck All</button></section><section class="method" aria-labelledby="method"><h2 id="method">Method</h2><ol class="step-list">{method}</ol></section></div>'
  cook='<dialog class="cook-dialog" id="cook-dialog" aria-labelledby="cook-title"><div class="dialog-head"><h2 id="cook-title">Cook Mode</h2><button class="icon-btn outline" data-cook="close" type="button" aria-label="Exit Cook Mode">'+icon('close')+'</button></div><p class="cook-progress" id="cook-progress" role="status"></p><progress class="cook-progress-bar" id="cook-meter" aria-label="Cooking progress"></progress><p id="cook-step" class="cook-step" tabindex="-1"></p><details><summary>Ingredients</summary><ul>'+''.join('<li>'+e(line(s))+'</li>' for s in ingredients)+'</ul></details><div class="cook-controls"><button class="btn outline" data-cook="prev" type="button">Previous</button><button class="btn primary" data-cook="next" type="button">Next Step</button></div></dialog>'
  actions='<a class="btn primary" href="#recipe-card">Jump to Recipe '+icon('down')+'</a><button class="btn outline" id="start-cook" type="button">Start Cooking</button><button class="btn outline" id="print-recipe" type="button">Print</button>'
 else:
  detail='';cook='';actions=button(r['url'],'Read the Original Recipe')
 yield_text=d.get('yield',''); yield_text=', '.join(yield_text) if isinstance(yield_text,list) else yield_text
 facts=''.join(f'<div><dt>{k}</dt><dd>{e(v)}</dd></div>' for k,v in [('Total Time',r['time']),('Yield',yield_text)] if v)
 crumb=f'<nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/recipes/">Recipes</a></nav>'
 bn=f'<span lang="bn" class="recipe-bn">{e(r["bn"])}</span>' if r['bn'] else ''
 body=f'<section class="recipe-lead wrap"><div>{crumb}<p class="label">{e(r["cat"])}</p><h1>{e(r["title"])}</h1>{bn}<dl class="facts">{facts}</dl><div class="recipe-actions">{actions}<button class="btn outline" data-save="{e(r["id"])}" type="button">{icon("save")} Save</button></div></div><figure class="recipe-photo"><img src="/{e(r["img"])}" alt="{e(r["title"])}" width="760" height="760" fetchpriority="high"></figure></section>{detail}<div class="wrap source-note"><a class="text-link" href="{e(r["url"])}">Original Recipe {icon("diag")}</a><a class="text-link" href="/recipes/">Back to Recipes {icon("arrow")}</a></div>{cook}'
 body=body.replace(f'src="/{e(r["img"])}"',f'src="{e(img)}"') if r.get('img') else re.sub(r'<figure class="recipe-photo">.*?</figure>','',body,flags=re.S)
 if not facts:body=body.replace('<dl class="facts"></dl>','')
 if r.get('time') and r.get('img'):body=body.replace('fetchpriority="high"></figure>','fetchpriority="high"><span class="sticker s-recipe" aria-hidden="true"><span>'+e(r['time']).replace(' min','<br>min')+'</span></span></figure>',1)
 make(f'post/{slug}/index.html','recipe',r['title'],body,f'data-slug="{e(slug)}"')
make('bangladeshi-kitchen/index.html','heritage','Bangladeshi Kitchen',heading('Bangladeshi Kitchen','Start with a dish you know, or try something from another part of Bangladesh.')+f'''<div class="wrap heritage-feature"><figure class="recipe-photo"><img src="/assets/table.webp" alt="Rice, bhorta and curries served together" width="1080" height="1080"></figure><div class="guide-list"><a href="/post/sylheti-akhni/">Sylheti Akhni {icon('arrow')}</a><a href="/post/palong-shaak-dal-recipe/">Palong Shaak Dal {icon('arrow')}</a><a href="/post/mishti-doi-recipe-the-perfect-bengali-sweet-yogurt/">Mishti Doi {icon('arrow')}</a><a href="{base}post/bangladeshi-recipes">Read the Full Bangladeshi Recipe Guide {icon('diag')}</a></div></div>''')
guides=[('spices','Spice Glossary','Look up spices used in Bangladeshi cooking.','spice-glossary'),('techniques','Kitchen Hacks','Quick fixes for rice, frying, and everyday prep.','test-kitchen'),('meal-plan','Weekly Meal Plan','Ideas for a week of meals.','meal-planning')]
lookup=lambda k,slug,alias:next((data['guides'][x] for x in (k,slug,alias) if x in data['guides']),{})
def guide_sections(d):
 return contents(d.get('sections',[]))+''.join(f'<section id="guide-{i}" tabindex="-1"><h2>{e(sec["heading"])}</h2>'+''.join('<p>'+e(str(x).replace('—',', '))+'</p>' for x in sec.get('paragraphs',[]))+'</section>' for i,sec in enumerate(d.get('sections',[]),1))
heritage=P/'bangladeshi-kitchen/index.html'
heritage_html=heritage.read_text(encoding='utf-8');heritage.write_text(heritage_html.replace('</main>','<div class="wrap reading">'+guide_sections(data['guides'].get('heritage',{}))+'</div></main>',1),encoding='utf-8')
make('kitchen-guides/index.html','guides','Kitchen Guides',heading('Kitchen Guides')+'<div class="wrap guide-list guide-cards">'+''.join(f'<a href="/kitchen-guides/{k}/"><span><strong>{e(t)}</strong><small>{e(s)}</small></span>{icon("arrow")}</a>' for k,t,s,_ in guides)+'</div>')
for k,t,s,original in guides:
 d=lookup(k,original,{'spices':'glossary','techniques':'kitchen-hacks','meal-plan':'meal'}[k]);article=guide_sections(d)
 make(f'kitchen-guides/{k}/index.html','guide',t,heading(t,s,crumb='Kitchen Guides')+f'<div class="wrap reading">{article}<p>{button(base+original,"Read the Original Guide")}</p><p><a class="text-link" href="/kitchen-guides/">Back to Kitchen Guides {icon("arrow")}</a></p></div>')
make('about/index.html','about','About Banglar Rannaghor',heading('About Banglar Rannaghor')+f'<div class="wrap heritage-feature"><figure class="recipe-photo"><img src="/assets/family.webp" alt="Fardeen with his mother" width="680" height="850"></figure><div class="reading"><h2>Family Recipes</h2><p>Banglar Rannaghor began as a family cooking project in 2016. Many of the recipes are the dishes Fardeen grew up eating, passed down by his mother.</p><p>{button("/bangladeshi-kitchen/","Browse Bangladeshi Recipes")}</p><p>{button(base+"about","Read Our Story")}</p></div></div>')
make('saved/index.html','saved','Saved Recipes',heading('Saved Recipes','Saved on this device.')+'<section class="wrap library"><div class="recipe-grid" id="saved-grid"></div></section>')
make('404.html','error','Page Not Found',heading('Page Not Found','This page may have moved.')+f'<div class="wrap reading">{button("/recipes/","Find a Recipe")}</div>')
make_accounts(make,heading,icon)
print('Generated',len(all_records),'recipe pages plus cookbook and account routes.')