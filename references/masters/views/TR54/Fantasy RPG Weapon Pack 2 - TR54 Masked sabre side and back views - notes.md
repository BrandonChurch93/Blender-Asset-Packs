# TR54 Masked sabre - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 1:14 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - TR54 Masked sabre side view - 2160x3840.png` (take `side_t3`)
- `Fantasy RPG Weapon Pack 2 - TR54 Masked sabre front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - TR54 Masked sabre final picture - 2160x3840.png`
- Takes: `TR54/takes/`. Placed pictures, masks, records: `TR54/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/TR54.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t3 | TR54_side_t3.png | 1.3949 | 152-3688 | 837-1412 |

## Takes

MEASURED: 3 picture calls, 3 pictures, none failed. Cap is 5; calls 4 and 5 were not used, because take 3 passed the gate and the full-size look.

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side2` | no | lower half a good side view, but the blade is a ghosted mix of the front face and an edge strip, with haze round it |
| side_t2 | `side3` | no | blade strip and bells good, but the mask is doubled into two faces (a doubled part), and the pommel arms are lost |
| side_t3 | `side4` | yes | true side view, camera 90 degrees to the left (the spine with the bells is towards the viewer): the blade is one thin dark strip on the axis column with nine bells in a row in front of it, exactly one mask in profile looking right, grip, lower collar, pommel. The sabre's curve does not show again. Faults below. |

## Numbers

