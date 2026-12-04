# Second look at the front views at rendered resolution (level 1)

Written by the lead (`/root`), December 4, 2026, 1:22 AM Mountain Time.

## Why

`hires_front_worker` made, for each of the 17 approved pictures, a front view at 5/3 of the approved size
(3600x6400; the hand cannon BD201 6400x3600). These files become the reference the Blender build is made from.
The maker has looked at its own work. You have not seen it. I need an independent look, full coverage, at 100 %,
before the files go into the build repo. Brandon's words for tonight: "Keep working until the files are super hi res and perfect for blender."

Nothing is built in Blender. Do not open Blender. No picture-model calls. No pushes, no git. No outside service gets a picture.
Do not change any file in `mw/hires/<CODE>/out/` or in `mw/hires/tools/`. You only look, measure and write down.

## Where things are

- Per weapon: `/home/user/workspace/mw/hires/<CODE>/out/`
  - `... front view at rendered resolution - 3600x6400.png` (the picture)
  - `... front view outline mask - 3600x6400.png` (8-bit, white weapon on black, soft edge)
  - `... front view outline mask closed for tracing - 3600x6400.png`
  - `... front view at rendered resolution - notes.md`, `measures.json` (the maker's numbers and words)
- How they were made: `/home/user/workspace/mw/hires/tools/README.md`. Read it first.
- Approved pictures (2160x3840 PNG; BD201 3840x2160): `/home/user/workspace/wap2/references/approved/`
  (SW127's approved file is "... SW127 Prism scimitar final picture with recut blade A - 2160x3840.png").
- Your files: `/home/user/workspace/mw/hires/second/<CODE>/` and your tools in `/home/user/workspace/mw/hires/second/tools/`
  (two workers share that tools folder: if a tiler is already there, use it; do not write a second one).

Mapping: hi-res pixel h is frame pixel f = (h + 0.5) * 0.6 - 0.5; frame pixel f is hi-res pixel h = (f + 0.5) / 0.6 - 0.5.

## What to do, per weapon

1. Tiles. Cut the hi-res picture into tiles that cover the whole weapon (skip tiles with no weapon in them; use the mask).
   Show each tile at 100 % beside the same place of the approved picture enlarged by 5/3 (Pillow, Lanczos), with the tile's
   hi-res box written on it. About 800 to 1000 px square, so a pair fits one view. Look at every tile with the `read` tool.
   That is 12 to 20 views a weapon. Do not skip tiles; if you must reduce, say so and say which.
2. Look for these, and only these:
   a. a visible join between rendered sections: a step in an edge, a straight line, a sudden change of sharpness, colour or brightness;
   b. doubled edges, ghosting, a bright or dark halo or ringing line along an edge, inside the weapon or along its outline;
      ground colour biting into the weapon; a fringe of weapon colour left on the ground;
   c. anything in one picture and not in the other: a part, line or mark added, lost, moved or changed in shape;
   d. a mark that now reads as real writing, a real rune, or a real-world emblem (finer edges can turn a blur into something that reads).
      Do not judge marks that read the same in the approved picture: those were named already (`/home/user/workspace/mw/views/lead/SECOND-LOOK.md`);
   e. noise, banding, blocky or blotchy patches; a patch that reads clearly softer than what is round it
      (the maker lists "enlarged-only" areas in each notes file: look at each one);
   f. overshoot: the maker names BD140 (glow lines on the blade narrower and brighter), SW190 and BD197 as the worst. Say whether it reads as a fault at 100 %.
3. Masks. Whole weapon reduced, mask edge drawn over the picture; then at 100 % at the thin parts and holes.
   Is every hole (ground seen through a ring, between strings, inside a guard) open in the mask where the picture shows ground?
   Any island of mask on bare ground? Any place where the mask's half-cover edge is off the picture's edge by more than 2 hi-res px?
   Count the closed ground regions inside the weapon in the picture and in each mask (MEASURED) and say where they differ.
4. Measure, do not trust. With cv2 or Pillow: size; the four corner colours; "mask 0 but picture not 110,110,112" count (both masks; must be 0);
   the picture reduced with cv2 INTER_AREA to the approved size against the approved picture over weapon pixels (worst channel: mean, 99.9th percentile, largest).
   The maker's limits: mean <= 0.30, 99.9th <= 2.5, largest <= 12. The maker says SW127, BD77 and TR94 fail on "largest" at 3 to 7 pixels on the cut-out's
   one-pixel steps: look at those places in the hi-res picture at 300 % and say whether anything is visible.

One weapon at a time; the machine has 2 CPUs and 7 GB of memory and other workers are running. Keep arrays as uint8 or float32.

## What to write

`/home/user/workspace/mw/hires/second/<CODE>/look.md`:

- first line: `VERDICT: CLEAN` or `VERDICT: CLEAN, THINGS NAMED` or `VERDICT: FAULT`;
- how many tiles there were and how many you looked at;
- each thing: hi-res box [x0, y0, x1, y1], what it is, which letter above, MEASURED or by eye; for a FAULT save a crop beside the file (pair at 100 % and at 300 %);
- the numbers of step 4 and the counts of step 3, labelled MEASURED;
- what you could not judge, labelled UNKNOWN.

Not a fault: taste, "could be sharper". The maker says plainly that the gain is modest. Judge defects, not the amount of gain.

## Reporting

Message `/root` with `message_agent`: after your first weapon (short, so I can correct course), at once for any FAULT, and at the end
one message with one line per weapon. Times in Mountain Time; read the clock first (`TZ=America/Boise date '+%I:%M %p'`).
