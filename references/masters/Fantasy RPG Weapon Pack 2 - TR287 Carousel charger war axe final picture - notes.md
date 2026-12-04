# T2 TR287 Carousel charger war axe: notes on the final picture

Approved by Brandon on December 3, 2026, 10:56 PM Mountain Time: "Everything looks great as far as the finals go." Made December 3, 2026 (Mountain Time) by the Building chat with the recipe in `PLAN.md`.

- Full size, approved: `../approved/Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe final picture - 2160x3840.png`
- Reduced: `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe final picture - 1181x2100.jpg`
- Prompt and section record: `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe final picture - prompt.txt`
- Close-up it was made from: `references/drafts/round-5/clean/TR287 - Chess-knight war axe Carousel charger close-up sheet.jpg`

## What was unclear in the close-up, and my reading

1. Between the two rein straps under the jaw the close-up showed a narrow wedge of its own paler ground (about x 1678-1717, y 1520-1610 of the full-size picture). Reading: open air between the straps. It was first kept as part of the weapon; the lead opened it by hand in the cut-out, and it now shows the flat grey ground. Section 3 was rendered again on the mended picture.
2. The glowing eye lights the eyelid and the bone round it. Reading: the weapon's own glow, so it stays. There is no haze over the ground beside the head.
3. The close-up's ground was lighter round the weapon and there was a soft shadow. Reading: effects, so they are off.
4. The steel edge of the blade has three short nicks, near (350,1215), (190,1497) and (160,1772). They are in the close-up. Reading: kept as picked, not repaired.
5. The left ribbon ends in a forked tail, and one thin gold point curls behind it. Reading: the same ribbon's twisted tail showing its gold back, not a third ribbon. Kept as picked.
6. Each bell on the reins hangs from a small ring with a pale glint in it. Reading: a small bright stone or rivet in the ring, kept as picked.
7. The pole between the collar and the grip shows slanting red and black bands. Reading: a painted pole, kept as picked.
8. The grip is banded in purple and near-black. The close-up does not say what the wrap is made of. Reading: cloth with a fine woven grain, no stitching. Two takes of the grip section drew it slimmer with a leather look (one with stitching), so one sentence was added to this weapon's wording: "The handle grip at the bottom is a plain round bar wrapped in wide slanting bands of bright purple cloth and near-black cloth with a fine woven grain and no stitching; it keeps exactly the width, the position and the band layout it has in image 1."
9. The weapon's written description is short; where it and the close-up differ, the close-up rules.

## Same as the close-up

