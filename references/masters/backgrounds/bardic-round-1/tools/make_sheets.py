#!/usr/bin/env python3
"""Lead: review sheets of the Bardic backgrounds, round 1 (BDBG1 to BDBG8 behind the whole set, BDBG11 to BDBG18
the same idea behind one weapon).

    python3 make_sheets.py "December 4, 2026, 11:10 AM Mountain Time"     (the time is read from the clock and passed in)

Writes into out/: four sheets, two ideas on each (left: behind the whole set, right: behind one weapon), and a JPEG
copy of each of the 16 pictures. Every label is drawn here in code; no picture is changed, only scaled.
The captions say what is in each picture. They do not rank them."""
import sys, os, glob, json
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
P = 'Fantasy RPG Weapon Pack 2'
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', int(n))
FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(n))
BG = (18, 18, 20); BAND = (34, 34, 38); INK = (236, 234, 228); DIM = (170, 168, 162); GOLD = (232, 190, 96); AMBER = (240, 170, 60)
PW = 1260; PH = round(PW * 1536 / 2752); M = 36
TITLE_H = 132; HEAD_H = 58; CAP_H = 12 + 46 + 2 * 34 + 18; FOOT_LINE = 32

IDEAS = [
    dict(name='Cathedral light', set='BDBG1', one='BDBG11', on='B3 BD197 Cathedral bell flail',
         cs='Three stained-glass windows in a dark nave. Shafts of gold light fall through incense haze onto the stage.',
         co='The same nave. One broad shaft of light crosses behind the bell from the upper right; the windows are soft.'),
    dict(name='Grand stage', set='BDBG2', one='BDBG12', on="B4 BD201 Lion's fanfare hand cannon",
         cs='Crimson curtains, five warm spotlights, gold haze, drifting gold leaf and a row of footlights.',
         co='The same stage. The hand cannon floats level where the five spotlights meet.'),
    dict(name='Sound rings', set='BDBG3', one='BDBG13', on='B2 BD191 Pride of lions hammer',
         cs='Soft rings of gold light spread through mist from behind the bell, with fine sparks. The floor mirrors them.',
         co='Came back harder than the set version: bright, sharp hoops of light around the hammer, ripples in the floor.'),
    dict(name='Aurora of song', set='BDBG4', one='BDBG14', on='B6 BD140 Treble-clef great sword',
         cs='Five ribbons of light sweep across a starry sky with a faint aurora. Small notes and a treble clef ride the ribbons.',
         co='The same ribbons, finer and wider, with small notes. Aurora and low mist behind the sword.'),
    dict(name='Eclipse', set='BDBG5', one='BDBG15', on='B1 BD195 Eclipse staff (not approved; shaft version B)',
         cs='A black disc with a gold corona and rays hangs left of centre in a night sky. A large reflection lies in the floor.',
         co="The staff's head sits inside the black disc. Long fine rays; the corona is mirrored in the floor."),
    dict(name='Great organ', set='BDBG6', one='BDBG16', on='B2 BD191 Pride of lions hammer',
         cs='A wall of silver organ pipes between dark wood cases, lit warm from below, with haze above.',
         co='Closer on the pipes: gold and silver ranks in wood casework, lit from below.'),
    dict(name='Strings of light', set='BDBG7', one='BDBG17', on='B5 BD77 Harp great bow',
         cs='Vertical golden strings on a dark teal ground. Some are plucked and throw glints and sparks.',
         co='The same strings behind the bow, which has strings of its own.'),
    dict(name='Hall of candles', set='BDBG8', one='BDBG18', on='B3 BD197 Cathedral bell flail',
         cs='Hundreds of candle flames float in warm dark, near and far, and mirror in the floor.',
         co='A denser cloud of small flames behind the bell, a few candles close to the lens.'),
]
STAND_IN = ('The weapons in these pictures are stand-ins redrawn by the picture model from the approved pictures, not the designs. '
            'In the film the built models stand here.')
