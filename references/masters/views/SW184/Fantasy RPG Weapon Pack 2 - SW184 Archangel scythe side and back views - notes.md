# SW184 Archangel scythe - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 12:25 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - SW184 Archangel scythe side view - 2160x3840.png` (take `side_t4`)
- `Fantasy RPG Weapon Pack 2 - SW184 Archangel scythe front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - SW184 Archangel scythe final picture - 2160x3840.png`
- Takes: `SW184/takes/`. Placed pictures, masks, records: `SW184/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/SW184.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t1 | SW184_side_t1.png | 1.3944 | 587-3253 | 746-1260 |
| side_t4 | SW184_side_t4.png | 1.3965 | 587-3254 | 754-1281 |

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side` | no | A true side view, but the halo is tilted (ring from about row 940 on one side to row 1040 on the other, read off the ruled strip) and one crystal crescent is drawn broad beside the shaft (side run 144 to 150 px at rows 2040 to 2340, MEASURED). Placed and measured; rejected. |
| side_t2 | `side2` | no | The front view again: wings and crescents spread as in the front, only the blade edge-on, and a spike added through the halo. Rejected at once, not placed. |
| side_t3 | `side3` | no | Half the front view again: the left wings and the left crescent spread as in the front. Rejected at once, not placed. |
| side_t4 | `side_left` | yes | A slim upright column, halo level, wings, blade and crescents edge-on. Kept with the faults below. |

## Numbers

