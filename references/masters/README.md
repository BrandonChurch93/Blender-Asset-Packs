# Final pictures (Stage 1)

Brandon approves each picture. An approved full-size picture moves to `references/approved/` with `git mv`; its reduced JPG, prompt record and notes stay here. What is still in `full/` is not approved.

- `PLAN.md`: the plan, the one prompt, what the pilot changed and what the run changed.
- `tools/`: the recipe (`masters.py`, `matte.py`, `prep.py`, `weapons.json`).
- `tools/recut-SW127/`: the working scripts of the Prism scimitar blade recut.
- `tools/backgrounds-review/`: the source of the backgrounds review page Brandon asked for on December 3, 2026, 10:56 PM Mountain Time: a picking tool for the film's backgrounds, read from `references/drafts/` without changing it. It is not part of the final pictures and decides nothing; see its README.
- `full/`: the full-size PNGs that are not approved (2160x3840). The approved ones are in `../approved/`, with `MANIFEST.sha256`.
- Beside this file, per weapon: a reduced JPG, the prompt with its section record, and notes (what was unclear and my reading; what is hard to build in Blender).
- `views/`: side and back views as build aids for Blender (step 11 of the brief). Not final pictures, not for approval. Its README says what the two-weapon pilot found and what follows from it.
- `pilot/`: reduced working pictures from the pilot, B1 BD195 Eclipse staff: its base, the model test, the six sections used, and the close-up beside the final picture.

## Where it stands

December 4, 2026, 12:21 AM Mountain Time.

Brandon's word, December 3, 2026, 10:56 PM Mountain Time, in the Building chat (voice-typed, as written):

> "For sweetheart, I think that's the only one that needs a cut right? We can cut the rose mace. Everything looks great as far as the finals go. The only one that I'd like to update updates to are the rainbows Cemeter I don't know what it's called but the carrots or cut of the blade. I wish it had more of those in it. It's a bit kind of bland. I'd like to see the blade have much more cracks and crystallization. I think it would be a lot cooler. It just looks a little bit bland to look at the other ones have so much more detail I want to complicate the blade a little bit. Also make it look a bit sharper."

Read as: the pack's 18 are the 19 picks without S5 SW87 Rose bouquet mace; every final picture is approved except S4 SW127 Prism scimitar ("rainbows Cemeter"), whose blade gets more facets ("carrots or cut" is carats or cut), cracks and crystal structure, and a sharper look. He did not say which shaft the Eclipse staff gets.

Brandon's word, December 4, 2026, 12:16 AM Mountain Time, in the Building chat (as written):

> "Let's go with recut A I'll give you the animations I want tomorrow. Keep working until the files are super hi res and perfect for blender. Let's reconnect at 9:00am"

Read as: the Prism scimitar with recut blade A is approved; his background picks ("animations") come later; the pictures the build works from are to be made as high in resolution and as ready for Blender as they can be (`views/`). It is not read as the word to start the Blender build. He did not say which shaft the Eclipse staff gets.

| | Weapons | Where the full-size picture is |
|---|---|---|
| Approved, 17 | Sweetheart: SW184 Archangel scythe, SW190 Armillary staff, SW218 Triple heart flail, SW127 Prism scimitar with recut blade A (approved December 4, 12:16 AM), SW187 Seraph's oath long sword, SW216 Rose in bloom great axe. Bardic: BD191 Pride of lions hammer, BD197 Cathedral bell flail, BD201 Lion's fanfare hand cannon, BD77 Harp great bow, BD140 Treble-clef great sword. Trickster: TR251 Harvest moon sabre, TR287 Carousel charger war axe, TR284 Spring trap great maul, TR157 Mirror-shard daggers, TR94 Strongman's great mallet, TR54 Masked sabre | `references/approved/`, moved with `git mv`, unchanged since delivery (each checksum equals the one taken at delivery, MEASURED); `MANIFEST.sha256` lists them |
| In the pack, shaft still open, 1 | BD195 Eclipse staff: A as picked (its marks read as real runes) or B with four invented marks. Asked again in the Building chat | `full/`, both versions |
| Not approved, kept, 2 | SW127 Prism scimitar as first delivered, and with recut blade B. Brandon chose recut A. Notes: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar recut blade A and B - notes.md` | `full/` |
| Cut, 1 | SW87 Rose bouquet mace. Kept as made, not deleted | `full/` |

- The same 17 approved pictures are copied, with the same checksum list, into `references/approved/` of the build repo `BrandonChurch93/Fantasy-RPG-Weapon-Pack-2` (step 11 of the brief).
- Delivered to Brandon on December 3, 2026, from 6:20 PM Mountain Time, in three messages: each final picture beside its close-up, with sheets of full-size details and of the faults and doubts named in the notes. Every fault still in a picture is named in that picture's notes.
- What the run changed against the plan (takes, sections, cut-outs, the join, the known limit): `PLAN.md`, "What the run changed".

## Working files, on disk only

In the Building chat's workspace under `mw/<CODE>/`: `base.png` and `base_alpha.png` (the cut-out on flat grey), `sections/` (section inputs and every take), `joined_raw.png`, `join.json`, check views. They are not in the repo; the full-size PNG in `full/` and the prompt file's section record are what is needed to judge or redo a picture.
