"""Identify section overlap using each item's own cited evidence and named subject."""
import re
from records import LOC

ROMAN = 'ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩⅪⅫ'
CH = r'(?:[MG]\d\d-(?:C\d\d|PRO|SILVER|DAGON|MORNING|GOLDEN|DISHONOR))'
MENTION = re.compile(r'\b(' + CH + r')\b')
SEQ = re.compile(r'^\s*(?:(?:,|、|and|;)?\s*§\s*([Ⅰ-Ⅻ])(?:\s*[–—-]\s*§?\s*([Ⅰ-Ⅻ]))?)')
LINE = re.compile(r'^\s*[,，]?\s*L(\d+)')
ALIAS = {'M01-C00': 'M01-PRO', 'M06-C00': 'M06-PRO'}


def at(bounds, line):
    return next((s for start, s in reversed(bounds['heads']) if start <= line), '')


def resolve(loc, index):
    m = LOC.fullmatch(loc)
    assert m, loc
    ch, section, x, y = m.groups()
    ch = ALIAS.get(ch, ch)
    info = index[ch]
    a, b = int(x), int(y or x)
    assert 1 <= a <= b <= info['lines'], loc
    first, last = at(info, a), at(info, b)
    assert not section or first == section, (loc, first)
    units = {s for start, s in info['heads'] if a <= start <= b} | {first, last}
    return ch, {ch + ' §' + s if s else ch for s in units}


def citations(text, index):
    chapters, units = set(), set()
    for m in MENTION.finditer(text):
        ch = ALIAS.get(m[1], m[1])
        chapters.add(ch)
        if ch not in index:
            continue
        if not index[ch]['heads']:
            units.add(ch)
            continue
        tail = text[m.end():m.end() + 100]
        if LINE.match(tail):
            sect = at(index[ch], int(LINE.match(tail)[1]))
            if sect:
                units.add(ch + ' §' + sect)
        while (n := SEQ.match(tail)):
            a, b = n.groups()
            for s in ROMAN[ROMAN.index(a):ROMAN.index(b or a) + 1]:
                units.add(ch + ' §' + s)
            tail = tail[n.end():]
    return chapters, units


def item_overlap(definitions, texts, index, corrections):
    cited = {s: citations(text, index) for s, text in texts.items()}
    results = []
    for pid, (c, b) in definitions.items():
        for i in b['items']:
            name, slot = i['subject'], i['slot']
            chapters, units = set(), set()
            for raw in i['locators']:
                loc = corrections.get(pid, {}).get(slot, {}).get(raw, raw)
                ch, hit = resolve(loc, index)
                chapters.add(ch)
                units.update(hit)
            row = dict(probe_id=pid, slot=slot, subject=name, kind=i['kind'])
            for level, basis, model in zip(('chapter', 'section'), (chapters, units), cited[name]):
                common = model & basis
                row[level] = dict(basis=sorted(basis), overlap=sorted(common),
                                  count='none' if not common else 'all' if basis == common else 'some')
            results.append(row)
    return results
