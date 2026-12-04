# SW190 Armillary staff - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 12:34 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - SW190 Armillary staff side view - 2160x3840.png` (take `side_t5`)
- `Fantasy RPG Weapon Pack 2 - SW190 Armillary staff front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - SW190 Armillary staff final picture - 2160x3840.png`
- Takes: `SW190/takes/`. Placed pictures, masks, records: `SW190/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/SW190.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t5 | SW190_side_t5.png | 1.3987 | 150-3687 | 569-1589 |

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side` | no | Outer ring edge-on and level ring right, but the two wings drawn blurred and half see-through, spread as in the front; ribbons and pearl strings spread as in the front; the upright ring and the gold star lost. Rejected at once, not placed. |
| side_t2 | `side2` | no | The front view again; only the gold star turned edge-on. Rejected at once. |
| side_t3 | `side_left` | no | The front view again: outer ring a circle, wings spread; the inner rings changed. Rejected at once. |
| side_t4 | `side3` | no | Outer ring still a circle and wings spread (and their feathers smoothed away); only the level ring, the star and the ribbons turned. Rejected at once. |
| side_t5 | `side4` | yes | A true side view: a slim column, outer ring edge-on on the axis, level ring level, upright ring an upright oval, star and wings edge-on. Kept with the faults below. The cap of 5 calls is reached. |

## Numbers

