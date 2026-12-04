#!/usr/bin/env python3
"""Round 14 (Pack 3, enemies): three scenes, one per enemy type, each a frozen moment seen by the victim.

Brandon, December 4, 2026, 12:09 PM Mountain Time, on the round 13 pictures (nine posed finals and one moment with
all nine creatures in it):
"This isn't bad, but I think you misunderstood me. I wanted three different deliverables, one for the goblins, one
for the wriaths, and then one for the troll. So we're essentially building out three different scenes here."

His: three scenes, one for the goblins, one for the wraiths, one for the troll; and, from 11:18 AM, an action shot,
"like they're coming at you", a snapshot of a really intense moment, the background only once the assets are made.
Mine, not his words: what each moment is, where each creature is in the frame, the low camera for the goblins, the
upward camera for the wraiths and the troll, the plain misty ground (no place is chosen yet).

Method: the nine posed finals of round 13 are the design anchors and are fed into every scene. For the two groups the
composition is set by hand as a position sketch (make_layout14.py), because a ground plan written in words came back
as an even row three times in round 13. New here: the model is asked to turn every creature to come straight at the
camera; in round 13 M4 it was told to keep the three-quarter views, and the picture read from the side.
Writes one prompt file per picture into one/."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R13 = os.path.join(os.path.dirname(HERE), "round-13", "final")
T = "Fantasy RPG Enemies (Pack 3) - Round 13 "
F = {c: os.path.join(R13, T + n + " - 2100x2100.png") for c, n in [
    ("G1", "G1 Goblin Sneak"), ("G2", "G2 Goblin Scrapper"), ("G3", "G3 Goblin Brute"), ("G4", "G4 Goblin Bone-Wearer"),
    ("G5", "G5 Goblin Thief"), ("W1", "W1 Wraith Reaper"), ("W2", "W2 Wraith King"), ("W3", "W3 Wraith Lantern-Bearer"), ("T1", "T1 Troll")]}
for p in F.values(): assert os.path.exists(p), p

TASK = ("ONE finished picture: a wide 16:9 frame of a single frozen moment in a fantasy game, rendered like a high-end "
        "real-time engine cinematic")
FROZEN = "Everything is frozen, like a photograph taken at 1/8000 of a second."
LIGHT = ("One light for everything: cold, overcast dusk light from above and from behind the camera's left shoulder, soft but with a "
         "clear direction, so every form is modelled, and a faint cold rim of light from behind that separates the figures from the mist.")
PASTED = ("The pasted look goes: no white or light fringes, no cut-out edges, no outlines, no flat stuck-on shadows. Where one creature "
          "is in front of another, it really overlaps it and casts a soft shadow onto it.")
BACK = ("Background: nothing but grey mist, darker toward the top of the frame. No trees, rocks, ruins, buildings, sky detail, moon "
        "or sun: the place is not decided yet.")
NEG = ("No blood, no gore, no wounds. No motion blur, no speed lines, no fire, no lightning. No text, letters, numbers, logos, "
       "watermarks, frames or borders.")

SC1 = f"""Image 1 is a rough position sketch: five cut-out renders of goblins pasted onto a plain grey gradient. It is the composition plan for one picture. It fixes where each goblin is in the frame, how large it is, which goblin is in front of which, and what each goblin is doing. Images 2 to 6 show the same five goblins one at a time, larger, on white. Use them for the exact faces, bodies, outfits, gear and weapons: image 2 is the hooded sneak, image 3 the leather-clad scrapper, image 4 the pot-helmet brute, image 5 the bone-wearer, image 6 the thief in the red velvet coat.

Task: turn the sketch into {TASK}.

The moment: a goblin pack springs its ambush, and the camera is the victim. This is the last thing the victim sees: five small, vicious goblins, each about 90 cm (3 ft) tall, coming straight at the lens at once. {FROZEN}

Camera: low, at the goblins' own eye level, close to them, with a wide-angle lens (about 24 mm), so that whatever is nearest to the lens (a clawed hand, clawed feet, a blade) is large and foreshortened. Everything is in focus.

Keep each goblin where image 1 puts it, at that size, doing what it does there, with the same overlaps and the same empty space between them. Do not rearrange them, do not line them up in an even row, and do not add or leave out a goblin: there are exactly five, and there is no other creature and no person in the picture.

One thing changes from the sketch. In the sketch each goblin is pasted in as a three-quarter view and looks its own way. In the finished picture every goblin attacks the camera itself: its body is turned to come straight toward the lens, its head faces the lens and its eyes are locked on the lens.

