# Test of closed_from_plain on the 19 plain hi-res outline masks

bardic_worker, 3:20 AM, Dec 4 2026 Mountain Time. Read only; everything here is in mw/build_aids/check/.

File tested: mw/hires/tools/closed.py, sha256 67ee66b3fd62639b84e47242e36f195f31e19ba88ca1b51fe3e70e9e815275fc (MEASURED; same at the end of the run: True). Called as closed_from_plain(plain, ground=picture is exactly 110,110,112), nothing else given.
My code: closedtest.py (PIL to read, scipy.ndimage to label, to measure distance and to make my own 3x3 closing; holes = ground groups joined by sides that do not touch the frame; pieces = groups at half cover joined by sides or corners; depth = distance centre to centre to the nearest pixel at 128 or more), closedwide.py, closedsum.py, closedlook.py, closedreport.py. Results res_closedtest.json, res_closedwide.json. Looks look4_*.png (400 %, picture left, plain mask right with the raised pixels red).
All numbers MEASURED by my code unless marked. BD195A and BD195B have the same plain mask byte for byte (same sha256), so their rows are equal. The run on the 2:52 AM file is kept as report_closed_0252.md, res_closedtest_0252.json, res_closedwide_0252.json; the run on the 3:02 AM file (sha 26971c02..., first form of the bridge rule) as res_closedtest_0302.json and log5_closedtest_0302.txt.

## Tests 1, 2, 4

| weapon | px closed lower | px that differ | not 255 in closed | were 128+ in plain | highest plain value raised | raised on exact ground colour | regions | largest region px, box x0 y0 x1 y1 | 3x3 blocks all raised | raised px with no mask px among 8 neighbours | px where the raised run is over 2 px in every direction | widest there |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | 0 | 12049 | 0 | 0 | 127 | 2 | 1604 | 398, 2019 3556 2194 3703 | 0 | 0 | 107 | 4 |
| BD191 | 0 | 9874 | 0 | 0 | 127 | 0 | 1825 | 541, 1697 3934 1700 4204 | 0 | 0 | 61 | 3 |
| BD195A | 0 | 19559 | 0 | 0 | 127 | 4 | 2602 | 971, 1157 594 1499 1070 | 0 | 0 | 154 | 4 |
| BD195B | 0 | 19559 | 0 | 0 | 127 | 4 | 2602 | 971, 1157 594 1499 1070 | 0 | 0 | 154 | 4 |
| BD197 | 0 | 19617 | 0 | 0 | 127 | 2 | 2731 | 295, 2740 3356 2765 3506 | 0 | 0 | 256 | 4.24 |
| BD201 | 0 | 16284 | 0 | 0 | 127 | 4 | 2099 | 197, 2150 604 2153 708 | 0 | 0 | 104 | 3 |
| BD77 | 0 | 16587 | 0 | 0 | 127 | 1 | 4091 | 466, 3103 2098 3106 2386 | 0 | 0 | 119 | 4 |
| SW127 | 0 | 7945 | 0 | 0 | 127 | 3 | 898 | 360, 2014 1977 2084 2221 | 0 | 0 | 83 | 4 |
| SW184 | 0 | 13251 | 0 | 0 | 127 | 0 | 2773 | 236, 771 3347 883 3478 | 0 | 0 | 51 | 4 |
| SW187 | 0 | 15117 | 0 | 0 | 127 | 3 | 2327 | 355, 2591 3461 2720 3637 | 0 | 0 | 87 | 4.24 |
| SW190 | 0 | 28992 | 0 | 0 | 127 | 1 | 3891 | 789, 1889 3465 1892 3920 | 0 | 0 | 493 | 4 |
| SW216 | 0 | 8201 | 0 | 0 | 127 | 1 | 1869 | 171, 1275 2515 1347 2565 | 0 | 0 | 35 | 3 |
| SW218 | 0 | 27727 | 0 | 0 | 127 | 1 | 3077 | 653, 1719 3607 1996 3855 | 0 | 0 | 136 | 3 |
| TR157 | 0 | 5723 | 0 | 0 | 127 | 0 | 980 | 143, 3392 3668 3426 3706 | 0 | 0 | 38 | 3 |
| TR251 | 0 | 17798 | 0 | 0 | 127 | 26 | 2827 | 371, 979 3792 1128 3904 | 0 | 0 | 189 | 4 |
| TR284 | 0 | 14130 | 0 | 0 | 127 | 1 | 2330 | 158, 1884 4888 1887 4981 | 0 | 0 | 90 | 4 |
| TR287 | 0 | 22384 | 0 | 0 | 127 | 1 | 2754 | 695, 2030 3989 2034 4338 | 0 | 0 | 134 | 3 |
| TR54 | 0 | 10151 | 0 | 0 | 127 | 9 | 2419 | 129, 1084 3444 1135 3493 | 0 | 0 | 50 | 2.83 |
| TR94 | 0 | 4770 | 0 | 0 | 127 | 2 | 994 | 129, 2011 6027 2044 6069 | 0 | 0 | 32 | 3 |

Width: "widest there" is the least of the raised run through the pixel along its row, its column and its two diagonals (x 1.414).

## Test 3: holes

