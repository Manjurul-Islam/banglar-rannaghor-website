# Banglar Rannaghor · বাংলার রান্নাঘর

A redesigned, fully self-contained website for Banglar Rannaghor, a Bangladeshi home-cooking channel and recipe collection. Bilingual (English / বাংলা), playful and cooking-first.

- 531 static pages: home, recipe library with search, 513 recipe pages with Cook Mode, Bangladeshi Kitchen, kitchen guides, saved recipes, about, contact, membership, log in / sign up / recover / account, privacy, terms and 404.
- Every recipe, photo, font and guide is served from this repository. The only outside links are the YouTube and Instagram channels; YouTube videos load only when a visitor presses play.
- One generated stylesheet (`site.css`) and one shared shell. Responsive and checked at every breakpoint from 320 to 2560px in both languages.

## Run locally (full features)

```
python3 server.py --port 8891
```

Open http://127.0.0.1:8891/. `server.py` (Python 3.9+, standard library only) serves the site and the account API: sign up, log in, recovery codes, saved recipes per account, membership reservations and the contact inbox. Data is stored in SQLite outside the site folder (`~/.local/share/banglar-rannaghor/accounts.sqlite3`, override with `BR_DB`). See `START-HERE.md` for details.

## Static hosting (Vercel)

The site deploys as static files (`vercel.json`, `.vercelignore`). Browsing, search, Cook Mode, saving recipes, language switching and the YouTube player all work.

Without `server.py`, accounts run as **preview accounts** (`local-api.js`): sign up, log in, the account page, saved recipes, plan reservations, password change and recovery codes work entirely inside the visitor's browser (localStorage, PBKDF2-SHA256 password verifiers) and are labelled as such. Nothing is sent to the site owner. The contact form needs the real server and says so. With `server.py` running, every request goes to the real account server instead.

## Build

```
python3 tools/site_css.py      # writes site.css
python3 tools/site_build.py    # writes every HTML page and recipes.js
```

- `tools/sitedata.py`: loads recipes and guides from `tools/data/`, categories and rules
- `tools/shell.py`: head, header, footer, icons, loader
- `tools/i18n.py`: Bangla copy and helpers; Bangla titles in `tools/data/titles.bn.json`
- `tools/data/youtube.json`: channel snapshot (refresh before launch)
- `tools/migration/`: one-time import scripts used to move content off the old site
- `tools/legacy/`: earlier generators, kept for reference

## Tests

```
python3 tools/auth_tests.py                               # account API, isolated databases
python3 server.py --port 8891 &                           # then:
python3 tools/smoke.py && python3 tools/site_checks.py    # routes, links, anchors, external hosts
```

## Design references

Studied for patterns, not copied: Cember Studio (oversized editorial type, chapter colour shifts), Condesa Interiors (friendly type, sticker accents), Urban Wild Studio (recurring illustration language), Fresh To Go (browsable food cards), Marcello (split hero), plus Bong Eats, Maunika Gowardhan, Ottolenghi, Pinch of Yum and RecipeTin Eats for recipe UX.

Fonts: Fraunces, DM Sans, Baloo Da 2 and Noto Sans Bengali, all under the SIL Open Font License (`assets/OFL-*.txt`).

Icons: [Hugeicons](https://hugeicons.com) Free (stroke rounded), MIT License, © 2025 Hugeicons. The context mapping lives in `tools/hugeicons_build.py`; run it against the `@hugeicons/core-free-icons` package to regenerate `tools/data/hugeicons.json`.
