#!/usr/bin/env python3
"""Round 13 (Pack 3, enemies): the frozen moment and the nine finals in their attack poses.
Made in the 3d Asset Manager chat on Brandon's words of Dec 4, 2026, 11:18 AM MT:
"Let's go with goblins, the wraiths and the troll. But I don't just want them like standing next to each other.
What I want is like basically a whole scene I wanna have them like posing like an action shot like they're coming
at you and you know it's like a snapshot of like a moment, a really intense moment then once we actually have the
assets made, I would love to generate like a background or a scene to put them on. It's still gonna be like a
frozen moment, but I think that would be a really cool showcase so step one we need to make the finalized versions
of these you can plan out what that moment looks like and then make the finalized versions of the three we will
pass that over to tripo 3d to build for us. Then we will take the models that we get from tripo and refine them
and start planning and building out that scene"

His: the three enemy types (the round 12 sheets GB1, WR1, TL1 as he saw them), the action shot coming at you,
the frozen moment, finals first, Tripo next, background later.
Mine, not his words: what the moment is (an ambush landing, seen from the victim's place), every pose, nine
creatures (5 + 3 + 1), posed statues rather than rigged characters, one picture per creature on white in the
format Tripo's help pages ask for, a front three-quarter view, four goblins given their own faces (the sheet drew
one face five times; the pot-helmet brute keeps it), wraith eyes and lantern without a halo.

Writes one prompt file per picture into one/: nine finals (1:1) and three pictures of the moment (16:9)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = lambda n: os.path.join(HERE, "ref", n + ".jpg")

# ---------------------------------------------------------------- shared blocks
def refrole(kind, face=False):
    s = ("Image 1 is the design reference: one " + kind + ", an enemy creature for a fantasy game, shown in a standing line-up pose on "
         "a grey studio background. Draw this exact individual again: the same body, the same skin, the same outfit, gear and weapon, "
         "with the same shapes, materials, colours, dents, rust and wear. Only the pose and the view change, as described here. Do not "
         "copy the standing pose, the grey background, the floor or the floor shadow from image 1.")
    if face:
        s += (" One more thing changes: its face. In image 1 this goblin shares one face with the rest of its pack; give it the face "
              "described under FACE, so that it is clearly its own individual.")
    return s

def frame(what, top, bottom):
    return ("Purpose: the final design picture of this creature in its attack pose, and a clean input picture for an image-to-3D tool. "
            "Square 1:1 image showing ONE figure only: " + what + ", complete from " + top + " to " + bottom + ", with its whole weapon. "
            "View: a front three-quarter view. The creature attacks toward a point a little to one side of the camera, so the camera sees "
            "its front and one flank at once, with the body turned about 30 to 40 degrees away from facing the camera. The camera is "
            "level with the middle of the figure and looks through a long lens, so there is no wide-angle distortion and nothing is blown "
            "up by foreshortening. The whole figure, with its weapon and everything that trails from it, is centred and fills about 85 "
            "percent of the image; there is an even empty margin on all four sides and nothing is cropped.")

def readable(limbs):
    return ("The pose must read clearly as a solid sculpture: " + limbs + " and the whole weapon are visible. The limbs are held away "
            "from the trunk, with white background showing between them and the body wherever the pose allows. The weapon does not cross "
            "in front of the face or the chest and is not hidden behind the body. It is a frozen pose, like a cast statue: perfectly "
            "sharp, with no motion blur, no speed lines, no dust and no flying dirt or debris. Cloth, straps and chains are caught in "
            "mid-swing as solid, clearly shaped forms with some thickness, not as thin wisps or loose threads.")

def render(materials, glow):
    return ("Rendering: a finished 3D game character model in a high-end real-time engine, with physically based materials: " + materials +
            ", crisp fine detail. Not a drawing: no ink outlines, no cel shading, no painterly brush marks. Light: soft, even, diffuse "
            "studio light from the front and from both sides, low contrast, so every part of the figure is clearly lit, with no dark "
            "shadow areas, no hot white highlights, no rim light and no coloured light. Effects are off: " + glow + "; no smoke, mist, "
            "dust or particles.")

BG_GROUND = ("Background: plain flat pure white from edge to edge, with no floor line, no horizon, no gradient, no vignette, no cast shadow "
             "and no reflection; the feet simply rest on white.")
BG_AIR = ("Background: plain flat pure white from edge to edge, with no floor, no floor line, no horizon, no gradient, no vignette, no cast "
          "shadow and no reflection; the figure hangs in empty white.")
NO = ("No text, letters, numbers, labels, arrows, guide lines, grids, rulers, logos or watermarks. No second figure, no extra views, no "
      "close-ups, no extra props, no ground, no rocks, no base or stand. No blood, no gore. Original design only.")
NO_GLOW = "nothing glows"

# ---------------------------------------------------------------- goblins
GOBLIN = ("The creature: a goblin, a small monster about 90 cm tall. It is squat and hunched, with a head too large for its body, enormous "
          "bat-like pointed ears that stick out sideways with notched edges and pinkish insides, a low heavy brow, small orange eyes that "
          "are glossy like wet glass (they do not glow), a very wide mouth with crooked, yellowed needle teeth, long sinewy arms, big "
          "hands with dark claws, short bowed legs and broad clawed feet. Leathery swamp-green skin with yellowish warts. No hair and no "
          "tail. It is a monster, not a small human, a child or a cute cartoon character.")
GOBLIN_MAT = "leathery skin with pores and warts, wet gums and teeth, pitted and rusted iron, worn leather, coarse cloth"
GOBLIN_LIMBS = "both arms, both hands, both legs, both feet"

G = {}
G["G1-sneak"] = dict(
    name="the sneak", who="the goblin sneak", top="the tip of its hood", bottom="the claws of its feet", air=False, face=True,
    gear=("Its gear (keep exactly as in the reference): a ragged hooded cloak of mud-brown stitched sackcloth with holes worn in it, hood "
          "up, the two big ears sticking out at the sides of the hood; under it a ragged brown loincloth held by a rope belt knotted in "
          "front, with two small leather pouches on the hips. In its right hand a long, thin, rusty stiletto dagger. Nothing else is "
          "added and nothing is left out. It is the thinnest of its pack, wiry and long-armed."),
    facetxt=("FACE (its own, different from the reference): a narrow, gaunt, pinched face under the hood, clearly lit: hollow cheeks, a "
             "long, thin, sharply pointed nose, a narrow pointed chin, eyes narrowed to cruel slits, thin lips drawn back in a tight hiss "
             "over small, even, needle-fine teeth."),
    pose=("Pose: it darts in low and fast, almost on all fours, like a rat crossing a floor. The body is pitched so far forward that the "
          "back is nearly level; the head is low and thrust out in front with the chin up, eyes on its victim. One leg is bent deep under "
          "the body with the foot flat on the ground; the other is stretched out behind, pushing off from the toes. The free left hand "
          "reaches down and forward with its claws spread, the fingertips just above the ground, like a third leg. The right hand holds "
          "the stiletto low beside the hip, drawn back, with the point aimed forward, ready to stab upward. The ragged cloak trails back "
          "along the body, lifted by its speed."))
G["G2-scrapper"] = dict(
    name="the scrapper", who="the goblin scrapper", top="the point of its raised dagger", bottom="the claws of its feet", air=True, face=True,
    gear=("Its gear (keep exactly as in the reference): a patchwork jerkin of mismatched brown boiled-leather scraps laced together with "
          "cord, with a strap across the chest and a leather belt with an iron buckle; one stolen human iron shoulder plate, rusty and far "
          "too big, strapped to its left shoulder; leather wraps wound round both wrists. In its right hand a broad dagger with a chipped, "
          "saw-toothed blade. Nothing else is added and nothing is left out. It is wiry, scarred and quick."),
    facetxt=("FACE (its own, different from the reference): a battered fighter's face: a broken nose, mashed flat and bent to one side; a "
             "pale scar that runs from the brow across one eyelid down to the lip; a short blunt jaw. Its mouth is stretched wide open in "
             "a scream, showing the dark throat, a pointed tongue and uneven teeth with two gaps where teeth were knocked out. The tip of "
             "one ear is torn off."),
    pose=("Pose: it is in the air, at the top of a leap, with both feet off the ground. The knees are pulled up high and apart in front of "
          "the belly, and the clawed feet are thrust forward with the toes spread, like a pouncing cat. The right arm is stretched straight "
          "up above the head, the saw-toothed dagger gripped point-down in the fist, at the top of a downward stab. The left arm is flung "
          "out forward and to the side, hand open, claws spread to seize. The back is arched and the head is thrown forward, screaming at "
          "its victim."))
G["G3-brute"] = dict(
    name="the brute", who="the goblin brute", top="the top of its pot helmet", bottom="the claws of its feet", air=False, face=False,
    gear=("Its gear (keep exactly as in the reference: same shapes, same dents, same rust): a dented dark iron cooking pot worn "
          "upside-down as a helmet, with its rolled rim, its two small side lugs and the two leather chin straps that run down past the "
          "ears; a breastplate hammered from two grey iron scrap plates with rusty edges, dents and gouges, hung from two brown leather "
          "shoulder straps and strapped round the ribs; a belt of several loops of heavy dark iron chain slung round the hips; a ragged, "
          "torn mud-brown loincloth hanging from the chain. In its right fist a short, heavy stabbing dagger with a broad, thick, "
          "triangular blade of pitted iron, a crude round iron guard and an iron ring for a pommel. Nothing else is added and nothing is "
          "left out. It is the widest and heaviest of its pack, with a pot belly and yellowish warts on the shoulders and upper arms."),
    facetxt=("FACE: the same face as in image 1, unchanged: a broad heavy face with a low brow, a hooked nose and a very wide mouth. Here "
             "the mouth is open in a bellow, the lips pulled back from the crooked needle teeth."),
    pose=("Pose: it charges like a battering ram, caught in mid-stride at a full run. The heavy body is pitched forward, the pot-helmeted "
          "head is lowered and the left shoulder is driven forward. The left foot is planted flat ahead with the knee bent, taking the "
          "weight; the right leg is stretched out behind, the foot just off the ground. The left arm reaches forward, the big hand open "
          "and the thick claws spread to grab. The right arm is drawn back beside the hip with the elbow bent, the heavy dagger gripped in "
          "the fist with the blade pointing forward, ready to punch upward. It bellows at its victim."))
G["G4-bonewearer"] = dict(
    name="the bone-wearer", who="the goblin bone-wearer", top="the point of its raised dagger", bottom="the claws of its feet", air=False, face=True,
    gear=("Its gear (keep exactly as in the reference): a small animal skull tied on top of its head as a cap with red cord; a shoulder "
          "mantle of grey rat pelts; a necklace of small animal bones and teeth; strips of red cloth wound round both forearms, one upper "
          "arm and one shin; a loincloth of grey fur with a small animal skull at the front and a rat's tail hanging from it. In its right "
          "hand a curved dagger of chipped black obsidian lashed to a bone handle with red cloth. Nothing else is added and nothing is "
          "left out. It is the oldest of its pack, hunched, with a bony chest and a small pot belly."),
    facetxt=("FACE (its own, different from the reference): an old, shrivelled face: deep wrinkles, sunken cheeks, heavy bags under the "
             "eyes, a long nose that droops over the upper lip, ear tips that sag a little, a few stiff white bristles on the chin. One "
             "eye is clouded milky white and blind; the other is bright orange. Grey-white ash is smeared across the brow and the "
             "cheekbones. Its mouth is wide open in a shriek, showing long, sparse, yellow-brown teeth with gaps between them."),
    pose=("Pose: it stands its ground and drives the others on. The feet are planted wide apart, the knees bent, the hunched body leaning "
          "forward from the hips. The left arm is thrust out straight in front of it at shoulder height, pointing at its victim with one "
          "long clawed finger. The right arm is raised high above its head, holding the black obsidian dagger aloft with the blade up, "
          "like a signal to attack. The head is thrust forward on its thin neck, shrieking."))
G["G5-thief"] = dict(
    name="the thief", who="the goblin thief", top="the tips of its ears", bottom="the claws of its feet", air=True, face=True,
    gear=("Its gear (keep exactly as in the reference): a stolen nobleman's doublet of faded wine-red velvet, far too large, with brass "
          "buttons down the front, split hanging sleeves and cream linen cuffs; a wide brown leather belt with a big brass buckle; two "
          "tarnished gold chains round its neck and a gold ring in one ear. In each hand a slim, fine steel dagger with a narrow straight "
          "blade and a small cross guard: the only clean, well-made blades in its pack. Nothing else is added and nothing is left out."),
    facetxt=("FACE (its own, different from the reference): a sly, smug, clever face, smoother and cleaner than the rest of its pack: a "
             "long, sharp, upturned nose, high cheekbones, heavy-lidded eyes half closed in amusement, one brow raised, and a thin, "
             "lopsided smirk pulled up at one corner of the mouth, showing a neat row of small sharp teeth."),
    pose=("Pose: it bounds in with one long, light leap, caught in the air with both feet off the ground. The leading leg is stretched "
          "far forward with the toes reaching; the trailing leg is stretched out behind; the body is low and long, like a running hare. "
          "Both arms are swept wide open to the sides and a little back, a fine dagger in each hand with the blades pointing forward, like "
          "two pincers about to snap shut on its victim. The head is up, smirking. The tails of the velvet doublet, the hanging sleeves "
          "and the gold chains fly back."))

# ---------------------------------------------------------------- wraiths
WRAITH = ("The creature: a wraith, a tall hooded shape of layered, tattered robes with nothing alive inside, about 210 cm from the top of "
          "the hood to the lowest ragged hem. It has no legs and no feet: below the waist the robes hang into long torn ribbons that end "
          "in the air, and the whole figure floats. Inside the deep hood there is only flat darkness, with two small cold pale-blue points "
          "of light where the eyes would be, and no face. The hands are long, thin and skeletal, grey withered bone, reaching out of wide "
          "ragged sleeves. It is not a person in a cloak.")
WRAITH_MAT = "old, heavy, frayed cloth, tarnished and corroded iron, rusty chain, grey withered bone"
WRAITH_LIMBS = "both arms, both skeletal hands, the hood"
W_GLOW = ("the only light is the two small pale-blue points inside the hood{lantern}, which keep their sharp shape and cast no rays, no "
          "haze and no blue halo on the white background")

W = {}
W["W1-reaper"] = dict(
    name="the reaper", who="the wraith reaper", top="the tip of its scythe", bottom="the ends of its ribbon hems", lantern="",
    gear=("Its gear (keep exactly as in the reference): a tall, sharply pointed black hood with a short ragged shoulder mantle; long "
          "narrow robes of black and charcoal with a cloth sash at the waist; rusty chains wound round both forearms and hanging in loops "
          "from the sash. In both hands a long war scythe: a long, gnarled, dark wooden shaft and a notched crescent blade of pitted iron "
          "with a small hooked spike at its back. Nothing else is added and nothing is left out."),
    pose=("Pose: it dives at its victim out of the air, head first, at a steep slant of about 45 degrees. The pointed hood and the "
          "shoulders are the lowest and foremost part of the figure, and the long body trails up and away behind them in one straight "
          "diagonal line, so that the ribbon hems are the highest and rearmost part. Both bone hands grip the shaft of the scythe and hold "
          "it drawn far back and out to one side, wound up for one great sweeping cut, with the whole shaft and the crescent blade clearly "
          "visible beside the figure against the white. The hood faces its victim. The robes, the mantle and the loose ends of the chains "
          "stream back along the line of the dive."))
W["W2-king"] = dict(
    name="the fallen king", who="the wraith king", top="the point of its raised sword", bottom="the ends of its ribbon hems", lantern="",
    gear=("Its gear (keep exactly as in the reference): a tarnished crown of iron spikes set on a deep teal hood; a corroded iron "
          "breastplate of layered plates and two spiked shoulder plates worn over the robes; rusted iron guards on both forearms; a "
          "leather belt with a long hanging strap; long robes of deep teal over charcoal, and a long ragged teal cape. In its right hand a "
          "pitted ancient long sword with a plain cross guard and a round pommel. Nothing else is added and nothing is left out. It is "
          "the tallest and broadest of the three wraiths."),
    pose=("Pose: it bears down on its victim, upright and tall, like a king passing sentence; the body leans forward about 20 degrees as "
          "it glides. The right arm is raised high, the long sword held up above the crown with the blade pointing up and slightly back, "
          "at the top of a downward cut. The left arm is stretched straight out in front at shoulder height, the skeletal hand open with "
          "the long bone fingers spread and hooked, reaching to seize. The crowned hood faces its victim. The cape and the long ribbon "
          "hems of the robes stream out behind it."))
W["W3-lantern"] = dict(
    name="the warden", who="the wraith warden", top="the top of its lantern", bottom="the ends of its ribbon hems",
    lantern=" and the cold pale-blue panes of the lantern",
    gear=("Its gear (keep exactly as in the reference): a hood covered by a long, thin, torn veil of grey gauze, held by a narrow band "
          "round the head; robes of charcoal over deep teal with a teal sash; a heavy iron ring of big old keys hanging from the sash at "
          "the hip. In its left hand a corroded six-sided iron lantern hanging from a ring, its panes lit cold pale blue from inside; in "
          "its right hand a short sickle with a curved, pitted iron blade. Nothing else is added and nothing is left out."),
    pose=("Pose: it swoops in from above on a curving path, the body tilted and twisted. The left arm is thrust up and forward, holding "
          "the lantern out at full reach in front of it, toward its victim, the lantern swinging on its ring. The right arm is swept far "
          "back and out to the side, the sickle held wide with the hooked blade turned forward, ready to rake across. The veiled hood "
          "faces its victim over the lantern arm. The veil, the sleeves and the ribbon hems stream back behind it in long solid ribbons, "
          "and the ring of keys swings out from the hip."))

# ---------------------------------------------------------------- troll
TROLL = ("The creature: a troll, a giant monster about 320 cm tall, lanky and stooped: a hunched back, arms so long that the knuckles hang "
         "at knee height, huge hands with thick cracked nails, a small head that hangs forward on a thick neck, a big drooping nose, a "
         "heavy underbite with two blunt yellowed tusks, small pale eyes deep under a stony brow, long tattered pointed ears, a sagging "
         "belly, thick bowed legs and wide flat feet. The skin looks like wet river stone, grey-green, knobbly and cracked, with patches "
         "of moss and pale lichen on the shoulders, the back and the arms. No hair. It is not a tall man: it is a huge, cruel animal that "
         "is half made of stone.")
TROLL_GEAR = ("Its gear (keep exactly as in the reference): a kilt of stitched animal hides held by a belt of thick dark rope knotted in "
              "front; a dented iron cooking cauldron and a length of rusty chain hanging from the belt at its left hip; a dented human "
              "knight's breastplate strapped to its right forearm with leather straps as an arm guard, far too small for it. Its club: an "
              "uprooted tree trunk, splintered at the thick end, bound with two rusted iron bands and studded with big square iron nails, "
              "gripped by the thin end in its left hand. Nothing else is added and nothing is left out.")
TROLL_POSE = ("Pose: it lunges at its victim in one enormous stride, roaring. The right foot is planted flat far ahead with the knee bent "
              "under the weight; the left leg is stretched out behind, pushing off from the toes; the huge stooped torso is pitched forward "
              "over the leading knee. The left arm is swung up and back, holding the tree-trunk club high above and behind its head with "
              "the thick, nailed end uppermost, at the very top of its swing, about to come smashing down. The right arm, with the "
              "breastplate arm guard, is stretched forward and down toward its victim, the huge hand wide open and the thick fingers "
              "spread to grab. The head is thrust forward and the mouth is stretched wide open in a roar, showing both tusks, the lower "
              "teeth and the tongue; the small eyes are fixed on its victim. The cauldron and the chain swing out from the belt.")
TROLL_MAT = "stone-like skin with cracks, moss and lichen, yellowed tusks and nails, stitched hide, thick rope, rusted iron, splintered wood with bark"

P = {}
for k, g in G.items():
    P[k] = dict(images=[R(k)], aspect_ratio="1:1", kind="final", name=g["name"], prompt="\n\n".join([
        refrole("goblin", g["face"]), frame(g["who"], g["top"], g["bottom"]), g["pose"],
        readable(GOBLIN_LIMBS), GOBLIN, g["gear"], g["facetxt"], render(GOBLIN_MAT, NO_GLOW), BG_AIR if g["air"] else BG_GROUND, NO]))
for k, w in W.items():
    P[k] = dict(images=[R(k)], aspect_ratio="1:1", kind="final", name=w["name"], prompt="\n\n".join([
        refrole("wraith"), frame(w["who"], w["top"], w["bottom"]), w["pose"],
        readable(WRAITH_LIMBS), WRAITH, w["gear"], render(WRAITH_MAT, W_GLOW.format(lantern=w["lantern"])), BG_AIR, NO]))
P["T1-troll"] = dict(images=[R("T1-troll")], aspect_ratio="1:1", kind="final", name="the troll", prompt="\n\n".join([
    refrole("troll"), frame("the troll", "the top of its raised club", "the soles of its feet"), TROLL_POSE,
    readable("both arms, both hands, both legs, both feet"), TROLL, TROLL_GEAR, render(TROLL_MAT, NO_GLOW), BG_GROUND, NO]))

# ---------------------------------------------------------------- the moment (plan pictures, not assets)
M_REF = ("Three reference images are attached; they fix WHO the creatures are. Image 1: five goblins in a row, from left to right the "
         "hooded sneak, the scrapper with one iron shoulder plate, the brute with a cooking pot for a helmet, the bone-wearer with a skull "
         "cap and rat furs, and the thief in a wine-red velvet doublet. Image 2: three wraiths in a row, from left to right the reaper "
         "with a scythe, the crowned king in rusted armor with a long sword, and the veiled warden with a lantern and a sickle. Image 3: "
         "the troll with its tree-trunk club. Every creature in the new picture is one of these nine individuals, with exactly its body, "
         "skin, outfit, gear and weapon from the references. Do not copy the standing poses, the line-up layout, the grey studio "
         "backgrounds or the floor shadows of the references.")
M_WHAT = ("The picture, wide 16:9 landscape: one frozen moment, the instant an ambush lands, the most intense split second of a fantasy "
          "action game. All nine creatures are caught in the middle of their attack, all coming at one victim, who is NOT shown.")
M_PLAN = ("Who is where, as seen from the victim's place:\n"
          "THE TROLL is in the middle and is by far the largest figure, about 320 cm tall and one stride from its victim. It lunges forward "
          "and roars with its mouth wide open. Its left arm holds the tree-trunk club high above and behind its head, at the top of its "
          "swing; its right arm, with the breastplate strapped to the forearm, reaches forward with the huge hand open to grab.\n"
          "THE FIVE GOBLINS are in front of the troll and round its legs, nearest the victim, small and low: each is about 90 cm tall, "
          "no taller than the troll's knee. (1) The scrapper is in the air in the middle of a leap, the nearest of all, knees pulled up, "
          "its saw-toothed dagger raised above its head, screaming. (2) The pot-helmet brute charges along the ground beside it, head and "
          "shoulder lowered, its heavy dagger low at its hip, its free hand out to grab. (3) The hooded sneak darts in on the far left, so "
          "low that it is almost on all fours, its thin stiletto held low. (4) The velvet thief bounds in from the right in one long "
          "leap, arms spread wide with a fine dagger in each hand, smirking. (5) The bone-wearer stands a step behind the others beside "
          "the troll's leg, feet wide apart, pointing at the victim with one clawed finger and holding its black dagger high, shrieking. "
          "Each goblin has its own face.\n"
          "THE THREE WRAITHS sweep in through the air above the goblins, round the troll's shoulders. Each is about two thirds of the "
          "troll's height from hood to hem; they float and have no legs. (1) The reaper dives head first from the upper left at a steep "
          "slant, its scythe drawn back in both hands. (2) The crowned king glides in upright beside the troll, its long sword raised "
          "above its crown and its other skeletal hand stretched out toward the victim. (3) The veiled warden swoops in high on the "
          "right, holding its lantern out in front of it and its sickle swept back.\n"
          "EXACTLY nine creatures appear: one troll, five goblins, three wraiths. No others, no repeated creature, no humans.")
M_CAM = {
 "M1-victims-eyes": ("Camera: the victim's own eyes. A wide-angle lens at the eye height of a standing person, about 165 cm above the ground, "
        "looking straight at the troll and tilted a little upward, so that the troll looms over the camera and its head and raised club are "
        "near the top of the image. The troll's open hand reaches toward the lens and is large in the frame, but it does not hide the "
        "troll's face. The leaping scrapper is at eye level, close, left of the centre; the other goblins are spread along the lower part "
        "of the image; the wraiths fill the upper left and the upper right. All nine creatures look straight into the lens. Deep focus: "
        "everything is sharp from the nearest goblin to the troll."),
 "M2-raised-view": ("Camera: a raised three-quarter view of the whole attack, as if the frozen moment were a diorama and the camera stood "
        "high and to one side of the victim's place, looking down at about 30 degrees through a normal lens. The victim's place is empty "
        "ground at the lower left corner of the image; all nine creatures are seen from their front and one side, rushing toward that "
        "corner. The whole group is inside the picture with a little empty ground around it. No creature completely hides another: every "
        "one can be made out from its head to its feet or hems, with its weapon. Deep focus: everything is sharp."),
 "M3-low-side-view": ("Camera: a low view from the flank, at goblin eye height, about 60 cm above the ground, looking across the attack "
        "through a normal lens. The creatures rush from the right of the image toward the left; the victim's place is just outside the "
        "left edge. In the foreground the goblins are large and close, in mid-stride and mid-leap. Behind and above them the troll towers, "
        "complete from its feet to its raised club. The wraiths stream in overhead from the upper right like dark banners. Deep focus: "
        "everything is sharp."),
}
M_PLACE = ("The place is deliberately left blank: bare, flat, dark, trampled earth with a few small stones, fading after a few metres "
           "into plain pale grey mist that fills the whole background. No trees, no rocks, no walls, no buildings, no sky, no sun and no "
           "moon. It is a neutral stage that will be replaced later.")
M_LIGHT = ("Light: soft, cool, overcast daylight from above and in front, so that every creature is clearly lit and easy to read, with a "
           "soft shadow on the ground under each one. The only lights in the scene are the small cold pale-blue points inside the three "
           "wraiths' hoods and the warden's lantern, which glows cold blue and throws a faint blue light on the cloth nearest to it. The "
           "goblins' eyes are orange and glossy; they do not glow.")
M_FROZEN = ("Time has stopped. Everything is perfectly sharp: no motion blur and no speed lines. Clods of earth, small stones and dust "
            "kicked up by the feet hang motionless in the air, and the wraiths' robes and ribbon hems hang frozen in mid-stream.")
M_LOOK = ("Rendering: finished 3D game characters in a high-end real-time game engine, like a still from an in-engine cinematic: physically "
          "based materials, as solid and real as a photograph of sculptures, with crisp detail on skin, cloth, rust and bone. It must not "
          "look like a painting, an illustration, a cartoon or anime art: no ink outlines, no drawn lines, no painterly brush marks.")
M_NO = ("No text, letters, numbers, runes, labels, logos or watermarks. No blood, no gore, no wounds. No humans, no victim, and no hands "
        "or weapons of the viewer in the frame. No magic effects, no fire, no lightning, no light rays. No picture frame and no border. "
        "Original design only.")
MREFS = [R("GROUP-goblins"), R("GROUP-wraiths"), R("T1-troll")]
for k, cam in M_CAM.items():
    P[k] = dict(images=MREFS, aspect_ratio="16:9", kind="moment", name=k, prompt="\n\n".join([
        M_REF, M_WHAT, M_PLAN, cam, M_PLACE, M_LIGHT, M_FROZEN, M_LOOK, M_NO]))

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "one"), exist_ok=True)
    for k, v in P.items():
        for f in v["images"]:
            assert os.path.exists(f), f
        d = dict(code=k, kind=v["kind"], name=v["name"], model="nano_banana_pro", aspect_ratio=v["aspect_ratio"],
                 reference_paths=v["images"], gen_file=os.path.join(HERE, "gen", k), prompt=v["prompt"])
        json.dump(d, open(os.path.join(HERE, "one", k + ".json"), "w"), indent=1)
        print(k, v["aspect_ratio"], len(v["prompt"]), "chars,", len(v["images"]), "reference(s)")
