# BD197 Cathedral bell flail - side and back views - notes

**SIDE: head turned a quarter turn; handle and chain are the front again and mean nothing here.** (This line was added by `SW218/label_head_only.py`; the sheet says the same over its SIDE column.)

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 12:31 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - BD197 Cathedral bell flail side view - 2160x3840.png` (take `side_t2`)
- `Fantasy RPG Weapon Pack 2 - BD197 Cathedral bell flail front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - BD197 Cathedral bell flail final picture - 2160x3840.png`
- Takes: `BD197/takes/`. Placed pictures, masks, records: `BD197/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/BD197.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t2 | BD197_side_t2.png | 1.3984 | 280-3555 | 408-2072 |

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side2` | no | head turned as asked (yoke end-on, one lion head-on, bell as in the front), but a pale see-through copy of the second lion stayed in the ground right of the yoke: a doubled part |
| side_t2 | `side3` | yes | `side2` plus sentences that say the far lion is hidden and that the ground beside the yoke is empty. No copy of the lion. Gate passes |

How this view is laid out (STATED): a flail hangs loose, so a turn of the whole picture by 90 degrees would put the leaning haft and the chain in front of the bell. The wording therefore keeps the haft and the chain where the approved front has them and turns ONLY the head (yoke with lions, hanger, bell, spiked ball) a quarter turn about the bell's own upright middle line, the camera looking at the yoke's right-hand end. The haft and the chain in the side picture are the front again, not their side. The rope with the two tassels hangs at the yoke's far end and was asked to be hidden behind the bell; it is not in the side picture at all.

## Numbers

Weapon length 3274 px (rows 281 to 3554 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| chain top (highest link) | end, set by placing | 281 | 277 | -0.12 | - | - | ok |
| bell lion-mask band widest | from the outline | 1528 | 1526 | -0.06 | 868 / 866 | -0.2 % | ok |
| bell waist narrowest | from the outline | 1676 | 1684 | +0.24 | 696 / 696 | +0.0 % | ok |
| bell rim widest (from col 440) | from the outline | 2254 | 2270 | +0.49 | 1107 / 1096 | - | ok |
| spiked ball widest, spike tip to spike tip | from the outline | 2568 | 2566 | -0.06 | 526 / 527 | +0.2 % | ok |
| spiked ball lowest spike tip | end, set by placing | 2830 | 2829 | -0.03 | - | - | ok |
| haft brass ring above the grip widest | from the outline | 2370 | 2378 | +0.24 | 181 / 179 | - | ok |
| haft end cap widest | from the outline | 3498 | 3498 | +0.00 | 182 / 181 | - | ok |
| haft end cap bottom | end, set by placing | 3554 | 3558 | +0.12 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset +0.49 % (bell rim widest (from col 440)). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - BD197 Cathedral bell flail side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 80341 px not exactly the ground colour, reaching 6.4 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

MEASURED on the pictures' own pixels, more than 12 levels off the ground, front and side alike (`SW218/widths.py` and `landmarks.py`). Px in the 2160x3840 picture, front width / side width:

- Yoke: in the front the beam with its end caps is 1,337 long at row 940 (cols 303 to 1639). End-on in the side picture it is 259 to 268 wide at rows 820 to 980. STATED: that is the beam's depth as the picture model guessed it, a brass end plate about as wide as the beam is tall. Nothing in the approved front fixes this depth.
- Lion on the yoke, head-on: 192 to 247 wide at rows 600 to 780. The model's guess of a lion's width.
- Hanger between yoke and bell: 328 wide at row 1060 in the side picture. See Faults: it is drawn spread sideways as in the front.
- Bell, lion-mask band widest: 868 / 866. Waist narrowest: 696 / 696. Round part, agrees.
- Bell rim: measured from col 440 (in the front the tassels hide the rim's left end) 1,107 / 1,096. In the side picture, where nothing hides it, the rim is 1,125 wide at row 2260 (cols 409 to 1533).
- Spiked ball, spike tip to spike tip: 526 / 527. Agrees.
- Haft (not turned): brass ring above the grip 181 / 179; end cap 182 / 181. The haft's left and right edges lie within 4 px of the front's at the rows read (every 60 rows from 1450 to 3490); at row 1390, on the brass cap, the right edge is 10 px further in.
- Chain (not turned): thickness of the links seen from their side is UNKNOWN.

## Faults

- Chain and haft are the front again (asked for, see Takes). Their place in the side picture means nothing: the chain hangs loose and has no fixed place, and the haft hangs from it. Six open links were found at the same places as in the front within 5 px (MEASURED); the links were not counted one by one in the side picture.
- Lost: the rope with its knot and the two tassels (hidden by wording, but not even their lower ends show). Lost: the one chain link that hangs from the ring on the yoke's right end cap in the front (front, near x 1640 to 1700, y 1000 to 1190); in the side picture that ring hangs on the end plate with no link.
- Lost from view: the far lion, the wooden beam and the two engraved brass straps. They are behind the near lion and the end plate.
- Lion (rows about 550 to 870): the front shows two lions LYING along the beam with one paw stretched forward. The side picture shows one lion that reads as sitting upright with both front paws on the top edge of the end plate. Take the lions' pose from the front.
- End plate (rows about 860 to 1120): a plain square brass plate with a ring on a small staple. The front shows a narrow brass band round the beam's end with the ring on its end face. The plate's size and the staple are invented.
- Hanger (rows about 1000 to 1140): two lugs stand left and right of the end plate, 328 px apart outside to outside. In the front the hanger is also spread left and right. It cannot be spread both along the beam and across it; the side picture has copied the front here. Build the hanger from the front.
- Bell band of music (rows about 1760 to 1990): eight or nine note shapes against seven in the front, at other places. Made up. The lion masks (three whole and two at the edges, as in the front) and the scroll band above the rim are near copies of the front.
- Bell rim: the front shows the bell from a little below, so the warm gold inside is seen as a wide oval; the side picture shows the rim square-on and almost nothing of the inside. That is why the rim's widest row reads 16 px lower in the side picture (+0.49 % of the height, just inside the gate).
- Spiked ball: same twelve spikes at the same places as in the front; it looks like the front again, not like a turned ball.
- A small pale spot in the ground of the raw take (right of the lion, about a third of the way from the lion to the chain) is not in the placed picture: the ground there is exact (0 pixels off, MEASURED).
- Cut-out: nothing bitten or left shut found at full size. No flare, haze or sparkle found.
- Marks: the notes on the band are plain note shapes on five lines, as in the front. No clef, letter, number, rune or emblem can be read at full size. The lions are plain lions.

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The leather wrap on the haft: a spiral keeps its hand when seen from behind; the flipped picture shows it wrong-handed.
- The twisted rope and its knot: same.
- The chain: which link passes in front of which, and where it hangs. It hangs loose anyway.
- The band of music: flipped notes are different notes, and their stems and flags point the wrong way. Take the band from the front only. What is on the bell's far side is not known from any picture: UNKNOWN.
- The engraving on the two brass straps, the leaf band on the shoulder and the scroll band above the rim: take them from the front only.
- The two lions: in the front each looks outward, away from the middle. From behind each would be seen from its other flank; the flipped picture shows the front flanks again.
- The yoke's far side, and whether the brass straps go all round: UNKNOWN.
- The link from the yoke's end ring that ends behind the haft's cap: where it goes is UNKNOWN (the notes on the final picture say so too).

## What the side view cannot tell

- Chain positions in the side view mean nothing; the same holds for where the haft sits. Both were kept as in the front on purpose.
- Thickness of flat parts: the picture model's guess, not a measure. Here: the yoke's depth (259 to 268 px) and the lion's width.
- Depth of gems and of anything set into a face: made up. Here: how far the lion masks stand out from the bell is taken from the front's outline only.
- All engraving and marks in the side view: invented; take engraving from the front only.
- Hidden in this view: the rope and tassels, the far lion, the wooden beam, the brass straps, the ring on top of the yoke where the chain starts. Their depth is UNKNOWN. The opposite side (camera at the yoke's left end, where the rope hangs) was not made.
- The bell and the ball are round, so the side picture shows the same as the front and adds nothing beyond the rim seen square-on.

## Verdict

Usable with named cautions. Use it for the heights and round widths of the bell and the spiked ball, and as one reading of the yoke seen end-on. Cautions: (1) haft and chain are the front again and their places mean nothing; (2) the yoke's depth, the end plate, the sitting lion and the hanger lugs are invented or copied from the front, and the hanger and the lion's pose contradict the front; (3) rope, tassels and the end-ring link are missing; (4) the band of music is made up.

## Cost

Picture calls: 2 (MEASURED; none failed; cap 5). Minutes: 8, from the first command at 12:22 AM to these notes at 12:30 AM, December 4, 2026, Mountain Time (MEASURED from the clock). About 3 of them went to measuring SW218 again after the tool change.

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1499 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1497 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (3837 characters):

> Image 1 shows one fantasy weapon from the front: a flail: a large brass bell that hangs under a wooden yoke with two lying brass lions, a spiked brass ball hanging inside the bell as its clapper, a rope with two tassels at the yoke's left end, and a brass chain from the top of the yoke to a leaning wooden haft. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. This weapon has loose hanging parts, so this view keeps the haft and the chain exactly as they are in image 1 and shows only the head from its side. The haft stays on the right, at the same place, with the same lean and at the same height as in image 1, and looks as it does in image 1: the brass cap with its eye on top, the polished wood, the brass ring, the leather wrap and the brass end cap. The chain stays where it is in image 1, from the eye on the haft's cap up and over in the same arc to the ring on top of the yoke. The head hangs on the left at the same height as in image 1, but it has been turned exactly a quarter turn about the bell's own vertical middle line, so the camera looks straight at the right-hand end of the yoke. What the head shows from there, from top to bottom: the wooden yoke is a straight beam, and from here it is seen exactly end-on. Only its end face shows: a small upright block, about as wide as it is tall, covered by the square brass end cap with its ring. It is much narrower than the bell. Do not show the long wooden face of the beam. On top of the yoke exactly one lion is seen, head-on: its face looks at the camera and its body is foreshortened behind its head; the other lion is hidden behind it. Under the yoke the brass hanger loops, then the bell. The bell is round, so it has exactly the same outline, the same width and the same heights as in image 1: the shoulder with its leaf band, the ring of lion masks, the smooth waist with the raised band of five lines and small notes going on round the bell, the scroll band above the rim, and the wide rim with the warm gold inside. Under the rim the spiked ball hangs on its ring on the middle line, round and as wide as in image 1, with its short gold spikes. The rope with the two tassels hangs from the far end of the yoke, behind the bell and the spiked ball, and is hidden by them: do not show the rope or the tassels beside the bell. Keep the heights of image 1 exactly. The haft is exactly as long as in image 1: its end cap is the lowest point of the picture and stops at the same height as in image 1, and the lowest spike of the ball ends at the same height as in image 1, clearly higher than the haft's end. There is exactly one bell, one yoke, one spiked ball, one chain and one haft. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (4121 characters):

> Image 1 shows one fantasy weapon from the front: a flail: a large brass bell that hangs under a wooden yoke with two lying brass lions, a spiked brass ball hanging inside the bell as its clapper, a rope with two tassels at the yoke's left end, and a brass chain from the top of the yoke to a leaning wooden haft. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. This weapon has loose hanging parts, so this view keeps the haft and the chain exactly as they are in image 1 and shows only the head from its side. The haft stays on the right, at the same place, with the same lean and at the same height as in image 1, and looks as it does in image 1: the brass cap with its eye on top, the polished wood, the brass ring, the leather wrap and the brass end cap. The chain stays where it is in image 1, from the eye on the haft's cap up and over in the same arc to the ring on top of the yoke. The head hangs on the left at the same height as in image 1, but it has been turned exactly a quarter turn about the bell's own vertical middle line, so the camera looks straight at the right-hand end of the yoke. What the head shows from there, from top to bottom: the wooden yoke is a straight beam, and from here it is seen exactly end-on. Only its end face shows: a small upright block, about as wide as it is tall, covered by the square brass end cap with its ring. It is much narrower than the bell. Do not show the long wooden face of the beam. The two lions lie along the beam one behind the other, so from here they fall into one: on top of the yoke exactly one lion is seen, head-on, its face looking at the camera, its body foreshortened behind its head. The far lion is exactly behind it and no part of it can be seen. The ground to the left and to the right of the yoke is plain flat grey with nothing in it: no faint, pale or see-through copy of a lion, of the beam or of any other part. Under the yoke the brass hanger loops, then the bell. The bell is round, so it has exactly the same outline, the same width and the same heights as in image 1: the shoulder with its leaf band, the ring of lion masks, the smooth waist with the raised band of five lines and small notes going on round the bell, the scroll band above the rim, and the wide rim with the warm gold inside. Under the rim the spiked ball hangs on its ring on the middle line, round and as wide as in image 1, with its short gold spikes. The rope with the two tassels hangs from the far end of the yoke, behind the bell and the spiked ball, and is hidden by them: do not show the rope or the tassels beside the bell. Keep the heights of image 1 exactly. The haft is exactly as long as in image 1: its end cap is the lowest point of the picture and stops at the same height as in image 1, and the lowest spike of the ball ends at the same height as in image 1, clearly higher than the haft's end. There is exactly one bell, one yoke, one spiked ball, one chain and one haft. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By trickster_b_worker, Dec 4, 2026, 1:00 AM Mountain Time.
Looked at: side view in 6 pieces (5 at 100 %, the bell's upper half shown at 96 % by the viewer); approved front in 2 pieces at 50 %; the lion-mask band of both at 200 %; findings.md.

### Marks
- none found beyond what the notes name (note shapes on five lines, no clef; plain lions). The small triangles between the lion masks (rows about 1560 to 1640) are leaf scrolls in both pictures, looked at at 200 %; they do not read as a knot or a sign. The scroll band above the rim has a small flower in its middle (rows about 2190 to 2250, cols about 930 to 1050); plain ornament, the front has one too. By eye.

### Not named in the notes
- Start of the chain (rows about 500 to 600, cols about 960 to 1030): in the side view the first link ends against the back of the lion's mane, so the chain reads as hanging from the lion's head. In the front it starts at a ring on top of the yoke between the two lions (ring at rows about 680 to 760). The notes say the ring is hidden, not that the chain is drawn onto the lion. By eye.
- Ground: no speck, haze or hole found (MEASURED: no bit apart from the main shape).

### Notes that are wrong
- none found (checked: one lion sitting with both paws on the plate, square end plate with ring and staple, two hanger lugs, 3 whole and 2 half lion masks, 8 or 9 note shapes, twelve spikes, no rope or tassels, haft and chain as in the front).

### Do-not-mirror list
- complete

Verdict: notes need the one line above (start of the chain); otherwise complete.

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- The first chain link ends on the lion's mane in the side view (rows about 500 to 600); the front starts the chain at a ring on the yoke. Stays, named: take the chain's start from the front.

<!-- second look: end -->