| weapon | holes before | after | real openings (deepest over 2.0 px) | not one hole after | lost a pixel deeper than 2.0 | lost rim | their px before | after | slits | slits shut | slits over 200 px | of them shut or 200 or under | new holes from open ground | their px | largest | deeper than 2.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | 1270 | 26 | 7 | 0 | 0 | 7 | 399309 | 397723 | 1263 | 1258 | 1 | 1 | 14 | 286 | 93 | 0 |
| BD191 | 1053 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 1053 | 1053 | 0 | 0 | 4 | 58 | 21 | 0 |
| BD195A | 1718 | 25 | 10 | 0 | 0 | 10 | 448808 | 447248 | 1708 | 1705 | 3 | 3 | 12 | 204 | 66 | 0 |
| BD195B | 1718 | 25 | 10 | 0 | 0 | 10 | 448808 | 447248 | 1708 | 1705 | 3 | 3 | 12 | 204 | 66 | 0 |
| BD197 | 907 | 72 | 15 | 0 | 0 | 15 | 731072 | 727163 | 892 | 882 | 0 | 0 | 45 | 573 | 30 | 0 |
| BD201 | 1271 | 18 | 9 | 0 | 0 | 9 | 287828 | 285437 | 1262 | 1259 | 0 | 0 | 5 | 70 | 19 | 0 |
| BD77 | 1335 | 18 | 9 | 0 | 0 | 9 | 3588895 | 3582444 | 1326 | 1325 | 0 | 0 | 7 | 177 | 90 | 0 |
| SW127 | 260 | 15 | 1 | 0 | 0 | 1 | 302926 | 302217 | 259 | 258 | 0 | 0 | 13 | 358 | 150 | 2 |
| SW184 | 1633 | 15 | 9 | 0 | 0 | 9 | 68475 | 67837 | 1624 | 1624 | 0 | 0 | 6 | 81 | 21 | 0 |
| SW187 | 1595 | 17 | 12 | 0 | 0 | 12 | 107473 | 106786 | 1583 | 1581 | 0 | 0 | 3 | 33 | 15 | 0 |
| SW190 | 1213 | 90 | 24 | 0 | 0 | 24 | 1620907 | 1608836 | 1189 | 1183 | 0 | 0 | 58 | 713 | 27 | 0 |
| SW216 | 1232 | 7 | 4 | 0 | 0 | 4 | 15643 | 15463 | 1228 | 1228 | 0 | 0 | 3 | 41 | 17 | 0 |
| SW218 | 1201 | 42 | 37 | 0 | 0 | 37 | 1074383 | 1063905 | 1164 | 1163 | 0 | 0 | 4 | 57 | 21 | 0 |
| TR157 | 531 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 531 | 530 | 0 | 0 | 7 | 144 | 36 | 0 |
| TR251 | 1822 | 43 | 31 | 0 | 0 | 31 | 169196 | 166340 | 1791 | 1785 | 1 | 1 | 2 | 57 | 37 | 2 |
| TR284 | 1274 | 29 | 18 | 0 | 0 | 18 | 137970 | 136058 | 1256 | 1256 | 0 | 0 | 11 | 191 | 60 | 1 |
| TR287 | 2005 | 26 | 9 | 0 | 0 | 9 | 544012 | 540054 | 1996 | 1993 | 0 | 0 | 14 | 187 | 30 | 1 |
| TR54 | 1675 | 13 | 4 | 0 | 0 | 4 | 2571 | 2514 | 1671 | 1669 | 0 | 0 | 6 | 126 | 54 | 0 |
| TR94 | 905 | 4 | 1 | 0 | 0 | 1 | 218 | 83 | 904 | 903 | 0 | 0 | 1 | 9 | 9 | 0 |

## The bridge test: what the closing would raise and what was put back

"My closing" is my own 3x3 closing of the plain mask at half cover (outside the frame counts as ground). Put back = my closing would raise the pixel, the function did not.

| weapon | my closing would raise | raised by the function but not in my closing | px put back | in how many clumps | largest clump | put back in open ground | put back in slits | put back in real openings | real openings with px put back | each of them one hole after | each would be more than one hole without the put-back | same list as the function's |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | 12565 | 0 | 516 | 23 | 153 | 0 | 0 | 516 | 2 | True | True | True |
| BD191 | 9874 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| BD195A | 19559 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| BD195B | 19559 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| BD197 | 19617 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| BD201 | 16284 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| BD77 | 16587 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| SW127 | 7989 | 0 | 44 | 2 | 24 | 0 | 0 | 44 | 1 | True | True | True |
| SW184 | 13251 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| SW187 | 15117 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| SW190 | 29653 | 0 | 661 | 23 | 159 | 0 | 0 | 661 | 6 | True | True | True |
| SW216 | 8201 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| SW218 | 27936 | 0 | 209 | 10 | 45 | 0 | 0 | 209 | 5 | True | True | True |
| TR157 | 5723 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| TR251 | 17881 | 0 | 83 | 8 | 49 | 0 | 0 | 83 | 4 | True | True | True |
| TR284 | 14149 | 0 | 19 | 3 | 8 | 0 | 0 | 19 | 1 | True | True | True |
| TR287 | 22480 | 0 | 96 | 4 | 47 | 0 | 0 | 96 | 3 | True | True | True |
| TR54 | 10151 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | True | True | True |
| TR94 | 4811 | 0 | 41 | 2 | 32 | 0 | 0 | 41 | 1 | True | True | True |

Px put back, sum over the weapons (BD195B left out, it has none of its own): 1669, against 13,847 on the 2:52 AM file.

Real openings with pixels put back, every one (box, px before > after, px put back, holes it would be without the put-back):

- BD140 [1209, 2612, 1494, 3105]: 72162 > 71909, put back 127, would be 3
- BD140 [1577, 3330, 1833, 3980]: 64033 > 63731, put back 389, would be 10
- SW127 [1263, 4472, 1689, 5467]: 302926 > 302217, put back 44, would be 2
- SW190 [942, 1109, 1746, 2800]: 266940 > 264124, put back 478, would be 6
- SW190 [1127, 1675, 1343, 2293]: 67887 > 67339, put back 4, would be 2
- SW190 [1533, 1892, 1608, 1995]: 3755 > 3716, put back 19, would be 2
- SW190 [1850, 2075, 2005, 2280]: 15180 > 14954, put back 93, would be 2
- SW190 [1833, 2524, 1995, 2603]: 6704 > 6613, put back 50, would be 2
- SW190 [1887, 3465, 2203, 4830]: 218701 > 216995, put back 17, would be 2
- SW218 [1645, 1835, 1766, 2008]: 14915 > 14809, put back 57, would be 2
- SW218 [1356, 1850, 1405, 1970]: 3270 > 3216, put back 35, would be 2
- SW218 [1197, 2300, 2028, 3785]: 473889 > 472089, put back 36, would be 2
- SW218 [840, 2439, 1042, 2667]: 21934 > 21615, put back 63, would be 4
- SW218 [2135, 2661, 2230, 2782]: 5011 > 4919, put back 18, would be 2
- TR251 [1307, 643, 1403, 738]: 4053 > 3937, put back 13, would be 2
- TR251 [1134, 763, 1245, 875]: 5437 > 5306, put back 6, would be 3
- TR251 [833, 1079, 967, 1217]: 8164 > 7853, put back 10, would be 2
- TR251 [576, 1512, 752, 1675]: 11535 > 11282, put back 54, would be 2
- TR284 [2231, 2939, 2275, 3035]: 3567 > 3470, put back 19, would be 3
- TR287 [1250, 675, 1865, 1206]: 180913 > 180120, put back 2, would be 2
- TR287 [1998, 687, 2350, 1701]: 174533 > 173263, put back 49, would be 2
- TR287 [2109, 5926, 2126, 5945]: 90 > 79, put back 45, would be 2
- TR94 [2019, 5992, 2064, 6062]: 218 > 83, put back 41, would be 3

