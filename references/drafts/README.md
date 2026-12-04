# Reference drafts: Fantasy RPG Weapon Pack 2

Every draft picture made for Brandon to choose from, by round.
Pictures Brandon picks go in `references/approved/`, and only when he says which.

How to read a code: the letter is the look. Once the looks are chosen and each weapon gets its own picture, a number after the letter is the weapon.
Round 1 used A to H and J. Round 2 used K to N and P to V. There is no I and no O, because they read as 1 and 0.
A letter is never used twice, so a code always means the same picture.
From round 3 on, the three chosen sets have two-letter codes: SW is Sweetheart, BD is Bardic, TR is Trickster. The number after it is the sheet. A single weapon is named by its sheet and its number on that sheet, for example "TR3 number 2".
From round 4 on, FX after the set letters marks an effect picture: SWFX0 is the Sweetheart weapon with effects off, SWFX1 to SWFX5 are five effects added to that same frame.
Round 7 adds three packs with two-letter codes of their own: PT is Pearl Tide, FW is Faewing, AL is Alchemist. Seven more looks have one first-look sheet each and were not taken further: NC Nocturne, PC Porcelain, SN Snow Queen, QB Queen Bee, AT Atelier, FG Forgemaster and CS Corsair.
Round 8 adds twelve first looks with two-letter codes of their own: RB is Rainbow, KT is Kitty, PK is Peacock, PD is Paradise, TS is Toadstool, FP is Fruit Punch, SB is Storybook, ZD is Zodiac, HT is Hallowtide, YT is Yuletide, FS is Fossil and MM is Mimic. Each has one sheet, numbered 1 (RB1, KT1 and so on).
Rounds 9 and 10 are first-look rounds for Pack 3, one sheet per look, numbered 1. Their names, pieces and records are in `round-9/IDEAS.md` and `round-10/IDEAS.md`. Round 9: SE Seamstress, GD Geode, CF Cactus Flower, CB Cherry Blossom, LM Lotus Mahal, JB Jewel Beetle, SU Sunstone, PA Paper Crane, HL Highland, TV Tavern; none was picked. Round 10, made in the 3d Asset Manager chat: CC Chess Court, RT Round Table, AR Arcana, OL Olympus, FT Fortune, EC Emerald City, EL Elements, VH Valhalla, WL Wonderland, TB Toybox; none was picked.
Round 11 is the first armor round for Pack 3, made in the 3d Asset Manager chat: one sheet per armor set, numbered 1, showing the set on a mannequin from the front and from behind with its one weapon. PL Paladin, DK Dread Knight, RG Ranger, AM Archmage, AS Assassin, BK Berserker, VK Valkyrie, SM Samurai, DG Dragon Knight, DU Duelist. Its record is in `round-11/IDEAS.md`.
Round 12 is the first enemy round for Pack 3, made in the 3d Asset Manager chat: one sheet per enemy type, numbered 1. GB Goblins, SK Skeletons, OR Orcs, TL Troll, LZ Lizardfolk, GN Gnolls, WR Wraiths, DM Demons, GL Golems, MN Minotaurs. Brandon picked the goblins, the wraiths and the troll. Its record is in `round-12/IDEAS.md`.
Round 13 holds one posed picture of each of the nine creatures of those three types, and tries at one moment with all nine: G1 to G5 are the five goblins, W1 to W3 the three wraiths, T1 the troll, M1 to M4 the moment pictures. These codes break the rule above: G, M and T are looks of rounds 1 and 2. They are therefore always written with the round, as in "Round 13 G3". Its record is in `round-13/IDEAS.md`.
Round 14 holds three scene first looks, one per enemy type: SC1 the goblin scene, SC2 the wraith scene, SC3 the troll scene. Its record is in `round-14/IDEAS.md`.
Round 15 holds the final references of Pack 3: eight single-creature pictures (G1 the sneak and G5 the thief, redrawn; WA1 to WA3 the wraiths of look A; WB1 to WB3 the wraiths of look B) and four scenes, each in its own place (SC4 the goblin scene, SC5 the wraith scene in look A, SC6 the wraith scene in look B, SC7 the troll scene). G1 and G5 repeat codes of round 13 and are always written with the round, as in "Round 15 G1". Brandon approved SC4, SC5 and SC7 on December 4, 2026. Its record is in `round-15/IDEAS.md`.
These codes belong to Pack 2 only. Pack 1 used some of the same letters for other looks.

File names start with the code. Each labelled picture carries its code and name in a dark band along the top, starting at the top-left corner.
The `clean/` folder inside the round holds the same pictures with no band, for use as references later.

## Round 1: nine quick looks

Nine rough drafts, one sheet per look, made on December 1, 2026. Each is a single take from a written description, with no reference picture.
They are there to choose a direction, not to model from. Brandon picks three. He may also mix weapons across looks.

Every sheet shows six weapons in the same six positions as Pack 1, at Pack 1's sizes, so that Pack 1's film cut and cameras fit the new weapons:
1 one-handed sword (about 100 cm), 2 great sword (170 cm), 3 battle axe (120 cm), 4 huge hammer (175 cm), 5 bow (160 cm) with its arrow (85 cm), 6 staff or other pole weapon (185 cm).
The weapon type in a position changes with the look: a rapier, a sickle sword, a sabre, a great scythe, a sceptre.

Clean sheets are 2752x1536. Labelled sheets are 2752x1746 (the band adds 210 pixels above the picture; the picture itself is untouched).
The exact wording used for each sheet is in `round-1/prompts.json`. The labels are made by `tools/refs/label_round.py 1`, from the list in `round-1/looks.json`.

| Code | Name | The look | Six weapons, left to right | File |
|---|---|---|---|---|
| ALL | Overview | All nine sheets on one page, each with its code and name | | `round-1/ALL - nine quick looks overview.png` |
| A | Sweetheart | Super girly. Pearl-white and pink enamel, rose gold, pearls, satin bows, small wings, glowing heart-cut pink crystals | Heart-guard sword, great sword with a heart cut-out, heart-shaped double axe with a bow, pink barrel hammer with a crown, cupid bow and heart arrow, winged heart sceptre | `round-1/A - Sweetheart quick look sheet.png` |
| B | Confection | Candy shop. Hard candy, sugar glass, chocolate, wafer, frosting, candy-cane stripes; the candy glows like backlit sugar | Rock-candy sword, wafer and chocolate great sword, peppermint-swirl axe, lollipop-swirl drum hammer, candy-cane bow, giant lollipop staff | `round-1/B - Confection quick look sheet.png` |
| C | Faewing | Fairy court. Pale birch, moon silver, vines and flowers, glowing opal insect wings | Dragonfly-wing sword, moth-wing great sword, butterfly-wing axe, seed-pod lantern hammer, flowering-branch bow, butterfly and moon-dew staff | `round-1/C - Faewing quick look sheet.png` |
| D | Bloodrose | Vampire gothic. Black steel, thorned rose vines, red roses, bat wings, glowing blood-red crystal | Rose-guard rapier, wavy flame great sword, bat-wing axe, coffin hammer with a spike, thorn bow, great scythe | `round-1/D - Bloodrose quick look sheet.png` |
| E | Clockwork | Steampunk clockmaker. Brass, copper pipes, blued steel, walnut, gears and gauges, amber glowing tubes | Gear-guard sabre, gear-spine great sword, cog axe, boiler hammer with a furnace window, pulley bow with a drill arrow, clock-face staff | `round-1/E - Clockwork quick look sheet.png` |
| F | Glacier | Frozen north. Clear blue ice with a pale glow inside, frosted silver, snowflakes, icicles, white fur | Ice sword, glacier-shard great sword, ice axe with icicles, banded ice-block hammer, ice-plated bow, snowflake staff | `round-1/F - Glacier quick look sheet.png` |
| G | Pharaoh | Desert tomb treasure. Yellow gold, lapis, turquoise and carnelian inlay, scarabs, falcon wings, glowing sun discs | Sickle sword with a cobra, obelisk great sword, fan axe with a scarab, winged scarab hammer with a sun disc, falcon-wing bow, horned sun-disc staff | `round-1/G - Pharaoh quick look sheet.png` |
| H | Jade Dynasty | Imperial treasury. Carved glowing jade, red lacquer, gilt bronze cloud scrolls, white jade rings, red silk tassels | Straight sword with a tassel, great sabre, crescent axe with a jade disc, jade melon hammer, lacquered recurve bow, jade-orb staff | `round-1/H - Jade Dynasty quick look sheet.png` |
| J | Relic | Lost technology. Matte charcoal stone with engraved lines, weathered bronze, floating segments, teal-cyan hard light with thin amber lines | Hard-light sword, segmented great sword on a light core, hard-light crescent axe, split monolith hammer, bow with a string of light, floating-ring staff | `round-1/J - Relic quick look sheet.png` |

What was checked on the sheets (measured on the files, not a judgement of taste):

- All nine show six weapons, whole, in the same left-to-right order, and no weapon touches an edge of the picture.
- None carries a caption, a logo or a watermark.
- A and C came out drawn, with ink outlines, rather than rendered. The other seven look rendered.
- E has Roman numerals on its clock dial and small marks on its gauge faces. G has small engraved glyphs on the obelisk blade. These are part of the designs, not captions.
- Sizes on these sheets are approximate. True relative sizes come with the final masters.

What Brandon said about round 1 (December 1, 2026):

> "I see you used all the same weapons that we made in the first pack. I told you that I was open to other options. I was hoping you would've gave me something else I like, sweetheart. I think it has a good look to it. I like Faye wing too. None of the other ones really stuck out to me and I only want one girly option."

So: A Sweetheart and C Faewing are liked, and only one of the two goes in the pack. B, D, E, F, G, H and J are set aside.

## Round 2: eleven quick looks, new kinds of weapons

Eleven rough drafts, one sheet per look, made on December 1, 2026. Each is a single take.
This round answers Brandon's round 1 feedback: every sheet has its own set of six weapons, and none repeats Pack 1's line-up of sword, great sword, axe, hammer, bow and staff.

What Brandon asked for:

> "Why don't you give me some more pics to choose from feel free to use different types of weapons as well. I don't know the six weapons for each pack. I'm going to use yet for now. We're trying to figure out what are the weapons we're going to use and then what are the art styles we're gonna go for this pack will still be fantasy though just because it's fantasy doesn't mean we can't have the random pistol in a set."

Two things are being chosen at once: the look of each set, and which kinds of weapons the pack holds. A weapon liked on one sheet can be redrawn in another sheet's look.

K to T are nine new looks, made from a written description with no reference picture.
U and V are Sweetheart and Faewing again with new kinds of weapons; each used its round 1 clean sheet as the style reference.

Clean sheets are 2752x1536. Labelled sheets are 2752x1746.
The exact wording used for each sheet is in `round-2/prompts.json`. The labels are made by `tools/refs/label_round.py 2`, from the list in `round-2/looks.json`.

| Code | Name | The look | Six weapons, left to right | File |
|---|---|---|---|---|
| ALL | Overview | All eleven sheets on one page, each with its code and name | | `round-2/ALL - round 2 quick looks overview.png` |
| K | Stormcaller | Storm-blue steel, silver cloud scrolls, white-violet lightning held in glass | Lightning spear, pair of curved daggers, chakram (throwing ring), round shield with a storm eye, flintlock pistol, one-handed war hammer | `round-2/K - Stormcaller quick look sheet.png` |
| L | Soulfire | Grave keeper. Black iron, chains, tattered shroud, teal ghost flame in lanterns | Great scythe with a lantern, executioner's sword, chain sickle with a lantern weight, lantern flail, hand crossbow, chained spell book | `round-2/L - Soulfire quick look sheet.png` |
| M | Oni | Japanese demon. Red and black lacquer, gold demon masks, blue spirit flame | Katana, naginata (bladed pole) with rope and paper streamers, studded war club, war fan, matchlock pistol, pair of throwing daggers | `round-2/M - Oni quick look sheet.png` |
| N | Phoenix | Gold and glowing flame-coloured feathers | Feather glaive, pair of feather short swords, feather chain whip, wing longbow with its arrow, fan of five throwing feather blades, ember-egg sceptre | `round-2/N - Phoenix quick look sheet.png` |
| P | Trickster | Carnival jester. Black and ivory diamonds, purple, gold glow | Cane sword, fan of bladed playing cards, pair of juggling-club maces, jack-in-the-box hammer with a gold fist, pepperbox pistol with a bell, dice flail | `round-2/P - Trickster quick look sheet.png` |
| Q | Bardic | Musical instruments as weapons. Maple, rosewood, brass, glowing gold strings | Lute battle axe, harp bow with a tuning-fork arrow, violin-guard rapier, war drum hammer, flute blade, tambourine chakram | `round-2/Q - Bardic quick look sheet.png` |
| R | Gorgon | Medusa. Emerald snake scales, gold, cracked grey stone, glowing yellow eyes | Wavy sword with a cobra guard, snake whip, Medusa round shield, two-snake spear, pair of fang daggers, cobra-hood mace | `round-2/R - Gorgon quick look sheet.png` |
| S | Eldritch | Deep-sea horror. Violet-black tentacles, eyes, magenta-violet glow | Ritual sword with an eye, tentacle whip, void orb, toothed great axe, barbed harpoon spear, pair of hooked sickles | `round-2/S - Eldritch quick look sheet.png` |
| T | Wyrmscale | Dragon. Crimson and black scales, horn, ember glow under the scales | Spine great sword with a dragon-head guard, wing glaive, pair of claw gauntlets, kite shield with a dragon eye, dragon-head hand cannon, tail-blade whip | `round-2/T - Wyrmscale quick look sheet.png` |
| U | Sweetheart new weapons | The round 1 Sweetheart look (A) | Parasol lance, pair of heart daggers, ribbon whip with a heart blade, winged heart shield, cupid pistol, star-and-heart wand | `round-2/U - Sweetheart new weapons quick look sheet.png` |
| V | Faewing new weapons | The round 1 Faewing look (C) | Dragonfly-wing glaive, pair of wing daggers, vine whip with a glowing bud, butterfly shield, twig hand crossbow with moth wings, moonstone wand | `round-2/V - Faewing new weapons quick look sheet.png` |

What was checked on the sheets (measured on the files, not a judgement of taste):

- All eleven show six weapons, whole. A pair (two daggers, two gauntlets, two maces) counts as one weapon.
- No weapon touches an edge of the picture: along all four edges of every sheet the background is unbroken.
- None carries a caption, a logo or a watermark. The playing cards on P show suit shapes only.
- K, T, U and V stack two of their weapons in one column (a shield above a pistol, hand cannon or crossbow, or a hand cannon above a whip). The other seven are in one row.
- L, N, U and V came out drawn, with outlines, rather than rendered.
- On P the two juggling-club maces are not a matching pair. On M the matchlock pistol is shown upright.
- Sizes on these sheets are approximate. True relative sizes come with the final masters.

What changes for the film if new kinds of weapons are chosen: Pack 1's cut, timing and music still carry over, but its cameras were framed for Pack 1's six shapes, so the line-ups and close-ups get re-framed for the new ones.

What Brandon said about round 2 (December 1, 2026, 10:07 PM MT):

> "Let's go with sweetheart, Bardrick, and Trickster. But I want to change out some of the items for trickster, I want to swap out the cards with something else I think the sword could also look much cooler as well. Honestly, I think everything in all these packs could probably use another pass or 2 on making them much cooler, and then we need to figure out replacements for the weapons we don't want for trickster, the flute and tambourine are kind of lame so is the guitar axe for sweetheart, I don't like the umbrella or the whip thing and the shield. I also think we shouldn't have a pistol on that one"

How that was read:

- The three sets are Sweetheart, Bardic and Trickster.
- Trickster: the playing cards go; the sword gets a new design.
- Bardic: the flute blade, the tambourine ring and the lute axe go.
- Sweetheart: the parasol lance, the ribbon whip, the heart shield and the pistol go. No gun in this set.
- Every weapon in all three sets gets pushed to look much cooler.

## Round 3: the three chosen sets, pushed further, with replacements

Nine sheets, three per set, made on December 1, 2026. Each is a single take, with the set's earlier sheet as the style reference (Sweetheart: U and A; Bardic: Q; Trickster: P).

For each set:

- Sheet 1, "step up": a proposed six. The weapons Brandon kept, plus new ones in place of the ones he cut, all pushed one step.
- Sheet 2, "all out": the same six, pushed as far as it goes, with floating pieces and a stronger glow.
- Sheet 3, "more weapons": six more candidates that can be swapped in.

Each set is assumed to stay at six weapons, as in Pack 1. That is not decided.
The Bardic replacements follow one rule taken from what Brandon kept and what he cut: a real weapon first, with the instrument built into it, not an instrument with a blade added.

Clean sheets are 2752x1536. Labelled sheets are 2752x1946: the code band above the picture and a band below it that numbers the weapons left to right.
The exact wording used for each sheet is in `round-3/prompts.json`. The labels are made by `tools/refs/label_round.py 3`, from the list in `round-3/looks.json`.

