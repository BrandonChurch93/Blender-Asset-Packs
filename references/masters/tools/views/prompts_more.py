"""Wordings for the top view of a lying weapon and for a strict front. Called by prompts.py. Shared script: only the tools' owner edits it.
Fields in prompts/<CODE>.json:  "own_top": optional sentences for the top view;  "strict_front": {"what": "...", "shows": "..."} for a strict front."""
TOP = ("Image 1 is the side view of one fantasy weapon lying with its long axis horizontal: a 3D game model on a plain grey background, drawn without perspective. "
  "Make the orthographic TOP VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees up around the weapon's horizontal long axis "
  "and now looks straight down on the weapon from above. No perspective, no tilt, no three-quarter angle: a true plan view. The long axis stays horizontal in the middle of the picture; "
  "the end that is on the left in image 1 stays on the left, the end on the right stays on the right. The whole weapon is in frame at the same scale as image 1: "
  "its left end is at the same place across the picture as in image 1, its right end at the same place, and every part sits at the same place along the length as in image 1. "
  "Seen from above the weapon is a straight, slim shape, the same on both sides of its long axis. Parts that hang below the weapon in image 1 are underneath now and are hidden or seen end-on. "
  "Parts that stand up on top of the weapon in image 1 are seen from above, end-on. Round parts keep exactly the width they have in image 1. {own} ")
FRONT = ("Image 1 shows one fantasy weapon: {what}. It is a 3D game model on a plain grey background, seen at a slight angle. "
  "Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its strict orthographic "
  "FRONT VIEW for a 3D modeller's turnaround sheet. {shows} The camera is square-on and level: no perspective, no tilt, no three-quarter angle, nothing turned towards the camera. "
  "The long axis is vertical in the middle of the picture and the weapon is centred on it. The whole weapon is in frame at the same scale as image 1: its top end at the same height "
  "in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. ")
def compose(S, P, END):
    if 'own_top' in S: P['top'] = TOP.format(own=S['own_top'].strip()) + END
    v = S.get('strict_front')
    if v: P['front'] = FRONT.format(what=v['what'].strip(), shows=v['shows'].strip()) + END