Put-back groups one by one (groups joined by sides; test: were this group alone raised, would its opening be in more than one piece):

| weapon | groups by sides | largest | groups that would part nothing |
|---|---|---|---|
| BD140 | 24 | 153 | 24 |
| BD191 | 0 | 0 | 0 |
| BD195A | 0 | 0 | 0 |
| BD195B | 0 | 0 | 0 |
| BD197 | 0 | 0 | 0 |
| BD201 | 0 | 0 | 0 |
| BD77 | 0 | 0 | 0 |
| SW127 | 2 | 24 | 2 |
| SW184 | 0 | 0 | 0 |
| SW187 | 0 | 0 | 0 |
| SW190 | 23 | 159 | 21 |
| SW216 | 0 | 0 | 0 |
| SW218 | 10 | 45 | 8 |
| TR157 | 0 | 0 | 0 |
| TR251 | 8 | 49 | 6 |
| TR284 | 3 | 8 | 3 |
| TR287 | 4 | 47 | 2 |
| TR54 | 0 | 0 | 0 |
| TR94 | 2 | 32 | 0 |

- parts nothing by itself: BD140 group box [1209, 2684, 1217, 2720], 89 px, in the opening [1209, 2612, 1494, 3105]
- parts nothing by itself: BD140 group box [1213, 2726, 1216, 2729], 6 px, in the opening [1209, 2612, 1494, 3105]
- parts nothing by itself: BD140 group box [1215, 2733, 1221, 2746], 32 px, in the opening [1209, 2612, 1494, 3105]
- parts nothing by itself: BD140 group box [1590, 3725, 1594, 3728], 7 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1590, 3731, 1592, 3736], 8 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1593, 3731, 1595, 3736], 7 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1590, 3738, 1598, 3749], 30 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1597, 3755, 1602, 3760], 12 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1605, 3773, 1610, 3784], 26 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1609, 3785, 1618, 3800], 42 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1618, 3798, 1620, 3801], 4 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1617, 3803, 1619, 3804], 2 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1619, 3805, 1623, 3810], 10 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1623, 3808, 1625, 3811], 4 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1622, 3812, 1630, 3825], 48 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1631, 3823, 1633, 3826], 4 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1633, 3826, 1635, 3829], 4 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1637, 3832, 1638, 3834], 2 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1638, 3835, 1640, 3837], 4 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1640, 3837, 1641, 3839], 2 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1642, 3840, 1643, 3842], 2 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1640, 3843, 1645, 3847], 10 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1681, 3895, 1685, 3899], 8 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: BD140 group box [1686, 3900, 1745, 3947], 153 px, in the opening [1577, 3330, 1833, 3980]
- parts nothing by itself: SW127 group box [1265, 4901, 1267, 4914], 24 px, in the opening [1263, 4472, 1689, 5467]
- parts nothing by itself: SW127 group box [1264, 4920, 1266, 4930], 20 px, in the opening [1263, 4472, 1689, 5467]
- parts nothing by itself: SW190 group box [979, 2210, 994, 2250], 90 px, in the opening [942, 1109, 1746, 2800]
- parts nothing by itself: SW190 group box [993, 2253, 997, 2258], 10 px, in the opening [942, 1109, 1746, 2800]
- parts nothing by itself: SW190 group box [1420, 2714, 1451, 2728], 97 px, in the opening [942, 1109, 1746, 2800]
- parts nothing by itself: SW190 group box [1451, 2726, 1495, 2748], 159 px, in the opening [942, 1109, 1746, 2800]
- parts nothing by itself: SW190 group box [1498, 2747, 1514, 2757], 44 px, in the opening [942, 1109, 1746, 2800]
- parts nothing by itself: SW190 group box [1577, 2770, 1584, 2777], 25 px, in the opening [942, 1109, 1746, 2800]
- parts nothing by itself: SW190 group box [1585, 2773, 1588, 2775], 4 px, in the opening [942, 1109, 1746, 2800]
- parts nothing by itself: SW190 group box [1587, 2776, 1590, 2779], 6 px, in the opening [942, 1109, 1746, 2800]
- parts nothing by itself: SW190 group box [1600, 1914, 1603, 1920], 13 px, in the opening [1533, 1892, 1608, 1995]
- parts nothing by itself: SW190 group box [1600, 1939, 1602, 1942], 6 px, in the opening [1533, 1892, 1608, 1995]
- parts nothing by itself: SW190 group box [1939, 2091, 1952, 2108], 43 px, in the opening [1850, 2075, 2005, 2280]
- parts nothing by itself: SW190 group box [1921, 2109, 1939, 2127], 50 px, in the opening [1850, 2075, 2005, 2280]
- parts nothing by itself: SW190 group box [1962, 2528, 1974, 2531], 18 px, in the opening [1833, 2524, 1995, 2603]
- parts nothing by itself: SW190 group box [1937, 2530, 1956, 2534], 32 px, in the opening [1833, 2524, 1995, 2603]
- parts nothing by itself: SW190 group box [1893, 3926, 1894, 3927], 1 px, in the opening [1887, 3465, 2203, 4830]
- parts nothing by itself: SW190 group box [1893, 4037, 1894, 4038], 1 px, in the opening [1887, 3465, 2203, 4830]
- parts nothing by itself: SW190 group box [1893, 4049, 1894, 4050], 1 px, in the opening [1887, 3465, 2203, 4830]
- parts nothing by itself: SW190 group box [1893, 4065, 1894, 4067], 2 px, in the opening [1887, 3465, 2203, 4830]
- parts nothing by itself: SW190 group box [1893, 4077, 1894, 4078], 1 px, in the opening [1887, 3465, 2203, 4830]
- parts nothing by itself: SW190 group box [1893, 4080, 1894, 4081], 1 px, in the opening [1887, 3465, 2203, 4830]
- parts nothing by itself: SW190 group box [1891, 4134, 1894, 4139], 10 px, in the opening [1887, 3465, 2203, 4830]
- parts nothing by itself: SW218 group box [1764, 1897, 1766, 1903], 12 px, in the opening [1645, 1835, 1766, 2008]
- parts nothing by itself: SW218 group box [1758, 1906, 1765, 1929], 45 px, in the opening [1645, 1835, 1766, 2008]
- parts nothing by itself: SW218 group box [1357, 1897, 1360, 1907], 19 px, in the opening [1356, 1850, 1405, 1970]
- parts nothing by itself: SW218 group box [1359, 1910, 1362, 1919], 16 px, in the opening [1356, 1850, 1405, 1970]
- parts nothing by itself: SW218 group box [1039, 2519, 1041, 2521], 4 px, in the opening [840, 2439, 1042, 2667]
- parts nothing by itself: SW218 group box [1038, 2524, 1042, 2537], 30 px, in the opening [840, 2439, 1042, 2667]
- parts nothing by itself: SW218 group box [1034, 2539, 1038, 2552], 25 px, in the opening [840, 2439, 1042, 2667]
- parts nothing by itself: SW218 group box [1033, 2555, 1035, 2557], 4 px, in the opening [840, 2439, 1042, 2667]
- parts nothing by itself: TR251 group box [1380, 643, 1385, 647], 11 px, in the opening [1307, 643, 1403, 738]
- parts nothing by itself: TR251 group box [1382, 651, 1383, 653], 2 px, in the opening [1307, 643, 1403, 738]
- parts nothing by itself: TR251 group box [871, 1185, 875, 1187], 8 px, in the opening [833, 1079, 967, 1217]
- parts nothing by itself: TR251 group box [867, 1186, 868, 1188], 2 px, in the opening [833, 1079, 967, 1217]
- parts nothing by itself: TR251 group box [666, 1651, 686, 1664], 49 px, in the opening [576, 1512, 752, 1675]
- parts nothing by itself: TR251 group box [689, 1664, 691, 1667], 5 px, in the opening [576, 1512, 752, 1675]
- parts nothing by itself: TR284 group box [2270, 2942, 2272, 2945], 5 px, in the opening [2231, 2939, 2275, 3035]
- parts nothing by itself: TR284 group box [2265, 2943, 2269, 2947], 8 px, in the opening [2231, 2939, 2275, 3035]
- parts nothing by itself: TR284 group box [2273, 2944, 2275, 2947], 6 px, in the opening [2231, 2939, 2275, 3035]
- parts nothing by itself: TR287 group box [2004, 1452, 2006, 1453], 2 px, in the opening [1998, 687, 2350, 1701]
- parts nothing by itself: TR287 group box [2002, 1463, 2007, 1487], 47 px, in the opening [1998, 687, 2350, 1701]

