# Final pictures (Stage 1)

Brandon approves each picture. An approved full-size picture moves to `references/approved/` with `git mv`; its reduced JPG, prompt record and notes stay here. What is still in `full/` is not approved.

- `PLAN.md`: the plan, the one prompt, what the pilot changed and what the run changed.
- `tools/`: the recipe (`masters.py`, `matte.py`, `prep.py`, `weapons.json`).
- `tools/recut-SW127/`: the working scripts of the Prism scimitar blade recut.
- `tools/views/`, `tools/hires/`, `tools/build-aids/`: how the build aids were made and checked (side views; high-resolution fronts with the edge mend and the masks; the package in the build repo and its independent check). Scripts, settings, counts and reports; no picture over 400 KB. Each has its own README.
- `tools/backgrounds-review/`: the source of the backgrounds review page Brandon asked for on December 3, 2026, 10:56 PM Mountain Time: a picking tool for the film's backgrounds, read from `references/drafts/` without changing it. It is not part of the final pictures and decides nothing; see its README.
- `backgrounds/`: Brandon's background picks for the film (his word of December 4, 2026, 10:30 AM Mountain Time) and the new Bardic background options, round 1: 16 pictures, four sheets, the prompts and the checks. Options for the film, not final pictures; none is approved. See its README.
- `backgrounds/bardic-round-2/`: BDBG4 Aurora of song, which Brandon picked for the Bardic set on December 4, 2026, 12:53 PM Mountain Time, with the stronger aurora he asked for in two strengths (BDBG4A, BDBG4B), the measured drift and the sheet. Options, not final pictures. He picked BDBG4B on December 4, 2026, 1:41 PM Mountain Time.
- `Fantasy RPG Weapon Pack 2 - B1 BD195 Eclipse staff shaft version A and version B - 3854x2068.jpg`: the two shaft versions of the Eclipse staff whole and enlarged, every mark named, for his pick. Made in code by `tools/staff-ab/` from the two existing pictures; nothing was generated. He picked version B on December 4, 2026, 1:42 PM Mountain Time.
- `Fantasy RPG Weapon Pack 2 - Approved weapons of all three sets - 3910x2100.jpg`: the sheet Brandon asked for on December 4: the three sets side by side with what is approved in each, made in code by `tools/three-packs/` from the approved pictures. Remade December 4, 2026, 1:59 PM Mountain Time, after his words of 1:41 PM and 1:42 PM: it reads 18 of 18 approved; B1 BD195 Eclipse staff stands first in the Bardic set as its main weapon, approved with shaft version B, with BDBG4B and BDBG15 named. The one thing still marked as not confirmed is the reading of TRFX74 (top right panel) behind the Harvest moon sabre. The pictures stay 671 px tall and the sheet keeps its size and name: the rows the staff's second badge took are split under the two rows of names.
- `full/`: the full-size PNGs that are not approved (2160x3840). The approved ones are in `../approved/`, with `MANIFEST.sha256`.
- Beside this file, per weapon: a reduced JPG, the prompt with its section record, and notes (what was unclear and my reading; what is hard to build in Blender).
- `views/`: side and back views as build aids for Blender (step 11 of the brief). Not final pictures, not for approval. Its README says what the two-weapon pilot found and what follows from it.
- `pilot/`: reduced working pictures from the pilot, B1 BD195 Eclipse staff: its base, the model test, the six sections used, and the close-up beside the final picture.

## Where it stands

December 4, 2026, 2:35 PM Mountain Time. Stage 1 is closed (recorded 1:46 PM): all 18 final pictures are approved. Stage 2 (plan and kit) was closed at 2:34 PM: the plan, the film plan, the config and the kit are in the build repo `BrandonChurch93/Fantasy-RPG-Weapon-Pack-2` (private), commit `4b1d00e`. Stage 3 (the Blender build) is in work there since 2:34 PM, on Brandon's word of 1:41 PM; its live record is that repo's `kit/PROGRESS.md`.

Brandon's word, December 3, 2026, 10:56 PM Mountain Time, in the Building chat (voice-typed, as written):

> "For sweetheart, I think that's the only one that needs a cut right? We can cut the rose mace. Everything looks great as far as the finals go. The only one that I'd like to update updates to are the rainbows Cemeter I don't know what it's called but the carrots or cut of the blade. I wish it had more of those in it. It's a bit kind of bland. I'd like to see the blade have much more cracks and crystallization. I think it would be a lot cooler. It just looks a little bit bland to look at the other ones have so much more detail I want to complicate the blade a little bit. Also make it look a bit sharper."

Read as: the pack's 18 are the 19 picks without S5 SW87 Rose bouquet mace; every final picture is approved except S4 SW127 Prism scimitar ("rainbows Cemeter"), whose blade gets more facets ("carrots or cut" is carats or cut), cracks and crystal structure, and a sharper look. He did not say which shaft the Eclipse staff gets.