The five, from left to right in the frame:
1. Far left, in the air in a long, low bound: the thief (image 6). Red velvet coat, gold chains. Both arms are swept wide, a fine straight dagger in each hand with the points toward the lens. It smirks.
2. Left of centre, the nearest and the largest, in the air at the top of its leap, a little above the camera and about to land on it: the scrapper (image 3). Its knees are pulled up and its clawed feet are thrust toward the lens. Its right arm is stretched up with the saw-toothed dagger gripped point-down in the fist; its left hand reaches for the lens with the claws spread. It wears one iron pauldron, on its left shoulder. It screams.
3. Centre, the furthest back and the smallest: the bone-wearer (image 5). It stands with its feet planted wide and holds the black obsidian dagger aloft in its left hand; its right hand is a spread claw. Skull cap, fur mantle, tooth necklace, red wraps. It shrieks the pack on.
4. Right of centre, at the bottom of the frame, the nearest one on the ground: the sneak (image 2). It darts in low, almost on all fours, hood up, the thin stiletto held low in its left hand, its right hand clawing forward just above the ground.
5. Right, large: the brute (image 4). It charges at a full run with its head lowered under the dented pot helmet, bellowing; its right hand reaches forward to grab and the heavy dagger is drawn back in its left hand. Dented breastplate, chain belt.

What you add, to make it one real scene instead of a collage:
- {LIGHT} Nothing glows. The goblins' eyes are red-orange, as in the references.
- Ground: bare, dark, wet, trampled earth with small stones, flat, running back into mist. Feet press into it, and every goblin that stands or runs has a contact shadow under its feet. The two goblins in the air (the thief at the far left and the scrapper) cast their shadows on the ground below them. Clods of mud, small stones and drops of water thrown up by the feet hang in the air, sharp and frozen.
- Depth: the nearest goblins are crisp, dark and contrasty; the bone-wearer at the back is a little paler, veiled by thin mist. Low ground mist drifts between the legs. No lens blur anywhere.
- {PASTED}
- {BACK}

Materials stay as in the references: leathery green goblin skin with warts and scars, pitted and rusted iron, worn leather, fur, bone, velvet, ragged cloth. The goblins are monsters, not people: big bat ears, long noses, sharp teeth, clawed hands and feet.

{NEG} No magic effects."""

SC2 = f"""Image 1 is a rough position sketch: three cut-out renders of hooded wraiths pasted onto a plain grey gradient. It is the composition plan for one picture. It fixes where each wraith is in the frame, how large it is, which is nearest, and what each wraith is doing. Images 2 to 4 show the same three wraiths one at a time, larger, on white. Use them for the exact hoods, robes, armour, gear and weapons: image 2 is the crowned king, image 3 the veiled lantern-bearer, image 4 the reaper with the scythe.

Task: turn the sketch into {TASK}.

The moment: three wraiths come down on their victim out of the mist, and the camera is the victim. This is the last thing the victim sees. Each wraith is about 210 cm (7 ft) tall and floats in the air: none of them has legs or feet, and their robes end in long ragged ribbons. All three come straight at the lens at once. {FROZEN}

Camera: at a standing person's eye level, close to them, looking slightly upward at them, with a wide-angle lens (about 24 mm), so that whatever is nearest to the lens (the lantern, a reaching bone hand, a blade) is large and foreshortened. Everything is in focus.

Keep each wraith where image 1 puts it, at that size, doing what it does there. Do not rearrange them, do not line them up in an even row, and do not add or leave out a wraith: there are exactly three, and there is no other creature and no person in the picture.

One thing changes from the sketch. In the sketch each wraith is pasted in as a three-quarter view and faces its own way. In the finished picture every wraith attacks the camera itself: its body is turned to come straight toward the lens, the opening of its hood faces the lens, and the two pale-blue points of light inside the hood are fixed on the lens.

The three, from left to right in the frame:
1. Left, further back: the king (image 2). Upright and tall, leaning forward as it bears down. A spiked iron crown sits on its hood, and it wears rusted armour over dark robes. Its right arm holds the long sword high above the crown, at the top of a downward cut. Its left arm is stretched toward the lens, the skeletal hand open, the long bone fingers hooked to seize.
2. Centre, the nearest and the largest: the lantern-bearer (image 3). A ragged grey veil hangs over its hood. Its left arm thrusts the iron lantern out toward the lens at full reach, so that the lantern is the nearest thing to the camera. Its right arm is swept out wide to the side with the sickle, the hooked blade turned forward. A ring of large keys hangs at its left hip.
3. Right, further back: the reaper (image 4). It dives at the lens head first at a steep slant: the pointed black hood is the lowest and foremost part of it, and the body and the ribbon hems trail up and away behind. Both bone hands grip the scythe, wound up to one side for one sweeping cut. The shaft of the scythe is one perfectly straight pole from end to end. Rusted chains are wound round its wrists and waist, as in image 4.