NAMED = [
    'Named: the windows in BDBG1 are plain coloured panes under a rosette; one repeated pane reads as a goblet. In BDBG11 they are soft and nothing in them can be read. '
    'Nothing is written on the curtains. The staff\'s shaft marks are redrawn differently in every picture (in BDBG2 the lowest reads as a capital A).',
    'Named: BDBG4 and BDBG14 carry music notes on the ribbons, BDBG4 also a treble clef at the lower left. They were asked for; this is the only idea with notes. '
    'Nothing else reads as writing. The staff\'s shaft marks are redrawn differently in every picture.',
    'Named: the staff\'s shaft marks are redrawn differently in every picture and none is version B\'s; in BDBG15 they are a curled mark, a crescent, '
    'three arcs under a dot and a plain diamond without legs. Nothing is written on the organ cases.',
    'Named: nothing in these four backgrounds reads as writing, a rune or an emblem. The staff\'s shaft marks are redrawn differently in every picture.',
]


def wrap(d, text, font, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out


def main():
    stamp = sys.argv[1]
    out = HERE + '/out'
    for f in glob.glob(out + '/*.jpg'): os.remove(f)
    pics = {}
    for i in IDEAS:
        for code, use in ((i['set'], 'behind the set'), (i['one'], 'behind one weapon')):
            im = Image.open(f'{HERE}/raw/{code}.png').convert('RGB')
            assert im.size == (2752, 1536), (code, im.size)
            im.save(f"{out}/{P} - Bardic backgrounds round 1 {code} {i['name']} {use} - 2752x1536.jpg", quality=90, subsampling=0)
            pics[code] = im.resize((PW, PH), Image.LANCZOS)
    W = 2 * PW + 3 * M
    made = []
    for n in range(4):
        pair = IDEAS[2 * n: 2 * n + 2]
        probe = ImageDraw.Draw(Image.new('RGB', (10, 10)))
        foot = wrap(probe, NAMED[n], F(23), W - 2 * M) + wrap(probe, STAND_IN, F(23), W - 2 * M)
        FOOT_H = 20 + len(foot) * FOOT_LINE + 16
        H = TITLE_H + 2 * (HEAD_H + PH + CAP_H) + FOOT_H
        assert H <= 2100, H
        s = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(s)
        d.text((M, 22), f'{P}  ·  Bardic backgrounds, round 1  ·  sheet {n + 1} of 4', font=FB(42), fill=INK)
        st = stamp
        d.text((W - M - d.textlength(st, font=F(25)), 34), st, font=F(25), fill=DIM)
        d.text((M, 82), 'New options in place of the music-note backgrounds. Left: behind the whole set. Right: the same idea behind one weapon. '
                        'Pick by code.', font=F(28), fill=DIM)
        y = TITLE_H
        for i in pair:
            d.rectangle([0, y, W, y + HEAD_H - 8], fill=BAND)
            d.text((M, y + 7), i['name'].upper(), font=FB(34), fill=GOLD)
            y += HEAD_H
            for k, (code, use, cap) in enumerate(((i['set'], 'Behind the whole set', i['cs']), (i['one'], 'Behind one weapon: ' + i['on'], i['co']))):
                x = M + k * (PW + M)
                s.paste(pics[code], (x, y))
                ty = y + PH + 12
                d.text((x, ty), code, font=FB(36), fill=INK)
                cw = d.textlength(code, font=FB(36))
                d.text((x + cw + 18, ty + 8), use, font=F(27), fill=AMBER if 'not approved' in use else GOLD)
                lines = wrap(d, cap, F(26), PW)
                assert len(lines) <= 2, (code, lines)
                for j, line in enumerate(lines):
                    d.text((x, ty + 48 + j * 34), line, font=F(26), fill=INK)
            y += PH + CAP_H
        fy = y + 14
        for j, line in enumerate(foot):
            d.text((M, fy + j * FOOT_LINE), line, font=F(23), fill=DIM)
        name = f"{P} - Bardic backgrounds round 1 {pair[0]['name']} and {pair[1]['name']} - {W}x{H}.jpg"
        s.save(f'{out}/{name}', quality=90, subsampling=0)
        made.append(name)
    json.dump({'stamp': stamp, 'sheets': made, 'ideas': IDEAS, 'named': NAMED, 'stand_in': STAND_IN}, open(out + '/sheets.json', 'w'), indent=1, ensure_ascii=False)
    for m in made: print(m, os.path.getsize(f'{out}/{m}') // 1024, 'KB')


if __name__ == '__main__':
    main()