### Thin real openings (deepest point over 2.0 but not over 3.0 px), every one

- BD197 [390, 3566, 395, 3577]: 34 > 28 px, deepest 2.83, 1 hole after
- TR284 [1767, 6137, 1779, 6142]: 51 > 46 px, deepest 3.00, 1 hole after
- TR287 [2109, 5926, 2126, 5945]: 90 > 79 px, deepest 2.24, 1 hole after
- TR94 [2019, 5992, 2064, 6062]: 218 > 83 px, deepest 2.24, 1 hole after

### Slits over 200 px (3b), every one

- BD140 box [2113, 1665, 2119, 1797]: 215 px before, 12 left in 1 piece(s), largest 12, deepest point 2.00 px. Same in the function's list: True
- BD195A box [1818, 422, 1840, 591]: 295 px before, 12 left in 1 piece(s), largest 12, deepest point 2.00 px. Same in the function's list: True
- BD195A box [1140, 572, 1254, 725]: 391 px before, 9 left in 1 piece(s), largest 9, deepest point 2.00 px. Same in the function's list: True
- BD195A box [1292, 778, 1373, 891]: 221 px before, 0 left in 0 piece(s), largest 0, deepest point 1.41 px. Same in the function's list: True
- BD195B box [1818, 422, 1840, 591]: 295 px before, 12 left in 1 piece(s), largest 12, deepest point 2.00 px. Same in the function's list: True
- BD195B box [1140, 572, 1254, 725]: 391 px before, 9 left in 1 piece(s), largest 9, deepest point 2.00 px. Same in the function's list: True
- BD195B box [1292, 778, 1373, 891]: 221 px before, 0 left in 0 piece(s), largest 0, deepest point 1.41 px. Same in the function's list: True
- TR251 box [792, 3617, 1005, 3814]: 659 px before, 64 left in 5 piece(s), largest 17, deepest point 2.00 px. Same in the function's list: True

### Real openings that lost rim, every one (box, px before > after, deepest point)

