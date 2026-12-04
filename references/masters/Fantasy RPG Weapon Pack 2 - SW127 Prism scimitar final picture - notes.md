# S4 SW127 Prism scimitar: notes on the final picture

Not approved yet. Made December 3, 2026 (Mountain Time) by the Building chat with the recipe in `PLAN.md`.

- Full size: `full/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 2160x3840.png`
- Reduced: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 1181x2100.jpg`
- Prompt and section record: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - prompt.txt`
- Close-up it was made from: `references/drafts/round-5/clean/SW127 - Prism scimitar close-up sheet.jpg`

## What was unclear in the close-up, and my reading

1. The pearls along the back. In the close-up every pearl carries a coarse glitter speckle. Reading (the lead's, STATED): smooth round pearls. The round-5 text for this pick says "a row of pearls", and the speckle is coarse rendering of the close-up, not a design feature. All 28 pearls in the final are smooth and glossy with one soft highlight. Count, place and size are as drawn.
2. The blade. The close-up shows a pale, milky, frosted crystal with crisp white facet edges and the rainbow lying inside it; the grey ground does not show through. The picture tool kept reading it as see-through glass or, when told it was solid, as matt stone. Reading: solid frosted crystal with polished facets, as light as in the close-up. See "Fault left" for the tip.
3. The dotted grain on the facets of the tip in the close-up (rows of small pale dots). Reading: coarse rendering of the frosted surface, not a pattern. The final shows a plain frosted surface there.
4. The dark line round each pearl and round the wing in the close-up. Reading: drawn outline, not a part. In the final each pearl sits in the rose-gold channel without a ring round it, and the wing's edge is a soft pink shade.
5. The grip ribbon. Smooth satin with one row of white stitching along each edge in the close-up. Two takes put a woven texture or a leather grain on it; the take used keeps it smooth (see below).
6. The dark marks under the right lobe of the bottom heart crystal (base x 1088 to 1136, y 3683 to 3687). In the final they are a thin dark line that hugs the crystal's edge at x 1101 to 1133, y 3683 to 3685, and reads as the crystal's dark outline, not as a floor shadow. No floor shadow and no floor reflection came back.

## Same as the close-up

- Outline match 99.3% (MEASURED).
- Parts counted in both pictures: pearls along the back 28 (MEASURED: each of the 28 pearl centres of the base, y 794 to 2374, has a pearl in the final); pink heart crystal in a rose-gold heart frame 1; white wing 1, with 4 short front feathers and 4 longer back feathers; crescent guard 1; collars on the grip 2; ribbon bands seen across the front of the grip 3, stitched along both edges; bow 1 with 2 tails; clear heart crystal at the bottom 1 (MEASURED by eye at full size). The facets of the blade were compared one by one in sections 2 and 3, not counted.
- Rainbow in the blade: pink, peach, gold, mint, sky blue, violet from the edge to the back, same order and place (MEASURED by eye).
- Sections: 4; takes rendered: 21 (section 1: 8, section 2: 5, section 3: 3, section 4: 5). Sections 2, 3 and 4 pass: fit 0.991 to 0.998, colour drift 4.1 to 6.3 (limit 6.5), changed area 0.00% (MEASURED). Section 1 failed; see "Fault left".
- Takes used: section 1 take 6, section 2 take 5, section 3 take 3, section 4 take 5. Section 2 take 5 and section 4 take 5 were chosen by eye over takes the measure ranks a little truer (section 2 take 3 kept the speckled pearls; section 4 take 2 had a woven ribbon).
- Sharpness 1.04 times the enlarged close-up (MEASURED). It is low because the glitter speckle of the 28 pearls, which the measure counts as fine detail, is gone, and because section 4's used take adds little surface detail.
- Ground: flat grey outside the weapon; the join reports 0 stray pixels (MEASURED).
- No glow, sparkle, haze, floor shadow or floor reflection in the final (MEASURED by eye at full size).

## Fault left

- Section 1 (the tip of the blade, y 153 to about 1170) failed after 8 takes. The take used, take 6, measures fit 0.974 (limit 0.975), colour drift 19.3 (limit 6.5), changed area 2.85% (limit 0.3%) (MEASURED). What differs from the close-up:
  - The narrow facet along the back of the tip, x 1200 to 1240, y 280 to 410: the close-up has a bright white streak of reflected light with a dark pink top there; the final has a soft pink to pale gold fade and no streak.
  - Along the cutting edge, x 822 to 878, y 664 to 801, and on two facets of the tip, x 990 to 1109, y 287 to 486: the facets are in place but paler and softer in tone than in the close-up.
  - The whole tip is a little more evenly frosted than the close-up; the white facet edges are kept and in place. The grey ground does not show through.
- What the other takes of section 1 did: takes 1, 3, 4 and 5 made the blade dark or see-through glass; take 2 turned and enlarged the weapon; take 7 made it matt with soft, blurred facets; take 8 made it flat white with thin drawn lines.

## Wording added for this weapon

Weapon wording was added with `setw.py` after the same fault came back in two takes (see-through blade; pearls turned to cut gems or metal balls). It was changed four times; the prompt record carries the wording of section 1 take 6. Which wording each take had is STATED from the order of work, not read back from a file.

- Takes 1 and 2 of every section: no weapon wording.
- Take 3 of every section, takes 4 and 5 of section 1: blade "pale, softly frosted clear crystal ... do not make it more see-through, darker, mirror-like, more strongly coloured or more faceted"; pearls stay pearls; keep place, angle and size.
- Section 1 take 6, section 2 take 4, section 4 take 4: blade "opaque milky white frosted crystal, like sea glass; it is solid and the grey ground does not show through it"; rainbow, facet edges and white edge lines stay; each pearl smooth, round, glossy, one soft highlight, no speckles, no grain; ribbon smooth satin with white stitching, grip smooth. With the ribbon sentence in it, section 2 take 4 drew a ribbon-wrapped grip on the empty ground beside the blade (fit 0.801, failed), and section 4 take 4 put sparkles inside the bottom heart crystal (rejected by eye).
- Section 1 take 7, section 2 take 5: the same without the ribbon sentence, with "add nothing beside it".
- Section 4 take 5: ribbon and grip only: smooth satin, white stitching along each edge, no woven texture, no leather grain, grip smooth, bottom heart crystal plain cut crystal with nothing floating inside it.
- Section 1 take 8: blade "solid milky white frosted crystal cut in large flat polished facets", every facet edge a crisp white line, the bright streak along the back edge of the tip named.

## Marks that read as real writing, runes or emblems

None seen. No letters, numbers or runes anywhere. The pale shapes inside the pink heart crystal are reflections of its cut and do not read as a letter or a sign. The heart, wing and bow are the set's own shapes.

## Hard to build in Blender

- The blade: one slab of frosted crystal that is light and milky, not see-through, with crisp bright facet edges and six soft colour bands lying inside it. The picture tool could not hold this look at the tip; a shader will need the same care.
- 28 pearls seated in a channel of the rose-gold back, along a curve that tightens toward the tip.
- Ribbon wound round the grip in crossing bands with a row of stitching along each edge, and a satin bow with two tails round the neck of the bottom heart crystal.
- Two heart-cut crystals: the pink one set in a heart frame at the guard, the clear one hanging free at the end.
