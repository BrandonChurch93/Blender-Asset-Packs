"""Bardic backgrounds, round 1: the prompts, one per picture. Writes mw/bdbg/prompts.json.

    python3 /home/user/workspace/mw/bdbg/prompts.py

Picture model: nano_banana_pro, 16:9, one take per picture. Image 1 of every call is a starting picture made in
code by bases.py (the approved weapons on a plain dark stage); the model is asked to change the stage only.
Codes: BDBG1 to BDBG8 are the eight backgrounds behind the whole Bardic set; BDBG11 to BDBG18 are the same eight
behind one weapon (BDBG1 and BDBG11 are the same idea, and so on).
"""
import json

B = '/home/user/workspace/mw/bdbg/'
WEAPON = {
    'BD195': ('B1', 'Eclipse staff', 'a staff topped with a spiked sun disc that holds a crescent moon, with rows of hanging chime bars under it'),
    'BD191': ('B2', 'Pride of lions hammer', 'a war hammer whose head is a drum set between roaring golden lion faces with a flaming mane, with red tassels'),
    'BD197': ('B3', 'Cathedral bell flail', 'a flail made of a large brass bell hanging from a wooden yoke with two small golden lions, with a chain, a spiked glowing clapper and a wooden handle'),
    'BD201': ('B4', "Lion's fanfare hand cannon", "a brass hand cannon with trumpet valves, a roaring lion's head as its muzzle, a blade under the barrel and a red tassel, floating level above the floor"),
    'BD77': ('B5', 'Harp great bow', 'a great bow shaped like a carved wooden harp, with its arrow standing beside it'),
    'BD140': ('B6', 'Treble-clef great sword', 'a great sword with a brass treble clef wound round its blade and a red tassel'),
}
ORDER = ['BD195', 'BD191', 'BD197', 'BD201', 'BD77', 'BD140']
NO_NOTES = 'No musical notes, clefs or staff lines in the air.'

# The set picture of idea 3 was written after its single-weapon picture (BDBG13) came back with hard bright hoops:
# the same idea, asked for softer. BDBG13 was not made again.
SET_ONLY = {
    'Sound rings': 'darkness filled with fine drifting mist; from one point behind {M}, a series of large concentric rings of soft golden light spreads outward through the mist, like the sound of a struck bell made visible, like ripples on still water seen through fog: each ring is a soft hazy band of glow with feathered edges, scattered by the mist, not a solid hoop or a neon tube; each one wider and fainter than the one inside it, the largest dissolving before it reaches the edge of the frame; on the glossy floor matching ripples of light spread outward under {W}; tiny gold sparks hang in the mist where the rings have passed',
}

# name, the weapon of the single-weapon picture, the background (W = "the weapons" or "the weapon", M = where its middle is), the rule on notes
IDEAS = [
    ('Cathedral light', 'BD197',
     'the dark nave of a vast gothic cathedral, far behind {W} and softly out of focus: three tall pointed-arch stained-glass windows, the middle one tallest, glowing in amber, sapphire blue and ruby red, their glass made only of abstract geometric panes and tracery (no figures, no crosses, no symbols, no writing); stone columns and ribbed vaults fade into blue-black darkness at both sides. Broad shafts of warm golden light slant down from the windows through thick incense haze and fall across the floor around {W}, with fine dust motes glittering in the shafts',
     NO_NOTES),
    ('Grand stage', 'BD201',
     'a grand theatre stage: heavy deep-crimson velvet curtains drawn open at both sides of the frame and a swagged crimson valance with a plain gold fringe along the top edge, all plain cloth with no emblems; behind {W} a soft bank of warm golden haze; five warm white-gold spotlights fan down from above through the haze, their beams clearly visible, crossing behind {W}; a row of small glowing footlights along the front edge of the stage floor; flakes of gold leaf drift slowly down through the beams',
     NO_NOTES),
    ('Sound rings', 'BD191',
     'pure darkness filled with fine mist; from one point behind {M}, a series of large concentric rings of golden light expands outward through the mist, like the sound of a struck bell made visible: each ring has a thin bright leading edge and a soft glowing trail, each one wider and fainter than the one inside it, the largest running off the frame; on the glossy floor matching ripples of light spread outward under {W}; tiny gold sparks hang in the mist where the rings have passed',
     NO_NOTES),
    ('Aurora of song', 'BD140',
     'a deep midnight-blue night sky full of small stars; across the whole sky behind and above {W} flows one broad aurora made of five parallel ribbons of light, like the five lines of a music staff turned into northern lights, warm gold blending into sapphire blue, rippling in slow waves from the lower left to the upper right, with soft curtains of glow hanging down from it; a sparse scatter of small glowing golden music notes rides along the ribbons like stars; fine star dust drifts down; low mist on the floor catches the gold and blue light',
     'The only musical symbols in the air are the small notes on the aurora.'),
    ('Eclipse', 'BD195',
     'a huge total eclipse hangs in the background directly behind {M}: a perfectly black disc ringed by a blazing white-gold corona, with long fine rays and streamers of golden light reaching out across a dark indigo sky with a few faint stars; thin haze makes the rays visible, and slow motes of gold dust drift through them; {W} rim-lit in gold from behind, and the floor mirrors the ring of light',
     NO_NOTES),
    ('Great organ', 'BD191',
     'the front of a colossal pipe organ rising behind {W}: ranks of tall polished brass and pewter organ pipes of stepped heights fill the background from side to side, softly out of focus and running up out of the frame, with dark plain wood casework between the ranks (no inscriptions, no figures); warm light glows up from the foot of the pipes, narrow shafts of light fall between them through drifting haze, and gold glints run along the pipes; blue-black shadow above',
     NO_NOTES),
    ('Strings of light', 'BD77',
     'behind {W}, from the floor up out of the top of the frame, a row of about thirty tall, thin, perfectly vertical strings of golden light, evenly spaced like the strings of a giant harp, softly out of focus; several of the strings are vibrating and blur into narrow glowing spindles that shed fine sparks drifting sideways, the others are hair-thin and still; dark teal-black space with thin mist behind the strings; the floor mirrors the strings as long streaks of light',
     NO_NOTES),
    ('Hall of candles', 'BD197',
     'hundreds of small candle flames floating in the darkness behind and above {W} at many depths: most are far out of focus, soft warm discs of light; a few nearer ones are sharper, each a small plain wax candle hanging in the air with no candlestick; a faint warm haze glows around them and a few slow embers rise; the floor mirrors the flames as trembling warm streaks; deep brown-black shadows',
     NO_NOTES),
]

