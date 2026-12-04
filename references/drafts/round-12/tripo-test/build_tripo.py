"""Round 12, Tripo format test: one goblin (GB1, third from the left, the pot-helmet brute) drawn alone,
front, side and back in one neutral A-pose with empty hands, and its dagger on its own.
Writes one small prompt file per picture into tripo/one/. My calls, not Brandon's words: which goblin,
A-pose, empty hands, white background, three views, the look of the back (never shown in the line-up)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "ref", "GB1-goblin3-brute.jpg")          # crop of GB1 take 3
FRONT = os.path.join(HERE, "ref", "GB1-3-front.jpg")              # written after the front view is accepted

CREATURE = ("The creature (keep exactly as in the reference): a goblin about 90 cm tall, squat, wide and heavy, with a head too large "
  "for its body, enormous bat-like pointed ears that stick out sideways with notched edges and pinkish insides, a low heavy brow, "
  "small orange eyes, a flat snout, and a very wide mouth with the lips pulled back over clenched, crooked, yellowed needle teeth "
  "(jaw closed, the same expression as in the reference). Leathery swamp-green skin with yellowish warts on the shoulders and upper "
  "arms, a small pot belly, long thick arms, big hands with dark claws, short bowed legs and broad clawed feet. No hair and no tail.")

GEAR = ("Its gear (keep exactly as in the reference: same shapes, same dents, same rust): a dented dark iron cooking pot worn upside-down "
  "as a helmet, with its rolled rim, its two small side lugs and the two leather chin straps that run down past the ears; a breastplate "
  "hammered from two grey iron scrap plates with rusty edges, dents and gouges, hung from two brown leather shoulder straps and strapped "
  "round the ribs; a belt of several loops of heavy dark iron chain slung round the hips; a ragged, torn mud-brown loincloth hanging "
  "from the chain. Nothing else is added and nothing is left out.")

POSE = ("Pose: a neutral, symmetrical A-pose, the standard pose of a game character model before rigging. It stands as upright as this "
  "creature can, weight even on both feet, feet flat and a shoulder-width apart with the toes pointing forward, knees nearly straight, "
  "spine and neck straight, head level, looking straight ahead. Both arms are held straight, away from the body, pointing out to the "
  "sides and down at about 45 degrees, elbows straight, wrists straight, hands open and relaxed with the fingers slightly spread and "
  "the palms turned towards the thighs. The left and right sides mirror each other. Both hands are EMPTY: it holds no dagger, no weapon "
  "and no object of any kind.")

RENDER = ("Rendering: a finished 3D game character model in a high-end real-time engine, with physically based materials: leathery skin "
  "with pores and warts, pitted and rusted iron, worn leather, coarse cloth, crisp fine detail. Not a drawing: no ink outlines, no cel "
  "shading, no painterly brush marks. Light: soft, even, diffuse studio light from the front and from both sides, low contrast, so "
  "every part of the figure is clearly lit, with no dark shadow areas, no hot white highlights, no rim light and no coloured light. "
  "Effects are off: nothing glows, no smoke, dust or particles.")

BG = ("Background: plain flat pure white from edge to edge, with no floor line, no horizon, no gradient, no vignette, no cast shadow and "
  "no reflection; the feet simply rest on white.")

NO = ("No text, letters, numbers, labels, arrows, guide lines, grids, rulers, logos or watermarks. No second figure, no extra views, no "
  "close-ups, no props, no base or stand. No blood, no gore. Original design only.")

def frame(view):
    return ("Purpose: a clean input picture for an image-to-3D tool. Square 1:1 image showing ONE figure only: this goblin, complete from "
      "the top of its pot helmet to the claws of its feet, seen " + view + ". The camera is level with the middle of the body and looks "
      "straight at it through a long lens, so the view is flat and undistorted, as close to an orthographic elevation as a photograph "
      "can be. The figure is centred and upright and fills about 85 percent of the image height; there is an even empty margin on all "
      "four sides and nothing is cropped, including the ear tips, all fingers and all toes.")

P = {}
P["front"] = dict(images=[REF], aspect_ratio="1:1", prompt="\n\n".join([
  "Image 1 is the design reference: one goblin, an enemy creature for a fantasy game, shown in a crouching fighting stance with a dagger "
  "in its right hand. Reproduce this exact individual, with the same face, body, skin, helmet, breastplate, chain belt and loincloth, "
  "but in a new pose and view as described here. Do not copy the pose, the dagger, the grey background or the floor shadow from image 1.",
  frame("exactly from the front"),
  POSE + " There is clear white background between each arm and the body and between the two legs; no part of the figure hides another part.",
  CREATURE, GEAR, RENDER, BG, NO]))

TWO = ("Image 1 is the approved FRONT view of one goblin game character in a neutral A-pose on white: it fixes the pose, the size of the "
  "figure in the frame, the light, the white background and every detail of the design. Image 2 shows the same goblin in an earlier "
  "fighting stance and is there only as a second look at its materials and gear; do not copy its pose, its dagger or its grey background. ")

BACK_DESIGN = ("What the back shows (the front views do not show it, so follow this): the back of the upside-down iron pot, dented, with its "
  "rolled rim low on the back of the skull; the backs of the two big ears; a thick wrinkled green neck. There is NO back plate: the two "
  "brown leather shoulder straps of the breastplate come over the shoulders, cross once in an X between the shoulder blades and are "
  "riveted to the leather rib strap, which runs straight across the back with one rusty iron buckle. Between the straps the bare green "
  "back is visible: a knobbly spine, heavy shoulder blades, warts and a few old pale scars. The chain belt runs all the way round the "
  "hips, and the ragged mud-brown loincloth hangs down behind as a torn flap as long as the one in front. The backs of the arms, the "
  "open hands, the short bowed legs and the heels of the clawed feet are all visible.")

P["back"] = dict(images=[FRONT, REF], aspect_ratio="1:1", prompt="\n\n".join([
  TWO + "Draw the SAME goblin, in the SAME A-pose, at the SAME size in the frame, in the same light and on the same white background, "
  "but turned round by exactly 180 degrees, so that it is seen exactly from behind. This is the back view of a three-view model sheet; "
  "it must match image 1 like a second photograph of one unmoving statue taken from the opposite side.",
  frame("exactly from behind (its back to the camera, its face not visible)"),
  POSE + " Seen from behind, the outline is the mirror image of the front view in image 1: the same ear span, the same arm angle, the same "
  "stance. There is clear white background between each arm and the body and between the two legs.",
  BACK_DESIGN, CREATURE, GEAR, RENDER, BG, NO]))

SIDE_DESIGN = ("What the side shows: the head in pure profile facing the left edge of the image, with the low brow, the flat snout, the jutting "
  "jaw and clenched teeth, one orange eye, and one big ear seen edge-on and partly from its back, pointing towards the camera; the pot "
  "helmet in profile with one side lug and one chin strap; the breastplate seen from its edge, covering only the chest and belly, with "
  "the leather shoulder strap going over the shoulder and the rib strap running back round the body to a bare green back (there is NO "
  "back plate); the pot belly pushing out below the plate; the chain belt round the hips; the loincloth hanging in front and behind; "
  "one short bowed leg in front of the other in the same stance; the foot in profile with its claws pointing left. The near arm (its "
  "left arm) is held straight out to the side at 45 degrees exactly as in the front view, so from this side it points down and "
  "towards the camera and is seen foreshortened in front of the body; the open, empty hand hangs at hip height.")

P["side"] = dict(images=[FRONT, REF], aspect_ratio="1:1", prompt="\n\n".join([
  TWO + "Draw the SAME goblin, in the SAME A-pose, at the SAME size in the frame, in the same light and on the same white background, "
  "but turned by exactly 90 degrees, so that it is seen exactly from its left side: a pure profile, with the nose and toes pointing "
  "at the left edge of the image. This is the side view of a three-view model sheet; it must match image 1 like a second photograph "
  "of one unmoving statue taken from the side.",
  frame("exactly from its left side, in pure profile, facing the left edge of the image"),
  POSE + " The top of the helmet and the soles of the feet are at the same heights in the frame as in image 1.",
  SIDE_DESIGN, CREATURE, GEAR, RENDER, BG, NO]))

P["dagger"] = dict(images=[REF], aspect_ratio="16:9", prompt="\n\n".join([
  "Image 1 is the design reference: a goblin holding a dagger in its right hand. Draw ONLY that dagger, alone, with no hand, no arm and "
  "no creature: the same weapon, complete, as a clean input picture for an image-to-3D tool.",
  "Wide 16:9 image showing ONE object: the dagger lying exactly horizontal across the middle of the image, point to the right, pommel "
  "to the left, seen flat-on from the side of the blade (the broad face of the blade towards the camera), through a long lens with no "
  "perspective distortion. The whole dagger is in the picture and fills about 85 percent of the image width, centred, with an even "
  "empty margin; nothing is cropped.",
  "The dagger (keep the design of the reference): a short, heavy goblin stabbing dagger, about 30 cm long. A broad, thick, triangular "
  "blade of dark grey iron that tapers evenly from a wide base to a sharp point, with a low ridge down the middle, pitted and scratched, "
  "with nicks along both edges and rust in the pits; a crude round iron guard like a thick rusty disc; a short grip wrapped in dark, "
  "worn leather cord; and a rusty iron ring as the pommel. It is symmetrical about its long axis.",
  "Rendering: a finished 3D game prop in a high-end real-time engine, with physically based materials: pitted and rusted iron, worn "
  "leather, crisp fine detail. Not a drawing: no ink outlines, no cel shading, no painterly brush marks. Light: soft, even, diffuse "
  "studio light, low contrast, no dark shadow areas, no hot white highlights, no rim light. Nothing glows.",
  "Background: plain flat pure white from edge to edge, with no surface, no gradient, no vignette, no cast shadow and no reflection.",
  "No text, letters, numbers, labels, arrows, guide lines, logos or watermarks. No second object, no extra views, no hand, no sheath, "
  "no stand. No blood. Original design only."]))

# Take 2 of the side view: an edit of take 1. Take 1 showed an iron back plate that the back view does not have.
SIDE1 = os.path.join(HERE, "ref", "GB1-3-side-take1.jpg")
BACK = os.path.join(HERE, "ref", "GB1-3-back.jpg")
P["side-take2"] = dict(images=[SIDE1, BACK, FRONT], aspect_ratio="1:1", prompt="\n\n".join([
  "Image 1 is a side view of a goblin game character model on white; it is the picture to correct. Image 2 is the approved back view "
  "and image 3 the approved front view of the same model. The three pictures must be views of one and the same unmoving statue.",
  "Image 1 has ONE error: it shows an iron BACK PLATE covering the goblin's back, joined to the breastplate over the shoulder. Images 2 "
  "and 3 show the truth: the goblin wears only a FRONT breastplate, and there is no metal on its back at all. Correct image 1 so that "
  "it agrees with image 2:",
  "- Remove the iron back plate completely. Where it was, show the goblin's bare back in profile: leathery swamp-green skin, the curve "
  "of the hunched upper back and the shoulder blade, with the yellowish warts along the spine standing out as small bumps on the "
  "outline of the back.\n"
  "- The brown leather shoulder strap starts at the top corner of the front breastplate, runs up over the shoulder and then slants down "
  "across the bare back (it is one arm of the X of straps seen in image 2).\n"
  "- At the height of the lower edge of the breastplate, a brown leather strap runs from the leather side tab of the breastplate back "
  "round the ribs to the back, as in image 2.\n"
  "- The front breastplate itself stays as it is: seen from its edge, it covers only the chest and the upper belly and ends at the side "
  "of the ribcage under the armpit.",
  "Keep everything else in image 1 exactly as it is: the same pure profile facing the right edge of the image, the same pose, the same "
  "size and position of the figure in the frame, the pot helmet with its side handle and chin strap, the ear, the face and teeth, the "
  "arm and the open empty hand, the pot belly, the chain belt, the loincloth, the legs and feet, the same soft even light, and the same "
  "plain white background. Square 1:1 image, ONE figure, complete from the top of the helmet to the claws of the feet, nothing cropped.",
  RENDER, NO]))

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "one"), exist_ok=True)
    for k, v in P.items():
        d = dict(code="GB1-3-" + k, model="nano_banana_pro", aspect_ratio=v["aspect_ratio"], reference_paths=v["images"],
                 gen_file=os.path.join(HERE, "gen", "GB1-3-" + k), prompt=v["prompt"])
        json.dump(d, open(os.path.join(HERE, "one", k + ".json"), "w"), indent=1)
        print(k, len(v["prompt"]), "chars,", len(v["images"]), "reference(s)")
