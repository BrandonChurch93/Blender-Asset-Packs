# SW187 Seraph's oath long sword - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 1:28 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword side view - 2160x3840.png` (take `side_t1m`)
- `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword final picture - 2160x3840.png`
- Takes: `SW187/takes/`. Placed pictures, masks, records: `SW187/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/SW187.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| back_t1 | SW187_back_t1.png | 1.4009 | 148-3691 | 345-1813 |
| back_t1s | SW187_back_t1.png | 1.4009 | 148-3691 | 345-1813 |
| back_t2 | SW187_back_t2.png | 1.3982 | 148-3694 | 336-1803 |
| side_t1 | SW187_side_t1.png | 1.3976 | 148-3691 | 712-1458 |
| side_t1m | SW187_side_t1.png | 1.3976 | 148-3691 | 712-1458 |

Hand mends of `side_t1m` (MEASURED; done after placing, the take itself is unchanged):
- flare right of the heart gem cut: rows 2655-2772, right of the left outline mirrored about col 1086 (+2 px); 2883 weapon-mask px set to ground

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side` | yes, as `side_t1m` | a true side view at the first call: blade edge-on, three rings as open ovals seen from a little above with the ground showing through each (put right after the second look, 1:13 AM MT; the line said "three rings edge-on as bars"), wings folded to one stack, pearl strings and wrap in place. `side_t1m` is the same take with the pink flare right of the heart gem cut away by hand (`SW187/mend_flare.py`). |
| back_t1 | `back` (pilot) | no | pilot back take, dropped by decision: it is the front flipped left to right (MEASURED in the pilot), pearl strings and wrap spiral wrong-handed. Not an out file. |
| back_t2 | `back2` (pilot) | no | pilot back take, dropped: again the front flipped. Not an out file. |

One further pilot call returned no picture. Back views by the picture model are dropped for the whole pack; the back column of the sheet is the approved front mirrored by script.

Hand mend (MEASURED): in rows 2655 to 2772 everything right of the gem block's left outline mirrored about column 1086 (+2 px) was set back to ground; 2,883 weapon-mask pixels. Before: outline 154 to 179 px right of the axis at rows 2696, 2720, 2744 against 109 to 114 left. After: 119 to 126 right against 109 to 114 left (the axis column 1081 sits about 5 px left of the block's middle). The mirror line was chosen because the rows just above and below the flare agree left and right to 1 to 2 px. STATED: the cut follows the left outline, not a drawn right outline; the gem here is made up anyway (see below).

## Numbers