Weapon length 3537 px (rows 152 to 3688 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| blade top | end, set by placing | 152 | 149 | -0.08 | - | - | ok |
| top bell on the spine, middle | by eye, good to about 15 px | 655 | 650 | -0.14 | - | - | ok |
| ninth (lowest) bell on the spine, middle | by eye, good to about 15 px | 1910 | 1910 | +0.00 | - | - | ok |
| cap bell (on the peak), rim | by eye, good to about 15 px | 2195 | 2185 | -0.28 | - | - | ok |
| eye, middle | by eye, good to about 15 px | 2425 | 2425 | +0.00 | - | - | ok |
| side-horn bell, rim | by eye, good to about 15 px | 2570 | 2575 | +0.14 | - | - | ok |
| underside of the nose | by eye, good to about 15 px | 2582 | 2578 | -0.11 | - | - | ok |
| chin bottom | by eye, good to about 15 px | 2870 | 2872 | +0.06 | - | - | ok |
| upper ring of the lower collar widest | from the outline | 3364 | 3368 | +0.11 | 204 / 208 | +2.0 % | ok |
| lower collar widest | from the outline | 3399 | 3408 | +0.25 | 237 / 235 | -0.8 % | ok |
| pommel bottom | end, set by placing | 3688 | 3688 | +0.00 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset -0.28 % (cap bell (on the peak), rim). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - TR54 Masked sabre side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 35221 px not exactly the ground colour, reaching 6.4 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

All widths MEASURED on the placed pictures (own pixels more than 12 levels off the ground), in px of the 2160x3840 canvas; the weapon is 3537 px long. The depths themselves are STATED by the picture model, not known.

- Blade: front 961 px wide at row 700, 845 at row 1000, 767 at row 1300, 710 at row 1850. Side: one strip 95 to 98 px thick from row 460 to row 1880 (median 100 px over rows 520-1880 with the bells' rings counted in), on the axis (cols 1031-1127; axis col 1080). Believable as a broad sabre's spine, but it does not get thinner anywhere down its length; that is the model's guess.
- Top of the blade: the front's steel point runs from row 152 down to about row 400, where the spine and the diamond panel begin. The side shows the same: a steel spike 23 px thick at row 200, 53 px at row 300, 66 px at row 390, then the full 95 px strip from row 410. Believable (the point lies behind the spine and stands above it).
- Bells on the spine: nine in both pictures, middles at rows 655, 805, 950, 1100, 1255, 1405, 1580, 1730, 1910 in the front and 650, 800, 950, 1100, 1250, 1415, 1580, 1730, 1910 in the side (largest difference 10 px). Each about 127 px across in the side.
- Mask and cap: front 1087 px wide at row 2300, 970 at row 2548. Side: 535 px deep at row 2450, 559 px at row 2548 (cols 856-1414): the nose tip stands 334 px in front of the axis (row 2548), and a plain rounded back of the head stands up to 242 px behind the axis (col 838 at row 2450), that is about 140 px behind the back of the grip. The face's depth is believable; the rounded back is made up (see Faults).
- Grip: front 187 to 210 px, side 194 to 206 px (rows 2900-3300). Round, agrees.
- Lower collar: upper ring front 204 / side 208 px (+2.0 %); collar front 237 / side 235 px (-0.8 %). Round, agrees.
- Pommel: front 493 px wide at row 3540 and 582 px across the two arms with their bells at row 3470; side 255 px deep at row 3540, 225 px at row 3470. So the side says the pommel is about half as deep as it is wide, with the arms pointing to the two sides. Believable.

## Faults

Looked at at full size from row 100 to row 3750, beside the front.

- Back of the head, made up (rows about 2100-2700, cols 838-1030): the side shows the mask as a whole head with a plain, smooth, rounded back of polished brass. The front cannot show what is behind the mask. Whether the guard is a mask on the front only or a whole head is UNKNOWN; do not build the rounded back from this picture without Brandon's word.
- Peak of the cap, changed reading (rows 1884-2250, cols 1200-1406): the side shows the middle peak as a hook that curls forward and down, with the cap bell hanging from its tip in the air, about 325 px in front of the axis. The front shows a peak with a bell in front of it; it does not say whether the bell sits on the cap or hangs from a curled tip. The bell's rim is at row 2195 in the front and 2185 in the side (-0.28 %, the largest landmark offset). STATED by the model, not known.
- Side horns of the cap: the front has two horns that reach 540 px out to each side and bend down, each with a bell. The side shows the near one as a scrolled panel hanging straight down the side of the head with its bell at the bottom (rim row 2575; front 2570); the far one is hidden behind the head, as it should be. How far the horns stand out cannot be seen in the side view; take that from the front.
- Collar above the grip, added (rows about 2695-2770): a two-ring brass collar between the mask and the grip. In the front this place is behind the chin, so it is neither confirmed nor denied. UNKNOWN.
- Top of the spine (rows 400-520): the top 120 px of the strip is a lighter, bluer grey than the dark steel below it, and a small brass wedge sits between it and the steel spike (rows about 375-405). The front has a dark steel frame there and the top of the gold strip. Colour is off; take colours from the front.
- Bells seen: 12 of the front's 14 (nine on the spine, one on the cap's peak, one on the near horn, one on the near pommel arm). The other two (far horn, far pommel arm) are hidden behind the weapon, as they should be. None added, none doubled.
- Pommel: the near arm shows as a ridge up the middle of the pommel with its bell on top (row about 3466; front bells about 3454), the far arm is hidden. The scrollwork on the pommel's side is invented.
- Not shown, because the spine hides them: the diamond panel, the two rows of fangs and the open slot between them, the two gold strips with the five triangles, the steel cutting edge.
- Grip: purple and black turns with the stitched seam, slanting the same way as in the front. About one more turn shows than in the front, because the top of the grip is not behind the chin here (by eye).
- Flares, haze, sparkles, floating parts: none seen. Ground check of the out picture: 0 px off the ground farther than 8 px from the weapon (MEASURED by `sheet.py`). No second weapon, no text.
- Writing, runes, emblems: none seen at full size. The scrollwork on the side of the cap and on the pommel is plain scrollwork, and invented.

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The mask's face. The flipped picture shows a face on the back; a second face on the back is not in any approved picture. What the back of the guard looks like is UNKNOWN (the side take says a plain rounded back; that is the model's guess).
- The cap bell and the peak of the cap: they sit on the front only.
- The grip's spiral: seen from behind the turns slant the same way as from the front; the flipped picture shows them slanting the wrong way.
- The scratches on the diamond panel (groups of two or three strokes, wear marks): a flipped scratch is a different scratch, and whether the back has the same panel at all is UNKNOWN.
- The scrollwork on the cap and on the pommel: flipped scrollwork is different scrollwork.
- The slots of the bells: in the flipped picture they point the other way.
- The nicks and scratches on the steel blade and its cutting edge (front rows about 350 to 1950, by eye): wear marks like those on the diamond panel; a flipped nick is a different nick, and what the back face carries is UNKNOWN. (put right after the second look, 1:13 AM MT)
- Right to take from the flipped picture: the outline, and the places of the fangs, since the slot is open and the same fangs show from behind.

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the side view: invented; take engraving from the front only.
- The blade's cross-section: the cutting edge, the fangs, the slot and the gold strips are all behind the spine in this view. How thin the steel edge gets, how thick the fangs are and whether they lie in the middle of the blade's thickness are UNKNOWN. The opposite side (camera to the right, looking at the cutting edge) was not tried.
- How far the cap's horns and the pommel's arms stand out sideways: they point at the viewer in this view. Take it from the front.
- Whether the nine bells hang in the plane of the blade or stand off the spine: the side shows each ring on the middle of the spine's face; STATED by the model.
- The back of the mask, and what joins the mask to the blade and to the grip: UNKNOWN.