Brandon's word, December 4, 2026, 12:16 AM Mountain Time, in the Building chat (as written):

> "Let's go with recut A I'll give you the animations I want tomorrow. Keep working until the files are super hi res and perfect for blender. Let's reconnect at 9:00am"

Read as: the Prism scimitar with recut blade A is approved; his background picks ("animations") come later; the pictures the build works from are to be made as high in resolution and as ready for Blender as they can be (`views/`). It is not read as the word to start the Blender build. He did not say which shaft the Eclipse staff gets.

Brandon's word, December 4, 2026, 10:30 AM Mountain Time, in the Building chat: his background picks for Sweetheart and Trickster, new Bardic background options asked for, and one sheet of all three sets with what is approved. His words and how they are read: `backgrounds/README.md`. It changes no final picture. He did not say which shaft the Eclipse staff gets, and it is not read as the word to start the Blender build.

Brandon's word, December 4, 2026, 12:53 PM Mountain Time, in the Building chat: the Eclipse staff is the main weapon of the Bardic set, with BDBG15 behind it; BDBG4 behind the whole set, with a better-looking aurora asked for. His words and how they are read: `backgrounds/README.md`.

Brandon's word, December 4, 2026, 1:41 PM Mountain Time, in the Building chat (voice-typed, as written):

> "Yes, let's use the same music track but obviously we need to make a slightly different trailer or product video because this one is structured a bit differently. They should still move on, but we need to make our own custom video for it. I like the idea of showing things get built that was arguably the most boring part of the last video though so we need to make it more exciting maybe even faster? We should show each of the main weapons with its particle in the background the full set reveal, and then the backgrounds of the full set.
>
> I think we're all set though right we have six weapons for each pack?
>
> Here is the background effect I like for the bar set BDBG4B
>
> If we're all good, you're welcome to go ahead and start writing the plan! Once the plan and the video have fully been thawed out you're welcome to go ahead and start working from starting until finish building the assets and blender and then making the rest of the video however you think it would be best whether it's in blender or using code doesn't matter to me as long as the quality is super high and looks amazing
>
> The video itself needs to be super cinematic. We need two versions of it one that ends with made with perplexity.
>
> And then a second one for my portfolio similar to the first video that shows like the name of the pack the different ways you can download it and whatever else was there that will essentially go on FAB let's just follow the same format. I don't remember what it was."

Brandon's word, December 4, 2026, 1:42 PM Mountain Time, in the Building chat (as written):

> "Go with version B for the eclipse staff"

Read as:

- B1 BD195 Eclipse staff is approved with shaft version B, the four invented marks. With it every one of the 18 has an approved final picture: six Sweetheart, six Bardic, six Trickster. That answers his question "we have six weapons for each pack?" with yes.
- The background behind the whole Bardic set is BDBG4B ("the bar set" is the Bardic set): `backgrounds/README.md`.
- The film uses Pack 1's music track and gets a structure of its own. It shows the weapons being built, more exciting and maybe faster than in Pack 1's film; each set's main weapon with its background effect; each set revealed whole; and the set's background behind the whole set. "They should still move on" is not clear as typed; it is read as: the picture still moves with the track.
- Two versions: one that ends with "Made with Perplexity", and one for his portfolio and for Fab that ends as Pack 1's film did (the pack's name, the ways to download it, and what else stood there).
- "thawed out" is read as thought out. It is the word to write the plan now, and the word to start the Blender build, and after it the film, once the plan and the film are fully thought out, without asking again. How the film is made (Blender or code) is left to the Building chat; the quality has to be very high.
- Still his alone and not said: the film's resolution, the licence, and anything published or sold.