- Outline match 99.2% (MEASURED).
- Blade edge: the strip of steel edge that was kept by hand at the cut-out is whole in the final picture. The blade's outer outline, row by row from y 980 to y 2553 (1,574 rows), differs from the cut-out's by -5 to +3 px, 0.47 px on average (MEASURED). At full size the edge is one unbroken band from the upper point to the lower point, with the three nicks of note 4 and nothing else (MEASURED by eye).
- Horse's head at full size beside the close-up: eye, brow, ear, nostril, open mouth with teeth and tongue, the bridle and every engraved figure are in the same place and shape (MEASURED by eye).
- Ribbons: 2 in both pictures, one to each side of the pole, purple face with gold edges and a gold back (MEASURED by eye at full size).
- Bells: 18 in both pictures: 10 on the reins (7 on the front strap, 3 on the back strap), 7 on the points of the collar (5 in front, 2 partly hidden behind), 1 end bell (MEASURED by eye at full size).
- Blade inlay: 3 seven-point stars (1 large, 2 smaller) and 2 small four-point stars in both pictures. Bridle: 1 round rosette and 5 studs on the cheek strap in both (MEASURED by eye at full size).
- See-through places: 8 closed openings in the final picture, each open to the exact ground. Their sizes, cut-out and final, in px: 65378/65181, 63565/62899, 32200/32073, 2151/2108, 1232/1239 (the mended wedge), 23334/23676, 4417/4308, 4786/4571. A ninth small gap of 240 px at (1697,1720) in the cut-out is joined to the outer ground in the final picture (MEASURED).
- Six sections, 12 takes rendered. Sections 1 to 5 stayed the same picture: colour drift 3.5 to 4.9 (limit 6.5), changed area 0.00% (MEASURED). Section 4 passed on its second take (take 1: fit 0.905, drift 20.2). Section 3 is one take on the mended picture; its earlier take was set aside. Section 5 has three takes because of the grip's upper end (see "Faults left"); the join uses take 2.
- Sharpness 1.42 times the enlarged close-up (MEASURED).
- Section 6 (grip and end bell) failed the measure in all three takes, on tone: every take makes the purple brighter than the close-up's (take 1 fit 0.966, drift 27.4; take 2 0.969, 24.4; take 3 0.968, 28.6; limits 0.975 and 6.5) (MEASURED). Takes 1 and 2 also changed the grip's width and material. Take 3, made with the sentence in note 8, keeps the width, the place, the band layout and the woven grain, and was chosen by eye (`usetake.py TR287 6 3`); the measure would have picked take 2. On the lead's word the join was run with `agree 95`, so that the brighter purple is not treated as a changed part: the join uses take 3's detail on the whole grip and sets its tone back to the close-up's. Purple in the middle band: close-up 65,21,67, final 73,25,74 (MEASURED). Beside the close-up at full size the grip has the same width, place and bands and reads as the same purple (MEASURED by eye). With `agree 95` the other five sections were looked over again; nothing moved (changed area 0.00%).

## Faults left

- Top of the grip, y 2655 to about 2805: a pale line 2 to 3 px wide runs along both outer edges (left edge x 1067-1081, right edge x 1239-1253, brightness 126-158 against the ground's 110), and the cloth there is softer than on the rest of the grip. Where it ends, the left outline steps inward by 4 px between y 2801 and y 2805, and the right outline by about 3 px (MEASURED). Cause: this part of the grip lies at the bottom edge of section 5, and all three takes of section 5 kept the cut-out's pale edge line there; section 6 draws the grip without it. How it shows is in the next line. Not mended: section 5 has had its three takes.
- The pale line of the line above is the close-up's own: the close-up has it in the same place, on both edges, and the enlarged close-up measures the same (looked at 1, 2, 4 and 10 times size beside the close-up). Left edge, y 2655-2805, x 1067 at the top to x 1081 at the bottom: 2 px of pale grey (brightness 132 and 144 on average, colour about 146,140,145) and 1 px of passage to the cloth, so 2 to 3 px in all (MEASURED over 150 rows). It is visible at 1 times size as a thin faint line, most from about y 2710 down, where the cloth beside it is near-black, and plain at 2 times. Right edge, same rows, x 1253 at the top to x 1239 at the bottom: the line is lilac (about 149,130,150) and passes over 3 to 6 px into purple cloth that is nearly as light (MEASURED), so at 1 times size it only just shows; plain at 4 times (MEASURED by eye).

## Marks that read as real writing, runes or emblems

- None reads as real writing or as a real rune.
- Named because in doubt: at the base of the neck, under the rein, about x 1340-1440, y 1890-2030, a jester's face in a cap with a wide smile is engraved; it is close to a theatre comedy mask. Just under it, at about x 1385-1410, y 2000-2030, an angular mark of the jester's ruff can be read as a "Z" or a "7". Both are in the close-up and unchanged.
- The other engraved figures on the head and neck (jester caps with ball ends, a jester's head in profile on the cheek, five-point stars, one eight-point star) are plain themed ornament.

## Hard to build in Blender

- Two thin ribbons that twist in the air, purple on one face and gold on the other, with open air between the loops.
- Eighteen small bells on rings and straps, and the two rein straps with air between them: thin hanging parts that must hang true.
- The engraved jester figures and stars on the bone-white head: they need real relief, or they read as flat paint.