## Verdict

Usable with named cautions. Good for: the heights of all parts, the blade as a thin strip on the axis, the row of bells, the depth of the mask's face (nose, brow, open mouth, chin), the round grip and collar, the depth of the pommel. Cautions: (1) the rounded back of the head is made up, ask before building it; (2) the forward-curling peak with a hanging bell is the model's reading of the cap; (3) the collar between mask and grip is added; (4) the strip's thickness (95 to 98 px, no taper) is a guess; (5) the lighter block and the brass wedge at the top of the spine are wrong in colour; (6) all scrollwork in the side view is invented.

## Cost

MEASURED: 3 picture calls of 5, none failed. Clock: first command 12:21:48 AM Mountain Time, December 4, 2026; report sent about 12:33 AM, so about 11 minutes, of which about 3 went to the re-measure and the hand mend of TR251 that the lead ordered in between.

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1499 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1497 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (2906 characters):

> Image 1 shows one fantasy weapon from the front: a sabre with a broad blade and a gold jester mask as its guard. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side, straight at the blade's back edge with the bells: a true 90 degree side elevation. Parts that are flat in image 1 are now seen edge-on and are thin. The broad blade, with its black and ivory diamond panel, its two rows of glowing fangs and its steel cutting edge, is one flat plate lying in the plane of image 1, so from this side the whole blade is one thin, straight, vertical strip of dark steel on the long axis, as high as in image 1; the diamond panel, the fangs and the blade's curved outline are NOT seen from here and must not be drawn. The nine small gold bells hang on their rings in one vertical row on the middle line, in front of that thin strip, one below the other, at the same heights as in image 1. Below the blade the gold jester mask is seen exactly in profile: it faces to the right of the picture, with the brow, the long nose, the grinning mouth with its fangs and the chin on the right, and one eye. The cap sits on top of the mask with its small bell at the front, and the cap's two drooping horns with their bells lie one behind the other, so only one horn with one bell is seen, hanging down in the middle. There is exactly one mask with exactly one face. Below it the twisted purple and black grip, as wide as in image 1, the gold collar, and the gold pommel with its curled arms and bells. The whole weapon is one single connected object: one slim upright column with every part touching it. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (2935 characters):

> Image 1 shows one fantasy weapon from the front: a sabre with a broad blade and a gold jester mask as its guard. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side, straight at the blade's back edge with the bells: a true 90 degree side elevation. Parts that are flat in image 1 are now seen edge-on and are thin. The whole broad blade of image 1 is one flat plate lying in the plane of image 1, so from this side it is nothing but one thin, straight, vertical strip of dark steel on the long axis, thinner than the grip, running from the mask's cap straight up to the pointed tip at the top, as high as in image 1. Its broad face is turned away from the camera and is not in the picture. The nine small gold bells hang on their rings in one vertical row on the middle line, in front of that thin strip, one below the other, at the same heights as in image 1. Below the blade the gold jester mask is seen exactly in profile: it faces to the right of the picture, with the brow, the long nose, the grinning mouth with its fangs and the chin on the right, and one eye. The cap sits on top of the mask with its small bell at the front, and the cap's two drooping horns with their bells lie one behind the other, so only one horn with one bell is seen, hanging down in the middle. There is exactly one mask with exactly one face. Below it the twisted purple and black grip, as wide as in image 1, the gold collar, and the gold pommel with its curled arms and bells. The whole weapon is one single connected object, sharp and solid from top to bottom: one slim upright column with every part touching it, on plain grey. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side4` (3275 characters):

