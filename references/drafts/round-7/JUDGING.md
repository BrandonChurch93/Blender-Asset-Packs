# Round 7 judging log (my judging; the choices are Brandon's to make)

This is the maker's working log, copied as it was written during the night, with the lines about the working folder's tools, its disk space and the next steps left out. `sheets/`, `raw/`, `refs/`, script names such as `w2.py` and "each sheet's JSON" refer to the working folder of the chat that made the round, not to this repo; the prompt, the reference pictures and the wave of every sheet are in `prompts.json`. K stands for a pack's letters, so K2 is PT2, FW2 and AL2. "The picks are MINE" means the maker picked the three packs when no reply came; Brandon can swap any of them. Nothing has been built or tested in Blender.
Written during the night so nothing is lost. Codes are the identifiers.

## Picks
- Ten first looks sent 11:59 PM with a 12:12 AM deadline for his codes. If he sent none, the picks are MINE (say so):
  PT Pearl Tide (girly), FW Faewing (girly), AL Alchemist (other). Runner-ups (not generated): NC Nocturne, CS Corsair.
- If a later message from Brandon names other codes, switch to his.

## Wave log
- Wave 1 (11:55 PM): ten first looks, codes FW1 PT1 NC1 PC1 SN1 QB1 AL1 AT1 FG1 CS1. Delivered 11:59 PM.
- 12:12 AM: no reply from Brandon, so the picks are MINE: PT, FW, AL (announced in chat).
- Wave 2 (12:14-12:18 AM, w2.py, 42 sheets, 194 s): per set K: K2 line-up A step up, K3 line-up A all out, K4 line-up B
  (six new), K5-K9 new weapons A-E (four each), K10-K15 three bolder versions of first-look weapons 1-6.
  Weapon names are in sheets/<code>.json. Review (my judging):
  - PT: strong. PT3 richest (best style reference), PT2 clean. PT4 came out as a drawing (redo as render).
    Best: sawfish great sword PT5_2, sea-dragon scythe PT6_2, manta axe PT6_3, pearl-cage flail PT6_1, queen's sceptre
    mace PT7_1, oyster hammer PT7_2, seahorse sabres PT7_4, whirlpool ring PT8_2, sailfish glaive PT8_3, abalone cleaver
    PT9_2, kelp flamberge PT9_3, tridents PT10_1-3, queen conch maul PT11_1, great wave sabre PT12_1, sea-serpent sabre
    PT12_3, seahorse king staff PT13_2, pearl moon staff PT13_3, chambered great ring PT14_3, siren's tail axe PT15_2,
    fan-tail axe PT15_3. Flaw: hammerhead maul = shark on a stick; versions sheets cut hafts off at the bottom.
  - FW: FW4 is an excellent render (best style reference): mantis scythe FW4_1 (standout), stag-beetle axe FW4_2,
    thistle morning star FW4_3, dandelion staff FW4_4, maple-seed twinblade FW4_6. FW2 good render. FW3, FW5, FW6, FW9
    look drawn (redo as render). Good ideas: cicada axe FW5_2, firefly flail FW5_4, iris great sword FW6_2, wisteria
    flail FW6_4, oak-leaf axe FW7_1, fern scythe FW7_2, bramble great sword FW7_4, fiddlehead staff FW8_1, pine-cone
    mace FW8_2, flytrap pincer FW8_3, spider-silk bow FW8_4, swallowtail glaive FW9_1, moth-queen staff FW9_2,
    luna scythes FW11_1-3, great bluebell flail FW13_1, full-bloom staff FW14_1, moon-lily ring staff FW14_2,
    monarch bow FW15_1, luna bow FW15_3.
  - AL: consistent, strong renders throughout. AL2 and AL4 best style references. Best: retort great scythe AL4_1,
    mortar maul AL4_2, vial-rack great axe AL4_3, screw-pump lance AL4_4, ouroboros staff AL4_6, flask morning star
    AL5_1, plague-doctor war pick AL5_2, injector gauntlets AL5_3, censer flail AL6_3, quicksilver sabre AL7_1,
    glass-blower's staff AL7_3, test-tube glaive AL7_4, dividers war fork AL8_1, burning-glass staff AL8_2, grimoire
    flail AL8_4, transmutation great sword AL9_1, ouroboros ring blade AL9_2, caduceus spear AL9_3, sun-and-moon axe
    AL9_4, great still hammer AL10_2, great flask flail AL12_1, reservoir great sword AL13_1, serpent-crowned staff
    AL15_3 (red stone works as a rare accent). Flaws: AL2 crucible glaive has lettering on the blade; gauges, valves
    and gears drift toward steampunk (cut them back: glass, copper, wax seals, cork, symbols instead); AL6 has
    background bands; balance-scale flail reads as scales on a stick; hexagram marks (avoid: triangles and circles only).

