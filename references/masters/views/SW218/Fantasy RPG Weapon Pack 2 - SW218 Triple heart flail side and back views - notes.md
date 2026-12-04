# SW218 Triple heart flail - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 1:15 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - SW218 Triple heart flail side view - 2160x3840.png` (take `side_t3s`)
- `Fantasy RPG Weapon Pack 2 - SW218 Triple heart flail front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - SW218 Triple heart flail final picture - 2160x3840.png`
- Takes: `SW218/takes/`. Placed pictures, masks, records: `SW218/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/SW218.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t2 | SW218_side_t2.png | 1.4130 | 322-3515 | 622-2075 |
| side_t3 | SW218_side_t3.png | 1.3982 | 322-3516 | 700-2074 |
| side_t3s | SW218_side_t3.png | 1.3982 | 322-3516 | 700-2074 |

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side2` | no | rejected at first look: the head came back as half a front view (half the heart outline with four spikes to the left) joined to a narrow cage, a mix of front and side |
| side_t2 | `side3` | no | head a narrow cage, the same left and right, but the heights failed the gate (MEASURED again after the tool change of 12:23 AM): handle drawn too low and long (end pearl widest +1.06 % of the height, end pearl bottom +1.06 %, middle collar +0.85 %), tassel pearl +0.63 %. It drew the cage 681 px deep |
| side_t3 | `side4` | yes, as `side_t3s` | `side3` plus sentences that pin the handle's length and the tassel's heights. Gate passes. `side_t3s` is the same take cut out again with one hand point (take pixel 1409,1305) because the cut-out had left the inside of the loop on top of the handle shut |

How this view is laid out (STATED): a flail hangs loose, so a turn of the whole picture by 90 degrees would fold chain, head and handle into one column. The wording therefore keeps the handle and the chain where the approved front has them and turns ONLY the head (crown, cage, cone, tassel) a quarter turn about its own upright middle line. The handle and the chain in the side picture are the front again, not their side.

## Numbers

