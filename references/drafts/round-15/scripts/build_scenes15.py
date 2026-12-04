#!/usr/bin/env python3
"""Round 15, part 2: the goblin scene and the wraith scene, each in its own place (the troll scene, SC7, is in part 1).

Brandon, December 4, 2026, 12:46 PM Mountain Time (the full message is at the top of build_prompts15.py):
"... they all have the same background. I should've been more clear I apologize, but these are three separate scenes
with their own backgrounds."

His: three scenes, each with its own background; the two goblins he named are changed; the wraiths are redesigned and
stand as in "the second image" (read as the head-on take of round 14).
Mine, not his words: the places. Goblins: an old cart road through an oak forest in late autumn, at dusk, warm low sun.
Wraiths: the graveyard of a ruined abbey at night, moonlight and ground fog. (Troll: a stone bridge in a mountain gorge
under a grey sky.) Three places, three kinds of light, three palettes.

Method: image 1 of every scene is a layout made by hand (make_layout15.py) and the model is told to keep every creature
as the layout shows it and to light it; it is not asked to turn anything. The creature pictures are fed in as well.
The wraith scene is drawn once per look (SC5 look A, SC6 look B) with the same place and the same positions, so that
the two pictures differ only in the look.
Writes one prompt file per picture into one/."""
import glob, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R13 = os.path.join(os.path.dirname(HERE), "round-13", "final")
f13 = lambda n: os.path.join(R13, f"Fantasy RPG Enemies (Pack 3) - Round 13 {n} - 2100x2100.png")
f15 = lambda c: glob.glob(os.path.join(HERE, "final", f"Fantasy RPG Enemies (Pack 3) - Round 15 {c} *.png"))[0]
LAY = lambda n: os.path.join(HERE, "layout", n + "-layout.jpg")

TASK = ("ONE finished picture: a wide 16:9 frame of a single frozen moment in a fantasy game, rendered like a high-end "
        "real-time engine cinematic, set in a real place")
FROZEN = "Everything is frozen, like a photograph taken at 1/8000 of a second."
PASTED = ("The pasted look goes: no white or light fringes, no cut-out edges, no outlines, no flat stuck-on shadows. Where one creature "
          "is in front of another, it really overlaps it and casts a soft shadow onto it.")
NEG = ("No blood, no gore, no wounds. No motion blur, no speed lines, no lightning. No text, letters, numbers, logos, watermarks, "
       "frames or borders.")

