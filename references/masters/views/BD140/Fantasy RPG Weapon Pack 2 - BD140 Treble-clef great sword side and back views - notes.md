# BD140 Treble-clef great sword - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 12:25 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - BD140 Treble-clef great sword side view - 2160x3840.png` (take `side_t2`)
- `Fantasy RPG Weapon Pack 2 - BD140 Treble-clef great sword front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - BD140 Treble-clef great sword final picture - 2160x3840.png`
- Takes: `BD140/takes/`. Placed pictures, masks, records: `BD140/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/BD140.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t1 | BD140_side_t1.png | 1.4002 | 150-3687 | 1024-1238 |
| side_t2 | BD140_side_t2.png | 1.3997 | 150-3687 | 1024-1239 |
| side_t3 | BD140_side_t3.png | 1.3986 | 150-3687 | 1027-1242 |
| side_t4 | BD140_side_t4.png | 1.3997 | 150-3688 | 1026-1240 |
| side_t5 | BD140_side_t5.png | 1.3997 | 150-3688 | 1026-1237 |

## Takes

All numbers here are from `landmarks.py` as changed at 12:23 AM (front and side both measured on the picture's own pixels). MEASURED.

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side` | no | a side view: blade edge-on, clef not seen as a clef. Fails the gate: neck under the lower collar 77 / 68 px (-11.7 %), tassel head band 59 / 51 px (-13.6 %). The cut-out also set the dim half of the blade's edge to ground (rows 440 to 1480). |
| side_t2 | `side2` | yes, though it FAILS the gate | a side view: blade edge-on and whole, clef as brass plates in front of and behind the blade and grip. One fail: tassel skirt at its widest 109 / 117 px (+7.3 %). Kept because it is the only take with one fail and that fail is on the soft, free-hanging tassel, and because the clef lies on both sides of the blade, as the front shows. |
| side_t3 | `side2` | no | neck 77 / 70 px (-9.1 %), tassel head band 59 / 51 px (-13.6 %). The clef is drawn on one side of the blade only (right of the axis), which the front speaks against: there the strands cross in front of the blade foot and the grip. |
| side_t4 | `side3` | no | `side3` is `side2` with one more sentence on the neck's width. Neck 77 / 72 px (-6.5 %), tassel head band 59 / 52 px (-11.9 %) and 20 rows low (+0.57 %). |
| side_t5 | `side2` | no | neck 77 / 71 px (-7.8 %), tassel head band 59 / 53 px (-10.2 %), tassel skirt 109 / 116 px (+6.4 %). |

No take passed the gate; the cap of 5 calls is used up. `side_t1`, `side_t3`, `side_t4` and `side_t5` were gated with `side_t2`'s by-eye rows for the clef top and grip top, so only their width lines count.

## Numbers