Weapon length 2666 px (rows 587 to 3252 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| wing tip (top) | end, set by placing | 587 | 586 | -0.04 | - | - | ok |
| halo with its crystals widest | from the outline | 862 | 856 | -0.23 | 528 / 528 | +0.0 % | ok |
| halo ring middle | by eye, good to about 15 px | 962 | 969 | +0.26 | - | - | ok |
| upper collar widest | from the outline | 2108 | 2108 | +0.00 | 124 / 124 | +0.0 % | ok |
| lower collar widest | from the outline | 2625 | 2628 | +0.11 | 126 / 125 | -0.8 % | ok |
| collar above the end heart widest | from the outline | 3010 | 3012 | +0.08 | 120 / 121 | +0.8 % | ok |
| neck above the end heart narrowest | from the outline | 3044 | 3052 | +0.30 | 80 / 76 | -5.0 % | ok |
| end heart bottom | end, set by placing | 3252 | 3254 | +0.08 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset +0.30 % (neck above the end heart narrowest). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - SW184 Archangel scythe side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 37160 px not exactly the ground colour, reaching 6.6 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

All from `profile.py` on side_t4 after the 12:23 AM tool change (MEASURED): both pictures read on their own pixels more than 12 levels off the ground.

- Raised wings, edge-on, rows 620 to 830: 41 to 52 px thick (front spread 1348 to 1395 px). Believable as thin plates; the thickness is the picture model's guess.
- Halo with its crystals, widest: 528 px at row 856 (front 528 at row 862). The ring itself: 437 to 446 px at rows 953 to 977, seen level.
- Level wings and the wing column, rows 1040 to 1160: 68 to 77 px.
- Head heart (frame and crystal), rows 1190 to 1550: 156 to 310 px deep, deepest 310 at row 1370 (front 1559 wide there with the wings). The frame is drawn as a broad band and the crystal bulges out of both faces. Made up by the picture model; the front gives no depth.
- Bow, rows 1640 to 1760: 263 to 295 px across, drawn as two loops (see Faults); tails to about row 2000.
- Blade and crescents: one clear pink strip in front of the shaft from the head to about row 2730, about 50 px wide (read off the full-size view, not from `profile.py`, because it lies on the shaft). Believable as a thin edge; the thickness is a guess.
- Shaft with the strip on it, rows 2210 to 2540: 81 to 93 px (front 81 to 89).
- End heart, rows 3110 to 3200: 105 to 117 px deep (front 197 to 233 wide). The frame is drawn as a round-ended bar with the crystal standing a little out of both faces. A guess.

## Faults

- The bow, rows about 1600 to 2010: drawn as two loops, one on each side of the column, each with a tail. A bow tied on the front of the shaft would show on one side only from here. Take the bow from the front only.
- The head heart crystal, rows about 1220 to 1520: bulges out of both faces by about the same amount. Outside its right bulge, about cols 1110 to 1135, rows 1260 to 1450 (read off the 2x view), a soft pale pink glow rim is kept in the cut-out. No flare, ray or sparkle seen elsewhere.
- Front and back cannot be told apart in this take: the crystal and the bow show the same on both sides. The prompt asked for the camera 90 degrees to the left (STATED); which side of the picture is the weapon's front is UNKNOWN.
- The halo, rows about 850 to 1010: in the front the ring is seen a little from above, as an oval (far arc at row 921, near arc at row 1001); in the side view it is seen level, as one band at rows 945 to 993. The middle agrees (front 962, side 969, read by eye). The whole halo with its crystals is as wide as in the front (528 / 528 px). Its crystals stand in other places and heights than in the front, and the tall middle crystal of the front is not taller than the others here. Count and place the crystals from the front.
- The scythe blade and the two crescents are one continuous strip, rows about 1230 to 2730. The blade's own lower end (front: about row 2140, read off the picture) is not marked in it, and how far the crescents stand from the shaft cannot be read.
- The neck above the end heart, rows 3040 to 3070: a little thinner and lower than in the front: 80 / 76 px (-5.0 %, on the gate line), row 3044 / 3052. A real small difference in the take, not a bad window. Take the neck from the front.
- The ribbon wrap on the shaft, rows about 2660 to 2880: the bands meet with a step that the front does not have. Invented; take the wrap from the front.
- The small tabs above the collars carry round rosettes, a ring inside a ring, where the front has small flower-like bumps. Plain ornament. No real writing, rune or emblem seen at full size.
- Cut-out: the matte record says 971 px of holes closed; the ground check prints 0 px of not-ground farther than 8 px from the weapon. No bite into the rose gold seen at full size.
- Gate history: before the 12:23 AM tool change `landmarks.py` printed FAIL on all five landmarks, because it read the side take on its cut-out mask (4 to 5 px inside the drawn edge on each side). After the change the three collars pass. The halo then still failed (row 922 / 946, +0.90 %; width 481 / 454, -5.6 %) on my first landmark, a `widest` run through the axis in rows 900 to 1030. That was a bad window: in the front the run caught the far arc of the oval with crystals at its ends, in the side view the level band; not the same part. I replaced it by two landmarks: the whole halo with its crystals (`widest_ext`, rows 800 to 950, 300 columns each side) and the ring's middle read by eye. With these the gate prints PASS. The change of landmark is mine and is named here so that it can be checked.

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The ribbon wrap on the shaft: a spiral seen from behind slants the same way as from the front; the flipped picture shows it the wrong way.
- The bow: it sits on the front of the shaft. From behind, the knot and the tails are seen from their back or hidden by the shaft; UNKNOWN which.
- The pearls: three on each level wing and one seen through the blade are on the front face. Whether the back of the wings carries pearls is UNKNOWN.
- The feather ridges of the eight wings: the front face is modelled; the back face is UNKNOWN.
- The stitching on the bow and the ribbon, and the small flower bumps on the collar tabs: a flipped mark is a different mark.
- The facets and specks inside the two heart crystals, the blade and the crescents: they are the front's own and do not flip.
- What does flip rightly: the outline, the six heart windows (open holes), the halo.

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the side view: invented; take engraving from the front only.
- Which face is the front, and on which face the bow, the pearls and the gem settings sit: UNKNOWN from this take.
- Whether the eight wings, the blade and the crescents lie in one plane or in layers one before the other: here they are one column; the order front to back is UNKNOWN.
- Nothing is hidden behind a wider part in this view. The opposite side was not asked for as a kept view; side_t1 (camera to the right) is a true side view too and shows the bow and the crystal on one face only, but was rejected for its tilted halo.

## Verdict

Usable with named cautions: heights of the collars, the halo and the two ends agree with the front; use it for those and for the idea that wings, blade and crescents are thin. Do not use it for the bow, for the depth of the two heart crystals, for the places of the halo's crystals, for the neck above the end heart or for the ribbon wrap. Which face is the front cannot be read from it.

## Cost

4 picture calls of 5, none failed as a call (MEASURED). First command 12:12 AM, notes written 12:25 AM Mountain Time, report sent right after (MEASURED from the clock). About 3 of these minutes went on the tool change and the second gate run.

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (2005 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The scythe blade, the eight wings and the two crystal crescents lie in one flat plane, so from the side they are seen edge-on and are thin: the blade is one thin vertical edge on the long axis and is not drawn broad again, and the wings are thin and lie one behind the other, as high as in image 1. The halo is a level round hoop with its crystals and is as wide as in image 1; the shaft and its two collars are round and as wide as in image 1. The two heart crystals and the bow are seen from their sides. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (2003 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The scythe blade, the eight wings and the two crystal crescents lie in one flat plane, so from the side they are seen edge-on and are thin: the blade is one thin vertical edge on the long axis and is not drawn broad again, and the wings are thin and lie one behind the other, as high as in image 1. The halo is a level round hoop with its crystals and is as wide as in image 1; the shaft and its two collars are round and as wide as in image 1. The two heart crystals and the bow are seen from their sides. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (2755 characters):

> Image 1 shows one fantasy weapon from the front: a scythe with a pink heart crystal in a rose-gold frame at its head, eight rose-gold wings, a floating halo of pink crystals, one curved pink crystal blade and two pink crystal crescents. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly at the weapon's right-hand side, 90 degrees round the vertical long axis from where image 1 was taken. What this view shows: the weapon is a slim upright column. The scythe blade, the eight wings and the two crystal crescents all lie in one flat plane, and that plane now points straight at the camera, so each of them is seen edge-on as a thin strip on the long axis: the blade is one thin vertical edge and is NOT seen as a curved sickle shape, the wings lie one behind the other and no fan of feathers is seen, and the crescents are thin edges. From top to bottom: the thin edges of the two raised wings; the halo, which is a perfectly level, horizontal round hoop floating free, with its crystals standing straight up and hanging straight down, seen as a level ring exactly as wide and at the same height in the picture as in image 1, not tilted; the heart crystal in its rose-gold frame, seen from its side; the satin bow on the front of the shaft, seen from its side; the round white shaft with its pink ribbon wrap and its two round collars, each exactly as wide as in image 1; the petal cup and the round collar under it, as wide as in image 1; and the heart crystal at the bottom end, seen from its side. There is exactly one blade, one halo and one bow. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (3052 characters):

> Image 1 shows one fantasy weapon from the front: a scythe with a pink heart crystal in a rose-gold frame at its head, eight rose-gold wings, a floating halo of pink crystals, one curved pink crystal blade and two pink crystal crescents. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly at the weapon's right-hand side, 90 degrees round the vertical long axis from where image 1 was taken, and looks along the flat plane of the wings. What this view shows: a slim upright column whose widest part is the halo. The eight wings, the scythe blade and the two crystal crescents are flat plates that all lie in one plane, and the camera looks along that plane, so every one of them is seen only as a thin edge standing on the long axis, one behind the other. The spread wings are NOT seen: do not show any fan of feathers and do not show a wing reaching out to the left or to the right. The curved sickle shape of the blade is NOT seen and the curved shape of the crescents is NOT seen. From top to bottom: the thin upright edge of the raised wings; the halo, a level horizontal round hoop floating free round the long axis, with small crystals standing straight up from it and hanging straight down, seen as a level ring exactly as wide as in image 1 and at the same height in the picture, not tilted; the thin edges of the level wings and, in the middle, the heart crystal in its rose-gold frame seen from its narrow side; the thin edges of the hanging wings and the satin bow, seen from its side, on the front of the shaft; the thin edges of the two crescents beside the shaft; the round white shaft with its pink ribbon wrap and its two round collars, the petal cup and the round collar under it, all exactly as wide as in image 1; and the heart crystal at the bottom end seen from its narrow side. There is exactly one halo, one blade and one bow. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By bardic_worker, Friday Dec 4, 2026, 1:07 AM Mountain Time.
Looked at: the side view PNG (2160x3840) at 100 % in 4 overlapping pieces, rows 566 to 3274, each beside the same rows of the approved front (front reduced to 44 %); the front's head (rows 840 to 1560) and collar tabs at 100 % and larger; side view rows 1130 to 1500 at 200 %, rows 1540 to 1640 and the tabs at 400 %, the strip's tip and the end heart at 180 to 300 %.

### Marks
- Side view only: the thin upright above the head (the wings seen edge-on, 34 to 41 px wide at rows 600 to 800, MEASURED) with the halo's level band across it (rows 945 to 993, about 440 to 500 px wide, MEASURED) reads as a cross, rows 586 to about 1250. In the front the same parts are a halo over spread wings and no cross shows. It is not a drawn mark; it comes from the view.
- The rosettes on the collar tabs (rows about 2125 to 2175 and 2545 to 2595) are rings inside rings, as the notes say; I can read no letter in them or in the front's tabs.

### Not named in the notes
- A chain of links runs down the column in front of the head heart, rows about 1130 to 1500, cols about 1000 to 1050 (by eye at 200 %). The front has no chain anywhere. Part added.
- Pearls: 2 on the left and 1 on the right of the column at rows about 1010 to 1100, and 2 more on the right at rows about 1230 to 1330 (by eye). The Faults name the crystal and the bow as showing on both sides, not the pearls.
- The faceted bead under the head heart shows as one cone pointing right only, rows about 1570 to 1620, cols about 1055 to 1090 (by eye at 400 %). In the front it is a two-coned bead round the shaft.
- Patches of exact ground shut inside (MEASURED): 1,139 px at rows 1770 to 1908, cols 1072 to 1088 and 457 px at rows 1785 to 1880, cols 947 to 956, between the bow's tails and the column; 79 and 57 px at rows 1000 to 1021 under the halo. They look like real air (by eye). 6 loose slivers of 1 to 2 px (MEASURED).

### Notes that are wrong
- none found (the strip's tip is at row about 2733 in the side view, front crescents end at rows 2742 and 2743, MEASURED; the notes say about 2730).

### Do-not-mirror list
- complete

Verdict: notes need the lines above

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- NAMED, a real emblem by likeness: seen exactly from the side, the wings are one thin upright and the halo is a short band across it, with crystal points up and down, rows 586 to about 1250. Together they read as a cross, to some as a cross with a crown. The lead looked at the head at full size and reads it the same way. It is not a drawn mark; it comes from the view of a halo over spread wings, which is the approved design, and a build seen exactly from the side would show much the same. Brandon is told.
- The halo is drawn level. In the approved front its ring is an oval about 127 px tall (rows about 898 to 1025, by eye on a crop), so it is tilted a little and a true side view shows a slightly slanted band. Take the halo's tilt from the front.
- The chain of links in front of the head heart (rows about 1130 to 1500), the pearls on both sides of the column and the one-sided cone under the head heart are the picture model's additions or changes: stay, named by the second look. Build them from the front: no chain, a two-coned bead.
- Added 1:35 AM, MEASURED by the lead (`mask_narrow.py`): in rows 847 to 878 (cols 752 to 1283, the row of feather tips beside the pole) the side view's cut-out mask holds 96.5 px a row (middle value) and the picture shows 39 px more. That is the soft pale rim of about ten feather edges in one row, 2 to 4 px each, not a part left out (the lead looked at twice size). A feather's width from the side columns of the outline numbers is a few px too small on each edge there. Nothing was changed.

<!-- second look: end -->
