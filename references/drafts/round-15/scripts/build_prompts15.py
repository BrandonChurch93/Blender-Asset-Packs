#!/usr/bin/env python3
"""Round 15 (Pack 3, enemies), part 1: the new single-creature pictures and the troll scene in its own place.

Brandon, December 4, 2026, 12:46 PM Mountain Time, on the three scene first looks of round 14:
"Awesome, not bad! I especially like the troll the rocks at his feet like he actually has movement the goblins look a
bit weird the one in the middle at the very bottom and the one all the way to the left look like they're kinda out of
place the wraiths could also look a bit cooler, not just in their positioning, but they're a bit lackluster on their
design. They don't look cool enough. I do like their positioning a lot more on the second image that you had generated
for the wraiths. One thing I have an issue with is like they all have the same background. I should've been more clear
I apologize, but these are three separate scenes with their own backgrounds. I'd rather make the final reference now so
we can hand the models over to. tripo to actually sculpt them for us as a good starting point, and then in the actual
project chat that has yet to be created we will work on these sculptures and create the backgrounds that we approve
here from the next iteration"

His: keep the troll and the rocks at its feet; the goblin at the bottom middle (the sneak) and the goblin at the far
left (the thief) look out of place; the wraiths need a cooler design; he prefers the wraiths' positions in "the second
image" (read here as the head-on take that was sent last and marked not used); three scenes, each with its own
background; the final reference now, the creature pictures then go to Tripo.
Mine, not his words: what "cooler" means for the wraiths (two looks are drawn so that he can choose: A in black armour
with no faces and a cold blue-white light, B bare bone in grave clothes with a green ghostfire), the new poses of the
sneak and the thief, and the three places (goblins: a forest road in autumn at dusk; wraiths: the graveyard of a
ruined abbey at night; troll: an old stone bridge in a mountain gorge).

Method: anchors first. Part 1 draws each new creature alone on white, already in the pose and from the side it is seen
from in its scene, so the same picture serves Tripo and the scene. The wraiths are drawn from words alone (a redesign,
so no older picture is fed in). The two goblins are redrawn from their round 13 finals. The troll scene is the round 14
picture (which he likes) on a slightly larger canvas, so that the cut-off end of the club can be completed.
Writes one prompt file per picture into one/."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R13 = os.path.join(os.path.dirname(HERE), "round-13", "final")
T = "Fantasy RPG Enemies (Pack 3) - Round 13 "
F = {c: os.path.join(R13, T + n + " - 2100x2100.png") for c, n in [
    ("G1", "G1 Goblin Sneak"), ("G2", "G2 Goblin Scrapper"), ("G3", "G3 Goblin Brute"), ("G4", "G4 Goblin Bone-Wearer"),
    ("G5", "G5 Goblin Thief"), ("T1", "T1 Troll")]}
for p in F.values(): assert os.path.exists(p), p

# ---------------------------------------------------------------- shared blocks for the single-creature pictures
def purpose(who, top, clear):
    return (f"Purpose: the final design picture of this creature in its attack pose, and a clean input picture for an image-to-3D "
            f"tool. Square 1:1 image showing ONE figure only: {who}, complete from {top} to the lowest ends of everything that "
            f"trails from it, with its whole weapon. The whole figure is centred and fills about 80 percent of the image; there is "
            f"an even empty margin on all four sides and nothing is cropped. {clear}")
LENS = ("The camera is level with the middle of the figure and looks through a long lens, so there is no wide-angle distortion and "
        "nothing is blown up by foreshortening.")
SOLID_W = ("The pose must read clearly as a solid sculpture: the head, both arms, both hands and the whole weapon are visible. The "
           "arms are held away from the trunk, with white background showing between them and the body wherever the pose allows. "
           "No weapon and no hand crosses in front of the face or the chest. It is a frozen pose, like a cast statue: perfectly "
           "sharp, with no motion blur and no speed lines. Cloth, straps and chains are caught in mid-swing as solid, clearly "
           "shaped forms with some thickness, not as thin wisps or loose threads.")
SOLID_G = ("The pose must read clearly as a solid sculpture: both arms, both hands, both legs, both feet and the whole weapon are "
           "visible. The limbs are held away from the trunk, with white background showing between them and the body wherever the "
           "pose allows. No weapon crosses in front of the face. It is a frozen pose, like a cast statue: perfectly sharp, with no "
           "motion blur, no speed lines, no dust and no flying dirt or debris. Cloth, straps and chains are caught in mid-swing as "
           "solid, clearly shaped forms with some thickness, not as thin wisps or loose threads.")
GOAL = ("Design goal: a boss-grade enemy, the most striking and menacing version of this idea. A strong, clear silhouette that reads "
        "at a glance from far away; rich, sharp, believable detail up close; dark materials with one clear accent, its cold light. "
        "It must look dangerous and magnificent, not plain.")
WHITE = ("Background: plain flat pure white from edge to edge, with no floor, no floor line, no horizon, no gradient, no vignette, "
         "no cast shadow and no reflection; the figure hangs in empty white.")
NEG1 = ("No text, letters, numbers, labels, arrows, guide lines, grids, rulers, logos or watermarks. No second figure, no extra views, "
        "no close-ups, no extra props, no ground, no rocks, no base or stand. No blood, no gore. Original design only.")
STUDIO = ("Light: soft, even, diffuse studio light from the front and from both sides, low contrast, so every part of the figure is "
          "clearly lit, with no dark shadow areas, no hot white highlights, no rim light and no coloured light from outside.")

# ---------------------------------------------------------------- the wraiths: three roles, two looks
VIEW = {
 "king": "View: from in front. The creature comes almost straight at the camera, turned only about 15 degrees toward the right side of the picture. " + LENS,
 "lantern": "View: from straight in front: the creature comes straight at the camera. " + LENS,
 "reaper": "View: from in front. The creature comes at the camera at a slant, down from the upper right of the picture, turned about 20 degrees toward the left side of the picture. " + LENS,
}
POSE = {
 "king": ("Pose: it surges forward and down at its victim, the viewer, like a king passing sentence; the body leans forward. Its right "
          "arm (on the left side of the picture) is raised high and holds the great sword up above its head with the blade pointing up "
          "and slightly back, at the top of a downward cut. Its left arm (on the right side of the picture) reaches forward toward the "
          "viewer and a little out to the side, the hand open, the long fingers spread and hooked to seize; the hand does not cover the "
          "chest or the face. The head is lowered and its gaze is fixed on the viewer. The cloak and the long torn tails of the robes "
          "stream out behind it and to both sides."),
 "lantern": ("Pose: it glides straight at its victim, the viewer, bent forward. Its right arm (on the left side of the picture) is "
             "stretched forward toward the viewer and a little out to the side and holds the lantern out at the height of its chest, so "
             "that the lantern hangs clear of the body, beside it, and not in front of its chest or its face. Its left arm (on the right "
             "side of the picture) is swept out wide and low to the side with the reaping hook, the hooked blade turned forward, ready "
             "to rake. The head is tilted to one side and its gaze is fixed on the viewer. The veil, the robes and their long torn tails "
             "stream back and to both sides."),
 "reaper": ("Pose: it swoops down on its victim, the viewer, at a steep slant, head first. The head and the shoulders are the lowest "
            "and foremost part of it, in the lower left part of the picture; the body and the long torn tails of the robes trail up and "
            "away toward the upper right. Both hands grip the shaft of the great scythe, which is raised high above and behind it, wound "
            "up for one sweeping downward cut: the whole scythe is in the picture, the blade is uppermost, above its head, and neither "
            "the blade nor the shaft hides the head or the chest. The shaft of the scythe is one perfectly straight pole from end to "
            "end. Its gaze is fixed on the viewer."),
}
FRAME = {
 "king": ("the tip of its raised sword", "There is clear white space above the tip of the sword."),
 "lantern": ("the top of its hood", "There is clear white space round the lantern and round the blade of the reaping hook."),
 "reaper": ("the top of its scythe blade", "There is clear white space above the blade of the scythe."),
}
LOOK = {
 "A": dict(
  label="Look A: black armour, no faces, cold blue-white light",
  creature=("The creature: a wraith, the ghost of one of a cursed royal court, about 210 cm tall, gaunt, long-limbed and larger "
            "than a man. It floats: it has no legs and no feet. Below the hips its robes and its cloak hang into long, heavy, torn "
            "tails that end in the air. There is no body inside it: it is a suit of black armour and robes filled with a cold fire. "
            "No face, no skin, no bone and no flesh is visible anywhere on it. The cold fire is blue-white and shows in three places "
            "only: behind the openings of its helm or mask, in the runes of its weapon, and as a dim glow deep inside the armour "
            "where a plate is cracked. It is not a person in a costume."),
  materials=("black iron plate, forged and fluted, with a dull blue-grey sheen, its edges worn to bare steel and its surfaces "
             "engraved with fine scrollwork filled with tarnished silver; iron chain mail; heavy, frayed, torn cloth in black and deep "
             "midnight blue; dark fur; old black leather; heavy iron chain"),
  fx=("Effects are limited: the cold blue-white light behind the helm or mask, in the runes and inside the cracked plate is bright "
      "but keeps its sharp shape. It casts no rays, no haze and no halo on the white background. No flames outside the figure, no "
      "smoke, no mist, no sparks and no floating wisps."),
  king=("The king, the tallest and broadest of the three. Its head is a closed great helm of black iron, forged in one piece with a "
        "tall crown of long, sharp, uneven iron spikes, the tallest above the brow. The face of the helm is a blank plate with two "
        "narrow slanted eye slits and one narrow vertical slit below them; the cold light burns behind the slits. A ragged collar of "
        "chain mail hangs from the helm onto the shoulders. It wears a king's war armour: broad, layered shoulder plates with a "
        "ragged collar of black fur; a fluted breastplate with a worn royal crest, split by one old crack from which the dim cold "
        "light shows; plated arms; gauntlets whose long pointed finger plates are like claws. A long royal cloak of deep midnight "
        "blue with a tarnished silver border hangs from the shoulders, torn into long tails. From the waist hang long narrow plates "
        "and a skirt of chain mail over layers of black robes. Its weapon, in its right hand: a great sword about 170 cm long, with "
        "a wide dark blade notched along both edges, a groove down the middle filled with a row of angular runes that glow cold "
        "blue-white, a long cross guard with spiked ends and a heavy pommel."),
  lantern=("The lantern-bearer, the gaoler of the court: the thinnest of the three, tall and bent. Its head is hidden in a deep, wide "
           "hood of black cloth. From a spiked iron circlet round the hood hangs a veil of fine iron chain mail that covers the whole "
           "opening of the hood down to the chest; behind the links, two points of cold light. Round its neck and shoulders lies a "
           "heavy iron yoke with rings, from which dozens of iron keys and small padlocks hang on short chains. Narrow iron plates "
           "cover its forearms, and its hands are gauntlets with long pointed fingers. Long, narrow robes of black and midnight blue, "
           "torn into long tails. A wide leather belt with a great iron ring of large keys at its left hip. In its right hand, on a "
           "short thick chain: a heavy lantern of black iron, about 45 cm tall, shaped like a small prison cage with a pointed, "
           "spiked roof and barred sides; inside it burns a ball of cold blue-white fire, the brightest thing on the figure. In its "
           "left hand: a large iron reaping hook, a long, deeply curved blade with a saw-toothed inner edge on a short iron-bound "
           "grip."),
  reaper=("The reaper, the executioner of the court: lean, with very long arms. Its head is covered by a tall, pointed executioner's "
          "hood of black leather whose point is bent back. Its face is a blank mask of riveted iron with two narrow slanted eye slits "
          "and no mouth; the cold light burns behind the slits. A wide collar of iron spikes lies on its shoulders over a ragged "
          "black mantle. Under the torn robes it wears a black iron breastplate. Its arms are plated, its hands are clawed "
          "gauntlets, and both forearms are wound with heavy iron chain; a broken shackle hangs on each wrist. An hourglass in an "
          "iron frame hangs from its broad belt. Long black robes, torn into long tails, with two lengths of chain trailing among "
          "them. Its weapon, in both hands: a great war scythe, taller than itself, with a straight shaft of black wood bound with "
          "iron bands, about 240 cm long, and a huge blade like a crescent moon, about 120 cm long, with a hooked spike on its back, "
          "its edge worn bright and a row of angular runes along it that glow cold blue-white."),
 ),
 "B": dict(
  label="Look B: bare bone and grave clothes, skull faces, green ghostfire",
  creature=("The creature: a wraith, the ghost of one of a cursed royal court, about 210 cm tall, gaunt, long-limbed and larger "
            "than a man. It floats: it has no legs and no feet. Below the ribs there is nothing but robes: no pelvis, no legs, no "
            "feet. The robes hang into long, heavy, torn tails that end in the air. What is left of its body is bare bone, old, "
            "ivory-brown, cracked and pitted, with no flesh and no skin: a skull, a ribcage, long arm bones and long bone hands. It "
            "is held together by ghostfire, a cold spectral green fire that burns in both eye sockets of the skull and inside the "
            "ribcage, where it shows between the ribs wherever the robes are torn open. It wears what it was buried in. It is not a "
            "person in a costume."),
  materials=("old bone, ivory-brown, cracked and pitted; grave linen and burial shrouds in ash grey and faded black, rotted, frayed "
             "and torn; corroded bronze, green with verdigris; tarnished gold with empty gem settings; rusted iron chain; yellowed "
             "wax"),
  fx=("Effects are limited: the green ghostfire burns as small, clear tongues of fire with sharp shapes inside the eye sockets and "
      "inside the ribcage (and inside the lantern, where there is one). It throws a faint green light on the bone nearest to it "
      "and casts no rays, no haze and no halo on the white background. No flames outside the figure, no smoke, no mist, no sparks "
      "and no floating wisps."),
  king=("The king, the tallest and broadest of the three. Its head is a bare skull, long and ancient, with a cracked brow and the "
        "lower jaw hanging open over long teeth; green ghostfire burns in both eye sockets. On the skull sits a tall crown of "
        "tarnished gold with pointed, broken tips and empty gem settings. Over its shoulders lies a king's mantle of rotted, "
        "moth-eaten ermine fur, held by a heavy bronze chain of office with a large round medallion. Under it a breastplate of "
        "corroded bronze, green with verdigris, is split open down the middle, so that the ribcage shows, with the green fire "
        "burning inside it. The arm bones are bare from the elbows, with bronze arm rings; the long bone hands wear heavy gold "
        "rings. Long burial robes of faded black and ash grey with a rotted border of gold thread hang into long torn tails. Its "
        "weapon, in its right hand: an ancient king's sword about 150 cm long, with a broad blade of pitted, green-stained bronze "
        "engraved with old runes (they do not glow), a cross guard shaped like a crown and a grip bound with gold wire."),
  lantern=("The lantern-bearer, the grave-keeper of the court: the thinnest of the three, tall and bent. Its head is a skull under a "
           "thin, torn funeral veil of grey gauze that hangs from a circlet of tarnished silver down to its chest; the skull shows "
           "dimly through the veil, with green ghostfire in both eye sockets. It is wrapped in a long burial shroud of ash-grey "
           "linen, knotted and torn, open over the ribs so that the green fire inside the ribcage shows. On its shoulders and along "
           "its collar stand a dozen stubs of yellowed candles in pools of melted wax that has run down the cloth; each candle "
           "burns with one small green flame. The arm bones and the long bone hands are bare. A rope belt with a great ring of large "
           "rusted keys at its left hip. In its right hand, on a ring and a short chain: an old lantern of corroded bronze, about 45 "
           "cm tall, with a pointed roof and cracked horn panes; inside it burns one tall tongue of green ghostfire, the brightest "
           "thing on the figure. In its left hand: a long, thin, deeply curved reaping hook of pitted iron on a handle made of one "
           "long bone."),
  reaper=("The reaper, the executioner of the court: lean, with very long arms. Its head is a skull deep inside a huge pointed cowl, "
          "the jaw stretched wide open in a silent scream, green ghostfire in both eye sockets. The cowl and the robe are one vast "
          "burial shroud of faded black, torn open across the chest, so that the ribcage shows with the green fire burning inside "
          "it. The arm bones are bare from the elbows and wound with rusted chains and old padlocks; a broken shackle hangs on each "
          "wrist. An hourglass in a bronze frame hangs from its rope belt. The shroud hangs into long torn tails, with two lengths "
          "of chain trailing among them. Its weapon, in both bone hands: a great scythe, taller than itself, with a straight shaft "
          "of old dark wood, about 240 cm long, bound with strips of grave linen, and a huge blade like a crescent moon, about 120 "
          "cm long, pitted and notched, with a hooked spike on its back and a bright worn edge."),
 ),
}
ROLE = [("king", "1", "King", "the wraith king"), ("lantern", "2", "Lantern-Bearer", "the wraith lantern-bearer"),
        ("reaper", "3", "Reaper", "the wraith reaper")]

def wraith(look, role, who):
    L = LOOK[look]; top, clear = FRAME[role]
    return "\n\n".join([
        "One enemy creature for a fantasy game: a wraith, drawn alone. " + GOAL,
        purpose(who, top, clear),
        VIEW[role],
        POSE[role],
        SOLID_W,
        L["creature"],
        "This individual: " + L[role] + " Nothing else is added.",
        f"Rendering: a finished 3D game character model in a high-end real-time engine, with physically based materials: {L['materials']}; "
        "crisp fine detail. Not a drawing: no ink outlines, no cel shading, no painterly brush marks. " + STUDIO + " " + L["fx"],
        WHITE,
        NEG1,
    ])

# ---------------------------------------------------------------- the two goblins that looked out of place, in new poses
GOB = ("The creature: a goblin, a small monster about 90 cm tall. It is squat and hunched, with a head too large for its body, "
       "enormous bat-like pointed ears that stick out sideways with notched edges and pinkish insides, a low heavy brow, small "
       "orange eyes that are glossy like wet glass (they do not glow), a very wide mouth with crooked, yellowed needle teeth, long "
       "sinewy arms, big hands with dark claws, short bowed legs and broad clawed feet. Leathery swamp-green skin with yellowish "
       "warts. No hair and no tail. It is a monster, not a small human, a child or a cute cartoon character.")
def goblin(who, top, clear, view, pose, gear, face):
    return "\n\n".join([
        "Image 1 is the design reference: one goblin, an enemy creature for a fantasy game, on white, in an earlier pose. Draw this "
        "exact individual again: the same face, the same body, the same skin, the same outfit, gear and weapon, with the same "
        "shapes, materials, colours, holes, rust and wear. Only the pose and the view change, as described here. Do not copy the "
        "pose or the view of image 1.",
        purpose(who, top, clear),
        view + " " + LENS,
        pose,
        SOLID_G,
        GOB,
        gear,
        face,
        "Rendering: a finished 3D game character model in a high-end real-time engine, with physically based materials: leathery "
        "skin with pores, wrinkles, warts and scars, wet gums and teeth, pitted and rusted iron, worn leather, coarse cloth, crisp "
        "fine detail. Not a drawing: no ink outlines, no cel shading, no painterly brush marks. " + STUDIO +
        " Effects are off: nothing glows; no smoke, mist, dust or particles.",
        WHITE,
        NEG1,
    ])

G1 = goblin(
    "the goblin sneak", "the tips of its ears and its raised blade",
    "There is clear white space round the raised stiletto.",
    "View: from in front and a little from below. The creature comes at the camera at a slant, down from the upper right of the "
    "picture, turned about 20 degrees toward the left side of the picture.",
    "Pose: it has jumped down from a branch above the road and is caught in the air, dropping onto its victim, the viewer. It falls "
    "at a slant, head first, like a diving bat: the head and the reaching hand are the lowest and foremost part of it, in the lower "
    "left part of the picture, and the legs trail up behind it toward the upper right, knees bent, clawed toes spread. Its right "
    "arm (on the left side of the picture) is stretched down and forward toward the viewer, the hand open and the claws spread to "
    "grab. Its left arm (on the right side of the picture) is raised high and drawn back, the stiletto gripped point-down in the "
    "fist, at the top of a downward stab. The hood is up, with both big ears sticking out of it. The ragged cloak is blown up and "
    "open behind it by the fall, spread like two torn wings. The mouth is open in a hiss and its eyes are fixed on the viewer.",
    "Its gear (keep exactly as in image 1): a ragged hooded cloak of mud-brown stitched sackcloth with holes worn in it, hood up, "
    "the two big ears sticking out at the sides of the hood; under it a ragged brown loincloth held by a rope belt knotted in "
    "front, with two small leather pouches on the hips. In its left hand a long, thin, rusty stiletto dagger. Nothing else is "
    "added and nothing is left out. It is the thinnest of its pack, wiry and long-armed.",
    "Face (keep as in image 1): a narrow, gaunt, pinched face under the hood, clearly lit: hollow cheeks, a long, thin, sharply "
    "pointed nose, a narrow pointed chin, eyes narrowed to cruel slits, lips drawn back in a hiss over small, even, needle-fine "
    "teeth.")
G5 = goblin(
    "the goblin thief", "the tips of its ears", "There is clear white space round both daggers.",
    "View: from in front. The creature comes almost straight at the camera, turned only about 15 degrees toward the right side of "
    "the picture.",
    "Pose: it sprints flat out straight at its victim, the viewer, caught in mid-stride. The body is low and pitched far forward. "
    "One foot has just come down ahead with the knee bent; the other leg is kicked up behind, clear of the ground. Its right arm "
    "(on the left side of the picture) is stretched forward and a little out to the side, thrusting one dagger at the viewer point "
    "first. Its left arm (on the right side of the picture) is cocked back beside its head with the other dagger held point-down "
    "in the fist, ready to stab. The head is up and thrust forward, its eyes fixed on the viewer, its mouth pulled wide in a nasty "
    "grin that shows the teeth. The tails of the velvet doublet, the hanging sleeves and the gold chains fly back.",
    "Its gear (keep exactly as in image 1): a stolen nobleman's doublet of faded wine-red velvet, far too large, with brass buttons "
    "down the front, split hanging sleeves and cream linen cuffs; a wide brown leather belt with a big brass buckle; two tarnished "
    "gold chains round its neck and a gold ring in one ear. In each hand a slim, fine steel dagger with a narrow straight blade "
    "and a small cross guard. Nothing else is added and nothing is left out.",
    "Face (keep as in image 1, with a fiercer expression): a sly, clever face with a long, sharp, upturned nose and high "
    "cheekbones, as wrinkled, warty and leathery as the rest of its pack.")

# ---------------------------------------------------------------- the troll scene in its own place
SC7 = """Image 1 is a finished picture of a troll charging at the viewer. It has been placed on a slightly larger canvas: the plain grey band above it and the plain grey bands on both sides are empty space to be filled. Image 2 shows the same troll alone on white, with its whole club.

