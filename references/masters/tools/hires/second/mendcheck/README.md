# mendcheck: the independent check of the mend of the high-resolution fronts

By sweetheart_b_worker for the lead, December 4, 2026. Everything here reads the weapons' files and writes only in
this folder. No picture was made by a model. Nothing here is published by me.

## What is here

| File or folder | What it is |
|---|---|
| `before/<CODE>/` | The hi-res front, its outline mask, its mask closed for tracing and its measures.json for all 19 fronts, as they stood in the build repo clone at 2:16 AM (copied 2:27 AM, read-only). `SHA256SUMS.txt` lists them; `before.json` says what out/ held at that minute (BD77 had already changed, the other 18 had not). |
| `mendcheck.py` | The checker. One line of verdict per weapon and condition; results in `results/<TAG>.json` and `.txt`. Its head says what each condition is and how the plain enlargement is made. |
| `look.py`, `look_all.py` | Sheets for looking: before, after, and the approved picture plainly enlarged, side by side, pixels repeated (no smoothing), at most 1072 px so the viewer shows them at full size. |
| `look/` | The sheets I looked at. |
| `results/trial_unchanged.*` | The checker on a weapon that had not changed (TR94): "0 pixels changed". |
| `results/mend_first_run.*` | BD77 and SW127 as their out/ stood from 2:28 to 2:38 AM (mend of the named places, with the clamp). Those pictures were taken back at 2:38:29 AM; the JSON holds their checksums. |

## How to run

    python3 mendcheck.py --tag NAME CODE [CODE ...]                 before = before/, named boxes of mend.json kept apart
    python3 mendcheck.py --tag NAME --boxes none --before DIR CODE  everything strict, against another "before"
    python3 look_all.py NAME CODE [CODE ...]                        the sheets for the look

One weapon at a time (about 15 to 40 seconds each); do not run two at once.

## What the checker measures that the seven conditions do not ask for

- "grey pits": the outline mask has pinholes inside the weapon (value under 128 where the closed mask says weapon).
  A change that pulls such a pixel toward the ground makes a grey dot in the weapon while conditions 1 to 4 still pass.
  Found by looking at SW127 at 800 % (2:38 AM).
- measures.json's "mean" is summed in single precision and reads about 0.0002 to 0.0003 high. The checker gives the
  mean in double precision and, to compare like with like, the single-precision one too.

## Checked against others' numbers (MEASURED)

- My rewrite of noblend.py's rule 2 gives on TR94 exactly what noblend.json holds (7,698 off the ground, 3,758 new,
  1,308 over 10, 101 over 30, largest 97.4).
- My area-average reduction agrees with OpenCV's to 0.00005 levels (TR94), and my 99.9th, largest and count over 12
  equal measures.json's on TR94, BD77 and SW127.
- My rewrite of speck4.py's rule gives on TR94 exactly what speck4.py itself prints (43 brighter, 0 darker, 42 of
  them at mask 8 or less, largest +69).
