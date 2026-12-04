# Job D: second pass on the repacked build-aid package

By bardic_worker. Begun 4:06 AM, written 4:13 AM Mountain Time, December 4, 2026 (clock read).
Package read: /home/user/workspace/access-test/lead/references/build-aids/ (the lead's commit 5fa983c is STATED; I ran no git).
Read only. My own code. No picture calls. Nothing changed outside mw/build_aids/check/.
Every number below is MEASURED by my own code unless it says STATED or UNKNOWN.

## Tally

- Weight 3: 0.
- Weight 2: 2 (both for the lead to weigh).
- Weight 1: 3.
- One thing UNKNOWN (a note, not a finding): the bytes of BD201's top-view mask against job C.

## Weight 2

**D1. Nine second looks give a mean that is no longer the mean of measures.json and the README table, and no sentence says why.**
The looks give their own reading (their own code, single precision). The table is now summed in double.
SW190 0.132 (table 0.1312), SW127 0.1248 (0.1249), BD191 0.1225 (0.1223), BD197 0.1295 (0.1292), BD77 0.1222 (0.1224), BD140 0.1463 (0.1468), TR287 0.128 (0.1272), BD195A 0.1421 (0.1419), BD195B 0.1429 (0.1427).
The lead's dated line at the end of each look speaks "on the closed mask only". The README has no sentence that the means are now summed in double; only measures.json says it (mean_summed_in). The looks are byte for byte their sources, so this is not a wrong file. One sentence in the README, or in the dated line of these nine, would close it. (res_d3.json, res_d4.json)

**D2. TR157, second box: the flat black row lies below the box as written.**
README, TR157's notes and TR157's measures.json name the box 2600,5880-2810,5980 and the notes say "23 of the black pixels are one flat row at y 5985".
In the package picture row 5985 has 28 pure-black pixels at columns 2666 to 2693, 23 of them where the plain enlargement is not black (over 8). So the 23 is true, but row 5985 is 5 rows below the box's lower edge 5980. The weapon's lowest row at half cover in those columns is 5986.
In the box as written: 0 black pixels that the plain has not, 1 pale dot over 30. With the lower edge at 5990: 23.
First box 860,5890-1070,5990: 7 black pixels that the plain has not, 2 pale dots over 30, lock largest in the box 8.32 (the notes' 8.32 is true). "3 pale dots in all" is true (2 and 1, in the boxes as written).
A lower edge of 5990 for the second box would make the sentence true. (d5.py, res_d5.json)

## Weight 1

**D3. README, "Other places of the kind": "pale dots ... 3.21 to 3.98 in the three mended boxes".**
The 3.98 is SW127's 80 pixels over 30 on 2,011 outline pixels, and 23 of the 80 are darker, not paler (cmp4.json: 57 paler, 23 darker). By paler ones only the three are 2.83, 3.21, 3.52. The same word as in job C ("pale" with darker ones among them). The other numbers of the sentence equal cmp4.json: 1.13 and 0.98; 1.24 and 1.43; 4.36 to 6.05; 10 and 11, 11 and 16; lock largest 10.04 and 9.20. "A quarter to a third" (0.25 to 0.35) and "a fifth to a third" (0.20 to 0.33) hold by arithmetic on the README's numbers.

**D4. README: "the tool that made the table works in single precision and counts 68, 34, 73".**
The counts are still true of the tool. The means of the table are now summed in double, so "works in single precision" is no longer the whole of it. A word.

**D5. README, where paths beginning mw/ lead: "their scripts, tables and reports are kept in the main repo".**
The folders it names are all there (below). Not there, by name: from mw/hires/lead_try/ four tables of tried mends (BD77_d.json, SW127_big_d.json, SW127_d.json, SW127_e.json, written 2:51 to 2:53 AM), 12 .npz files and the folder looks; from mw/hires/second/mendcheck/results/ two logs (fourth.log, lock8.log). None of them is named in the README or the notes as far as I searched. A word ("the" scripts, tables and reports), or nothing, the lead to weigh. I judged the folders, not their freshness, as told.

## a. Manifest and bytes

- MANIFEST.sha256: 381 lines, 381 files, 381 hashes equal. (logD_manifest.txt)
- check.py bytes: 0 findings. check.py index: 0 findings; 379 files named, sizes right. (logD_bytes.txt, logD_index.txt)
- 229 PNG, JPG and SVG in the package. 228 of them have file times before job C began (3:35 AM). 189 equal a same-named source by sha256; the 40 with differently named sources (masks, BD195 finals) pass check.py bytes. The 36 high-resolution mask files, plain and closed, equal the hashes I kept in job C: 36 of 36.
- **One picture file was written again at the repack: BD201's top-view outline mask (3840x2160, 17,504 bytes), 4:05:12 AM.** Its pixels equal the source mw/views/BD201/work/top_t3_mask.png turned a quarter turn anticlockwise, as in job C. Whether its bytes equal those of job C is UNKNOWN to me: I kept no hash of that file then. The lead said no mask changed; I can say only that the pixels are right.
- Notes 19 of 19, measures.json 19 of 19 (source out/measures.json), second looks 19 of 19: byte for byte their sources. (d2.py, res_d2.json)

## b. The three of weight 2 from job C

1. **Means.** All 19 means in measures.json equal my exact count to four decimals: SW184 0.1258, SW190 0.1312, SW218 0.1279, SW127 0.1249, SW187 0.1184, SW216 0.1219, BD191 0.1223, BD197 0.1292, BD201 0.1198, BD77 0.1224, BD140 0.1468, TR251 0.1179, TR287 0.1272, TR284 0.1191, TR157 0.1172, TR94 0.1184, TR54 0.1222, BD195A 0.1419, BD195B 0.1427. README tables equal measures.json to three decimals (readme.py: 0 findings). The 99.9th, the largest, the counts (68, 34, 73 by the tool; BD195 12 and 13) and every verdict: as in job C, nothing moved. Means before and after, whole, outside and inside the mended boxes: all equal mine (SW127 0.1229, 0.1220, 0.1841 to 0.1249, 0.1220, 0.2820; BD77 0.1216, 0.1212, 0.1534 to 0.1224, 0.1212, 0.1925; TR94 0.1175, 0.1169, 0.1483 to 0.1184, 0.1169, 0.2032). means_test.json: mean_double equals measures.json in all 19, "moved" empty. Closed. (d1.py, res_d1.json)
2. **Rim test.** README "+12.0 % on SW187 and +10.5 % on SW216 with the plain mask, +12.1 % and +10.6 % with the mask closed for tracing as it is now": equal to my counts (15,456 over 13,800; 12,876 over 11,653; 15,268 over 13,615; 12,736 over 11,512). Closed. (res_frim.json)
3. **Second looks.** All 19 end with the lead's dated line (17 at 3:58 AM, the two Eclipse staff looks at 3:59 AM). Each is true of its look and of the files: BD191 slit [1698,4028,1700,4111] 0 px now; SW187 +12.1 %; SW216 +10.6 %; TR287 slit [2030,3997,2032,4247] 0 px now; TR94 hole [2019,5992,2064,6062] keeps 83 px; Eclipse staff 19,559 pixels raised, slits 295, 391, 221 with 12, 9, 0 left, and its section of 3:33 AM gives the same numbers. The closed masks were written 3:22 to 3:24 AM; the Eclipse staff section of 3:33 AM is later, the relooks of SW127, BD77 and TR94 (3:15 to 3:22 AM) are earlier and say nothing of the closed mask. The README's new sentences at the end of "Independent look" are true. Closed, but see D1 for the means in nine looks.

## c. The six of weight 1 from job C

1. README says "379 files; not itself, this README or the checksum list": true. index.json has no such words itself (remark).
2. "gaps of one or two pixels": README 2 places, index.json 19 role texts, 19 of 19 notes. "one-pixel" is left only in BD77's notes, of the approved cut-out's staircase, not of the closed mask: fine.
3. Paler and darker: README "SW127 57 / 25, BD77 43 / 0, TR94 102 / 4" equal my count (res_fpale.json). "The reduced picture is the paler one at 56 of 67, 34 of 34, 70 of 72" equals paler12.json (STATED there; not counted by me). See D3 for one place left.
4. "The other eleven": README 4.0 to 5.8 % (six), 2.9 % or less (the other eleven), 0.24 % or less over all the other rows, SW127 top rows 10 of 553 (1.8 %), BD201 0 of 975: all equal my count. The six notes and SW127's equal my count number by number (SW127 14 of 1,839 and 33 of 13,864; BD77 32 of 801 and 34 of 50,618; TR94 62 of 1,249 and 9 of 13,287; BD197 57 of 1,013 and 27 of 37,586; TR251 60 of 1,375 and 25 of 33,805; TR157 78 of 1,355 and 1 of 19,082; TR284 44 of 780 and 4 of 29,055; "the other eleven 0 to 2.93 %"). (res_fhard.json)
5. Eclipse staff role texts in index.json now say "(not approved)"; no "approved picture" left in that block.
6. Where mw/ paths lead, in /home/user/workspace/wap2/references/masters/tools/: mw/hires/tools/ as hires/ (27 of 27 names there); mw/hires/lead_try/ as hires/lead/ (hard_low.json, BD197_f.json, TR251_f.json there, the two byte for byte the making machine's); mw/hires/second/ as hires/second/ (looks/ holds 19 files named "<CODE> look.md", all 19 byte for byte the making machine's look.md as it is now; no results/ folder is left, 44 of 46 names of mendcheck/results/ stand in mendcheck/); mw/build_aids/ as build-aids/ (README.md, check, collect.py, readme_aids.py and the rest). True; see D5.

## d. The sentences I could not count in job C

- "Per 100 pixels of outline inside the box": equal to cmp4.json; see D3.
- TR157's two boxes: counted; see D2.
- "Over all the other rows of the outline taken together" and SW127's top rows: true (c4).
- BD201 on its side: README true. BD201's note: "0 of 975 ... (0.00 %), against 44 of 26,239 along the rest (0.168 %)": equal to my count.
- The tried mends on copies: the README says the numbers are in references/masters/tools/hires/lead/, BD197_f.json and TR251_f.json. Both files are there. BD197: whole largest 10.48 before, 17.52 with the mend, 13 px over 12. TR251: 9.20 to 20.04, 8 px over 12. Equal to the README (STATED in those files; I did not make the trial again).
- Counted now, beyond what was asked (d6.py, res_d6.json): SW218 rows 3306 to 3476: 96 of 2,069, 4.64 % (README 4.6 %: true). Eclipse staff, its highest band of 171 rows: rows 2450 to 2620, 39 of 342, 11.4 % (true).

## e. Old states

- Old four-decimal means (0.1315, 0.1295, 0.1463, 0.1275, 0.1187, 0.1248, 0.1222 and the others): 0 in the README and in index.json. All 19 notes give the new mean.
- Left, and fine: SW127's notes and measures.json, under tried and not taken, "lock 0.1248 / 1.76 / 16.76 / 6": the value of a trial picture that is not in the package. Eclipse staff notes "A mean 0.138 ... B mean 0.193" in the shaft box: another measure, not checked.
- Left, and a finding: the nine second looks (D1).

## Not counted, and why

- "BD77 36 of 81, TR94 84 of 125, BD197 8 of 11, TR251 9 of 16 ... 20, 20, 24, 16 %" (black pixels on or beside a step): the checker's count; no time left to write it again. STATED.
- cmp4.json counts 80 and 101 pixels over 30 for SW127 and TR94 where the README's mend paragraph has 82 and 106 (my count in job C also 82 and 106). Another definition of the line near the box edge, I think; not run down.
- The bytes of BD201's top-view mask against job C (above).
- Not in this job, not looked at: the pictures by eye, the outline curves, the side views.

## Scripts and results (all in mw/build_aids/check/)

d1.py, d2.py, d3.py, d4.py, d5.py, d6.py with res_d1.json to res_d6.json; logD_manifest.txt, logD_bytes.txt, logD_index.txt; job C's check.py, readme.py and res_f*.json used again; job C's results kept in prevD/.