## Prompt lessons (apply from wave 3)
- Reference line when the reference is a good render: "match its rendering style and level of finish exactly".
- Versions sheets: "show each weapon complete from its top to the foot of its handle, with empty grey below the foot".
- "a small soft contact shadow only, no long cast shadows"; keep FLATBG (no bands); no stray extra objects.
- AL: no pressure gauges, gears, handwheels or lettering; no hexagrams.
- A themed head must be built into a weapon shape (not "animal on a stick").

## Waves 3 to 8 (all judging MINE, not Brandon's choices) — written 3:35 AM
- Waves 3-6 (12:20-2:07 AM, 490 sheets), w7p/w7a/w7b (2:10-3:19 AM, 124 sheets), w8p (9), w8a (70, 3:22-3:26 AM),
  w8b (47, 3:28 AM). Every wave has log/<tag>_codes.json; sheet names and weapon lists are in sheets/<code>.json.
- Line-ups: 2A/2B PT16 PT17 FW16 FW17 AL16; 3A/3B PT56 PT57 FW62 (redo FW86) AL58 AL59; 4A/4B PT97 PT98 FW103 FW104
  AL101 AL102; 5A/5B PT122 PT123 FW126 FW127 AL124 AL125. Best line-ups: PT16, PT122, PT123, AL124.
- Excellent effects: PTFX8/10/12/15/17/19/21/23/28/31/32/40/41/43/44/46/47, FWFX7/10/12/17/18/21/24/25/31/32/34/35/38/44/46/
  47/50, ALFX11/15/17/18/21/22/25/31/32/35/37/46/47/49/50.
- Excellent reveals: PT58/61/62/64/73/76/79/113-115/117/143-146/149 (glowing shore PT149 strongest), FW66/67/76/77/80/83/118/
  119/121/122/148-150/152/154 (white stag FW150 strongest), AL64/77-80/115/116/119/121/144/146-148/150-152 (river of gold
  AL148 strongest).
- Excellent close-ups: PT84-89/92/104/106/107/131-138/159-171, FW87/88/90/91/93/96/135-143/162-174, AL86-93/108/109/133-141/
  160-175.
- w7a/w8a best new weapons: Scallop arbalest (crossbow, not a gun), Sea-urchin morning star, Crown-jelly staff, Giant-clam
  axe, Brain-coral maul, Columbine war pick, Hedgehog morning star, Honeysuckle trident, Still-coil spear, Pyrite hammer,
  Glass-serpent scythe, Bell-jar mace, Candelabra trident; w8a new: Whale-tail great axe, Manta-ray glaive, Starfish great
  mace, Lobster-claw pincer, Bubble-wand staff (PT152/153); Dragonfly glaive, Ginkgo great axe, Foxglove spear, Firefly
  lantern staff, Frog-prince mace, Flytrap pincer, Fern arbalest, Acorn hammer (FW155/156); Bellows hammer, Meteoric-iron
  great sword, Ouroboros ring blade, Burning-glass staff, Lodestone maul, Amber great axe, Sulphur-crystal morning star
  (AL153/154). Best w8a versions: PT154 Empress jelly staff, PT155 Empress urchin star, PT156 Empress arbalest, PT157 all
  three clam axes, PT158 Great brain-coral maul, FW157 Great hedgehog star, FW158 Great columbine pick, FW159 Great
  honeysuckle trident, FW161 Daffodil-bunch hammer, AL155 Great bell-jar mace, AL156 Fool's-gold hammer, AL157 Great glass
  serpent scythe, AL158 Great still-coil spear, AL159 Great candelabra trident.
