# BD201 Lion's fanfare hand cannon - top and back views - notes

Stage 1, step 11: top view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 12:38 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - BD201 Lion's fanfare hand cannon top view - 3840x2160.png` (take `top_t3`)
- `Fantasy RPG Weapon Pack 2 - BD201 Lion's fanfare hand cannon front, top and back views - 1920x3772.jpg`
- No back picture: the back row of the sheet is the approved front flipped top to bottom (turn it half a turn for the weapon the right way up) by script.
- Front the top view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - BD201 Lion's fanfare hand cannon final picture - 3840x2160.png`
- Takes: `BD201/takes/`. Placed pictures, masks, records: `BD201/work/`.

## Method

1. Reference image: the approved front reduced to 2048x1152 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 16:9, that one reference, prompt unchanged from `prompts/BD201.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark cols from the outline, front against top. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon cols | across |
|---|---|---|---|---|
| top_t3 | BD201_top_t3.png | 1.4044 | 150-3689 | 714-1447 |
| top_t4 | BD201_top_t4.png | 1.3988 | 150-3691 | 122-2038 |

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| top_t1 | `top` | no | Doubled: the side view of the approved picture was kept and a second weapon, seen from above, was drawn under it. Tassel shown. |
| top_t2 | `top2` | no | Doubled in the same way. |
| top_t3 | `top3` | kept as the best take, FAILED the gate | One weapon, seen from above. Blade, trigger, guard not drawn. Three places along the length are off by more than 0.5 % (see Faults). |
| top_t4 | `top3` | no | Doubled: side view kept, top view under it. |
| top_t5 | `top4` | no | Doubled, the two weapons touch at the lion's heads. |
| top_t6 | `top5` | no | Doubled, the two touch; a loose piece of tassel in the lower left corner. |
| top_t7 | `top4` | no | Doubled, the two touch; a loose piece of tassel in the lower left corner. |
| top_t8 | `top3` | no | One weapon from above, but a pale ghost of the side view is left over it and the tassel hangs down beside the butt as seen from the side. Not placed, not measured. |

No top view passed the gate within the cap of 8 calls. 6 of 8 takes kept the side view in the picture (MEASURED, counted at the look); the picture model edits the reference rather than drawing a new view.

## Numbers

Weapon length 3539 px (cols 151 to 3689 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front col | top col | off, % of length | width front / top, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| butt end (top) | end, set by placing | 151 | 147 | -0.11 | - | - | ok |
| piston 1 cap, centre | by eye, good to about 15 px | 1216 | 1184 | -0.90 | - | - | FAIL |
| piston 2 cap, centre | by eye, good to about 15 px | 1388 | 1366 | -0.62 | - | - | FAIL |
| piston 3 cap, centre | by eye, good to about 15 px | 1560 | 1551 | -0.25 | - | - | ok |
| small brass ball, centre | by eye, good to about 15 px | 1687 | 1687 | +0.00 | - | - | ok |
| mane, front edge | by eye, good to about 15 px | 2540 | 2530 | -0.28 | - | - | ok |
| ear, middle | by eye, good to about 15 px | 3140 | 3170 | +0.85 | - | - | FAIL |
| lion's nose end (bottom) | end, set by placing | 3689 | 3691 | +0.06 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **FAIL**. Largest offset -0.90 % (piston 1 cap, centre). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - BD201 Lion's fanfare hand cannon top view - 3840x2160.png, 3840x2160, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 37290 px not exactly the ground colour, reaching 7.0 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

This is a top view, so the numbers are widths across the weapon as seen from above. All MEASURED with profile.py on top_t3, rows are places along the length in the working position (the same as picture columns in the 3840 wide picture).

- Grip, rows 500 to 700: 269 to 290 px across in the top view; 334 to 463 px in the front (that is the grip's depth seen from the side, a different measure). Believable as a slim grip.
- Valve block, rows 820 to 900: 315 to 328 px across.
- Barrel with coil, rows 1740 to 2400: 313 to 450 px across (coil in, coil out). In the front the run through the axis at the same rows is 337 to 471 px, but the blade lies against the barrel there, so the two were not gated against each other.
- Lion's head, widest at row 3040: 734 px across in the top view; the front is 791 px high at row 3000 and 823 px at row 3100. The head's width across is the picture model's guess.
- Blade: not seen from above (it is under the barrel). Its thickness is UNKNOWN.

## Faults

Gate: FAIL, 3 of 6 landmarks. All six are read by eye on a ruled strip (good to about 15 px); the outline gives no landmark that is the same from the side and from above, and no round part stands free in both views, so no round width could be gated.

- Piston 1 cap: row 1184 in the top view, 1216 in the front, 32 px (0.90 %) toward the butt. FAIL.
- Piston 2 cap: row 1366 against 1388, 22 px (0.62 %) toward the butt. FAIL.
- Ear: row about 3170 against about 3140, 30 px (0.85 %) toward the muzzle. FAIL.
- Piston 3 cap (-0.25 %), small ball (0.00 %), front edge of the mane (-0.28 %): inside the line.
- Piston caps (centres at rows 1184, 1366, 1551): drawn as silver domes inside knurled brass rings. The front shows plain knurled brass caps on thin stems. Take the caps from the front.
- Glowing windows (beside pistons 1 and 2): the top view shows a window on both sides of valves 1 and 2. The front shows two windows on the near side; whether the far side has windows is UNKNOWN. Do not take four windows from this picture.
- Clef (near the lock, rows read by eye about 700 to 800): the top view draws flat brass scroll pieces on both sides of the grip and a brass strip down the middle of the grip. In the front the clef is one upright flat piece on the lock; seen from above it should be one thin edge. The pieces in the top view are made up.
- Pearl inlay (butt end of the grip): drawn on both sides of the grip with a diamond panel each. The front shows one side only; the far side is UNKNOWN.
- Tassel: a few red fringe ends show at one edge of the butt (seen at full size, place not measured). The tassel itself is not drawn.
- Small brass knobs beside valve 3 (rows read by eye about 1490 to 1530, both edges): not in the front.
- The weapon is slanted very slightly in the picture; not measured.
- Coil: 5 turns and 4 engraved panels, as in the front (counted at full size). The engraving in the panels is made up.
- Marks: none seen at full size that read as real writing or a real emblem. The clef-like scrolls beside the grip are not a readable music sign.

## Do not mirror

The back row of the sheet is the approved front flipped top to bottom by script, so that the guide columns still line up; turned half a turn it is the back with the weapon the right way up. It is right for the outline only. Do not take these from it:

- The coil: a coil seen from behind slants the same way as from the front; the flipped picture shows it slanting the wrong way.
- The treble clef: flipped it is a different sign. From behind it is the same clef seen from its back, not a mirrored one.
- All engraving: the coil panels, the lock plate, the butt cap.
- The two glowing windows: whether the far side of the valves has windows is UNKNOWN.
- The lock plate with its small stone, the pearl inlay with its diamond panel: seen on the near side only; the far side is UNKNOWN.
- The tassel's cord and the way it hangs.
- The lion's face is one-sided in the picture (one eye, one ear); the far side is taken as the same by the head's own symmetry, not from the flipped picture's lighting.

## What the side view cannot tell

Read "side view" as "top view" for this weapon.

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the top view: invented; take engraving from the front only.
- The blade is hidden under the barrel: its thickness and how it joins the barrel are UNKNOWN. A view from below was not tried.
- Trigger, guard and tassel are hidden: their width across is UNKNOWN.
- The clef's thickness: UNKNOWN (the top view drew it wrongly).
- The far side of the valves, lock and grip: UNKNOWN.
- How wide the lion's head and mane are across: the picture model's guess; only the length places of ear and mane edge were compared, and the ear is 30 px off.
- Places along the length are good to about 15 px at best (read by eye) and two pistons and the ear are farther off than that.

## Verdict

Not passed. Usable only with named cautions: for the outline from above of grip, valve block, coil and lion's head, and to see that pistons stand in one row on top and the barrel is round. Take every place along the length from the front (pistons 1 and 2 and the ear are 22 to 32 px off in the top view). Do not take caps, windows, clef, inlay or engraving from it.

## Cost

8 picture calls of 8, none failed (MEASURED). 11 minutes from the first command (12:26 AM) to the writing of these notes (12:37 AM Mountain Time, MEASURED from the clock).

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1499 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1497 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `top` (3305 characters):

> Image 1 is the side view of one fantasy weapon lying with its long axis horizontal: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic TOP VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees up around the weapon's horizontal long axis and now looks straight down on the weapon from above. No perspective, no tilt, no three-quarter angle: a true plan view. The long axis stays horizontal in the middle of the picture; the end that is on the left in image 1 stays on the left, the end on the right stays on the right. The whole weapon is in frame at the same scale as image 1: its left end is at the same place across the picture as in image 1, its right end at the same place, and every part sits at the same place along the length as in image 1. Seen from above the weapon is a straight, slim shape, the same on both sides of its long axis. Parts that hang below the weapon in image 1 are underneath now and are hidden or seen end-on. Parts that stand up on top of the weapon in image 1 are seen from above, end-on. Round parts keep exactly the width they have in image 1. What is seen from above, from left to right: the dark wooden grip with its brass butt cap, seen from its top edge as a slim straight shape as thick as a pistol grip; the pearl inlays and the engraved lock plate lie on the grip's side faces and are seen edge-on only. The ring and the red tassel hang below the butt and are hidden under it. The treble clef is a flat brass plate that stands upright on top in the plane of image 1: from above it is one thin brass edge lying along the long axis, not a clef shape. The three valve pistons stand upright on top in one row along the long axis: from above each is seen end-on as a round knurled brass cap on the round top of its cylinder, three round caps in a row; their two glowing windows face sideways. Then the small brass ball, seen as a small round. The barrel is round and keeps exactly the width it has in image 1; the thick brass tube coiled five times round it is seen as five slanted bands crossing the barrel, with four engraved panels between them. The lion's head at the right end is round and as wide as it is high in image 1: from above it shows the top of the head, both ears, the brow and the nose pointing right, and the mane flowing back to the left on both sides; the open mouth, the fangs and the glow inside are underneath. The steel blade under the barrel is a thin flat plate in the plane of image 1: it is hidden under the barrel, at most a thin steel edge on the long axis, never seen broad. The trigger and the trigger guard hang below and are hidden. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `top2` (3859 characters):

> Image 1 shows one fantasy weapon from the side, lying with its long axis horizontal: a brass hand cannon with a lion's head at the muzzle. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and the place of each part along the length. Draw a NEW picture of the same weapon: its orthographic TOP VIEW, a plan view, for a 3D modeller's turnaround sheet. The camera is straight above the weapon and looks straight down on it. The side view of image 1 must not appear anywhere in the new picture. No perspective, no tilt, no three-quarter angle: a true plan view. The long axis stays horizontal in the middle of the picture; the end that is on the left in image 1 stays on the left, the end on the right stays on the right. The whole weapon is in frame at the same scale as image 1: its left end is at the same place across the picture as in image 1, its right end at the same place, and every part sits at the same place along the length as in image 1. Seen from above the weapon is a straight, slim shape, the same on both sides of its long axis. Parts that hang below the weapon in image 1 are underneath now and are hidden or seen end-on. Parts that stand up on top of the weapon in image 1 are seen from above, end-on. Round parts keep exactly the width they have in image 1. What is seen from above, from left to right: the dark wooden grip with its brass butt cap, seen from its top edge as a slim straight shape as thick as a pistol grip; the pearl inlays and the engraved lock plate lie on the grip's side faces and are seen edge-on only. The ring and the red tassel hang below the butt and are hidden under it. The treble clef is a flat brass plate that stands upright on top in the plane of image 1: from above it is one thin brass edge lying along the long axis, not a clef shape. The three valve pistons stand upright on top in one row along the long axis: from above each is seen end-on as a round knurled brass cap on the round top of its cylinder, three round caps in a row; their two glowing windows face sideways. Then the small brass ball, seen as a small round. The barrel is round and keeps exactly the width it has in image 1; the thick brass tube coiled five times round it is seen as five slanted bands crossing the barrel, with four engraved panels between them. The lion's head at the right end is round and as wide as it is high in image 1: from above it shows the top of the head, both ears, the brow and the nose pointing right, and the mane flowing back to the left on both sides; the open mouth, the fangs and the glow inside are underneath. The steel blade under the barrel is a thin flat plate in the plane of image 1: it is hidden under the barrel, at most a thin steel edge on the long axis, never seen broad. The trigger and the trigger guard hang below and are hidden. There is exactly one weapon in the picture and it is drawn once: one grip, one row of three pistons, one barrel, one lion's head. The side view is not repeated above, below or behind it; no clef shape, no pistons seen from the side, no open mouth seen from the side, no trigger, no broad blade and no hanging tassel are in the picture. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `top3` (3722 characters):

> Image 1 is a reference for one fantasy weapon, a brass hand cannon with a lion's head at the muzzle, shown from its side on a plain grey background. Do not edit image 1 and do not copy its view. Draw a completely new picture on an empty grey background: the same weapon seen exactly from above, an orthographic top view (plan view) for a 3D modeller's turnaround sheet, as if the weapon of image 1 had been rolled a quarter turn about its long axis so that its top side now faces the camera. Only this one rolled weapon is in the picture. It lies across the middle of the picture's height; the upper quarter and the lower quarter of the picture are empty grey. No perspective, no tilt, no three-quarter angle: a true plan view. The long axis stays horizontal in the middle of the picture; the end that is on the left in image 1 stays on the left, the end on the right stays on the right. The whole weapon is in frame at the same scale as image 1: its left end is at the same place across the picture as in image 1, its right end at the same place, and every part sits at the same place along the length as in image 1. Seen from above the weapon is a straight, slim shape, the same on both sides of its long axis. Parts that hang below the weapon in image 1 are underneath now and are hidden or seen end-on. Parts that stand up on top of the weapon in image 1 are seen from above, end-on. Round parts keep exactly the width they have in image 1. What is seen from above, from left to right: the dark wooden grip with its brass butt cap, seen from its top edge as a slim straight shape as thick as a pistol grip; the pearl inlays and the engraved lock plate lie on the grip's side faces and are seen edge-on only. The ring and the red tassel hang below the butt and are hidden under it. The treble clef is a flat brass plate that stands upright on top in the plane of image 1: from above it is one thin brass edge lying along the long axis, not a clef shape. The three valve pistons stand upright on top in one row along the long axis: from above each is seen end-on as a round knurled brass cap on the round top of its cylinder, three round caps in a row; their two glowing windows face sideways. Then the small brass ball, seen as a small round. The barrel is round and keeps exactly the width it has in image 1; the thick brass tube coiled five times round it is seen as five slanted bands crossing the barrel, with four engraved panels between them. The lion's head at the right end is round and as wide as it is high in image 1: from above it shows the top of the head, both ears, the brow and the nose pointing right, and the mane flowing back to the left on both sides; the open mouth, the fangs and the glow inside are underneath. The steel blade under the barrel is a thin flat plate in the plane of image 1: it is hidden under the barrel, at most a thin steel edge on the long axis, never seen broad. The trigger and the trigger guard hang below and are hidden. There is exactly one weapon in the picture and it is drawn once: one grip, one row of three pistons, one barrel, one lion's head. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `top4` (4154 characters):

> Image 1 is a reference for one fantasy weapon, a brass hand cannon with a lion's head at the muzzle, shown from its side on a plain grey background. Do not edit image 1 and do not copy its view. Draw a completely new picture on an empty grey background: the same weapon seen exactly from above, an orthographic top view (plan view) for a 3D modeller's turnaround sheet, as if the weapon of image 1 had been rolled a quarter turn about its long axis so that its top side now faces the camera. Only this one rolled weapon is in the picture. It lies across the middle of the picture's height; the upper quarter and the lower quarter of the picture are empty grey. No perspective, no tilt, no three-quarter angle: a true plan view. The long axis stays horizontal in the middle of the picture; the end that is on the left in image 1 stays on the left, the end on the right stays on the right. The whole weapon is in frame at the same scale as image 1: its left end is at the same place across the picture as in image 1, its right end at the same place, and every part sits at the same place along the length as in image 1. Seen from above the weapon is a straight, slim shape, the same on both sides of its long axis. Parts that hang below the weapon in image 1 are underneath now and are hidden or seen end-on. Parts that stand up on top of the weapon in image 1 are seen from above, end-on. Round parts keep exactly the width they have in image 1. What is seen from above, from left to right: the dark wooden grip with its brass butt cap, seen from its top edge as a slim straight shape as thick as a pistol grip; the pearl inlays and the engraved lock plate lie on the grip's side faces and are seen edge-on only. The ring and the red tassel hang below the butt and are hidden under it. The treble clef is a flat brass plate that stands upright on top in the plane of image 1: from above it is one thin brass edge lying along the long axis, not a clef shape. The three valve pistons stand upright on top in one row along the long axis: from above each is seen end-on as a round knurled brass cap on the round top of its cylinder, three round caps in a row; their two glowing windows face sideways. Then the small brass ball, seen as a small round. The barrel is round and keeps exactly the width it has in image 1; the thick brass tube coiled five times round it is seen as five slanted bands crossing the barrel, with four engraved panels between them. The lion's head at the right end is round and as wide as it is high in image 1: from above it shows the top of the head, both ears, the brow and the nose pointing right, and the mane flowing back to the left on both sides; the open mouth, the fangs and the glow inside are underneath. The steel blade under the barrel is a thin flat plate in the plane of image 1: it is hidden under the barrel, at most a thin steel edge on the long axis, never seen broad. The trigger and the trigger guard hang below and are hidden. Places along the length, measured from the left end of the weapon as in image 1: the three piston caps are at 30, 35 and 40 percent of the length and evenly spaced, the small brass ball at 43 percent, the five turns of the coil cross the middle line at 47, 52, 57, 63 and 68 percent, and the lion's mane begins at 69 percent. The barrel is a straight tube of one width from the pistons to the mane; it is not seen along its length. There is exactly one weapon in the picture and it is drawn once: one grip, one row of three pistons, one barrel, one lion's head. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `top5` (4236 characters):

> Image 1 is a reference for one fantasy weapon, a brass hand cannon with a lion's head at the muzzle, shown from its side on a plain grey background. Do not edit image 1 and do not copy its view. Draw one completely new picture that shows one thing only: the same weapon seen exactly from above, in an orthographic top view (plan view), as if the weapon of image 1 had been rolled a quarter turn about its long axis so that its top side now faces the camera. The new picture is not a sheet of several views and not a comparison: it holds a single drawing of the weapon, the top view, and the side view of image 1 is gone from it. The single weapon lies across the middle of the picture's height; above it and below it there is only empty grey. No perspective, no tilt, no three-quarter angle: a true plan view. The long axis stays horizontal in the middle of the picture; the end that is on the left in image 1 stays on the left, the end on the right stays on the right. The whole weapon is in frame at the same scale as image 1: its left end is at the same place across the picture as in image 1, its right end at the same place, and every part sits at the same place along the length as in image 1. Seen from above the weapon is a straight, slim shape, the same on both sides of its long axis. Parts that hang below the weapon in image 1 are underneath now and are hidden or seen end-on. Parts that stand up on top of the weapon in image 1 are seen from above, end-on. Round parts keep exactly the width they have in image 1. What is seen from above, from left to right: the dark wooden grip with its brass butt cap, seen from its top edge as a slim straight shape as thick as a pistol grip; the pearl inlays and the engraved lock plate lie on the grip's side faces and are seen edge-on only. The ring and the red tassel hang below the butt and are hidden under it. The treble clef is a flat brass plate that stands upright on top in the plane of image 1: from above it is one thin brass edge lying along the long axis, not a clef shape. The three valve pistons stand upright on top in one row along the long axis: from above each is seen end-on as a round knurled brass cap on the round top of its cylinder, three round caps in a row; their two glowing windows face sideways. Then the small brass ball, seen as a small round. The barrel is round and keeps exactly the width it has in image 1; the thick brass tube coiled five times round it is seen as five slanted bands crossing the barrel, with four engraved panels between them. The lion's head at the right end is round and as wide as it is high in image 1: from above it shows the top of the head, both ears, the brow and the nose pointing right, and the mane flowing back to the left on both sides; the open mouth, the fangs and the glow inside are underneath. The steel blade under the barrel is a thin flat plate in the plane of image 1: it is hidden under the barrel, at most a thin steel edge on the long axis, never seen broad. The trigger and the trigger guard hang below and are hidden. Places along the length, measured from the left end of the weapon as in image 1: the three piston caps are at 30, 35 and 40 percent of the length and evenly spaced, the small brass ball at 43 percent, the five turns of the coil cross the middle line at 47, 52, 57, 63 and 68 percent, and the lion's mane begins at 69 percent. The barrel is a straight tube of one width from the pistons to the mane; it is not seen along its length. There is exactly one weapon in the picture and it is drawn once: one grip, one row of three pistons, one barrel, one lion's head. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By trickster_b_worker, Dec 4, 2026, 1:01 AM Mountain Time.
Looked at: top view in 3 pieces at 100 % (cols 127 to 3547) and its last 250 cols; approved front in 2 pieces at 50 %; butt, small ball and tassel ends at 160 to 300 %; findings.md.

### Marks
- No writing, number or rune found in the top view (by eye). The treble clef, a real music sign, is in the front only and is named in the notes.
- Brass finial on the pearl inlay at the butt: in the front (rows about 940 to 1130, cols about 230 to 400) it is a pointed leaf with two curls, close in kind to a fleur-de-lis or a spade. The top view draws a like shape on both sides of the butt (rows about 935 to 960 and 1225 to 1265, cols about 270 to 380), where it reads as a small bar with a cross-piece and curled ends. I do not read either as a real emblem; not sure. The view's notes do not name it.

### Not named in the notes
- Small ball at the start of the coil, changed and doubled: the front has one brass ball on top of the barrel (about col 1670, row 405). The top view has a pearl-white round stud on the middle line (rows about 1040 to 1100, cols about 1655 to 1715) and also a brass dome on the far edge (rows about 885 to 925, cols about 1660 to 1740). By eye. The notes gate "small ball (0.00 %)" but do not say it is drawn twice and in another material.
- Tassel ends: five red tips at rows about 1270 to 1300, cols about 275 to 375 (by eye; the notes say "place not measured").
- Ground: no speck, haze or hole found. MEASURED: no exact-ground patch inside the outline; one 57 px bit at rows 1237 to 1241, cols 383 to 407 is the pale edge of the pearl inlay, grey like the ground, not a loose part.

### Notes that are wrong
- none found (checked: 5 coil turns and 4 panels, three silver domes in knurled rings, windows on both sides of valves 1 and 2, knobs beside valve 3, scroll pieces and middle strip on the grip, inlay with a panel on both sides, no blade, trigger or guard).

### Do-not-mirror list
- complete

Verdict: notes need the lines above (the doubled small ball; the butt finial as a mark to name).

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- NAMED, not sure: the brass finial on the pearl inlay at the butt (front rows about 940 to 1130, cols about 230 to 400) is a pointed leaf with two curls, in kind close to a fleur-de-lis or a spade. The lead looked at 2.6x: scroll ornament, not an emblem. The top view draws a like shape on both sides of the butt.
- The small ball is drawn twice and in another material in the top view (a pearl-white stud on the middle line and a brass dome on the far edge). Stays, named: the front has one brass ball; build one.

<!-- second look: end -->