- BD140 [1979, 3640, 2183, 3973]: 39025 > 38608, deepest 71.70
- BD140 [1577, 3330, 1833, 3980]: 64033 > 63731, deepest 54.08
- BD140 [1209, 2612, 1494, 3105]: 72162 > 71909, deepest 92.66
- BD140 [1964, 3870, 2345, 4503]: 157425 > 157211, deepest 177.08
- BD140 [2090, 3423, 2430, 4001]: 47727 > 47539, deepest 63.79
- BD140 [1785, 3519, 1841, 3773]: 9045 > 8919, deepest 22.80
- BD140 [2013, 3543, 2202, 3705]: 9892 > 9806, deepest 28.28
- BD195A [1005, 2289, 1352, 2675]: 55035 > 54769, deepest 92.18
- BD195A [2245, 2286, 2592, 2673]: 55653 > 55394, deepest 93.23
- BD195A [2047, 2407, 2313, 2811]: 53807 > 53605, deepest 91.20
- BD195A [1858, 2453, 2083, 2842]: 51289 > 51125, deepest 87.09
- BD195A [2364, 2177, 2749, 2525]: 53839 > 53689, deepest 91.83
- BD195A [1285, 2410, 1552, 2807]: 52591 > 52441, deepest 89.94
- BD195A [849, 2178, 1239, 2522]: 53483 > 53337, deepest 90.60
- BD195A [2477, 2730, 2572, 2948]: 10773 > 10682, deepest 31.00
- BD195A [1023, 2732, 1118, 3003]: 11799 > 11727, deepest 30.07
- BD195A [1513, 2455, 1738, 2838]: 50539 > 50479, deepest 89.50
- BD195B [1005, 2289, 1352, 2675]: 55035 > 54769, deepest 92.18
- BD195B [2245, 2286, 2592, 2673]: 55653 > 55394, deepest 93.23
- BD195B [2047, 2407, 2313, 2811]: 53807 > 53605, deepest 91.20
- BD195B [1858, 2453, 2083, 2842]: 51289 > 51125, deepest 87.09
- BD195B [2364, 2177, 2749, 2525]: 53839 > 53689, deepest 91.83
- BD195B [1285, 2410, 1552, 2807]: 52591 > 52441, deepest 89.94
- BD195B [849, 2178, 1239, 2522]: 53483 > 53337, deepest 90.60
- BD195B [2477, 2730, 2572, 2948]: 10773 > 10682, deepest 31.00
- BD195B [1023, 2732, 1118, 3003]: 11799 > 11727, deepest 30.07
- BD195B [1513, 2455, 1738, 2838]: 50539 > 50479, deepest 89.50
- BD197 [1685, 664, 2933, 2187]: 578829 > 577607, deepest 192.60
- BD197 [396, 2418, 492, 3421]: 42210 > 41310, deepest 36.01
- BD197 [2694, 973, 2858, 1173]: 13922 > 13621, deepest 48.83
- BD197 [2392, 649, 2576, 830]: 14632 > 14357, deepest 46.86
- BD197 [2913, 1827, 3039, 2006]: 12644 > 12397, deepest 46.84
- BD197 [1968, 532, 2165, 641]: 14120 > 13947, deepest 48.17
- BD197 [2890, 1393, 3021, 1560]: 12459 > 12290, deepest 45.54
- BD197 [1673, 1775, 1765, 1876]: 5434 > 5281, deepest 27.51
- BD197 [1629, 687, 1777, 862]: 12256 > 12135, deepest 47.41
- BD197 [1474, 1773, 1568, 1876]: 6147 > 6051, deepest 30.41
- BD197 [1534, 1106, 1708, 1197]: 9912 > 9817, deepest 31.02
- BD197 [490, 1792, 526, 1885]: 1790 > 1703, deepest 12.37
- BD197 [2729, 1719, 2783, 1748]: 997 > 941, deepest 11.00
- BD197 [1584, 3870, 1675, 3948]: 5686 > 5678, deepest 37.44
- BD197 [390, 3566, 395, 3577]: 34 > 28, deepest 2.83
- BD201 [2798, 1254, 4168, 1457]: 139247 > 138244, deepest 78.03
- BD201 [4405, 1410, 4772, 1562]: 23733 > 23272, deepest 52.55
- BD201 [1327, 1270, 1772, 1617]: 103220 > 102780, deepest 138.36
- BD201 [368, 2134, 435, 2207]: 3424 > 3302, deepest 24.17
- BD201 [1546, 612, 1653, 715]: 5502 > 5381, deepest 24.84
- BD201 [1415, 300, 1493, 475]: 8243 > 8142, deepest 31.32
- BD201 [2672, 1256, 2720, 1297]: 1250 > 1183, deepest 14.76
- BD201 [4313, 1340, 4369, 1412]: 2186 > 2129, deepest 19.70
- BD201 [1617, 714, 1663, 745]: 1023 > 1004, deepest 11.40
- BD77 [1654, 902, 2629, 5519]: 2195525 > 2193421, deepest 450.75
- BD77 [1562, 1382, 2402, 4203]: 268913 > 268040, deepest 57.49
- BD77 [1472, 1663, 2206, 4030]: 217952 > 217233, deepest 54.12
- BD77 [1304, 1998, 1884, 3687]: 161964 > 161304, deepest 56.75
- BD77 [1389, 1858, 2039, 3863]: 187417 > 186846, deepest 55.95
- BD77 [1227, 2093, 1743, 3516]: 135270 > 134702, deepest 55.36
- BD77 [1152, 2163, 1614, 3333]: 110915 > 110451, deepest 55.54
- BD77 [1095, 2212, 1492, 3150]: 86450 > 86102, deepest 51.20
- BD77 [813, 2135, 1372, 2950]: 224489 > 224345, deepest 194.64
- SW127 [1263, 4472, 1689, 5467]: 302926 > 302217, deepest 201.10
- SW184 [1757, 2535, 1918, 2723]: 14612 > 14350, deepest 45.61
- SW184 [1474, 2533, 1653, 2757]: 15213 > 15104, deepest 43.97
- SW184 [1713, 1560, 1875, 1661]: 9905 > 9810, deepest 27.46
- SW184 [2678, 2447, 2765, 2503]: 2586 > 2539, deepest 20.62
- SW184 [2927, 2594, 3013, 2683]: 5486 > 5445, deepest 30.02
- SW184 [2811, 2488, 2912, 2593]: 7380 > 7354, deepest 34.83
- SW184 [1522, 1562, 1588, 1655]: 4785 > 4761, deepest 27.66
- SW184 [1604, 1559, 1679, 1661]: 6539 > 6519, deepest 35.00
- SW184 [1443, 1570, 1490, 1644]: 1969 > 1955, deepest 14.76
- SW187 [1387, 2935, 1643, 2986]: 7559 > 7350, deepest 21.38
- SW187 [1974, 2940, 2243, 2987]: 8473 > 8269, deepest 23.00
- SW187 [1785, 3068, 1838, 3228]: 7214 > 7134, deepest 25.00
- SW187 [1784, 1790, 1838, 2205]: 19261 > 19215, deepest 25.00
- SW187 [1975, 3379, 2143, 3416]: 3795 > 3750, deepest 16.49
- SW187 [1784, 1287, 1836, 1703]: 19353 > 19320, deepest 25.00
- SW187 [1785, 2303, 1838, 2717]: 19132 > 19113, deepest 26.00
- SW187 [1785, 3488, 1838, 3738]: 12165 > 12148, deepest 26.00
- SW187 [1785, 2813, 1838, 2859]: 1624 > 1614, deepest 19.00
- SW187 [1784, 3370, 1840, 3418]: 2448 > 2438, deepest 23.00
- SW187 [1785, 2933, 1837, 2989]: 2614 > 2606, deepest 25.00
- SW187 [1475, 3377, 1645, 3415]: 3835 > 3829, deepest 17.00
- SW190 [942, 1109, 1746, 2800]: 266940 > 264124, deepest 110.64
- SW190 [1861, 1107, 2660, 2805]: 273514 > 271227, deepest 113.53
- SW190 [1887, 3465, 2203, 4830]: 218701 > 216995, deepest 138.24
- SW190 [1403, 3480, 1716, 4827]: 217121 > 216247, deepest 136.19
- SW190 [1127, 1675, 1343, 2293]: 67887 > 67339, deepest 78.01
- SW190 [2278, 1697, 2475, 2282]: 61087 > 60605, deepest 73.60
- SW190 [1720, 1651, 1883, 1862]: 17314 > 16893, deepest 57.69
- SW190 [1605, 2077, 1755, 2275]: 14918 > 14503, deepest 50.22
- SW190 [1312, 4473, 1717, 5160]: 131633 > 131327, deepest 131.88
- SW190 [1888, 4475, 2295, 5163]: 132788 > 132502, deepest 135.09
- SW190 [1422, 1987, 1528, 2268]: 15553 > 15289, deepest 43.42
- SW190 [1575, 1307, 2043, 1448]: 33204 > 32973, deepest 52.47
- SW190 [1850, 2075, 2005, 2280]: 15180 > 14954, deepest 50.99
- SW190 [1897, 1553, 2180, 1763]: 36145 > 35982, deepest 76.42
- SW190 [1437, 1554, 1702, 1758]: 34048 > 33885, deepest 80.60
- SW190 [2007, 3790, 2193, 4227]: 15722 > 15569, deepest 25.08
- SW190 [1640, 2528, 1773, 2600]: 4734 > 4582, deepest 25.71
- SW190 [1865, 2358, 1965, 2411]: 3009 > 2892, deepest 21.10
- SW190 [1637, 2359, 1735, 2410]: 2856 > 2750, deepest 21.38
- SW190 [1412, 3757, 1606, 4228]: 18618 > 18522, deepest 27.00
- SW190 [1833, 2524, 1995, 2603]: 6704 > 6613, deepest 30.27
- SW190 [2077, 1990, 2201, 2336]: 25566 > 25492, deepest 55.87
- SW190 [1992, 1904, 2073, 2003]: 3910 > 3855, deepest 24.76
- SW190 [1533, 1892, 1608, 1995]: 3755 > 3716, deepest 23.85
- SW216 [1879, 2205, 1910, 2413]: 5030 > 4978, deepest 15.00
- SW216 [1870, 3613, 1893, 3742]: 1786 > 1735, deepest 9.22
- SW216 [1682, 2867, 1721, 3153]: 7745 > 7705, deepest 18.79
- SW216 [1692, 4075, 1721, 4155]: 1082 > 1045, deepest 9.85
- SW218 [1197, 2300, 2028, 3785]: 473889 > 472089, deepest 135.72
- SW218 [1477, 2160, 1747, 2279]: 15044 > 14256, deepest 47.00
- SW218 [2067, 2320, 2386, 2665]: 34775 > 34079, deepest 42.19
- SW218 [873, 2781, 1083, 3197]: 38985 > 38394, deepest 71.11
- SW218 [1065, 3038, 1248, 3357]: 28504 > 28058, deepest 70.26
- SW218 [3097, 1384, 3311, 1598]: 27232 > 26814, deepest 59.41
- SW218 [3212, 2972, 3378, 3093]: 15790 > 15375, deepest 46.96
- SW218 [2300, 595, 2492, 820]: 27411 > 27008, deepest 63.56
- SW218 [2915, 1012, 3121, 1233]: 26871 > 26509, deepest 61.29
- SW218 [3187, 2600, 3408, 2788]: 27355 > 27005, deepest 58.25
- SW218 [1500, 1259, 1723, 1455]: 28351 > 28014, deepest 60.00
- SW218 [3177, 1789, 3400, 1990]: 27867 > 27535, deepest 57.01
- SW218 [2632, 736, 2847, 955]: 27853 > 27523, deepest 65.37
- SW218 [3187, 2193, 3410, 2383]: 27640 > 27320, deepest 57.49
- SW218 [840, 2439, 1042, 2667]: 21934 > 21615, deepest 44.20
- SW218 [972, 2319, 1153, 2452]: 8867 > 8581, deepest 34.89
- SW218 [2144, 2782, 2358, 3198]: 39970 > 39709, deepest 73.36
- SW218 [1903, 647, 2126, 873]: 28536 > 28307, deepest 63.51
- SW218 [1598, 889, 1821, 1112]: 29692 > 29521, deepest 65.19
- SW218 [1634, 5229, 1715, 5355]: 4387 > 4242, deepest 24.17
- SW218 [1625, 2399, 1730, 2537]: 6716 > 6577, deepest 33.24
- SW218 [2353, 2702, 2406, 2785]: 2376 > 2240, deepest 18.36
- SW218 [1475, 2404, 1601, 2541]: 7677 > 7549, deepest 33.97
- SW218 [1459, 1839, 1575, 2002]: 14148 > 14025, deepest 53.45
- SW218 [1550, 1634, 1670, 1722]: 5531 > 5412, deepest 21.93
- SW218 [1975, 3030, 2160, 3357]: 29544 > 29429, deepest 73.01
- SW218 [1645, 1835, 1766, 2008]: 14915 > 14809, deepest 55.01
- SW218 [993, 2658, 1083, 2778]: 5062 > 4958, deepest 28.84
- SW218 [1745, 5320, 1792, 5408]: 2236 > 2140, deepest 15.03
- SW218 [2135, 2661, 2230, 2782]: 5011 > 4919, deepest 28.30
- SW218 [1515, 5222, 1601, 5347]: 4846 > 4780, deepest 27.66
- SW218 [1537, 5119, 1598, 5191]: 2006 > 1949, deepest 19.10
- SW218 [1437, 5318, 1486, 5385]: 1452 > 1396, deepest 13.93
- SW218 [1356, 1850, 1405, 1970]: 3270 > 3216, deepest 16.28
- SW218 [1543, 5372, 1605, 5512]: 4423 > 4374, deepest 24.33
- SW218 [1825, 1856, 1865, 1955]: 2322 > 2301, deepest 15.30
- SW218 [817, 2703, 867, 2780]: 1895 > 1877, deepest 18.00
- TR251 [833, 1079, 967, 1217]: 8164 > 7853, deepest 36.36
- TR251 [492, 1782, 688, 1963]: 14612 > 14311, deepest 46.75
- TR251 [576, 1512, 752, 1675]: 11535 > 11282, deepest 41.23
- TR251 [694, 1279, 842, 1425]: 9130 > 8933, deepest 38.08
- TR251 [469, 2412, 683, 2613]: 19141 > 18958, deepest 54.63
- TR251 [673, 3004, 843, 3185]: 12932 > 12756, deepest 45.31
- TR251 [822, 3251, 968, 3402]: 10090 > 9933, deepest 43.01
- TR251 [978, 910, 1100, 1038]: 6535 > 6390, deepest 32.76
- TR251 [1134, 763, 1245, 875]: 5437 > 5306, deepest 29.07
- TR251 [456, 2083, 652, 2288]: 17799 > 17672, deepest 53.08
- TR251 [1307, 643, 1403, 738]: 4053 > 3937, deepest 24.76
- TR251 [548, 2725, 743, 2920]: 15720 > 15611, deepest 51.08
- TR251 [2727, 1122, 2763, 1167]: 1143 > 1046, deepest 14.00
- TR251 [1495, 544, 1575, 618]: 3107 > 3030, deepest 22.56
- TR251 [2729, 1010, 2763, 1052]: 1097 > 1023, deepest 15.00
- TR251 [1142, 3602, 1255, 3720]: 6180 > 6120, deepest 31.06
- TR251 [2717, 1237, 2770, 1280]: 1489 > 1431, deepest 12.17
- TR251 [982, 3448, 1105, 3577]: 7203 > 7146, deepest 35.00
- TR251 [2934, 897, 2970, 938]: 1028 > 980, deepest 13.00
- TR251 [2559, 1008, 2593, 1047]: 1046 > 1020, deepest 13.15
- TR251 [2562, 785, 2593, 825]: 1008 > 984, deepest 14.00
- TR251 [2938, 673, 2968, 710]: 892 > 871, deepest 13.15
- TR251 [2730, 667, 2758, 707]: 873 > 853, deepest 13.00
- TR251 [2561, 672, 2591, 710]: 894 > 878, deepest 12.00
- TR251 [2927, 563, 2977, 609]: 1515 > 1500, deepest 13.00
- TR251 [2729, 782, 2759, 820]: 907 > 892, deepest 13.00
- TR251 [2729, 897, 2762, 935]: 993 > 979, deepest 14.00
- TR251 [2561, 898, 2591, 935]: 902 > 892, deepest 13.00
- TR251 [2548, 560, 2599, 603]: 1429 > 1422, deepest 13.00
- TR251 [2937, 787, 2968, 823]: 919 > 913, deepest 14.00
- TR251 [2722, 549, 2767, 595]: 1423 > 1418, deepest 15.00
- TR284 [2452, 2258, 2613, 2545]: 27180 > 26919, deepest 63.79
- TR284 [954, 1930, 1090, 2287]: 18763 > 18538, deepest 47.43
- TR284 [2452, 1931, 2591, 2162]: 14988 > 14771, deepest 48.88
- TR284 [1267, 2692, 1310, 2791]: 3475 > 3287, deepest 20.00
- TR284 [932, 2315, 1095, 2546]: 25432 > 25259, deepest 64.20
- TR284 [1146, 2003, 1285, 2255]: 12954 > 12821, deepest 38.33
- TR284 [2600, 2397, 2640, 2471]: 2151 > 2043, deepest 19.00
- TR284 [905, 2407, 946, 2468]: 2030 > 1929, deepest 19.00
- TR284 [2231, 2939, 2275, 3035]: 3567 > 3470, deepest 21.95
- TR284 [2230, 2692, 2276, 2790]: 3651 > 3565, deepest 22.00
- TR284 [2252, 2001, 2395, 2162]: 10207 > 10135, deepest 40.00
- TR284 [1103, 2355, 1123, 2400]: 589 > 525, deepest 8.00
- TR284 [1269, 2447, 1313, 2552]: 3735 > 3688, deepest 22.00
- TR284 [1265, 2935, 1310, 3035]: 3679 > 3632, deepest 22.00
- TR284 [1883, 5185, 1913, 5232]: 614 > 581, deepest 7.62
- TR284 [2418, 2352, 2448, 2417]: 1240 > 1210, deepest 13.00
- TR284 [2230, 2449, 2274, 2552]: 3664 > 3639, deepest 22.00
- TR284 [1767, 6137, 1779, 6142]: 51 > 46, deepest 3.00
- TR287 [1998, 687, 2350, 1701]: 174533 > 173263, deepest 128.14
- TR287 [1250, 675, 1865, 1206]: 180913 > 180120, deepest 172.70
- TR287 [2372, 2574, 2748, 3033]: 65659 > 65291, deepest 89.14
- TR287 [2440, 2939, 2608, 3151]: 12693 > 12347, deepest 35.38
- TR287 [2627, 2715, 2774, 2970]: 11877 > 11534, deepest 32.45
- TR287 [1230, 1327, 1645, 1693]: 88974 > 88636, deepest 140.09
- TR287 [2788, 2545, 2862, 2703]: 3384 > 3085, deepest 14.76
- TR287 [2506, 1847, 2643, 1936]: 5889 > 5699, deepest 31.78
- TR287 [2109, 5926, 2126, 5945]: 90 > 79, deepest 2.24
- TR54 [1382, 1451, 1409, 1478]: 501 > 478, deepest 10.30
- TR54 [1497, 3081, 1531, 3118]: 767 > 752, deepest 10.05
- TR54 [1502, 1965, 1537, 1998]: 656 > 643, deepest 10.00
- TR54 [1544, 2508, 1578, 2540]: 647 > 641, deepest 8.60
- TR94 [2019, 5992, 2064, 6062]: 218 > 83, deepest 2.24

