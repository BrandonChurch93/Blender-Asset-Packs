# TR287 Carousel charger war axe - side and back views - notes

Pilot of Stage 1, step 11 (side and back views as build aids). Written Friday Dec 4, 2026, 12:02 AM Mountain Time. Work started Thursday Dec 3, 11:42 PM Mountain Time.
These are build aids, not final pictures. Nothing was published, committed or pushed. Nothing outside `/home/user/workspace/mw/views/` was written.

Labels: MEASURED = a number or fact read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe side view - 2160x3840.png` (take `side_t4`)
- `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe back view - 2160x3840.png` (take `back_t2`)
- `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe front, side and back views - 3670x2076.jpg`
- Takes as they came from the picture model: `TR287/takes/`. Placed pictures, masks and records: `TR287/work/`. Scripts: `mw/views/tools/`.

## Method (the same for every take)

1. `make_refs.py`: the approved front picture reduced to 1152x2048 JPG; that was the only reference image sent.
2. One call per take: model nano_banana_pro, aspect 9:16, one reference image, prompt from `prompts.json`. Takes come back 1536x2752.
3. `place.py`: cut-out with `matte.cut_out` at its defaults, one scale factor for both directions so that the take's top and bottom rows land on the front's top and bottom rows, back view moved left-right to the best overlap with the mirrored front, side view placed with its lowest tenth on the front's axis column, ground painted 110,110,112.
4. `landmarks.py`: rows of landmarks found from the outline (widest or narrowest row of the part in a row window), front against side and back. `sheet.py`: out files and the three-view sheet.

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

Weapon height 3536 px (rows 149 to 3684 in the front). Scale factor: side 1.3983, back 1.3978 (MEASURED).

Back view against the mirrored front (MEASURED): overlap (intersection over union) **0.9708** with the back at its half-way outline and the front at "differs from the ground by more than 3 levels"; **0.9810** like for like. Against the front not mirrored: 0.4096. 61,546 px are only in the mirrored front (a thin rim all round, and the bite named below), 3,354 px only in the back view.

Landmarks (MEASURED; top and bottom are 0 by construction):

| landmark (found from the outline) | front row | side row | side off, % of height | back row | back off, % | width there: front / side / back, px |
|---|---|---|---|---|---|---|
| top ball top | 149 | 149 | +0.00 | 149 | +0.00 | - |
| top ball widest | 222 | 229 | +0.20 | 226 | +0.11 | 147 / 145 / 140 |
| collar under the ball widest | 400 | 394 | -0.17 | 398 | -0.06 | 296 / 214 / 287 |
| neck ring 1 widest | 2059 | 2060 | +0.03 | 2058 | -0.03 | 666 / 756 / 659 |
| neck ring 2 widest | 2150 | 2150 | +0.00 | 2144 | -0.17 | 634 / 628 / 626 |
| neck ring 3 widest | 2275 | 2274 | -0.03 | 2272 | -0.08 | 674 / 666 / 667 |
| grip top collar widest | 2664 | 2662 | -0.06 | 2672 | +0.23 | 187 / 181 / 183 |
| grip narrowest | 3008 | 2998 | -0.28 | 2984 | -0.68 | 147 / 144 / 145 |
| neck above the end bell narrowest | 3459 | 3461 | +0.06 | 3460 | +0.03 | 51 / 46 / 40 |
| end bell widest | 3569 | 3576 | +0.20 | 3574 | +0.14 | 234 / 225 / 222 |
| end bell bottom | 3684 | 3684 | +0.00 | 3684 | +0.00 | - |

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

## Prompts as sent

Prompt `side` (2154 characters), sent unchanged:

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The axe blade is a flat plate, so from this side it is seen edge-on as one thin vertical edge, mostly hidden behind the horse. The carousel horse's head, which looks to the right in image 1, now looks straight at the camera: its muzzle, both nostrils, both eyes and both ears are seen from the front, with the mane falling behind it and the bridle and reins with their small bells on both sides. The twisted gold pole with its ball on top, the gold collar rings, the striped grip and the bell at the bottom are round and as wide as in image 1. The ring of purple jester points with bells goes all the way round. The two ribbons still stream from the pole. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (2552 characters), sent unchanged:

> Image 1 shows one fantasy weapon from the front: a war axe whose head is a carousel horse's head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly in front of the horse's nose, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the horse's face. What this view shows: the weapon is a slim, upright, left-right symmetrical column. In the middle, from top to bottom: the gold ball, the twisted gold pole, the horse's head seen exactly from the front (the open mouth with teeth and tongue and both nostrils in the middle, the two glowing eyes left and right, the two ears and the forelock on top, the mane falling down behind on both sides, the purple bridle with gold studs on both cheeks, the reins with small gold bells hanging down both sides), then the three gold collar rings, the ring of purple jester points with bells seen all round, the red and black pole, the purple and black striped grip, and the round gold bell at the bottom. The axe blade is a flat plate; from this side it points straight away from the camera, behind the horse, so it is NOT seen as a fan shape: at most its thin dark steel edge shows as a narrow vertical strip straight behind the pole. Do not show the fan-shaped face of the blade with its gold stars. There is exactly one horse head. The two ribbons stream from the pole. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (2712 characters), sent unchanged:

> Image 1 shows one fantasy weapon from the front: a war axe whose head is a carousel horse's head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly in front of the horse's nose, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the horse's face. What this view shows: the weapon is a slim, upright, left-right symmetrical column. In the middle, from top to bottom: the gold ball, the twisted gold pole, the horse's head seen exactly from the front (the open mouth with teeth and tongue and both nostrils in the middle, the two glowing eyes left and right, the two ears and the forelock on top, the mane falling down behind on both sides, the purple bridle with gold studs on both cheeks, the reins with small gold bells hanging down both sides), then the three gold collar rings, the ring of purple jester points with bells seen all round, the red and black pole, the purple and black striped grip, and the round gold bell at the bottom. The axe blade is a flat plate; from this side it points straight away from the camera, behind the horse, so it is NOT seen as a fan shape: at most its thin dark steel edge shows as a narrow vertical strip straight behind the pole. Do not show the fan-shaped face of the blade with its gold stars. The engraving on the horse's chest and neck is the same small stars, curls and jester caps as in image 1; no fleur-de-lis, no coat of arms, no heraldic emblem. There is exactly one horse head. The two ribbons stream from the pole. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back` (1778 characters), sent unchanged:

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 180 degrees around the weapon's vertical long axis and now looks at the weapon exactly from behind. No perspective, no tilt. The outline of the weapon is the exact left-right mirror image of its outline in image 1, at the same scale and the same height in the picture: what is on the left in image 1 is on the right now. The long axis stays vertical, the top stays up, every part sits at the same height as in image 1. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The axe blade is now on the right and the horse's head looks to the left; the horse's far side has the same bridle, reins, small bells, mane and engraving as its near side. The blade's back face has the same gold inlay of stars as its front face. The twisted pole, the ribbons, the collar rings, the ring of purple jester points with bells, the striped grip and the bell at the bottom are all there. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back2` (2034 characters), sent unchanged:

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 180 degrees around the weapon's vertical long axis and now looks at the weapon exactly from behind. No perspective, no tilt. The outline of the weapon is the exact left-right mirror image of its outline in image 1, at the same scale and the same height in the picture: what is on the left in image 1 is on the right now. The long axis stays vertical, the top stays up, every part sits at the same height as in image 1. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The axe blade is now on the right and the horse's head looks to the left; the horse's far side has the same bridle, reins, small bells, mane and engraving as its near side. The blade's back face has the same gold inlay of stars as its front face. The twisted pole, the ribbons, the collar rings, the ring of purple jester points with bells, the striped grip and the bell at the bottom are all there. Spiral parts wind the same way as in image 1, because a screw thread looks the same from every side: the purple and black bands on the grip, the red and black bands on the pole and the twist of the gold pole slant the same way as in image 1, not mirrored. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `edge` (2485 characters), sent unchanged:

> Image 1 shows one fantasy weapon from the front: a war axe whose head is a carousel horse's head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands on the blade's side, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the cutting edge of the axe blade; the horse faces away from the camera. What this view shows: the weapon is a slim, upright, left-right symmetrical column. The axe blade is a flat plate that points straight at the camera, so it is seen exactly edge-on: one narrow vertical strip of dark steel in the middle of the picture, as tall as the blade is in image 1, a few times thinner than the pole is wide, with its sharp edge as a bright line down the middle and the two gold rims left and right of it. Do not show the fan-shaped face of the blade with its gold stars. Behind the blade, left and right of it, the back of the horse's head and neck: the gold and purple mane and the two ears; the horse's face is not seen. Above: the gold ball and the twisted gold pole with the two ribbons. Below: the three gold collar rings, the ring of purple jester points with bells seen all round, the red and black pole, the purple and black striped grip, and the round gold bell at the bottom. There is exactly one horse head and one blade. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.