| Code | Name | What it is | Weapons, left to right | File |
|---|---|---|---|---|
| ALL | Overview | All nine sheets on one page, one row per set | | `round-3/ALL - round 3 overview.png` |
| SW1 | Sweetheart step up | Proposed six, pushed one step | 1 Heart scythe, 2 Heart daggers (pair), 3 Winged rapier, 4 Cupid longbow, 5 Heart morning star, 6 Star-and-heart wand | `round-3/SW1 - Sweetheart step up sheet.png` |
| SW2 | Sweetheart all out | The same six, pushed as far as it goes | 1 Heart scythe, 2 Heart daggers (pair), 3 Winged rapier, 4 Cupid longbow, 5 Heart morning star, 6 Star-and-heart wand | `round-3/SW2 - Sweetheart all out sheet.png` |
| SW3 | Sweetheart more weapons | Six more weapons to swap in | 1 Crescent glaive, 2 Bladed lace fan, 3 Hoop blades (pair), 4 Winged great sword, 5 Key sword, 6 Cat-claw gauntlets (pair) | `round-3/SW3 - Sweetheart more weapons sheet.png` |
| BD1 | Bardic step up | Proposed six, pushed one step | 1 Harp bow, 2 Violin rapier, 3 War drum hammer, 4 Trumpet blunderbuss, 5 Tuning-fork spear, 6 Bell flail | `round-3/BD1 - Bardic step up sheet.png` |
| BD2 | Bardic all out | The same six, pushed as far as it goes | 1 Harp bow, 2 Violin rapier, 3 War drum hammer, 4 Trumpet blunderbuss, 5 Tuning-fork spear, 6 Bell flail | `round-3/BD2 - Bardic all out sheet.png` |
| BD3 | Bardic more weapons | Six more weapons to swap in | 1 Cello great sword, 2 Hurdy-gurdy crossbow, 3 Piano-key whip sword, 4 Organ-pipe mace, 5 Chime staff, 6 War drumsticks (pair) | `round-3/BD3 - Bardic more weapons sheet.png` |
| TR1 | Trickster step up | Proposed six, pushed one step | 1 Harlequin sword, 2 Trick bombs (three), 3 Juggling-club maces (pair), 4 Jack-in-the-box hammer, 5 Pepperbox pistol, 6 Dice flail | `round-3/TR1 - Trickster step up sheet.png` |
| TR2 | Trickster all out | The same six, pushed as far as it goes | 1 Harlequin sword, 2 Trick bombs (three), 3 Juggling-club maces (pair), 4 Jack-in-the-box hammer, 5 Pepperbox pistol, 6 Dice flail | `round-3/TR2 - Trickster all out sheet.png` |
| TR3 | Trickster more weapons | Three more swords and three more replacements for the cards | 1 Grin sabre, 2 Scissor sword, 3 Zigzag great sword, 4 Throwing knives (top), 5 Juggling rings (below), 6 Marionette claw | `round-3/TR3 - Trickster more weapons sheet.png` |

What was checked on the sheets (measured on the files, not a judgement of taste):

- All nine show the six listed weapons, whole, in the listed order, and no weapon touches an edge of the picture.
- None carries a caption, a logo or a watermark. SW2 has small rune-like marks in a ring of light around the wand.
- BD2 was made twice. The first take drew the lute axe and the flute that Brandon had cut and left out the trumpet blunderbuss and the tuning-fork spear, so it was retried once. The first take is kept in `round-3/not-used/` and is not a candidate. Correction, December 2: both BD2 takes were sent a cut-off prompt (2,059 of 4,367 characters) because of a tooling fault, so the first take's wrong weapons came from the missing text, not from the model. `round-3/prompts.json` now holds exactly what was sent. The other eight prompts were checked and went out whole.
- On TR3 the throwing knives (4) sit above the juggling rings (5) in one column. On BD2 the harp bow's arrow stands to the left of the bow.
- TR1 came out with a lit floor and long cast shadows instead of the flat grey background; one shadow reaches the left edge.
- BD2 shows flame wisps on the blunderbuss, though the wording asked for no smoke or loose sparks.
- The Sweetheart sheets are still drawn with outlines. The Bardic and Trickster sheets look painted rather than fully rendered.
- None of the three sets now holds a gun except Bardic (trumpet blunderbuss) and Trickster (pepperbox pistol). Sweetheart has none.

## Round 4: more weapons, versions of the liked weapons, and effect options

Eighty-one pictures made overnight on December 2, 2026, for Brandon to choose from in the morning.

What Brandon asked, about effects (December 2, 12:03 AM MT):

> "Before I give you my answers, I notice some of them have particle effects on them. Is that even possible in blender? Do you have access to actually create particle effects on these weapons so that when they're downloaded and put in a game, they show with the particle effects or no?"

The answer given: Blender can make particle effects for the film, but they do not travel with the downloaded weapon. The game-ready formats carry the model, its materials and textures, and simple motion only. Glow, solid floating pieces and a baked spin do travel.

What Brandon then said (December 2, 1:41 AM MT), in full:

> "All right, the ultimate destination for this after the showcase is the fab store. So I wouldn't want the particle effects to be visible throughout the entire trailer. There should just be a point where we cut them on cinematically maybe when the weapons are spinning, they can have a moment where they particle effect happens and you really get a good view at it and then for a moment, like at the reveal of the whole set, they can kind of turn on. It means we have to update the video format some which is fine as long as it still matches with the music perfectly.
>
> All right, let's go through each of the three sets. I'll tell you all the weapons that I liked on the sweetheart. I really like the site, and I like the long sword, I like the staff on SW2 the last one, but I think we need to come up with some more options.
>
> For the bard I like the ward drum hammer on BD two and I like the chime staff on BD 3BD one I like the last one with the bells on it, I also think the trumpet gun is cool on both BD1 and BD2 but neither Trump gun is actually cool enough that nothing here out of all these sad meets the bar of what I'm looking for
>
> For the trickster set, I really like the swords on TR3, and the scissors.
>
> And that's it for that set. I think one gun is enough and that's already on the bar set so we need to generate more weapons and I like to see a variety of different particle effect so we can come up with what we think is cool and appropriate for each of the three sets maybe three options each? And a bunch more new weapon once we have all the weapons picked out we could then continually iterate on them until they look amazing. This all needs to be done and approved before we can get to work in blender. I'm going to bed now, so take the time to generate a whole bunch of images and keep it iterating on them that way when I wake up in the morning, I have tons of options and tons of different particles to choose from. I know that contradicts what I just said, but I just realized I'm going to be sleeping for the next eight hours and you might as well just continually work until we actually have something that looks awesome."

How that was read. These are readings, not Brandon's words, and he can correct any of them:

- The pack is headed for the Fab store. Effects show only at chosen moments of the film (a weapon's spin, the reveal of a whole set), not all the way through. The film's cut may change, and it must still land on the music.
- Sweetheart, liked: the heart scythe ("the site"), the long slim winged sword (SW1 and SW2 number 3; it could instead mean the winged great sword, SW3 number 4), and the star-and-heart wand on SW2 (number 6).
- Bardic, liked: the war drum hammer on BD2, the chime staff on BD3, the bell flail on BD1, and the idea of the trumpet gun, though neither drawing of it is good enough yet.
- Trickster, liked: the grin sabre and the zigzag great sword on TR3, and the scissor sword.
- One gun in the whole pack, in Bardic. No gun in Sweetheart or Trickster.
- The weapons not named are open, so each set needs more candidates. The number of weapons per set is still not decided.

What the round holds:

- New weapons: four sheets per set, four weapons each, 48 new weapons in all. None is a gun except in Bardic.
- Versions: each liked weapon redrawn as three versions on one sheet, with a crop of the liked drawing as the reference. The trumpet gun has four such sheets, twelve guns, because it was the one named as not good enough.
- Close-ups: the version judged strongest of eleven weapons, shown alone. The judging is the maker's, not Brandon's, and no close-up is a choice made for him.
- Effects: for each set, one weapon in a dark studio with effects off, then five different effects added to that exact frame; then a second weapon with effects off and four more effects. Nine effects per set, 27 in all.
- Proposed sets: for each set, one line-up of six weapons put forward as a starting point (the liked weapons in their strongest version, plus three of the new ones), and the same line-up twice more as the set reveal on the dark stage with an effect switched on. The six are a proposal only; any weapon can be swapped.

From this round on, the wording asks for a finished 3D render with effects switched off on a plain grey background, so the sheets show what the downloaded weapon would look like.

Clean pictures are 2752x1536, or 1536x2752 for seven upright close-ups. Labelled pictures are 2752x1946 and 1536x2981.
Because this round is large, its labelled pictures and overview pages are stored as JPEG, to keep the repo from growing by a second full-size copy of every picture. The clean pictures in `round-4/clean/` are the lossless PNG originals, and each has the same name as its labelled copy with `.png` at the end. Labelled pictures carry the code band above and a band below that numbers the weapons or says what the picture is.
The exact wording used for each picture is in `round-4/prompts.json`. The crops used as references are in `round-4/crops/`. The labels are made by `tools/refs/label_round.py 4`, from the list in `round-4/looks.json`.

Overview pages:

| File | What it holds |
|---|---|
| `round-4/ALL - round 4 Sweetheart weapons.jpg` | SW4 to SW9 and SW13 |
| `round-4/ALL - round 4 Bardic weapons.jpg` | BD4 to BD12 and BD15 to BD21 |
| `round-4/ALL - round 4 Trickster weapons.jpg` | TR4 to TR11 and TR15 |
| `round-4/ALL - round 4 close-ups.jpg` | The seven upright close-ups |
| `round-4/ALL - round 4 effects.jpg` | Effects off and effects 1 to 5, one row per set |
| `round-4/ALL - round 4 more effects.jpg` | Effects off and effects 6 to 9 on a second weapon, one row per set |
| `round-4/ALL - round 4 proposed sets.jpg` | The three proposed sixes, each beside its two set-reveal pictures |

New weapons:

| Code | Name | What it is | Weapons, left to right | File |
|---|---|---|---|---|
| SW4 | Sweetheart new weapons A | Four new weapons | 1 Unicorn lance, 2 Winged heart battle axe, 3 Wing blades (pair), 4 Heart crossbow | `round-4/SW4 - Sweetheart new weapons A sheet.jpg` |
| SW5 | Sweetheart new weapons B | Four new weapons | 1 Crystal katana, 2 Heart trident, 3 Halo chakram, 4 Locket spell book | `round-4/SW5 - Sweetheart new weapons B sheet.jpg` |
| SW6 | Sweetheart new weapons C | Four new weapons | 1 Crown war hammer, 2 Twin heart glaive, 3 Heart meteor hammer, 4 Mirror axe | `round-4/SW6 - Sweetheart new weapons C sheet.jpg` |
| SW13 | Sweetheart new weapons D | Four new weapons | 1 Cupid's arrow javelin, 2 Hairpin stilettos (pair), 3 Pearl nunchaku, 4 Tiara boomerang | `round-4/SW13 - Sweetheart new weapons D sheet.jpg` |
| BD4 | Bardic new weapons A | Four new weapons | 1 Gong battle axe, 2 War-horn halberd, 3 Tuning-fork sai (pair), 4 Saxophone scythe | `round-4/BD4 - Bardic new weapons A sheet.jpg` |
| BD5 | Bardic new weapons B | Four new weapons | 1 Horn great bow, 2 Cymbal blades (pair), 3 Organ-pipe great sword, 4 Conductor's rapier | `round-4/BD5 - Bardic new weapons B sheet.jpg` |
| BD6 | Bardic new weapons C | Four new weapons | 1 Violin-bow sabre, 2 Harp glaive, 3 Metronome axe, 4 Handbell daggers (pair) | `round-4/BD6 - Bardic new weapons C sheet.jpg` |
| BD19 | Bardic new weapons D | Four new weapons | 1 Herald's fanfare spear, 2 Triangle throwing blades (three), 3 Castanet gauntlets (pair), 4 Music-box morning star | `round-4/BD19 - Bardic new weapons D sheet.jpg` |
| TR4 | Trickster new weapons A | Four new weapons | 1 Jester's marotte mace, 2 Grin scythe, 3 Comedy and tragedy daggers (pair), 4 Knife-thrower's wheel | `round-4/TR4 - Trickster new weapons A sheet.jpg` |
| TR5 | Trickster new weapons B | Four new weapons | 1 Carousel lance, 2 Bladed yo-yo, 3 Fool's trident, 4 Laughing moon axe | `round-4/TR5 - Trickster new weapons B sheet.jpg` |
| TR6 | Trickster new weapons C | Four new weapons | 1 Harlequin longbow, 2 Jester-cap flail, 3 Pinwheel glaive, 4 Moon and star chain sickle | `round-4/TR6 - Trickster new weapons C sheet.jpg` |
| TR15 | Trickster new weapons D | Four new weapons | 1 Ringmaster's cane sword, 2 Wheel-of-fortune great axe, 3 Balance-pole twin spear, 4 Puppet-master's string blades | `round-4/TR15 - Trickster new weapons D sheet.jpg` |

Versions of the weapons Brandon liked:

| Code | Name | Starts from | Versions, left to right | File |
|---|---|---|---|---|
| SW7 | Heart scythe three versions | SW1 and SW2 number 1 | 1 Refined, 2 Double crescent, 3 Wing blade | `round-4/SW7 - Heart scythe three versions sheet.jpg` |
| SW8 | Long sword three versions | SW1 and SW2 number 3 | 1 Refined, 2 Ribbon guard, 3 Crystal blade | `round-4/SW8 - Long sword three versions sheet.jpg` |
| SW9 | Star-and-heart staff three versions | SW2 number 6 | 1 Wand, 2 Sceptre, 3 Full staff | `round-4/SW9 - Star-and-heart staff three versions sheet.jpg` |
| BD7 | War drum hammer three versions | BD2 number 3 | 1 Refined, 2 Thunder drum, 3 Crested drum | `round-4/BD7 - War drum hammer three versions sheet.jpg` |
| BD8 | Chime staff three versions | BD3 number 5 | 1 Refined, 2 Chime crown, 3 Winged chimes | `round-4/BD8 - Chime staff three versions sheet.jpg` |
| BD9 | Bell flail three versions | BD1 number 6 | 1 Two bells, 2 Great bell, 3 Five bells | `round-4/BD9 - Bell flail three versions sheet.jpg` |
| BD12 | Bell flail three more versions | BD1 number 6 | 1 Two bells, 2 Great spiked bell, 3 Four bells, clef head | `round-4/BD12 - Bell flail three more versions sheet.jpg` |
| BD10 | Trumpet gun three versions | BD1 and BD2 number 4 | 1 Trumpet blunderbuss, 2 Fanfare volley gun, 3 Herald's long musket | `round-4/BD10 - Trumpet gun three versions sheet.jpg` |
| BD11 | Brass gun three more versions | BD1 and BD2 number 4 | 1 Horn hand cannon, 2 Petal-horn blunderbuss, 3 Slide rifle | `round-4/BD11 - Brass gun three more versions sheet.jpg` |
| BD17 | Brass gun three heavy versions | The trumpet gun idea, new shapes | 1 Lion-mouth trumpet cannon, 2 Pipe-organ volley gun, 3 Sousaphone shoulder cannon | `round-4/BD17 - Brass gun three heavy versions sheet.jpg` |
| BD18 | Brass gun three sidearm versions | The trumpet gun idea, new shapes | 1 Bugle revolver, 2 Twin-bell duelling pistol, 3 Trombone-slide pump gun | `round-4/BD18 - Brass gun three sidearm versions sheet.jpg` |
| TR7 | Grin sabre three versions | TR3 number 1 | 1 Refined, 2 Golden teeth, 3 Open jaws | `round-4/TR7 - Grin sabre three versions sheet.jpg` |
| TR11 | Grin sabre three more versions | TR3 number 1 | 1 Refined, 2 Golden teeth, 3 Great grin | `round-4/TR11 - Grin sabre three more versions sheet.jpg` |
| TR8 | Scissor sword three versions | TR3 number 2 | 1 Refined, 2 Two masks, 3 Great shears | `round-4/TR8 - Scissor sword three versions sheet.jpg` |
| TR9 | Zigzag great sword three versions | TR3 number 3 | 1 Refined, 2 Harlequin split, 3 Broken bolt | `round-4/TR9 - Zigzag great sword three versions sheet.jpg` |
| TR10 | Zigzag great sword three more versions | TR3 number 3 | 1 Refined, 2 Harlequin split, 3 Broken bolt | `round-4/TR10 - Zigzag great sword three more versions sheet.jpg` |

Close-ups:

| Code | Name | Shape | What it is | File |
|---|---|---|---|---|
| SW10 | Heart scythe close-up | Upright | Close-up of SW7 number 1 (refined heart scythe): the same design shown alone, at a higher finish. | `round-4/SW10 - Heart scythe close-up sheet.jpg` |
| SW11 | Crystal long sword close-up | Upright | Close-up of SW8 number 3 (crystal blade): the same design shown alone, at a higher finish. | `round-4/SW11 - Crystal long sword close-up sheet.jpg` |
| SW12 | Star-and-heart staff close-up | Upright | Close-up of SW9 number 3 (full staff): the same design shown alone, at a higher finish. | `round-4/SW12 - Star-and-heart staff close-up sheet.jpg` |
| BD13 | War drum hammer close-up | Upright | Close-up of BD7 number 2 (thunder drum): the same design shown alone, at a higher finish. | `round-4/BD13 - War drum hammer close-up sheet.jpg` |
| BD14 | Chime staff close-up | Upright | Close-up of BD8 number 3 (winged chimes): the same design shown alone, at a higher finish. | `round-4/BD14 - Chime staff close-up sheet.jpg` |
| BD15 | Fanfare volley gun close-up | Wide | Close-up of BD10 number 2 (fanfare volley gun): the same design shown alone, at a higher finish. | `round-4/BD15 - Fanfare volley gun close-up sheet.jpg` |
| BD16 | Horn hand cannon close-up | Wide | Close-up of BD11 number 1 (horn hand cannon): the same design shown alone, at a higher finish. | `round-4/BD16 - Horn hand cannon close-up sheet.jpg` |
| BD20 | Lion-mouth trumpet cannon close-up | Wide | Close-up of BD17 number 1 (lion-mouth trumpet cannon): the same design shown alone, at a higher finish. | `round-4/BD20 - Lion-mouth trumpet cannon close-up sheet.jpg` |
| BD21 | Pipe-organ volley gun close-up | Wide | Close-up of BD17 number 2 (pipe-organ volley gun): the same design shown alone, at a higher finish. | `round-4/BD21 - Pipe-organ volley gun close-up sheet.jpg` |
| TR12 | Grin sabre close-up | Upright | Close-up of TR7 number 2 (golden teeth): the same design shown alone, at a higher finish. | `round-4/TR12 - Grin sabre close-up sheet.jpg` |
| TR13 | Scissor sword close-up | Upright | Close-up of TR8 number 2 (two masks): the same design shown alone, at a higher finish. | `round-4/TR13 - Scissor sword close-up sheet.jpg` |

Effect options. "Film only" means the effect is made for the film and is not part of the downloaded weapon:

| Code | Name | Set | What it is | File |
|---|---|---|---|---|
| SWFX0 | Sweetheart effects off | Sweetheart | Effects off, on the heart scythe (SW7 number 1): how a weapon looks in the download and for most of the film. Effects 1 to 5 are added to this exact frame. | `round-4/SWFX0 - Sweetheart effects off sheet.jpg` |
| SWFX1 | Sweetheart effect 1 heart burst | Sweetheart | Heart burst: hearts and stars pop out of the crystal on a music hit. Film only, not in the download. | `round-4/SWFX1 - Sweetheart effect 1 heart burst sheet.jpg` |
| SWFX2 | Sweetheart effect 2 petal swirl | Sweetheart | Petal swirl: glowing petals spiral up the weapon while it turns. Film only. | `round-4/SWFX2 - Sweetheart effect 2 petal swirl sheet.jpg` |
| SWFX3 | Sweetheart effect 3 feathers and halo | Sweetheart | Feathers and halo: a halo ring of light with slow falling feathers. The halo ring can be a solid part that ships; the feathers are film only. | `round-4/SWFX3 - Sweetheart effect 3 feathers and halo sheet.jpg` |
| SWFX4 | Sweetheart effect 4 glitter slash | Sweetheart | Glitter slash: a ribbon of light and glitter follows the blade through one swing. Film only. | `round-4/SWFX4 - Sweetheart effect 4 glitter slash sheet.jpg` |
| SWFX5 | Sweetheart effect 5 heart rings | Sweetheart | Heart rings: heart-shaped ripples of light pulse out of the crystal on the beat. Film only. | `round-4/SWFX5 - Sweetheart effect 5 heart rings sheet.jpg` |
| SWFX6 | Sweetheart effects off staff | Sweetheart | Effects off, on the star-and-heart staff (SW9 number 3). Effects 6 to 9 are added to this exact frame. | `round-4/SWFX6 - Sweetheart effects off staff sheet.jpg` |
| SWFX7 | Sweetheart effect 6 star comets | Sweetheart | Star comets: small stars orbit the head and leave comet trails. The stars can be solid parts that ship with a simple spin; the trails are film only. | `round-4/SWFX7 - Sweetheart effect 6 star comets sheet.jpg` |
| SWFX8 | Sweetheart effect 7 magic circle | Sweetheart | Magic circle: a heart-and-star circle lights up on the floor under the weapon. Film only. | `round-4/SWFX8 - Sweetheart effect 7 magic circle sheet.jpg` |
| SWFX9 | Sweetheart effect 8 crystal butterflies | Sweetheart | Crystal butterflies: glowing crystal butterflies circle the weapon. Film only. | `round-4/SWFX9 - Sweetheart effect 8 crystal butterflies sheet.jpg` |
| SWFX10 | Sweetheart effect 9 ribbon aurora | Sweetheart | Ribbon aurora: ribbons of light stream up and curl like satin. Film only. | `round-4/SWFX10 - Sweetheart effect 9 ribbon aurora sheet.jpg` |
| BDFX0 | Bardic effects off | Bardic | Effects off, on the war drum hammer (BD7 number 2): how a weapon looks in the download and for most of the film. Effects 1 to 5 are added to this exact frame. | `round-4/BDFX0 - Bardic effects off sheet.jpg` |
| BDFX1 | Bardic effect 1 sound rings | Bardic | Sound rings: gold shock rings pulse off the drum face on each hit of the music. Film only. | `round-4/BDFX1 - Bardic effect 1 sound rings sheet.jpg` |
| BDFX2 | Bardic effect 2 note stream | Bardic | Note stream: a glowing staff ribbon with notes winds around the weapon. Film only. | `round-4/BDFX2 - Bardic effect 2 note stream sheet.jpg` |
| BDFX3 | Bardic effect 3 string waves | Bardic | String waves: threads of light vibrate like plucked strings, in time with the music. Film only. | `round-4/BDFX3 - Bardic effect 3 string waves sheet.jpg` |
| BDFX4 | Bardic effect 4 brass embers | Bardic | Brass embers: a spray of forge sparks off the striking face on the big hit. Film only. | `round-4/BDFX4 - Bardic effect 4 brass embers sheet.jpg` |
| BDFX5 | Bardic effect 5 resonance shards | Bardic | Resonance shards: solid gold chime pieces orbit the head. The pieces are real geometry and could ship in the download with a simple spin; the light trails are film only. | `round-4/BDFX5 - Bardic effect 5 resonance shards sheet.jpg` |
| BDFX6 | Bardic effects off chime staff | Bardic | Effects off, on the chime staff (BD8 number 3). Effects 6 to 9 are added to this exact frame. | `round-4/BDFX6 - Bardic effects off chime staff sheet.jpg` |
| BDFX7 | Bardic effect 6 resonance circle | Bardic | Resonance circle: a ring of staff lines lights up on the floor and pulses with the music. Film only. | `round-4/BDFX7 - Bardic effect 6 resonance circle sheet.jpg` |
| BDFX8 | Bardic effect 7 pillars of light | Bardic | Pillars of light: organ-pipe beams rise behind the weapon, one per note. Film only. | `round-4/BDFX8 - Bardic effect 7 pillars of light sheet.jpg` |
| BDFX9 | Bardic effect 8 ringing chimes | Bardic | Ringing chimes: every chime gives off a small ring of light and falling gold dust. Film only. | `round-4/BDFX9 - Bardic effect 8 ringing chimes sheet.jpg` |
| BDFX10 | Bardic effect 9 floor shock ring | Bardic | Floor shock ring: a ring of gold dust races out along the floor on a big hit. Film only. | `round-4/BDFX10 - Bardic effect 9 floor shock ring sheet.jpg` |
| TRFX0 | Trickster effects off | Trickster | Effects off, on the grin sabre (TR7 number 2): how a weapon looks in the download and for most of the film. Effects 1 to 5 are added to this exact frame. | `round-4/TRFX0 - Trickster effects off sheet.jpg` |
| TRFX1 | Trickster effect 1 confetti burst | Trickster | Confetti burst: confetti and streamers pop on the reveal hit. Film only. | `round-4/TRFX1 - Trickster effect 1 confetti burst sheet.jpg` |
| TRFX2 | Trickster effect 2 stage smoke | Trickster | Stage smoke: violet smoke with gold stars, like a magician's entrance. Film only. | `round-4/TRFX2 - Trickster effect 2 stage smoke sheet.jpg` |
| TRFX3 | Trickster effect 3 harlequin tiles | Trickster | Harlequin tiles: the diamond pattern lifts off and orbits the weapon. The tiles are real geometry and could ship with a simple spin. | `round-4/TRFX3 - Trickster effect 3 harlequin tiles sheet.jpg` |
| TRFX4 | Trickster effect 4 grin afterimage | Trickster | Grin afterimage: a giant glowing grin flashes behind the blade after a swing. Film only. | `round-4/TRFX4 - Trickster effect 4 grin afterimage sheet.jpg` |
| TRFX5 | Trickster effect 5 spark fountain | Trickster | Spark fountain: stage fireworks fire up on both sides at the set reveal. Film only. | `round-4/TRFX5 - Trickster effect 5 spark fountain sheet.jpg` |
| TRFX6 | Trickster effects off scissor sword | Trickster | Effects off, on the scissor sword (TR8 number 2). Effects 6 to 9 are added to this exact frame. | `round-4/TRFX6 - Trickster effects off scissor sword sheet.jpg` |
| TRFX7 | Trickster effect 6 puppet strings | Trickster | Puppet strings: strings of light run up from the weapon as if it were a marionette. Film only. | `round-4/TRFX7 - Trickster effect 6 puppet strings sheet.jpg` |
| TRFX8 | Trickster effect 7 spotlights | Trickster | Spotlights: two stage beams cross on the weapon with drifting glitter. Film only. | `round-4/TRFX8 - Trickster effect 7 spotlights sheet.jpg` |
| TRFX9 | Trickster effect 8 cut in the air | Trickster | Cut in the air: the scissors leave a glowing cut with curling ribbon edges. Film only. | `round-4/TRFX9 - Trickster effect 8 cut in the air sheet.jpg` |
| TRFX10 | Trickster effect 9 mirror shards | Trickster | Mirror shards: broken mirror pieces orbit and flash. The shards are real geometry and could ship with a simple spin. | `round-4/TRFX10 - Trickster effect 9 mirror shards sheet.jpg` |

Proposed sets and set reveals:

| Code | Name | What it is | Weapons, left to right, or what it shows | File |
|---|---|---|---|---|
| SW14 | Sweetheart proposed six | A proposed six, effects off, built from crops of the earlier pictures | 1 Heart scythe, 2 Crystal long sword, 3 Star-and-heart staff, 4 Winged heart battle axe, 5 Crown war hammer, 6 Heart crossbow | `round-4/SW14 - Sweetheart proposed six sheet.jpg` |
| SW15 | Sweetheart set reveal A | SW14 on the dark stage, effect on | Set reveal A: the proposed six on the dark stage as hearts, stars and petals burst from every crystal at once. | `round-4/SW15 - Sweetheart set reveal A sheet.jpg` |
| SW16 | Sweetheart set reveal B | SW14 on the dark stage, effect on | Set reveal B: the proposed six on the dark stage, a halo over each weapon and feathers falling. | `round-4/SW16 - Sweetheart set reveal B sheet.jpg` |
| BD22 | Bardic proposed six | A proposed six, effects off, built from crops of the earlier pictures | 1 War drum hammer, 2 Chime staff, 3 Bell flail, 4 Fanfare volley gun, 5 Organ-pipe great sword, 6 Harp glaive | `round-4/BD22 - Bardic proposed six sheet.jpg` |
| BD23 | Bardic set reveal A | BD22 on the dark stage, effect on | Set reveal A: the proposed six on the dark stage as gold sound rings pulse from every weapon on the hit. | `round-4/BD23 - Bardic set reveal A sheet.jpg` |
| BD24 | Bardic set reveal B | BD22 on the dark stage, effect on | Set reveal B: the proposed six on the dark stage, one glowing staff ribbon with notes weaving through the line-up. | `round-4/BD24 - Bardic set reveal B sheet.jpg` |
| TR16 | Trickster proposed six | A proposed six, effects off, built from crops of the earlier pictures | 1 Grin sabre, 2 Scissor sword, 3 Zigzag great sword, 4 Jester's marotte mace, 5 Laughing moon axe, 6 Harlequin longbow | `round-4/TR16 - Trickster proposed six sheet.jpg` |
| TR17 | Trickster set reveal A | TR16 on the dark stage, effect on | Set reveal A: the proposed six on the dark stage with spark fountains at both ends and confetti falling. | `round-4/TR17 - Trickster set reveal A sheet.jpg` |
| TR18 | Trickster set reveal B | TR16 on the dark stage, effect on | Set reveal B: the proposed six on the dark stage in violet smoke with gold stars and crossing spotlights. | `round-4/TR18 - Trickster set reveal B sheet.jpg` |

What was checked on the pictures (measured or seen on the files, not a judgement of taste):

- Every weapon sheet shows the listed weapons, whole, in the listed order. On the grey sheets no weapon touches an edge of the picture.
- None carries a caption, a logo or a watermark. BDFX2 shows music notes, which the effect asks for.
- Eighty-three pictures were generated and 81 are kept. Two were made and are not here: a first BD6 that was sent a cut-off prompt (470 characters) by the same tooling fault as round 3's BD2, and TR14, a second take of TR6 that came out with smeared fragments. Every prompt after the first batch was checked for length before it was sent.
- BD4: the war-horn halberd (2) has its beast head at the foot of the haft instead of at the top.
- BD9: thin black lines divide the three versions, and the handles look like flutes with finger holes. Version 1 has two bells, not three. BD12 is the second try with plain handles; its third version has four bells, not five.
- BD10 and BD11: some guns are drawn tilted, and BD10 has a graded floor instead of flat grey.
- BD19: the triangle throwing blades (2) came out as three solid triangular plates with straps, not open triangles.
- TR6 and TR11 have thin black lines between the weapons. TR15 has four bands of slightly different grey behind the weapons.
- TR7: the third version came out as a symmetrical paddle with two rows of teeth, not a pair of jaws. TR11 is the second try, with the teeth on the inner curve.
- TR9: all three versions came out as nearly straight swords with small steps, far less of a zigzag than TR3 number 3. TR10 is the second try, with a bold lightning-bolt blade on all three.
- SW13 is drawn with outlines, more like a painting than a render.
- The close-ups keep the design of the version they start from. SW10 and TR12 are turned a little instead of straight-on; BD15 and BD16 are seen at an angle; BD20 and BD21 are in side profile. On TR13 the two masks' eyes glow red and blue, which the version on TR8 does not show.
- The Sweetheart sheets SW4 to SW9 look more painted than the Bardic and Trickster sheets; the Sweetheart close-ups and the line-up SW14 are rendered.
- The three proposed line-ups show the six listed weapons in the listed order, and each keeps the design of the picture it came from. The set-reveal pictures keep the six weapons and their places.
- SWFX8 and BDFX7 draw a patterned circle on the floor; the patterns hold small marks that are not letters.
- The effect pictures keep the weapon, the camera and the studio of their effects-off frame. They are pictures of an idea: none has been built in Blender yet, so how each looks in motion is unknown.

Fab rules that bear on the effects (read on Epic's Fab pages, December 2, 2026):

- A listing's pictures and video may show things that are not in the download, but the listing has to say clearly what is not included. Epic recommends naming effects that are not included. Sources: https://dev.epicgames.com/documentation/en-us/fab/publishing-assets-for-sale-or-free-download-in-fab and https://dev.epicgames.com/documentation/fab/using-the-3d-editor-in-fab?lang=en-US
- A listing video is 1920x1080, at most 300 MB, and Fab uses its first frame as the thumbnail. Listing pictures are at least 1920x1080 and under 3 MB. Source: https://dev.epicgames.com/documentation/fab/asset-file-format-and-structure-requirements-in-fab?lang=en-US
- The game-ready format carries meshes, materials, textures and simple animation, not particle systems. Source: https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html

## Round 5: an overnight run on all three sets, with music notes for Bardic and reveals A and B for Trickster

987 pictures made overnight on December 2, 2026, between 2:42 and 6:46 AM MT, for Brandon to choose from in the morning.

What Brandon said (December 2, 2:29 AM MT), in full:

> "I like the idea of music notes particles for the bards we should continue to refine and make better versions of that.
>
> I like reveal an and b for the trickster let's also refine and come up with new ideas.
>
> I'm turning you into max please continue to work until 9:00am tomorrow continuing generating new options and refining."

How that was read. These are readings, not Brandon's words, and he can correct any of them:

- Bardic's effect is glowing music notes (round 4's BDFX2, "Note stream"). The round works on what the notes look like, what colour they are, how many there are and how they leave each weapon.
- "Reveal an and b" is read as round 4's Trickster set reveal A (TR17: spark fountains and falling confetti) and set reveal B (TR18: violet smoke, gold stars and crossing spotlights). He likes both, so both are refined, tried together and joined by new ideas.
- "9:00am tomorrow" is read as 9:00 AM Mountain Time on December 2, the morning he wakes up.
- The questions left open after round 4 are still open: which weapons go in each set, how many, and which effect each set gets. So the round kept working on all three sets, Sweetheart included, although this message does not name it.
- The rules from his earlier messages still hold: no shields, whips, umbrellas, cards, flute, tambourine or guitar axe; one gun in the whole pack, in Bardic; no heart shapes in Trickster.
- Nothing in this round is approved, and no Blender work has started.

Where to start. Each set has one page of 24 sheets that the maker judged the most useful of the night. The judging is the maker's, not Brandon's, and no sheet on these pages is a choice made for him:

- `round-5/ALL - round 5 Sweetheart start here.jpg`
- `round-5/ALL - round 5 Bardic start here.jpg`
- `round-5/ALL - round 5 Trickster start here.jpg`

What the round holds: 987 sheets (Sweetheart 280, Bardic 364, Trickster 343):

| Kind | What it is | Sweetheart | Bardic | Trickster |
|---|---|---|---|---|
| Line-ups | Six weapons put forward as one set, effects off, on plain grey | 8 | 8 | 8 |
| New weapons | Four new weapons on a sheet | 13 | 13 | 13 |
| Guns | Three guns on a sheet (Bardic only) | 0 | 8 | 0 |
| Bolder versions | One weapon redrawn as three versions on a sheet | 14 | 13 | 14 |
| Close-ups | One weapon, or one pair, alone at a higher finish | 70 | 79 | 69 |
| Front, side and back | Three views of one weapon, for modelling | 8 | 8 | 8 |
| Effects-off frames | One weapon in the dark studio with effects off, the starting frame for effects | 9 | 13 | 9 |
| Single-weapon effects | One effect added to an effects-off frame | 51 | 121 | 47 |
| Storyboards and decision sheets | Four panels: four moments of one shot, or four options side by side | 25 | 32 | 36 |
| Set reveals | The whole set on the stage with an effect on | 82 | 69 | 139 |

- New weapons: 39 sheets of four, 156 new weapons in all, 52 per set, none repeated and none a gun. The guns are on their own 8 sheets of three: 24 guns, all Bardic.
- Bolder versions: 41 sheets of three, 123 versions in all. The ten weapons Brandon named each have an "all-out" sheet (SW169 to SW171, BD177 to BD180, TR228 to TR230), and each of those versions has its own close-up (SW184 to SW192, BD191 to BD202, TR251 to TR259).
- Line-ups: eight per set, named 2A, 2B, 3A, 3B, 4A, 4B, 5A and 5B. Each is a proposal of six weapons by the maker. The number of weapons per set is still Brandon's to decide; six is only what round 4 assumed.
- Effects and set reveals are pictures of an idea. None has been built in Blender, so how each looks in motion is not known.

The fifteen waves, in the order they were made. A wave is one batch of sheets made together, looked at, and then used to decide the next batch:

| Wave | Saved (AM, MT) | Sheets | What it added |
|---|---|---|---|
| 1 | 2:42 to 2:44 | 43 | First new weapons and guns; first note effects, single-weapon effects and set reveals |
| 2 | 2:51 to 2:56 | 71 | More single-weapon effects and set reveals; three bolder versions of each weapon Brandon named |
| 3 | 3:13 to 3:21 | 76 | First close-ups; line-ups 2A and 2B; effects-off frames for more weapons; the first storyboards |
| 4 | 3:25 to 3:41 | 83 | A wide spread of effect and set-reveal ideas on line-up 2A |
| 5 | 3:51 to 4:00 | 74 | New weapons; bolder versions of the partner weapons; close-ups; more storyboards |
| 6 | 4:14 to 4:23 | 81 | New weapons; close-ups; the note ribbon on every weapon; reveals A and B on single weapons |
| 7 | 4:31 to 4:48 | 77 | Close-ups; new weapons; front, side and back views of line-up 2A; fourth passes of reveals A and B |
| 8 | 4:46 to 5:00 | 76 | Close-ups; new weapons; bolder versions; line-ups 3A and 3B; extreme close shots of the effects |
| 9 | 5:09 to 5:23 | 85 | Close-ups; new weapons; more front, side and back views; the first true wide shots |
| 10 | 5:31 to 5:48 | 85 | Close-ups; new weapons; line-ups 4A and 4B; a storyboard of the spin moment for every weapon of 2A |
| 11 | 5:58 to 6:14 | 77 | Three all-out versions of each weapon Brandon named; new weapon types; decision sheets for notes and reveal sizes |
| 12 | 6:15 to 6:27 | 67 | Close-ups of every all-out version and of the wave 11 weapons; more reveal ideas |
| 13 | 6:27 to 6:38 | 30 | Line-ups 5A and 5B; one four-finalists sheet per set; reveals on the new line-ups |
| 14 | 6:34 to 6:41 | 35 | All-out versions of the other weapons of 5A; effects on the all-out weapons |
| 15 | 6:40 to 6:45 | 27 | Close-ups of the wave 14 versions |

The line-ups, as proposed by the maker. Each sheet shows the six weapons left to right in this order:

| Code | Line-up | Weapons, left to right |
|---|---|---|
| SW32 | Sweetheart line-up 2A | 1 Seraph scythe, 2 Seraph long sword, 3 Orbit staff, 4 Heartbreaker great sword, 5 Cupid's great bow, 6 Swan-wing halberd |
| SW33 | Sweetheart line-up 2B | 1 Moon and star scythe, 2 Winged great sword, 3 Moon cradle staff, 4 Starburst morning star, 5 Heart war fans (pair), 6 Crystal claw gauntlets (pair) |
| SW114 | Sweetheart line-up 3A | 1 Seraph scythe, 2 Seraph long sword, 3 Orbit staff, 4 Rose-window great axe, 5 Chandelier flail, 6 Wax-seal war hammer |
| SW115 | Sweetheart line-up 3B | 1 Seraph scythe, 2 Seraph long sword, 3 Orbit staff, 4 Heart anchor, 5 Rose bouquet mace, 6 Swan bow |
| SW150 | Sweetheart line-up 4A | 1 Seraph scythe, 2 Seraph long sword, 3 Orbit staff, 4 Double rose great axe, 5 Heart-cage chandelier flail, 6 Wax-seal war hammer |
| SW151 | Sweetheart line-up 4B | 1 Seraph scythe, 2 Seraph long sword, 3 Orbit staff, 4 Shooting-star partisan, 5 Prism scimitar, 6 Birdcage lantern mace |
| SW202 | Sweetheart line-up 5A | 1 Archangel scythe, 2 Seraph's oath long sword, 3 Armillary staff, 4 Double rose great axe, 5 Heart-cage chandelier flail, 6 Cupid's great bow |
| SW203 | Sweetheart line-up 5B | 1 Heart reaper scythe, 2 Constellation long sword, 3 Comet staff, 4 Petal bardiche, 5 Enchanted-rose mace, 6 Butterfly balisongs |
| BD45 | Bardic line-up 2A | 1 Lion drum hammer, 2 Sun chimes staff, 3 Tower bell flail, 4 Valve hand cannon, 5 Eighth-note war axe, 6 Harp great bow |
| BD46 | Bardic line-up 2B | 1 Drum and cymbals hammer, 2 Bell tree staff, 3 Lion's roar flail, 4 Royal fanfare carbine, 5 Carnyx war pike, 6 Stave long sword |
| BD131 | Bardic line-up 3A | 1 Lion drum hammer, 2 Sun chimes staff, 3 Tower bell flail, 4 Valve hand cannon, 5 Bass-clef scythe, 6 Grand-piano great axe |
| BD132 | Bardic line-up 3B | 1 Lion drum hammer, 2 Sun chimes staff, 3 Tower bell flail, 4 Music-box revolver, 5 Fermata glaive, 6 Lion harp great bow |
| BD161 | Bardic line-up 4A | 1 Lion drum hammer, 2 Sun chimes staff, 3 Tower bell flail, 4 Valve hand cannon, 5 Lion's clef scythe, 6 Double-keyboard great axe |
| BD162 | Bardic line-up 4B | 1 Lion drum hammer, 2 Sun chimes staff, 3 Tower bell flail, 4 Gramophone wheel-lock blunderbuss, 5 Treble-clef great sword, 6 Marcato war spear |
| BD212 | Bardic line-up 5A | 1 Pride of lions hammer, 2 Noon sun staff, 3 Cathedral bell flail, 4 Lion's fanfare hand cannon, 5 Xylophone great cleaver, 6 Harp great bow |
| BD213 | Bardic line-up 5B | 1 Thunder lion hammer, 2 Eclipse staff, 3 Bell of war flail, 4 Double-coil hand cannon, 5 Glass-armonica lance, 6 Repeat-sign great sword |
| TR51 | Trickster line-up 2A | 1 Laughing moon sabre, 2 Grand opening shears, 3 Marquee bolt great sword, 4 Fool's-cap great axe, 5 Jack-in-the-box hammer, 6 Hypnotist's pendulum flail |
| TR52 | Trickster line-up 2B | 1 Masked sabre, 2 Pinking shears, 3 Forked bolt great sword, 4 Strongman's great mallet, 5 Flame-hoop ring blade, 6 Dice flail |
| TR164 | Trickster line-up 3A | 1 Laughing moon sabre, 2 Grand opening shears, 3 Marquee bolt great sword, 4 Two-faced great axe, 5 Nutcracker great maul, 6 Moon-face watch flail |
| TR165 | Trickster line-up 3B | 1 Laughing moon sabre, 2 Grand opening shears, 3 Marquee bolt great sword, 4 Conjurer's staff, 5 Mirror-shard daggers (pair), 6 Wind-up key great sword |
| TR209 | Trickster line-up 4A | 1 Laughing moon sabre, 2 Grand opening shears, 3 Marquee bolt great sword, 4 Chess-knight war axe, 5 Nutcracker jaws great maul, 6 Magic-lantern flail |
| TR210 | Trickster line-up 4B | 1 Laughing moon sabre, 2 Grand opening shears, 3 Marquee bolt great sword, 4 Nutcracker general great maul, 5 Jester's-shoe war pick, 6 Mirror-shard daggers |
| TR271 | Trickster line-up 5A | 1 Harvest moon sabre, 2 Royal shears, 3 Showtime great sword, 4 Nutcracker jaws great maul, 5 Chess-knight war axe, 6 Prize-claw man-catcher |
| TR272 | Trickster line-up 5B | 1 Man in the moon sabre, 2 Comedy and tragedy shears, 3 Neon bolt great sword, 4 Spring-punch gauntlet, 5 Juggler's bolas, 6 Magician's wand quarterstaff |

Line-up 5A is every weapon pushed furthest; 5B is a second six made of alternates. Any weapon in any line-up can be swapped for any other weapon of the round.

The sheets made for a decision. Each shows four options side by side on the same weapon or the same set:

| Set | Question | Sheets |
|---|---|---|
| Bardic | What the notes look like | BDFX143 (four styles: the ribbon, the duet, five big notes, the notes lift off) |
| Bardic | What colour the notes are | BDFX144 (four colours) |
| Bardic | How many notes | BDFX95 (four volumes, from very quiet to very loud) |
| Bardic | How the notes leave the weapon | BDFX161 on the Pride of lions hammer and BDFX155 on the Sun chimes staff (four forms each) |
| Bardic | The set reveal | BD221 (the duet, the scale, the great staff, the music box) |
| Trickster | How big reveals A and B are | TR232 (reveal A at four sizes), TR233 (reveal B at four sizes) |
| Trickster | How to use both reveals | TR264 (storyboard: reveal B builds, then reveal A hits), TR265 and TR275 (both at once) |
| Trickster | The set reveal | TR280 (reveal A, reveal B, both at once, six jack-in-the-boxes) |
| Trickster | The effect on a single weapon | TRFX74, TRFX69, TRFX70 (four effects each, on the sabre, the shears and the bolt sword) |
| Sweetheart | The effect on a single weapon | SWFX79, SWFX75, SWFX72 (four effects each, on the scythe, the staff and the long sword) |
| Sweetheart | The set reveal | SW211 (a heart drawn in light, the rose-window floor, the snow globe, shooting stars) |

Pictures and files:

- Sizes: 785 at 2752x1536, 139 at 1536x2752, 63 at 1792x2400.
- The clean pictures are in `round-5/clean/`, named `<code> - <name> sheet.jpg`. Because the round is so large they are stored as JPEG (quality 92, full colour detail), not PNG. The lossless originals are kept in the working folder of the chat that made the round, not in this repo. Since December 3 they are lossless WebP files with the same pixels, not PNG (see "What was done to the files of the earlier packs" under round 7).
- Labelled copies of the single sheets are not stored for this round. `python3 tools/refs/label_round.py 5 --sheets-only` makes them from the clean pictures.
- `round-5/looks.json` lists every sheet (code, name, the weapons or the caption) and the overview pages. `round-5/prompts.json` holds the exact wording sent for every sheet, the pictures attached to it, and the history of every retake. Paths in it that start with `round-5-work/` point into the working folder, not into this repo.
- `round-5/JUDGING.md` is the maker's judging log, wave by wave, written during the night. `round-5/shortlist.json` lists the 24 sheets on each start-here page.
- Every sheet was made with the same image model as rounds 1 to 4 (`nano_banana_pro`). Before the run, four test pictures compared two other models on the Seraph scythe and the Valve hand cannon; neither was better, so the model was not changed. The test pictures are not in the repo.

Overview pages. Each page shows its sheets small, with the code and name above each one:

| File | What it holds | Sheets |
|---|---|---|
| `round-5/ALL - round 5 Sweetheart start here.jpg` | Start here. The maker's shortlist of the night (the maker's judging, not a decision) | 24 |
| `round-5/ALL - round 5 Bardic start here.jpg` | Start here. The maker's shortlist of the night (the maker's judging, not a decision) | 24 |
| `round-5/ALL - round 5 Trickster start here.jpg` | Start here. The maker's shortlist of the night (the maker's judging, not a decision) | 24 |
| `round-5/ALL - round 5 Sweetheart line-ups and new weapons.jpg` | The maker's proposed line-ups, then new weapon sheets | 21 |
| `round-5/ALL - round 5 Sweetheart bolder versions.jpg` | Three bolder versions of single weapons | 14 |
| `round-5/ALL - round 5 Sweetheart close-ups 1 of 2.jpg` | Single weapons at a higher finish 1 of 2 | 22 |
| `round-5/ALL - round 5 Sweetheart close-ups 2 of 2.jpg` | Single weapons at a higher finish 2 of 2 | 21 |
| `round-5/ALL - round 5 Sweetheart close-ups of pairs and flails 1 of 2.jpg` | Pairs, flails and other wide weapons at a higher finish 1 of 2 | 14 |
| `round-5/ALL - round 5 Sweetheart close-ups of pairs and flails 2 of 2.jpg` | Pairs, flails and other wide weapons at a higher finish 2 of 2 | 13 |
| `round-5/ALL - round 5 Sweetheart front side and back views.jpg` | Three views of single weapons for the build: the six of line-up 2A and two of line-up 3A | 8 |
| `round-5/ALL - round 5 Sweetheart single-weapon effects 1 of 3.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 1 of 3 | 23 |
| `round-5/ALL - round 5 Sweetheart single-weapon effects 2 of 3.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 2 of 3 | 23 |
| `round-5/ALL - round 5 Sweetheart single-weapon effects 3 of 3.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 3 of 3 | 21 |
| `round-5/ALL - round 5 Sweetheart set reveals 1 of 5.jpg` | Effects across the whole set (storyboards first) 1 of 5 | 20 |
| `round-5/ALL - round 5 Sweetheart set reveals 2 of 5.jpg` | Effects across the whole set (storyboards first) 2 of 5 | 20 |
| `round-5/ALL - round 5 Sweetheart set reveals 3 of 5.jpg` | Effects across the whole set (storyboards first) 3 of 5 | 20 |
| `round-5/ALL - round 5 Sweetheart set reveals 4 of 5.jpg` | Effects across the whole set (storyboards first) 4 of 5 | 20 |
| `round-5/ALL - round 5 Sweetheart set reveals 5 of 5.jpg` | Effects across the whole set (storyboards first) 5 of 5 | 20 |
| `round-5/ALL - round 5 Bardic line-ups and new weapons 1 of 2.jpg` | The maker's proposed line-ups, then new weapon sheets 1 of 2 | 15 |
| `round-5/ALL - round 5 Bardic line-ups and new weapons 2 of 2.jpg` | The maker's proposed line-ups, then new weapon sheets 2 of 2 | 14 |
| `round-5/ALL - round 5 Bardic bolder versions.jpg` | Three bolder versions of single weapons | 13 |
| `round-5/ALL - round 5 Bardic close-ups 1 of 2.jpg` | Single weapons at a higher finish 1 of 2 | 21 |
| `round-5/ALL - round 5 Bardic close-ups 2 of 2.jpg` | Single weapons at a higher finish 2 of 2 | 21 |
| `round-5/ALL - round 5 Bardic close-ups of pairs and flails 1 of 2.jpg` | Pairs, flails and other wide weapons at a higher finish 1 of 2 | 11 |
| `round-5/ALL - round 5 Bardic close-ups of pairs and flails 2 of 2.jpg` | Pairs, flails and other wide weapons at a higher finish 2 of 2 | 10 |
| `round-5/ALL - round 5 Bardic close-ups of guns.jpg` | Guns at a higher finish | 16 |
| `round-5/ALL - round 5 Bardic front side and back views.jpg` | Three views of single weapons for the build: the six of line-up 2A and two of line-up 3A | 8 |
| `round-5/ALL - round 5 Bardic single-weapon effects 1 of 7.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 1 of 7 | 23 |
| `round-5/ALL - round 5 Bardic single-weapon effects 2 of 7.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 2 of 7 | 23 |
| `round-5/ALL - round 5 Bardic single-weapon effects 3 of 7.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 3 of 7 | 23 |
| `round-5/ALL - round 5 Bardic single-weapon effects 4 of 7.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 4 of 7 | 23 |
| `round-5/ALL - round 5 Bardic single-weapon effects 5 of 7.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 5 of 7 | 23 |
| `round-5/ALL - round 5 Bardic single-weapon effects 6 of 7.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 6 of 7 | 23 |
| `round-5/ALL - round 5 Bardic single-weapon effects 7 of 7.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 7 of 7 | 17 |
| `round-5/ALL - round 5 Bardic set reveals 1 of 4.jpg` | Effects across the whole set (storyboards first) 1 of 4 | 20 |
| `round-5/ALL - round 5 Bardic set reveals 2 of 4.jpg` | Effects across the whole set (storyboards first) 2 of 4 | 20 |
| `round-5/ALL - round 5 Bardic set reveals 3 of 4.jpg` | Effects across the whole set (storyboards first) 3 of 4 | 20 |
| `round-5/ALL - round 5 Bardic set reveals 4 of 4.jpg` | Effects across the whole set (storyboards first) 4 of 4 | 20 |
| `round-5/ALL - round 5 Trickster line-ups and new weapons.jpg` | The maker's proposed line-ups, then new weapon sheets | 21 |
| `round-5/ALL - round 5 Trickster bolder versions.jpg` | Three bolder versions of single weapons | 14 |
| `round-5/ALL - round 5 Trickster close-ups 1 of 3.jpg` | Single weapons at a higher finish 1 of 3 | 18 |
| `round-5/ALL - round 5 Trickster close-ups 2 of 3.jpg` | Single weapons at a higher finish 2 of 3 | 18 |
| `round-5/ALL - round 5 Trickster close-ups 3 of 3.jpg` | Single weapons at a higher finish 3 of 3 | 18 |
| `round-5/ALL - round 5 Trickster close-ups of pairs and flails.jpg` | Pairs, flails and other wide weapons at a higher finish | 15 |
| `round-5/ALL - round 5 Trickster front side and back views.jpg` | Three views of single weapons for the build: the six of line-up 2A and two of line-up 3A | 8 |
| `round-5/ALL - round 5 Trickster single-weapon effects 1 of 3.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 1 of 3 | 23 |
| `round-5/ALL - round 5 Trickster single-weapon effects 2 of 3.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 2 of 3 | 23 |
| `round-5/ALL - round 5 Trickster single-weapon effects 3 of 3.jpg` | Effects on one weapon (effects-off pictures first, storyboards last) 3 of 3 | 23 |
| `round-5/ALL - round 5 Trickster set reveals 1 of 7.jpg` | Effects across the whole set (storyboards first) 1 of 7 | 24 |
| `round-5/ALL - round 5 Trickster set reveals 2 of 7.jpg` | Effects across the whole set (storyboards first) 2 of 7 | 24 |
| `round-5/ALL - round 5 Trickster set reveals 3 of 7.jpg` | Effects across the whole set (storyboards first) 3 of 7 | 24 |
| `round-5/ALL - round 5 Trickster set reveals 4 of 7.jpg` | Effects across the whole set (storyboards first) 4 of 7 | 24 |
| `round-5/ALL - round 5 Trickster set reveals 5 of 7.jpg` | Effects across the whole set (storyboards first) 5 of 7 | 24 |
| `round-5/ALL - round 5 Trickster set reveals 6 of 7.jpg` | Effects across the whole set (storyboards first) 6 of 7 | 24 |
| `round-5/ALL - round 5 Trickster set reveals 7 of 7.jpg` | Effects across the whole set (storyboards first) 7 of 7 | 18 |