Weapon length 3193 px (rows 322 to 3514 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| chain top (highest link) | end, set by placing | 322 | 319 | -0.09 | - | - | ok |
| crown widest | from the outline | 1133 | 1127 | -0.19 | 367 / 367 | +0.0 % | ok |
| link under the cage's cone narrowest | from the outline | 2464 | 2464 | +0.00 | 23 / 19 | - | ok |
| tassel large pearl widest | from the outline | 2578 | 2579 | +0.03 | 129 / 132 | +2.3 % | ok |
| handle top collar upper rim widest | from the outline | 1871 | 1872 | +0.03 | 176 / 176 | - | ok |
| handle middle collar widest | from the outline | 2701 | 2703 | +0.06 | 176 / 181 | - | ok |
| handle end pearl widest | from the outline | 3363 | 3367 | +0.13 | 185 / 183 | - | ok |
| handle end pearl bottom | end, set by placing | 3456 | 3458 | +0.06 | - | - | ok |
| tassel drop tip (bottom) | end, set by placing | 3514 | 3518 | +0.13 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset -0.19 % (crown widest). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - SW218 Triple heart flail side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 128805 px not exactly the ground colour, reaching 7.0 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

MEASURED on the pictures' own pixels, more than 12 levels off the ground, front and side alike (`SW218/widths.py`; the same way `landmarks.py` measures since 12:23 AM). Px in the 2160x3840 picture, front width / side width:

- Crown, widest row: 367 / 367. Round part, agrees.
- Cage (the head): front outline at row 1500, a row with no spike, 1,046 wide; side 541 at its widest (row 1606), 441 at row 1400, 518 at row 1800, 422 at row 2000, 259 at row 2200. STATED: the 541 is the cage's depth as the picture model guessed it, about half the heart's width. It is a guess: take 2 drew the same cage 681 px deep. Nothing in the approved front fixes this depth.
- Link under the cone, narrowest: 23 / 19.
- Tassel: large pearl 129 / 132; leaf cap 182 / 182; widest across the drops 342 (row 3340) / 343 (row 3344). Round bundle, agrees.
- Handle (not turned, see above): top collar rim 176 / 176; white part 138 to 141 / 139 to 143; middle collar 176 / 181; end pearl 185 / 183. Agrees within 3 %.
- Heart crystals: not measurable in the side view (they sit behind the centre bar): UNKNOWN.
- Heart links of the chain: not turned, so their thickness is UNKNOWN.

## Faults

- Chain and handle are the front again (asked for, see Takes). Their place in the side picture means nothing: the chain hangs loose and has no fixed place. The ribbon wrap on the handle shows the same slant and the same stitched edges as in the front, so it tells nothing about the wrap's other side.
- Cage sides (rows about 1290 to 2250): the side picture shows an upright flat bar down the middle from the crown to the cone and scrolls on both flanks of the cage. The approved front shows scrolls only in the heart's face. The flank scrolls, the centre bar and the depth are the picture model's invention. Do not copy the scroll pattern from the side picture.
- Heart crystals: the front has three, one below another. In the side picture two narrow stones can be made out behind the centre bar (rows about 1530 to 1720 and 1800 to 1915, by eye); a third cannot be told apart from the spikes in front of it. Count them from the front.
- Crystal spikes: four are seen on the middle line, the four of the near side: one pointing up in front of the crown (rows about 1120 to 1360 by eye; the front's upper spike tips are at row 1113, MEASURED), one end-on as a small faceted stone at about row 1675, two pointing down (rows about 1915 to 2120 and 2160 to 2385 by eye; the front's lowest spike tip is at row 2362, MEASURED). The lowest spike's tip lies over the cone. The spike in front of the crown hides the crown's middle; take the crown from the front. The four spikes of the far side are hidden.
- Tassel (rows about 2700 to 3516): same arrangement as in the front (three strings in front, two behind, five drops); it looks like the front again, not like a turned view.
- A thin darker line runs along the outline of the chain links in the side picture that the front does not have. Small.
- Cut-out: the inside of the loop on top of the handle (near x 1940 to 2010, y 1790 to 1850) was left shut and was opened with one hand point; all ten heart links are open. Nothing bitten found at full size.
- Effects: no flare, haze, ray or sparkle found outside the stones at full size. The pink light on the inner faces of the lower cage bars (rows about 1900 to 2250) is in the front too.
- Marks: no real writing, real rune or real emblem seen at full size in the side view. The crown's band is speckled as in the front; nothing can be read. (put right after the second look, 1:13 AM MT: the second look saw, in the side view only, right of the spike at rows about 1250 to 1260, cols about 1005 to 1040, one small dark wavy line with two loops on a smooth patch; it reads as a tiny scroll, the nearest letter reading would be a joined "sa" or "ua", not sure, not a word (by eye at 3x; I looked at 4x and see the same line). In the front the tiny pale marks on the band run from col about 860 to 945 (rows about 1245 to 1255) and look like sham letters or digits; nothing readable (by eye))

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The ribbon wrap on the handle and its stitched edges: a spiral keeps its hand when seen from behind; the flipped picture shows it wrong-handed.
- The chain: which link passes in front of which, and where the chain hangs. It hangs loose anyway.
- The cage bars and scrolls: which bar crosses in front of which. From behind the order is the other way round; the flipped picture keeps the front's order.
- The tassel: three strings hang in front and two behind in the front picture; from behind it is the other way round.
- The tiny pale marks on the crown's band (front, cols about 860 to 945, rows about 1245 to 1255, read by the second look, trickster_b_worker, by eye at 3x; the maker's first reading was x 908 to 946, y 1245 to 1255, which is too narrow): a flipped mark is a different mark; take them from the front only. (put right after the second look, 1:15 AM MT)
- The facets and the white burst of the three heart crystals: the front shows their front faces only. What their backs look like is not known from any picture: UNKNOWN.
- The small wire coil between the cone and the large pearl (front rows about 2455 to 2505, cols about 950 to 1010, by eye): a wound spiral; a spiral keeps its hand when seen from behind, the flipped picture shows it wrong-handed. The side view draws it as a ring with loops, not a spiral; take the coil from the front only. (put right after the second look, 1:13 AM MT)
- Nothing else one-sided seen: crown, cone, pearls, collars and studs look the same from both sides as far as the front shows.

## What the side view cannot tell

