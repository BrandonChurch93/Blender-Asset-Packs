"""Writes the two notes files of the pilot (the wording below is the pilot's own findings; for another weapon write new findings,
the prompts and the landmark table are filled in from prompts.json and landmarks_out.json)."""
import json, sys
V = '/home/user/workspace/mw/views/'; P = json.load(open(V + 'prompts.json')); C = json.load(open(V + 'tools/landmarks.json'))
def table(code):
    L = json.load(open(V + code + '/work/landmarks_out.json')); o = ['| landmark (found from the outline) | front row | side row | side off, % of height | back row | back off, % | width there: front / side / back, px |', '|---|---|---|---|---|---|---|']
    for r in L['rows']:
        w = r['width']; ws = '-' if r['kind'] in ('top', 'bottom') else '%d / %d / %d' % (w['front'], w['side'], w['back'])
        o.append('| %s | %d | %d | %+.2f | %d | %+.2f | %s |' % (r['name'], r['row']['front'], r['row']['side'], r['side_off_pct'], r['row']['back'], r['back_off_pct'], ws))
    return '\n'.join(o), L['height_px']
def prompts(code, keys): return '\n\n'.join('Prompt `%s` (%d characters), sent unchanged:\n\n> %s' % (k, len(P[code][k]), P[code][k]) for k in keys)
HEAD = """# {code} {name} - side and back views - notes

Pilot of Stage 1, step 11 (side and back views as build aids). Written Friday Dec 4, 2026, {now} Mountain Time. Work started Thursday Dec 3, 11:42 PM Mountain Time.
These are build aids, not final pictures. Nothing was published, committed or pushed. Nothing outside `/home/user/workspace/mw/views/` was written.

Labels: MEASURED = a number or fact read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `{base} side view - 2160x3840.png` (take `{side}`)
- `{base} back view - 2160x3840.png` (take `{back}`)
- `{base} front, side and back views - 3670x2076.jpg`
- Takes as they came from the picture model: `{code}/takes/`. Placed pictures, masks and records: `{code}/work/`. Scripts: `mw/views/tools/`.

## Method (the same for every take)

1. `make_refs.py`: the approved front picture reduced to 1152x2048 JPG; that was the only reference image sent.
2. One call per take: model nano_banana_pro, aspect 9:16, one reference image, prompt from `prompts.json`. Takes come back 1536x2752.
3. `place.py`: cut-out with `matte.cut_out` at its defaults, one scale factor for both directions so that the take's top and bottom rows land on the front's top and bottom rows, back view moved left-right to the best overlap with the mirrored front, side view placed with its lowest tenth on the front's axis column, ground painted 110,110,112.
4. `landmarks.py`: rows of landmarks found from the outline (widest or narrowest row of the part in a row window), front against side and back. `sheet.py`: out files and the three-view sheet.
"""
import subprocess
now = subprocess.check_output('TZ=America/Boise date "+%-I:%M %p"', shell=True).decode().strip()
BODY = {}
BODY['SW187'] = """
## Takes

MEASURED: 4 picture calls, 3 pictures (1 call failed with "h2 protocol error" and was sent again).

| take | prompt | reference | kept | why |
|---|---|---|---|---|
| side_t1 | `side` | front | yes | the only side take; it is a true edge-on view |
| back_t1 | `back` | front | yes (as `back_t1s`) | overlap with the mirrored front 0.9378, against 0.9090 for back_t2 |
| back_t2 | `back_m` | front flipped left to right | no | lower overlap (left wing's feathers shorter); but its pearl strings and wrap wind the right way, see faults |

`back_t1s` is back_t1 cut out again with one hand point (take pixel 775,640) in the top window of the blade, which the cut-out had left shut with the take's own grey in it (about 115,106,114). MEASURED: the point removed 7,188 pixels, all inside cols 1057-1091, rows 759-1014; nothing else changed.

## Numbers

Weapon height {H} px (rows 148 to 3691 in the front). Scale factor of the takes: side 1.3976, back 1.4009 (MEASURED).

Back view against the mirrored front (MEASURED): overlap (intersection over union) **0.9378** with the back taken at its half-way outline and the front at "differs from the ground by more than 3 levels"; **0.9539** with both taken by that second rule (like for like). Against the front not mirrored: 0.8753. The front itself is not left-right symmetric (wings differ), so the mirror matters. Largest differences: the wings' feathers are drawn again and end a little short (70,812 px only in the mirrored front, 17,114 px only in the back view, before the window was opened).

Landmarks (MEASURED; top and bottom are 0 by construction, because the take is scaled to them):

{table}

- Largest offset in the side view: 0.20 % of the height (pearl widest). Largest in the back view: 0.23 %.
- Round parts, front / side (MEASURED): ring 1 751 / 747 px, ring 2 593 / 591, ring 3 403 / 396, collar under the heart 151 / 145, lower collar 150 / 144, pearl 149 / 146, grip at row 3200 137 / 126 and at row 3400 147 / 132 (side up to 10 % thinner on the lower grip), at row 3000 143 / 150.
- By eye on ruled strips, good to about 15 px (0.4 %): heart crystal rows about 2610-2800 in front and side.

Ground and canvas (MEASURED): both PNG 2160x3840, RGB, no alpha. Farther than 8 px from the weapon's outline every pixel is exactly 110,110,112 (0 off). Next to the outline there is a soft blended edge: 44,902 px (side) and 106,442 px (back) are not exactly the ground colour, the farthest 6.4 px and 6.8 px outside the half-way outline. The takes are enlarged 1.4 times, so the pictures are softer than the front.

## Thickness (side view)

- Blade: front 204-208 px wide, side 86 px thick (MEASURED), that is 41 % of its width. STATED: the picture model's guess, and thick for a flat blade; read it as "thin, lens section", not as a measure.
- Wings: seen edge-on, both in the blade's plane, one stack 112 px thick at rows 2450-2550 (MEASURED). STATED: believable (flat wings), thickness is a guess.
- Rings: level hoops, same widths as the front (above). Believable.
- Heart crystal: drawn as a round faceted stone that stands out about 110 px to each side of the axis (MEASURED left half 104-113 px at rows 2650-2750). STATED: made up; the front shows a heart in a frame and says nothing about how far it stands out. The modeller decides.
- Grip, collars, pearl: round, widths as above. Believable.

## Faults

- Side view: a pink flare beside the crystal on the right is in the picture and in the cut-out (MEASURED: at rows 2696-2744 the outline reaches 153-179 px right of the axis against 106-113 px left). It is an effect, not a part. The prompt forbade flares.
- Side view: the heart crystal's depth is invented (above). The wings' feather layout edge-on is invented.
- Back view: it is the front drawn again and flipped; it shows no back of its own. Feathers differ in small ways from the front. The strings of pearls and the satin wrap wind the mirrored way, which is wrong: a spiral seen from behind slants the same way as from the front. back_t2 has them the right way.
- Back view: ring 1 passes in front of the blade with its upper rim; in the front the lower rim is in front. STATED: do not read a tilt from it.
- Back view, invented (the front cannot show it): the whole back face - blade back with the same pink core and windows, heart crystal the same from behind, wing backs feathered like the fronts, stars on the grip's far side.
- Real writing, runes, emblems: none seen at full size in either view (plain five-point stars, heart, wings, as in the front). MEASURED by eye.

## Verdict

- Side view: **usable with named cautions** - heights and round widths agree with the front to 0.2 % and a few px; ignore the flare; blade thickness and crystal depth are guesses.
- Back view: **usable with named cautions, but adds nothing** over the front flipped in Blender; spirals are wrong-handed.

## Cost

MEASURED: 4 calls. STATED (not timed apart, the two weapons were worked in turns): about 9 minutes of the 23.
"""
BODY['TR287'] = """
## Takes

MEASURED: 8 picture calls, 8 pictures.

| take | prompt | kept | why |
|---|---|---|---|
| side_t1 | `side` | no | not a side view: the front view again with a second horse head set into it |
| side_t2 | `side2` | no | a usable side view, but the engraving on the chest reads as a plain fleur-de-lis |
| side_t3 | `side2` | no | two horse heads |
| side_t4 | `side3` | yes | one head seen from the front, slim column; chest engraving reads as a jester face rather than a fleur-de-lis |
| back_t1 | `back` | no | overlap 0.9672, a little under back_t2 |
| back_t2 | `back` | yes | overlap 0.9708, the highest |
| back_t3 | `back2` | no | the sentence on spirals did not help (bands still mirrored), ribbons changed, overlap 0.9567 |
| edge_t1 | `edge` | no, extra test | view from the blade's side to read the blade's thickness: came back as a ghosted mix of the front view and an edge-on view; not usable |

All with the reduced front picture as the only reference image.

## Numbers

Weapon height {H} px (rows 149 to 3684 in the front). Scale factor: side 1.3983, back 1.3978 (MEASURED).

Back view against the mirrored front (MEASURED): overlap (intersection over union) **0.9708** with the back at its half-way outline and the front at "differs from the ground by more than 3 levels"; **0.9810** like for like. Against the front not mirrored: 0.4096. 61,546 px are only in the mirrored front (a thin rim all round, and the bite named below), 3,354 px only in the back view.

Landmarks (MEASURED; top and bottom are 0 by construction):

{table}

- Largest offset in the side view: 0.28 % of the height (grip narrowest, a shallow waist, so that row is soft); the rest 0.20 % or less. Largest in the back view: 0.68 % (the same soft row), the rest 0.23 % or less.
- Round parts, front / side (MEASURED): top ball 147 / 145 px, neck ring 2 634 / 628, neck ring 3 674 / 666, pole at row 2560 124 / 120, grip top collar 187 / 181, grip waist 147 / 144, neck above the end bell 51 / 46, end bell 234 / 225 (4 % narrower), twisted gold pole at rows 480-600 87-89 / 80-81 (about 9 % thinner). Neck ring 1 reads 666 / 756 because in the side view bells hang in front of its ends; the collar under the ball reads 296 / 214 at the found rows because in the front a ribbon end joins the run at row 400; at row 380, clear of the ribbon, the front is 220.
- By eye on ruled strips, good to about 15 px (0.4 %): eyes front about row 1235, side about 1230; mouth front about 1400-1500, side about 1380-1480; top of the mane front about 985, top of the forelock side about 960; lowest bells of the jester collar about 2500-2540 in both.

Ground and canvas (MEASURED): both PNG 2160x3840, RGB, no alpha. Farther than 8 px from the outline every pixel is exactly 110,110,112 (0 off). Soft blended edge next to the outline: 60,424 px (side) and 102,572 px (back) not exactly the ground colour, the farthest 7.4 px and 6.8 px outside the half-way outline. The takes are enlarged 1.4 times, so the pictures are softer than the front.

## Thickness (side view)

- Axe blade: **not shown at all.** STATED: from the right-hand side the blade points away from the camera and sits behind the head and the collar, which are wider than a plate is thick, so a true view hides it too. Blade thickness is UNKNOWN from this view. One extra take from the blade's side (edge_t1) failed.
- Horse head: 444-516 px wide at rows 1300-1450, chest 691 px at row 1780 with mane and bells (MEASURED). STATED: believable against the round neck rings (634-674 px in the front) just below; the head's exact width is the model's guess, the front cannot check it.
- Jester collar, neck rings, poles, grip, end bell: round, widths as above. Believable.
- Ribbons: drawn as a left-right pair (452-545 px across against 585-690 in the front). STATED: made up; the front does not fix where the ribbons go in depth.

## Faults

- Side view: a small dark spike right of the forelock, about rows 950-1000, off the axis. Made up; it is not the blade (the blade lies on the axis plane). Do not build it.
- Side view: engraving on the chest front is invented: a jester face under a three-point cap, with small stars. The cap's shape is close to a **fleur-de-lis**, a real heraldic emblem (in side_t2 it is a plain fleur-de-lis; the wording "no fleur-de-lis" made it less so, not gone). The front's own notes already name a jester face near the neck base as close to a theatre comedy mask. Take engraving from the front only.
- Side view: the reins hang as two strings of bells down the chest front; in the front they run along the neck's side. The forelock is drawn as a gold crest. Both the model's reading.
- Side view and both views: the end bell's slot faces the camera in the front, the side and the back; that cannot all be true. Take it from the front.
- Back view: it is the front drawn again and flipped. The grip's purple and black bands (and the pole's bands) slant the mirrored way, which is wrong for a spiral. One more take with a sentence on spirals (back_t3) did not mend it.
- Back view: a bite in the steel bevel at the blade's upper point, about cols 1668-1695, rows 1055-1082 (MEASURED, at least 474 px missing against the mirrored front) and a ragged edge about 60 px along beside it (by eye). Seen at full size: the take is whole there; the cut-out took it, because the steel is close to the ground's grey. `k_doubt` 3 instead of 8 did not mend it; a hand outline (`keep_polys`) would.
- Back view, invented (the front cannot show it): the blade's back face with the same gold star inlay; the horse's far cheek, bridle, rosette, reins, bells and mane as copies of the near side; the engraving of the near side mirrored, jester caps and the face at the neck base included. Whether the mark the front notes read as "Z" or "7" is repeated: UNKNOWN, not found at this look.
- Real writing or runes: none seen at full size.

## Verdict

- Side view: **usable with named cautions** for the head's front, the heights and the round parts (0.3 % and a few px); it gives nothing on the blade's thickness; do not build the spike; no engraving from it.
- Back view: **usable with named cautions, but adds nothing** over the front flipped in Blender; bands wrong-handed; one bite in the blade's edge.

## Cost

MEASURED: 8 calls. STATED (not timed apart): about 14 minutes of the 23.
"""
for code in ('SW187', 'TR287'):
    c = C[code]; base = 'Fantasy RPG Weapon Pack 2 - %s %s' % (code, c['name']); t, H = table(code)
    keys = {'SW187': ['side', 'back', 'back_m'], 'TR287': ['side', 'side2', 'side3', 'back', 'back2', 'edge']}[code]
    s = HEAD.format(code=code, name=c['name'], now=now, base=base, side=c['side'], back=c['back']) + BODY[code].replace('{table}', t).replace('{H}', str(H)) + '\n## Prompts as sent\n\n' + prompts(code, keys) + '\n'
    open(V + code + '/out/' + base + ' side and back views - notes.md', 'w').write(s); print(code, len(s))