What was checked on the pictures (measured or seen on the files, not a judgement of taste):

- 1,050 pictures were generated and saved in this round and 987 are kept. The others: 4 test pictures from the model comparison; 19 second copies from wave 6, where a save step timed out and the same sheets were made twice (the better of each two was kept); and 40 other takes of the 36 sheets that were retaken for a flaw. A request that failed and returned no picture is not counted.
- The sheets were looked at wave by wave, most of them on contact sheets at reduced size, not one by one at full size. A small flaw (a stray mark, a wrong count of bells or teeth) can have been missed.
- None of the kept sheets was seen to carry a caption, a logo or a watermark. Music symbols appear where the Bardic effect asks for them.
- All 24 line-ups show their six listed weapons, whole, in the listed order, on plain grey. SW33 stacks its last two (the war fans above the claw gauntlets) in one column. On BD131 and BD161 the weapons stand close and overlap a little.
- Weapon sheets with a known flaw: SW57 Heartbreaker versions are squat (a second take was the same); SW58 is soft and looks drawn; SW65 is drawn point-down; SW67 has a faint darker patch at its right edge; SW107 lost the wings and spike of the axe on SW94 and reads like a hand mirror; SW112 Cathedral and BD130 Concert grand read as an object on a stick; SW128 reads as a candle stand; SW133 reads as a flower on a staff; BD72 has three bells where five were asked, a mace that reads like an abacus, and long hard shadows; BD75 War harp is a literal harp with a foot blade; BD78 reads short; BD106 reads as a French horn first; BD129 Grand staff, BD140 and BD95 show strings or frets, close to the guitar look Brandon ruled out; BD147 is very busy with fine curling wires; BD202 is long and thin on a wide sheet; TR89 Five-point cap reads less as an axe; TR93 reads as a two-pronged sword; TR140 reads as a carousel horse on a pole; TR159 is drawn in slight perspective; TR163 Overwound has a curled blade; TR225 has a leaning handle; SW19 shows five items where four were asked; SW30 draws its great sword point-down; BD39 draws one mace in two pieces; TR36 draws the gauntlets' teeth as wind-up teeth; SW76 Ice-skate hand axes, SW134 Bow-knot tonfa, BD87 Scroll-head war club, BD92 Organ-pipe great sword, BD108 Crescendo war fork, BD148 Bellows war fans and TR161 Kite glaive do not read as what they are named; TR185's boomerang repeats the moon sabre's face; TR281 draws the hafts short and its three columns have slightly different greys (TR284 to TR286 show the same mauls at full length); TR282's hafts touch the bottom edge.
- Front, side and back sheets: BD109 and TR146 show three three-quarter turns, not true front, side and back; TR145 invents a second face on its side view; TR147's side view drops the handle; BD112's top view is drawn standing upright; SW100's middle view is a three-quarter view; SW99 has no bowstring; on BD149 the two dots of the clef float free and would need a thin link when built.
- Effect and reveal sheets with a known flaw: SW211's snow-globe panel shows four of the six weapons (SW208 and SW179 show the globe with all six); on SW208 the top of the globe runs out of the picture; SW175 draws the scythe's glass jar in two parts; SW84 and TR130 cover the feet of some weapons; SW49 crops the scythe; TR60 crops the cloths; TRFX35 draws the axe three times; BDFX64 redraws the muzzle; BDFX91's third panel turns the whole bow gold; TR217 gives five of the six weapons a top hat, not all six; TR175's crystal ball swallows two weapons; BD119 is a tangle of hoops; BD167 and BD168 are near twins; BDFX81 has some malformed notes; BDFX85 reads close to plain gold; BDFX100 draws the half note with a filled head; BDFX117 is very quiet; BDFX164 draws the gun larger than its effects-off frame; TRFX66's rings fill its last two panels; TRFX77 hides the foot of the sabre in smoke; TRFX78's bolt is thin; TR267, SW199, BD186, BD188 and TR239 draw the weapons small; TR120, TR127, TR213, TR221, TR223, TR240, TR241, TR243, TR268, BD64, BD70, BD152, BD154, BD189 and SW180 are busy or hard to read; SW26, SW44, SW55, BD69 and BD71 are weak or too quiet to read at a glance.
- Two likenesses to keep out of the film: SW178's castle resembles a well-known theme-park castle, so the film would need its own design; SWFX37's magic circle holds a five-point star that may read as a pentagram.
- The effect pictures keep the weapon, the camera and the studio of their effects-off frame, with the exceptions listed above. The storyboards and decision sheets redraw the weapon in each panel, so small details can differ from panel to panel.
- Many of the designs carry sculpted faces, feathered wings, floating parts, glass or very fine parts. Each of these is harder to build cleanly as a game-ready model than it is to draw, and none has been tested in Blender yet.

