"""Bardic backgrounds, round 2: two strengths of one change to BDBG4 (Aurora of song). Writes mw/bdbg2/prompts.json.

    python3 /home/user/workspace/mw/bdbg2/prompts.py

Brandon, December 4, 2026, 12:53 PM Mountain Time, on BDBG4: "I particularly like the reflections on the ground, but I
think the Aurora could probably look a little bit cooler". Read as: a more striking aurora; the floor reflections stay.
Picture model: nano_banana_pro, 16:9, one take per picture. Image 1 of both calls is BDBG4 as he picked it
(mw/bdbg/raw/BDBG4.png); the model is asked to change the aurora only.
Codes: BDBG4A is the smaller step, BDBG4B the larger.
"""
import json

B = '/home/user/workspace/mw/bdbg2/'
BASE = '/home/user/workspace/mw/bdbg/raw/BDBG4.png'

HEAD = ('Image 1 is one frame of a cinematic fantasy game trailer: six fantasy weapons stand in a row on a glossy black floor under a starry midnight-blue night sky; '
        'five parallel ribbons of gold and blue light sweep across the sky from the lower left to the upper right, with a few small glowing golden music notes and one treble clef riding on them; '
        'behind the ribbons, on the right, hangs a faint aurora. Use image 1 as the base and change only the aurora.\n\n')

KEEP = ('\n\nKeep everything else exactly as it is in image 1: all six weapons with the same designs, shapes, colours, materials, sizes, positions and order, each one whole and fully visible and still lit in its own warm colours; '
        'the five ribbons of light on the same path with the same gold and blue colours; the same small music notes and the one treble clef in the same places, with none added and none removed; '
        'the small stars; the low mist; the glossy black floor with its mirror reflections of the weapons and of the ribbons; the same framing and camera. '
        'The aurora stays behind the ribbons and the weapons and never covers a weapon. '
        'Photorealistic 3D render with volumetric light, the look of a high-end real-time game engine; not a drawing. Wide 16:9 frame. '
        'No text, letters, numbers, runes, logos, emblems or watermarks anywhere. No people, characters or creatures.')

CHANGE = {
    'BDBG4A': ('Stronger aurora',
               'Change: make the aurora stronger, so that it reads at once as northern lights. It now hangs across the whole sky behind the ribbons, from the left edge of the frame to the right edge: '
               'two tall, slowly rippling curtains of light that hang down from the upper sky like folded drapery, emerald green and teal along their lower edges, shading upward into deep blue and a little violet at the top, '
               'with fine vertical rays inside them and a soft brighter glow along their lower hems. The curtains are translucent and the stars still show through their thinner parts. '
               'The glossy floor mirrors the curtains as long soft vertical streaks of green and teal, beside the reflections that are already there.'),
    'BDBG4B': ('Aurora storm',
               'Change: turn the faint aurora into a great aurora display that dominates the sky. Several layered curtains of light sweep across the entire sky behind the ribbons in broad S-curves, from the horizon up out of the top of the frame and from the left edge to the right edge: '
               'vivid emerald green and teal in their bright folded lower hems, shading upward through electric blue into violet and magenta fringes at the top, with sharp, clearly drawn vertical rays inside every curtain, '
               'and one brighter burst of rays fanning out high in the middle of the sky. The whole sky glows with their light, yet the brightest stars still show through. '
               'The glossy floor mirrors the display strongly: the reflection fills the floor with long shimmering vertical streaks of green, teal and violet, beside the reflections that are already there.'),
}

out = [dict(code=c, name='Aurora of song', label=lab, kind='set', base=BASE, filename=B + 'raw/' + c, prompt=HEAD + chg + KEEP) for c, (lab, chg) in CHANGE.items()]
json.dump(dict(model='nano_banana_pro', aspect_ratio='16:9', base='BDBG4', pictures=out), open(B + 'prompts.json', 'w'), indent=1, ensure_ascii=False)
for p in out: print(p['code'], p['label'], len(p['prompt']))