### New holes deeper than 2.0 px, made of ground that was open before

- SW127 [1890, 6119, 1926, 6136]: 150 px, deepest 2.83
- SW127 [1655, 6135, 1661, 6140]: 29 px, deepest 3.00
- TR251 [607, 3382, 615, 3388]: 37 px, deepest 2.83
- TR251 [1614, 6053, 1619, 6058]: 20 px, deepest 2.24
- TR284 [1588, 5960, 1598, 5973]: 60 px, deepest 2.83
- TR287 [2445, 3555, 2450, 3560]: 24 px, deepest 2.83

## Test 5: pieces

| weapon | pieces before | after | over 200 px before | joined: 6 px or under | 7 to 200 px | over 200 px | largest joined px | bridge px on exact ground colour | largest clump of raised px on exact ground |
|---|---|---|---|---|---|---|---|---|---|
| BD140 | 278 | 70 | 2 | 182 | 25 | 1 | 229 | 2 | 1 |
| BD191 | 573 | 28 | 2 | 527 | 17 | 1 | 268 | 0 | 0 |
| BD195A | 908 | 43 | 4 | 821 | 41 | 3 | 1021 | 4 | 2 |
| BD195B | 908 | 43 | 4 | 821 | 41 | 3 | 1021 | 4 | 2 |
| BD197 | 1331 | 96 | 1 | 1120 | 115 | 0 | 90 | 0 | 2 |
| BD201 | 956 | 25 | 1 | 879 | 52 | 0 | 99 | 0 | 2 |
| BD77 | 562 | 46 | 4 | 455 | 59 | 2 | 707 | 0 | 1 |
| SW127 | 455 | 26 | 1 | 340 | 89 | 0 | 111 | 2 | 1 |
| SW184 | 673 | 31 | 2 | 621 | 21 | 0 | 25 | 0 | 0 |
| SW187 | 556 | 37 | 1 | 479 | 40 | 0 | 61 | 3 | 2 |
| SW190 | 2168 | 501 | 1 | 1488 | 179 | 0 | 127 | 1 | 1 |
| SW216 | 357 | 35 | 1 | 314 | 8 | 0 | 40 | 0 | 1 |
| SW218 | 1688 | 64 | 1 | 1500 | 124 | 0 | 57 | 1 | 1 |
| TR157 | 363 | 65 | 2 | 261 | 37 | 0 | 80 | 0 | 0 |
| TR251 | 984 | 68 | 1 | 881 | 35 | 0 | 46 | 24 | 3 |
| TR284 | 780 | 48 | 1 | 690 | 42 | 0 | 117 | 0 | 1 |
| TR287 | 1321 | 84 | 2 | 1151 | 85 | 1 | 341 | 0 | 1 |
| TR54 | 239 | 34 | 1 | 186 | 19 | 0 | 78 | 9 | 4 |
| TR94 | 116 | 22 | 1 | 77 | 17 | 0 | 71 | 2 | 2 |

