# Side and back views (build aids)

Step 11 of the brief: after approval, side and back views of each weapon as build aids for Blender. Pack 1 had front views only. These are not final pictures and Brandon does not approve them. They exist so the modeller does not have to guess everything about a weapon's depth.

## Where it stands

December 4, 2026, 12:06 AM Mountain Time.

- Pilot done on two approved weapons: S6 SW187 Seraph's oath long sword (flat) and T2 TR287 Carousel charger war axe (deep, one-sided). Its files are in `pilot/`, as the worker delivered them: the side view, the picture model's back view, a sheet of the three views with the front's landmark rows drawn across, and notes with every number and fault.
- The other 14 approved weapons are being made now with the pilot's recipe. BD195 Eclipse staff and SW127 Prism scimitar follow when Brandon has chosen their version.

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
- Beside this file, per weapon, when made: the side view (2160x3840 PNG), one sheet of front, side and mirrored front with the landmark rows, and notes.
- `../tools/views/`: the worker's scripts (cut-out, placing, landmarks, sheet). Working scripts with the paths of the Building chat's machine in them.