SC4 = f"""Image 1 is a layout picture: the composition plan for one frame with five goblins. Three of the goblins in it are finished and stay exactly as they are: the leather-clad scrapper leaping through the air left of the centre, the small bone-wearer standing at the back in the centre, and the pot-helmet brute charging on the right. Two goblins have been pasted in as cut-out renders: the thief in the red velvet coat on the left, sprinting straight at the camera, and the hooded sneak at the upper right, dropping through the air. The grey mist, the bare ground, the smooth blurred patches and the dark shadow shapes on the ground of image 1 are placeholders only. Images 2 to 6 show the same five goblins one at a time, larger, on white. Use them for the exact faces, bodies, outfits, gear and weapons: image 2 is the hooded sneak, image 3 the leather-clad scrapper, image 4 the pot-helmet brute, image 5 the bone-wearer, image 6 the thief in the red velvet coat.

Task: turn the layout into {TASK}.

Keep every goblin exactly as image 1 shows it: where it is in the frame, at that size, in that pose, facing the way it faces there, holding each thing in the hand that holds it there. Do not rearrange them, do not turn them, do not re-pose them, do not redesign them, and do not add or leave out a goblin: there are exactly five, and there is no other creature and no person in the picture.

The moment: a goblin pack springs its ambush on a forest road, and the camera is the victim. Five small, vicious goblins, each about 90 cm (3 ft) tall, are on their victim at once. {FROZEN}

The five, from left to right in the frame:
1. Left, on the road, sprinting straight at the camera: the thief (image 6). Red velvet coat, gold chains, a fine straight dagger in each hand, a grin. Its leading foot is just about to hit the ground.
2. Left of centre, the nearest and the largest, in the air at the top of its leap: the scrapper (image 3). The saw-toothed dagger is raised in its right hand, its left hand reaches with the claws spread, and it wears one iron pauldron, on its left shoulder.
3. Centre, the furthest back and the smallest, standing on the road: the bone-wearer (image 5). Skull cap, fur mantle, tooth necklace, the black obsidian dagger held aloft in its left hand. Both of its legs and both of its feet are complete and stand on the road (in image 1 one foot is lost in a blurred patch).
4. Upper right, in the air, above and behind the brute: the sneak (image 2). It has just dropped from an oak bough that reaches over the road and is falling on its victim: hood up, the ragged cloak flaring behind it, its right hand clawing forward and down, the rusty dagger raised in its left hand.
5. Right, large, charging at a full run: the brute (image 4). Dented pot helmet, dented breastplate, chain belt, the heavy dagger in its left hand.

The place (it replaces the grey mist and the bare ground of image 1 completely): an old cart road through an ancient oak forest, in late autumn, at dusk. The camera stands on the road and looks along it. The road is a sunken track of packed dark earth with two wheel ruts, shallow puddles, exposed roots and a litter of fallen oak leaves in copper, rust and dull gold. On both sides stand huge old oaks with thick, twisted, mossy trunks, with ferns and bracken at their feet; most of their leaves have fallen, and those that are left are copper-coloured. One thick, mossy bough reaches right across the road in the upper right part of the frame, above and behind the sneak: the sneak has just let go of it. Behind the goblins the road bends away into the forest, which goes dark blue-green, with thin evening mist between the trunks. Between the branches at the top there are a few patches of dull orange and violet evening sky. No buildings, no cart, no animals.

Light: the last low sun shines along the road from behind the camera's left shoulder. It is warm amber and strikes the goblins from the front left, so that every form is modelled; the forest behind them is in cool blue-green shadow, and a faint cool light from the sky rims their edges. One light for everything: the goblins, the road and the trees are lit by the same sun. Nothing glows. The goblins' eyes are red-orange, as in the references.

What you add, to make it one real scene:
- New shadows for the new light. The dark shadow shapes on the ground of image 1 belong to an old light: they are gone. Every goblin that stands or runs has a contact shadow under its feet, and all five cast long, soft shadows on the road that fall away from the camera, toward the right and the back. The scrapper and the sneak, which are in the air, cast their shadows on the road below them.
- Frozen in the air: oak leaves whirled up by the running feet, clods of earth, small stones and drops of puddle water; a few leaves and flakes of moss falling from the bough that the sneak dropped from. All of it is sharp, none of it blurred.
- Depth: the nearest goblins are crisp and contrasty; the bone-wearer at the back is slightly veiled by the thin mist. No lens blur anywhere: everything is in focus.
- {PASTED} The two pasted goblins get the same light, the same shadows and the same sharpness as the other three.

Materials stay as in the references: leathery green goblin skin with warts and scars, pitted and rusted iron, worn leather, fur, bone, velvet, ragged cloth. The goblins are monsters, not people: big bat ears, long noses, sharp teeth, clawed hands and feet.

{NEG} No fire, no magic effects."""

