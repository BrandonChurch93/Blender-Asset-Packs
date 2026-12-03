# Fantasy RPG Weapon Pack 2: plan for the final pictures (Stage 1)

December 3, 2026, 2:50 PM Mountain Time. By the Building chat: https://www.perplexity.ai/computer/tasks/7f7c664b-afe6-4933-a5df-0920879dd31b
For Brandon's 19 picks in `BUILDING-CHAT-BRIEF.md`. Nothing here cuts a list or approves a picture.

## What a final picture is

- The round 5 close-up taken to final quality the way Pack 1 did it: re-rendered in closer sections and joined (STATED in Pack 1's drafts README). The close-up's outline, parts and colours are the lock; the sections add fidelity only.
- 2160x3840 PNG, the whole weapon, centred, filling about 92% of the frame's height (of its width for the wide weapons). The hand cannon is a level gun, so its frame lies on its side: 3840x2160.
- Ground: one flat grey, RGB 110, 110, 112, no floor, shadow or gradient. It is the grey of Pack 1's approved masters (MEASURED on three).
- Light: the same soft, even studio light in every prompt. Effects off; glow only from the glowing parts.
- Model: `nano_banana_pro`, as for the close-ups. One two-picture test against GPT Image 2.6 Sunburst on the first weapon; each prompt file names the model used.

## How one weapon is made

1. Base: the close-up is cut from its ground, set on the flat grey and scaled to the frame. No picture model touches this step.
2. Sections: the base is cut into overlapping sections; each is rendered again closer, at 2400x1792, with the prompt below.
3. Join: each section is laid back on the base, matched to it in position and colour, and joined.
4. Check against the close-up at full size: same outline, same parts (counted), same colours, sharp, nothing flat or empty. A section that moved, added or dropped a part is rendered again; if it still fails, the close-up's own pixels stay there, as Pack 1 did for shafts and bow strings.
5. Save: reduced JPG, prompt and notes are committed and pushed before the next weapon.

A take is one pass over a weapon's sections. One is planned; a second or third redoes only what failed. Nothing is rendered more than three times.

## The prompt

One wording for every section. The brackets hold the weapon's description and its set's style, word for word from the prompt that made its close-up (`references/drafts/round-5/prompts.json`). Each weapon's full prompt is committed beside its picture.

> Image 1 is one section of a picture of a single fantasy weapon on a plain grey background: [the weapon]. Render image 1 again as the final, ultra high fidelity version of the same picture. It is the same picture made sharper and richer, not a new design. Keep the framing of image 1 exactly, edge to edge. Every part stays where it is, with the same outline, size, proportions and colours. Do not add, remove, move or restyle anything. Raise only the level of finish, as far as it will go: pin-sharp focus, finer surface detail, deeper and cleaner relief in the engraving, crisp bevels and edges, richer and more layered materials, so that it reads as the finished legendary in-game item seen up close. [Set style.] Rendering: a finished 3D game model in a high-end real-time engine render, physically based materials, accurate metal reflections, crystal and glass that refract light; not a drawing, no ink outlines, no brush marks. Effects are switched off: no sparkles, flares, smoke, flames, mist, light rays or loose particles; glow comes only from the glowing parts. Background: the plain, flat, even mid-grey of image 1, unchanged, no gradient, no floor, no shadow. Light: soft, even, neutral studio light from the front. No text, letters, numbers, logos or watermarks. No characters, hands, stands or props.

## Per weapon

For all 19: format PNG at full size on disk, reduced JPG (2,100 pixels on the long side) in the repo; takes 1 planned, 3 at most. MB is the expected full-size PNG; Pack 1's were 6.2 to 7.6 MB (MEASURED on three).

| No. | Code | Brandon's name | View | Size | Sections | MB | To check, or to say beside the picture |
|---|---|---|---|---|---|---|---|
| S1 | SW184 | Archangel scythe | Front | 2160x3840 | 2 | 8 | Wide weapon. Halo floats. Purple-grey ground becomes the flat grey |
| S2 | SW190 | Armillary staff | Front | 2160x3840 | 3 | 7 | The three rings stay tilted as drawn |
| S3 | SW218 | Triple heart flail | Front, head hanging beside the handle | 2160x3840 | 2 | 7 | Wide weapon. Heart-link chain, three crystals in the cage |
| S4 | SW127 | Prism scimitar | Front, with the close-up's slight turn | 2160x3840 | 3 | 5 | Clear blade with the rainbow inside. Floor shadow comes off |
| S5 | SW87 | Rose bouquet mace | Front | 2160x3840 | 3 | 7 | Roses counted |
| S6 | SW187 | Seraph's oath long sword | Front | 2160x3840 | 3 | 6 | Star glints on the blade are effects and come off. Three rings float |
| S7 | SW216 | Rose in bloom great axe | Front | 2160x3840 | 2 | 7 | Wide weapon |
| B1 | BD195 | Eclipse staff | Front | 2160x3840 | 3 | 7 | Four marks on the shaft look like runes: kept as picked, and said. Chimes counted |
| B2 | BD191 | Pride of lions hammer | As the close-up, head turned about a third | 2160x3840 | 3 | 8 | The turn shows the roaring mask. The second mask is hidden |
| B3 | BD197 | Cathedral bell flail | Front, bell hanging, haft beside it | 2160x3840 | 2 | 8 | Wide weapon. Haft leans as in the close-up |
| B4 | BD201 | Lion's fanfare hand cannon | Side, level, muzzle right | 3840x2160 | 3 | 7 | The one wide frame. Floor shadow comes off |
| B5 | BD77 | Harp great bow | Side of the bow, arrow upright beside it | 2160x3840 | 3 | 5 | Stays the plainest of Bardic's six: nothing added. Strings counted |
| B6 | BD140 | Treble-clef great sword | Front | 2160x3840 | 3 | 6 | Close-up reads as a painting: one whole render to the 3D look first, design locked, strings and notes kept. Tassel lies on a floor; my reading: it hangs free |
| T1 | TR251 | Harvest moon sabre | Front | 2160x3840 | 3 | 7 | Must read as a sabre: the polished outer rim is one clear ground edge, tip to hilt |
| T2 | TR287 | Carousel charger war axe | Front | 2160x3840 | 3 | 8 | Ribbons and bells counted |
| T3 | TR284 | Spring trap great maul | Front | 2160x3840 | 3 | 7 | Haft at the close-up's full length |
| T4 | TR157 | Mirror-shard daggers (pair) | Front, side by side, points up | 2160x3840 | 2 | 7 | Wide. Both daggers in one picture |
| T5 | TR94 | Strongman's great mallet | As the close-up, slight three-quarter | 2160x3840 | 3 | 7 | Asked for this way so the mask reads. The far striking face is hidden |
| T6 | TR54 | Masked sabre | Front | 2160x3840 | 3 | 7 | Bells and fangs counted |

B2 and T5 are not plain front views. I keep the close-up's view there, because a strict front view hides the face Brandon picked. If the manager wants strict front views of those two now, say so; otherwise they come with the side and back views after approval.

## Order

1. Pilot: Eclipse staff (BD195), with the model test. What the pilot changes is written into this file.
2. The three sets at the same time, one sub-agent per set, on the one shared recipe.
3. Delivery in set order: Sweetheart, Bardic, Trickster.

## What goes where

- Repo, `references/masters/`: this plan, the recipe scripts, and per weapon a reduced JPG, its prompt and its notes; about 0.5 MB a picture, 10 MB in all.
- On disk only: the 19 full-size PNGs (about 135 MB) and about 0.6 GB of working files, listed with sizes and checksums in `references/masters/README.md`. The manager says where they are stored.
- Nothing goes into `references/approved/` before Brandon approves that picture.

## How Brandon sees them

One message per set. Per weapon one attached picture, at most 2,100 pixels tall: close-up left, final right. Under it: what was unclear and my reading, and what is hard to build in Blender. That is 7, 6 and 6 attachments, plus up to three sheets of full-size detail per set; never more than ten a message. The last message ends with the one question: which six per set, and which pictures he approves.