Weapon length 3535 px (rows 151 to 3685 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| spire tip (top) | end, set by placing | 151 | 148 | -0.08 | - | - | ok |
| crystal spire widest | from the outline | 422 | 416 | -0.17 | 182 / 189 | +3.8 % | ok |
| collar under the spire widest | from the outline | 515 | 514 | -0.03 | 151 / 151 | +0.0 % | ok |
| level ring, row of its two ends | by eye, good to about 15 px | 1194 | 1180 | -0.40 | - | - | ok |
| collar under the rings widest | from the outline | 1804 | 1806 | +0.06 | 154 / 153 | -0.6 % | ok |
| ball collar widest | from the outline | 2584 | 2586 | +0.06 | 161 / 162 | +0.6 % | ok |
| crown collar ring widest | from the outline | 3299 | 3304 | +0.14 | 161 / 164 | +1.9 % | ok |
| bottom crystal widest | from the outline | 3396 | 3404 | +0.23 | 195 / 198 | +1.5 % | ok |
| crystal point (bottom) | end, set by placing | 3685 | 3691 | +0.17 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset -0.40 % (level ring, row of its two ends). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - SW190 Armillary staff side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 56411 px not exactly the ground colour, reaching 6.8 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

From `profile.py` on side_t5 (MEASURED) unless a line says otherwise. Front / side in px.

- Crystal spire: 182 / 189 at its widest (rows 422 / 416). Collar under it: 151 / 151.
- Outer ring: front a circle 1257 px across; side an upright band on the axis from the collar under the spire to the collar under the rings, 68 to 76 px thick where nothing else lies on it (rows 860 to 890), 99 to 118 px with its heart settings (rows 560 to 650). The front's band is about 118 px wide across its face (cols 451 to 569 at row 1165, my pixel measure). The thickness is the picture model's guess; believable.
- Level ring: front 1002 px wide (cols 578 to 1579, rows 1184 to 1204), side 1025 px (cols 567 to 1591, rows 1176 to 1184): +2.3 % (my pixel measure, not the tool's; see Faults). In the side view it is a level band 51 px high (rows 1158 to 1209).
- Upright ring: side an upright oval, rows 707 to 1648, 527 px wide (cols 818 to 1345). Front: about rows 700 to 1640 (by eye, good to about 15 px), 631 px wide (cols 764 to 1394 at row 1165, my pixel measure). See Faults.
- Gold star with the centre heart: side a gold bar on the axis about 110 px thick (run 108 to 125 at rows 1010 to 1100, with the outer ring's band in it); the heart stands out of both faces, 186 to 191 px through at rows 1220 to 1250. Made up by the picture model.
- Wings: one white edge with feather tips on the front of the shaft, rows about 1440 to 2130, narrower than the shaft (shaft 107 px; the edge cannot be measured apart from it). The front's wings spread 1587 px. A guess.
- Shaft: 106 to 112 / 105 to 109 (rows 2120 to 2480). Collar under the rings 154 / 153. Ball collar 161 / 162. Crown collar ring 161 / 164. Bottom crystal 195 / 198.
- Ribbon: one, in front of the shaft, rows about 2690 to 3520; the column there is 132 to 230 px wide with it.

## Faults

- The upright ring's two widths do not fit one round ring. If it is round and about 940 px across (its height), a front width of 631 px means a side width of about 697 px; the take shows 527 px, about 170 px too narrow (STATED, from geometry). Build it as a round ring of the front's height turned so that the front fits; do not take its width from the side view.
- The level ring passes behind the outer ring's band (rows 1158 to 1209). The outer ring lies in the middle plane, so the near half of the level ring must pass in front of it (STATED). The two heart crystals at the ends of the level ring in the front belong on the axis here, near and far; they are not seen. Small pink beads sit where the level ring crosses the upright ring (about cols 825 and 1340, row 1180); the front has none there.
- The level ring ends in two small gold points (cols about 567 to 600 and 1560 to 1591). The front has a tiny gold star at the near point of the level ring and a half-hidden pale shape at its far point, which would land at these ends; drawn here as plain points, not stars.
- Heart crystals stand out of both faces of the outer ring's band (rows about 560 to 700 and 1540 to 1640) and the centre heart out of both faces of the star (rows about 1100 to 1290). The front shows them on its own face only. Whether the back carries stones is UNKNOWN; this take cannot be trusted for it.
- Pearl strings: one straight string down the front of the shaft, rows about 2130 to 3090. The two swags that pass behind the shaft in the front are lost.
- Ribbons: one is seen, the other may be hidden behind it or lost; it falls in front of the shaft, crosses the crown collar and half of the bottom crystal (rows about 3180 to 3520). Its fall and twist are invented.
- The upright ring carries scrollwork near its top and bottom in other places than in the front. Invented.
- Level ring: -0.40 % in height (front row 1194, side row 1180, read by eye from my pixel rows). Inside the gate, close to the line.
- No flare, ray, haze or sparkle seen at full size. No writing, rune or emblem seen at full size; the gold star is edge-on, a plain bar.
- Cut-out: the grey seen through the rings is clean at full size; ground check 0 px of not-ground farther than 8 px from the weapon. No bite seen.
- Landmark changes (mine, named so that they can be checked): a level-ring landmark by column range was dropped because the range cut both pictures to the same width (1016 / 1016, not a measure); a "shaft narrowest" landmark was dropped because on a straight shaft the narrowest row falls anywhere (it printed +3.68 % in row, width 108 / 105).

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- Which ring passes in front of which, and in front of or behind the star: from behind the order is the other way round; the flipped picture keeps the front's order.
- The scrollwork on the three rings: a flipped mark is a different mark; whether the back of the rings is engraved is UNKNOWN.
- The heart crystals on the rings and the centre heart in the star: they sit on the front face. Whether the back has stones is UNKNOWN.
- The tiny gold stars on the rings (three clear, one in doubt): their places do not flip.
- The pearl strings: in the front the two swags pass behind the shaft; from behind they pass in front of it.
- The two ribbons: their twists, folds and stitched edges.
- The wings: the scroll arms and the feather relief are the front face; the back face is UNKNOWN.

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the side view: invented; take engraving from the front only.
- How far the upright ring is turned, and its true width from the side: UNKNOWN (see Faults).
- The two end hearts of the level ring and the two tiny stars on the upright ring are on the axis in this view and are not seen; nothing can be read for them.
- How the ribbons and the pearl strings hang in depth: UNKNOWN; the front is the only source.
- The outer ring: the front shows a flat hoop that faces the camera, so the side view shows it edge-on. If the design means a ball-like cage, the front does not show it.
- The opposite side was asked for once (side_t3, camera to the left) and gave the front view again.

## Verdict

Usable with named cautions: use it for the heights of the parts, for the round parts on the shaft (spire, collars, shaft, bottom crystal), for the level ring's width and for the idea that outer ring, star and wings are thin. Do not use it for the upright ring's width, for which ring passes in front, for the stones on the back faces, or for the pearl strings and ribbons.

## Cost

5 picture calls of 5, none failed as a call (MEASURED): the cap. First command 12:25 AM, notes written 12:34 AM Mountain Time, report sent right after (MEASURED from the clock).

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (2310 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The large outer ring with its eight heart crystals is a flat hoop that faces the camera in image 1, so it is now seen edge-on: one thin upright band on the axis, exactly as tall as in image 1 and not a circle. The level ring inside it is round in plan and stays a level ring exactly as wide as in image 1, and the tall upright ring inside it stays an upright ring of the same height; the gold star with the centre heart crystal is a flat plate and is now seen edge-on, thin, on the axis. The two wings, the two ribbons and the pearl strings spread to the left and right in image 1 and now lie one behind the other close to the axis, the wings as thin edges; the shaft, its three collars, the crystal spire at the top and the crystal point at the bottom are round and keep exactly the width they have in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (2308 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The large outer ring with its eight heart crystals is a flat hoop that faces the camera in image 1, so it is now seen edge-on: one thin upright band on the axis, exactly as tall as in image 1 and not a circle. The level ring inside it is round in plan and stays a level ring exactly as wide as in image 1, and the tall upright ring inside it stays an upright ring of the same height; the gold star with the centre heart crystal is a flat plate and is now seen edge-on, thin, on the axis. The two wings, the two ribbons and the pearl strings spread to the left and right in image 1 and now lie one behind the other close to the axis, the wings as thin edges; the shaft, its three collars, the crystal spire at the top and the crystal point at the bottom are round and keep exactly the width they have in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (3133 characters):

> Image 1 shows one fantasy weapon from the front: a staff with an armillary head: three rose-gold rings, one inside the other, round a gold five-point star that holds a pink heart crystal; a pink crystal spire on top, two white feathered wings under the rings, two pink satin ribbons, two strings of pearls and a pink crystal point at the bottom. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly at the weapon's right-hand side, 90 degrees round the vertical long axis from where image 1 was taken. What this view shows: the weapon is a slim upright column. From top to bottom: the crystal spire, round, exactly as wide as in image 1. The armillary head, at the same height and exactly as tall as in image 1, made of exactly three solid rose-gold rings: the large outer ring with its heart crystals faces the camera in image 1 and is now seen edge-on, as one thin straight upright band on the axis; inside it the level ring, a horizontal hoop exactly as wide as in image 1; and the tall upright ring, still upright, seen as an upright oval. In the middle of the rings the gold five-point star is a flat plate and is now seen edge-on as a thin gold bar on the axis, with the pink heart crystal standing a little out of its face. Under the rings are the two wings: solid white feathered wings, fully opaque and pin-sharp, not transparent, not blurred, not ghosted. They lie in the same flat plane as the outer ring, one exactly behind the other, so only the thin edge of one wing is seen on the axis and no spread feathers are seen at the left or at the right. The round white shaft with its three round collars, each exactly as wide as in image 1. The two ribbons and the two pearl strings hang down close beside the shaft, one behind the other, and are not spread out to the left and right. The crystal point at the bottom, round, exactly as wide as in image 1. There is exactly one star, one centre heart crystal and one shaft. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (2980 characters):

> Image 1 shows one fantasy weapon from the front: a staff with an armillary head: three rose-gold rings, one inside the other, round a gold five-point star that holds a pink heart crystal; a pink crystal spire on top, two white feathered wings under the rings, two pink satin ribbons, two strings of pearls and a pink crystal point at the bottom. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly at the weapon's right-hand side, 90 degrees round the vertical long axis from where image 1 was taken. In image 1 nearly the whole weapon is flat like a cut-out lying in one plane: the large outer ring, the gold star, the two wings, the two ribbons and the pearl strings. From the side a flat cut-out is seen edge-on, as a thin line. So the new picture is very narrow: the weapon is a slim upright column, the widest thing in the whole picture is the level ring, and the left third and the right third of the picture are empty grey from top to bottom. No circle is seen: the large outer ring is one thin straight upright band on the axis, as tall as in image 1, with its heart crystals seen from their sides. No spread wing is seen: the two wings are one exactly behind the other and show only as one thin white edge on the axis, solid, opaque and sharp. No ribbon spreads out: the ribbons and the pearl strings hang straight down along the shaft. The level ring is a horizontal hoop exactly as wide as in image 1; the tall upright ring is an upright oval of the same height as in image 1; the gold star is a thin gold bar on the axis with the centre heart crystal seen from its side. The crystal spire at the top, the round white shaft, its three collars and the crystal point at the bottom are round and look exactly as in image 1, at the same heights and with the same widths. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side4` (2873 characters):

> Image 1 shows one fantasy weapon from the front: a staff with an armillary head: three rose-gold rings, one inside the other, round a gold five-point star that holds a pink heart crystal; a pink crystal spire on top, two white feathered wings under the rings, two pink satin ribbons, two strings of pearls and a pink crystal point at the bottom. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side: a true 90 degree side elevation. Parts that are flat in image 1 are now seen edge-on and are thin. The large outer ring with its eight heart crystals is a flat hoop that faces the camera in image 1, so it is now one thin upright band on the axis, exactly as tall as in image 1, and not a circle. Inside it, all three are still there: the level ring, a horizontal hoop exactly as wide as in image 1; the tall upright ring, an upright oval as tall as in image 1; and the gold star with the centre heart crystal, a flat plate now seen edge-on as a thin gold bar on the axis. The two wings are flat plates in the same plane as the outer ring: from the side they are not seen as wings at all, only as one narrow, solid, sharp white edge lying against the shaft under the rings; nothing white reaches out to the left or to the right, and nothing is blurred or half transparent. The two ribbons and the pearl strings hang down close along the shaft. The crystal spire, the shaft, its three collars and the crystal point at the bottom are round and keep exactly the width they have in image 1. There is exactly one shaft, one star and one centre heart crystal. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By trickster_b_worker, Dec 4, 2026, 1:06 AM Mountain Time.
Looked at: side view in 4 pieces at 100 % (rows 123 to 3653) and its last rows; the head again at 40 % as a whole; approved front in 2 pieces at 50 %; findings.md.

### Marks
- Side view, the head as a whole reads as a ringed cross on a staff (a Christian sign: Celtic cross, processional cross): the outer ring edge-on is an upright bar (rows about 540 to 1650, on the axis), the level ring is a level bar (rows 1158 to 1209, cols 567 to 1591), the upright ring an oval round the crossing (rows 707 to 1648, cols 818 to 1345). By eye. It comes from the outline of three rings seen from the side, not from a drawn mark, and a true side view of the built staff would show it too. The approved front does not show it. One short-armed form of the ringed cross is also used as a hate sign; this has long arms and an oval and I read it as the religious form. Told to the lead at once. Not named in the notes.
- Approved front only: a gold five-pointed star, point up, inside round rings (some read a star in a ring as a pentacle), and three tiny gold stars on the rings. In the side view the star is edge-on and not readable, as the notes say.
- No writing, number or rune found. The scrollwork on the upright ring (rows about 770 to 870 and 1530 to 1620) is beaded S-scrolls, plain.

### Not named in the notes
- Crown collar above the bottom crystal: one crown point on the right bends outward like a curled leaf (rows about 3090 to 3190, cols about 1130 to 1160). In the front all crown points stand upright against the shaft. By eye.
- Ground: no speck, haze or wrong hole found. MEASURED: no bit apart from the main shape; the four exact-ground patches inside the outline are the openings between the rings (rows 808 to 1156 and 1210 to 1546).

### Notes that are wrong
- none found (checked: level ring behind the outer band, gold points at its ends, pink beads at the crossings, hearts standing out of both faces, one straight pearl string, one ribbon over the crown collar and crystal, wings as one white edge, star as a bar).

### Do-not-mirror list
- complete

Verdict: notes need the lines above (the ringed-cross reading of the head; the bent crown point).

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- NAMED, a real emblem by likeness: seen exactly from the side, the head of this drawing reads as a ringed cross on a long staff (a Christian sign: Celtic cross, processional cross). The lead looked at the head at full size and reads it the same way. It is not a drawn mark; it is the outline of three rings. It is not in the approved front.
- For care: the ADL lists one form of the ringed cross as a hate sign, the short square "sun cross" inside a circle, and says of the long church form that it is "primarily used by non-extremists" (https://www.adl.org/resources/hate-symbol/celtic-cross). This outline has the long shaft and an oval ring: the church form. Brandon is told.
- The level bar is not true to the front. In the approved front the level ring is an oval about 1,002 px wide and about 660 px tall (rows about 857 to 1517, by eye on a crop), that is a round ring tilted about 41 degrees, near edge low. Rows are shared by front and side, so a true side view shows that ring as a slanted bar over the same rows, not as a level bar 51 px tall. The ring's tilt in a build comes from the front, not from this side view. One more round on this side view is ordered (sweetheart_b_worker, at most 3 picture calls); until it is in, this drawing stays, named.
- NAMED, approved front: a gold five-pointed star, point up, inside the round rings, with a heart crystal on it and three small gold stars on the rings. A star inside a ring can be read as a pentacle; this one is a solid star, not a line figure. Not readable in the side view.
- Bent crown point on the bottom collar (rows about 3090 to 3190): stays, named by the second look; take the crown from the front.

<!-- second look: end -->
