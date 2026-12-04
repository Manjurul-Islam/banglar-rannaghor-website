# Banglar Rannaghor · standalone site

## Run it

Python 3.9+, no extra packages. From the project root:

```
python3 server.py --port 8891
```

Open `http://127.0.0.1:8891/`. Use `server.py`, not `python3 -m http.server`: accounts, saved recipes, membership reservations and the contact form need its API.

## What's in it

- 531 pages: home, recipe library (search, categories, pagination), 513 recipe pages, Bangladeshi Kitchen, 4 kitchen guides, saved recipes, about, contact, privacy, terms, membership, login, signup, recover, account, 404.
- Fully independent: every recipe, photo (508 local images), font and guide is served from this folder. The only outside links are the YouTube and Instagram channel buttons.
- Accounts: name + email + password (10–128 chars). Signup shows a one-time recovery code; no emails are sent. Password reset ends old sessions.
- Saved recipes: guests save on this device; signed-in users save to their account. Guest saves are not merged into the account silently.
- Membership: choosing Bondhu or Poribar reserves the plan on the account. No payment is taken; online payment is not built.
- Contact messages are stored in the local database (`messages` table).
- Bangla / English: the EN | বাং switch (header and mobile menu) swaps every interface string, page title, placeholder and label instantly and remembers the choice (`localStorage['br:lang']`). Recipe titles have Bangla names (`tools/data/titles.bn.json`); guide text is translated (`tools/i18n.py`). Ingredient and method text exists only in English, and Bangla mode says so on each recipe.

- YouTube: the homepage section uses a snapshot in `tools/data/youtube.json` (subscriber/video counts and the latest videos, read from YouTube on 4 Dec 2026) with thumbnails stored in `assets/yt/`. Nothing loads from YouTube until a visitor presses play (youtube-nocookie embed). Refresh the snapshot before launch.
- Crack the handi: picks from breakfast (5–11), lunch (11–15), tea time (15–19), dinner (19–23) or sweets (23–5) by the visitor's own clock; the meal tabs let them switch.
- Loader: shown once per browser session (max 1.6 s), skipped for reduced motion and deep links.

## Build and verify

- `python3 tools/site_css.py` writes `site.css` (one stylesheet for every page).
- `python3 tools/site_build.py` writes all HTML and `recipes.js` from `tools/data/` (single source: `tools/sitedata.py`; shared header/footer: `tools/shell.py`).
- Tests: `python3 tools/auth_tests.py` (isolated DBs); with the server running, `python3 tools/smoke.py` and `python3 tools/site_checks.py` (links, assets, anchors, external hosts).

## Data and production scope

The SQLite database defaults to `~/.local/share/banglar-rannaghor/accounts.sqlite3`, outside the site root (override with `BR_DB`). The server binds to loopback only. Before a public launch: HTTPS reverse proxy (`BR_ORIGIN`), backups, monitoring, real privacy/terms review, and owner approval of the imported text and photos.
