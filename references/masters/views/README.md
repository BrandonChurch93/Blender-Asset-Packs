# Side and back views (build aids)

Step 11 of the brief: after approval, side and back views of each weapon as build aids for Blender. Pack 1 had front views only. These are not final pictures and Brandon does not approve them. They exist so the modeller does not have to guess everything about a weapon's depth.

## Where it stands

December 4, 2026, 12:41 AM Mountain Time.

- 12 of the 17 approved weapons have their side view here, each in its own folder with the sheet of the three views and the notes. The numbers are the worker's, made with `landmarks.py`; the lead looked at every sheet and measured each picture again (size, ground colour, top and bottom rows, nothing floating beside the weapon).
- B1 BD195 Eclipse staff is not approved yet (Brandon has not chosen its shaft) and has no views.
- The two-weapon pilot is in `pilot/`, unchanged. SW187 and TR287 were made again in the final format without new picture calls.

| Weapon | Folder | Measured against the front | What not to trust in it |
|---|---|---|---|
| SW184 S1 Archangel scythe | `SW184/` | PASS: 6 landmarks, largest row offset +0.30 %, largest round-width offset -5.0 % (neck above the end heart, on the line) | Bow drawn on both sides of the shaft (take it from the front); heart crystal bulges out of both faces; wings 41 to 52 px and blade about 50 px thick are the model's guess; which face is the front cannot be told |
| SW190 S2 Armillary staff | `SW190/` | PASS: 7 landmarks, largest row offset -0.40 % (level ring, read by eye, close to the line), largest round-width offset +3.8 % (crystal spire). Level ring 1002 px in the front, 1025 px in the side (+2.3 %, the worker's pixel measure) | The upright ring is about 170 px too narrow to be one round ring with the front (do not take its width from the side); the level ring passes behind the outer ring's band where a build would pass in front; the two pearl swags are lost and one ribbon is invented; heart crystals stand out of both faces (whether the back has stones is not known) |
| SW218 S3 Triple heart flail | `SW218/` | PASS: 7 landmarks, largest row offset -0.19 %, largest round-width offset +2.3 % (tassel large pearl) | Only the head is turned a quarter turn; handle and chain are the front again. Cage depth is a guess (541 px); an upright bar and side scrolls in the cage are invented; count the heart crystals from the front |
| SW127 S4 Prism scimitar (recut blade A) | not yet | in work | |
| SW187 S6 Seraph's oath long sword | `SW187/` | PASS: 6 landmarks, largest row offset 0.11 % of the length, largest round-width offset +1.3 % | Heart gem drawn as a round stone on both sides (made up); blade 88 to 90 px thick against 203 to 205 wide (the model's guess, too thick); a pink flare right of the heart was cut out by hand |
| SW216 S7 Rose in bloom great axe | not yet | in work | |
| BD191 B2 Pride of lions hammer | not yet | in work | |
| BD197 B3 Cathedral bell flail | `BD197/` | PASS: 7 landmarks, largest row offset +0.49 % (bell rim, just inside the line: the front shows the bell a little from below), largest round-width offset -0.2 % | Only the head is turned a quarter turn; haft and chain are the front again. Rope, knot and both tassels are missing; the lion seen from the yoke's end reads as sitting upright (take both lions from the front); the end plate is invented; yoke depth 259 to 268 px is a guess; the bell is round, so the side adds little |
| BD201 B4 Lion's fanfare hand cannon | `BD201/` | NOT PASSED: 3 of 6 landmarks are off by more than 0.5 % of the length (piston 1 cap -0.90 %, piston 2 cap -0.62 %, ear +0.85 %; all read by eye, good to about 15 px); no round part could be gated. Best of 8 takes, kept and named as failed | A top view, because the weapon lies in its picture. Use it only for the outline from above of grip, valve block, coil and lion's head; take every place along the length from the front. Piston caps (silver domes), windows on both sides, the clef (flat scroll pieces and a strip), pearl inlay on both sides and all engraving are made up; blade, trigger and guard are hidden |
| BD77 B5 Harp great bow | `BD77/` | NOT PASSED: 1 of 9 landmarks fails, the lower grip band's bottom edge (front row 2385, side row 2332, -1.50 %): the grip runs slanting in the front and upright in the side take. The other eight pass (largest +0.28 %), round widths within 2.1 %. Best of 5 takes, kept and named as failed | Use it for two things only: the stave's thickness (93 to 168 px, a guess) and the arrow head's thickness. Take every grip height from the front. All eight harp strings and their pins are missing; a brass loop on the bowstring, a brass rim and a U-shaped frame are made up; the arrow's feathers were not turned and its place means nothing |
| BD140 B6 Treble-clef great sword | `BD140/` | One line fails: tassel skirt 109 px in the front, 117 px in the side (+7.3 %), a soft hanging part; every rigid part passes (largest row offset +0.25 %, neck 77/74, ball 216/218). Taken by the lead with the fail named, the gate not changed | The clef is drawn as two brass plates, one in front of and one behind the blade; its depth and layout are made up and differed in all five takes. Blade 24 to 71 px thick is a guess; the ring under the ball is drawn face-on; five cords on the tassel skirt in the front, three here |
| TR251 T1 Harvest moon sabre | `TR251/` | PASS: 9 landmarks, largest row offset +0.42 % (teeth line, read by eye), largest round-width offset 0.5 % | A floating second star was cut out by hand (mend.py, named in the notes); the head-on face with two eyes, a steel point on top, a stub above the guard and a slotted pommel knob are made up; blade thickness and the cutting edge's section cannot be told |
| TR287 T2 Carousel charger war axe | `TR287/` | PASS: 10 landmarks, largest row offset -0.17 % (grip top collar), largest round-width offset +4.0 % (neck above the end bell, 50/52 px) | The axe blade is not shown (it points away behind the head), so its thickness cannot be told; a dark spike right of the forelock and the chest engraving (its cap close to a fleur-de-lis) are made up; the reins are drawn as two bell strings; the ribbons are a made-up left-right pair |
| TR284 T3 Spring trap great maul | not yet | in work | |
| TR157 T4 Mirror-shard daggers | `TR157/` | PASS, each dagger on its own: 9 landmarks a dagger, largest row offset -0.27 % (right dagger tip), largest round-width offset +2.0 %. Four of the nine rows per dagger are read by eye | Each dagger is turned on its own axis and the masks face each other. The guard is made up (a faceted point on both sides, no scrolls); the wire is drawn as 5 arches without its slant; the bell was not turned; frame thickness (69 to 85 px) and mask depth (226 px) are guesses |
| TR94 T5 Strongman's great mallet | not yet | in work | |
| TR54 T6 Masked sabre | `TR54/` | PASS: 9 landmarks, largest row offset -0.28 % (cap bell rim, read by eye), largest round-width offset +2.0 %. Seven of the nine rows are read by eye, good to about 15 px; the nine spine bells each sit within 10 px of the front's | The back of the head is made up (a plain rounded brass back); the cap peak is drawn as a hook curling forward; a two-ring collar is added between mask and grip; the blade strip (95 to 98 px) does not taper and is a guess; the top 120 px of the spine have the wrong colour |

