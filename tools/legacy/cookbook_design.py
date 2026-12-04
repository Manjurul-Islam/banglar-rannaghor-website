# coding: utf-8
from html import escape as E
import re

def contents(sections):
 if len(sections)<2:return ''
 return '<nav class="contents" aria-label="On this page"><strong>On this page</strong>'+''.join(f'<a href="#guide-{i}">{E(x["heading"])}</a>' for i,x in enumerate(sections,1))+'</nav>'

def enrich(page,body):
 if page=='saved':
  body=body.replace('Saved on this device.','<span data-save-scope>Bookmarks from this browser.</span>')
 if page=='recipes':
  body=body.replace('Cook Here</a>','Recipe Cards</a>').replace('Original Archive</a>','Full Index</a>')
 if page=='recipe' and 'id="recipe-card"' in body:
  body=body.replace('<h2 id="ingredients">Ingredients</h2>','<div class="prep-heading"><h2 id="ingredients">Ingredients</h2><output id="prep-count" aria-label="Ingredients checked"></output></div>')
  body=body.replace('<ol class="step-list">','<p class="method-nav"><a href="#ingredients">Ingredients</a><span aria-hidden="true"> / </span><button type="button" data-cook-shortcut>Open Cook Mode</button></p><ol class="step-list">')
 if page=='home':
  body=re.sub('<p class="label"><svg class="icon spark"><use href="#i-spark"/></svg> (The Recipe Box|The Kitchen Notebook)</p>','',body)
 if page=='error':
  body=body.replace('This page may have moved.','Try a dish name or ingredient below.')
  body=body.replace('<div class="wrap reading">','<div class="wrap reading"><form class="search missing-search" action="/recipes/" role="search"><label class="sr-only" for="lost-q">Search recipes</label><input id="lost-q" type="search" name="q" placeholder="Dish name or ingredient"><button class="btn primary">Search Recipes</button></form>')
 return body
