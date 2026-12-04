#!/usr/bin/env python3
"""Backgrounds review page: what December 4, 2026 added. Run after build.py (it patches site/data.js, and can be run again).

1. The 16 new Bardic background options the Building chat made that day (BDBG1 to BDBG8 behind the whole set,
   BDBG11 to BDBG18 the same idea behind one weapon): small and large copies into site/t and site/f, and their
   entries, first in the Bardic "Start here".
2. Brandon's picks of December 4, 10:30 AM Mountain Time, marked on their pictures and put into "My picks" when the
   page address holds no picks.

    python3 add_dec4.py --raw /home/user/workspace/mw/bdbg/raw --sheets /home/user/workspace/mw/bdbg/out/sheets.json \
        --sha <main repo commit that holds references/masters/backgrounds/bardic-round-1>
"""
import argparse, json, os, urllib.parse
from PIL import Image

SMALL_W, LARGE_W = 720, 1600
P = 'Fantasy RPG Weapon Pack 2'
PICKS = {
    'SWFX41': 'Your pick, December 4, 10:30 AM MT: behind S1 Archangel scythe, the main weapon of Sweetheart.',
    'SW207': 'Your pick, December 4, 10:30 AM MT: behind the whole Sweetheart set when it is revealed.',
    'TR274': 'Your pick, December 4, 10:30 AM MT: behind the whole Trickster set when it is revealed.',
    'TRFX74': 'Read as your pick, December 4, 10:30 AM MT: "the four lights shining down on it and the purple smoke behind it", '
              'behind T1 Harvest moon sabre. That is the top right panel of this sheet. Say so if you meant another picture.',
}
SEED = 'SW207~SWFX41-SW184|~|TR274~TRFX74-TR251'      # same form as the page address: per set, set codes ~ code-weapon


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--raw', required=True); ap.add_argument('--sheets', required=True); ap.add_argument('--sha', required=True)
    ap.add_argument('--site', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site'))
    a = ap.parse_args()
    site = os.path.abspath(a.site)
    src = open(f'{site}/data.js', encoding='utf-8').read()
    head = 'window.BG_DATA = '
    assert src.startswith(head) and src.rstrip().endswith(';')
    D = json.loads(src[len(head):].rstrip()[:-1])
    ideas = json.load(open(a.sheets))['ideas']
    base = f'https://raw.githubusercontent.com/BrandonChurch93/Blender-Asset-Packs/{a.sha}/references/masters/backgrounds/bardic-round-1/'

    items = [i for i in D['items'] if not i['c'].startswith('BDBG')]
    assert len(items) == 680, len(items)
    new, n = [], 0
    for i in ideas:
        for code, kind, cap, use in ((i['set'], 'reveal', i['cs'], 'behind the set'), (i['one'], 'fx', i['co'], 'behind one weapon')):
            im = Image.open(f'{a.raw}/{code}.png').convert('RGB')
            w, h = im.size
            im.resize((LARGE_W, round(h * LARGE_W / w)), Image.LANCZOS).save(f'{site}/f/{code}.webp', 'WEBP', quality=80, method=4)
            im.resize((SMALL_W, round(h * SMALL_W / w)), Image.LANCZOS).save(f'{site}/t/{code}.webp', 'WEBP', quality=74, method=4)
            name = i['name']
            if kind == 'fx':
                cap = 'Behind ' + i['on'] + '. ' + cap
            fn = f"{P} - Bardic backgrounds round 1 {code} {i['name']} {use} - 2752x1536.jpg"
            new.append({'c': code, 'n': name, 's': 'BD', 'k': kind, 'r': 7, 'rl': 'New, December 4', 'cap': cap,
                        'p': base + urllib.parse.quote(fn), 'st': n})
            n += 1
    for i in items:
        if i['s'] == 'BD' and 'st' in i:
            if not i.get('st0') and 'st0' not in i: i['st0'] = i['st']
            i['st'] = i['st0'] + len(new)
        i.pop('pick', None)
        if i['c'] in PICKS: i['pick'] = PICKS[i['c']]
    missing = [c for c in PICKS if c not in {i['c'] for i in items}]
    assert not missing, missing
    # the new ones go in front of the old Bardic ones, so the file stays in set order
    k = next(j for j, i in enumerate(items) if i['s'] == 'BD')
    D['items'] = items[:k] + new + items[k:]
    D['seed'] = SEED
    D['open'] = 'BD'
    with open(f'{site}/data.js', 'w', encoding='utf-8') as f:
        f.write(head + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('pictures', len(D['items']), 'new', len(new), 'picks marked', sum(1 for i in D['items'] if 'pick' in i))


if __name__ == '__main__':
    main()
