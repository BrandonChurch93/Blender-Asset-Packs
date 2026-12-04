# Bardic backgrounds, round 2: BDBG4 Aurora of song with a stronger aurora (BDBG4A, BDBG4B)

December 4, 2026, 1:06 PM Mountain Time. Made by the Building chat on Brandon's word of December 4, 2026, 12:53 PM Mountain Time (in `../README.md`): BDBG4 behind the whole Bardic set, the floor reflections kept, the aurora "a little bit cooler".

Two strengths of that one change. They are options for the film, not final pictures; neither is picked. BDBG4 itself is unchanged in `../bardic-round-1/`.

## What is here

- `Fantasy RPG Weapon Pack 2 - Bardic backgrounds round 2 BDBG4 Aurora of song as picked and two stronger auroras - 2628x2100.jpg`: BDBG4 as picked beside both, the bottom strip of each (the floor), what was measured and what was seen. Labels are drawn in code.
- `... BDBG4A Aurora of song smaller step - 2752x1536.jpg` and `... BDBG4B Aurora of song larger step - 2752x1536.jpg`: the two pictures (JPEG copies; the PNGs are on the Building chat's disk under `mw/bdbg2/raw/`).
- `tools/`: `prompts.py` and `prompts.json` (both prompts as sent; there the two are called "Stronger aurora" and "Aurora storm"), `drift.py` and `drift.json` (the measurement), `make_sheet.py` and `sheet.json` (the sheet).

| Code | Step | What is in the picture |
|---|---|---|
| BDBG4 | As picked | Five ribbons with small notes cross a starry sky. A faint aurora hangs on the right. |
| BDBG4A | Smaller | Two tall green and teal curtains with blue-violet tops hang across the sky. |
| BDBG4B | Larger | Rayed emerald, teal and violet curtains fill the sky, with a burst of rays high in the middle. |

## How they were made

- Picture model `nano_banana_pro`, 16:9, 2752x1536, one take each, no repeat. BDBG4 was the one picture given to the model; the prompt asks it to change only the aurora and to keep the weapons, the ribbons, the notes, the clef, the stars, the mist and the floor reflections.
- "Cooler" is read as better looking, not as colder in colour. Both versions are also colder in colour than BDBG4, whose faint aurora is partly gold.
- The cloth look of BDBG4A follows from my own wording: its prompt asked for curtains "like folded drapery". It was kept as it came (one take).

## Checked

MEASURED by code (`tools/drift.py`, against BDBG4):

- No weapon moved: 0 px, all six, in both (phase correlation of the edges inside each weapon's box).
- Sky outside the weapons, mean colour change of 255: 28.1 in BDBG4A, 46.3 in BDBG4B. B is the larger change.
- Floor (rows 1310 to 1536), mean red, green, blue of 255: 38.7, 38.8, 43.5 in BDBG4; 49.0, 66.3, 65.0 in BDBG4A; 45.4, 73.8, 75.2 in BDBG4B.
- Inside the weapons (their masks shrunk by 8 px), mean colour change of 255: 9.7 to 20.0 in BDBG4A, 9.8 to 21.1 in BDBG4B. The stand-in weapons were redrawn in light and fine detail in both.

MEASURED by eye (the whole pictures at half size, then full-size crops of all three side by side):

- The seven music notes (one a beamed pair) and the treble clef are in the same places and the same shapes in both. None added, none lost.
- The five ribbons run on the same path in both. The six weapons are whole and in slot order.
- The floor still mirrors the ribbons, the clef and the weapons in both, and now the aurora too.
- BDBG4A reads partly as hanging cloth: smooth sheets with bright folded hems near the floor, and one hard straight edge at the upper right where a curtain ends.
- BDBG4B reads as northern lights: fine upright rays with soft edges, a burst of rays high in the middle with violet and magenta.
- The hammer's head and the hand cannon were compared in full-size crops: the same designs in all three, with cooler light on their edges in A and B. Fine detail is redrawn each time: the white ornament on the drum and the small inlay on the hand cannon's grip differ from picture to picture.

Named:

- All three carry the seven music notes and the treble clef that the round 1 prompt asked for.
- The bell's band of small raised notes belongs to the approved bell (B3 BD197). It is redrawn a little differently in each picture.
- The staff's shaft marks are redrawn stand-ins about 20 px tall and are not version A's or version B's. In BDBG4 the third reads like a small letter E. In BDBG4A and BDBG4B they are a ring over a bar, a crescent, a ring over a bar and a plain oval that can read as a zero or the letter O.
- The small dark spiked shape on the bottom edge under the bell is the floor reflection of the flail's spiked ball. It is in all three.
- Nothing else reads as writing, a rune or an emblem.

UNKNOWN: how either looks in motion, and how it would be made for the film. That is film planning, which is not open.

## The Building chat's lean

BDBG4B, because it reads as an aurora and BDBG4A reads partly as cloth. B is a larger change than "a little bit"; a step between the two can be made if he wants one. The pick is Brandon's.