## Round 6: a short finishing pass, two more line-ups of six per set

14 pictures made on December 2, 2026, between 7:07 and 7:12 AM MT, straight after round 5 was pushed.

Brandon did not ask for this round in a new message. It continues the round 5 request ("please continue to work until 9:00am tomorrow continuing generating new options and refining"), and it follows from what round 5 ended on: every weapon type in line-up 5A now had three all-out versions, and no line-up yet showed six all-out versions side by side.

Nothing in this round is approved, and no Blender work has started.

What the round holds: 14 sheets (Sweetheart 5, Bardic 4, Trickster 5).

| Code | Line-up | Six weapons, left to right |
|---|---|---|
| SW224 | Sweetheart 6A | Archangel scythe, Seraph's oath long sword, Armillary staff, Winged rose great axe, Triple heart flail, Open heart bow |
| SW225 | Sweetheart 6B | Heart reaper scythe, Constellation long sword, Comet staff, Rose in bloom great axe, Chandelier heart flail, Twin swan bow |
| BD234 | Bardic 6A | Pride of lions hammer, Noon sun staff, Cathedral bell flail, Lion's fanfare hand cannon, Concert marimba great cleaver, Lion harp great bow |
| BD235 | Bardic 6B | Thunder lion hammer, Eclipse staff, Bell of war flail, Double-coil hand cannon, Bass clef scythe, Organ harp great bow |
| TR293 | Trickster 6A | Harvest moon sabre, Royal shears, Showtime great sword, Spring trap great maul, Carousel charger war axe, Jackpot man-catcher |
| TR294 | Trickster 6B | Man in the moon sabre, Comedy and tragedy shears, Neon bolt great sword, King nutcracker great maul, Black and white knights war axe, Triple claw man-catcher |

How 6A and 6B relate to round 5. Each is a proposal of six weapons by the maker, not a decision:

- 6A keeps the weapons of 5A that were already all-out versions and swaps the others for an all-out version of the same weapon. Sweetheart swaps three (the great axe, the flail and the bow, from SW212 to SW214), Bardic swaps two (the great cleaver and the great bow, from BD222 and BD223) and Trickster swaps three (the great maul, the war axe and the man-catcher, from TR281 to TR283).
- 6B uses a different all-out version of every weapon in 6A. Its first three weapons (four in Bardic) are the ones 5B opens with. In Bardic the fifth weapon is a scythe (the Bass clef scythe from BD224) in place of the great cleaver.
- The eight other sheets are effects-off pictures, the starting frame for effects, of the eight weapons that are new in 6A: SWFX84 (Winged rose great axe), SWFX85 (Triple heart flail), SWFX86 (Open heart bow), BDFX166 (Concert marimba great cleaver), BDFX167 (Lion harp great bow), TRFX80 (Spring trap great maul), TRFX81 (Carousel charger war axe) and TRFX82 (Jackpot man-catcher).

Files. `round-6/` holds the labelled sheets, `round-6/clean/` the same pictures without the label band, `round-6/looks.json` the codes and weapon names, and `round-6/prompts.json` the prompt and references of each sheet.

| Overview page | What it shows | Sheets |
|---|---|---|
| `round-6/ALL - round 6 line-ups 6A and 6B.jpg` | The six line-ups 6A and 6B | 6 |
| `round-6/ALL - round 6 effects-off pictures.jpg` | Effects-off pictures of the weapons that are new in 6A | 8 |

Planned and not made. The next batch was written and never generated: 21 sheets that would put round 5's shortlisted effects and set reveals on line-up 6A. Their prompts are kept in `round-6/planned.json`, so the batch can be made as written if Brandon wants it:

- Sweetheart: SWFX87 to SWFX89 (an effect on each of the three new weapons) and SW226 to SW229 (the heart drawn in light, the rose-window floor, the bloom and the heart, and the snow globe, on line-up 6A).
- Bardic: BDFX168 and BDFX169 (a note effect on each of the two new weapons) and BD236 to BD239 (the music box, the great staff, the scale, and call and response, on line-up 6A).
- Trickster: TRFX83 to TRFX85 (reveal A, reveal B and a new jackpot effect on the three new weapons) and TR295 to TR299 (reveal A, reveal B, both at once, six jack-in-the-boxes with reveal A, and the hoops of fire, on line-up 6A).

How the run ended. The last picture was saved at 7:11 AM MT. The run then stopped, and work resumed at about 12:55 PM MT. Why it stopped is not known. The run was asked to go on until 9:00 AM, so about an hour and three quarters of the requested time was not used, and no wrap-up was sent at 9:00 AM.

What was checked on the pictures (measured or seen on the files, not a judgement of taste):

- 15 pictures were generated and saved in this round and 14 are kept. The first take of BD234 was set aside: it drew glowing music notes beside the bell flail, although line-ups are effects off, and plainer versions of the weapons than the all-out ones asked for. The second take is the one kept.
- With round 5, the overnight run generated and saved 1,065 pictures, of which 1,001 are kept (Sweetheart 285, Bardic 368, Trickster 348).
- All six line-ups show their six listed weapons, whole, in the listed order, on plain grey, with effects off.
- Known flaws: on SW224 the long sword is drawn smaller than the weapons beside it and the scythe's wing comes close to the left edge; on SW225 the Twin swan bow reads as one swan; BD235 and TR293 are crowded, with weapons standing close together, and on TR293 the moon sabre comes close to the left edge; TR294 has a flatter finish than TR293.
- The Sweetheart and Bardic bows each have one arrow drawn beside them. Whether an arrow ships with a bow is not decided. Trickster has no bow.
- The sheets were looked at at reduced size, not at full size. A small flaw can have been missed.

## December 2, 1:04 PM MT: Brandon's first reply to the overnight run

What Brandon said (December 2, 1:04 PM MT), in full:

> "SWFX41 looks great.
>
> I can't see anything else that you outputting can you put together an artifact for me to kinda scroll through and look at all the different options you spent all night building? Would love to see!"

How that was read. These are readings, not Brandon's words, and he can correct any of them:

- SWFX41 (round 5, "Sweetheart effect, Seraph scythe halo descent": a halo of light coming down over the Seraph scythe) is recorded as a sheet he likes. It is not read as the choice of Sweetheart's effect, of the scythe, or of anything else. The same idea appears on the first halo sheet (SWFX26), rising instead of descending (SWFX51), on the halberd (SWFX57) and across the whole set (SW70).
- The sheets attached in the chat did not reach him in a form he could look through. A scrollable gallery of all 1,001 kept pictures of rounds 5 and 6 was built for him and published in the project chat on December 2 at about 2:10 PM MT. It opens on a start page (how to use it, SWFX41 and the sheets closest to it, the newest line-ups, and a shortlist of 24 sheets per set). Each set has its own view, grouped by kind, and the 14 decisions that are still open have a view of their own. He can star pictures and copy their codes back into the chat. Its source is in `tools/gallery/`.
- Every decision listed under round 5 is still open.

Notes made while the gallery was built:

- Wording corrected. Five captions said Brandon had approved Trickster's reveals A and B. He said he likes them (December 2, 2:29 AM MT); he has not approved them. The captions of TR232 and TR233 now read "loud (the look you liked)", and those of TR234, TR276 and the planned TR298 now read "the reveal you liked". The pictures are unchanged.
- Six sheets are filed differently in the gallery than on the round 5 overview pages. SWFX49, SWFX59, SWFX66, SWFX71, SWFX72 and SWFX79 each show one weapon, but they sit on the "Sweetheart set reveals" overview pages, because their descriptions use the word "six" (each weapon has six wings). The gallery files them under single-weapon effects, which is where they belong. The overview pages were not remade.
- The shortlist of 24 sheets per set, the line-ups and the wording of the 14 decisions in the gallery are the assistant's judging. None of them is a choice by Brandon.

## Round 7: an overnight run on three new packs, Pearl Tide, Faewing and Alchemist

981 pictures made overnight on December 2 and 3, 2026, between 11:56 PM and 5:41 AM MT, for Brandon to choose from in the morning.

