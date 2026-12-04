# Front views at rendered resolution (level 1)

Worker tools for "Fantasy RPG Weapon Pack 2". Written December 4, 2026 (Mountain Time). Nothing here calls a picture model.

## What it makes

For each approved picture (2160x3840; BD201 3840x2160) a front view at 5/3 of that size (3600x6400; BD201 6400x3600):
the approved picture with the fine detail of its own rendered sections put back at the size they were rendered.

Per weapon, in `mw/hires/<CODE>/out/`:

- `... front view at rendered resolution - 3600x6400.png`: the picture.
- `... front view outline mask - 3600x6400.png`: the approved outline as it is, at this size (8-bit, white weapon on black, soft edge kept).
- `... front view outline mask closed for tracing - 3600x6400.png`: extra. The plain mask, raised to 255 where a closing at half cover shuts gaps up to 2 px (`closed.py`; see "After the second looks").
- `... rendered resolution beside the approved picture enlarged, full-size details - WxH.jpg`: six pairs at 100 %.
- `... front view at rendered resolution - notes.md`, `measures.json`.

`mw/hires/<CODE>/seen.md` holds what was seen by eye; `reasons.json` holds why an area stayed enlarged-only (from the weapon's notes). `look/` holds the pairs at true size used for the look.

## How (hires.py)

    python3 hires.py build CODE [CODE ...]   # picture, masks, sheet, measures.json
    python3 hires.py notes CODE [CODE ...]   # notes.md from measures.json, seen.md, reasons.json
    python3 hires.py probe CODE              # fit residual per section, with and without a refit

1. U = the approved picture enlarged by 5/3 (Lanczos).
2. Each take the join used (`join.json`) is warped into the hi-res frame in one step with the join's recorded fit.
   `masters.py` reduces the take to the section's size (pixel centres) and reads it at `affine @ [x, y, 1]`; composed:
   hi-res pixel h -> frame f = (h + 0.5) * 0.6 - 0.5 -> section s = f - (x, y) -> reduced r = affine s -> take p = (r + 0.5) * k - 0.5.
   Proved on SW187 section 2: the residual against the approved picture is lowest at exactly this fit (1.04; 3.8 a quarter of a frame pixel off).
   An ECC refit is tried per section and kept only if it lowers the residual. A take rendered closer than the hi-res frame is first reduced by the area filter.
   The lying frame (BD201) is worked transposed, as the join does.
3. Detail D = take - enlarge(reduce(take)). H = U + w * D.
   w: at frame scale, the disagreement e = |(approved - reduced take) - its blur (sigma 3 px)|, summed over the channels, smoothed (sigma 2 px).
   The best-agreeing take wins at each pixel (feather sigma 2 px); its weight is 1 below 6 levels and 0 above 12, smooth between; 10 px at a section's border are not used.
   So mends, kept base pixels and failed places get no detail from a take that does not show them.
4. Back-projection: 4 passes of H += enlarge(approved - reduce(H)) (Lanczos), then narrow passes (bilinear) for what is still more than 1.5 levels off:
   at least 4, and more (up to 24) only while the 99.9th percentile or the largest difference is not yet a tenth inside its limit. The limits do not move; the number of passes is in `measures.json` (`narrow_passes`).
   Reduced by area averaging (cv2 INTER_AREA) the picture then gives the approved picture back. That is true for area averaging only, not for any method: see "The lock".
5. Ground: exact 110,110,112 wherever the approved outline, enlarged bilinearly, is zero (at most 1 frame pixel outside the approved outline).
6. Outline mask: the approved alpha enlarged (cubic) and back-projected 8 passes; zero outside the same support.
7. One rule ties mask and picture, for all 19 and for both masks: **wherever the mask is 0, the picture is exactly 110,110,112.**
   It is held from the mask's side: a pixel whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, pinholes) gets mask value 1 of 255.
   The picture is not touched, so the rule costs the lock nothing. The count "mask 0 but not ground" is in `measures.json` (`mask_rule.mask_0_but_not_ground_px`, must be 0).
   The other way round is allowed: a mask above 0 on a pixel that is exactly ground.

SW127 (`sw127.py`): takes of `mw/SW127` (picture as delivered) and of `mw/SW127A` (recut blade A) are both offered; the agreement test puts each where the approved picture has it.

## The lock (limits set on the pilot SW187, accepted by the lead, not loosened)

- Size exact; ground corner exact; ground flat outside the outline.
- Reduced by area averaging (cv2 INTER_AREA) it gives the approved picture back: against the approved picture over weapon pixels, worst channel: mean <= 0.30, 99.9th percentile <= 2.5, largest <= 12 levels.
- "Locked" means by area averaging, not by any method. Reduced with a bicubic or Lanczos filter (Pillow, antialiased) the picture differs more from the approved one, because its edges are sharper than a plain enlargement's.
  Those numbers are in `measures.json` (`other_filters`, with the plain enlargement's own round trip beside them) and on one line in each notes file.
- Outline: IoU >= 0.999 at half cover; no weapon pixel more than 1.0 frame pixel outside; bitten 0 (a loss of more than a tenth of full cover), no weapon pixel turned to ground.

## Gain, as measured

- Laplacian and gradient energy of H against U over the weapon.
- The same for a control: U back-projected the same way with no take detail ("exact-only"). The ratio H / control is what the takes themselves add.
- "Beyond the approved resolution": RMS of X - enlarge(reduce(X)), for U, the control and H.
- Overshoot (`overshoot`): edges are sharpened. Share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel) by more than 12 and more than 24 levels, the largest, and the share of clipped pixels against the approved picture's.
- Per enlarged-only area: fine detail (RMS) inside the box and round it, to tell whether the patch reads softer than its surroundings.

## Other tools

- `where.py CODE [threshold]`: where the reduced picture is furthest from the approved one (clusters, the place at 3 times size in `look/max3x.png`).
- `patch.py CODE ...`: each enlarged-only area at 100 % (corner ticks) and its middle at 300 %, `look/area_<n>.jpg`. What was seen goes in `mw/hires/<CODE>/area_seen.json` (box -> words) and from there into the notes.
- `hires_v1_backup.py`: the tool as it was before the changes of 12:52 AM (mask rule, other filters, overshoot, more narrow passes). Not used.

## BD195 Eclipse staff, both versions (made ahead of Brandon's pick; B approved since, A not)

- Status, December 4, 2026, 2:17 PM Mountain Time (added by trickster_a_worker on the lead's order): Brandon chose version B at 1:42 PM ("Go with version B for the eclipse staff", STATED by the lead). Nothing was made again. In the build repo the files of `BD195B` now stand under the plain names in `references/build-aids/BD195/` (renamed, byte for byte; the notes, `measures.json` and the second look with their file names and head changed, no number), and those of `BD195A` stay in `references/build-aids/not-approved/BD195/`, not to be built from. On this machine `mw/hires/BD195A/out/` and `mw/hires/BD195B/out/` are as they were. The rest of this section is as written before he chose.
- `bd195.py` gives `hires.py` the two pictures by path (they are not in `references/approved` and are not moved or renamed), as `sw127.py` does for its two take sets:
  `BD195A` = `mw/BD195/... final picture - 2160x3840.png` (shaft as picked), `BD195B` = `... final picture with invented marks - 2160x3840.png`.
  Outputs: `mw/hires/BD195A/out/`, `mw/hires/BD195B/out/`; the version is in each file name; the notes are headed "Made ahead of Brandon's pick. Not approved." and say "final picture" where the other notes say "approved picture".
- Takes: the six of `mw/BD195/join.json` for both (checked first: they give the delivered picture back, medians 1.1 to 4.0 levels; the `pilot_v2` takes do not, 6 to 26).
- B only: `bd195_take.py check` must run before `hires.py build BD195B`. It runs the lay step of `work/alt_marks.py` again in memory (read only), gets the shaft take's fit that `alt.json` does not record,
  proves the re-laid picture is `alt/before_tone.png` (0 pixels differ), and writes the take with the picture's two tone steps into `mw/hires/BD195B/work/`. The last tone step's script is not on disk; it is taken from the two pictures.
  The shaft take counts inside its strip only (source key `only`, frame box), and is not refitted.
- `mw/hires/BD195B/a_vs_b.json`: A against B at this size. Outside the box (hi-res x 1730 to 1867, y 3698 to 4492) 497 pixels differ, each by 1 level, none farther than 10 hi-res pixels; both masks are the same.
- The lead's `check_hires.py` cannot find these two (it looks in `references/approved` and for a mask named `... outline mask - ...`).
- `hires_before_bd195.py`: the tool as it was before these hooks. SW187 rebuilt in memory with the changed tool is the file on disk, pixel for pixel (MEASURED, `mw/hires/regress_sw187.log`).

## Level 2 (tested, answer NO, not rolled out; closed by the lead December 4, 2026, 1:31 AM Mountain Time)

Result, all MEASURED on two zones (SW187, TR287), 6 picture calls of the 16 allowed, 10 left unused; full account in `level2-pilot/notes.md`:

1. Level 2 against level 1's own detail made exact at the same size: x0.98 (SW187), x1.03 (TR287). No gain from the plates.
2. Plate detail went into 60.2 % and 61.3 % of the zones' weapon area; 1 of 6 plates failed (TR287 plate 4: 68 % of it disagrees with the approved picture).
3. Rolling it out would cost 294 plates, 350 to 590 calls, for whole weapons.
4. No 4320x7680 file is made: it would be a bigger grid, not a finer picture. Level 1 (3600x6400; BD201 6400x3600) is the final size.

**Warning: the lock at 2x proves less than it seems.** At twice the frame every frame pixel is the mean of its own 2x2 block. The lock fixes that mean and nothing inside the block.
A control that took the plates' detail everywhere, agreeing or not, also passed the lock (SW187 0.084 / 0.25 / 2.5, TR287 0.085 / 0.25 / 2.8) while showing made-up detail.
So "locked" at 2x does not mean "same picture": at 2x the agreement test and a look at 100 % carry the proof, not the lock. (At 5:3 there are 25 hi-res pixels for every 9 frame pixels, against 4 for 1 at 2x, so the lock binds harder; even so it is the agreement test, not the lock, that says the detail is the picture's own.)

Tools, kept for the record: `level2.py plates CODE` cuts plates of 801x597 frame pixels from the level 1 picture (inputs 1335x995, as `masters.py sections` makes its `_in.png`).
The plates were rendered by the picture model (nano_banana_pro, 4:3, one input, the weapon's own fixed prompt; log in `level2-pilot/calls.log`).
`level2.py join CODE` (`level2_join.py`) joins at twice the frame: base = approved enlarged 2x; plate detail where the plate, reduced, agrees with the approved picture; level 1's detail elsewhere; same back-projection, mask rule and lock, measured on the zone.
`level2_plate_check.py CODE` measures what a plate holds beyond its own input. `level2_estimate.py` counts plates for all 17.

## The five that fail 'largest': why

Asked by the lead, December 4, 2026, 1:44 AM Mountain Time. Tool: `why_largest.py CODE ...` (reads the built pictures, changes nothing); numbers per failing pixel in `mw/hires/why_largest.json`.
The pictures, the limit (12) and the verdicts are unchanged: all five stay FAIL.

How it was tested (MEASURED):

- Reduction by area from 5 to 3 pixels does not mix across blocks: frame pixels 3k to 3k+2 come from hi-res pixels 5k to 5k+4 and no others. So every 3x3 block of frame pixels has its own 25 hi-res pixels,
  and "can any picture give this block back" is a small exact question (a linear program per block and channel), not a matter of how many passes are run.
- Test 1, as asked: the tool's narrow passes on each failing place in floating point, no clipping to 0..255, no rounding, ground still fixed.
- Test 2: per failing block, the smallest "largest" that 25 values can reach (a) with values 0..255 and ground fixed, as built; (b) any values, ground fixed; (c) values 0..255, ground free; (d) as (a) but counting the block's weapon pixels only.

Result (MEASURED):

- Test 1: yes. Unclipped, the passes bring every failing pixel of all five to 1.5 levels (the passes leave 1.5 by design). The values they need: SW127 -57 to 282, BD77 -82 to 172, TR94 -82 to 195, BD195 A and B -25 to 285.
  With clipping, 400 passes instead of 24 change nothing (BD195 18.2, BD77 23.2).
- The lead's guess holds: the cause is the value range. With any value allowed and the ground fixed, every failing block can be met exactly (b = 0.0 for all 40 failing pixels). The mask rule alone is the cause of none.

| Weapon | failing px | range alone | range and flat ground together | reachable, passes stop short | mask rule alone | other | best any 0..255 picture can reach |
|---|---|---|---|---|---|---|---|
| SW127 | 7 | 2 | 1 | 4 | 0 | 0 | 15.0 |
| BD77 | 3 | 0 | 2 | 1 | 0 | 0 | 17.3 |
| TR94 | 5 | 0 | 4 | 1 | 0 | 0 | 14.9 |
| BD195A | 12 | 9 | 0 | 3 | 0 | 0 | 16.3 |
| BD195B | 13 | 9 | 0 | 4 | 0 | 0 | 16.3 |

- Range alone: a hard step of one pixel between near-white and dark, no ground in the block (BD195: single bright specks of the bead lines, 253 between 154 and 49; SW127: a 252 rim beside 51 at frame x 1365, y 676). To give it back exactly the block needs values of about -20 and 275.
- Range and flat ground together (the outline pixels of SW127, BD77, TR94): a near-black weapon pixel (0 to 33) of cover 72 % to 100 % straight against ground. The frame pixel beside it is exact ground and must stay so;
  the finer pixels the two share therefore stay near the ground colour, and the weapon side would need -21 to -54. Free the ground and the block can be met (c = 0.0 to 4.0); free the range and it can be met (b = 0.0); with both held it cannot.
- Is it the faint outer end of the approved edge? No for BD77 and TR94: the neighbours outside have cover exactly 0 and colour exactly 110, 110, 112, and no pixel of cover under 10 % is in any failing block.
  SW127: two of its failing blocks hold three such faint pixels each (frame x 1033, y 3664, reachable; x 1156, y 3673, range and ground).
- Reachable (13 pixels in all): values from 0 to 255 exist that bring the block to 7.3 to 11.8. The narrow passes spread a correction over neighbours and stop short. Setting those blocks on their own would bring those pixels under 12,
  but every one of the five keeps at least one block that cannot go under 12 (last column), so none of the five can PASS that way.
- (d): counting weapon pixels only (as the lock's "largest" does), the outline blocks of SW127, BD77 and TR94 could reach 0.0, by letting the frame pixel just outside the outline go dark instead of exact ground. That is a fringe outside the approved outline, and the reduced picture would no longer be the approved one there; not done and not proposed. It does nothing for the range-alone blocks (SW127 stays at 15.0, BD195 at 16.3).
- UNKNOWN: nothing in this question; every failing pixel falls in one of the kinds above.

## After the second looks: what is in out/ now, and how it got there

The order that gives the files in `out/`: `hires.py build` (all 19), then `finish.py write SW127 BD77 TR94`, then `mask_mend.py write BD195A BD195B`,
then `final.py closed`, `final.py measures`, `final.py notes` (all 19). **`hires.py build` alone gives the pictures as they were before the mends; do not run it over `out/`.**
"Plain enlargement" everywhere below = OpenCV INTER_LANCZOS4 of the 8-bit approved picture, rounded to 8 bits.

What is mended (the places are in `mw/hires/mend.json`; the files before are in `<CODE>/work/before_mend/`):

| Weapon | Box (pixels of the file) | What | Tool |
|---|---|---|---|
| SW127 | [1515, 5945, 1995, 6147] | picture: lower edge of the bottom heart crystal | `finish.py` (held solve) |
| BD77 | [2243, 5901, 2669, 6147] | picture: lower tip of the bow | `finish.py` (held solve) |
| TR94 | [1500, 5890, 2160, 6165] | picture: lower end, both flanks and the bottom edge | `finish.py` (held solve) |
| BD195A, BD195B | [2084, 3415, 2096, 3592] | plain outline mask only: a slit one pixel wide beside a brass chime | `mask_mend.py` |

The other 16 pictures and 17 plain masks are byte for byte what the build wrote (`final.py prove`, against the checker's `second/mendcheck/before/SHA256SUMS.txt`).

- `finish.py dry|write CODE`: the held solve. Inside the box, the band along the cut-out line (full to 2.0 px either side of the mask's half-cover line, out at 3.5 px, faded over the last 6 px to the box border)
  is solved again from the plain enlargement, ten passes toward the approved picture, each pixel held per channel between the lowest and highest value the approved picture has within one frame pixel (3 x 3).
  Exact ground under mask 0 stays exact ground. Its price: the mended edge no longer gives the approved picture back within 12 levels (SW127 68, BD77 34, TR94 73 frame pixels over 12, all but SW127's 2 at the rose-gold tip inside the box). The limit is not changed; the three stay FAIL on largest.
  The ground-side rule is kept in the file as a recorded trial; it is in no path that writes into `out/`.
- `mask_mend.py try|write CODE`: in the named box, wherever the mask and the plainly enlarged cover (bicubic) lie on different sides of half cover, the mask takes the enlarged cover's value. The picture is never written.
- `closed.py` (trickster_b_worker's; checked independently by bardic_worker): the closed mask from the plain mask alone. `final.py closed` calls `closed_from_plain(plain, ground=ground)` (gap 2, value 255, guard 'cuts')
  and counts again on the file read back. The same call stands in `hires.py` where the old closed mask was made (not run since; a build is not run over `out/`). The frame-size count of the approved cut-out's own pinholes and specks is kept in `measures.json` under `approved_outline_edge`, not inside `closed_mask`.
- `final.py measures|closed|closed_trial|notes|prove`: writes no picture and no plain mask. `measures` measures the lock and the other picture numbers of SW127, BD77, TR94 again on the file in `out/` (same code as the build's measure; key `edge_mend`),
  adds the counted specks (`edge_specks_counted_not_mended`), the named places (`named_not_mended`) and BD195's `mask_mend`; a details sheet is made again only where one of its crops shows a mended box (same six crops).
- `final.py words CODE ...`: writes only the sentences and the named places of `measures.json` again (the lead's rulings in `SENTENCE`, `NAMED`); measures nothing again.
  The words on a fourth place, the four named places and BD195's plain FAIL line are the lead's rulings; numbers marked "checker" are MEASURED by sweetheart_b_worker (`second/mendcheck/results/`), not by this tool.
- `final.py means_dry CODE ...` / `final.py means CODE ...`: the mean of the lock summed in double precision (`dw.mean(axis=0, dtype=np.float64)`). A float32 sum down a column of an (N, 3) array is naive and comes out up to 5 off in the fourth decimal over 1 to 2.6 million pixels (found by the package checker, bardic_worker, `mw/build_aids/check/report_C.md` part f).
  `means_dry` measures the picture in `out/` again and writes nothing but `mw/hires/means_test.json`: old mean, single again, double, and whether the 99.9th, the largest, the count over 12 or the verdict move (none did, all 19). `means` writes the means into `measures.json`
  (`reduced_vs_approved.mean_abs`, `mean_worst`, the note `mean_summed_in`; for SW127, BD77, TR94 also the means under `edge_mend.lock_before` / `lock_after`) and refuses to write if anything else moves. Record: `means_written.json`. The same fix is in `final.py remeasure`, `hires.py measure` (compiled, not run) and `ab.py numbers`.
  The lock means in `ab_counts.json`, `ab_counts_before_mend.json` and `ab_counts_first_run.json` were put in from these (old files in `tries/*_before_double_means.json`). Means in the records of trials (`mend.json`, `mend_try.json`, `finish_dry.json`, `ab_table.json`, `ab_try.json`, `ground_rule_dry.json`) are as measured then, in single precision. The backups `hires_before_*.py`, `hires_v1_backup.py` and the trial tools were not changed.
  Means over a 1-D array (`x[sel].mean()`) are summed pairwise by numpy and were right already.
- `look_mend.py CODE` (SW127, BD77, TR94): windows of the mended box in three rows (before the mend, now, the approved picture enlarged plainly) at 5 times size, `<CODE>/look/<CODE>_look_mend_now_<n>.jpg`. Reads only.
- `ab.py counts CODE`: the count table (`mw/hires/ab_counts.json`, table `mw/hires/ab_counts_table.md`). Counts only. The tests are written out in the docstring of `cmd_counts`.
- `third.py CODE x0 y0 x1 y1`: crops at 500 % and numbers of a place the count names. `noblend.py`, `ground_rule.py`, `mend_try.py`, `mend_look.py`, `mend_check.py`: tools of the trials below; read only or dry.

**The test of record for "of the kind that was mended"** (ruled by the lead): pale ground-side specks over 30 TOGETHER WITH pixels at 0,0,0 that the plain enlargement has not, at the same edge.
Three places meet it and are mended. Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines (BD77 upper limb, SW187 blade edge, SW190 rim lines: looked at 500 %, not of the kind, named in their notes).

Edge specks, counted, not mended: every weapon has ground-side pixels on mask value 0 or 1 that lie outside both the span ground..plain enlargement and the approved picture's values within one frame pixel. They are counted per weapon and named in the notes with the largest cluster.

Named, not mended: SW127 the rose-gold tip [2262, 1108, 2298, 1146] (taking its 3 pixels moves frame pixel [1367, 676] from 1.68 to 20.04); BD140 the tassel ends [1801, 6021, 1998, 6144] (the lead's held solve there: 99.9th 2.36 to 2.64, largest 7.76 to 13.92);
BD197 a grey wedge between cord and tassel that is the approved picture's own.

Tried and not taken (MEASURED at the time; lock as mean / 99.9th / largest / frame pixels over 12):

- The first band mend: the band along the hard cut-out edge enlarged only, capped per channel by the mask's blend. SW127 0.1229 / 1.64 / 17.92 / 7 (the picture before the mend; mean in double precision) became 0.1334 / 3.12 / 47.44 / 517: the 99.9th limit broke and the cap shifted hue. With no cap: 0.1292 / 2.40 / 43.88 / 246. BD77: 0.1228 / 1.56 / 21.28 / 51. Withdrawn.
  (In the records of that trial "clamp channel" = each channel cut alone at the mask's blend; "clamp line" = a pixel over that limit pulled toward the ground colour along the straight line ground..pixel, all channels by one factor; "clamp none" = the plain enlargement with no cap.)
- Weapon-side clamps toward the plain enlargement at 60, 40 and 25 levels: SW127 12, 71, 321 px changed; BD77 0, 11, 153. The saw-tooth stayed by eye. Out.
- Stretches along the edge: withdrawn by the lead before a picture was made; no numbers.
- The ground-side rule over all 19 pictures: withdrawn; it would have spent the lock's margin (BD191: largest 9.04 to 11.92, 99.9th 1.48 to 1.68). On SW127 with a put-back at 12: 726 px changed, 70 left. Without the put-back: 63,305 px, 99.9th 5.56.

## Known limits

- The takes are soft at the pixel level, so the gain is modest (see each notes file).
- A hard step of one pixel in the approved picture (a near-black weapon pixel straight against the ground, or against a pixel at 255) cannot be met exactly at a 5:3 ratio by values between 0 and 255;
  where that costs more than 12 levels the weapon FAILS the "largest" number and the places are listed (SW127, BD77, TR94: 3 to 7 pixels each before the mends, all on the cut-out's own one-pixel steps; after the mends 68, 34 and 73, see above).
  BD195A and BD195B fail the same way (12 and 13 pixels, largest 18.2): single near-white specks of the chased bead lines on the dark disc, and in B one 255 pixel on the rim of an invented mark. No harder clamp is used.
  At twice the frame every frame pixel is the mean of its own 2x2 block, so there the lock can always be met exactly.