# Take 2 of the goblin scene. Take 1 (above) came back with all five goblins redrawn: one common face, boots and other
# outfits, the brute in a real helmet with no breastplate, the bone-wearer's dagger in its right hand, the sneak hanging
# from the bough by one hand with its dagger in the other, and the thief and the scrapper in each other's places. That
# is damage to content that is already fixed, so the picture is drawn again. What changed for take 2: image 1 is a clean
# collage of the five single-creature finals on a plain gradient (make_layout15b.py), as for the wraith scenes, which
# kept every creature; the bough is gone (the two goblins in the air have jumped from the banks of a sunken road, so
# there is nothing to hang from); bare feet, the cooking pot and "each its own face" are said in words.
SC4B = f"""Image 1 is a rough layout collage: five cut-out renders of goblins pasted onto a plain gradient. It is the composition plan for one picture. It fixes the camera, where each goblin is in the frame, how large it is, and each goblin's pose. Images 2 to 6 show the same five goblins one at a time, larger, on white. Use them for the exact faces, bodies, outfits, gear and weapons: image 2 is the hooded sneak, image 3 the leather-clad scrapper, image 4 the pot-helmet brute, image 5 the bone-wearer, image 6 the thief in the red velvet coat.

Task: turn the layout into {TASK}.

Keep every goblin exactly as image 1 shows it: where it is in the frame, at that size, in that pose, with that face and that expression, facing the way it faces there, holding each thing in the hand that holds it there, wearing exactly what it wears there. Do not rearrange them, do not swap their places, do not turn them, do not re-pose them, do not redesign them, and do not add or leave out a goblin: there are exactly five, and there is no other creature and no person in the picture. Each goblin has its own face, as in image 1: do not give them one common face. All five are barefoot, with bare clawed feet: no boots, no shoes.

The moment: a goblin pack springs its ambush on a sunken forest road, and the camera is the victim. Five small, vicious goblins, each about 90 cm (3 ft) tall, are on their victim at once. {FROZEN}

The five, from left to right in the frame:
1. Left, on the road, running straight at the camera: the thief (image 6). Short red velvet coat, gold chains, a fine straight dagger in each hand, a grin.
2. Left of centre, the nearest and the largest, in the air at the top of its leap: the scrapper (image 3). It screams, mouth wide open. The saw-toothed dagger is raised in its right hand (on the left side of the picture), its left hand reaches forward with the claws spread, and it wears one iron pauldron, on its left shoulder (on the right side of the picture). Patched leather jerkin.
3. Centre, the furthest back and the smallest, standing on the road with its feet planted wide: the bone-wearer (image 5). Skull cap, fur mantle, tooth necklace, red wraps. It holds the black obsidian dagger aloft in its left hand (on the right side of the picture).
4. Upper right, in the air, above and behind the brute: the sneak (image 2). It is in free fall, in the middle of a long jump, and touches nothing: hood up, the ragged cloak flaring behind it, its right hand clawing forward and down, the rusty dagger raised in its left hand (on the right side of the picture).
5. Right, large, charging at a full run, bellowing: the brute (image 4). Its helmet is an upturned, dented cooking pot, not a real helmet. A dented iron breastplate, a belt of heavy chain, the heavy dagger in its left hand (on the right side of the picture).

The place (it replaces the plain gradient of image 1 completely): a sunken cart road through an ancient oak forest, in late autumn, at dusk. Centuries of wheels have worn the road down between two steep earth banks, about as high as a man, laced with exposed oak roots and hung with ferns and moss. The camera stands on the road and looks along it. The road is packed dark earth with two wheel ruts, shallow puddles and a litter of fallen oak leaves in copper, rust and dull gold. On top of both banks stand huge old oaks with thick, twisted, mossy trunks; their boughs meet over the road, most of their leaves have fallen, and those that are left are copper-coloured. The banks rise at the left and right edges of the frame and run back on both sides of the goblins. Behind the goblins the road runs on into the forest, which goes dark blue-green, with thin evening mist between the trunks. Between the branches at the top there are a few patches of dull orange and violet evening sky. The scrapper and the sneak have jumped down from the banks. No buildings, no cart, no animals.

Light: the last low sun shines along the road from behind the camera's left shoulder. It is warm amber and strikes the goblins from the front left, so that every form is modelled; the forest behind them is in cool blue-green shadow, and a faint cool light from the sky rims their edges. One light for everything: the goblins, the road, the banks and the trees are lit by the same sun. Nothing glows. The goblins' eyes are red-orange, as in the references.

What you add, to make it one real scene:
- Shadows for this light: the flat grey shadow blobs of image 1 are placeholders and are gone. Every goblin that stands or runs has a contact shadow under its feet, and all five cast long, soft shadows on the road that fall away from the camera, toward the right and the back. The scrapper and the sneak, which are in the air, cast their shadows on the road below them.
- Frozen in the air: oak leaves whirled up by the running feet, clods of earth, small stones and drops of puddle water; a little loose earth and a few leaves falling from the edges of the banks where the two jumped. All of it is sharp, none of it blurred.
- Depth: the nearest goblins are crisp and contrasty; the bone-wearer at the back is slightly veiled by the thin mist. No lens blur anywhere: everything is in focus.
- {PASTED}

Materials stay as in the references: leathery green goblin skin with warts and scars, pitted and rusted iron, worn leather, fur, bone, velvet, ragged cloth. The goblins are monsters, not people: big bat ears, long noses, sharp teeth, clawed hands and feet.

{NEG} No fire, no magic effects."""