TAIL = ('The background elements stay behind {W} and never cover {IT}; their light may rim the edges softly, but {W} {STAY} clearly readable in {ITS} own colours. '
        'A glossy black floor mirrors {W} and the light. Photorealistic 3D render with volumetric light, the look of a high-end real-time game engine; not a drawing.\n\n'
        'Wide 16:9 frame, straight-on camera at mid-height, the same framing as image 1. {NOTES} No text, letters, numbers, runes, logos, emblems, coats of arms or watermarks anywhere. '
        'No people, characters, creatures, hands or stands.')


def set_prompt(bg, notes):
    lst = '; '.join(WEAPON[c][2] for c in ORDER)
    w = dict(W='the weapons', M='the middle of the row')
    return ('Image 1 is a 3D render of six fantasy weapons displayed in a row on a dark stage, from left to right: ' + lst + '. Use image 1 as the base. '
            'Keep all six weapons exactly as they are in image 1: the same designs, shapes, colours and materials, the same sizes, positions and order, five standing upright on the floor and the hand cannon floating level; every weapon whole and fully visible. '
            'Do not add, remove, move, merge or restyle any weapon, and put no other object in front of them.\n\n'
            'Replace only the plain dark stage around and behind them with this background, as one frame of a cinematic fantasy game trailer: ' + bg.format(**w) + '. '
            + TAIL.format(W='the weapons', IT='them', STAY='stay', ITS='their', NOTES=notes))


def one_prompt(code, bg, notes):
    w = dict(W='the weapon', M='the weapon')
    bg1 = bg.format(**w).replace('the weapon rim-lit', 'the weapon is rim-lit')
    return ('Image 1 is a 3D render of one fantasy weapon displayed in the middle of a dark stage: ' + WEAPON[code][2] + '. Use image 1 as the base. '
            'Keep the weapon exactly as it is in image 1: the same design, shapes, colours and materials, the same size, position and angle, whole and fully visible. '
            'Do not add, remove or restyle any part of it, add no second weapon, and put no other object in front of it.\n\n'
            'Replace only the plain dark stage around and behind it with this background, as one frame of a cinematic fantasy game trailer: ' + bg1 + '. '
            + TAIL.format(W='the weapon', IT='it', STAY='stays', ITS='its', NOTES=notes))


out = []
for k, (name, code, bg, notes) in enumerate(IDEAS, 1):
    out.append(dict(code='BDBG%d' % k, name=name, kind='set', weapons=ORDER, base=B + 'base/lineup.png',
                    filename=B + 'raw/BDBG%d' % k, prompt=set_prompt(SET_ONLY.get(name, bg).replace('{W} rim-lit', '{W} are rim-lit'), notes)))
for k, (name, code, bg, notes) in enumerate(IDEAS, 1):
    out.append(dict(code='BDBG%d' % (10 + k), name=name, kind='one', weapons=[code], base=B + 'base/one_%s.png' % code,
                    filename=B + 'raw/BDBG%d' % (10 + k), prompt=one_prompt(code, bg, notes)))
json.dump(dict(model='nano_banana_pro', aspect_ratio='16:9', weapon=WEAPON, pictures=out), open(B + 'prompts.json', 'w'), indent=1, ensure_ascii=False)
for p in out: print(p['code'], p['kind'], p['name'], p['weapons'] if p['kind'] == 'one' else '', len(p['prompt']))
print(); print(out[4]['prompt']); print(); print(out[12]['prompt'])