| | Weapons | Where the full-size picture is |
|---|---|---|
| Approved, 18 | Sweetheart: SW184 Archangel scythe, SW190 Armillary staff, SW218 Triple heart flail, SW127 Prism scimitar with recut blade A (approved December 4, 12:16 AM), SW187 Seraph's oath long sword, SW216 Rose in bloom great axe. Bardic: BD195 Eclipse staff with shaft version B (approved December 4, 1:42 PM), BD191 Pride of lions hammer, BD197 Cathedral bell flail, BD201 Lion's fanfare hand cannon, BD77 Harp great bow, BD140 Treble-clef great sword. Trickster: TR251 Harvest moon sabre, TR287 Carousel charger war axe, TR284 Spring trap great maul, TR157 Mirror-shard daggers, TR94 Strongman's great mallet, TR54 Masked sabre | `references/approved/`, moved with `git mv`, unchanged since delivery (each checksum equals the one taken at delivery, MEASURED); `MANIFEST.sha256` lists them |
| Not approved, kept, 3 | BD195 Eclipse staff with shaft version A (the marks as in the picked close-up, which read as real runes). Brandon chose B. SW127 Prism scimitar as first delivered, and with recut blade B. Brandon chose recut A. Notes: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar recut blade A and B - notes.md` | `full/` |
| Cut, 1 | SW87 Rose bouquet mace. Kept as made, not deleted | `full/` |

- The same 18 approved pictures are copied, with a checksum list of 18 lines, into `references/approved/` of the build repo `BrandonChurch93/Fantasy-RPG-Weapon-Pack-2` (step 11 of the brief). The 18th, BD195 with shaft version B, went in on December 4 (its commit `75212c7`); MEASURED there at 2:21 PM: 18 of 18 checksums OK.
- Delivered to Brandon on December 3, 2026, from 6:20 PM Mountain Time, in three messages: each final picture beside its close-up, with sheets of full-size details and of the faults and doubts named in the notes. Every fault still in a picture is named in that picture's notes.
- What the run changed against the plan (takes, sections, cut-outs, the join, the known limit): `PLAN.md`, "What the run changed".

## Build aids

Made from December 4, 2026, 12:22 AM Mountain Time, on Brandon's word of 12:16 AM ("Keep working until the files are super hi res and perfect for blender."). All of it is made from the approved pictures. None of it is a final picture and none of it needs his approval; where an aid and an approved picture differ, the approved picture rules. Nothing was opened in Blender.

- **Side views** of all 18 approved weapons at 2160x3840, on the rows of the front (a top view for BD201, which lies in its frame; a strict front as well for BD191 and TR94, which were approved in a turned view). Each is measured against the front at named landmarks: 12 pass, 6 did not pass and are kept and named (SW216, BD201, BD77, BD140, TR284, BD195). `views/<CODE>/`; the table is in `views/README.md`.
- **Outline numbers and outline curves** for every view (CSV by row, SVG and JSON in frame pixels): `views/<CODE>/`. What Blender's SVG importer does with the curves is STATED from its source, not tried.
- **High-resolution fronts** at 3600x6400 (BD201 6400x3600) with their masks: in the build repo, which is private, `references/build-aids/<CODE>/`, with `index.json`, `MANIFEST.sha256` and a README that says what each file is and what can be trusted: 368 files in the 18 weapon folders, 279 MB (MEASURED December 4, 2:17 PM, after the Eclipse staff's 20 files came in). They are the approved pictures enlarged by 5/3 with the fine detail of their own rendered sections put back; a finer picture, not a pixel-sharp one (fine detail from the sections alone x1.17 to x1.74 against the plain enlargement, MEASURED). Reduced again they give the approved picture back within the lock's limits, except that 4 fail the limit "largest" and pass everything else (SW127 25.4, BD77 26.4, TR94 25.1, BD195 18.2). BD195 fails on 13 small glints inside the weapon, none at the cut-out line, and has no mend. The other three are the ones with a mended edge: at the weapon's lower end the locking step had left a saw-tooth of pure-black pixels with pale dots beside them; it was mended in one box a weapon from the plain enlargement, and inside that box the lock is given up on purpose (the limit was not loosened; the masks and every pixel outside the box are untouched). Other, weaker places of the kind were counted and named, not mended. The mask "closed for tracing" was made again by a new rule after the independent check found the first one lower than the plain mask. No 4320x7680 version exists: tested on two weapons, it adds nothing. The whole package was checked twice by a worker who built none of it: no wrong file, mask or mapping either time; nine findings on numbers and words in the first pass and five in the second, all mended (`tools/build-aids/check/report_C.md`, `report_D.md`; the mends of the second pass were not checked a third time). Here: the tools, settings, measures and second looks in `tools/hires/`, and one proof sheet per set in `views/`.
- **Side views stay at 2160x3840 on purpose.** They are the picture model's drawing; enlarging them would add nothing true.
- **B1 BD195 Eclipse staff** is approved with shaft version B. Brandon, December 4, 2026, 1:42 PM Mountain Time, in the Building chat: "Go with version B for the eclipse staff". Its aids were made before he chose. After it, on December 4, 2:00 to 2:17 PM, the view tools were run again on the approved picture (the same measures, the labels "not approved" gone) and its files were put under the plain names: `views/BD195/` here and `references/build-aids/BD195/` in the build repo (20 files, named like those of the other 17; build repo commit `75212c7`). Its side view did not pass (1 gate line of 11) and tells little. Version A, which he did not choose, is not approved: its picture stays in `full/`, and its high-resolution files are kept in `references/build-aids/not-approved/BD195/` of the build repo (11 files with their README), not to be built from. Nothing was deleted.
- Everything else that is not here on purpose (real sizes, part lists, materials, rigs, the plan and the kit) is Stage 2, which opens when Stage 1 is closed.

## Working files, on disk only

In the Building chat's workspace under `mw/<CODE>/`: `base.png` and `base_alpha.png` (the cut-out on flat grey), `sections/` (section inputs and every take), `joined_raw.png`, `join.json`, check views. They are not in the repo; the full-size PNG in `full/` and the prompt file's section record are what is needed to judge or redo a picture.
