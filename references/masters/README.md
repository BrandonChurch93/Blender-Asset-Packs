# Final pictures (Stage 1)

Brandon approves each picture. An approved full-size picture moves to `references/approved/` with `git mv`; its reduced JPG, prompt record and notes stay here. What is still in `full/` is not approved.

- `PLAN.md`: the plan, the one prompt, what the pilot changed and what the run changed.
- `tools/`: the recipe (`masters.py`, `matte.py`, `prep.py`, `weapons.json`).
- `tools/recut-SW127/`: the working scripts of the Prism scimitar blade recut.
- `tools/views/`, `tools/hires/`, `tools/build-aids/`: how the build aids were made and checked (side views; high-resolution fronts with the edge mend and the masks; the package in the build repo and its independent check). Scripts, settings, counts and reports; no picture over 400 KB. Each has its own README.
- `tools/backgrounds-review/`: the source of the backgrounds review page Brandon asked for on December 3, 2026, 10:56 PM Mountain Time: a picking tool for the film's backgrounds, read from `references/drafts/` without changing it. It is not part of the final pictures and decides nothing; see its README.
- `backgrounds/`: Brandon's background picks for the film (his word of December 4, 2026, 10:30 AM Mountain Time) and the new Bardic background options, round 1: 16 pictures, four sheets, the prompts and the checks. Options for the film, not final pictures; none is approved. See its README.
- `backgrounds/bardic-round-2/`: BDBG4 Aurora of song, which Brandon picked for the Bardic set on December 4, 2026, 12:53 PM Mountain Time, with the stronger aurora he asked for in two strengths (BDBG4A, BDBG4B), the measured drift and the sheet. Options, not final pictures; his pick is open.
- `Fantasy RPG Weapon Pack 2 - B1 BD195 Eclipse staff shaft version A and version B - 3854x2068.jpg`: the two shaft versions of the Eclipse staff whole and enlarged, every mark named, for his pick. Made in code by `tools/staff-ab/` from the two existing pictures; nothing was generated. The staff is not approved until he picks.
- `Fantasy RPG Weapon Pack 2 - Approved weapons of all three sets - 3910x2100.jpg`: the sheet Brandon asked for on December 4: the three sets side by side with what is approved in each, made in code by `tools/three-packs/` from the approved pictures. Remade December 4, 2026, 1:10 PM Mountain Time, after his word of 12:53 PM: B1 BD195 Eclipse staff stands first in the Bardic set as its main weapon (still not approved), with BDBG4 and BDBG15 named; the pictures are 671 px tall instead of 684 to make room for its second badge.
- `full/`: the full-size PNGs that are not approved (2160x3840). The approved ones are in `../approved/`, with `MANIFEST.sha256`.
- Beside this file, per weapon: a reduced JPG, the prompt with its section record, and notes (what was unclear and my reading; what is hard to build in Blender).
- `views/`: side and back views as build aids for Blender (step 11 of the brief). Not final pictures, not for approval. Its README says what the two-weapon pilot found and what follows from it.
- `pilot/`: reduced working pictures from the pilot, B1 BD195 Eclipse staff: its base, the model test, the six sections used, and the close-up beside the final picture.

## Where it stands

December 4, 2026, 10:57 AM Mountain Time.

Brandon's word, December 3, 2026, 10:56 PM Mountain Time, in the Building chat (voice-typed, as written):

> "For sweetheart, I think that's the only one that needs a cut right? We can cut the rose mace. Everything looks great as far as the finals go. The only one that I'd like to update updates to are the rainbows Cemeter I don't know what it's called but the carrots or cut of the blade. I wish it had more of those in it. It's a bit kind of bland. I'd like to see the blade have much more cracks and crystallization. I think it would be a lot cooler. It just looks a little bit bland to look at the other ones have so much more detail I want to complicate the blade a little bit. Also make it look a bit sharper."

Read as: the pack's 18 are the 19 picks without S5 SW87 Rose bouquet mace; every final picture is approved except S4 SW127 Prism scimitar ("rainbows Cemeter"), whose blade gets more facets ("carrots or cut" is carats or cut), cracks and crystal structure, and a sharper look. He did not say which shaft the Eclipse staff gets.

Brandon's word, December 4, 2026, 12:16 AM Mountain Time, in the Building chat (as written):

> "Let's go with recut A I'll give you the animations I want tomorrow. Keep working until the files are super hi res and perfect for blender. Let's reconnect at 9:00am"

Read as: the Prism scimitar with recut blade A is approved; his background picks ("animations") come later; the pictures the build works from are to be made as high in resolution and as ready for Blender as they can be (`views/`). It is not read as the word to start the Blender build. He did not say which shaft the Eclipse staff gets.

Brandon's word, December 4, 2026, 10:30 AM Mountain Time, in the Building chat: his background picks for Sweetheart and Trickster, new Bardic background options asked for, and one sheet of all three sets with what is approved. His words and how they are read: `backgrounds/README.md`. It changes no final picture. He did not say which shaft the Eclipse staff gets, and it is not read as the word to start the Blender build.