## What the pilot found

MEASURED by the worker and checked again by the lead on December 4, 2026, 12:04 AM Mountain Time (the lead's own numbers are in brackets):

- Side views agree with the front. Every landmark sits within 0.3 percent of the weapon's height of its row in the front picture, and round parts are within a few percent of their width in the front. Top and bottom rows: front 148 to 3691, side 144 to 3691 (SW187); front 149 to 3684, side 146 to 3687 (TR287) [lead].
- Picture-model back views are the front drawn again and flipped, in 5 takes of 5: no back of their own, and spirals, wraps and twisted poles wind the wrong way in 4 of 5. Overlap of the back's outline with the mirrored front: 0.94 to 0.95 (SW187), 0.97 to 0.98 (TR287) [lead, by a cruder rule: 0.94 and 0.98].
- 12 picture calls for the two weapons: 4 for the sword, 8 for the axe. The plain side prompt worked first time on the flat sword. The deep, one-sided axe head needed a written description of what the view shows, and two of its takes came back with a doubled head.

## What follows from it

- Side view: one per weapon, from the picture model (`nano_banana_pro`), placed on the front picture's rows. Accepted only when every landmark is within 0.5 percent of the weapon's height and round parts are within 5 percent of their width in the front, and after a look at full size for flares, added parts, doubled parts and marks that read as real emblems.
- Back view: not taken from the picture model. The build aid for the back is the approved front mirrored, which is the true outline of the back without perspective. Each weapon's notes say what must not be mirrored (spirals, wraps, twisted poles, strings, marks, anything one-sided). What is on the back face is not drawn anywhere; the build repeats the front unless Brandon says otherwise.
- What a side view can be trusted for: heights, the width of round parts, which parts lie in one plane, and the look of a head seen from its front. What it cannot tell: the thickness of flat parts (the sword's blade came out 41 percent as thick as it is wide, which reads as a thin lens, not a measure), the depth of gems, and any engraving. Those are the picture model's guesses and are named in each weapon's notes.
- Where the side view hides a blade (the axe: the blade points away behind the head), the blade's thickness stays UNKNOWN unless a take from the other side works.
- B2 BD191 Pride of lions hammer and T5 TR94 Strongman's great mallet are approved in their close-up's view, not a plain front. They get a strict front view first, and their side view is placed on that.
- B4 BD201 Lion's fanfare hand cannon lies on its side in its picture (3840x2160). Its build aid is a top view.

## Files

- `pilot/`: the pilot record, unchanged.
- One folder per weapon, named by its code (`SW184/`, `BD77/` and so on). In it: the side view (2160x3840 PNG; the hand cannon has a top view, 3840x2160), one sheet of front, side and mirrored front with the landmark rows, and the notes. When made, the same folder also holds the front view at a higher resolution and its outline masks.
- `../tools/views/`: the worker's scripts (cut-out, placing, landmarks, sheet). Working scripts with the paths of the Building chat's machine in them.
