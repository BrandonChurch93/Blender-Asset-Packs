# Round 15: the final references of Pack 3 (enemies), three scenes, each in its own place

These are the final reference pictures for a 3D asset pack of fantasy game enemies: one scene for the goblins, one for the wraiths and one for the troll, each in a place of its own, and one picture of each creature alone on white as the input for the image-to-3D tool Tripo. The round redraws two goblins, redesigns the three wraiths in two looks, and puts every scene in its own place.

Status on December 4, 2026, 1:45 PM Mountain Time: delivered to Brandon at about 1:32 PM (the eight single-creature pictures) and about 1:34 PM (the four scenes). He answered at 1:35 PM and approved three scenes: SC4, SC5 and SC7. The nine single-creature pictures of the Tripo set were sent to him again in one message at about 1:40 PM. He runs Tripo himself.

## Why this round exists

Brandon's words to the 3d Asset Manager chat, December 4, 2026, 12:46 PM Mountain Time, on the three scene first looks of round 14:

> Awesome, not bad! I especially like the troll the rocks at his feet like he actually has movement the goblins look a bit weird the one in the middle at the very bottom and the one all the way to the left look like they're kinda out of place the wraiths could also look a bit cooler, not just in their positioning, but they're a bit lackluster on their design. They don't look cool enough. I do like their positioning a lot more on the second image that you had generated for the wraiths. One thing I have an issue with is like they all have the same background. I should've been more clear I apologize, but these are three separate scenes with their own backgrounds. I'd rather make the final reference now so we can hand the models over to. tripo to actually sculpt them for us as a good starting point, and then in the actual project chat that has yet to be created we will work on these sculptures and create the backgrounds that we approve here from the next iteration

What the round takes from those words:

- The troll and the rocks at its feet stay.
- Two goblins look out of place: the one at the bottom in the middle (the sneak) and the one at the far left (the thief). Both are redrawn in a new pose and put somewhere else in the frame. The other three goblins are not touched.
- The wraiths get a new design.
- The wraiths are placed as in "the second image". The manager read this as the head-on picture that was sent last and marked not used (round 14, SC2 take 1), and told him so at 12:52 PM.
- Each scene gets its own background, and the backgrounds are settled here, before the build.
- These are the final references. The single-creature pictures then go to Tripo.

## What he answered

Brandon's words, December 4, 2026, 1:35 PM Mountain Time:

> goblins SC4
> Wriaths SC5
> and Troll SC7
>
> all look great

So:

- Approved: SC4 (the goblin scene), SC5 (the wraith scene in look A) and SC7 (the troll scene). The checksums of these three files, with and without the label band, are in `APPROVED.sha256`.
- The wraiths are look A: black armour with no faces and a blue-white fire. Look B (SC6, WB1 to WB3) is not chosen and stays here as a draft.
- The three places are the ones in those pictures: a sunken forest road at dusk, the graveyard of a ruined abbey at night, and an old stone bridge in a mountain gorge.
- He did not name the single-creature pictures by code. They show the same nine creatures as the three approved scenes: the goblin scene and the wraith scene were built from the single pictures, and each creature in them was checked against its single picture (see the factual checks below). The troll scene shows the troll of Round 13 T1 from in front, with the same gear on the same sides. Where a single picture and its scene differ, the scene is the reference.

## The manager's calls (not Brandon's words)

- What "cooler" means for the wraiths. Two looks were drawn so that he could choose. Look A: black armour and robes filled with a cold blue-white fire, with no faces. Look B: bare bone in grave clothes with a green ghostfire. Both keep the three roles of round 13: a king, a lantern-bearer and a reaper.
- The new poses of the two goblins: the sneak in mid-air, coming down from the bank at the upper right, and the thief on the ground at the left, running at the viewer.
- The three places.
- Anchors first. Each new creature was drawn alone on white, already in the pose and from the side it is seen from in its scene, so that one picture serves both Tripo and the scene.
- The wraiths of both looks stand in the same positions and in the same kind of place, so that the two wraith scenes differ in the design only.
- The codes. WA1 to WA3 are the wraiths of look A, WB1 to WB3 those of look B, SC4 to SC7 the four scenes. WA and WB are not used by any earlier round, and SC continues from round 14. G1 and G5 repeat the codes of round 13, so they are always written with the round: "Round 15 G1" is the redrawn sneak.
- No blood, no writing, nothing glowing except the wraiths' own fire.

## The Tripo set