> Image 1 shows one fantasy weapon from the front: a sabre with a broad blade and a gold jester mask as its guard. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side, straight at the blade's back edge with the bells: a true 90 degree side elevation. Parts that are flat in image 1 are now seen edge-on and are thin. The whole broad blade of image 1 is one flat plate lying in the plane of image 1, so from this side it is nothing but one thin, straight, vertical strip of dark steel on the long axis, thinner than the grip, running from the mask's cap straight up to the pointed tip at the top, as high as in image 1. Its broad face is turned away from the camera and is not in the picture. The nine small gold bells hang on their rings in one vertical row on the middle line, in front of that thin strip, one below the other, at the same heights as in image 1. Below the blade sits the gold jester mask. The mask is on the front of the weapon only: in image 1 it looks at the camera, and now the camera stands beside its left ear, so the one face is seen exactly in profile and points to the right edge of the picture. The brow, the long nose, the grinning mouth with its fangs and the chin stick out to the right of the long axis; one eye and one ear side are seen; to the left of the long axis there is only the plain rounded back of the cap, with no face on it. This view is not left-right symmetrical. The cap sits on top of the mask with its small bell at the front, on the right, and the cap's two drooping horns with their bells lie one behind the other, so only one horn with one bell is seen, hanging down in the middle. There is exactly one mask with exactly one face, one nose and one mouth. Below it the twisted purple and black grip, as wide as in image 1, the gold collar, and the gold pommel of image 1 with its curled arms and their bells. The whole weapon is one single connected object, sharp and solid from top to bottom, on plain grey. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By bardic_worker, Friday Dec 4, 2026, 1:04 AM Mountain Time.
Looked at: the side view PNG (2160x3840) at 100 % in 6 overlapping pieces, rows 129 to 3708, each beside the same rows of the approved front (front reduced to 75 %); the cap (rows 1880 to 2500) of both at 100 % side by side; the base of the top spike (rows 280 to 420) at 500 %.

### Marks
- Side view: none found. The scrollwork on the cap's side panel and on the pommel is S-curls and spirals; I can read no letter or emblem in it.
- Front only, not in the side view: under the cap bell, rows about 2240 to 2310, cols about 1060 to 1100, three small leaves point down from one stem. It reads close to a small fleur-de-lis upside down. I am not sure; it may be plain leaf ornament.

### Not named in the notes
- Top spike, rows about 300 to 350: a dark notch is cut into each side of the steel, and the grey of the spike's left face is close to the ground's colour there (8 loose pieces of 6 to 38 px at rows 303 to 345, cols 1058 to 1075, MEASURED; they lie inside the spike, by eye at 500 %). Not a hole: no exact ground is shut inside there.
- 18 more loose slivers of a few px along the outline (MEASURED). Not seen by eye.
- The one patch of exact ground shut inside (9,555 px, rows 2011 to 2183, cols 1229 to 1318, MEASURED) is the air inside the hook of the cap's peak, which the notes name.

### Notes that are wrong
- none found (9 bells on the spine, 1 on the peak, 1 on the near horn, 1 on the near pommel arm: counted, as the notes say; collar, rounded back and grip slant are as described).

### Do-not-mirror list
- Missing: the nicks and scratches on the steel blade and its cutting edge (front, rows about 350 to 1950, by eye). They are wear marks like those on the diamond panel, which the list names.

Verdict: notes need the lines above

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- NAMED, approved front, not sure: three small leaves pointing down from one stem under the cap bell (rows about 2240 to 2310, cols about 1060 to 1100) come close to a small fleur-de-lis upside down. The lead looked at 5x: leaf ornament between two curls.
- The notches and near-ground grey on the top spike are the spike's own drawing, not holes. The nicks and scratches are added to the do-not-mirror list in the notes above.
- Added 2:29 AM, from the independent check of the build-aid package (bardic_worker), measured again by the lead: at the blade tip, side view rows 159 to 179, the cut-out mask is narrower than the drawing: 5 px a row (median) where the picture has 8 px more than 12 levels off the ground. It is under the line of the narrow-mask rule (5 px), so it is not in the list of narrow places; it is the soft rim of the cut-out at a very thin part. The side view's outline curve and outline numbers are that much too narrow at the tip: take the tip's shape from the picture.

<!-- second look: end -->