WRAITH = {
 "A": dict(
  use="helms, hoods, armour, robes, gear and weapons",
  three=("1. Left, a little further back: the king (image 2). A closed black helm forged in one piece with a crown of long iron spikes, black fluted armour, a collar of dark fur, a midnight-blue cloak. The great sword with the glowing runes is in its right hand (on the left side of the picture), held out to the side; its left hand reaches out toward the viewer.\n"
         "2. Centre, the nearest and the largest: the lantern-bearer (image 3). A black hood with a veil of iron chain mail under a spiked circlet, and an iron yoke hung with keys and padlocks. The iron cage lantern with the blue-white fire hangs from its left hand (on the right side of the picture), held out to the side. The saw-toothed reaping hook is in its right hand (on the left side of the picture), held out wide and low.\n"
         "3. Right, a little further back: the reaper (image 4). A riveted iron helm with a visor, black armour wound with heavy chains. It dives at a slant toward the lower left with both hands on its great war scythe, exactly as in image 4; the black robes and the chains stream up and away behind it."),
  nature=("They have no faces and no bodies: they are black armour and robes filled with a cold fire. Behind the slits of the two helms and behind the mail veil there is only cold blue-white light: no skull, no skin, no eyes. The same light shows in the runes of the sword and the scythe and in the crack of each breastplate."),
  fire="blue-white", lantern="cold blue-white",
  colour="a cold night palette of blue-black, slate and silver; the blue-white fire is the only strong light on the figures.",
  mat="black iron plate with tarnished silver engraving, iron chain mail, heavy torn cloth in black and midnight blue, dark fur, old leather, heavy iron chain"),
 "B": dict(
  use="skulls, bones, grave clothes, gear and weapons",
  three=("1. Left, a little further back: the king (image 2). A crowned skull in a grey hood, green ghostfire in its eye sockets and above its crown, an ermine collar, a split bronze breastplate over a ribcage lit from inside, gold-bordered grave robes and a long torn cloak. The corroded great sword is raised in its right hand (on the left side of the picture); its left bone hand reaches out toward the viewer.\n"
         "2. Centre, the nearest and the largest: the lantern-bearer (image 3). A skull under a grey gauze veil and a thin circlet, clusters of burning candles on both shoulders, a ragged ash-grey shroud torn open over a ribcage full of green fire, a rope belt with a ring of large keys. The six-sided bronze lantern with the green flame hangs from its left hand (on the right side of the picture), held out to the side. The reaping hook is in its right hand (on the left side of the picture), held low.\n"
         "3. Right, a little further back: the reaper (image 4). A skull in a black cowl, a bare ribcage lit green from inside, rusted chains and padlocks on both wrists, an hourglass at its belt. It dives head first at a slant toward the lower left with both bone hands on its scythe, exactly as in image 4; the long black robe streams up and away behind it."),
  nature=("What is left of their bodies is bare old bone, with no flesh and no skin: skulls, ribcages, arm bones and bone hands. Green ghostfire burns in their eye sockets and inside their ribcages."),
  fire="green", lantern="green",
  colour="a cold night palette of blue-black, slate and silver; the green ghostfire is the only strong colour.",
  mat="old ivory-brown bone, ragged grave cloth, grey gauze, ermine, corroded bronze green with verdigris, tarnished gold thread, rusted iron, candle wax"),
}

def wraith(k):
    w = WRAITH[k]
    return f"""Image 1 is a rough layout collage: three cut-out renders of wraiths pasted onto a plain dark gradient. It is the composition plan for one picture. It fixes the camera, where each wraith is in the frame, how large it is, and each wraith's pose. Images 2 to 4 show the same three wraiths one at a time, larger, on white (image 2: the king; image 3: the lantern-bearer; image 4: the reaper). Use them for the exact {w['use']}.

Task: turn the layout into {TASK}.

Keep every wraith exactly as image 1 shows it: where it is in the frame, at that size, in that pose, facing the way it faces there, holding each thing in the hand that holds it there. Do not rearrange them, do not turn them, do not re-pose them, do not redesign them, and do not add or leave out a wraith: there are exactly three, and there is no other creature and no person in the picture.

The moment: the three wraiths of a cursed royal court have risen from their graves and come down on their victim, and the camera is the victim. Each wraith is about 210 cm (7 ft) tall and floats in the air. {FROZEN}

The three, from left to right in the frame:
{w['three']}

{w['nature']} The wraiths have no legs and no feet: below the waist there are only robes that end in long torn tails, which hang in the air clear of the ground.

The place (it replaces the plain gradient of image 1 completely): the graveyard of a ruined abbey, deep at night. The camera stands among the graves, at a standing person's eye level, and looks slightly upward at the wraiths. Behind them stands the roofless shell of the abbey church: a row of tall, broken, pointed arches and one great round window that still has its stone tracery but no glass, dark against the sky. Around and in front of the ruin: old leaning headstones, stone crosses, one table tomb with a cracked lid, a bare dead tree and a length of rusted iron railing, in long dead grass. A thick, low fog, about knee deep, lies over the whole graveyard and flows between the stones; the headstones stand up out of it. The sky is full of heavy, broken night clouds. A full moon, veiled by thin cloud, stands in the gap of sky between the king and the lantern-bearer, in the upper left part of the frame. No buildings other than the ruin, no animals, no birds.

Light: cold moonlight from behind and above gives every wraith and every stone a thin silver-blue rim. From the front, a weak, soft, cold light (the glow of the pale fog) lights the sides of the wraiths that face the camera, so that their forms and every detail of them read clearly: it is night, but nothing is a black silhouette and nothing is murky. The lantern is the brightest thing in the picture: its {w['lantern']} light falls on the lantern-bearer's own arm and side, on the fog below it and on the nearest headstone. The {w['fire']} fire of each wraith keeps its own sharp shape and tints only what is next to it.

What you add, to make it one real scene:
- Fog and trails: the tails of the robes end in the air above the fog. Where a wraith passes, the fog is drawn up after it in a few thin trails toward the ends of its tails.
- Each wraith dims the fog below it with a soft shadow.
- Depth: the lantern-bearer is crisp and contrasty; the king and the reaper are slightly veiled by thin mist. No lens blur anywhere: everything is in focus.
- {PASTED} Small light specks inside the robes of image 1 are cutting mistakes; they are not in the finished picture.

Colour: {w['colour']}

Materials stay as in the references: {w['mat']}.

{NEG} No fire other than the wraiths' own, no sparks, no smoke."""

