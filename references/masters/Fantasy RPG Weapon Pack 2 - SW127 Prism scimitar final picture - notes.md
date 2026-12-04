# S4 SW127 Prism scimitar: notes on the final picture

Not approved yet. Made December 3, 2026 (Mountain Time) by the Building chat with the recipe in `PLAN.md`.

- Full size: `full/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 2160x3840.png`
- Reduced: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 1181x2100.jpg`
- Prompt and section record: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - prompt.txt`
- Close-up it was made from: `references/drafts/round-5/clean/SW127 - Prism scimitar close-up sheet.jpg`

## What was unclear in the close-up, and my reading

1. The pearls along the back. In the close-up every pearl carries a coarse glitter speckle. Reading (the lead's, STATED): smooth round pearls. The round-5 text for this pick says "a row of pearls", and the speckle is coarse rendering of the close-up, not a design feature. All 28 pearls in the final are smooth and glossy with one soft highlight. Count, place and size are as drawn.
2. The blade. The close-up shows a pale, milky, frosted crystal with crisp white facet edges and the rainbow lying inside it; the grey ground does not show through. The picture tool kept reading it as see-through glass or, when told it was solid, as matt stone. Reading: solid frosted crystal with polished facets, as light as in the close-up. No take of the tip held this look, so in the tip the join now keeps the close-up's own pixels wherever they are crisper than the take; see "How the tip was joined" and "Faults left".
3. The dotted grain on the facets of the tip in the close-up (rows of small pale dots). Reading: coarse rendering of the frosted surface, not a pattern; the takes drew a plain frosted surface there. Because the tip now keeps the close-up's own pixels where they are crisper, the rows of small pale dots are back on the narrow facets along the back of the tip (about x 1225 to 1350, y 230 to 640, read off the 3x views) and a few tiny white dots show on two facets of the tip (one cluster near x 1180, y 245, read off the 5x view). They are the close-up's own and read as fine glitter inside the crystal, not as an added effect.
4. The dark line round each pearl and round the wing in the close-up. Reading: drawn outline, not a part. In the final each pearl sits in the rose-gold channel without a ring round it, and the wing's edge is a soft pink shade.
5. The grip ribbon. Smooth satin with one row of white stitching along each edge in the close-up. Two takes put a woven texture or a leather grain on it; the take used keeps it smooth (see below).
6. The dark marks under the right lobe of the bottom heart crystal (base x 1088 to 1136, y 3683 to 3687). In the final they are a thin dark line that hugs the crystal's edge at x 1101 to 1133, y 3683 to 3685, and reads as the crystal's dark outline, not as a floor shadow. No floor shadow and no floor reflection came back.

## Same as the close-up

- Outline match 99.3% (MEASURED).
- Parts counted in both pictures: pearls along the back 28 (MEASURED: each of the 28 pearl centres of the base, y 794 to 2374, has a pearl in the final); pink heart crystal in a rose-gold heart frame 1; white wing 1, with 4 short front feathers and 4 longer back feathers; crescent guard 1; collars on the grip 2; ribbon bands seen across the front of the grip 3, stitched along both edges; bow 1 with 2 tails; clear heart crystal at the bottom 1 (MEASURED by eye at full size). The facets of the blade were compared one by one in sections 2 and 3, not counted.
- Rainbow in the blade: pink, peach, gold, mint, sky blue, violet from the edge to the back, same order and place (MEASURED by eye).
- Sections: 4; takes rendered: 21 (section 1: 8, section 2: 5, section 3: 3, section 4: 5). Sections 2, 3 and 4 pass: fit 0.991 to 0.998, colour drift 4.1 to 6.3 (limit 6.5), changed area 0.00% (MEASURED). Section 1 failed its own measure; see "How the tip was joined" and "Faults left".
- Takes used: section 1 take 6, section 2 take 5, section 3 take 3, section 4 take 5. Section 2 take 5 and section 4 take 5 were chosen by eye over takes the measure ranks a little truer (section 2 take 3 kept the speckled pearls; section 4 take 2 had a woven ribbon).
- Sharpness 1.06 times the enlarged close-up (MEASURED). It is low because the glitter speckle of the 28 pearls, which the measure counts as fine detail, is gone, and because section 4's used take adds little surface detail.
- Ground: flat grey outside the weapon; the join reports 0 stray pixels (MEASURED).
- No glow, sparkle, haze, floor shadow or floor reflection in the final (MEASURED by eye at full size).

## How the tip was joined

- Section 1 (the tip of the blade, y 153 to about 1170) still fails its own measure after 8 takes. The take used, take 6, measures fit 0.974 (limit 0.975), colour drift 19.3 (limit 6.5), changed area 0.94% (limit 0.3%) (MEASURED). Why: every take changed the look of the clear blade. Takes 1, 3, 4 and 5 made it dark or see-through glass; take 2 turned and enlarged the weapon; take 7 made it matt with soft, blurred facets; take 8 made it flat white with thin drawn lines; take 6, the truest, kept the shape and the facet edges but made the tip paler and more evenly frosted and lost the bright streak on the back facet. Takes stay 21; no more were rendered.
- For that reason the tip is now the close-up's own pixels wherever they are crisper than the take. Share: the close-up's pixels stay on 10.97% of the weapon in view of section 1, and on none of sections 2, 3 and 4 (MEASURED, from the join's record). Where: in the tip from the point down to y 760, and along the cutting edge x 600 to 1000 down to y 900; pearls 1 and 2 are left out and are the take's smooth pearls. Against the picture published before (commit 5215803), more than 2 levels changed on 78% of the weapon at y 150 to 250, 67% at 250 to 350, 72% at 350 to 450, 63% at 450 to 550, 55% at 550 to 650, 41% at 650 to 750, 22% at 750 to 850, 13% at 850 to 950 and 0% from y 950 down; the lowest changed row is y 932; from row 1050 down 1 pixel differs, by 1 level (MEASURED).
- Join settings in one line (read from `weapons.json`; what each does is STATED by the lead, who set them): `agree` 95, `tone_sigma` 4, `keep_crisp` with `k` 1.2 in the boxes x 0 to 2160, y 0 to 760 and x 600 to 1000, y 760 to 900, `tone_soft` 40, `edge` 5: the tone step is taken inside the tip and faded out over about 100 px; not within 5 px of the outline; pearls 1 and 2 left out.
- Beside the outline (5 px) the picture is joined as the plain recipe joins it, so the white rim line there is the take's, as it was in 5215803. Brightest value within 8 px inside the outline, median per band, this picture against 5215803 (MEASURED): left edge per 60 rows from y 180: 230 (230), 230 (230), 249 (250), 246 (246), 241 (236), 248 (243), 250 (250), 249 (249), 249 (251), 247 (250), 248 (245), 248 (246); right edge per 90 rows from y 160: 237 (237), 233 (233), 233 (233), 244 (244), 243 (241), 240 (240). Nowhere more than 3 below 5215803.
- What this gave, close-up / 5215803 / this picture (MEASURED with my own measure): the bright streak on the narrow facet along the back of the tip, x 1200 to 1240, y 280 to 410, is back: edge strength there 3.78 / 1.92 / 3.41, mean difference to the close-up 7.7 before, 1.2 now. The two facets of the tip, x 990 to 1109, y 287 to 486: mean difference to the close-up 2.5 before, 1.9 now. The pink facet along the cutting edge, x 800 to 900, y 640 to 820: edge strength 4.45 / 3.56 / 4.06, mean difference 3.8 before, 1.5 now. Contrast of the facet lines in the tip 34.4 / 16.1 / 21.4. Whole tip above y 900, mean difference to the close-up 6.5 before, 3.5 now.
- Pearls: the first three pearls measure the same fine grain as in 5215803 (1.7, 1.7, 1.7; close-up 6.3, 7.5, 10.5); inside the discs of pearls 1 to 5 the largest difference to 5215803 is 0, 0, 1, 0, 0 levels; pearls 4 to 28 are pixel for pixel those of 5215803 (MEASURED).

## Faults left

All are in the tip, and all lie where the 5 px band beside the outline (the take's) meets the close-up's pixels inside it. Views: base | 5215803 | this picture.

- A. Upper left edge near the point, x 1120 to 1175, y 180 to 260: a soft pale strip about 3 to 4 px wide just inside the white rim line, with a small step where it ends at about x 1120, y 256. The close-up has a thin white rim line there and then the facet at once. Tone by pixel inside the outline, 3rd to 10th, x 1040 to 1140, y 180 to 300 (MEASURED): close-up 225, 218, 184, 172, 170, 171, 171, 172; this picture 215, 222, 205, 192, 187, 183, 178, 176. So the strip stands 7 to 16 levels above the facet beside it. Not seen at 1x; faint at 3x; plain at 5x.
- B. Right edge beside the bright streak, x 1290 to 1360, y 420 to 640: between the white rim line and the streak lies a soft grey strip about 2 to 3 px wide, so two fine lines run where the close-up has one (there the streak goes straight into the rim). Tone by pixel inside the outline, 3rd to 10th (MEASURED): close-up 246, 235, 232, 234, 235, 235, 235, 235; this picture 240, 238, 231, 223, 223, 227, 229, 231. A dip of 8 levels; the close-up has 3. At 1x it is a hairline beside the streak that I find only when I look for it; seen at 3x; plain at 5x.
- The outline's dark line. The close-up has a thin dark drawn line all along the outside of the blade's outline; the final has almost none (rows with a dark line: right edge y 160 to 690, close-up 412 of 530, final 0; left edge y 200 to 760, close-up 303 of 560, final 81, MEASURED with my measure, darker than 85). Read as drawn outline, as for the pearls and the wing (reading 4). One place: at x 1372, y 678 to 682, where the blade's back edge meets the tip of the rose-gold frame, the final is darker than 5215803 (darkest 72 against 94; close-up 35, MEASURED). At 4x it reads as the dark outline of the frame's tip, as the close-up has it, not as a spot.
- Grain on the grey facet of the tip, x 950 to 1120, y 395 to 560: the frosted grain is a little coarser than in the close-up. Fine grain, close-up / 5215803 / this picture (MEASURED): upper part (x 1010 to 1070, y 410 to 470) 0.94 / 1.27 / 1.71; lower left (x 975 to 1010, y 500 to 540) 1.93 / 1.68 / 2.52. At 3x it reads as the same frosted look as in 5215803, with no patch edge.
- On the grey facet by the cutting edge, x 880 to 920, y 850 to 1000, the tone of the close-up's pixels fades into the take's: against 5215803 the facet is 4.8 to 6.4 levels darker at y 850 to 900 and less than 1 level from y 930 down; the largest change over 15 rows is 6.0, the same as in the close-up (5215803: 3.8) (MEASURED). No smudge or edge is seen at 2x.
- Of the two faults named for 5215803: the lost streak on the back facet is mended (above); the paler facets along the cutting edge and on the tip are nearer the close-up (numbers above) but not equal to it: where the take's pixels stay, the tip is still a little more evenly frosted than the close-up. The grey ground does not show through.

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