Task: make ONE finished picture: a wide 16:9 frame of a single frozen moment in a fantasy game, rendered like a high-end real-time engine cinematic. It is the picture of image 1 with the same troll, the same pose, the same instant and the same camera, now in a real place, and with the whole club inside the frame.

Keep exactly as in image 1: the troll itself (its face, body, hide, moss and gear), its pose, the huge open hand that reaches for the lens, the arm guard on that forearm, the roar, the hide kilt, the cauldron and the chain at its hip, its place and its size in the frame, and the burst of broken stones, clods of earth and grit that its leading foot throws into the air, every piece where it is, sharp and frozen. Do not redesign, re-pose, move, turn or resize the troll, and do not remove the flying stones.

Complete the club. In image 1 the thick end of the club runs off the top of the picture. In the finished picture the whole club is inside the frame: its splintered thick end, bound with two rusted iron bands and studded with big square iron nails, as image 2 shows it, with clear sky above it.

Replace the grey mist, the empty grey bands and the bare ground with this place: an ancient stone bridge high in a mountain gorge. The viewer stands on the bridge, and the troll charges along it straight at the viewer.
- The bridge: a causeway of huge, worn, grey stone blocks, about 5 metres wide, that runs straight back from the camera to the far cliff, with low, broken parapet walls on both sides, moss and tufts of grass in the joints and shallow puddles. Where the troll's leading foot comes down the paving breaks: the flying stones and earth of image 1 are pieces of this paving, and cracks run out from the foot.
- Round it: on both sides the gorge falls away into mist. Steep grey cliffs with dark pines on their ledges rise on the left and on the right. Far off on the left a thin white waterfall drops into the gorge. At the far end of the bridge, behind the troll and small with distance, the black mouth of a cave opens in the cliff.
- Sky and light: cold grey daylight under heavy cloud. The light on the troll comes from above and from behind the camera's left shoulder, as in image 1. Behind the troll, pale cloud drifts through the gorge, so that its dark shape stands out clearly against it, with a faint cold rim of light along its outline. Nothing glows.
- Colours: cold greys, slate blue, dark pine green and moss green. No warm sunset colours.