JOBS = [
 dict(code="SC4", slug="SC4-goblin-scene", name="Goblin Scene", prompt=SC4,
      reference_paths=[LAY("SC4"), f15("G1"), f13("G2 Goblin Scrapper"), f13("G3 Goblin Brute"), f13("G4 Goblin Bone-Wearer"), f15("G5")],
      references=["layout SC4 (make_layout15.py: the round 14 goblin scene with the thief and the sneak taken out and the two redrawn goblins of round 15 pasted in)",
                  "round 15 G1 Goblin Sneak", "round 13 G2 Goblin Scrapper", "round 13 G3 Goblin Brute", "round 13 G4 Goblin Bone-Wearer", "round 15 G5 Goblin Thief"]),
 dict(code="SC4", slug="SC4-goblin-scene-take2", name="Goblin Scene", prompt=SC4B,
      reference_paths=[LAY("SC4B"), f15("G1"), f13("G2 Goblin Scrapper"), f13("G3 Goblin Brute"), f13("G4 Goblin Bone-Wearer"), f15("G5")],
      references=["layout SC4B (make_layout15b.py: the five single-creature finals, cut out and placed by hand on a plain gradient, nothing mirrored)",
                  "round 15 G1 Goblin Sneak", "round 13 G2 Goblin Scrapper", "round 13 G3 Goblin Brute", "round 13 G4 Goblin Bone-Wearer", "round 15 G5 Goblin Thief"]),
 dict(code="SC5", slug="SC5-wraith-scene-look-A", name="Wraith Scene (Look A)", prompt=wraith("A"),
      reference_paths=[LAY("SC5"), f15("WA1"), f15("WA2"), f15("WA3")],
      references=["layout SC5 (make_layout15.py: the three look A singles, cut out and placed by hand, nothing mirrored)",
                  "round 15 WA1 Wraith King", "round 15 WA2 Wraith Lantern-Bearer", "round 15 WA3 Wraith Reaper"]),
 dict(code="SC6", slug="SC6-wraith-scene-look-B", name="Wraith Scene (Look B)", prompt=wraith("B"),
      reference_paths=[LAY("SC6"), f15("WB1"), f15("WB2"), f15("WB3")],
      references=["layout SC6 (make_layout15.py: the three look B singles, cut out and placed by hand, nothing mirrored)",
                  "round 15 WB1 Wraith King", "round 15 WB2 Wraith Lantern-Bearer", "round 15 WB3 Wraith Reaper"]),
]
for j in JOBS:
    j.update(model="nano_banana_pro", aspect_ratio="16:9", gen_file=os.path.join(HERE, "gen", j["slug"]))
    for p in j["reference_paths"]: assert os.path.exists(p), p
    json.dump(j, open(os.path.join(HERE, "one", j["slug"] + ".json"), "w"), indent=1)
    print(j["code"], len(j["prompt"]), "chars,", len(j["reference_paths"]), "images")