What Brandon said (December 2, 11:49 PM MT), in full:

> "This honestly looks great! Already know what I wanna do with these three weapon packs, but I've actually decided that I want to turn this into two separate projects, one with three girly packs, one of those packs will be sweetheart, and then the other with the trickster and the Bardrick, and then a third. For the three that we already have generated many images for, let's leave those alone for now. I'll tell you the exact pics tomorrow. Tonight what I want you to do is do something similar. Pick three new designs, two girly ones, and one other one, to go with the Bardrick and trickster, and do what you did last night, just continually generate images and approve on them that way when I wake up tomorrow I have a bunch of different options. Plan to stop tomorrow about 9 AM. The last thing you should output is this document that you just shared with me, with the three new weapon pack designs in there for me to review. You may work from start to finish
>
> For your very 1st round, if you could, cause I'm a stay awake for a few more minutes, output like 10 different options: if you do not hear from me after 10 minutes of sending it, you may go ahead and pick the 3 that you like the best. Maybe give me six girly options and for non-girly? Just make sure for the options that they're not super repetitive with one another, that they're visually distinct and have their own unique flavor"

How that was read. These are readings, not Brandon's words, and he can correct any of them:

- The work is now two projects. One holds three girly packs: Sweetheart and two new ones. The other holds Bardic (his "Bardrick"), Trickster and one new pack. What the two projects are called, and whether the second gets a repo of its own, is not decided. Until he says, everything stays in this repo.
- "The three that we already have generated many images for" are Sweetheart, Bardic and Trickster. None of their pictures was touched in this round. He said he will name the exact pictures himself.
- "10 different options" with "six girly options and for non-girly" is read as six girly looks and four others. The ten first looks were sent at 11:59 PM. Girly: Faewing (FW1), Pearl Tide (PT1), Nocturne (NC1), Porcelain (PC1), Snow Queen (SN1) and Queen Bee (QB1). Others: Alchemist (AL1), Atelier (AT1), Forgemaster (FG1) and Corsair (CS1).
- No reply came in the ten minutes he gave, so at 12:12 AM the maker picked three, as he had allowed ("you may go ahead and pick the 3 that you like the best"): Pearl Tide and Faewing for the girly project, and Alchemist to go with Bardic and Trickster. The runner-ups were Nocturne and Corsair. These three are the maker's picks, not Brandon's, and he can swap any of them for another first look.
- Faewing was look C in round 1 and look V in round 2, and Brandon said in round 1 that he liked it. Round 7's Faewing sheets (FW) are all new pictures.
- "Approve on them" is read as "improve on them": each wave was looked at, and the next wave built on what had worked.
- "This document that you just shared with me" is read as the gallery page he had just been sent (its source is in `tools/gallery/`). The three new packs were added to it.
- "Plan to stop tomorrow about 9 AM" is read as 9:00 AM Mountain Time on December 3.
- The rules from his earlier messages were carried over to the new packs: no shields, whips, umbrellas, cards, flute, tambourine or guitar axe, and no guns, because he said one gun is enough and that it is on the Bardic set. He gave those rules for the first three sets, so applying them to the new packs is a reading.
- Nothing in this round is approved, and no Blender work has started.

Where to start. Each pack has a shortlist of 24 sheets that the maker judged the most useful of the night. The lists are in `round-7/shortlist.json` and on the start page of the gallery. The judging is the maker's, not Brandon's, and no sheet on these lists is a choice made for him.

What the round holds: 981 sheets (Pearl Tide 320, Faewing 325, Alchemist 329, and one first look for each of the seven looks that were not taken further):

| Kind | What it is | Pearl Tide | Faewing | Alchemist |
|---|---|---|---|---|
| First looks | Six weapons in one look; the sheet the pack started from | 1 | 1 | 1 |
| Line-ups | Six weapons put forward as one set, effects off, on plain grey | 21 | 20 | 21 |
| Four to choose from | Four candidates for one place in the six, side by side | 6 | 6 | 6 |
| New weapons | Four new weapons on a sheet | 18 | 21 | 19 |
| Bolder versions | One weapon redrawn as three versions on a sheet | 32 | 31 | 32 |
| Close-ups | One weapon, or one pair, alone at a higher finish | 73 | 74 | 74 |
| Front, side and back | Three views of one weapon, for modelling | 23 | 23 | 25 |
| Effects-off frames | One weapon in the dark studio with effects off, the starting frame for effects | 21 | 21 | 21 |
| Single-weapon effects | One effect added to an effects-off frame | 45 | 49 | 48 |
| Storyboards and decision sheets | Four panels: four moments of one shot, or four options side by side | 29 | 30 | 30 |
| Set reveals | The whole set on the stage with an effect on | 51 | 49 | 52 |

- First looks: ten sheets. PT1, FW1 and AL1 are in the table; the other seven are NC1, PC1, SN1, QB1, CS1, AT1 and FG1.
- New weapons: 58 sheets of four, 232 new weapons in all (Pearl Tide 72, Faewing 84, Alchemist 76). Three of them are crossbows, one per pack (see the checks below); none is a gun.
- Bolder versions: 95 sheets of three, 285 versions in all.
- Line-ups: eleven named line-ups per pack, 2A, 2B, 3A, 3B, 4A, 4B, 5A, 5B, 6A, 6B and 6C. Each is a proposal of six weapons by the maker. The number of weapons per pack is Brandon's to decide; six is only what the earlier rounds assumed.
- The other line-up sheets: the three made from each first look in wave 2; earlier passes of a named line-up; line-up 6A in three other colour schemes per pack (PT221 to PT223, FW223 to FW225, AL224 to AL226); Pearl Tide 6A with the Empress trident in place of the High-tide glaive (PT220, and PT233 as its second pass); and the three Alchemist line-ups with plain metal (AL238 to AL240).
- Four to choose from: six sheets per pack (PT227 to PT232, FW229 to FW234, AL232 to AL237), one for each place in the six.
- Effects and set reveals are pictures of an idea. None has been built in Blender, so how each looks in motion is not known.

The twelve waves, in the order they were made. A wave is one batch of sheets made together, looked at, and then used to decide the next batch:

| Wave | Saved (MT) | Sheets | What it added |
|---|---|---|---|
| 1 | 11:56 to 11:57 PM, December 2 | 10 | Ten first looks: six girly and four others |
| 2 | 12:15 to 12:17 AM | 42 | For each pack: three line-ups made from its first look (pushed one step, pushed all out, and six new weapons), five sheets of new weapons, and three bolder versions of each first-look weapon |
| 3 | 12:42 to 12:47 AM | 77 | Line-ups 2A and 2B; the first close-ups; new weapons; bolder versions; the first set reveals; the first effects-off frames |
| 4 | 1:04 to 1:23 AM | 138 | Line-ups 3A and 3B; new weapons; bolder versions; close-ups; the first front, side and back views; the first single-weapon effects; the first storyboards; set reveals |
| 5 | 1:37 to 1:49 AM | 122 | Line-ups 4A and 4B; close-ups; front, side and back views; effects; the first sheets of four effects side by side; set reveals |
| 6 | 1:52 to 2:05 AM | 101 | All-out versions; new weapons; close-ups; front, side and back views; effects and storyboards; set reveals |
| 7 | 2:11 to 3:07 AM | 124 | Line-ups 5A and 5B; new weapons; bolder versions; close-ups; front, side and back views; effects and storyboards; set reveals |
| 8 | 3:10 to 3:30 AM | 126 | Close-ups; bolder versions; new weapons; front, side and back views; effects and storyboards; set reveals |
| 9 | 3:37 to 4:21 AM | 138 | Line-ups 6A and 6B, with a second pass of 6A for Pearl Tide and Faewing; bolder versions; close-ups; front, side and back views; effects and storyboards; set reveals; one four-finalists sheet per pack |
| 10 | 4:25 to 4:31 AM | 48 | Effects-off frames, effects and four-effects sheets for three more weapons per pack; set reveals |
| 11 | 5:22 to 5:24 AM | 43 | Line-up 6C; Pearl Tide 6A with the trident; nine colour options; eighteen four-to-choose-from sheets; nine front, side and back views; second passes AL227, AL228 and FWFX88 |
| 12 | 5:32 to 5:41 AM | 12 | PT233; the Alchemist line-ups with plain metal (AL238 to AL240) and the reveal AL242 made from one of them; reveals behind line-up 6C (PT234, FW235, AL241); close-ups PT235, PT236, FW236 and FW237 |

Waves 7 and 9 each span a stop, of 46 and 31 minutes with no picture saved; see "How the run ended" below.

The line-ups, as proposed by the maker. Each sheet shows the six weapons left to right in this order:

| Code | Line-up | Weapons, left to right |
|---|---|---|
| PT182 | Pearl Tide 6A | Empress siren scythe, Empress tide-glass sword, Empress jelly staff, High-tide glaive, Great brain-coral maul, Empress nautilus flail |
| PT181 | Pearl Tide 6B | Whale-tail great axe, Coral-throne trident, Empress urchin morning star, Empress scallop arbalest, Manta-ray glaive, Lobster-claw war pincer |
| PT219 | Pearl Tide 6C | Narwhal-tusk lance, Orca great sword, Seahorse empress staff, Great clam axe, Sun-star great mace, Coral great bow |
| PT122 | Pearl Tide 5A | Empress siren scythe, Tide-glass great sword, Great reef staff, Emperor angelfish axe, Empress trident, Nautilus flail |
| PT123 | Pearl Tide 5B | Tidal-moon glaive, Orca great sword, Seahorse empress staff, Breaker halberd, Hermit-crab war hammer, Giant-squid partisan |
| PT97 | Pearl Tide 4A | Siren-tail great scythe, Tide-glass great sword, Coral-tree staff, Angelfish great axe, Waterspout great lance, Nautilus flail |
| PT98 | Pearl Tide 4B | Queen's trident, Great sawfish sword, Tidecrest sea-dragon scythe, Seahorse king staff, Empress conch maul, Shark-jaw great axe |
| PT56 | Pearl Tide 3A | Queen's trident, Great sawfish sword, Tidecrest sea-dragon scythe, Kraken staff, Maelstrom great hammer, Moon-jelly flail |
| PT57 | Pearl Tide 3B | Betta-fin great sword, Oyster great scythe, Empress sceptre mace, Sea-turtle great hammer, Seahorse king staff, Lionfish morning star |
| PT16 | Pearl Tide 2A | Queen's trident, Sawfish great sword, Sea-dragon great scythe, Seahorse king staff, Queen conch maul, Pearl-cage flail |
| PT17 | Pearl Tide 2B | Great wave sabre, Queen's sceptre mace, Sailfish glaive, Abalone great cleaver, Pearl moon staff, Fan-tail great axe |
| FW186 | Faewing 6A | Great luna scythe, Great pea-pod sword, Great passion-flower staff, Great grasshopper halberd, Great toadstool hammer, Empress bluebell flail |
| FW185 | Faewing 6B | Dragonfly glaive, Ginkgo-leaf great axe, Great hedgehog morning star, Great columbine war pick, Great honeysuckle trident, Firefly lantern staff |
| FW222 | Faewing 6C | Foxglove war spear, Flytrap war pincer, Frog-prince great mace, Daffodil-bunch war hammer, Maple-seed twinblade, Spider-silk great bow |
| FW126 | Faewing 5A | Luna empress scythe, Great pea-pod sword, Great willow staff, Great water-lily axe, Toadstool great hammer, Queen bluebell flail |
| FW127 | Faewing 5B | Grasshopper great halberd, Autumn-leaf great sword, Passion-flower staff, Lotus-crown axe, Pitcher-plant maul, Bulrush great mace |
| FW103 | Faewing 4A | Snowdrop great scythe, Pea-pod great sword, Willow staff, Water-lily great axe, Hydrangea great mace, Winter-cherry lantern flail |
| FW104 | Faewing 4B | Luna empress scythe, Fern-frond great sword, Moonflower staff, Atlas-moth great axe, Toadstool great hammer, Queen bluebell flail |
| FW86 | Faewing 3A | Orchid mantis scythe, Great bramble sword, Great dandelion-clock staff, Twin-beetle great axe, Great bluebell flail, Antler halberd |
| FW62 | Faewing 3B | Luna queen scythe, Leaf great sword, Moonflower staff, Rhinoceros-beetle war hammer, Atlas-moth great axe, Fairy-ring great ring blade |
| FW16 | Faewing 2A | Mantis great scythe, Leaf great sword, Dandelion staff, Stag-beetle great axe, Great bluebell flail, Spider-silk great bow |
| FW17 | Faewing 2B | Luna queen scythe, Bramble great sword, Full-bloom staff, Pine-cone mace, Maple-seed twinblade, Swallowtail glaive |
| AL186 | Alchemist 6A | Great scorpion scythe, Great hot-glass sword, Great geode staff, King-cobra great axe, Cabinet hammer, Great spiked flask flail |
| AL187 | Alchemist 6B | Great glass-serpent scythe, Meteoric-iron great sword, Burning-glass staff, Great candelabra trident, Great bell-jar mace, Great still-coil spear |
| AL223 | Alchemist 6C | Great amber axe, Fool's-gold and emerald hammer, Sulphur-crystal morning star, Ouroboros ring blade, Salamander flamberge, Great candle-flame glaive |
| AL124 | Alchemist 5A | Great pour axe, Great hot-glass sword, Great geode staff, Apothecary-chest war hammer, Grand flask flail, Scorpion-sting war scythe |
| AL125 | Alchemist 5B | Cobra-hood great axe, Great shard sword, Crystal-cluster staff, Cauldron maul, Brazier great mace, Candle-flame glaive |
| AL101 | Alchemist 4A | Crucible-pour great axe, Hot-glass great sword, Geode staff, Apothecary-chest war hammer, Poison-apple flail, Mandrake war club |
| AL102 | Alchemist 4B | Serpent retort scythe, Salamander flamberge, Great ouroboros staff, Bismuth great axe, Lead-to-gold maul, Caduceus trident |
| AL58 | Alchemist 3A | Serpent retort scythe, Crystal-grown great sword, Philosopher's-tree staff, Lead-to-gold maul, Great flask flail, Bearded vial axe |
| AL59 | Alchemist 3B | Quicksilver great scythe, Great work great sword, Serpent-crowned staff, Skull-flask great mace, Star-regulus morning star, Bottle-glass great cleaver |
| AL16 | Alchemist 2A | Retort great scythe, Transmutation great sword, Glass-blower's staff, Mortar maul, Great flask flail, Vial-rack great axe |
| AL37 | Alchemist 2B | Reservoir great sword, Serpent-crowned staff, Caduceus spear, Great still hammer, Censer flail, Sun-and-moon great axe |

The sheets made for a decision. The Decisions view of the gallery shows the same lists with their pictures:

| Set | Question | Sheets |
|---|---|---|
| All three new packs | Keep or swap the three new packs | The three picked: PT1, FW1, AL1; Girly first looks not picked: NC1, PC1, SN1, QB1; Other first looks not picked: CS1, AT1, FG1 |
| Pearl Tide | Which six | Line-ups 6A, 6B, 6C, 5A, 5B, 4A, 4B, 3A, 3B, 2A, 2B: PT182, PT181, PT219, PT122, PT123, PT97, PT98, PT56, PT57, PT16, PT17; Line-up 6A with the Empress trident in place of the High-tide glaive: PT233; Four to choose from, one sheet for each place in the six: PT227, PT228, PT229, PT230, PT231, PT232; Line-up 6A in three other colour schemes: lagoon, abyss and sunset reef: PT221, PT222, PT223; Three versions of each of the newest weapons: PT154, PT155, PT156, PT157, PT158, PT183, PT184, PT185 |
| Pearl Tide | The effect on a single weapon | Four effects per sheet: PTFX84, PTFX81, PTFX78, PTFX72, PTFX69, PTFX66; Single effects the maker rates highest: PTFX64, PTFX65, PTFX67, PTFX70, PTFX79, PTFX83 |
| Pearl Tide | The set reveal | Finalists, then each one full size: PT213, PT204, PT205, PT207, PT208; More candidates: PT206, PT209, PT212, PT216, PT217, PT218, PT234 |
| Faewing | Which six | Line-ups 6A, 6B, 6C, 5A, 5B, 4A, 4B, 3A, 3B, 2A, 2B: FW186, FW185, FW222, FW126, FW127, FW103, FW104, FW86, FW62, FW16, FW17; Four to choose from, one sheet for each place in the six: FW229, FW230, FW231, FW232, FW233, FW234; Line-up 6A in three other colour schemes: autumn court, night court and midsummer court: FW223, FW224, FW225; Three versions of each of the newest weapons: FW157, FW158, FW159, FW161, FW187, FW188, FW189, FW190 |
| Faewing | The effect on a single weapon | Four effects per sheet: FWFX87, FWFX84, FWFX81, FWFX75, FWFX72, FWFX69; Single effects the maker rates highest: FWFX70, FWFX71, FWFX73, FWFX83, FWFX85, FWFX88 |
| Faewing | The set reveal | Finalists, then each one full size: FW216, FW208, FW209, FW210, FW211; More candidates: FW213, FW215, FW218, FW220, FW221, FW235 |
| Alchemist | Which six | Line-ups 6A, 6B, 6C, 5A, 5B, 4A, 4B, 3A, 3B, 2A, 2B: AL186, AL187, AL223, AL124, AL125, AL101, AL102, AL58, AL59, AL16, AL37; Line-ups 6A, 6B and 6C with plain metal, without the small engraved marks: AL238, AL239, AL240; Four to choose from, one sheet for each place in the six: AL232, AL233, AL234, AL235, AL236, AL237; Line-up 6A in three other colour schemes: gold-maker, poisoner and quicksilver: AL224, AL225, AL226; Three versions of each of the newest weapons: AL155, AL156, AL157, AL158, AL159, AL188, AL189, AL190 |
| Alchemist | The effect on a single weapon | Four effects per sheet: ALFX87, ALFX84, ALFX81, ALFX75, ALFX72, ALFX69; Single effects the maker rates highest: ALFX67, ALFX70, ALFX73, ALFX74, ALFX79, ALFX80, ALFX85 |
| Alchemist | The set reveal | Finalists, then each one full size: AL217, AL209, AL210, AL211, AL212; More candidates: AL219, AL242, AL220, AL213, AL215, AL241 |
| All three new packs | Whether a crossbow counts as a gun | Pearl Tide: the line-up, the sheet it comes from, three versions, close-ups and effects: PT181, PT124, PT156, PT200, PT159, PTFX75, PTFX82, PTFX83, PTFX84; Faewing: the sheet it comes from, then the close-up: FW156, FW204; Alchemist: the sheet it comes from: AL24 |

