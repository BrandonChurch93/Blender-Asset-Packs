"""Compose the prompts for one weapon from its own settings file and write them back into that file.
  python3 prompts.py CODE        reads and writes mw/views/prompts/<CODE>.json (made with defaults if missing)

You edit only these fields of prompts/<CODE>.json, then run this again:
  "own":       optional sentences for the generic prompt: which parts are flat (seen edge-on, thin) and which are round (keep their width)
  "variants":  {"side2": {"what": "a war axe whose head is a carousel horse's head", "shows": "The camera stands ... What this view shows: ..."}}
               a described prompt for a deep or one-sided head: "shows" says where the camera stands, what is seen from top to bottom,
               what is hidden, and "There is exactly one ...". Add a new key for each new wording; never change one that has been sent.
The composed texts are under "prompts": "side" (camera 90 degrees to the right), "side_left" (to the left), and one per variant. Send them unchanged. Keys already under "prompts" that this script does not compose are kept.
Shared script: only the tools' owner edits it."""
import json, os, sys
V = '/home/user/workspace/mw/views/'
COMMON_END = ("Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; "
  "nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; "
  "not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. "
  "Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. "
  "No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.")
SIDE = ("Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. "
  "Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the {dir} "
  "around the weapon's vertical long axis and now looks at the weapon exactly from its {dir}-hand side. No perspective, no tilt, "
  "no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. "
  "The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, "
  "its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. "
  "Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. {own} ")
SIDE2 = ("Image 1 shows one fantasy weapon from the front: {what}. It is a 3D game model on a plain grey background, drawn without perspective. "
  "Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic "
  "SIDE VIEW for a 3D modeller's turnaround sheet. {shows} No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle "
  "of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, "
  "its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. ")
def compose(S):
    P = S.setdefault('prompts', {})
    P['side'] = SIDE.format(dir='right', own=S.get('own', '').strip()) + COMMON_END          # camera 90 degrees to the right
    P['side_left'] = SIDE.format(dir='left', own=S.get('own', '').strip()) + COMMON_END      # camera 90 degrees to the left
    for k, v in S.get('variants', {}).items(): P[k] = SIDE2.format(what=v['what'].strip(), shows=v['shows'].strip()) + COMMON_END
    try:
        import prompts_more; prompts_more.compose(S, P, COMMON_END)      # top view and strict front wordings
    except ImportError: pass
    return S
if __name__ == '__main__':
    code = sys.argv[1]; p = V + 'prompts/%s.json' % code; os.makedirs(V + 'prompts', exist_ok=True)
    S = json.load(open(p)) if os.path.exists(p) else {"own": "", "variants": {}}
    json.dump(compose(S), open(p, 'w'), indent=1, ensure_ascii=False); print(p, {k: len(v) for k, v in S['prompts'].items()})
