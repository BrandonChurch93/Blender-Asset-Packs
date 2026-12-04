
## The bridge rule (ruling B), tested

Lead's test: every real opening is ONE hole after and holds every one of its pixels that was not raised; 0 pixels deeper than 2.0 raised; px put back per weapon against the 13,847 of the 2:52 AM file.

- Real openings: 210 in the 19 rows, 200 in the 18 masks of their own (BD195B is BD195A's mask again). One hole after: 210 of 210. Holding every pixel that was not raised: 210 of 210 (the hole after is the opening less its raised pixels, in one group joined by sides). Pixels deeper than 2.0 raised: 0. MEASURED.
- All 210 lost rim: 9,499,686 px before, 9,450,108 after in the 18 masks (MEASURED). Smallest shares kept: TR94 box 2019 5992 2064 6062, 218 > 83 px; BD197 box 390 3566 395 3577, 34 > 28; TR287 box 2109 5926 2126 5945, 90 > 79; TR284 box 1103 2355 1123 2400, 589 > 525. The full list is above.
- Put back: 1,669 px in 76 groups (joined by sides) in 23 real openings, against 13,847 px left as plain on the 2:52 AM file. Per weapon (px, groups, openings): BD140 516, 24, 2; SW127 44, 2, 1; SW190 661, 23, 6; SW218 209, 10, 5; TR251 83, 8, 4; TR284 19, 3, 1; TR287 96, 4, 3; TR94 41, 2, 1; the other eleven 0. Largest group: SW190 159 px, box 1451 2726 1495 2748; BD140 153 px, box 1686 3900 1745 3947. MEASURED; the function's facts say the same numbers.
- Every pixel the function raised is one my own 3x3 closing raises (0 others). Every put-back pixel lies in a real opening (0 in open ground, 0 in slits). MEASURED.
- Is each put-back group a bridge (closedbridge.py, res_closedbridge.json): all 76 lie in one real opening each and touch by a side two or more of the pieces that opening would fall into. Groups touching fewer than two: 0. MEASURED.
- What the put-back saves (closedpockets.py, res_closedpockets.json): without it the 23 openings would be 64 holes; the 41 pieces cut off would hold 1,238 px in sum: 40 of them 9 to 80 px, one of 645 px (SW190, opening box 1887 3465 2203 4830, kept by 17 px put back). MEASURED.
- A note, weight 1, for the lead to rule or leave: 66 of the 76 groups would part nothing if that one group alone were raised, because a second put-back group keeps the same pieces joined (BD140 24 of 24, SW190 21 of 23, SW218 8 of 10, TR251 6 of 8, TR284 3 of 3, TR287 2 of 4, SW127 2 of 2, TR94 0 of 2). So the rule as written ("the whole group is put back, every group that touches two pieces") puts back more than the least that would keep each opening one hole. It errs to the side of the plain mask; nothing is lost by it. MEASURED.
- By eye at 400 % (look4_SW190_bridge159.png): the largest put-back group lies along the soft edge of the opening's rim, a line 1 to 2 px wide of half-grey mask pixels; the opening behind it is ground.

## Do the function's facts carry 1a and 1c

- 1a, clumps: the facts now hold raised_px_in_clumps_wider_than_2 and raised_clump_widest_px. Equal to my closedwide.py numbers in all 19 (table above): 32 to 493 px per weapon, 2,219 px in the 18 masks, widest 2.83 to 4.24 px (4.24 on BD197 at 3151 5839 and SW187 at 2218 4746). The measure in closed.py is my own measure written again by trickster_b_worker (STATED by him, and I read it in the code), so this is two codes with one definition, not two definitions.
- 1c, new holes: the facts hold new_from_bays_whose_mouth_was_shut (227 in the 19 rows, 215 in the 18 masks; equal to mine), new_px_in_sum (equal), and new_deeper_than_2_list. That list holds the six, box and px equal to mine: SW127 1890 6119 1926 6136, 150 px (2.83) and 1655 6135 1661 6140, 29 px (3.0); TR251 607 3382 615 3388, 37 px (2.83) and 1614 6053 1619 6058, 20 px (2.24); TR284 1588 5960 1598 5973, 60 px (2.83); TR287 2445 3555 2450 3560, 24 px (2.83). Same six as on the 2:52 AM file.
- Thin holes kept by the rule: the facts list FOUR (deepest over 2.0, not over 3.0), equal to my list: TR94 2019 5992 2064 6062, 218 > 83 px (2.24); TR287 2109 5926 2126 5945, 90 > 79 px (2.24); BD197 390 3566 395 3577, 34 > 28 px (2.83); TR284 1767 6137 1779 6142, 51 > 46 px (3.0). The lead's ruling names two (TR94, TR287). By eye at 400 %: the BD197 one is a dot of ground colour inside the pale grey wedge between two cords (look4_BD197_thin34.png; by eye the wedge is the strip the lead ruled on, not measured by me that it is the same); the TR284 one is a dark dash on the lower edge line of the pommel, solid by eye (look4_TR284_thin51.png). Weight 1: the notes should name four, or say why two.
- The facts.json files of trickster_b_worker's dry run (mw/hires/second/closedcheck/<CODE>/facts.json, read only) hold the same values, key by key, as the facts my own call returned: 19 of 19. MEASURED.
- 27 facts compared with my own counts per weapon: 0 differences. Slit lists equal 19 of 19. Put-back lists equal 19 of 19.

## By eye (3c and 5)

- Slits over 200 px: five, the same boxes and px as on the 2:52 AM file (BD140 215 > 12; BD195 295 > 12, 391 > 9, 221 > 0; TR251 659 > 64 in 5 pieces). Looked at again on the mended BD195 mask (look4_BD195A_slit391b.png, _slit295b, _slit221b): a dark line along the blade edge beside the white edge line, solid weapon by eye. BD140 and TR251: looks of the first run stand (same plain masks, same raised pixels there).
- TR94's 218 px hole is now 83 px in one hole (it was left whole, 218, on the 2:52 AM file). It is the only real opening over 200 px that fell to 200 or under. Solid by eye (look4_TR94_thin218b.png), kept by the rule, as ruled.
- Joined pieces over 200 px: the same eight as before (BD195 1,021, 378, 333; BD77 707, 412; TR287 341; BD191 268; BD140 229). Looked at again on the mended BD195 mask (look4_BD195A_join1021b_1 to _3): a line of mask 1 px wide along the edge of the same part; no ground between two real parts is bridged. By eye.
- Pieces after are fewer than on the 2:52 AM file where rims are now raised (BD140 102 > 70, SW127 78 > 26, SW190 862 > 501, SW218 215 > 64, TR251 138 > 68, TR284 54 > 48, TR287 316 > 84); no new joined piece over 200 px came of it (closedcmp.py). MEASURED.

## Findings

- Weight 3: 0.
- Weight 2: 0.
- Weight 1: 2. (a) The notes name two thin holes kept by the rule; the function's facts and my count have four (BD197 34 px and TR284 51 px besides TR94 and TR287). (b) 66 of 76 put-back groups are not needed one by one (a second group holds the same pieces together); the rule as written is kept, the put-back is larger than the least.
- 1a and 1c of the first report: allowed by the lead; the facts carry them (checked above).

## Verdict per weapon

All 19 pass tests 1, 2, 3, 3b, 4 (with 1a as allowed), 5 and the bridge test on closed.py sha256 67ee66b3...75fc. BD140, SW127, SW190, SW218, TR251, TR284, TR287, TR94: pass, with bridges put back as listed. BD191, BD195A, BD195B, BD197, BD201, BD77, SW184, SW187, SW216, TR157, TR54: pass, nothing put back. closed.py and the 19 plain masks had the same sha256 at the end of the run as at the start (MEASURED 3:19 AM).