There is exactly one troll, and there is no other creature and no person in the picture: the viewer is the victim. Everything is in focus: no lens blur anywhere.

No blood, no gore, no wounds. No motion blur, no speed lines, no fire, no lightning, no rain. No magic effects. No text, letters, numbers, logos, watermarks, frames or borders: the finished picture fills the whole frame, with no grey bands left."""

PAD = os.path.join(HERE, "layout", "SC7-troll-canvas.jpg")
JOBS = []
for look in "AB":
    for role, n, name, who in ROLE:
        JOBS.append(dict(code=f"W{look}{n}", slug=f"W{look}{n}-{role}", name=f"Wraith {name}, {LOOK[look]['label'].split(':')[0]}",
                         look=LOOK[look]["label"], prompt=wraith(look, role, who), reference_paths=[], references=[], aspect_ratio="1:1"))
JOBS += [
 dict(code="G1", slug="G1-sneak-dive", name="Goblin Sneak (new pose)", prompt=G1, reference_paths=[F["G1"]],
      references=["round 13 G1 Goblin Sneak posed final"], aspect_ratio="1:1"),
 dict(code="G5", slug="G5-thief-sprint", name="Goblin Thief (new pose)", prompt=G5, reference_paths=[F["G5"]],
      references=["round 13 G5 Goblin Thief posed final"], aspect_ratio="1:1"),
 dict(code="SC7", slug="SC7-troll-scene", name="Troll Scene", prompt=SC7, reference_paths=[PAD, F["T1"]],
      references=["round 14 SC3 troll scene at 86 percent on a 2752x1536 canvas, grey bands above and at the sides (make_canvas15.py)",
                  "round 13 T1 Troll posed final"], aspect_ratio="16:9"),
]
os.makedirs(os.path.join(HERE, "one"), exist_ok=True)
for j in JOBS:
    j.update(model="nano_banana_pro", gen_file=os.path.join(HERE, "gen", j["slug"]))
    json.dump(j, open(os.path.join(HERE, "one", j["slug"] + ".json"), "w"), indent=1)
    print(j["code"], j["slug"], len(j["prompt"]), "chars,", len(j["reference_paths"]), "images")
