"""Write the prompts for the side and back views to mw/views/prompts.json. The render call sends them unchanged."""
import json
COMMON_END = ("Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; "
  "nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; "
  "not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. "
  "Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. "
  "No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.")
SIDE = ("Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. "
  "Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right "
  "around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, "
  "no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. "
  "The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, "
  "its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. "
  "Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. {own} ")
BACK = ("Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. "
  "Make the orthographic BACK VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 180 degrees "
  "around the weapon's vertical long axis and now looks at the weapon exactly from behind. No perspective, no tilt. "
  "The outline of the weapon is the exact left-right mirror image of its outline in image 1, at the same scale and the same height in the picture: "
  "what is on the left in image 1 is on the right now. The long axis stays vertical, the top stays up, every part sits at the same height as in image 1. "
  "The back carries the same design as the front, seen from behind; do not invent new ornament for the back. {own} ")
BACK_M = ("Image 1 is the front view of one fantasy weapon, already flipped left to right: a 3D game model on a plain grey background, drawn without perspective. "
  "Make the orthographic BACK VIEW of this weapon for a 3D modeller's turnaround sheet: the weapon seen exactly from behind. "
  "Seen from behind, the weapon has exactly the outline, the scale and the place in the picture that it has in image 1: keep that outline "
  "edge for edge, and show inside it the weapon's back face instead of its front face. No perspective, no tilt. "
  "The back carries the same design as the front, seen from behind; do not invent new ornament for the back. {own} ")
OWN = {
 "SW187": dict(
  side="The blade and the two wings lie in one flat plane, so from the side the blade is one thin vertical edge and the two wings are thin and lie one behind the other, "
       "as high as in image 1. The three rings round the blade are level round hoops and are as wide as in image 1. The heart crystal is seen from its side. "
       "The grip, the collars and the pearl at the bottom are round and as wide as in image 1.",
  back="The blade, the wings, the rings, the heart crystal, the wrapped grip and the pearl are all there. The strings of small pearls and the small stars wind on round the grip.",),
 "TR287": dict(
  side="The axe blade is a flat plate, so from this side it is seen edge-on as one thin vertical edge, mostly hidden behind the horse. "
       "The carousel horse's head, which looks to the right in image 1, now looks straight at the camera: its muzzle, both nostrils, both eyes and both ears are seen from the front, "
       "with the mane falling behind it and the bridle and reins with their small bells on both sides. The twisted gold pole with its ball on top, the gold collar rings, "
       "the striped grip and the bell at the bottom are round and as wide as in image 1. The ring of purple jester points with bells goes all the way round. "
       "The two ribbons still stream from the pole.",
  back="The axe blade is now on the right and the horse's head looks to the left; the horse's far side has the same bridle, reins, small bells, mane and engraving as its near side. "
       "The blade's back face has the same gold inlay of stars as its front face. The twisted pole, the ribbons, the collar rings, the ring of purple jester points with bells, "
       "the striped grip and the bell at the bottom are all there.",),
}
P = {}
for code, o in OWN.items():
    P[code] = dict(side=SIDE.format(own=o["side"]) + COMMON_END, back=BACK.format(own=o["back"]) + COMMON_END,
                   back_m=BACK_M.format(own=o["back"]) + COMMON_END)
# Second wording for a deep, one-sided weapon, written after take 1 of TR287's side view came back as the front view with a second horse head set into it.
SIDE2 = ("Image 1 shows one fantasy weapon from the front: {what}. It is a 3D game model on a plain grey background, drawn without perspective. "
  "Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic "
  "SIDE VIEW for a 3D modeller's turnaround sheet. {own} No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle "
  "of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, "
  "its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. ")
OWN2 = {"TR287": dict(what="a war axe whose head is a carousel horse's head",
  own="The camera stands exactly in front of the horse's nose, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the horse's face. "
      "What this view shows: the weapon is a slim, upright, left-right symmetrical column. In the middle, from top to bottom: the gold ball, the twisted gold pole, "
      "the horse's head seen exactly from the front (the open mouth with teeth and tongue and both nostrils in the middle, the two glowing eyes left and right, "
      "the two ears and the forelock on top, the mane falling down behind on both sides, the purple bridle with gold studs on both cheeks, the reins with small gold bells "
      "hanging down both sides), then the three gold collar rings, the ring of purple jester points with bells seen all round, the red and black pole, "
      "the purple and black striped grip, and the round gold bell at the bottom. The axe blade is a flat plate; from this side it points straight away from the camera, "
      "behind the horse, so it is NOT seen as a fan shape: at most its thin dark steel edge shows as a narrow vertical strip straight behind the pole. "
      "Do not show the fan-shaped face of the blade with its gold stars. There is exactly one horse head. The two ribbons stream from the pole.")}
for code, o in OWN2.items():
    P[code]["side2"] = SIDE2.format(what=o["what"], own=o["own"]) + COMMON_END
# Third wording: the same as side2 plus one sentence, written after take 2 put a fleur-de-lis (a real emblem) on the horse's chest.
for code in OWN2:
    P[code]["side3"] = P[code]["side2"].replace(" There is exactly one horse head.", " The engraving on the horse's chest and neck is the same small stars, "
        "curls and jester caps as in image 1; no fleur-de-lis, no coat of arms, no heraldic emblem. There is exactly one horse head.")
    assert P[code]["side3"] != P[code]["side2"]
# Back view, second wording: the same as "back" plus one sentence on spiral parts, written after both back takes of TR287
# came back with the grip's bands mirrored (a spiral keeps its direction when seen from behind).
SPIRAL = {"TR287": "Spiral parts wind the same way as in image 1, because a screw thread looks the same from every side: the purple and black bands on the grip, "
                   "the red and black bands on the pole and the twist of the gold pole slant the same way as in image 1, not mirrored. ",
          "SW187": "Spiral parts wind the same way as in image 1, because a screw thread looks the same from every side: the satin wrap on the grip and the strings of pearls "
                   "slant the same way as in image 1, not mirrored. "}
for code in SPIRAL:
    P[code]["back2"] = BACK.format(own=OWN[code]["back"]) + SPIRAL[code] + COMMON_END
# Extra test for a one-sided head (not one of the two asked views): the view from the blade's side, to read the blade's thickness,
# which the right-hand side view cannot show because the blade is behind the head there.
EDGE = {"TR287": dict(what="a war axe whose head is a carousel horse's head",
  own="The camera stands on the blade's side, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the cutting edge of the axe blade; "
      "the horse faces away from the camera. What this view shows: the weapon is a slim, upright, left-right symmetrical column. The axe blade is a flat plate that points straight "
      "at the camera, so it is seen exactly edge-on: one narrow vertical strip of dark steel in the middle of the picture, as tall as the blade is in image 1, a few times thinner than the pole is wide, "
      "with its sharp edge as a bright line down the middle and the two gold rims left and right of it. Do not show the fan-shaped face of the blade with its gold stars. "
      "Behind the blade, left and right of it, the back of the horse's head and neck: the gold and purple mane and the two ears; the horse's face is not seen. "
      "Above: the gold ball and the twisted gold pole with the two ribbons. Below: the three gold collar rings, the ring of purple jester points with bells seen all round, "
      "the red and black pole, the purple and black striped grip, and the round gold bell at the bottom. There is exactly one horse head and one blade.")}
for code in EDGE:
    P[code]["edge"] = SIDE2.format(**EDGE[code]) + COMMON_END
json.dump(P, open('/home/user/workspace/mw/views/prompts.json', 'w'), indent=1)
print({c: {k: len(v) for k, v in p.items()} for c, p in P.items()})
