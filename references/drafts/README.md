# Reference drafts: Fantasy RPG Weapon Pack 2

Every draft picture made for Brandon to choose from, by round.
Pictures Brandon picks go in `references/approved/`, and only when he says which.

How to read a code: the letter is the look. Once the looks are chosen and each weapon gets its own picture, a number after the letter is the weapon.
Round 1 used A to H and J. Round 2 used K to N and P to V. There is no I and no O, because they read as 1 and 0.
A letter is never used twice, so a code always means the same picture.
From round 3 on, the three chosen sets have two-letter codes: SW is Sweetheart, BD is Bardic, TR is Trickster. The number after it is the sheet. A single weapon is named by its sheet and its number on that sheet, for example "TR3 number 2".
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
- BD2 was made twice. The first take drew the lute axe and the flute that Brandon had cut and left out the trumpet blunderbuss and the tuning-fork spear, so it was retried once. The first take is kept in `round-3/not-used/` and is not a candidate.
- On TR3 the throwing knives (4) sit above the juggling rings (5) in one column. On BD2 the harp bow's arrow stands to the left of the bow.
- TR1 came out with a lit floor and long cast shadows instead of the flat grey background; one shadow reaches the left edge.
- BD2 shows flame wisps on the blunderbuss, though the wording asked for no smoke or loose sparks.
- The Sweetheart sheets are still drawn with outlines. The Bardic and Trickster sheets look painted rather than fully rendered.
- None of the three sets now holds a gun except Bardic (trumpet blunderbuss) and Trickster (pepperbox pistol). Sweetheart has none.
