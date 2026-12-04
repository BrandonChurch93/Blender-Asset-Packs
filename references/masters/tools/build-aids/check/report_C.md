# Job C: the build-aid package as it stands, checked once

By bardic_worker. Written December 4, 2026, 3:53 AM Mountain Time (clock read). Read only, my own code, no picture calls. Nothing changed in the package, in any out/ folder or in the tools.

Package: `/home/user/workspace/access-test/lead/references/build-aids/` (17 weapon folders, `not-approved/BD195/`, `index.json`, `MANIFEST.sha256`, `README.md` of 3:35 AM).

Every number below is MEASURED by my own scripts on the files of the package unless it says STATED or UNKNOWN.

## The weights

- Weight 3 (a wrong file, a mask that does not lie on its picture, a wrong mapping): **0**
- Weight 2 (a number or a name differs): **3**
- Weight 1 (a word): **6**

No finding changes a verdict, a file or a mapping. All nine are words and numbers in README.md, index.json, the notes and the second looks.

## a. Manifest and index: 0 at weight 3 and 2, 1 at weight 1

- MANIFEST.sha256: 381 lines, 381 files found, 381 hashes equal. Every file in the folder but the manifest is in it. No line names a file that is not there.
- index.json: names 379 of the 381 files, no file twice; every size in it is the file's size.
- Weight 1: the two it does not name are `README.md` and `index.json` itself.

## b. Bytes against the sources: 0 findings

- Every picture, mask and sheet in the package is byte for byte its source (`mw/hires/<CODE>/out/` and `/home/user/workspace/wap2/references/masters/views/<CODE>/`).
- The 17 approved pictures in `../approved/` are byte for byte those of the main repo clone's `references/approved/`.

## c. The three mended pictures against the before files: 0 findings

| Weapon | Box | Pixels that differ | Outside the box | Plain mask against before |
|---|---|---|---|---|
| SW127 | 1515,5945,1995,6147 | 6,919 | 0 | same bytes |
| BD77 | 2243,5901,2669,6147 | 4,156 | 0 | same bytes |
| TR94 | 1500,5890,2160,6165 | 8,497 | 0 | same bytes |

- The 14 other pictures and their plain masks: byte for byte the before files.

## d. The closed masks: 0 findings

- All 19 closed masks in the package are pixel for pixel the arrays I tested for `report_closed.md` (closed.py sha256 67ee66b3...75fc; the copy in the main repo clone has the same sha256), made from plain masks with the hashes I tested. No pixel lower than the plain mask in any of them.

## e. Masks lie on their pictures: 0 findings

- 70 mask and picture pairs of the 17, and BD195: each mask fits its own picture best as it is, against the same mask mirrored, turned and moved. Lowest overlap 0.9288 (SW218 side). Smallest lead over a mirrored, turned or moved mask 0.0012 (TR94 side).
- Mapping from high resolution to frame (frame = (hires + 0.5) x 0.6 - 0.5): 0 findings.

## f. The README's numbers, counted

### Equal to my count