Joined pieces over 200 px:

- BD140: piece of 229 px, box [1224, 2478, 1333, 2541]
- BD191: piece of 268 px, box [1697, 3936, 1698, 4204]
- BD195A: piece of 1021 px, box [2513, 3004, 2515, 3594]
- BD195A: piece of 378 px, box [2167, 3260, 2169, 3589]
- BD195A: piece of 333 px, box [2642, 2759, 2644, 3040]
- BD195B: piece of 1021 px, box [2513, 3004, 2515, 3594]
- BD195B: piece of 378 px, box [2167, 3260, 2169, 3589]
- BD195B: piece of 333 px, box [2642, 2759, 2644, 3040]
- BD77: piece of 707 px, box [3105, 2094, 3107, 2467]
- BD77: piece of 412 px, box [3105, 2583, 3108, 2839]
- TR287: piece of 341 px, box [2032, 3991, 2033, 4332]

## The function's own facts beside my counts

Compared per weapon: px lower, px raised, raised regions, largest region px, raised on exact ground, holes before, holes after, new holes from open ground, real openings before, real openings px before, real openings px after, slits before, slits shut, slits over 200 before, slits over 200 shut or 200 or under, new holes deeper than 2, px the plain closing would raise, px put back, bridges put back (groups by sides), bridges put back px, largest bridge put back, new holes px in sum, new holes deeper than 2, the list, thin holes kept, the list, deep px of real openings raised, pieces before, pieces after. Differences: 0. Slit lists equal in all 19: True. Put-back lists equal in all 19: True.

