import json, subprocess
P=json.load(open('prompts.json')); F=json.load(open('fidelity_wording.json')); R=json.load(open('/home/user/workspace/mw/SW127R/measures.json'))
secA=json.load(open('/home/user/workspace/mw/SW127A/sections.json')); 
fixed=secA['prompt'].replace(F['A_take2'],'{blade sentence} ')
now=subprocess.run('TZ=America/Boise date "+%B %-d, %Y, %-I:%M %p %Z"',shell=True,capture_output=True,text=True).stdout.strip()
A,B=R['A'],R['B']
def secs(x): return '; '.join(f"section {s['n']}: {s['take'].split('_',1)[1][:-4]} of {s['takes']} take(s), fit {s['fit']:.3f}, colour drift {s['drift']}, changed {s['changed_pct']}%" for s in x['sections'])
t=f"""# S4 SW127 Prism scimitar: notes on the recut blade, A and B

Not approved. Two versions for Brandon to choose from. Made {now} (Mountain Time) by the Building chat. Picture model: `nano_banana_pro` only.

## Brandon's words (December 3, 2026, 10:56 PM MT, voice-typed)

"The only one that I'd like to update updates to are the rainbows Cemeter I don't know what it's called but the carrots or cut of the blade. I wish it had more of those in it. It's a bit kind of bland. I'd like to see the blade have much more cracks and crystallization. I think it would be a lot cooler. It just looks a little bit bland to look at the other ones have so much more detail I want to complicate the blade a little bit. Also make it look a bit sharper."

Reading (STATED, the lead's): "rainbows Cemeter" is the Prism scimitar; "carrots or cut" is carats or cut, that is, facets. The crystal blade gets a new design; nothing else on the weapon changes.

## What changed

- Recut A (STATED, by eye): the blade is cut into more facets of mixed sizes, each a little lighter or darker than the next, with bright edge lines; fine bright branching cracks run inside it; a narrow bevel with a bright line runs along the cutting edge.
- Recut B (STATED, by eye): the blade is cut all over into many small facets; bright fracture planes with strong rainbow colour run through it; a few angular crystal prisms lie inside it, beside the spine. Clearly busier than A.
- MEASURED: the facet plan I drew for the model has 42 cells in A and 170 in B. UNKNOWN: the number of facets in the delivered blade and in the finished blades; I did not count them.

## What is locked and how it was kept

- Everything that is not blade crystal is the delivered picture's own pixels: the new blade was cut in through a mask of the blade (the weapon's cut-out left of the dark line along the spine and heart frame, rows 152 to 2521, {R['blade_mask_px']:,} px); every pixel outside that mask was copied from the delivered file, not rendered.
- Outline, size, place: the blade's outline in both versions is the delivered outline (the delivered cut-out sets the edge). Where a design take drew its own edge a little inside it, the gap was filled from the nearest blade pixel.
- Light, pale crystal with the six pastel bands in place: asked for in every prompt; MEASURED mean lightness of the blade (0 to 100) delivered {R['delivered_tone_L_C'][0]}, A {A['tone_L_C'][0]}, B {B['tone_L_C'][0]}; mean colour strength delivered {R['delivered_tone_L_C'][1]}, A {A['tone_L_C'][1]}, B {B['tone_L_C'][1]}.
- Effects off, no writing: asked for in every prompt; checked by eye at full size, point to guard (see Faults).
- The old treatment of the tip (`keep_crisp`) is dropped in both.

## How it was made

1. Design pass: one edit of the whole blade per version, on a 9:16 crop of the delivered picture (x 354 to 1757, y 92 to 2586; the model returned 1536x2752).
2. The design take was fitted back on the frame (MEASURED fit A 0.998, B 0.998) and cut in through the blade mask: the new base.
3. Fidelity pass: three closer sections of the blade (810x1080 px of the frame each, at x 648 y 92, x 604 y 796, x 483 y 1500), rendered again with the recipe's fixed wording and a blade sentence for the new blade, joined with a copy of the recipe's tools (`/home/user/workspace/work/recut/tools/`), then cut in through the same mask. The grip was not rendered again.

## Design takes: three per version, the third is used

- Take 1 (plain wording). A: about half again as many facets, not three times; the step was small at 1181x2100 (STATED). B: lock broken, the cutting edge was chipped into steps and a second shard stood out at the back of the point (STATED).
- Take 2 (stronger wording: "about forty facets", "well over a hundred facets", outline one unbroken curve). A: more cracks, facets still about as in take 1, large smooth areas left. B: outline held, but still few facets, and the crystal growth came out in snowflake and frost shapes, which the lead ruled out (STATED).
- Take 3 (used). The model kept the delivered blade's own few facets whatever the wording said, so I drew a facet plan on the blade first (thin light lines and a slight lightness step per cell, colours untouched; `guide.py`) and asked the model to carry it out. The facet layout is therefore mine, drawn by a script; the cracks, fracture planes and prisms are the model's.
- Wording of takes 1 and 2: `/home/user/workspace/mw/SW127R/prompts.json`.

### Design prompt, recut A (take 3), in full

{P['head3']+P['A3']+P['tail3']}

### Design prompt, recut B (take 3), in full

{P['head3']+P['B3']+P['tail3']}

## Fidelity wording, in full

Fixed wording of the recipe ({{blade sentence}} marks where the weapon's own sentence goes):

{fixed}

Blade sentence, recut A:

{F['A_take2']}

Blade sentence, recut B:

{F['B_take2']}

Section takes and why. Take 1 of every section used the old blade's wording ("opaque milky white frosted crystal, like sea glass") with the new facets named; it washed the blade out to a milky or mint slab in five of six sections (drift 16 to 31, limit 6.5). Take 2 used the blade sentences above and held. A: sections 1 and 3 retaken for that fault; section 2 passed take 1 (drift 6.1) and was retaken so that all three sections carry the same wording. B: all three retaken; section 1 (the tip) failed all three takes (take 1 with the old wording, takes 2 and 3 with the new: fit 0.975, 0.966, 0.947; drift 24.1, 32.1, 29.1; changed 2.10%, 2.50%, 8.36%; takes 2 and 3 tinted the pale facets blue or peach and lost the bright facet lines), so in B the tip down to the join with section 2 is the design take's own pixels, not a closer render. Old wording: `/home/user/workspace/mw/SW127R/fidelity_wording.json`.

## MEASURED

- Pixels that differ from the delivered picture outside the blade: A {A['differ_outside_blade']}, B {B['differ_outside_blade']}. Ground exact 110,110,112: A {A['ground_exact']}, B {B['ground_exact']}.
- Blade outline: the design take's own blade against the delivered blade, A {A['outline_match_of_design_take_pct']}%, B {B['outline_match_of_design_take_pct']}%. In the finished pictures the outline is the delivered one by construction.
- Sharpness of the blade against the delivered blade (same measure as the recipe's join, inside the blade): A {A['sharpness_vs_delivered']} times, B {B['sharpness_vs_delivered']} times. Most of that is the new facet and crack lines, not finer rendering: against its own new base the fidelity pass measures A {A['sharpness_vs_new_base']} times, B {B['sharpness_vs_new_base']} times. B's figures include the hand mend of the tip: before it B measured 4.41 times and 1.22 times; the edge-keeping filter flattened the grain beside the facet lines, which this measure counts as sharper.
- Sections, A: {secs(A)}.
- Sections, B: {secs(B)}. ("s1_base" is the base's own crop, see above.)
- Old close-up pixels in the blade: none by construction; no patch of the old picture is kept and `keep_crisp` is off. Blade pixels that happen to equal the delivered value: A {A['blade_px_same_as_delivered']}, B {B['blade_px_same_as_delivered']} of {R['blade_mask_px']:,}, scattered (largest group A 5 px, B 8 px).

## Marks that read as writing, runes or emblems

None found (STATED, by eye at full size). Named because in doubt: the branching cracks in A fork like a "Y" in several places and one near x 830, y 1830 bends like a "<"; they read as cracks.

## Hard to build in Blender now

- Facets: A's 42 or so can be real geometry; B's 170 or so thin-edged facets are better as a normal map on a simple blade than as geometry, and the bright edge lines then need their own mask.
- Cracks inside a crystal shader: they have to be modelled as thin inner planes or painted into a texture; a glass shader does not make inner fracture planes or rainbow fire by itself, and B's prisms inside the blade need a second mesh seen through the first.

## Faults left

- Both: in places the facets read as thin white lines on an even tone rather than planes with depth; B's "real depth and relief" is weak (STATED).
- B, tip (rows 152 to about 800): not rendered closer (three failing takes). Two hand mends inside B's blade, on the model's own pixels (`mendB.py`): the fine dotted grain the design take drew in the tip was smoothed with an edge-keeping filter (densest strip x 1232 to 1300, y 262 to 425), and a faint burst of short light strokes near x 940, y 1730, which read as a small sparkle, was painted over from its surround (484 px); a slight smudge is left there.
- B: where the lowest rainbow fracture meets the cutting edge (near x 790, y 2100) the design take had a notch about 15 px deep; it was filled from the neighbouring blade pixels and rendered over (STATED).
- B: the rainbow in the fracture planes is strong in colour, as asked; the blade as a whole stays pale (measure above).
- A: the delivered blade's old large facets still show under the new ones in places (STATED).
- UNKNOWN: whether Brandon reads A as enough of a step; whether B's prisms are the "crystallization" he means.
"""
open('/home/user/workspace/mw/SW127R/out/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar recut blade A and B - notes.md','w').write(t); print(len(t), now)