What you add, to make it one real scene instead of a collage:
- {LIGHT} The lantern gives a small pool of pale blue light that falls on the lantern-bearer's own arm, veil and robes and touches nothing far from it. Inside each hood there are two small pale-blue points of light and no face, only darkness. Nothing else glows.
- Ground: only at the very bottom of the frame, a strip of bare, dark, wet earth under low mist. The wraiths hover well above it; each casts a soft shadow on the ground below it.
- Depth: the lantern-bearer is crisp, dark and contrasty; the king and the reaper are a little paler, veiled by thin mist. No lens blur anywhere.
- {PASTED} The white patch round the lantern in the sketch is a cutting mistake: in the finished picture there is no white patch, only the lantern's own soft glow.
- {BACK}

Materials stay as in the references: heavy, ragged, weathered cloth, pitted and rusted iron, old bone. The wraiths are spectres, not people: no faces, no skin, no legs, no feet; the hands are bare bone.

{NEG} No magic effects other than the lantern's light and the points of light in the hoods: no smoke trails, no auras, no sparks."""

SC3 = f"""Image 1 shows a troll, an enemy creature for a fantasy game, on white, in a lunging attack pose, as a three-quarter view. Use it for the exact creature: the same face, body, hide, gear and weapon, with the same shapes, materials, colours, moss, dents, rust and wear. Use it also for the pose.

Task: make {TASK}. It shows this same troll in this same lunge at the same instant, seen from a new place: from in front, through the eyes of its victim. Do not copy the white background or the three-quarter view of image 1.

The moment: the troll runs its victim down, and the camera is the victim. This is the last thing the victim sees. The troll is about 320 cm (10 and a half ft) tall, nearly twice the height of a person. It is in the middle of one enormous stride straight toward the lens, roaring, its club at the top of its swing, and its open hand is about to close on the camera. {FROZEN}

Camera: at a standing person's eye level, about 165 cm above the ground, close to the troll, looking up at it, with a wide-angle lens (about 20 mm), so that the reaching hand is huge and strongly foreshortened and the troll towers over the viewer. Everything is in focus.

The pose is the pose of image 1, now seen from in front:
- Its right arm (on the left side of the picture) is stretched forward and down toward the lens. The hand is wide open with the palm toward the lens and the thick fingers spread to grab. It is the nearest thing to the camera and the largest thing in the lower left part of the frame. This forearm wears the troll's only piece of armour, the dented iron arm guard strapped on with leather, as in image 1.
- Its left arm (on the right side of the picture) is swung up and back and holds the spiked tree-trunk club high above and behind its head, with the thick nailed end uppermost, at the very top of its swing.
- The head is thrust forward and low between the shoulders, in the upper middle of the frame. The mouth is stretched wide open in a roar that shows both tusks, the lower teeth and the tongue. The small eyes are fixed on the lens.
- Its right foot is planted flat far ahead, toward the camera, with the knee bent under the weight; its left leg is stretched out behind, pushing off from the toes. The huge stooped torso is pitched forward over the leading knee.
- At its left hip (on the right side of the picture) the small iron cauldron swings out on its chain from the rope belt. Stitched hide loincloth, as in image 1.

Framing: the troll fills the height of the frame and stands in the middle of it. The end of the club, the reaching hand and the leading foot are all inside the frame. There is exactly one troll, and there is no other creature and no person in the picture: the viewer is the victim.

The scene around it:
- {LIGHT} Nothing glows.
- Ground: bare, dark, wet, trampled earth with small stones, flat, running back into mist. The leading foot presses into it and breaks it: clods of mud, small stones and drops of water thrown up by the foot hang in the air, sharp and frozen. The troll casts a contact shadow on the ground.
- Low ground mist drifts round its legs. No lens blur anywhere.
- {BACK}

Materials stay as in image 1: thick grey hide with moss and lichen, pitted and rusted iron, worn leather, rope, rough wood with iron nails. The troll is a monster, not a person.

{NEG} No magic effects."""

