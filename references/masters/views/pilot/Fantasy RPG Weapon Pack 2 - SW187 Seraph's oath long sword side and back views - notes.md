# SW187 Seraph's oath long sword - side and back views - notes

Pilot of Stage 1, step 11 (side and back views as build aids). Written Friday Dec 4, 2026, 12:02 AM Mountain Time. Work started Thursday Dec 3, 11:42 PM Mountain Time.
These are build aids, not final pictures. Nothing was published, committed or pushed. Nothing outside `/home/user/workspace/mw/views/` was written.

Labels: MEASURED = a number or fact read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword side view - 2160x3840.png` (take `side_t1`)
- `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword back view - 2160x3840.png` (take `back_t1s`)
- `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword front, side and back views - 3670x2076.jpg`
- Takes as they came from the picture model: `SW187/takes/`. Placed pictures, masks and records: `SW187/work/`. Scripts: `mw/views/tools/`.

## Method (the same for every take)

1. `make_refs.py`: the approved front picture reduced to 1152x2048 JPG; that was the only reference image sent.
2. One call per take: model nano_banana_pro, aspect 9:16, one reference image, prompt from `prompts.json`. Takes come back 1536x2752.
3. `place.py`: cut-out with `matte.cut_out` at its defaults, one scale factor for both directions so that the take's top and bottom rows land on the front's top and bottom rows, back view moved left-right to the best overlap with the mirrored front, side view placed with its lowest tenth on the front's axis column, ground painted 110,110,112.
4. `landmarks.py`: rows of landmarks found from the outline (widest or narrowest row of the part in a row window), front against side and back. `sheet.py`: out files and the three-view sheet.

## Takes

MEASURED: 4 picture calls, 3 pictures (1 call failed with "h2 protocol error" and was sent again).

| take | prompt | reference | kept | why |
|---|---|---|---|---|
| side_t1 | `side` | front | yes | the only side take; it is a true edge-on view |
| back_t1 | `back` | front | yes (as `back_t1s`) | overlap with the mirrored front 0.9378, against 0.9090 for back_t2 |
| back_t2 | `back_m` | front flipped left to right | no | lower overlap (left wing's feathers shorter); but its pearl strings and wrap wind the right way, see faults |

`back_t1s` is back_t1 cut out again with one hand point (take pixel 775,640) in the top window of the blade, which the cut-out had left shut with the take's own grey in it (about 115,106,114). MEASURED: the point removed 7,188 pixels, all inside cols 1057-1091, rows 759-1014; nothing else changed.

## Numbers

Weapon height 3544 px (rows 148 to 3691 in the front). Scale factor of the takes: side 1.3976, back 1.4009 (MEASURED).

Back view against the mirrored front (MEASURED): overlap (intersection over union) **0.9378** with the back taken at its half-way outline and the front at "differs from the ground by more than 3 levels"; **0.9539** with both taken by that second rule (like for like). Against the front not mirrored: 0.8753. The front itself is not left-right symmetric (wings differ), so the mirror matters. Largest differences: the wings' feathers are drawn again and end a little short (70,812 px only in the mirrored front, 17,114 px only in the back view, before the window was opened).

Landmarks (MEASURED; top and bottom are 0 by construction, because the take is scaled to them):

| landmark (found from the outline) | front row | side row | side off, % of height | back row | back off, % | width there: front / side / back, px |
|---|---|---|---|---|---|---|
| blade tip (top) | 148 | 148 | +0.00 | 148 | +0.00 | - |
| ring 1 widest | 1778 | 1780 | +0.06 | 1774 | -0.11 | 751 / 747 / 746 |
| ring 2 widest | 2041 | 2042 | +0.03 | 2036 | -0.14 | 593 / 591 / 588 |
| ring 3 widest | 2284 | 2283 | -0.03 | 2280 | -0.11 | 403 / 396 / 395 |
| collar under the heart widest | 2856 | 2851 | -0.14 | 2864 | +0.23 | 151 / 145 / 147 |
| lower collar widest | 3534 | 3536 | +0.06 | 3542 | +0.23 | 150 / 144 / 143 |
| pearl widest | 3616 | 3623 | +0.20 | 3624 | +0.23 | 149 / 146 / 144 |
| pearl bottom | 3691 | 3691 | +0.00 | 3691 | +0.00 | - |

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

## Prompts as sent

Prompt `side` (1895 characters), sent unchanged:

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The blade and the two wings lie in one flat plane, so from the side the blade is one thin vertical edge and the two wings are thin and lie one behind the other, as high as in image 1. The three rings round the blade are level round hoops and are as wide as in image 1. The heart crystal is seen from its side. The grip, the collars and the pearl at the bottom are round and as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back` (1548 characters), sent unchanged:

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 180 degrees around the weapon's vertical long axis and now looks at the weapon exactly from behind. No perspective, no tilt. The outline of the weapon is the exact left-right mirror image of its outline in image 1, at the same scale and the same height in the picture: what is on the left in image 1 is on the right now. The long axis stays vertical, the top stays up, every part sits at the same height as in image 1. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The blade, the wings, the rings, the heart crystal, the wrapped grip and the pearl are all there. The strings of small pearls and the small stars wind on round the grip. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back_m` (1415 characters), sent unchanged:

> Image 1 is the front view of one fantasy weapon, already flipped left to right: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this weapon for a 3D modeller's turnaround sheet: the weapon seen exactly from behind. Seen from behind, the weapon has exactly the outline, the scale and the place in the picture that it has in image 1: keep that outline edge for edge, and show inside it the weapon's back face instead of its front face. No perspective, no tilt. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The blade, the wings, the rings, the heart crystal, the wrapped grip and the pearl are all there. The strings of small pearls and the small stars wind on round the grip. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.
