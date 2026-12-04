# Level 2 pilot: plates rendered three times closer, joined at twice the approved size

Written December 4, 2026, 1:22 AM Mountain Time. A test only. Nothing here is rolled out or published.

## Answer

No. Plates rendered three times closer do not give a front view at twice the approved size that is sharp at the pixel level and still the same picture.
Level 2 is no finer than level 1's own detail brought to the same size. Where the model does add fine detail, it is made up.

## What was done

- Zones (STATED by the lead): SW187 the guard with the heart gem, frame box [621, 2259, 2001, 2976], 2 plates; TR287 the horse's head, frame box [720, 1074, 2160, 2148], 4 plates.
- Each plate is 801x597 frame pixels, cut from the level 1 picture (input 1335x995), overlapping its neighbour by about a fifth.
- 6 picture calls of the 16 allowed: model nano_banana_pro, aspect 4:3, one input image, the weapon's own fixed prompt from sections.json. Each came back 2400x1792 (3.0 times the frame). Log: `calls.log`. No retakes.
- Join at 2x (`tools/level2_join.py`): base = approved picture enlarged 2x; the plate brought from 3x to 2x in one step with its fitted scale and shift; its fine detail put in where the plate, reduced, agrees with the approved picture (same measure and limits as level 1: full weight below 6 levels, none above 12); level 1's detail elsewhere; same back-projection, ground and mask rule.

## The lock, on the zone (MEASURED)

| | SW187 guard | TR287 horse's head |
|---|---|---|
| Size at 2x | 2760x1434 | 2880x2148 |
| Reduced by area averaging against approved: mean / 99.9th / largest | 0.083 / 0.25 / 0.8 | 0.083 / 0.25 / 1.0 |
| Outline IoU, farthest outside, bitten | 1.0000, 1.00 px, 0 | 1.0000, 1.00 px, 0 |
| Mask 0 but not ground | 0 | 0 |
| Result | PASS | PASS |
| Other filters, bicubic mean / 99.9th / largest | 0.61 / 4 / 9 | 0.56 / 4 / 10 |
| Other filters, Lanczos | 1.09 / 9 / 19 | 0.95 / 9 / 18 |

At 2x every frame pixel is the mean of its own 2x2 block, so the lock is met to rounding (0.083 is rounding alone).

**The lock at 2x proves less than it seems.** It fixes each 2x2 block's mean and nothing inside the block. A control that takes the plates' detail everywhere, agreeing or not ("all in"), also passes: SW187 0.084 / 0.25 / 2.5, TR287 0.085 / 0.25 / 2.8 (MEASURED). That control shows a woven texture on the purple straps, a leather grain on the smooth dark pole and a ghost line on a bell, none of them in the approved picture (seen at 100 %, `work/all_in/TR287/look/`). So at 2x "locked" does not mean "same picture". Only the agreement test keeps made-up detail out.

## The gain (MEASURED, over the zone's weapon pixels)

Laplacian energy; in brackets RMS of detail finer than the level 1 size (levels).

| Picture at 2x | SW187 | TR287 |
|---|---|---|
| Approved enlarged 2x | 69.7 (0.96) | 62.5 (0.92) |
| Exact-only (enlargement back-projected, no rendered detail) | 93.3 (1.09) | 86.8 (1.07) |
| Level 1 resampled to 2x (not exact) | 145.0 (1.42) | 143.9 (1.41) |
| Level 1's detail, made exact at 2x (no plates, no calls) | 122.6 (1.27) | 115.7 (1.24) |
| **Level 2** | 119.9 (1.27) | 119.2 (1.28) |

- Level 2 against enlarged: x1.72 (SW187), x1.91 (TR287). Against exact-only: x1.29, x1.37.
- Level 2 against level 1's detail made exact at the same size: **x0.98 (SW187), x1.03 (TR287)**. That is no gain from the plates.
- Only where plate detail went in: x0.88 (SW187), x1.22 (TR287) against level 1's detail made exact.
- Level 1 resampled reads higher than both, but it is not locked at 2x. Made exact it comes down to 122.6 and 115.7. UNKNOWN whether what is lost is detail or overshoot from the resampling; to the eye the two look the same.

Share of the zone's weapon area that took plate detail: SW187 60.2 % (87.4 % of the zone's weapon lies inside a plate), TR287 61.3 %.

## Plates that did not agree, and where (MEASURED)

| Plate | Frame box | Agrees (below 6) | Disagrees (above 12) | Colour drift |
|---|---|---|---|---|
| SW187 1 | [621, 2379, 1422, 2976] | 54 % | 18 % | 2.3 |
| SW187 2 | [1200, 2259, 2001, 2856] | 54 % | 19 % | 1.9 |
| TR287 1 | [720, 1074, 1521, 1671] | 44 % | 26 % | 2.3 |
| TR287 2 | [1359, 1074, 2160, 1671] | 53 % | 25 % | 4.5 |
| TR287 3 | [720, 1551, 1521, 2148] | 52 % | 25 % | 4.9 |
| TR287 4 | [1359, 1551, 2160, 2148] | 17 % | 68 % | 4.7 |