Nine pictures, one creature each, on plain white, 2100 x 2100:

| Creature | Picture |
|---|---|
| Goblin sneak | Round 15 G1 (this folder) |
| Goblin scrapper | Round 13 G2 (`../round-13/`) |
| Goblin brute | Round 13 G3 (`../round-13/`) |
| Goblin bone-wearer | Round 13 G4 (`../round-13/`) |
| Goblin thief | Round 15 G5 (this folder) |
| Wraith king | Round 15 WA1 (this folder) |
| Wraith lantern-bearer | Round 15 WA2 (this folder) |
| Wraith reaper | Round 15 WA3 (this folder) |
| Troll | Round 13 T1 (`../round-13/`) |

Not in the set: Round 13 G1 and G5 (the old poses), Round 13 W1 to W3 (the old wraith design), and WB1 to WB3 (look B).

Not known until it is run: how Tripo copes with the creatures that are in the air and with the wraiths' torn robes. Tripo's guide asks for one subject on a plain background, front-facing or slightly angled, evenly lit, with nothing important hidden (https://www.tripo3d.ai/help/features/how-to-check-the-image-to-3d-input-quality, read December 4, 2026). If a model comes back broken, the creature is redrawn here in a plainer pose.

## The eight single-creature pictures

All are 1:1 pictures made at 2048 x 2048 by Nano Banana Pro and finished to 2100 x 2100: the figure was centred on a white canvas of that size without being resized, except three that were scaled down a little so that they keep a margin (WA3, WB1, WB3). The six wraiths came back on light grey; that background was set to white with no pixel of the figure changed. The two goblins came back on white. `measures.json` has the numbers for each. `as-generated/` has each picture as it came back.

### Round 15 G1 · Goblin sneak

- How it was made: from its round 13 final alone, with a new pose in words. Takes: 1.
- Factual check: one goblin in the air, leaning toward the lower left of the picture, both knees bent, bare clawed feet. Hood up, ragged brown cloak flaring behind it, rope belt with one pouch, ragged loincloth, as in its round 13 picture. The rusty dagger is raised in its left hand (right side of the picture), point down; its right hand reaches forward and down with the claws spread. Nothing cropped.
- Differs from the prompt: the prompt asked for a dive; the picture reads as a lunge in mid-air.

### Round 15 G5 · Goblin thief

- How it was made: from its round 13 final alone, with a new pose in words. Takes: 1. The first call failed with a connection error and returned no picture; the same call was sent again.
- Factual check: one goblin running straight at the viewer, one bare foot forward with its sole toward the viewer, the other leg bent behind. Red velvet coat with gold buttons and cream cuffs, gold chains, a belt with a brass buckle, a grin, as in its round 13 picture. A straight dagger in each hand. Nothing cropped.
- Differs from the prompt: nothing found.

### WA1 · Wraith king, look A

- How it was made: from words alone, with no older picture fed in. Takes: 2; take 2 is used. Take 1 had two armoured legs with boots.
- Factual check: one wraith, upright, floating. A closed helm with a crown of long spikes and light behind its two eye slits, a mail collar, a dark fur collar, pauldrons, a fluted breastplate with one crack of blue-white light, a belt with two tassets, a midnight-blue cloak and black robes that end in torn tails. No legs and no feet. The great sword with glowing runes is in its right hand (left side of the picture), held out to the side with the point up; its left hand reaches toward the viewer.
- Differs from the prompt: the prompt asked for the sword raised above the head; it is held out to the side.

### WA2 · Wraith lantern-bearer, look A

- How it was made: from words alone. Takes: 2; take 2 is used. Take 1 had two armoured legs with boots.
- Factual check: one wraith, floating, leaning toward the left of the picture. A black hood with a veil of chain mail under a spiked circlet, two points of light behind the veil, a yoke across the shoulders, a collar of large keys with a padlock, a second padlock on a chain, a belt with a pouch, chains, layered black and midnight-blue robes that end in torn tails. No legs and no feet. An iron cage lantern with blue-white fire hangs from its left hand (right side of the picture); a saw-toothed reaping hook is in its right hand, held low.
- Differs from the prompt: the prompt asked for the lantern in the right hand and the hook in the left; they are the other way round.

### WA3 · Wraith reaper, look A

- How it was made: from words alone. Takes: 2; take 2 is used. Take 1 had one armoured boot under the robes.
- Factual check: one wraith diving toward the lower left of the picture. A riveted iron helm with light behind its eye slits, black armour wound with heavy chains, one crack of blue-white light in the breastplate, black robes and loose chains streaming up and to the right. No legs and no feet. Both hands hold a war scythe that has a curved blade at each end, both blades with glowing runes.
- Differs from the prompt: the prompt asked for a leather hood and for one blade; the picture has a helm and a blade at both ends of the shaft.

### WB1 · Wraith king, look B (not chosen)

- How it was made: from words alone. Takes: 1.
- Factual check: one wraith, upright, floating. A crowned skull in a grey hood, green fire in the eye sockets and above the crown, an ermine collar with a chain, a split bronze breastplate over a ribcage lit green from inside, gold-bordered grave robes and a long torn cloak. No legs and no feet. The corroded great sword is raised in its right hand; its left bone hand reaches toward the viewer.
- Differs from the prompt: green flames stand above the crown; the prompt did not ask for them.

### WB2 · Wraith lantern-bearer, look B (not chosen)

- How it was made: from words alone. Takes: 2; take 2 is used. Take 1 had two bone feet below the shroud and a knee and thigh showing through it, and its lantern was a pressed-tin storm lantern with a glass globe, a nineteenth-century object.
- Factual check: one wraith, floating. A skull under a grey gauze veil with a thin circlet, clusters of burning candles on both shoulders, an ash-grey shroud torn open over a ribcage full of green fire, a rope belt with a ring of large keys. No legs, no feet and no leg bones. A six-sided bronze lantern with a pointed roof and one green flame hangs from its left hand (right side of the picture); a reaping hook is in its right hand, with a shackle and a short chain on that wrist.
- Differs from the prompt: the prompt asked for the lantern in the right hand and the hook in the left; they are the other way round.

### WB3 · Wraith reaper, look B (not chosen)

- How it was made: from words alone. Takes: 2; take 2 is used. In take 1 the robe's tails ran out of the top of the frame. Take 1 was placed at 84 percent on a white canvas and fed back in with one correction: complete the tails inside the picture.
- Factual check: one wraith diving head first toward the lower left of the picture. A skull in a black cowl, green fire in the eye sockets, a bare ribcage lit green from inside, rusted chains with padlocks on both wrists, a rope round the waist, an hourglass at the belt. Both bone hands hold a scythe with one blade. The long black robe streams up toward the upper right and ends in ragged points inside the picture. No legs and no feet.
- Differs from the prompt: the scythe's shaft bows slightly; the prompt asked for a straight shaft.

## The four scenes

All are 16:9 pictures, 2752 x 1536, made by Nano Banana Pro. The files at the top of this folder carry a label band and are 2752 x 1686, as delivered; `clean/` has them with no band.

### SC4 · Goblin scene (approved December 4, 2026, 1:35 PM)

- The place: a sunken cart road through an old oak forest in late autumn, at dusk.
- How it was made: the five single-creature pictures (Round 15 G1 and G5, Round 13 G2, G3 and G4) were cut out and placed by hand on a plain gradient as a layout collage (`layout/SC4 layout collage.jpg`, positions in `layout/SC4-layout.json`; nothing is mirrored). The model was given the collage and the five single pictures and asked to keep every goblin as placed and to put the place behind them.
- Takes: 2; take 2 is used. Take 1 redrew all five goblins (see "Takes, and what went wrong").
- Factual check: five goblins, each where the collage puts it, in the pose of its single picture: the thief at the left, running, on the leaf litter at the foot of the left bank; the scrapper left of centre, in the air, the largest; the bone-wearer in the centre at the back, the smallest, standing on the road; the sneak at the upper right, in the air, touching nothing; the brute at the right, running. Gear and sides as in the single pictures: the scrapper's saw-toothed dagger in its right hand and its pauldron on its left shoulder; the bone-wearer's obsidian dagger aloft in its left hand, skull cap, fur mantle, tooth necklace, red wraps; the sneak's dagger raised in its left hand; the brute's upturned cooking pot, breastplate, chain belt and its dagger in its left hand; the thief's two daggers, red velvet coat and gold chains. All five are barefoot. A road of dark earth with wheel ruts, puddles and fallen oak leaves between two earth banks laced with roots, ferns and moss; old mossy oaks on both banks with boughs over the road; blue-green forest and mist behind; a patch of evening sky at the top. Warm low light on the leaves and the right bank. Leaves and a few clods hang in the air. No blood, no writing.
- Differs from the prompt, or could not be checked: the cast shadows of the two goblins in the air cannot be told apart from the shadow that lies across the road. Boughs pass behind the dagger hands of the scrapper and the sneak. The bone-wearer's milky eye and ear ring are too small to check at this size.

### SC5 · Wraith scene, look A (approved December 4, 2026, 1:35 PM)

- The place: the graveyard of a ruined abbey, at night.
- How it was made: the three look A pictures were cut out and placed by hand as a layout collage (`layout/SC5 layout collage.jpg`, positions in `layout/SC5-layout.json`; nothing is mirrored), with the king at the left, the lantern-bearer in the centre and nearest, and the reaper at the upper right. The model was given the collage and the three single pictures.
- Takes: 1.
- Factual check: three wraiths, each where the collage puts it, in the pose of its single picture. King: spiked crown on a closed helm, light behind the eye slits, fur collar, breastplate with a crack of light, the rune sword in its right hand (left side of the picture), its left hand reaching. Lantern-bearer: mail veil under a spiked circlet, yoke, collar of keys and padlocks, the cage lantern with blue-white fire in its left hand (right side of the picture), the saw-toothed hook in its right hand. Reaper: riveted helm, chains, both hands on the scythe with a rune blade at each end. No wraith has a face, legs or feet; the robes end in torn tails above the grass. A graveyard in long grass with low fog, leaning headstones, stone crosses, a table tomb with a cracked lid, a length of rusted iron railing, a bare dead tree, and behind them the roofless shell of a church with pointed arches and a round window with stone tracery and no glass. Heavy night cloud; a full moon between the king and the lantern-bearer. Thin trails of fog rise below the reaper. No blood.
- Differs from the prompt: one headstone at the lower left carries faint carving that cannot be read; the prompt asked for no writing.

### SC6 · Wraith scene, look B (not chosen)

- The place: the same kind of graveyard as SC5, drawn anew.
- How it was made: as SC5, from the three look B pictures in the same positions (`layout/SC6 layout collage.jpg`, `layout/SC6-layout.json`).
- Takes: 1.
- Factual check: three wraiths, each where the collage puts it, in the pose of its single picture: the king at the left with the sword raised in its right hand, the lantern-bearer in the centre with the bronze lantern in its left hand and the hook in its right, the reaper at the right, diving head first with both bone hands on the scythe. No wraith has legs or feet. Headstones, stone crosses, a table tomb with a cracked lid, a bare dead tree, low fog, the roofless shell of a church with pointed arches and an empty traceried window; heavy night cloud; a full moon between the king and the lantern-bearer. The lantern throws green light on the fog and the nearest stones. No blood, no writing.
- Differs from the prompt: there is no iron railing. The graveyard is not the same drawing as in SC5: the stones and the ruin stand differently.

### SC7 · Troll scene (approved December 4, 2026, 1:35 PM)

- The place: an old stone bridge high in a mountain gorge.
- How it was made: round 14's troll scene (SC3), which he liked, was placed at 86 percent on a canvas of the same size with grey bands above it and at its sides (`layout/SC7 canvas.jpg`). The model was given that canvas and the troll's round 13 final, and asked to keep the troll, its pose and the flying stones, to complete the club inside the frame, and to replace the mist and the bare ground with the place.
- Takes: 1.
- Factual check: one troll, the troll of round 14 SC3 in the same lunge: its right hand (left side of the picture) open and reaching at the lens, the iron bracer on that forearm; the club in its left hand above the head, whole and inside the frame, with two iron bands and nails and sky above it; the cauldron on its chain at the left hip; rope belt and hide loincloth; the roar. Its leading foot breaks the paving: cracked slabs, with stones and grit in the air. A causeway of large worn stone blocks with low broken parapets, moss and puddles; the gorge falls away on both sides; grey cliffs with pines; a thin waterfall at the left; the mouth of a cave at the far end, on the right; grey cloud. No grey bands and no seams are left from the larger canvas. No blood, no writing.
- Differs from the prompt: nothing found.

## Takes, and what went wrong

Eighteen pictures were made: nine at about 1:04 PM, five corrections at 1:07 PM, three scenes at 1:21 PM and the goblin scene's second take at 1:29 PM. One call failed (the thief, a connection error) and was sent again. One take per picture is the rule; a second take is made only for a failed call or for damage to a design that is already fixed.

- Five wraiths came back with legs, feet or a boot, or cut by the frame (WA1, WA2, WA3, WB2, WB3). A wraith has no legs: that is fixed since round 13 and was said in every prompt. Each first take was fed back in with that one correction, and all five came back corrected in one call each. The first takes are in `unused/`.
- WB2 take 1 also carried a storm lantern of pressed tin with a glass globe; the correction replaced it.
- The lantern-bearer came back with the lantern in its left hand in both looks, against the prompt. Kept: the hands are the same in the single picture and in the scene.
- WA3 came back with a blade at both ends of its scythe and with a helm in place of a hood, against the prompt. Kept, and named to Brandon.
- SC4 take 1: not used. Its layout was a mixed picture: round 14's goblin scene with two goblins painted out and the two redrawn goblins pasted in (`unused/SC4 take 1 layout.jpg`). The model redrew all five goblins: one common face; boots, breeches and other outfits; the brute in a real helmet with no breastplate; the bone-wearer's dagger in its right hand; the sneak hanging from a bough by its left hand with the dagger in its right; the thief and the scrapper in each other's places. It was shown to Brandon marked "not used".
- SC4 take 2: used. A clean collage of the five single pictures on a plain gradient, no bough over the road in the layout, and three things said in words: all five are barefoot, the brute's helmet is an upturned cooking pot, and each goblin has its own face.
- SC6 has no iron railing, and one headstone in SC5 carries carving that cannot be read.

The prompt of every picture shown is in `prompts.json`; the prompts of the takes not used are in `unused/prompts-unused.json`.

## What the round taught

- A clean collage of single-creature cut-outs on a plain gradient kept every creature as it was, even with a new, detailed place asked for in the same call: three wraiths twice and five goblins once.
- A mixed layout, a finished picture with parts painted out and cut-outs pasted in, made the model redraw every creature in it.
- A prop that a creature could hold on to gets held on to: with a bough over the road in the layout, the sneak came back hanging from it. Leave the prop out and say "in free fall, touches nothing".
- What makes a design its own has to be said in words as well as shown: bare feet, the cooking pot, each its own face.
- "No legs and no feet" in the prompt did not stop legs on four of six wraiths drawn from words. Feeding the picture back with that one correction fixed each in one call.
- A finished picture placed smaller on a larger canvas gave room to complete a weapon that the frame had cut, and kept the creature.
- Drawing each creature alone first, in its scene pose, gave one picture for two uses: the Tripo input and the anchor of the scene.

## Open with Brandon

- Nothing about the pictures. The three scenes are approved and the Tripo set is with him.
- Two calls the manager makes in the build plan unless he says otherwise (sent to him December 4, about 1:40 PM): one showcase film for the pack with the three scenes as three chapters, or one film per scene; and the name of the pack's private build repo.
- Still his to give before a build starts: the quality hours (he named 24 to 36 on December 4, 10:24 AM), the film's final resolution, the music track, the review stops, and whether the pack is sold or offered for download.

## Files

- `SC4 - Goblin Scene.jpg`, `SC5 - Wraith Scene look A.jpg`, `SC6 - Wraith Scene look B.jpg`, `SC7 - Troll Scene.jpg`: the four scenes with a label band, 2752 x 1686, as delivered to Brandon.
- `clean/`: the same four with no band, 2752 x 1536, JPEG.
- `G1 - Goblin Sneak posed final.png`, `G5 - Goblin Thief posed final.png`, `WA1` to `WA3` and `WB1` to `WB3` `... posed final.png`: the eight single-creature pictures, 2100 x 2100, the same bytes as the files delivered to Brandon.
- `ALL - round 15 eight posed finals.jpg`: the eight on one sheet.
- `APPROVED.sha256`: the checksums of the three approved scenes, with and without the band (check with `sha256sum -c APPROVED.sha256` in this folder).
- `as-generated/`: each single-creature picture as it came back, before the background was set to white, JPEG.
- `layout/`: the three layout collages with their positions, and the canvas of the troll scene.
- `prompts.json`: per picture, the prompt used, the references, every take, and the factual check.
- `measures.json`: per single-creature picture, the background, the figure's size and margins; per scene, the size and a check that the delivered file has the same pixels as the labelled file here; the positions of the layouts; the result of every call.
- `unused/`: the first takes that were not used (four wraiths with legs, one cut by the frame, the goblin scene's first take and its layout), with their prompts.
- `scripts/`: the scripts that wrote the prompts, built the collages, finished and labelled the pictures and wrote this record. They carry the paths of the chat's own disk.
