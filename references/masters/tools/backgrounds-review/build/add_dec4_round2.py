#!/usr/bin/env python3
"""Backgrounds review page: what Brandon's words of December 4, 2026, 12:53 PM, 1:41 PM and 1:42 PM Mountain Time added.
Run after add_dec4.py (it patches site/data.js, and can be run again).

1. His Bardic picks, marked on their pictures and put into "My picks" when the page address holds no picks:
   BDBG4B behind the whole set (1:41 PM; it replaces BDBG4, his pick of 12:53 PM, which keeps a sentence saying so
   and no longer carries the mark), BDBG15 behind B1 BD195 Eclipse staff, the main weapon (12:53 PM).
2. The two stronger auroras he asked for in BDBG4 (BDBG4A, BDBG4B): small and large copies into site/t and site/f,
   and their entries, right after BDBG4 at the head of the Bardic "Start here".
3. The Eclipse staff is approved with shaft version B (1:42 PM): the caption of BDBG15, which add_dec4.py takes
   from the round 1 sheets and which still called the staff not approved, is corrected.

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
    'BDBG4B': 'Your pick, December 4, 1:41 PM MT: behind the whole Bardic set when it is revealed. It replaces BDBG4, your pick of 12:53 PM.',
    'BDBG15': 'Your pick, December 4, 12:53 PM MT: behind B1 Eclipse staff, the main weapon of Bardic.',
}
NOT_PICKED = ['BDBG4']                                                   # carried the mark until 1:41 PM
WAS = {'BDBG4': 'Your pick at 12:53 PM on December 4, replaced by BDBG4B at 1:41 PM. '}      # put in front of the caption, once
CAPTION_FIX = {'BDBG15': ('(not approved; shaft version B)', '(approved with shaft version B, December 4, 1:42 PM)')}
SEED = 'SW207~SWFX41-SW184|BDBG4B~BDBG15-BD195|TR274~TRFX74-TR251'     # same form as the page address: per set, set codes ~ code-weapon
HEAD = ['BDBG4', 'BDBG4A', 'BDBG4B', 'BDBG15']                            # the head of the Bardic "Start here" (order kept as it was at 12:53 PM)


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
    # the two new ones stand right after BDBG4 in the file
    k = next(j for j, i in enumerate(items) if i['c'] == 'BDBG4') + 1
    items = items[:k] + new + items[k:]
    by = {i['c']: i for i in items}
    for c in NOT_PICKED: by[c].pop('pick', None)
    for c, text in PICKS.items(): by[c]['pick'] = text
    for c, text in WAS.items():
        if not by[c]['cap'].startswith(text): by[c]['cap'] = text + by[c]['cap']
    for c, (old, good) in CAPTION_FIX.items():
        assert old in by[c]['cap'] or good in by[c]['cap'], (c, by[c]['cap'])
        by[c]['cap'] = by[c]['cap'].replace(old, good)
    # "Start here" of Bardic: BDBG4 and its two stronger auroras and BDBG15 first, then everything else in the order it had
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