- Flags: FW64, FW89, FW97, AL94, PTFX20, FWFX20, ALFX19, ALFX26, PT74, PT105, AL110, AL117, PT129 (bands), PT130 three-
  crescent (moon motif), FW133 (small butterflies), PT139 (plain), AL139/AL140 (symbol on collar), AL141, AL142, ALFX43,
  FW147, FW153, FW160 (w8a teasel versions: cluttered, extra objects: redo), AL153 scale-pan flail reads as scales on a stand,
  PT153 ring blades plain, AL177 turnaround shows the fire lit, FW161 Great daffodil has a small butterfly.
- Motifs to avoid: bees, roses, hearts, feathered wings, petal swirls, butterflies, armillary, aurora (Sweetheart); lions
  (Bardic); hourglass, mirrors, shears, wind-up keys, pendulums, moon phases, carousel (Trickster); anchors, lightning,
  frost, dragons, scarabs. AL: no gauges, dials, clocks, gears, handwheels, valves, letters, numbers, hexagrams, symbol
  circles; fantasy props only. PT and FW share a project: do not give both the same reveal idea.

## Wave 9 (3:36-4:21 AM; all judging MINE) — written 4:25 AM
- w9p (15): line-ups 6A/6B PT180, PT181, FW184, FW185, AL186, AL187 (all excellent); effects-off frames PTFX61-63,
  FWFX64-66, ALFX64-66 (good).
- w9a (65): cleaner 6A line-ups PT182 and FW186 (USE THESE for film sheets); versions PT183-185, FW187-190, AL188-190;
  close-ups PT186-200, FW191-204, AL191-205; front/side/back PT201-203, FW205-207, AL206-208.
  Best: PT184, AL190 excellent; PT183, PT185, FW188, FW189, AL188 strong. Flags: PT183 Twin-fluke reads like butterfly
  wings; FW188 and FW190 small butterflies; FW189 moth-like wings; AL188 flames lit; AL189 heart-shaped highlight + lit
  spark; AL191 small flame lit; AL206 small marks on the tail segments; FW204 drawn small.
