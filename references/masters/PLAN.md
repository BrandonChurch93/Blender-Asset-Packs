# Fantasy RPG Weapon Pack 2: plan for the final pictures (Stage 1)

December 3, 2026, 2:50 PM Mountain Time; changed after the pilot at 3:45 PM (see "What the pilot changed") and after the run at 6:09 PM (see "What the run changed"). By the Building chat: https://www.perplexity.ai/computer/tasks/7f7c664b-afe6-4933-a5df-0920879dd31b
For Brandon's 19 picks in `BUILDING-CHAT-BRIEF.md`. Nothing here cuts a list or approves a picture.

## What a final picture is

- The round 5 close-up taken to final quality the way Pack 1 did it: re-rendered in closer sections and joined (STATED in Pack 1's drafts README). The close-up's outline, parts and colours are the lock; the sections add fidelity only.
- 2160x3840 PNG, the whole weapon, centred, filling about 92% of the frame's height (of its width for the wide weapons). The hand cannon is a level gun, so its frame lies on its side: 3840x2160.
- Ground: one flat grey, RGB 110, 110, 112, no floor, shadow or gradient. It is the grey of Pack 1's approved masters (MEASURED on three).
- Light: the same soft, even studio light in every prompt. Effects off; glow only from the glowing parts.
- Model: `nano_banana_pro`, as for the close-ups. It won the two-picture test on the first weapon (MEASURED, below); each prompt file names the model used.

## How one weapon is made

1. Base: the close-up is cut from its ground, set on the flat grey and scaled to the frame. No picture model touches this step.
2. Sections: the base is cut into overlapping closer sections, each 1440x1080 pixels of the frame, four to eight a weapon. Each is rendered again at 2400x1792 (1.67 times closer) with the prompt below.
3. Join: each section is laid back on the base by one fit of position and size. The section gives the detail; the base keeps the colour over broad areas. The cuts between sections follow the path where they agree best. The ground goes back to the one flat grey.
4. Check, by measure: every section must still be the same picture as the base (fit at least 0.975, colour drift at most 6.5, changed area at most 0.3% of the weapon in view). A section that fails is rendered again; if a part still fails after three takes, the close-up's own pixels stay there, as Pack 1 did for shafts and bow strings.
5. Check, by eye at full size against the close-up: same outline, same parts (counted), same colours, sharp, nothing flat or empty, no seam.
6. Save: the full-size PNG goes to `references/masters/full/`, with the reduced JPG, the prompt and the notes beside it, committed and pushed before the next weapon (the manager's word, December 3).

A take is one render of one section. One is planned; a second or third redoes only a section that failed. No section is rendered more than three times, and the truest take is the one used. That was the plan. It did not hold everywhere; "What the run changed" says where and why.

## The prompt

One wording for every section of every weapon. It names no weapon and no style: the pilot showed that a description makes the model restyle parts. A weapon gets one extra line only where it needs one; the Eclipse staff's says its four marks are abstract marks, not letters. Each weapon's full prompt and section record is committed beside its picture.

> Image 1 is a close crop from a 3D render of one fantasy weapon on a plain grey background. Render image 1 again at higher resolution and fidelity: the exact same picture, with the same framing edge to edge, made pin-sharp. Keep every shape, part, position, material, colour and brightness exactly as in image 1: dark parts stay dark, steel stays steel, brass stays brass, wood keeps its colour, and plain surfaces stay plain. Do not add ornaments, engraving, patterns, gems or parts that are not in image 1, and do not remove or move any. Only resolve what is already there more finely: crisp edges and bevels, clean engraved lines, fine true-to-material surface grain, accurate reflections, as a finished 3D game model in a high-end real-time engine render; not a drawing, no ink outlines. Effects are switched off: no sparkles, flares, smoke, mist, light rays or loose particles; glow comes only from the parts that already glow, and those parts keep exactly the colour and brightness they have in image 1. [The weapon's extra line, if any.] Background: the plain, flat, even mid-grey of image 1, unchanged, no gradient, no floor, no shadow. No text, letters, numbers, logos or watermarks. No characters, hands, stands or props.

## What the pilot changed

Pilot: B1 BD195 Eclipse staff, December 3, 2026, 2:54 to 3:17 PM Mountain Time. All figures MEASURED on that weapon.

- Model test, same section and same prompt: `nano_banana_pro` kept the design and returned 2400x1792 in about 25 seconds. `gpt_image_2_6_sunburst` restyled it (gold engraving added to the rays, a mother-of-pearl rim) and returned 1448x1086. So `nano_banana_pro` is used for all 19.
- Sections: whole thirds at 1.1 times were true to the pick but gained little (sharpness 1.1 times). Closer sections at 1.67 times are clearly crisper (1.38 times), so a weapon takes four to eight sections, not two or three.
- Prompt: with the first wording (weapon description and set style) the closer sections were restyled: the dark moon disc turned brass, the wood went lighter, plain collars were engraved. The plain wording above keeps the design (fit 0.986 to 0.999, colour drift 3.4 to 4.2, changed area 0.00%).
- A second picture of the whole weapon as a style guide gave no gain; it is not used.
- The model still strays now and then (a glow turned white, the disc turned brushed steel in single takes). The measures catch it and that section is rendered again.
- A per-pixel warp misread the chimes and bent detail; it is not used. One fit of position and size is enough: the model stretches the height by about 0.45% and shifts a few pixels.
- Renders spent on the pilot, all told: 3 sections and 1 Sunburst test with the first layout, 2 zoom tests, 6 sections with the first prompt, 6 prompt tests, 6 sections with the final prompt, and 5 re-renders of failed sections. The pilot was the place to find the recipe; the other 18 run it as written.
- Full-size PNG: 2.9 MB (the flat ground packs well), not the 7 MB first expected.

Three close-ups are prepared before the recipe (`tools/prep.py`); the rest go in as picked:

- S6 SW187 Seraph's oath long sword: the star glints and light streaks on the blade are lens effects. One local edit of the middle of the blade took them off; every pixel outside that area is the close-up's own.
- B6 BD140 Treble-clef great sword: the close-up is a painted picture. One whole render gives it the 3D look with the design locked (same lines, same ten notes and one ring, same clef), the close-up's colours are carried over, and one local edit lets the tassel hang free instead of lying on a floor.
- B4 BD201 Lion's fanfare hand cannon: its tassel sticks out level, as if lying on a floor. Reading: it hangs free, as on the great sword. Asked of the manager on December 3; done last in its set.

## The cut-out check

Every final picture inherits its cut-out, so all 19 were checked before the other 18 were rendered (December 3, 2026, 3:47 to 4:10 PM Mountain Time). The removed ground was tinted blue over the close-up, and every stretch of outline that does not lie on a sharp edge was marked. 11 were clean as cut. Eight got settings by hand, kept in `tools/weapons.json` under `cut` (points in close-up pixels), and were checked again:

- S3 SW218 Triple heart flail: the pearl on the handle had been taken for ground. A rule now gives back pale parts that are closed in by their own rim (8,346 pixels, MEASURED). The haze of light round the three crystals in the cage is removed.
- S4 SW127 Prism scimitar: two slivers of floor reflection under the heart crystal are removed. One clear facet that shows the ground through the crystal stays part of the crystal.
- S6 SW187 Seraph's oath long sword: the blade's windows are open, so the ground seen through them is removed (eight points). The far side of the rings, seen through two of the windows, stays.
- S7 SW216 Rose in bloom great axe: a bulge of glare outside the right blade's rim is cut along the rim's own circle, fitted to the rim either side of the bulge (within half a pixel, MEASURED).
- B5 BD77 Harp great bow: the haze of light between and beside the strings is removed; the strings keep their own width.
- B6 BD140 Treble-clef great sword: an early cut of the prepared source had taken strips of the blade's steel and fuller for ground, because the steel is close to the colour of the ground. The blade is drawn round by hand and given back from the whole render (45,973 pixels, MEASURED; `prep.py restore`).
- T2 TR287 Carousel charger war axe: a strip of the blade's steel edge had been taken for ground; it is drawn round by hand and kept.
- T6 TR54 Masked sabre: the slot between the two rows of fangs is read as open, as its top end is. The ground and haze seen through it are removed. Said beside the picture.

## What the run changed

The run: the other 18, December 3, 2026, 4:10 to 6:09 PM Mountain Time (the last two mends were still being published then), by five sub-agents (two for Sweetheart, one for Bardic, two for Trickster) on the one shared recipe. The lead kept the tools and the cut-outs. All 19 are published; none is approved. Each weapon's notes carry its own figures; this is the sum.

Takes:

- 212 takes were rendered for the 19 (counted from the notes), against 108 planned, one for each section.
- Most: S4 SW127 Prism scimitar 21, S3 SW218 Triple heart flail 20, S5 SW87 Rose bouquet mace 20. Fewest: T6 TR54 Masked sabre 4.
- "No section more than three times" held for each frame and wording, with one exception: the Prism scimitar. Its clear tip came back soft or restyled, its extra sentence was reworded four times, and its sections were rendered 8, 5, 3 and 5 times. Where a base was mended or a section got a closer frame, the count started again for the new input.
- Sections that still fail their own measure after their takes, with what stays there: SW127 section 1 (the tip: the close-up's own pixels stay where they are crisper), SW87 section 6 (the crystal now comes from a closer section 7), BD201 section 3 (colour drift 6.7 against 6.5), BD140 sections 1, 3 and 4, TR287 section 6, TR94 section 5. Each is named in that weapon's notes.

Sections:

- Four weapons got one more section than planned: SW218 8, SW87 7, BD201 5, TR94 7. A narrow part in a wide frame drifts; a closer frame of that part alone holds it. The closer section is set over the joined rows and ends on a real edge of the part.

Cut-outs mended during the run, after "The cut-out check" above had passed them:

- T1 TR251: ten star holes opened. S1 SW184: mended after its first round, and once more at 6:00 PM (a glow line outside the blade's back edge). S5 SW87: two pockets and a shadow wedge. S3 SW218: the end pearl's rim, twice. T2 TR287: a wedge between the rein straps. B2 BD191: a hole in the pearl panel. T3 TR284: the bell's lower rim, on a fitted circle. S7 SW216: two slivers. B4 BD201: the silver centres of two valve stems. B5 BD77: a bite in the arrow head.
- So the check before the run did not find everything: ten weapons were mended again, most of them after a sub-agent looked at the finished picture enlarged. A last look at all 19 for bites and edge fringes was made from 5:42 PM.

The join (`tools/masters.py`), changed as faults showed. Each setting is a weapon's own, in `tools/weapons.json`, unless it says "all":

- All, from 5:02 PM: what lies well inside the base's weapon stays, and so does a part whose own colour is the ground's (`ground_like`). Before that, a pale part the colour of the new ground could be cut as ground.
- `place`: a mended cut-out keeps the weapon at the same place in the frame, so the takes still fit.
- `drift_max`: a weapon made mostly of glowing crystal comes back a shade off in tone; the join sets the tone back, so that weapon may carry a wider limit for tone alone (SW218 8.5, TR94 8.0).
- `agree`: how far a section's colour over an area may be from the base before the base's pixels stay (60 for all; SW127 95, BD140 85, TR287 95).
- `tone_sigma`: thin glowing lines keep the base's tone (BD140 3; SW127 4 in its tip).
- `use`, `use_soft`: a closer section is used for one part only and ends on a real edge (SW87 section 7, TR94 section 7, SW218 section 8).
- `keep_crisp`: where a section lost a fine line that the close-up has, the close-up's own pixels stay; limited to named places, kept off round parts and off the outline (SW127).
- `keep_base`: named boxes or strips in which the close-up's own pixels stay, for a part too narrow for the measure to see (BD201, BD77) and for an edge whose glow line the cut-out dropped after the sections were rendered (SW184).

The prompt: the one wording held. Eight weapons carry one extra sentence (SW218, SW127, SW187, BD195, BD201, BD140, TR287, TR94); each prompt file has it.

Known limit: ten pictures were published before the join was mended at 5:02 PM and have not been joined again (BD195, BD191, BD197, SW190, SW187, TR251, TR287, TR284, TR157, TR54). Joined again in a scratch folder with the mended join, each differs from its published picture in 1 to 111 pixels (MEASURED, 5:04 to 5:07 PM), so they were left as published.

A second version of B1 BD195 Eclipse staff exists beside the picked one, at the manager's word: the same picture with four invented marks on the shaft in place of the four that read as runes. Brandon chooses; the picked one is not replaced. (He chose the second version, B, on December 4, 2026, 1:42 PM Mountain Time: "Go with version B for the eclipse staff". It is the approved picture; the picked one stays in `full/`, not approved.)

## Per weapon

For all 19: full-size PNG in `references/masters/full/`, reduced JPG (2,100 pixels on the long side) beside the prompt and notes; takes 1 planned for each section, 3 at most. The Sections column shows the sections as run. Expected full-size PNG: about 3 MB each (the pilot's is 2.9 MB, MEASURED).

| No. | Code | Brandon's name | View | Size | Sections | To check, or to say beside the picture |
|---|---|---|---|---|---|---|
| S1 | SW184 | Archangel scythe | Front | 2160x3840 | 5 | Wide weapon. Halo floats. Purple-grey ground becomes the flat grey |
| S2 | SW190 | Armillary staff | Front | 2160x3840 | 6 | The three rings stay tilted as drawn |
| S3 | SW218 | Triple heart flail | Front, head hanging beside the handle | 2160x3840 | 8 | Wide weapon. Heart-link chain, three crystals in the cage |
| S4 | SW127 | Prism scimitar | Front, with the close-up's slight turn | 2160x3840 | 4 | Clear blade with the rainbow inside. Floor shadow comes off |
| S5 | SW87 | Rose bouquet mace | Front | 2160x3840 | 7 | Roses counted |
| S6 | SW187 | Seraph's oath long sword | Front | 2160x3840 | 5 | Star glints on the blade are effects and come off. Three rings float |
| S7 | SW216 | Rose in bloom great axe | Front | 2160x3840 | 6 | Wide weapon |
| B1 | BD195 | Eclipse staff | Front | 2160x3840 | 6 | Four marks on the shaft look like runes: kept as picked, and said. Chimes counted |
| B2 | BD191 | Pride of lions hammer | As the close-up, head turned about a third | 2160x3840 | 6 | The turn shows the roaring mask. The second mask is hidden |
| B3 | BD197 | Cathedral bell flail | Front, bell hanging, haft beside it | 2160x3840 | 8 | Wide weapon. Haft leans as in the close-up |
| B4 | BD201 | Lion's fanfare hand cannon | Side, level, muzzle right | 3840x2160 | 5 | The one wide frame. Floor shadow comes off. Tassel sticks out level; my reading: it hangs free |
| B5 | BD77 | Harp great bow | Side of the bow, arrow upright beside it | 2160x3840 | 7 | Stays the plainest of Bardic's six: nothing added. Strings counted |
| B6 | BD140 | Treble-clef great sword | Front | 2160x3840 | 4 | Close-up reads as a painting: one whole render to the 3D look first, design locked, lines and notes kept. Tassel lies on a floor; my reading: it hangs free |
| T1 | TR251 | Harvest moon sabre | Front | 2160x3840 | 7 | Must read as a sabre: the polished outer rim is one clear ground edge, tip to hilt |
| T2 | TR287 | Carousel charger war axe | Front | 2160x3840 | 6 | Ribbons and bells counted |
| T3 | TR284 | Spring trap great maul | Front | 2160x3840 | 4 | Haft at the close-up's full length |
| T4 | TR157 | Mirror-shard daggers (pair) | Front, side by side, points up | 2160x3840 | 7 | Wide. Both daggers in one picture |
| T5 | TR94 | Strongman's great mallet | As the close-up, slight three-quarter | 2160x3840 | 7 | Asked for this way so the mask reads. The far striking face is hidden |
| T6 | TR54 | Masked sabre | Front | 2160x3840 | 4 | Bells and fangs counted |

B2 and T5 are not plain front views. They keep the close-up's view, because a strict front view hides the face Brandon picked. The manager confirmed this on December 3: strict front views of those two come with the side and back views after approval.

## Order

1. Pilot: Eclipse staff (BD195), with the model test. What the pilot changes is written into this file.
2. The three sets at the same time, one sub-agent per set, on the one shared recipe.
3. Delivery in set order: Sweetheart, Bardic, Trickster.

## What goes where

- Repo, `references/masters/`: this plan, the recipe scripts in `tools/`, and per weapon a reduced JPG, its prompt and its notes.
- Repo, `references/masters/full/`: each weapon's full-size PNG, in the same push as its reduced JPG (the manager's word). About 3 MB each, 60 MB in all. A retake replaces the file under the same name.
- On disk only: working files (bases, sections, takes), listed in `references/masters/README.md`.
- Nothing goes into `references/approved/` before Brandon approves that picture; then it moves there with `git mv`.

## How Brandon sees them

One message per set. Per weapon one attached picture, at most 2,100 pixels tall: close-up left, final right. Under it: what was unclear and my reading, and what is hard to build in Blender. That is 7, 6 and 6 attachments, plus up to three sheets of full-size detail per set; never more than ten a message. The last message ends with the one question: which six per set, and which pictures he approves.