Weapon length 3540 px (rows 148 to 3687 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| blade tip (top) | end, set by placing | 148 | 145 | -0.08 | - | - | ok |
| ring 1 widest | from the outline | 1780 | 1782 | +0.06 | 750 / 750 | +0.0 % | ok |
| ring 2 widest | from the outline | 2042 | 2042 | +0.00 | 592 / 593 | +0.2 % | ok |
| ring 3 widest | from the outline | 2286 | 2283 | -0.08 | 401 / 400 | -0.2 % | ok |
| collar under the heart widest | from the outline | 2857 | 2854 | -0.08 | 149 / 148 | -0.7 % | ok |
| lower collar widest | from the outline | 3533 | 3536 | +0.08 | 149 / 151 | +1.3 % | ok |
| pearl widest | from the outline | 3615 | 3618 | +0.08 | 149 / 149 | +0.0 % | ok |
| pearl bottom | end, set by placing | 3687 | 3691 | +0.11 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset -0.08 % (ring 3 widest). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 43968 px not exactly the ground colour, reaching 6.4 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

MEASURED from `profile.py` (px in the 2160x3840 picture), front width / side thickness:

- Blade, rows 740 to 1640: 203 to 205 wide / 88 to 90 thick. STATED: too thick for a flat sword blade seen edge-on (about 0.44 of its width); the picture model's guess. Build the blade thin from the front's bevel lines, not from this number.
- Blade towards the tip: rows 240, 340, 440, 540: 70, 122, 158, 181 wide / 47, 72, 81, 82 thick.
- Three rings: drawn as open ovals seen from a little above, as in the front, not as bars. The ground shows through each, left and right of the blade: exact-ground patches at rows 1763 to 1791, 2029 to 2051 and 2276 to 2287 (MEASURED by the second look; my own count of the same patches gives rows 1764 to 1790, 2030 to 2049 and 2276 to 2286). (put right after the second look, 1:13 AM MT; the line said "seen edge-on as bars"). Their heights and widths are right (see Numbers): 750/750, 592/593, 401/400 px. The tube thickness of a ring in the side view was not measured on its own: UNKNOWN. The second look says it can be read where a ring stands free of the blade.
- Wings: in the front up to 1,435 px across (row 2140); in the side view one stack 107 to 119 px thick (rows 2140 to 2540). STATED: believable as folded feather layers; the count of layers is the model's.
- Heart gem block, row 2740: 614 wide in the front / 231 thick in the side view. The side view shows a round faceted stone standing out about 110 px on each side of the block: made up (the front shows one heart-shaped gem face; nothing says there is a second on the back).
- Grip, rows 3140, 3240, 3340, 3440: 135, 133, 146, 135 wide / 131, 130, 144, 143 thick (side -3 % to +6 % of the front). Gated collars 149/148 and 149/151, pearl 149/149. Build the grip round at the front's width.

## Faults

- Pink flare right of the heart gem, rows about 2662 to 2768: the picture model drew a haze beside the glowing gem although the prompt forbids it. Cut away by hand in `side_t1m` (see Takes). A bright glow spot stays on the metal just inside the right outline, about row 2725, col 1165: it is light, not a part.
- Heart gem drawn as a round faceted stone on both sides (rows about 2600 to 2790): invented depth and invented second gem. Do not build from it.
- Blade about 89 px thick: too thick (see Thickness).
- Grip at row 3440 is 143 px in the side view against 135 in the front (+6 %); not a gated landmark. Take the front's width.
- Cut-out: nothing bitten or shut found at full size. Soft edge as in Numbers.
- Marks: no real writing, real rune or real emblem seen at full size in the side view.
- The grip is the front again: the wrap, both pearl strings and the star charms sit at the same places and slant the same way as in the front (by eye, second look). So the side view does not show where the stars and pearls lie a quarter turn round the grip. (put right after the second look, 1:13 AM MT)
- Two blue specks on the blade's right edge, rows 310 to 315 and 322 to 326, cols 1115 to 1117: 29 px in all by the second look's test, 26 px by my own test at the same rows and columns (MEASURED both). The front has no blue pixel by either test (MEASURED). A colour fault of the take; do not build from it. (put right after the second look, 1:13 AM MT)

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The pearl strings round the grip: a spiral keeps its hand when seen from behind; the flipped picture shows it wrong-handed.
- The satin wrap on the grip and its stitched seam: same. Whether the seam runs all the way round is UNKNOWN.
- The order in which the three rings and the blade overlap: in the flipped picture the ring passes in front of the blade where, from behind, it would pass behind (and the other way round).
- The heart gem and its setting: the front shows one gem face. Whether the back has a gem, a plain plate or the same heart is not known from any picture: UNKNOWN, a design choice for Brandon or the modeller.
- The feather layering of the wings: front layers lie over back layers; the flipped picture keeps the front's order.
- Anything engraved or inlaid on the blade, rings or collars: take it from the front only; a flipped mark is a different mark.
- The small gold star charms on the grip (front rows about 3010 to 3050 and 3330 to 3370, by eye, second look): which side of the grip each hangs on. The flipped picture puts each on the other side. (put right after the second look, 1:13 AM MT)

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure. Here: blade 88 to 90 px, wing stack 107 to 119 px.
- Depth of gems and of anything set into a face: made up. Here: the round stone on each side of the heart block.
- All engraving and marks in the side view: invented; take engraving from the front only.
- Nothing is hidden in this view; the opposite side (90 degrees left) was not made, because the sword is the same on both edges in the front.
- The tube thickness of the three rings: UNKNOWN (not measured on its own). (put right after the second look, 1:15 AM MT; the line said "bar thickness"; the rings are open ovals, not bars)

## Verdict

Usable with named cautions. Heights of all parts and widths of the round parts agree with the front (largest offset 0.11 % of the length, at the bottom end; largest round-width offset +1.3 %). Cautions: blade thickness and gem depth are made up; the flare was cut by hand along a mirrored outline.

## Cost

Picture calls (MEASURED): 4 in the pilot (1 side, 2 back, 1 that returned no picture); 0 new calls for this redo. Redo in the new format: 12:19 to 12:24 AM Mountain Time, Dec 4 (from the clock; it includes the re-measure after the width fix in the tools).

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1895 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The blade and the two wings lie in one flat plane, so from the side the blade is one thin vertical edge and the two wings are thin and lie one behind the other, as high as in image 1. The three rings round the blade are level round hoops and are as wide as in image 1. The heart crystal is seen from its side. The grip, the collars and the pearl at the bottom are round and as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back` (1548 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 180 degrees around the weapon's vertical long axis and now looks at the weapon exactly from behind. No perspective, no tilt. The outline of the weapon is the exact left-right mirror image of its outline in image 1, at the same scale and the same height in the picture: what is on the left in image 1 is on the right now. The long axis stays vertical, the top stays up, every part sits at the same height as in image 1. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The blade, the wings, the rings, the heart crystal, the wrapped grip and the pearl are all there. The strings of small pearls and the small stars wind on round the grip. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back_m` (1415 characters):

> Image 1 is the front view of one fantasy weapon, already flipped left to right: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this weapon for a 3D modeller's turnaround sheet: the weapon seen exactly from behind. Seen from behind, the weapon has exactly the outline, the scale and the place in the picture that it has in image 1: keep that outline edge for edge, and show inside it the weapon's back face instead of its front face. No perspective, no tilt. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The blade, the wings, the rings, the heart crystal, the wrapped grip and the pearl are all there. The strings of small pearls and the small stars wind on round the grip. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back2` (1750 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 180 degrees around the weapon's vertical long axis and now looks at the weapon exactly from behind. No perspective, no tilt. The outline of the weapon is the exact left-right mirror image of its outline in image 1, at the same scale and the same height in the picture: what is on the left in image 1 is on the right now. The long axis stays vertical, the top stays up, every part sits at the same height as in image 1. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The blade, the wings, the rings, the heart crystal, the wrapped grip and the pearl are all there. The strings of small pearls and the small stars wind on round the grip. Spiral parts wind the same way as in image 1, because a screw thread looks the same from every side: the satin wrap on the grip and the strings of pearls slant the same way as in image 1, not mirrored. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By trickster_b_worker, Dec 4, 2026, 1:05 AM Mountain Time.
Looked at: side view in 4 pieces at 100 % (rows 120 to 3650) and its last rows; approved front in 2 pieces at 50 %; a star of both at 250 %, the blade's right edge at 600 %; findings.md.

### Marks
- Small gold five-pointed stars hang on the grip, one point up: side view at about rows 2975 to 3025 (col about 1080) and 3370 to 3420 (col about 1050), with two more seen from their edge at about rows 2970 to 3040 and 3320 to 3370. The approved front has the same stars (about rows 3010 to 3050 and 3330 to 3370). A plain five-pointed star, not in a ring, no other sign with it; I read it as a plain star charm, not as an emblem. Named here because the notes do not name it. No writing, rune or number found.

### Not named in the notes
- Two blue specks on the blade's right edge: rows 310 to 315 and 322 to 326, cols 1115 to 1117, 29 px in all, colour about RGB 53,75,127 (MEASURED). The front has no blue pixel at all (MEASURED, same test). A colour fault of the take; do not build from it.
- The grip is the front again: wrap, both pearl strings and the stars sit at the same places and slant the same way as in the front (by eye). So the side view does not show where the stars and pearls lie a quarter turn round the grip.
- Ground: no haze, speck or wrong hole found beyond the above. MEASURED: no bit apart from the main shape; the exact-ground patches inside the outline are the openings of the three rings.

### Notes that are wrong
- "three rings edge-on as bars" (Takes) and "seen edge-on as bars" (Thickness): they are drawn as open ovals seen from a little above, as in the front, with the ground showing through each (MEASURED: exact-ground patches at rows 1763 to 1791, 2029 to 2051 and 2276 to 2287, left and right of the blade). That is right for level rings round the blade, but they are not bars. The tube thickness of a ring can be read where it stands free of the blade.

### Do-not-mirror list
- Missing: the star charms (which side of the grip each hangs on). Otherwise complete.

Verdict: notes need the lines above (blue specks, grip is the front again, the rings' wording, stars).

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- NAMED: the small gold five-pointed star charms on the grip (front and side) read as plain stars, no ring, no other sign.
- The two blue specks on the blade's right edge (rows 310 to 326, cols 1115 to 1117, 29 px) stay in the picture, named: a colour fault of the take. Do not build from them.
- The wrong wording about the three rings and the missing star charms are put right in the notes above.

<!-- second look: end -->