- Chain positions in the side view mean nothing; the same holds for where the handle sits. Both were kept as in the front on purpose.
- Thickness of flat parts: the picture model's guess, not a measure. Here: the cage's depth (541 px in the kept take, 681 px in take 2).
- Depth of gems and of anything set into a face: made up. Here: the depth of the three heart crystals is hidden and UNKNOWN; the depth of the spikes' sockets is the model's.
- All engraving and marks in the side view: invented; take engraving from the front only.
- The thickness of the heart links of the chain, and the side of the handle's loop: not shown, UNKNOWN.
- The far side of the head (four spikes, the cage's other flank) is hidden. The opposite side (90 degrees left) was not made: the head is the same left and right in the front, so it would show the same.

## Verdict

Usable with named cautions. Use it for the heights of the head's parts, for the round widths (crown, cone, pearl, cap, tassel) and as one believable reading of the cage seen edge-on. Cautions: (1) handle and chain are the front again and their places mean nothing; (2) the cage's depth, its centre bar and its flank scrolls are invented, and two takes gave two depths; (3) count heart crystals and spikes from the front, not from here.

## Cost

Picture calls: 3 (MEASURED; none failed; cap 5). Minutes: 10, from the first command at 12:12 AM to the first notes at 12:22 AM, December 4, 2026, Mountain Time (MEASURED from the clock). Measured again with the changed tools and labelled at 12:25 AM; no new call.

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1499 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1497 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (3153 characters):

> Image 1 shows one fantasy weapon from the front: a flail: a heart-shaped openwork cage with a crown on top and a pearl tassel below, joined by a chain of heart-shaped links to a straight handle. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. This weapon has loose hanging parts, so this view keeps every part at the place and the height it has in image 1 and shows the head from its side. The handle stays on the right, at the same place and height as in image 1; it is round, so it looks as it does in image 1 and is as wide as in image 1: the loop on top, the collars with round studs, the white upper part, the pink ribbon wrap and the pearl at the end. The chain of heart-shaped links stays where it is in image 1, from the loop of the handle up and over to the ring on the crown, its highest link at the same height as in image 1. The head stays on the left at the same height as in image 1, but it is turned a quarter turn about its own vertical axis, so the camera looks exactly at its side. What the head shows from there, from top to bottom: the ring and the crown, which is round and as wide as in image 1. Under it the heart-shaped cage seen edge-on: it is NOT a heart shape from here but a narrow upright cage about as wide as the crown, its smooth rose-gold bars and scrolls running from the crown down to the point at the bottom. Do not show the heart-shaped face of the cage. Inside it the three pink heart crystals hang one below another, seen from the side as narrow faceted stones. The pink crystal spikes lie in the flat plane of the heart, so from here they do not stick out to the left or to the right; they lie in front of and behind the narrow cage, close to its middle line. Under the point of the cage the small cone, the large pearl, the leaf-shaped cap and the tassel of pearl strings with crystal drops are round and look as they do in image 1, as wide as in image 1. There is exactly one cage, one crown, one tassel, one chain and one handle. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (3419 characters):

> Image 1 shows one fantasy weapon from the front: a flail: a heart-shaped openwork cage with a crown on top and a pearl tassel below, joined by a chain of heart-shaped links to a straight handle. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. This weapon has loose hanging parts, so this view keeps the handle and the chain exactly as they are in image 1 and shows only the head from its side. The handle stays on the right, at the same place and height as in image 1, and looks as it does in image 1: the loop on top, the collars with round studs, the white upper part, the pink ribbon wrap and the pearl at the end. The chain of heart-shaped links stays where it is in image 1, from the loop of the handle up and over to the ring on the crown. The head hangs on the left at the same height as in image 1, but it has been turned exactly a quarter turn about its own vertical middle line, so the camera looks straight at the thin edge of the heart. In image 1 the heart is wide; in this picture the head is narrow. Its outline is one narrow upright almond shape, the same on its left as on its right, mirrored about its own vertical middle line: under the ring the round crown, as wide as in image 1; under the crown the cage, at its widest only about as wide as the crown, its smooth rose-gold bars and scrolls bowing out a little and running down to one point at the bottom. No heart outline and no half heart outline can be seen anywhere in the head. Inside the narrow cage the three pink heart crystals hang one below another on the middle line, seen from their thin side as narrow faceted stones. The pink crystal spikes all lie in the flat plane of the heart, which is seen edge-on, so not one spike points to the left or to the right: they are seen on the middle line of the cage, in front of its bars, pointing up, straight at the camera or down. Nothing of the head reaches further left or right than the crown does, except a slight bulge of the cage bars. Under the point of the cage the small cone, the large pearl, the leaf-shaped cap and the tassel of pearl strings with crystal drops are round and look as they do in image 1, as wide as in image 1. There is exactly one cage, one crown, one tassel, one chain and one handle. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side4` (3919 characters):

> Image 1 shows one fantasy weapon from the front: a flail: a heart-shaped openwork cage with a crown on top and a pearl tassel below, joined by a chain of heart-shaped links to a straight handle. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. This weapon has loose hanging parts, so this view keeps the handle and the chain exactly as they are in image 1 and shows only the head from its side. The handle stays on the right, at the same place and height as in image 1, and looks as it does in image 1: the loop on top, the collars with round studs, the white upper part, the pink ribbon wrap and the pearl at the end. The chain of heart-shaped links stays where it is in image 1, from the loop of the handle up and over to the ring on the crown. The head hangs on the left at the same height as in image 1, but it has been turned exactly a quarter turn about its own vertical middle line, so the camera looks straight at the thin edge of the heart. In image 1 the heart is wide; in this picture the head is narrow. Its outline is one narrow upright almond shape, the same on its left as on its right, mirrored about its own vertical middle line: under the ring the round crown, as wide as in image 1; under the crown the cage, at its widest only about as wide as the crown, its smooth rose-gold bars and scrolls bowing out a little and running down to one point at the bottom. No heart outline and no half heart outline can be seen anywhere in the head. Inside the narrow cage the three pink heart crystals hang one below another on the middle line, seen from their thin side as narrow faceted stones. The pink crystal spikes all lie in the flat plane of the heart, which is seen edge-on, so not one spike points to the left or to the right: they are seen on the middle line of the cage, in front of its bars, pointing up, straight at the camera or down. Nothing of the head reaches further left or right than the crown does, except a slight bulge of the cage bars. Under the point of the cage the small cone, the large pearl, the leaf-shaped cap and the tassel of pearl strings with crystal drops are round and look as they do in image 1, as wide as in image 1. There is exactly one cage, one crown, one tassel, one chain and one handle. Keep the heights of image 1 exactly. The handle is exactly as long as in image 1 and not longer: its loop begins at the same height as in image 1 and the pearl at its end stops at the same height as in image 1, clearly higher than the tips of the tassel's crystal drops, by the same amount as in image 1. The tips of the crystal drops are the lowest point of the picture. The large pearl of the tassel, the leaf-shaped cap and the pearl strings sit at the same heights and are as long as in image 1. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By trickster_b_worker, Dec 4, 2026, 1:08 AM Mountain Time.
Looked at: side view in 8 pieces at 100 % (rows 294 to 3543), three zooms at 3x and 4x (crown band, lower spike sockets, chain and wire coil); approved front in 2 pieces at 50 % and the same zooms; findings.md.

### Marks
- Side view only, crown band right of the spike (rows about 1250 to 1260, cols about 1005 to 1040): one small dark wavy line with two loops on a smooth patch. It reads as a tiny scroll; the nearest letter reading would be a joined "sa" or "ua". Not sure; I do not read it as a word. By eye at 3x. The notes say nothing can be read on the band.
- Side view only, round the socket of the lowest spike (rows about 1920 to 2190, cols about 880 to 1070): the spike between the two out-curling scrolls, the beaded band at row 2130 and the two small curls under it give a lily-like group, near a fleur-de-lis seen point down. Not sure. It is part of the flank scrolls the notes already call invented and say not to copy.
- Approved front, crown band (rows about 1245 to 1255): the tiny pale marks run from col about 860 to 945, wider than the notes' 908 to 946, and look like sham letters or digits; nothing readable. By eye at 3x.
- No hate sign, number or rune found.

### Not named in the notes
- none found. MEASURED: no bit apart from the main shape; the exact-ground patches inside the outline are the heart links, the crown and the cage openings. Chain compared link by link with the front at rows 340 to 760: the same ten links, same rope marks on the joining rings.

### Notes that are wrong
- none found (spike rows, the two stones behind the centre bar, the opened handle loop and the tassel rows agree with the picture within about 20 rows).

### Do-not-mirror list
- Missing: the small wire coil between the cone and the large pearl (front rows about 2455 to 2505, cols about 950 to 1010) is a wound spiral; flipped it is wrong-handed. The side view draws it as a ring with loops, not a spiral.

Verdict: notes need the lines above (the two side-view marks; the wire coil).

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- NAMED, side view only: a tiny dark wavy line with two loops on the crown band (rows about 1250 to 1260, cols about 1005 to 1040, 35 px). The lead looked at 7x: a scroll squiggle that could be taken for two joined letters ("sa", "ua"); not a word. Do not copy it; the band's engraving comes from the front.
- NAMED, approved front: the tiny pale marks on the crown band (rows about 1245 to 1255, cols about 860 to 945) look like sham letters or digits; nothing readable (lead at 6x: the same). In the build the band gets plain scroll engraving unless Brandon says otherwise.
- NAMED, side view only: the scrolls round the lowest spike's socket (rows about 1920 to 2190) come near a fleur-de-lis seen point down. They belong to the flank scrolls the notes already call invented: do not copy.
- The wire coil is added to the do-not-mirror list in the notes above.
- Added 1:35 AM, MEASURED by the lead (`mask_narrow.py`): in rows 983 to 1014 (cols 906 to 1980) the side view's cut-out mask holds 78.5 px a row (middle value) and the picture shows 27 px more: the soft rims of the many thin edges that cross those rows, a few px each. Widths of thin parts from the side columns of the outline numbers are a few px too small on each edge there. Nothing was changed.

<!-- second look: end -->