- TR287 plate 4 (the reins and bells) failed outright: the model redrew it.
- In the other five the plate disagrees exactly on the dense parts the test was for. TR287: the bridle straps, the rosette, the studs, the engraved stars, the bells, the reins, the dark lines of the mane (`TR287/look/zone_weight.png`, black = no plate detail). SW187: the heart gem and the top of the heart ([941, 2379, 1344, 2792], 34,278 px), the right wing root ([1290, 2259, 1718, 2598], 26,839 px).
- It agrees on the smooth parts: the ivory of the face, the broad gold of the mane, the feathers' flats. There is little there to add.
- Full list of areas: `measures.json` in each zone's folder (`plate_did_not_agree_areas`).

## What the plates hold at their own size (MEASURED, `plate_check.json`)

Fine detail in the plate against its own input enlarged to the plate's size (RMS ratio):
- finer than the 2x picture can hold: x1.5 to x2.3 (plate 4: x4.1)
- between the level 1 size and 2x: x1.2 to x1.6 (plate 4: x2.5)
- between the approved size and the level 1 size: x1.1 to x1.5 (plate 4: x1.7)

In levels this is small: 0.9 to 1.1 RMS in the band the 2x picture gains (plate 4: 2.0). Seen at the plate's own pixels beside its input, the plate is the input drawn again at about the same sharpness to the eye. It is not a closer render with new structure.

## What I saw at 100 % of the 2x picture (MEASURED by eye)

Sheets, three columns per crop (approved enlarged 2x | level 1 resampled to 2x | level 2):
- `SW187/... three columns, full-size details - 2052x1202.jpg` (6 crops)
- `TR287/... three columns, full-size details - 2052x1578.jpg` (8 crops)

Looked at one by one at true size: SW187 the heart gem, the left wing root, the right wing feathers; TR287 the rosette, the cheek strap studs, the jester engraving, the engraved stars, the bells, the bell loops and collar ring, the mane. Not looked at one by one: SW187 crops 2, 4, 6; TR287 crop 7 (the eye).

- Level 2 and level 1 are the same to the eye in every crop looked at. Both are crisper at edges than the enlarged picture.
- What a modeller gains from level 2 over level 1: **nothing that can be read now and could not before.** The bridle studs, the rosette's beads, the engraving lines, the bell slots and the gem's facets read the same in level 1 and level 2. Not even clearly crisper edges.
- In two places level 2 reads a touch softer than level 1 resampled: the cross-hatching of the right engraved star, the stipple of the rosette.
- No doubled edges, no ghosting, no seams between plates, no halos in the level 2 picture as joined.

## What the model made up

In the joined level 2 picture (agreement test on), little gets through:
- Faint fine striations in the purple of the mane (TR287 crop 8, lower middle) that the approved picture does not show.

In the plates themselves, kept out by the agreement test (seen at the plate's own pixels, `look/*_native_*.png`):
- TR287 plate 4: a woven cloth texture on the purple reins; the bell's hanging loop changed from a ring with a pale stone to a plain open ring; the bell's slot redrawn with a different shape; new reflections on the bell.
- TR287 plate 4: the collar ring's engraved flecks redrawn in a different pattern; a leather grain on the smooth dark pole.
- TR287 plate 2: the glints on the bridle studs redrawn; the stipple of the engraving made more regular.
- TR287 plate 1: several beads of the rosette changed shape.
- SW187 plate 1: the speckle inside the heart gem smoothed into streaks.

These are the parts where a build aid would mislead.

## Cost (MEASURED for the pilot, STATED for the estimate)

- Pilot: 6 calls for 6 plates. 25.8 to 28.7 s per call, 27.2 s on average (0.45 min). Run four together: 28.7 s for four. Join 13 to 19 s per zone.
- Whole weapons, all 17: 294 plates (11 to 24 per weapon; plates of 801x597 with a fifth overlap over each weapon, counting plates with at least 2 % weapon; `estimate.json`, `tools/level2_estimate.py`).
- Dense zones only: 224 plates by a measured rule (a plate counts if its fine detail is at least that of the least dense pilot plate). That rule is rough: thin weapons score high from their outlines. If instead one zone per weapon is picked by eye as in the pilot (2 to 4 plates), 34 to 68 plates.
- Calls: at least one per plate. 1 of 6 pilot plates failed, and level 1 needed up to 2 takes per section on some weapons (TR287: 12 takes for 6 sections, STATED in its notes), so allow 1.2 to 2 calls per plate: whole weapons 350 to 590 calls; dense by rule 270 to 450; one zone per weapon 40 to 140.
- Time for the calls alone, four at a time: about 0.12 min per plate, so 35 to 70 min for whole weapons. UNKNOWN: whether more than four can run together.

## What follows from the numbers

- Do not roll level 2 out as specified. It costs hundreds of calls and gives x0.98 to x1.03 over what level 1 already holds.
- If a 4320x7680 file is wanted for Blender, it can be computed from level 1 with no calls ("level 1's detail made exact at 2x"). It meets the lock to rounding, and the three "largest" FAILs of level 1 (SW127, BD77, TR94) would go away, because at 2x a hard one-pixel step can be met exactly. It is not sharper than level 1. It must not be called finer.
- The model at this closeness redraws the dense parts instead of refining them. UNKNOWN whether another prompt or another model would do better; not tested (10 calls left unused).

## Files

- `plates.json`, `plates/` (inputs `_in.png`, takes `_t1.png`), `calls.log`
- `SW187/`, `TR287/`: the zone at 2x, its outline mask, the three-column sheet, `measures.json`, `plate_check.json`, `look/` (crops at true size), `work_pics.npz` (working pictures)
- `estimate.json`
- `work/all_in/`: the "all in" control (measures and four crops)
