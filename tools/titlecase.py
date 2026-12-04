"""Title Case for every title on the site: capitalise each word except articles and prepositions.

The first word, and the first word after a colon, dash or "·", is always capitalised.
Acronyms (BBQ, PDF) and words with inner capitals (YouTube) are left alone. Bangla has no case
and passes through untouched. `titlecase_html` rewrites only text nodes, never tags or attributes.
"""
import re

ARTICLES = {'a', 'an', 'the'}
PREPOSITIONS = {'at', 'by', 'for', 'from', 'in', 'into', 'of', 'on', 'onto', 'over', 'per', 'to', 'via', 'with',
                'within', 'without', 'about', 'after', 'before', 'between', 'through', 'under', 'until', 'upon',
                'among', 'around', 'across', 'against', 'during', 'toward', 'towards', 'than', 'vs', 'vs.'}
SMALL = ARTICLES | PREPOSITIONS
WORD = re.compile(r"&#?[A-Za-z0-9]+;|[A-Za-z][A-Za-z'’]*")
BREAK = re.compile(r"[:–—·|]|\s-\s|\(")


def _word(w, first):
    if len(w) > 1 and (w.isupper() or any(c.isupper() for c in w[1:])):
        return w                                    # BBQ, YouTube, Nando's stays as written
    low = w.lower()
    if not first and low.replace('’', "'") in SMALL:
        return low
    return w[:1].upper() + w[1:]


def titlecase_text(text, state=None):
    """Title-case a run of text. `state` (a one-item list) carries 'next word is first' across text nodes."""
    state = state if state is not None else [True]
    out, pos = [], 0
    for m in WORD.finditer(text):
        gap = text[pos:m.start()]
        if BREAK.search(gap):
            state[0] = True
        out.append(gap)
        w = m.group(0)
        pos = m.end()
        if w.startswith('&'):                        # HTML entity: keep verbatim, not a word
            out.append(w)
            continue
        # hyphenated words ("one-pot") are matched part by part; parts after a hyphen are capitalised too
        out.append(_word(w, state[0]))
        state[0] = False
    tail = text[pos:]
    if BREAK.search(tail):
        state[0] = True
    out.append(tail)
    return ''.join(out)


def titlecase(text):
    return titlecase_text(text)


_TAG = re.compile(r'(<[^>]+>)')


def titlecase_html(fragment):
    """Title-case the visible text inside an HTML fragment. Each language twin starts fresh."""
    parts, state = _TAG.split(fragment), [True]
    for i, part in enumerate(parts):
        if part.startswith('<'):
            if re.match(r'<span class="l-(en|bn)"', part):
                state[0] = True
            continue
        if part.strip():
            parts[i] = titlecase_text(part, state)
    return ''.join(parts)


# Elements whose text is a title. Order matters only for readability.
TITLE_SPOTS = [
    re.compile(r'(<(h[1-4])\b[^>]*>)(.*?)(</\2>)', re.S),
    re.compile(r'(<title>)(.*?)(</title>)', re.S),
    re.compile(r'(<span class="(?:plate-name|ticket-name|card-tab|note-slide-title)"[^>]*>)(.*?)(</span>)', re.S),
    re.compile(r'(<strong\b[^>]*>)(.*?)(</strong>)', re.S),
]
NAV_LINKS = re.compile(r'(<(?:nav|div|ul)\b[^>]*class="(?:main-nav|sheet-nav|foot-col)[^"]*"[^>]*>)(.*?)(</(?:nav|div|ul)>)', re.S)
LINK = re.compile(r'(<a\b[^>]*>)(.*?)(</a>)', re.S)


def apply_titles(html):
    def fix(m):
        groups = m.groups()
        if len(groups) == 4:                         # heading pattern has the tag name as group 2
            return groups[0] + titlecase_html(groups[2]) + groups[3]
        return groups[0] + titlecase_html(groups[1]) + groups[2]
    for rx in TITLE_SPOTS:
        html = rx.sub(fix, html)
    html = NAV_LINKS.sub(lambda m: m.group(1) + LINK.sub(lambda a: a.group(1) + titlecase_html(a.group(2)) + a.group(3), m.group(2)) + m.group(3), html)
    return html