- README tables against every measures.json (17 rows, BD195 A and B), "N in the mended box / M outside", the 19 first lines of the second looks, the side table against index.json, "17 folders, 348 files, 266 MB", "31 files, 30.6 MB", outline sums 36 / 43 / 83 / 491: 0 differences.
- File facts: all 51 high-resolution PNGs of the 17 hold only IHDR, IDAT, IEND. Weapon pixels equal measures.json in all 17.
- Closed mask: 250,600 raised (4,770 TR94 to 28,992 SW190), 0 lowered; 57 raised on exact ground, 0 to 26 a mask; pieces under 200 px 21 (TR94) to 500 (SW190). From my closed test: 1.41 px, 190 real openings each still one hole, slits 20,992 to 54, 203 new holes with the six boxes, the four thin holes, slits over 200 px (BD140 215 to 12, TR251 659 to 64), 1,669 px in 8 masks. The `closed_mask` block of all 19 measures.json against my test: 171 values compared, 0 differ.
- Lock, exact whole-number reduce: 99.9th and largest equal the table in all 17. Over 12: SW127 67 and 1 at exactly 12.00 (65 in the box, 2 outside); BD77 34 and 1; TR94 72 and 3. The README gives these and the tool's 68 / 34 / 73.
- Before the mend: SW127 7 px (largest 17.92), BD77 3 (23.48), TR94 5 (17.36). All 15 have a pixel under full cover among their 3x3 neighbours in the approved mask; 14 of 15 one under half cover.
- Largest in the box / outside after: 25.4 / 16.48, 26.4 / 5.28, 25.12 / 4.0. Mean in the box before to after: 0.1841 to 0.2820, 0.1534 to 0.1925, 0.1483 to 0.2032.
- Mend boxes, before to after: pure-black pixels the plain enlargement has not 100 to 0, 81 to 0, 125 to 3; ground-side pixels more than 30 beyond the approved values 82 to 0, 43 to 0, 106 to 0.
- Single stray pixels over 30: 0 to 172 a picture among pixels under half cover (BD77 172), 0 to 67 on mask 0 or 1 (BD77 67); equal to every measures.json.
- Other places: BD197 box 3160,5880-3520,5940: 10 pale, 11 black, largest 10.04; whole weapon 10.48. TR251 box 1630,6030-2040,6135: 12 ground-side pixels over 30, of them 11 paler than the ground and 1 darker (README "11 pale dots"), 16 black, largest 9.20. TR284 box: 0 over 30, 0 black, largest 8.08.
- Hard at the lower end: six weapons 3.995 to 5.756 %; SW127 14 of 1,839 = 0.761 %; the other ten 0 to 2.931 %; rest of any outline at most 0.238 %. Equal to `hard_low.json` in all 17; that file in the main repo clone is byte for byte the one I read.
- BD195: A 0.1419 / 1.96 / 18.2, 12 px; B 0.1427 / 2.08 / 18.2, 13 px; none of those pixels has a mask value under 255 within two frame pixels. Masks of A and B the same pixels (plain and closed). Closed: 19,559 raised, 0 lowered, 10 real openings each one hole, the three slit boxes 295 / 12, 391 / 9, 221 / 0. 31 files, 30,560,881 bytes.
- Independent look: SW187 +12.0 % and SW216 +10.5 % with the plain mask (12,876 against 11,653; 15,456 against 13,800: my count gives the same four numbers); BD191 slit 198 px in the plain mask, 0 px under half cover there in the closed mask; TR287 island 1 px wide, 341 px; BD197 wedge: 12 pixels of exact ground in the approved picture at frame 234,2140-236,2145, mask value 0 on them.

### Weight 2

1. **Table means, 5 of 17 rows one off in the last digit.** Exact count against the table: SW190 0.1312 / 0.132; BD197 0.1292 / 0.130; BD140 0.1468 / 0.146; TR287 0.1272 / 0.128; TR94 0.1184 / 0.119. Cause, MEASURED on TR94: the tool sums in single precision (0.11865 that way, 0.11837 in double). The README names single precision for the counts only. No verdict changes (limit 0.30). measures.json holds the same values as the table.
2. **"+11.0 % on SW216" is the reading of the earlier closed mask.** With the closed mask now in the package the same test reads +10.6 % (12,736 against 11,512). SW187 with the closed mask now: +12.1 % (15,268 against 13,615).
3. **The second looks give numbers for a closed mask that is no longer the file in the folder**, and no line in a second look, the notes or the README says so. Counted on the files now:
   - TR287: "The closed mask leaves a slit below half cover [2030,3997,2032,4247], 357 px": now 0 px under half cover in that box.
   - BD191: "Closed mask there: slit of 83 px [1698,4028,1700,4111]" and "Closed mask: only the 83 px slit": now 0 px.
   - TR94: hole of 218 px [2019,5992,2064,6062], "Closed mask: 0": now 83 px left (as the README says).
   - SW216: closed mask 13,155 against 11,850; SW187: 15,919 against 14,219: see item 2.
   - All 19 second looks have lines on the closed mask (4 to 22 each); I counted these five only. One sentence in the README would settle it: the second looks were written before the closed masks were made again.