Weapon length 3536 px (rows 151 to 3686 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| blade tip (top) | end, set by placing | 151 | 146 | -0.14 | - | - | ok |
| clef top | by eye, good to about 15 px | 1472 | 1464 | -0.23 | - | - | ok |
| grip top (lower edge of the upper collar) | by eye, good to about 15 px | 2212 | 2213 | +0.03 | - | - | ok |
| neck under the lower collar narrowest | from the outline | 2755 | 2760 | +0.14 | 77 / 74 | -3.9 % | ok |
| ball widest | from the outline | 2868 | 2870 | +0.06 | 216 / 218 | +0.9 % | ok |
| bead on the cord widest | from the outline | 3156 | 3159 | +0.08 | 67 / 67 | +0.0 % | ok |
| tassel head band narrowest | from the outline | 3194 | 3198 | +0.11 | 59 / 60 | +1.7 % | ok |
| tassel skirt widest (upper half) | from the outline | 3364 | 3373 | +0.25 | 109 / 117 | +7.3 % | FAIL |
| tassel bottom | end, set by placing | 3686 | 3688 | +0.06 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **FAIL**. Largest offset +0.25 % (tassel skirt widest (upper half)). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - BD140 Treble-clef great sword side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 31071 px not exactly the ground colour, reaching 6.7 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

MEASURED from `profile.py` (12:23 AM version) on `side_t2`, px in the 2160x3840 picture, front width / side thickness (outer edge to outer edge):

- Blade, rows 200, 300, 400, 600, 800, 1000, 1200, 1400: 81, 161, 213, 233, 245, 256, 265, 277 wide / 24, 41, 51, 54, 59, 60, 65, 71 thick. STATED: about a quarter of the width, too thick for a flat blade seen edge-on, and it differs from take to take (rows 400 to 1400: 45 to 48 px in `side_t3`, 46 to 77 px in `side_t4`, 48 to 61 px in `side_t5`). The picture model's guess. Build the blade thin from the front's bevel lines.
- Treble clef, rows 1472 to 2740: up to 678 wide in the front (row 2216) / up to 216 deep in the side view (row 2092). Made up: the five takes gave 197, 216, 150, 201 and 183 px and different layouts (two round plates and a tall plate; two plates; one plate on one side). The depth of the clef and how far its strands stand off the blade are UNKNOWN.
- Grip, rows 2480, 2560, 2640, 2680: 95, 91, 79, 80 wide / 111, 109, 104, 103 in the side view, but the side number includes the clef's tail strip that runs down beside the grip (right of the axis). The grip alone was not measured in the side view: UNKNOWN. Build it round at the front's width.
- Neck under the lower collar, row 2755: 77 / 74. Ball, row 2868: 216 / 218. Bead on the cord, row 3156: 67 / 67. Tassel head band, row 3194: 59 / 60. These agree.
- Tassel skirt, rows 3300, 3340, 3380, 3420, 3460: 104, 108, 109, 106, 104 wide / 108, 114, 117, 112, 107 in the side view. Up to 8 px wider (gate fail at the widest). From row 3500 down the two agree within 3 px.
- Cord between ring and bead, rows 3040 to 3080: 17 to 19 / 17 to 18.

## Faults

- Gate FAIL: tassel skirt at its widest (side row 3373, front row 3364) 117 px against 109 px in the front, +7.3 %. The skirt bulges more in the side view at rows about 3300 to 3460.
- Clef drawn as two brass plates, one in front of and one behind the blade and grip (rows about 1900 to 2460, cols 1028 to 1239), joined to a pointed brass sheath round the blade foot (rows 1464 to 1900). Engraved faces of the plates are turned partly towards the camera (cols about 1030 to 1075 and 1195 to 1239), although the wording forbids it. Layout and depth are invented.
- The seven openings of the clef are not seen and cannot be placed from the side view.
- Blade: from about row 340 down, a brass-brown strip runs along each flank of the steel edge (rows 340 to 1464). It may be the model's reading of the gold lines standing proud of the face; it also puts them on the back face, which no picture shows. Do not build from it.
- Small ring under the ball (rows 2976 to 3024): drawn face-on, as in the front. From the side it would be seen edge-on. The cord's loop through it is likewise drawn as in the front.
- Upper collar (rows 2150 to 2212): plain in the side view; the front shows a dotted cuff above the collar (rows about 2150 to 2190). Lost in the side view.
- Lower collar and flange (rows 2690 to 2745): the side view shows a round bulb where the front shows the clef's tail wrapped round the stem. The tail strip then runs up beside the grip to the plates (rows 2460 to 2700, right of the axis): a guess.
- Bead on the cord (rows 3130 to 3176) drawn as a small cap, not a ball; tassel head smooth where the front is ribbed; head band drawn as four even rings where the front shows wound cord; three gold cords on the skirt where the front shows five.
- Lilac patch on the clef's right arm: not seen in the side view.
- Flares, haze, sparkles: none seen at full size. Parts doubled: none. Second weapon, text: none.
- Cut-out on `side_t2`: nothing bitten or shut found at full size; `sheet.py` reports `not_ground_farther_than_8px: 0`, soft edge reach 6.7 px (STATED by the tool).
- Marks: no real writing, real rune or real emblem seen at full size in the side view. The scroll engraving on the plates is invented. (The treble clef and the note heads in the front are real music signs; that is the brief's theme.)

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The treble clef itself: flipped, it is a backwards clef. From behind, a real clef does read backwards, so the outline is right, but which strand passes in front of which, and which passes in front of the blade and the grip, is turned round: what lies in front in the flipped picture lies behind when seen from the back.
- The engraving on the clef's ribbon and the lilac patch on its right arm: take them from the front only. Whether the back faces of the ribbon are engraved is UNKNOWN.
- The four gold lines, ten note heads, the small ring and the eleven cross bars on the blade's face: one-sided as far as any picture shows. Whether the back face carries them, the same or flipped, is UNKNOWN; a design choice for Brandon or the modeller.
- The spiral wrap on the red grip: a spiral keeps its hand when seen from behind; the flipped picture shows it wrong-handed.
- The twisted cord between the ring and the bead, the wound cord of the tassel's head band and the twisted gold cords on the skirt: same, wrong-handed in the flipped picture.
- The dotted cuff above the upper collar: whether it runs all the way round is UNKNOWN.

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure. Here: blade 24 to 71 px, clef up to 216 px deep.
- Depth of gems and of anything set into a face: made up. Here there is no gem; the gold lines and note heads are not shown in the side view, so how far they stand proud of the blade's face is UNKNOWN.
- All engraving and marks in the side view: invented; take engraving from the front only.
- How the clef's ribbon winds in depth: which strand lies in front of the blade and grip and which behind, how far each stands off, and the ribbon's thickness. UNKNOWN. The front picture's overlaps are the only source for the order.
- The grip, both collars and the blade foot are partly hidden behind the clef plates in this view (rows 1900 to 2460). The opposite side (90 degrees left) was not tried: the plates lie on both sides, so it would hide the same parts.
- Whether the small ring under the ball lies in the blade's plane (as the front shows it) or across it: the side view repeats the front and so does not answer it. Take it from the front: in the blade's plane.

## Verdict

Usable with named cautions; it does not pass the gate (one fail). Use it for the heights of the parts (largest landmark offset +0.25 % of the length, tassel skirt; all seven inside 0.5 %) and for the round neck, ball, bead and tassel head band (within 3.9 % of the front's width). Do not use it for: the tassel skirt's width at rows 3300 to 3460 (7.3 % too wide; take the front's), the blade's thickness, anything about the clef's depth or layout, the ring under the ball, any engraving.

## Cost

Picture calls (MEASURED): 5 of 5, none failed. From first command to report: 12:12 to 12:26 AM Mountain Time, Dec 4 (from the clock).

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (2043 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The blade and the treble-clef guard lie in one flat plane, so from the side the blade is one thin vertical steel edge on the long axis, and the clef is a thin brass band seen edge-on, as high as in image 1, whose loops pass close in front of and close behind the blade and the grip; it is not seen as a clef shape. The gold lines and note heads sit on the blade's broad face and are not seen from the side. The red grip, the two brass collars, the brass ball, the small ring, the twisted cord and the tassel are round and as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (2041 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The blade and the treble-clef guard lie in one flat plane, so from the side the blade is one thin vertical steel edge on the long axis, and the clef is a thin brass band seen edge-on, as high as in image 1, whose loops pass close in front of and close behind the blade and the grip; it is not seen as a clef shape. The gold lines and note heads sit on the blade's broad face and are not seen from the side. The red grip, the two brass collars, the brass ball, the small ring, the twisted cord and the tassel are round and as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (2659 characters):

> Image 1 shows one fantasy weapon from the front: a great sword whose guard is a brass treble clef wound round the blade and the grip. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly at the weapon's right-hand side, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the thin edge of the blade. What this view shows: the weapon is a slim, upright column. From top to bottom: the blade seen exactly edge-on, one thin vertical strip of steel that runs to a point at the top and is never broad; the gold lines and note heads lie on its broad face and are not seen. Then the brass treble clef, which is one brass ribbon bent flat in the same plane as the blade: seen exactly edge-on it is a narrow upright brass band that begins at the same height as in image 1 and ends at the lower collar, with its strands lying close in front of and close behind the blade and the grip. It does not show the clef shape, it is not a disc or a plate, and no engraved face of it is turned towards the camera. Then the upper brass collar, the red grip with its spiral wrap, the lower brass collar, the short brass neck, the brass ball, the small ring seen edge-on as a thin upright bar, the twisted cord, the round bead, the red tassel head with its brass band and the tassel skirt: these are round and exactly as wide as in image 1, the neck, the bead and the band too. There is exactly one sword, one clef, one ball and one tassel. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (2838 characters):

> Image 1 shows one fantasy weapon from the front: a great sword whose guard is a brass treble clef wound round the blade and the grip. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly at the weapon's right-hand side, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the thin edge of the blade. What this view shows: the weapon is a slim, upright column. From top to bottom: the blade seen exactly edge-on, one thin vertical strip of steel that runs to a point at the top and is never broad; the gold lines and note heads lie on its broad face and are not seen. Then the brass treble clef, which is one brass ribbon bent flat in the same plane as the blade: seen exactly edge-on it is a narrow upright brass band that begins at the same height as in image 1 and ends at the lower collar, with its strands lying close in front of and close behind the blade and the grip. It does not show the clef shape, it is not a disc or a plate, and no engraved face of it is turned towards the camera. Then the upper brass collar, the red grip with its spiral wrap, the lower brass collar, the short brass neck, the brass ball, the small ring seen edge-on as a thin upright bar, the twisted cord, the round bead, the red tassel head with its brass band and the tassel skirt: these are round and exactly as wide as in image 1. The short brass neck between the lower collar and the ball is a plain round stem a little more than a third as wide as the ball, as in image 1; the bead and the band of the tassel head are as wide as in image 1 too. There is exactly one sword, one clef, one ball and one tassel. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By trickster_b_worker, Dec 4, 2026, 1:04 AM Mountain Time.
Looked at: side view in 4 pieces at 100 % (rows 121 to 3651) and its last rows; approved front in 2 pieces at 50 %; the engraved plate edges at 175 %, the grip of both at 200 %, the blade tip at 400 %; findings.md.

### Marks
- none found in the side view (by eye; the engraving on the two plate edges, cols about 1030 to 1075 and 1195 to 1239, is plain scroll and dots, no letter or sign). The treble clef and note heads of the front are real music signs and are named in the notes.

### Not named in the notes
- Blade tip: the steel edge has a small step in its outline on the left at about row 277, 60 px above where the brass-brown strips begin (row 340). The front's point is a smooth arch. Small; by eye at 400 %.
- Ground: no speck, haze or wrong hole found. MEASURED: no bit apart from the main shape; the one exact-ground patch inside the outline (367 px at rows 2991 to 3012, cols 1118 to 1144) is the opening of the small ring under the ball, which is right.

### Notes that are wrong
- none found (checked: two plates with the sheath round the blade foot, strips along the blade from row 340, plain upper collar, bulb at the lower collar, tail strip beside the grip, ring face-on, bead as a cap, smooth tassel head, three gold cords, wrap on the grip slanting as in the front).

### Do-not-mirror list
- complete

Verdict: notes complete (one small line above, if wanted).

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- The small step in the blade tip's outline near row 277 stays, named: the front's point is a smooth arch.
- Added 1:35 AM, MEASURED by the lead (`mask_narrow.py`): at the twisted rod above the pommel (rows 3061 to 3106, cols 1117 to 1147) the side view's cut-out mask holds 11 px a row (middle value) and the picture shows 7 px more: the rod's soft edge on both sides is outside the mask (the lead looked at 6 times size). The side columns of the outline numbers and the outline curve are that much too narrow there: read the rod's width from the picture or from the front. Nothing was changed.
- Added 2:01 AM, MEASURED by the lead: the second look's "367 px" for the opening of the small ring under the ball counts pixels within 2 levels of the ground colour. Of exact ground (RGB 110,110,112) the published picture holds 305 px there, in one patch, rows 2992 to 3012, cols 1119 to 1144 (348 px within 1 level, 367 px within 2). The picture has not been changed since it was published; the two numbers are two ways of counting the same opening.

<!-- second look: end -->