# Take 2 of the wraith scene. Take 1 (asked to turn every wraith toward the lens) redrew the three from scratch: skull
# faces in two hoods, legs and feet on the king, the lantern and the sickle in swapped hands, another lantern, the
# scythe in one hand. That is damage to the round 13 designs, so one retake, and this one keeps the cut-outs as they are.
SC2B = f"""Image 1 is a rough layout collage: three cut-out renders of hooded wraiths pasted onto a plain grey gradient. It is the composition plan for one picture. It fixes the camera, where each wraith is in the frame, how large it is, and each wraith's pose. Images 2 to 4 show the same three wraiths one at a time, larger, on white (image 2: the crowned king; image 3: the veiled lantern-bearer; image 4: the reaper with the scythe). Use them for the exact hoods, robes, armour, gear and weapons.

Task: turn the layout into {TASK}.

Keep every wraith exactly as image 1 shows it: where it is, at that size, in that pose, facing the way it faces there, holding each thing in the hand that holds it there. Do not rearrange them, do not turn them, do not re-pose them, do not redesign them, and do not add or leave out a wraith: there are exactly three, and there is no other creature and no person in the picture.

The moment: three wraiths come down on their victim out of the mist, and the camera is the victim. Each wraith is about 210 cm (7 ft) tall and floats in the air. {FROZEN}

The three, from left to right in the frame:
1. Left, further back: the king (image 2). A spiked iron crown on its hood, rusted armour over dark teal robes. The long sword is raised in its right hand; its left bone hand reaches out; the cape and the ribbon hems stream out behind it.
2. Centre, the nearest and the largest: the lantern-bearer (image 3). A ragged grey veil hangs over its hood. The six-sided iron lantern with pale-blue glass hangs from its left hand (on the right side of the picture), held out. The sickle is in its right hand (on the left side of the picture), held out wide. A ring of large keys hangs at its left hip.
3. Right, further back: the reaper (image 4). A pointed black hood; it dives at a slant. Both bone hands grip the scythe. The shaft of the scythe is one perfectly straight pole from end to end. Rusted chains are wound round its wrists and waist.

The wraiths have no faces. Inside each hood there is only darkness and two small pale-blue points of light: no skull, no mask, no nose, no mouth, no teeth. They have no legs and no feet: below the waist there are only robes that end in long ragged ribbons, floating clear of the ground. Their hands are bare bone.

What you add, to make it one real scene instead of a collage:
- {LIGHT} The lantern gives a small pool of pale blue light that falls on the lantern-bearer's own arm, veil and robes and touches nothing far from it. Nothing else glows.
- Ground: only at the very bottom of the frame, a strip of bare, dark, wet earth under low mist. The wraiths hover well above it; each casts a soft shadow on the ground below it.
- Depth: the lantern-bearer is crisp, dark and contrasty; the king and the reaper are a little paler, veiled by thin mist. No lens blur anywhere: everything is in focus.
- {PASTED} The white patch round the lantern in image 1 is a cutting mistake: in the finished picture there is no white patch, only the lantern's own soft glow.
- {BACK}

Materials stay as in the references: heavy, ragged, weathered cloth, pitted and rusted iron, old bone.

{NEG} No magic effects other than the lantern's light and the points of light in the hoods: no smoke trails, no auras, no sparks."""

L = lambda n: os.path.join(HERE, "layout", n + "-layout.jpg")
JOBS = [
 dict(code="SC1", slug="SC1-goblin-scene", name="Goblin Scene", prompt=SC1,
      reference_paths=[L("SC1"), F["G1"], F["G2"], F["G3"], F["G4"], F["G5"]],
      references=["position sketch SC1 (make_layout14.py: the five posed goblin finals of round 13, cut out and placed by hand, nothing mirrored)",
                  "round 13 G1 Goblin Sneak posed final", "round 13 G2 Goblin Scrapper posed final", "round 13 G3 Goblin Brute posed final",
                  "round 13 G4 Goblin Bone-Wearer posed final", "round 13 G5 Goblin Thief posed final"]),
 dict(code="SC2", slug="SC2-wraith-scene", name="Wraith Scene", prompt=SC2,
      reference_paths=[L("SC2"), F["W2"], F["W3"], F["W1"]],
      references=["position sketch SC2 (make_layout14.py: the three posed wraith finals of round 13, cut out and placed by hand, nothing mirrored)",
                  "round 13 W2 Wraith King posed final", "round 13 W3 Wraith Lantern-Bearer posed final", "round 13 W1 Wraith Reaper posed final (take 2)"]),
 dict(code="SC2", slug="SC2-wraith-scene-take2", name="Wraith Scene", take=2, prompt=SC2B,
      reference_paths=[L("SC2"), F["W2"], F["W3"], F["W1"]],
      references=["position sketch SC2 (make_layout14.py: the three posed wraith finals of round 13, cut out and placed by hand, nothing mirrored)",
                  "round 13 W2 Wraith King posed final", "round 13 W3 Wraith Lantern-Bearer posed final", "round 13 W1 Wraith Reaper posed final (take 2)"]),
 dict(code="SC3", slug="SC3-troll-scene", name="Troll Scene", prompt=SC3,
      reference_paths=[F["T1"]], references=["round 13 T1 Troll posed final"]),
]
os.makedirs(os.path.join(HERE, "one"), exist_ok=True)
for j in JOBS:
    j.update(model="nano_banana_pro", aspect_ratio="16:9", gen_file=os.path.join(HERE, "gen", j["slug"]))
    for p in j["reference_paths"]: assert os.path.exists(p), p
    json.dump(j, open(os.path.join(HERE, "one", j["slug"] + ".json"), "w"), indent=1)
    print(j["code"], len(j["prompt"]), "chars,", len(j["reference_paths"]), "images")