### Weight 1

1. index.json does not name README.md and itself (part a).
2. "one-pixel gaps" in the closed-mask sentence: README lines 23 and 63, 19 role texts in index.json, all 19 notes. The rule shuts gaps of up to 2 px between parts of one piece as well: TR287's island beside the shaft was parted by two columns (2030 and 2031) and is joined now.
3. "Pale pixels on the ground side", SW127 82: 57 are paler than the ground and 25 darker. TR94 106: 102 paler, 4 darker. BD77 43: all paler.
4. Notes of BD77, TR94, BD197, TR251: "The other approved weapons have 0 to 2.93 %". That range is the ten weapons without such a place, not all the others.
5. BD195 role texts in index.json say "the approved picture" for a picture that is not approved.
6. All 19 notes name files by `mw/...` paths of the making machine (for example `mw/hires/second/mendcheck/results/`, `mw/hires/tools/closed.py`). The README's sentence on such paths speaks only of `/home/user/workspace/` in the JSON files and the views notes.

### Could not count, and why

- The split 2 / 7 / 6 of the 15 failing pixels, "best reachable 14.9 to 17.3" and BD195's 16.3: they need the lead's block-by-block solve. README equals `mw/hires/why_largest.json` (2, 1+2+4, 4+1+1; 15.0, 17.28, 14.93; 16.33). STATED.
- The tried mends on copies (BD197 10.48 to 17.52, 13 px; TR251 9.20 to 20.04, 8 px): the copies are not in the package. README equals the notes. STATED.
- "About a third as many per length of outline": no definition of the length in the README.
- Fine-detail ratios and "enlarged only" shares: equal to measures.json, not counted again.
- Everything seen by eye (no seam, solid by eye, three workers looked): no picture calls in this job.
- TR157's "two lower rims": no box given.
- README line 175, `references/drafts/round-5/clean/`: not in the clone at `wap2`. Whether the clone holds the whole repo is UNKNOWN to me (no git). Not weighed.

### README against the notes of SW127, BD77, TR94, BD197, TR251

- The same things with the same numbers in every sentence read: lock lines, before and after, boxes, the band of 3.5 px, best reachable, thin holes, slits, the tried mends, the BD197 wedge.

## g. Words that describe an old state

- The old closed mask: weight 2 items 2 and 3, weight 1 item 2.
- The withdrawn first mend: only under "Tried and not taken" in notes and measures.json, true as written. index.json says nothing of the mend.
- "Not looked at yet", "still to come": 0 in README and index.json. In the second looks of SW187 and SW216 the rule "still to come" is followed by a dated line that it was withdrawn.
- SW127, BD77 and TR94 second looks each have a dated relook of the mended box; first lines read CLEAN, THINGS NAMED.

## Remarks, not weighed

- BD201 lies on its side, so its "lowest 171 frame rows" are a long side, not an end.
- In the top 171 rows SW127 has 10 of 553 hard steps (1.8 %); the README's "0.24 % or less along the rest" counts all rows but the lowest 171 together.
- TR94 has 3 frame pixels at exactly 12.00; they fall either way with the precision used.

## Scripts and results (all in `mw/build_aids/check/`)

- `check.py manifest|index|format|bytes|maskpic|mapping`, `eye.py scores`, `bd195.py`, `partC.py bd195src|mend|closedsame`, `readme.py`
- `fcount.py`, `fprec.py`, `fhard.py`, `fpale.py`, `fmisc.py`, `frim.py`, `fbefore.py`
- Results: `res_*.json`, logs `logC_*.txt`. Closed test: `report_closed.md`, `res_closedtest.json`.