- w9b (58, 4:16-4:21 AM): effects PTFX64-72, FWFX67-75, ALFX67-75; reveals PT204-214, FW208-217, AL209-218.
  Excellent: PTFX64 wake, PTFX65 flying fish, PTFX67 waterline, PTFX70 bloom; FWFX70 rain shower, FWFX71 gill light,
  FWFX73 bristle; ALFX67 scorpion in the stars, ALFX70 wall of bottles, ALFX73 great bell jar, ALFX74 shard ring;
  PT204 glowing shore, PT205 great spiral, PT206 whale passes, PT209 moon path, PT212 kelp forest; FW208 white stag,
  FW209 bluebell wood, FW210 toadstool grove, FW213 lily pond, FW215 meadow at dawn; AL209 river of gold, AL210
  glasshouse, AL211 cellar of candles. Strong: PTFX68, PTFX71, FWFX67, FWFX68, FWFX74, ALFX68, ALFX71, PT208, PT210,
  PT211 sea fans, FW211, FW212, FW214 moonbow, AL212-215. Good: four-up sheets and storyboards.
  Flags: FWFX69 has printed captions in its panels; FWFX72 stray mushroom at a panel edge; FWFX75 panel 3 is a leaf
  swirl (close to Sweetheart's petal swirl); AL216 hall of bell jars is dim.
- FINAL line-ups: 6A = PT182 / FW186 / AL186, 6B = PT181 / FW185 / AL187 (weapon names in sheets/<code>.json).

## Wave 10 (generated 4:27-4:33 AM, judged 4:36 AM)
- w10p (9, effects off, all fine): PTFX73 great brain-coral maul, PTFX74 empress nautilus flail, PTFX75 empress scallop
  arbalest; FWFX76 dragonfly glaive, FWFX77 firefly lantern staff, FWFX78 great honeysuckle trident; ALFX76 great
  glass-serpent scythe, ALFX77 meteoric-iron great sword (its crack already glows), ALFX78 burning-glass staff.
- w10b (39): effects PTFX76-84, FWFX79-87, ALFX79-87 (two single effects + one four-up per weapon); reveals PT215-218,
  FW218-221, AL219-222 (two studio ideas + two places per set, on 6A and 6B).
  Excellent: PTFX79 the chambers, PTFX83 the fan of rays; FWFX83 the lantern's lace, FWFX85 the nectar; ALFX79 the shed
  skin, ALFX80 the glass thread, ALFX85 the focus; PT216 lights of the deep, PT217 pearl dawn, PT218 waterfall; FW218
  willow curtain, FW220 fairy doors, FW221 moonlit stream; AL219 great flask, AL222 apothecary.
  Strong: PTFX76 labyrinth, PTFX77 ground swell, PTFX80 full circle, PTFX82 pearl bolt; FWFX79 wing beat, FWFX80 skim,
  FWFX86 sweet air; ALFX82 star shower, ALFX83 star's heart; PT215 lighthouse beam; FW219 dew drops; AL220 amber,
  AL221 rooftops. Good: ALFX86 three lights and the nine four-up sheets.
  Flags: FWFX82 light trails end in arrowheads (reads like a diagram); AL221 has a full moon in the sky (moons are a
  Trickster motif); AL222 small rune-like marks on the scythe's shaft and the bell jar's base, jar labels carry faint
  marks that do not read as letters; FWFX86 is a ribbon of scent (Sweetheart has a ribbon effect).

## Wave 11 started (5:22 AM)
- `w11a.py` written and run: 43 sheets (codes in log/w11a_codes.json): line-ups 6C PT219 FW222 AL223; PT220 = 6A with the
  trident; colour options PT221-223, FW223-225, AL224-226 (edits of PT182/FW186/AL186); second passes AL227 (of AL221),
  AL228 (of AL222), FWFX88 (of FWFX82); front/side/back PT224-226, FW226-228, AL229-231; "four to choose from"
  (new kind `choose`) PT227-232, FW229-234, AL232-237.

## Wave 11 judged, wave 12a started (5:31 AM)
My judging of wave 11 (43 sheets, all usable):
- Line-ups 6C: PT219 (Narwhal-tusk lance, Orca great sword, Seahorse empress staff, Great clam axe, Sun-star great mace,
  Coral great bow), FW222 (Foxglove war spear, Flytrap war pincer, Frog-prince great mace, Daffodil-bunch war hammer,
  Maple-seed twinblade, Spider-silk great bow) and AL223 (Great amber axe, Fool's-gold and emerald hammer,
  Sulphur-crystal morning star, Ouroboros ring blade, Salamander flamberge, Great candle-flame glaive): all strong, six
  whole weapons, clear spacing. FW222: the bow's arrow lies level and points at the twinblade. AL223: the candle flame
  and the salamander's flame are drawn lit.
- PT220 (6A with the trident): FLAWED. The whole row was redrawn instead of kept: the sword is single-edged, the maul
  stands head-down, the scythe and the trident are plainer than in PT182. PT233 (wave 12) is the second pass, made as an
  edit of PT182.
- Colour options (edits of PT182 / FW186 / AL186): all nine keep the six designs. PT221 lagoon (silver and blue),
  PT222 abyss (black pearl, cyan glow; very striking), PT223 sunset reef (peach and fire coral); FW223 autumn court
  (copper and amber), FW224 night court (midnight blue and silver; very striking), FW225 midsummer court (gold-green);
  AL224 gold-maker (brass and amber), AL225 poisoner (blackened iron and violet), AL226 quicksilver (steel and pale blue).
- Second passes: AL227 has no moon (good; the sky is lighter than in AL221). FWFX88 ends its trails in soft round dots
  (good). AL228 STILL carries the marks: rune-like signs on the scythe's shaft and the still-coil spear's grip, and a
  star-like mark on the bell jar's base.
- Found while checking AL228: line-up 6B itself (AL187) has a six-point star engraved on the bell jar's base and a row of
  rune-like signs down the scythe's shaft; every reveal made from AL187 inherits them. AL186 and AL223 carry small
  triangles, crosses and circle signs on hafts, guards and pommels: the set's style text asked for "engraved alchemical
  symbols as simple geometric marks", so those are by design, but they can be left off. Wave 12 makes a plain-metal
  version of each Alchemist line-up (AL238, AL239, AL240).
- Front, side and back: PT224 jelly staff (the three views look alike because the staff is the same all the way round),
  PT225 brain-coral maul (true three views), PT226 nautilus flail (true), FW226 pea-pod sword (true), FW227
  passion-flower staff (true; a dragonfly and two luna moths sit on the stem), FW228 bluebell flail (true), AL229
  hot-glass sword (true, flames out, no drips), AL230 geode staff (true, but the shafts run off the bottom edge),
  AL231 spiked flask flail (true).
- Four to choose from: all eighteen show four whole weapons. Flags: PT228 and PT229 backgrounds split into bands;
  AL233 and AL234 backgrounds shift tone between weapons; AL234 the ouroboros staff's ring carries rune-like lettering;
  FW229 the Snowdrop great scythe carries its blade at the foot; FW231 the fireflies are drawn lit.
Wave 12a (w12a.py, 7 sheets, launched 5:31 AM, list log/w12a_codes.json): PT233 6A with the trident as an edit of PT182;
AL238 / AL239 / AL240 line-ups 6A / 6B / 6C with plain metal; reveals behind 6C: PT234 great spiral, FW235 bluebell
wood, AL241 river of gold. If AL239 is clean, wave 12b = the apothecary behind it (third pass of AL222).

## Wave 12a judged, wave 12b started (5:41 AM)
My judging of wave 12a (7 sheets, saved 5:32 AM, all usable):
- PT233 (6A with the trident, second pass): GOOD. The other five are kept exactly as in PT182; the fourth weapon is the
  Empress trident (leaf-blade centre prong, two wave-curl prongs, scallop crown with a glowing pearl, pearl loops, fins).
  No moon anywhere.
- AL238 (6A plain metal): GOOD with notes. The marks are gone from the scythe's shaft, the sword's collar, the hammer's
  shaft and the flail's handle; the wax seals are plain. The sword's pommel keeps three small raised triangles. Side
  changes: the Cabinet hammer's two rows of small drawers became one plain wide drawer with one handle, and the red wax
  seal on the still on top of the hammer is gone.
- AL239 (6B plain metal): GOOD with one note. The six-point star on the bell jar's base is gone, the row of signs down
  the scythe's shaft is gone, the spear's grip and collar are plain, the wax seals are plain. One small diamond-shaped
  mark is left on one copper band of the scythe's shaft. The six designs are kept.
- AL240 (6C plain metal): GOOD. The signs are gone from the hammer's shaft, the glaive's shaft and the flamberge's
  pommel; the wax seals are plain; the six designs are kept (the candle flame and the salamander's flame stay lit, as in
  AL223).
- Reveals behind 6C: PT234 great spiral (a huge glowing nautilus shell behind the row), FW235 bluebell wood (birch
  trunks, a floor of glowing bluebells), AL241 river of gold (a ring of liquid fire winding between the weapons): all
  three keep the six weapons and their order.
Wave 12b (w12b.py, 5 sheets, launched 5:41 AM, list log/w12b_codes.json): AL242 the apothecary behind the plain-metal 6B
(third pass of AL222, from AL239); close-ups of the four 6C weapons that had none, each made from the weapon cut out of
the 6C sheet (refs PT219_5, PT219_6, FW222_5, FW222_6): PT235 Sun-star great mace, PT236 Coral great bow, FW236
Maple-seed twinblade, FW237 Spider-silk great bow.

## Wave 12b judged (5:43 AM)
My judging of wave 12b (5 sheets, saved 5:41 AM, all usable). Generation is finished: 981 raws in all.
- AL242 (the apothecary behind the plain-metal 6B, third pass): GOOD. Zoom-checked: no signs on the scythe's shaft, the
  bell jar's base or the spear's grip; the wax seals are plain; the six weapons and their order are kept. The lantern
  and the candles in the room are lit (background only).
- PT235 Sun-star great mace close-up: GOOD, the same design as in PT219, whole weapon.
- PT236 Coral great bow close-up: GOOD, the same design as in PT219, whole bow with its arrow.
- FW236 Maple-seed twinblade close-up: GOOD, the same design as in FW222.
- FW237 Spider-silk great bow close-up: usable with a note. It adds sprigs of foxglove, thistle, fern and bluebell on
  the limbs that the bow in FW222 does not carry, and the wings at the grip sit on small silver fittings shaped like an
  insect's body.