| | Weapons | Where the full-size picture is |
|---|---|---|
| Approved, 17 | Sweetheart: SW184 Archangel scythe, SW190 Armillary staff, SW218 Triple heart flail, SW127 Prism scimitar with recut blade A (approved December 4, 12:16 AM), SW187 Seraph's oath long sword, SW216 Rose in bloom great axe. Bardic: BD191 Pride of lions hammer, BD197 Cathedral bell flail, BD201 Lion's fanfare hand cannon, BD77 Harp great bow, BD140 Treble-clef great sword. Trickster: TR251 Harvest moon sabre, TR287 Carousel charger war axe, TR284 Spring trap great maul, TR157 Mirror-shard daggers, TR94 Strongman's great mallet, TR54 Masked sabre | `references/approved/`, moved with `git mv`, unchanged since delivery (each checksum equals the one taken at delivery, MEASURED); `MANIFEST.sha256` lists them |
| In the pack, shaft still open, 1 | BD195 Eclipse staff: A as picked (its marks read as real runes) or B with four invented marks. Asked again in the Building chat | `full/`, both versions |
| Not approved, kept, 2 | SW127 Prism scimitar as first delivered, and with recut blade B. Brandon chose recut A. Notes: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar recut blade A and B - notes.md` | `full/` |
| Cut, 1 | SW87 Rose bouquet mace. Kept as made, not deleted | `full/` |

- The same 17 approved pictures are copied, with the same checksum list, into `references/approved/` of the build repo `BrandonChurch93/Fantasy-RPG-Weapon-Pack-2` (step 11 of the brief).
- Delivered to Brandon on December 3, 2026, from 6:20 PM Mountain Time, in three messages: each final picture beside its close-up, with sheets of full-size details and of the faults and doubts named in the notes. Every fault still in a picture is named in that picture's notes.
- What the run changed against the plan (takes, sections, cut-outs, the join, the known limit): `PLAN.md`, "What the run changed".

## Build aids

Made from December 4, 2026, 12:22 AM Mountain Time, on Brandon's word of 12:16 AM ("Keep working until the files are super hi res and perfect for blender."). All of it is made from the approved pictures. None of it is a final picture and none of it needs his approval; where an aid and an approved picture differ, the approved picture rules. Nothing was opened in Blender.

- **Side views** of all 17 approved weapons at 2160x3840, on the rows of the front (a top view for BD201, which lies in its frame; a strict front as well for BD191 and TR94, which were approved in a turned view). Each is measured against the front at named landmarks: 12 pass, 5 did not pass and are kept and named (SW216, BD201, BD77, BD140, TR284). `views/<CODE>/`; the table is in `views/README.md`.
- **Outline numbers and outline curves** for every view (CSV by row, SVG and JSON in frame pixels): `views/<CODE>/`. What Blender's SVG importer does with the curves is STATED from its source, not tried.
- **High-resolution fronts** at 3600x6400 (BD201 6400x3600) with their masks: in the build repo, which is private, `references/build-aids/<CODE>/`, with `index.json`, `MANIFEST.sha256` and a README that says what each file is and what can be trusted: 348 files, 266 MB (MEASURED). They are the approved pictures enlarged by 5/3 with the fine detail of their own rendered sections put back; a finer picture, not a pixel-sharp one (fine detail from the sections alone x1.17 to x1.74 against the plain enlargement, MEASURED). Reduced again they give the approved picture back within the lock's limits, except that 3 fail the limit "largest" and pass everything else (SW127 25.4, BD77 26.4, TR94 25.1). Those are the ones with a mended edge: at the weapon's lower end the locking step had left a saw-tooth of pure-black pixels with pale dots beside them; it was mended in one box a weapon from the plain enlargement, and inside that box the lock is given up on purpose (the limit was not loosened; the masks and every pixel outside the box are untouched). Other, weaker places of the kind were counted and named, not mended. The mask "closed for tracing" was made again by a new rule after the independent check found the first one lower than the plain mask. No 4320x7680 version exists: tested on two weapons, it adds nothing. The whole package was checked twice by a worker who built none of it: no wrong file, mask or mapping either time; nine findings on numbers and words in the first pass and five in the second, all mended (`tools/build-aids/check/report_C.md`, `report_D.md`; the mends of the second pass were not checked a third time). Here: the tools, settings, measures and second looks in `tools/hires/`, and one proof sheet per set in `views/`.
- **Side views stay at 2160x3840 on purpose.** They are the picture model's drawing; enlarging them would add nothing true.
- **B1 BD195 Eclipse staff** is not approved (the shaft is not chosen). Aids for both versions were made ahead of his pick and are kept apart under that label: `views/BD195/` here and `references/build-aids/not-approved/BD195/` in the build repo (31 files). Its side view did not pass and tells little.
- Everything else that is not here on purpose (real sizes, part lists, materials, rigs, the plan and the kit) is Stage 2, which opens when Stage 1 is closed.

## Working files, on disk only

In the Building chat's workspace under `mw/<CODE>/`: `base.png` and `base_alpha.png` (the cut-out on flat grey), `sections/` (section inputs and every take), `joined_raw.png`, `join.json`, check views. They are not in the repo; the full-size PNG in `full/` and the prompt file's section record are what is needed to judge or redo a picture.