### Do the facts carry 1a (clumps) and 1c (new holes)

| weapon | its raised_px_in_clumps_wider_than_2 | mine | its raised_clump_widest_px | mine | its new_from_bays_whose_mouth_was_shut | mine | its new_deeper_than_2_list (box, px, deepest) | same as mine | its thin_holes_kept_by_the_rule, n | mine |
|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | 107 | 107 | 4.0 | 4 | 14 | 14 | none | True | 0 | 0 |
| BD191 | 61 | 61 | 3.0 | 3 | 4 | 4 | none | True | 0 | 0 |
| BD195A | 154 | 154 | 4.0 | 4 | 12 | 12 | none | True | 0 | 0 |
| BD195B | 154 | 154 | 4.0 | 4 | 12 | 12 | none | True | 0 | 0 |
| BD197 | 256 | 256 | 4.24 | 4.24 | 45 | 45 | none | True | 1 | 1 |
| BD201 | 104 | 104 | 3.0 | 3 | 5 | 5 | none | True | 0 | 0 |
| BD77 | 119 | 119 | 4.0 | 4 | 7 | 7 | none | True | 0 | 0 |
| SW127 | 83 | 83 | 4.0 | 4 | 13 | 13 | 1655 6135 1661 6140 29 px 3.00; 1890 6119 1926 6136 150 px 2.83 | True | 0 | 0 |
| SW184 | 51 | 51 | 4.0 | 4 | 6 | 6 | none | True | 0 | 0 |
| SW187 | 87 | 87 | 4.24 | 4.24 | 3 | 3 | none | True | 0 | 0 |
| SW190 | 493 | 493 | 4.0 | 4 | 58 | 58 | none | True | 0 | 0 |
| SW216 | 35 | 35 | 3.0 | 3 | 3 | 3 | none | True | 0 | 0 |
| SW218 | 136 | 136 | 3.0 | 3 | 4 | 4 | none | True | 0 | 0 |
| TR157 | 38 | 38 | 3.0 | 3 | 7 | 7 | none | True | 0 | 0 |
| TR251 | 189 | 189 | 4.0 | 4 | 2 | 2 | 607 3382 615 3388 37 px 2.83; 1614 6053 1619 6058 20 px 2.24 | True | 0 | 0 |
| TR284 | 90 | 90 | 4.0 | 4 | 11 | 11 | 1588 5960 1598 5973 60 px 2.83 | True | 1 | 1 |
| TR287 | 134 | 134 | 3.0 | 3 | 14 | 14 | 2445 3555 2450 3560 24 px 2.83 | True | 1 | 1 |
| TR54 | 50 | 50 | 2.83 | 2.83 | 6 | 6 | none | True | 0 | 0 |
| TR94 | 32 | 32 | 3.0 | 3 | 1 | 1 | none | True | 1 | 1 |

Weapons where a clump fact or the list of new holes deeper than 2.0 differs from mine: 0.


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
