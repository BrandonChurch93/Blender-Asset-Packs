#!/usr/bin/env python3
"""Backgrounds review page: what Brandon's word of December 4, 2026, 12:53 PM Mountain Time added.
Run after add_dec4.py (it patches site/data.js, and can be run again).

1. His Bardic picks, marked on their pictures and put into "My picks" when the page address holds no picks:
   BDBG4 behind the whole set, BDBG15 behind B1 BD195 Eclipse staff, the main weapon.
2. The two stronger auroras he asked for in BDBG4 (BDBG4A, BDBG4B): small and large copies into site/t and site/f,
   and their entries, right after BDBG4 at the head of the Bardic "Start here".

    python3 add_dec4_round2.py --raw /home/user/workspace/mw/bdbg2/raw \
        --sha <main repo commit that holds references/masters/backgrounds/bardic-round-2>
"""
import argparse, json, os, urllib.parse
from PIL import Image

SMALL_W, LARGE_W = 720, 1600
P = 'Fantasy RPG Weapon Pack 2'
NEW = [
    dict(c='BDBG4A', n='Aurora of song, smaller step', lab='smaller step',
         cap='BDBG4 with a stronger aurora, the smaller of two steps: two tall green and teal curtains with blue-violet tops hang across the sky. '
             'It came back reading partly as hanging cloth. The floor mirrors the curtains. The weapons are stand-ins.'),
    dict(c='BDBG4B', n='Aurora of song, larger step', lab='larger step',
         cap='BDBG4 with a stronger aurora, the larger of two steps: rayed emerald, teal and violet curtains fill the sky, with a burst of rays high in the middle. '
             'The floor mirrors them. The weapons are stand-ins.'),
]
PICKS = {
    'BDBG4': 'Your pick, December 4, 12:53 PM MT: behind the whole Bardic set when it is revealed. You asked for a cooler-looking aurora with the floor reflections kept: '
             'BDBG4A and BDBG4B, next to this one, are two strengths of that change.',
    'BDBG15': 'Your pick, December 4, 12:53 PM MT: behind B1 Eclipse staff, the main weapon of Bardic.',
}
SEED = 'SW207~SWFX41-SW184|BDBG4~BDBG15-BD195|TR274~TRFX74-TR251'      # same form as the page address: per set, set codes ~ code-weapon
HEAD = ['BDBG4', 'BDBG4A', 'BDBG4B', 'BDBG15']                            # the head of the Bardic "Start here"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--raw', required=True); ap.add_argument('--sha', required=True)
    ap.add_argument('--site', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site'))
    a = ap.parse_args()
    site = os.path.abspath(a.site)
    src = open(f'{site}/data.js', encoding='utf-8').read()
    head = 'window.BG_DATA = '
    assert src.startswith(head) and src.rstrip().endswith(';')
    D = json.loads(src[len(head):].rstrip()[:-1])
    codes_new = {n['c'] for n in NEW}
    items = [i for i in D['items'] if i['c'] not in codes_new]
    assert len(items) == 696, len(items)
    base = f'https://raw.githubusercontent.com/BrandonChurch93/Blender-Asset-Packs/{a.sha}/references/masters/backgrounds/bardic-round-2/'
    new = []
    for n in NEW:
        im = Image.open(f"{a.raw}/{n['c']}.png").convert('RGB')
        w, h = im.size
        assert (w, h) == (2752, 1536), (n['c'], w, h)
        im.resize((LARGE_W, round(h * LARGE_W / w)), Image.LANCZOS).save(f"{site}/f/{n['c']}.webp", 'WEBP', quality=80, method=4)
        im.resize((SMALL_W, round(h * SMALL_W / w)), Image.LANCZOS).save(f"{site}/t/{n['c']}.webp", 'WEBP', quality=74, method=4)
        fn = f"{P} - Bardic backgrounds round 2 {n['c']} Aurora of song {n['lab']} - 2752x1536.jpg"
        new.append({'c': n['c'], 'n': n['n'], 's': 'BD', 'k': 'reveal', 'r': 8, 'rl': 'New, December 4, 1 PM', 'cap': n['cap'], 'p': base + urllib.parse.quote(fn)})
    by = {i['c']: i for i in items}
    for c, text in PICKS.items(): by[c]['pick'] = text
    # the two new ones stand right after BDBG4 in the file
    k = next(j for j, i in enumerate(items) if i['c'] == 'BDBG4') + 1
    items = items[:k] + new + items[k:]
    # "Start here" of Bardic: his picks and the open choice first, then everything else in the order it had
    start = sorted([i for i in items if i['s'] == 'BD' and 'st' in i and i['c'] not in HEAD], key=lambda i: i['st'])
    by = {i['c']: i for i in items}
    for n, i in enumerate([by[c] for c in HEAD] + start): i['st'] = n
    D['items'] = items
    D['seed'] = SEED
    with open(f'{site}/data.js', 'w', encoding='utf-8') as f:
        f.write(head + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
    bd = sorted([i for i in items if i['s'] == 'BD' and 'st' in i], key=lambda i: i['st'])
    print('pictures', len(items), 'Bardic', sum(1 for i in items if i['s'] == 'BD'), 'picks marked', sum(1 for i in items if 'pick' in i),
          'start', [i['c'] for i in bd[:8]], len(bd))


if __name__ == '__main__':
    main()