Pictures and files:

- 760 sheets are 2752 by 1536 pixels, 203 are 1536 by 2752 (tall close-ups) and 18 are 1792 by 2400 (close-ups of pairs and other wide weapons).
- `round-7/clean/` holds all 981 as JPEG files (quality 92, full colour detail) with no band. The file name starts with the code. The lossless PNG originals stay in the working folder of the chat that made the round and are not in this repo.
- No labelled copies and no "ALL" overview pages were made in this round; the gallery replaces them. `python3 tools/refs/label_round.py 7 --sheets-only` makes the labelled copies from `round-7/looks.json` if they are wanted; it was tried on twelve sheets of this round, not on all 981. The page of the ten first looks was shared in the chat only.
- `round-7/looks.json` holds the code, the name and the weapons or caption of every sheet. `round-7/prompts.json` holds the prompt, the reference pictures and the wave of every sheet. `round-7/JUDGING.md` is the maker's judging log. `round-7/shortlist.json` holds the 24 per pack.
- All 981 sheets were made with the same picture model, `nano_banana_pro`.

How the run ended. No picture was saved between 2:12 and 2:58 AM or between 3:46 and 4:18 AM: the run had stopped and was started again each time. The last picture was saved at 5:41 AM. Generation ended there, before the 9:00 AM Brandon gave, because the disk of the working folder was nearly full (1.3 GB free of 20 GB). The time after that went to packaging the round and adding it to the gallery.

What was done to the files of the earlier packs. Brandon asked for Sweetheart, Bardic and Trickster to be left alone for now. No picture of those packs was made, remade, judged again, renamed or taken out, and nothing about them changed in this repo or in the gallery. Measured on December 3 at 8:10 AM: between the last commit before his message (`6d32402`, December 2, 2:12 PM) and the end of the round no file in `round-3/` to `round-6/` changed; the 2,002 picture files of those packs in the gallery were last written before his message; and the 1,001 entries of those packs in the gallery's data, their order, the three shortlists and the 14 earlier decisions are the same as in the gallery of December 2 (each decision gained a group label, nothing else).

Two things were done to copies in the working folder all the same. Both were done to free disk space, and neither was asked for:

- Between 12:55 and 1:44 AM the 1,005 lossless originals of rounds 5 and 6 (the 1,001 sheets and four model-test pictures) were stored again as lossless WebP, and the PNG files were deleted. That freed about 1.17 GB. The script deleted a PNG only after its WebP had been read back and compared with it pixel for pixel, and its log shows no mismatch. So the pixels are the same, but the original PNG files are gone, and so is the text label that some of them carried (`Made with Google AI`, as IPTC and XMP text). Of the 78 round-5 PNG files that were not converted, 36 carry that label; how many of the 1,005 carried it is not known. A PNG with the same pixels can be written back from each WebP. Checked again at 8:11 AM: all 1,005 WebP files open and decode in full; the 987 sheets of round 5 have the sizes written down for them above on December 2 (785 at 2752 by 1536, 139 at 1536 by 2752, 63 at 1792 by 2400) and the 14 of round 6 are 2752 by 1536; and each of the 1,001 is the same picture as its copy in the gallery (reduced to 192 by 107 pixels, the mean difference is 0.3 to 1.4 on a scale of 255).
- A folder of JPEG copies of the round-5 sheets that had been shared in the chat (881 MB by a note made earlier that night) is no longer in the working folder. The listing of the folder above it last changed at 3:33 AM, so it was most likely deleted then. Sheets with the same names are in `round-5/clean/` in this repo; the two sets of files were not compared before the copies went.

What was checked on the pictures (measured or seen on the files, not a judgement of taste):

- 981 pictures were generated and saved in this round, and all 981 are kept. 17 of them came from a second request, after the first returned an error and no picture: AL65, AL66, AL131, ALFX34, FW3, FW6, FW190, FW192, FW200, PT114, PT187, PTFX13, PTFX14, PTFX15, PTFX17, PTFX18, PTFX19. The text of those errors was not kept.
- The sheets were looked at wave by wave on contact sheets at reduced size, not one by one at full size. A small flaw can have been missed.
- By name, none of the 1,021 weapons listed on the first looks, line-ups, new-weapon sheets, version sheets and four-to-choose-from sheets is a gun, a shield, a whip, an umbrella, a card, a flute, a tambourine or a guitar axe. That was checked on the weapon names, not on every picture.
- Crossbows. A crossbow is not a gun, but it is a ranged weapon with a stock and a trigger, and each new pack has one among its sheets: twelve sheets in all (AL24, FW156, FW204, PT124, PT156, PT159, PT181, PT200, PTFX75, PTFX82, PTFX83, PTFX84). Only PT181 is a line-up (Pearl Tide 6B, the Empress scallop arbalest). Whether they stay is Brandon's call.
- Great bows. Pearl Tide line-up 6C (PT219) holds the Coral great bow. Faewing line-ups 2A (FW16) and 6C (FW222) hold the Spider-silk great bow. A bow is not a gun; whether an arrow ships with a bow is an open question from the earlier rounds.
- Alchemist marks. The small engraved signs on the metal were asked for in the pack's style text. AL186 and AL223 carry them, and AL187 also carries a six-point star and rune-like signs. AL238, AL239 and AL240 show the same three line-ups with plain metal, and the reveal AL242 was made from AL239.
- Many of the designs carry sculpted creatures, wings, glass, floating parts or very fine parts. Each of these is harder to build cleanly as a game-ready model than it is to draw, and none has been tested in Blender yet.

The 85 sheets with a known flaw, as the maker noted them. The gallery shows the same note on each of these sheets:

| Sheet | Kind | Known flaw |
|---|---|---|
| PT4 | Line-up | Looks drawn rather than rendered (PT18 shows the same six as finished renders). |
| PT5 | New weapons | The Hammerhead maul reads as a shark on a stick. |
| PT10 | Bolder versions | The hafts run off the bottom edge. |
| PT11 | Bolder versions | The hafts run off the bottom edge. |
| PT13 | Bolder versions | The hafts run off the bottom edge. |
| PT69 | Bolder versions | Cuts the shafts off (PT82 is the second pass). |
| PT71 | Bolder versions | Shows the heads only (PT83 is the second pass). |
| PT74 | Set reveal | The sea creatures read as dragons. |
| PT105 | Close-up | Reads as dragons. |
| PT129 | Bolder versions | The background is split into bands. |
| PT130 | Bolder versions | The Three-crescent glaive is built from moons, and moons are a Trickster motif. |
| PT139 | Close-up | Plain beside the other close-ups. |
| PT153 | New weapons | The Sand-dollar ring blades are plain. |
| PT182 | Line-up | The High-tide glaive is built on a crescent moon, and moons also appear in Trickster and among the Sweetheart options. |
| PT183 | Bolder versions | The Twin-fluke great axe reads like butterfly wings. |
| PT220 | Line-up | The whole row was redrawn instead of kept: the sword is single-edged, the maul stands head-down, and the scythe and the trident are plainer than in PT182 (PT233 is the second pass). |
| PT228 | Four to choose from | The background is split into bands. |
| PT229 | Four to choose from | The background is split into bands. |
| PTFX20 | Storyboard or decision sheet | The sabre changes size and angle between panels, and panel 3 puts a full moon behind it. |
| FW3 | Line-up | Looks drawn rather than rendered (FW18 shows the same six as finished renders). |
| FW5 | New weapons | Looks drawn rather than rendered (FW19 shows the same four as finished renders). |
| FW6 | New weapons | Looks drawn rather than rendered (FW20 shows the same four as finished renders). |
| FW9 | New weapons | Looks drawn rather than rendered (FW21 shows the same four as finished renders). |
| FW10 | Bolder versions | The background is split into three bands. |
| FW14 | Bolder versions | The hafts run off the bottom edge. |
| FW61 | Line-up | Came out flat and drawn (FW86 is the second pass). |
| FW64 | Set reveal | The wings of light read as solid moth and butterfly wings. |
| FW89 | Close-up | Drawn with two shafts (FW112 is the second pass). |
| FW97 | Close-up | The guard is a butterfly, and butterflies are a Sweetheart motif. |
| FW133 | Bolder versions | Small butterflies sit on the staffs, and butterflies are a Sweetheart motif. |
| FW147 | Set reveal | A full moon fills the frame (moons are a Trickster motif) and the moths read as butterflies. |
| FW153 | Storyboard or decision sheet | The weapons are small and dark in every frame. |
| FW160 | Bolder versions | Cluttered, with extra objects around the clubs (FW190 is the second pass). |
| FW161 | Bolder versions | The Great daffodil hammer carries a small butterfly. |
| FW188 | Bolder versions | Small butterflies sit on the axes, and butterflies are a Sweetheart motif. |
| FW189 | Bolder versions | The maces carry moth-like wings. |
| FW190 | Bolder versions | Small butterflies sit on the clubs, and butterflies are a Sweetheart motif. |
| FW204 | Close-up | Drawn small. |
| FW222 | Line-up | The bow's arrow lies level and points at the twinblade. |
| FW229 | Four to choose from | The Snowdrop great scythe carries its blade at the foot. |
| FW231 | Four to choose from | The fireflies are drawn lit. |
| FW237 | Close-up | Adds sprigs of foxglove, thistle, fern and bluebell that the bow in line-up 6C does not carry. |
| FWFX20 | Single-weapon effect | The briars curl into heart shapes and carry roses, both Sweetheart motifs. |
| FWFX69 | Storyboard or decision sheet | Printed captions appear inside the panels. |
| FWFX72 | Storyboard or decision sheet | A stray mushroom sits at a panel edge. |
| FWFX75 | Storyboard or decision sheet | Panel 3 is a leaf swirl, close to Sweetheart's petal swirl. |
| FWFX82 | Single-weapon effect | The light trails end in arrowheads, so it reads like a diagram (FWFX88 is the second pass with soft round ends). |
| FWFX86 | Single-weapon effect | A ribbon of scent, and Sweetheart already has a ribbon effect. |
| AL2 | Line-up | Gauges on the hammer and the sword, and lettering on the glaive's blade. |
| AL4 | Line-up | The Balance-scale flail reads as a pair of scales on a stick. |
| AL6 | New weapons | The background is split into bands, and the trident carries two gauges. |
| AL15 | Bolder versions | The hafts run off the bottom edge. |
| AL17 | Line-up | A gauge and handwheels crept in (AL37 is the second pass without them). |
| AL26 | New weapons | Came out in boxed panels (AL38 is the second pass). |
| AL31 | Bolder versions | Shows the heads only (AL39 is the second pass). |
| AL70 | Bolder versions | Came out tangled and cut off (AL83 is the second pass). |
| AL94 | Close-up | The ring carries rune-like lettering. |
| AL110 | Close-up | Small symbols are etched on the blade. |
| AL117 | Set reveal | Reads as a symbol circle. |
| AL139 | Close-up | A small symbol sits on the collar. |
| AL140 | Close-up | A small symbol sits on the collar. |
| AL141 | Close-up | Flames are lit at the guard, so the effects are not fully off, and a pipe elbow at the guard drips. |
| AL142 | Front, side and back | Shows the flail's head three times at nearly the same angle, not a true front, side and back. |
| AL153 | New weapons | The Scale-pan twin flail reads as a pair of scales on a stand. |
| AL177 | Front, side and back | The views show the fire lit, so the effects are not off. |
| AL187 | Line-up | A six-point star is engraved on the bell jar's base, and a row of rune-like signs runs down the scythe's shaft (AL239 shows the same six with plain metal). |
| AL188 | Bolder versions | The flames are drawn lit, so the effects are not off. |
| AL189 | Bolder versions | One highlight is heart-shaped, and a spark is drawn lit. |
| AL191 | Close-up | A small flame is drawn lit. |
| AL206 | Front, side and back | Small marks on the tail segments. |
| AL216 | Set reveal | Dim. |
| AL221 | Set reveal | A full moon hangs in the sky, and moons are a Trickster motif (AL227 is the second pass without it). |
| AL222 | Set reveal | Small rune-like marks on the scythe's shaft and on the bell jar's base (AL242 is the third pass without them). |
| AL223 | Line-up | The candle flame and the salamander's flame are drawn lit. |
| AL228 | Set reveal | Still carries rune-like marks on the scythe's shaft, the spear's grip and the bell jar's base (AL242 is the third pass without them). |
| AL230 | Front, side and back | The shafts run off the bottom edge. |
| AL233 | Four to choose from | The background shifts tone between the weapons. |
| AL234 | Four to choose from | The background shifts tone between the weapons, and the ouroboros staff's ring carries rune-like lettering. |
| AL238 | Line-up | The Cabinet hammer's two rows of small drawers became one wide drawer, the red wax seal on the still above it is gone, and the sword's pommel keeps three small raised triangles. |
| AL239 | Line-up | One small diamond-shaped mark is left on a copper band of the scythe's shaft. |
| AL240 | Line-up | The candle flame and the salamander's flame are drawn lit, as in AL223. |
| ALFX19 | Storyboard or decision sheet | Panel 4 draws a six-point star inside a circle, and the weapon is small in every panel. |
| ALFX26 | Single-weapon effect | The arcs read as lightning. |
| ALFX43 | Single-weapon effect | Draws the hammer head twice. |
| ALFX77 | Effects-off frame | The crack in the blade already glows with the effects off. |

## Round 8: twelve new first looks, and Brandon's picks for the three approved sets

Twelve first-look sheets made on December 3, 2026, between 10:59 and 11:25 AM MT: one sheet per look, six weapons on each, for Brandon to pick three from.
The round also records the pictures Brandon picked for Sweetheart, Bardic and Trickster, with a check of those picks for gaps and overlaps in [`round-8/PICKS.md`](round-8/PICKS.md).
Nothing in this round is approved, no final master has been made, and no Blender work has started.

What Brandon said (December 3, 10:01 AM MT), in full:

> "I actually don't like the coral pearl one, faewing, or the alchemist. We're gonna have to come up with three new options. I'm going to go ahead and go through the ones that I do like of the three approved packs while you're working on generating new ideas."

How that was read. These are readings, not Brandon's words, and he can correct any of them:

- "The coral pearl one" is Pearl Tide. So all three packs of round 7 are turned down: Pearl Tide, Faewing and Alchemist. Those three were the maker's picks in round 7, not his.
- Nothing more is made for those three. Their round 7 pictures stay in `round-7/` and in the gallery as a record of what was tried; none was deleted.
- "Three new options" is read as: show new first looks and let Brandon pick three. This time the maker picks nothing for him and takes no look any further until he has chosen.
- "The three approved packs" are Sweetheart, Bardic and Trickster.

What Brandon said next (December 3, 10:16 AM MT). This wording comes from the maker's notes, written when the message arrived. The part of the chat record that can be read back stops at the 10:01 AM message (looked at again at 11:43 AM MT), so the wording below could not be checked against the original. The Trickster list stops in the middle of a word:

> "We only need six weapons per pack. Some of the packs below have more than six. I still want to generate the ultra high fidelity version and then choose which six I'm going to go with once I've seen the final designs.
>
> Let me know if there's any gaps or redundancies with the options I made below for example I don't wanna pack to have like 80% of the same weapon type. I actually think this is the first pack below here I changed my mind but I do wanna come up with three more this isn't the chat we're actually going to build it. This is just the chat where we're going to find tune. The quality of what we're going to build so we need to generate final masters, but we can hold off on that for just a moment
>
> Sweetheart: 1. Archangle Scythe 2. Armillary Staff 3. Triple Heart Flail 4. Prism Scimitar 5. rose Bouquet Mace 6. Seraph's oath long sword 7. Rose in bloom great axe
>
> Bardic: 1. Eclipse staff 2. Pride of lions hammer 3. Cathedral bell flail 4. Lion's fanfare hand cannon 5. Harp great bow 6. Treble-clef great sword
>
> Trickster: 1. Harvest moon sabre 2. Carousel charger war axe 3. Spring trap great maul 4. Mirror-shard daggers (pair) 5.Strongman's great mallet 6.Masked sabr"

How that was read. These are readings, not Brandon's words, and he can correct any of them:

- The lists hold 7, 6 and 6 picks, 19 in all. Each name was matched to one round 5 close-up; the table is below and the full check is in `round-8/PICKS.md`.
- "Choose which six I'm going to go with once I've seen the final designs": no list was cut. All seven Sweetheart picks stay until he has seen the final designs.
- "I actually think this is the first pack below here I changed my mind but I do wanna come up with three more" is read as: Sweetheart, Bardic and Trickster together are the first pack again, so the split into two projects that he described on December 2 is dropped, and the three new sets come on top of it. This is an assumption. He has not confirmed it.
- "Final masters" is read as the "ultra high fidelity version" of each picked weapon, 19 so far. None has been made. They wait for his word ("we can hold off on that for just a moment").
- "This isn't the chat we're actually going to build it": this chat makes reference pictures only. The build in Blender happens in another chat.
- "6.Masked sabr" is read as the Masked sabre (TR54). Whether the Trickster list went on after it is not known; he was asked.
- "Archangle Scythe" is read as the Archangel scythe (SW184). "Harp great bow" is read as the plain one (BD77); three bolder versions of it exist (BD228, BD229, BD230).

Brandon's picks and the pictures they were matched to (all in `round-5/clean/`):

| Set | No. | Brandon's name | Code | Type |
|---|---|---|---|---|
| Sweetheart | 1 | Archangel scythe | [SW184](round-5/clean/SW184%20-%20Seraph%20scythe%20Archangel%20close-up%20sheet.jpg) | scythe |
| Sweetheart | 2 | Armillary staff | [SW190](round-5/clean/SW190%20-%20Orbit%20staff%20Armillary%20close-up%20sheet.jpg) | staff |
| Sweetheart | 3 | Triple heart flail | [SW218](round-5/clean/SW218%20-%20Heart-cage%20chandelier%20flail%20Triple%20heart%20close-up%20sheet.jpg) | flail |
| Sweetheart | 4 | Prism scimitar | [SW127](round-5/clean/SW127%20-%20Prism%20scimitar%20close-up%20sheet.jpg) | sword (curved) |
| Sweetheart | 5 | Rose bouquet mace | [SW87](round-5/clean/SW87%20-%20Rose%20bouquet%20mace%20close-up%20sheet.jpg) | mace |
| Sweetheart | 6 | Seraph's oath long sword | [SW187](round-5/clean/SW187%20-%20Seraph%20long%20sword%20Seraph%27s%20oath%20close-up%20sheet.jpg) | sword |
| Sweetheart | 7 | Rose in bloom great axe | [SW216](round-5/clean/SW216%20-%20Double%20rose%20great%20axe%20Rose%20in%20bloom%20close-up%20sheet.jpg) | axe |
| Bardic | 1 | Eclipse staff | [BD195](round-5/clean/BD195%20-%20Sun%20chimes%20staff%20Eclipse%20close-up%20sheet.jpg) | staff |
| Bardic | 2 | Pride of lions hammer | [BD191](round-5/clean/BD191%20-%20Lion%20drum%20hammer%20Pride%20of%20lions%20close-up%20sheet.jpg) | hammer |
| Bardic | 3 | Cathedral bell flail | [BD197](round-5/clean/BD197%20-%20Tower%20bell%20flail%20Cathedral%20bell%20close-up%20sheet.jpg) | flail |
| Bardic | 4 | Lion's fanfare hand cannon | [BD201](round-5/clean/BD201%20-%20Lion%27s%20fanfare%20hand%20cannon%20close-up%20sheet.jpg) | gun |
| Bardic | 5 | Harp great bow | [BD77](round-5/clean/BD77%20-%20Harp%20great%20bow%20close-up%20sheet.jpg) | bow |
| Bardic | 6 | Treble-clef great sword | [BD140](round-5/clean/BD140%20-%20Treble-clef%20great%20sword%20close-up%20sheet.jpg) | great sword |
| Trickster | 1 | Harvest moon sabre | [TR251](round-5/clean/TR251%20-%20Laughing%20moon%20sabre%20Harvest%20moon%20close-up%20sheet.jpg) | sword (sabre) |
| Trickster | 2 | Carousel charger war axe | [TR287](round-5/clean/TR287%20-%20Chess-knight%20war%20axe%20Carousel%20charger%20close-up%20sheet.jpg) | axe |
| Trickster | 3 | Spring trap great maul | [TR284](round-5/clean/TR284%20-%20Nutcracker%20jaws%20great%20maul%20Spring%20trap%20close-up%20sheet.jpg) | hammer |
| Trickster | 4 | Mirror-shard daggers (pair) | [TR157](round-5/clean/TR157%20-%20Mirror-shard%20daggers%20close-up%20sheet.jpg) | dagger pair |
| Trickster | 5 | Strongman's great mallet | [TR94](round-5/clean/TR94%20-%20Strongman%27s%20great%20mallet%20close-up%20sheet.jpg) | hammer |
| Trickster | 6 | Masked sabre | [TR54](round-5/clean/TR54%20-%20Masked%20sabre%20close-up%20sheet.jpg) | sword (sabre) |

What the check found, in short (the full check, with the pieces already drawn that would fill each gap, is in `round-8/PICKS.md`; the three side-by-side sheets are in `round-8/picks/`):

- No set is near 80% of one weapon type. The most one type holds in a set is two weapons.
- Trickster is the most lopsided: two sabres and two big hammers, four of six from two types, and a grinning face or mask on five of the six.
- Bardic is the best balanced: six different types.
- Sweetheart has seven for six places, with two swords, and a mace and a flail that are both blunt.
- No set has a spear or other polearm. Only Bardic has ranged weapons.
- No new picture was generated for the check.

Messages from another of Brandon's chats. At 10:35 and 10:59 AM two messages arrived from the chat named "Brandon's 3d Asset Manager". The first said Brandon had told that chat it would be speaking for him here. Brandon has not said so in this chat. Until he does, those messages are treated as notes between chats and not as his instructions, and where they differ from his own words, his words are followed.

- Taken from the first message: the split of seven girly looks and five others (about twelve looks was already the maker's plan); one sheet per look, numbered, with one question; no work on Sweetheart, Bardic or Trickster; this record of the rejection. The split is not Brandon's number. His own last words on the mix are quoted in rounds 1 and 7 above.
- The second message asked for his 10:16 AM message, a check of his picks ending in a recommended line-up per set, and disk figures. The message (with the note above on its wording) and the figures were sent to that chat. The check is `round-8/PICKS.md`. No line-up that cuts his lists was recommended, because Brandon said he will choose the six himself.

The twelve first looks. Looks 1 to 7 are girly, 8 to 12 are others:

| No. | Code | Name | The idea | Six weapons, left to right | Take used | File |
|---|---|---|---|---|---|---|
| | ALL | Overview | All twelve sheets on one page, each with its code and name | | | `round-8/ALL - round 8 twelve first looks.jpg` |
| 1 | RB1 | Rainbow | Rainbows and clouds: seven-colour crystal, white enamel clouds and gold stars | Rainbow great bow, Cloud maul, Raindrop flail, Unicorn-horn lance, Sunbeam great sword, Balloon staff | 2 | `round-8/RB1 - Look 1 Rainbow sheet.jpg` |
| 2 | KT1 | Kitty | A royal cat's set: paws, bells, fish bones and cat's-eye gems in white, pink and gold | Paw maul, Fishbone great sword, Yarn-ball flail, Cat-ear great axe, Cat's-eye staff, Pouncing-cat glaive | 2 | `round-8/KT1 - Look 2 Kitty sheet.jpg` |
| 3 | PK1 | Peacock | Peacock feathers in teal, emerald and sapphire enamel with gold | Tail-fan great axe, Feather glaive, Plume sabre, Peacock staff, Jewelled-egg mace, Peacock great bow | 3 | `round-8/PK1 - Look 3 Peacock sheet.jpg` |
| 4 | PD1 | Paradise | Tropical birds, leaves and flowers in flamingo pink, palm green and gold | Flamingo scythe, Toucan war pick, Coconut flail, Monstera great axe, Palm-frond great sword, Hibiscus staff | 1 | `round-8/PD1 - Look 4 Paradise sheet.jpg` |
| 5 | TS1 | Toadstool | Red spotted toadstools, acorns and ferns as glossy enamel and gold | Toadstool great mace, Hedgehog morning star, Shelf-mushroom great axe, Glowcap staff, Acorn flail, Fiddlehead great bow | 2 | `round-8/TS1 - Look 5 Toadstool sheet.jpg` |
| 6 | FP1 | Fruit Punch | Giant fruit carved from glowing gemstone | Watermelon great sword, Citrus great axe, Cherry flail, Pineapple morning star, Strawberry lance, Grape staff | 3 | `round-8/FP1 - Look 6 Fruit Punch sheet.jpg` |
| 7 | SB1 | Storybook | One weapon per fairy tale: coach, apple, spinning wheel, tower, frog prince and wolf | Pumpkin-coach maul, Enchanted-apple flail, Spinning-wheel halberd, Tower lance, Frog-prince staff, Wolf great sword | 2 | `round-8/SB1 - Look 7 Storybook sheet.jpg` |
| 8 | ZD1 | Zodiac | Star signs as midnight-blue and gold animals with diamond constellations | Ram maul, Bull great axe, Scorpion glaive, Archer great bow, Crab man-catcher, Scales flail | 1 | `round-8/ZD1 - Look 8 Zodiac sheet.jpg` |
| 9 | HT1 | Hallowtide | Halloween night: glowing pumpkins, a scarecrow, a broom, a web and ghosts | Jack-o'-lantern maul, Scarecrow war fork, Witch's-broom glaive, Spider-web great axe, Coffin-lid great sword, Ghost flail | 3 | `round-8/HT1 - Look 9 Hallowtide sheet.jpg` |
| 10 | YT1 | Yuletide | Winter holiday ornaments: tree, baubles, candy cane, star, holly and gift box | Evergreen great sword, Bauble flail, Candy-cane scythe, Star staff, Holly great axe, Gift-box maul | 1 | `round-8/YT1 - Look 10 Yuletide sheet.jpg` |
| 11 | FS1 | Fossil | Dinosaur bones turned to opal and amber on bronze museum mounts | Tyrant-skull maul, Frill great axe, Plate-back great sword, Raptor-claw scythe, Ammonite staff, Club-tail flail | 1 | `round-8/FS1 - Look 11 Fossil sheet.jpg` |
| 12 | MM1 | Mimic | Treasure that grew teeth: chest, crown, purse, sceptre and goblet monsters | Mimic-chest maul, Crown great axe, Coin-purse flail, Chest-hilt great sword, Eye sceptre staff, Goblet morning star | 3 | `round-8/MM1 - Look 12 Mimic sheet.jpg` |

How the sheets were made:

- Every sheet shows six weapons in one row on plain grey. Clean sheets are 2752x1536; labelled sheets are 2752x1946 (a band with the code and name above the picture and a band with the six numbered weapon names below it; the picture itself is untouched). The overview page is 3840x3740.
- All pictures were made with the same picture model, `nano_banana_pro`, at 16:9. The first take of every sheet came from a written description only, with no reference picture.
- Rules carried over from Brandon's earlier messages: no gun (he said one gun is enough and that it is on the Bardic set), no shield, whip, umbrella, cards, flute, tambourine or guitar axe, and no writing on the pictures. None of the 72 weapon names is one of these, and none was seen on the twelve sheets. Four looks have a great bow (Rainbow, Peacock, Toadstool, Zodiac); none has a crossbow.
- No look repeats a theme shown in rounds 1, 2 or 7.
- One idea on the first list, Firecracker, was replaced by Yuletide before any picture was made.

Takes. The usual rule in this project is one take per picture. In this round eight of the twelve sheets got a second or a third take, because the first came out wrong in a way that would have made the look hard to judge. 24 pictures were made in all; 12 are used and 12 are not. No take was overwritten or deleted.

- The rule used to choose a take: each take gets one point for each of these: six complete weapons as listed; no dividing lines or bands; a 3D render look. The highest score is used, and a tie keeps the earliest take. The scoring is the maker's.
- Take 1, 10:59 AM: all twelve sheets.
- Take 2, 11:04 to 11:05 AM: seven sheets made again from the same description (KT1, PK1, TS1, FP1, SB1, HT1, MM1). Two pictures were added as references for the rendering only: the take 1 sheets of Zodiac and Paradise.
- Take 3, 11:10 AM: four edits of an earlier take (PK1, FP1, HT1, MM1).
- Take 2 of RB1, 11:25 AM: an edit of take 1. The missing handle was found at the last check before the sheets were sent.

| Code | Take used | Points per take | Why |
|---|---|---|---|
| RB1 | 2 | take 1: 2, take 2: 3 | Take 1 was a clean 3D render, but its raindrop flail had no handle (three chains hanging under a small cloud); take 2 is take 1 with the handle added and nothing else changed. |
| KT1 | 2 | take 1: 1, take 2: 3 | Take 1 came out as a flat painting with panel lines between the weapons; take 2 is a 3D render with no lines. |
| PK1 | 3 | take 1: 2, take 2: 2, take 3: 3 | Takes 1 and 2 came out as flat paintings; take 3 re-renders the take 1 designs as 3D models. |
| PD1 | 1 | take 1: 3 | First take already a clean 3D render with six complete weapons. |
| TS1 | 2 | take 1: 2, take 2: 3 | Take 1 came out as a flat painting; take 2 is a 3D render. |
| FP1 | 3 | take 1: 2, take 2: 2, take 3: 3 | Takes 1 and 2 came out as flat paintings; take 3 re-renders the take 1 designs as 3D models. |
| SB1 | 2 | take 1: 2, take 2: 3 | Take 1 came out as a flat painting; take 2 is a 3D render. |
| ZD1 | 1 | take 1: 3 | First take already a clean 3D render with six complete weapons. |
| HT1 | 3 | take 1: 2, take 2: 2, take 3: 3 | Take 1 was a flat painting; take 2 was 3D but the ghost flail had no handle; take 3 is take 2 with the handle added. |
| YT1 | 1 | take 1: 3 | First take already a clean 3D render with six complete weapons. |
| FS1 | 1 | take 1: 3 | First take already a clean 3D render with six complete weapons. |
| MM1 | 3 | take 1: 1, take 2: 2, take 3: 3 | Take 1 was a flat painting and its coin-purse flail had no handle; take 2 was 3D but the maul was a wooden hammer standing behind a separate chest; take 3 is take 2 with the chest made the hammer head. |

What was checked on the pictures (measured or seen on the files, not a judgement of taste):

- Each of the twelve sheets was looked at whole, at reduced size, and every flail was looked at close up (eleven flails; Peacock has none). All twelve show six complete weapons, a 3D render look and no dividing lines, and every flail has a handle.
- The Scales flail on the Zodiac sheet reads as a pair of scales on a handle more than as a flail.
- The Evergreen great sword on the Yuletide sheet reads as a decorated tree on a wooden grip more than as a sword.
- These are first looks. Many of the designs carry sculpted animals, glass, chains or very fine parts; each is harder to build cleanly as a game-ready model than it is to draw, and none has been tested in Blender.

Pictures and files:

- `round-8/clean/` holds the twelve sheets in use as JPEG files (quality 92, full colour detail) with no band.
- `round-8/other-takes/` holds the twelve takes that are not used, as JPEG files, so the choice can be checked.
- The lossless PNG originals of all 24 takes (123 MB) stay in the working folder of the chat that made the round and are not in this repo.
- `round-8/looks.json` holds the code, the name and the six weapons of every sheet. `round-8/prompts.json` holds, for every sheet, the prompt, the take used, the points and the reason, and the prompt and reference pictures of every later take.
- `round-8/picks.json`, `round-8/PICKS.md` and `round-8/picks/` hold Brandon's picks and the check.
- The labelled sheets and the overview are made by `python3 tools/refs/label_round.py 8`. The side-by-side sheets of the picks are made by `python3 tools/refs/pick_sheets.py 8 --src <folder with the round 5 originals> --ext webp`.
- Disk of the working folder at 11:42 AM MT: 589 MB free of 20,150 MB. Nothing of Sweetheart, Bardic or Trickster was deleted to make room.

What is open:

- Which three of the twelve Brandon wants taken further, or none of them and what is missing.
- Whether the Trickster list went on after number 6.
- Whether the directions from the "3d Asset Manager" chat count as Brandon's own.
- The final masters of his picks wait for his word.
