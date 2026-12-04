# Test of closed_from_plain on the 19 plain hi-res outline masks

bardic_worker, 3:02 AM, Dec 4 2026 Mountain Time. Read only; everything here is in mw/build_aids/check/.

File tested: mw/hires/tools/closed.py, sha256 9d7d8967f48d134bb001049e5004978be346d5194c402136802e27d665b8ed8a, written 2:52:31 AM (MEASURED; same at the end of the run). Called as closed_from_plain(plain, ground=picture is exactly 110,110,112), so gap 2, raised to 255.
My code: closedtest.py (PIL to read, scipy.ndimage to label and to measure distance; holes = ground groups joined by sides that do not touch the frame; pieces = groups at half cover joined by sides or corners; depth = distance centre to centre to the nearest pixel at 128 or more), closedwide.py, closedsum.py, closedlook.py. Results res_closedtest.json, res_closedwide.json. Looks look4_*.png (400 %, picture left, plain mask right with the raised pixels red).
All numbers below MEASURED by my code unless marked. BD195A and BD195B have the same plain mask byte for byte (same sha256), so their rows are equal.

## Tests 1, 2, 4

| weapon | px closed lower | px that differ | not 255 in closed | were 128+ in plain | highest plain value raised | raised on exact ground colour | regions | largest region px, box x0 y0 x1 y1 | 3x3 blocks all raised | raised px with no mask px among 8 neighbours | px where the raised run is over 2 px in every direction | widest there |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | 0 | 11494 | 0 | 0 | 127 | 2 | 1519 | 398, 2019 3556 2194 3703 | 0 | 0 | 102 | 4 |
| BD191 | 0 | 9874 | 0 | 0 | 127 | 0 | 1825 | 541, 1697 3934 1700 4204 | 0 | 0 | 61 | 3 |
| BD195A | 0 | 19724 | 0 | 0 | 127 | 4 | 2603 | 971, 1157 594 1499 1070 | 0 | 0 | 154 | 4 |
| BD195B | 0 | 19724 | 0 | 0 | 127 | 4 | 2603 | 971, 1157 594 1499 1070 | 0 | 0 | 154 | 4 |
| BD197 | 0 | 19617 | 0 | 0 | 127 | 2 | 2731 | 295, 2740 3356 2765 3506 | 0 | 0 | 256 | 4.24 |
| BD201 | 0 | 16284 | 0 | 0 | 127 | 4 | 2099 | 197, 2150 604 2153 708 | 0 | 0 | 104 | 3 |
| BD77 | 0 | 16587 | 0 | 0 | 127 | 1 | 4091 | 466, 3103 2098 3106 2386 | 0 | 0 | 119 | 4 |
| SW127 | 0 | 7236 | 0 | 0 | 127 | 3 | 794 | 360, 2014 1977 2084 2221 | 0 | 0 | 70 | 4 |
| SW184 | 0 | 13251 | 0 | 0 | 127 | 0 | 2773 | 236, 771 3347 883 3478 | 0 | 0 | 51 | 4 |
| SW187 | 0 | 15117 | 0 | 0 | 127 | 3 | 2327 | 355, 2591 3461 2720 3637 | 0 | 0 | 87 | 4.24 |
| SW190 | 0 | 23566 | 0 | 0 | 127 | 1 | 3321 | 461, 2024 2483 2195 2680 | 0 | 0 | 403 | 4 |
| SW216 | 0 | 8201 | 0 | 0 | 127 | 1 | 1869 | 171, 1275 2515 1347 2565 | 0 | 0 | 35 | 3 |
| SW218 | 0 | 25356 | 0 | 0 | 127 | 1 | 2697 | 653, 1719 3607 1996 3855 | 0 | 0 | 125 | 3 |
| TR157 | 0 | 5723 | 0 | 0 | 127 | 0 | 980 | 143, 3392 3668 3426 3706 | 0 | 0 | 38 | 3 |
| TR251 | 0 | 16987 | 0 | 0 | 127 | 26 | 2737 | 371, 979 3792 1128 3904 | 0 | 0 | 167 | 4 |
| TR284 | 0 | 14033 | 0 | 0 | 127 | 1 | 2319 | 158, 1884 4888 1887 4981 | 0 | 0 | 90 | 4 |
| TR287 | 0 | 20310 | 0 | 0 | 127 | 1 | 2607 | 695, 2030 3989 2034 4338 | 0 | 0 | 121 | 3 |
| TR54 | 0 | 10151 | 0 | 0 | 127 | 9 | 2419 | 129, 1084 3444 1135 3493 | 0 | 0 | 50 | 2.83 |
| TR94 | 0 | 4635 | 0 | 0 | 127 | 1 | 995 | 113, 839 360 899 372 | 0 | 0 | 26 | 3 |

Width: "widest there" is the least of the raised run through the pixel along its row, its column and its two diagonals (x 1.414).

## Test 3: holes

| weapon | holes before | after | real openings (deepest over 2.0 px) | not one hole after | lost a pixel deeper than 2.0 | lost rim | their px before | after | left as plain by the function | slits | slits shut | slits over 200 px | of them shut or 200 or under | new holes from open ground | their px | largest | deeper than 2.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | 1270 | 26 | 7 | 0 | 0 | 5 | 399309 | 398278 | 2 | 1263 | 1258 | 1 | 1 | 14 | 286 | 93 | 0 |
| BD191 | 1053 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1053 | 1053 | 0 | 0 | 4 | 58 | 21 | 0 |
| BD195A | 1719 | 25 | 10 | 0 | 0 | 10 | 448808 | 447248 | 0 | 1709 | 1706 | 3 | 3 | 12 | 204 | 66 | 0 |
| BD195B | 1719 | 25 | 10 | 0 | 0 | 10 | 448808 | 447248 | 0 | 1709 | 1706 | 3 | 3 | 12 | 204 | 66 | 0 |
| BD197 | 907 | 72 | 15 | 0 | 0 | 15 | 731072 | 727163 | 0 | 892 | 882 | 0 | 0 | 45 | 573 | 30 | 0 |
| BD201 | 1271 | 18 | 9 | 0 | 0 | 9 | 287828 | 285437 | 0 | 1262 | 1259 | 0 | 0 | 5 | 70 | 19 | 0 |
| BD77 | 1335 | 18 | 9 | 0 | 0 | 9 | 3588895 | 3582444 | 0 | 1326 | 1325 | 0 | 0 | 7 | 177 | 90 | 0 |
| SW127 | 260 | 15 | 1 | 0 | 0 | 0 | 302926 | 302926 | 1 | 259 | 258 | 0 | 0 | 13 | 358 | 150 | 2 |
| SW184 | 1633 | 15 | 9 | 0 | 0 | 9 | 68475 | 67837 | 0 | 1624 | 1624 | 0 | 0 | 6 | 81 | 21 | 0 |
| SW187 | 1595 | 17 | 12 | 0 | 0 | 12 | 107473 | 106786 | 0 | 1583 | 1581 | 0 | 0 | 3 | 33 | 15 | 0 |
| SW190 | 1213 | 90 | 24 | 0 | 0 | 18 | 1620907 | 1614262 | 6 | 1189 | 1183 | 0 | 0 | 58 | 713 | 27 | 0 |
| SW216 | 1232 | 7 | 4 | 0 | 0 | 4 | 15643 | 15463 | 0 | 1228 | 1228 | 0 | 0 | 3 | 41 | 17 | 0 |
| SW218 | 1201 | 42 | 37 | 0 | 0 | 32 | 1074383 | 1066276 | 5 | 1164 | 1163 | 0 | 0 | 4 | 57 | 21 | 0 |
| TR157 | 531 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 531 | 530 | 0 | 0 | 7 | 144 | 36 | 0 |
| TR251 | 1822 | 43 | 31 | 0 | 0 | 27 | 169196 | 167151 | 4 | 1791 | 1785 | 1 | 1 | 2 | 57 | 37 | 2 |
| TR284 | 1274 | 29 | 18 | 0 | 0 | 17 | 137970 | 136155 | 1 | 1256 | 1256 | 0 | 0 | 11 | 191 | 60 | 1 |
| TR287 | 2005 | 26 | 9 | 0 | 0 | 6 | 544012 | 542128 | 3 | 1996 | 1993 | 0 | 0 | 14 | 187 | 30 | 1 |
| TR54 | 1675 | 13 | 4 | 0 | 0 | 4 | 2571 | 2514 | 0 | 1671 | 1669 | 0 | 0 | 6 | 126 | 54 | 0 |
| TR94 | 905 | 4 | 1 | 0 | 0 | 0 | 218 | 218 | 1 | 904 | 903 | 0 | 0 | 1 | 9 | 9 | 0 |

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
- SW190 [1861, 1107, 2660, 2805]: 273514 > 271227, deepest 113.53
- SW190 [1403, 3480, 1716, 4827]: 217121 > 216247, deepest 136.19
- SW190 [2278, 1697, 2475, 2282]: 61087 > 60605, deepest 73.60
- SW190 [1720, 1651, 1883, 1862]: 17314 > 16893, deepest 57.69
- SW190 [1605, 2077, 1755, 2275]: 14918 > 14503, deepest 50.22
- SW190 [1312, 4473, 1717, 5160]: 131633 > 131327, deepest 131.88
- SW190 [1888, 4475, 2295, 5163]: 132788 > 132502, deepest 135.09
- SW190 [1422, 1987, 1528, 2268]: 15553 > 15289, deepest 43.42
- SW190 [1575, 1307, 2043, 1448]: 33204 > 32973, deepest 52.47
- SW190 [1897, 1553, 2180, 1763]: 36145 > 35982, deepest 76.42
- SW190 [1437, 1554, 1702, 1758]: 34048 > 33885, deepest 80.60
- SW190 [2007, 3790, 2193, 4227]: 15722 > 15569, deepest 25.08
- SW190 [1640, 2528, 1773, 2600]: 4734 > 4582, deepest 25.71
- SW190 [1865, 2358, 1965, 2411]: 3009 > 2892, deepest 21.10
- SW190 [1637, 2359, 1735, 2410]: 2856 > 2750, deepest 21.38
- SW190 [1412, 3757, 1606, 4228]: 18618 > 18522, deepest 27.00
- SW190 [2077, 1990, 2201, 2336]: 25566 > 25492, deepest 55.87
- SW190 [1992, 1904, 2073, 2003]: 3910 > 3855, deepest 24.76
- SW216 [1879, 2205, 1910, 2413]: 5030 > 4978, deepest 15.00
- SW216 [1870, 3613, 1893, 3742]: 1786 > 1735, deepest 9.22
- SW216 [1682, 2867, 1721, 3153]: 7745 > 7705, deepest 18.79
- SW216 [1692, 4075, 1721, 4155]: 1082 > 1045, deepest 9.85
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
- SW218 [993, 2658, 1083, 2778]: 5062 > 4958, deepest 28.84
- SW218 [1745, 5320, 1792, 5408]: 2236 > 2140, deepest 15.03
- SW218 [1515, 5222, 1601, 5347]: 4846 > 4780, deepest 27.66
- SW218 [1537, 5119, 1598, 5191]: 2006 > 1949, deepest 19.10
- SW218 [1437, 5318, 1486, 5385]: 1452 > 1396, deepest 13.93
- SW218 [1543, 5372, 1605, 5512]: 4423 > 4374, deepest 24.33
- SW218 [1825, 1856, 1865, 1955]: 2322 > 2301, deepest 15.30
- SW218 [817, 2703, 867, 2780]: 1895 > 1877, deepest 18.00
- TR251 [492, 1782, 688, 1963]: 14612 > 14311, deepest 46.75
- TR251 [694, 1279, 842, 1425]: 9130 > 8933, deepest 38.08
- TR251 [469, 2412, 683, 2613]: 19141 > 18958, deepest 54.63
- TR251 [673, 3004, 843, 3185]: 12932 > 12756, deepest 45.31
- TR251 [822, 3251, 968, 3402]: 10090 > 9933, deepest 43.01
- TR251 [978, 910, 1100, 1038]: 6535 > 6390, deepest 32.76
- TR251 [456, 2083, 652, 2288]: 17799 > 17672, deepest 53.08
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
- TR284 [2230, 2692, 2276, 2790]: 3651 > 3565, deepest 22.00
- TR284 [2252, 2001, 2395, 2162]: 10207 > 10135, deepest 40.00
- TR284 [1103, 2355, 1123, 2400]: 589 > 525, deepest 8.00
- TR284 [1269, 2447, 1313, 2552]: 3735 > 3688, deepest 22.00
- TR284 [1265, 2935, 1310, 3035]: 3679 > 3632, deepest 22.00
- TR284 [1883, 5185, 1913, 5232]: 614 > 581, deepest 7.62
- TR284 [2418, 2352, 2448, 2417]: 1240 > 1210, deepest 13.00
- TR284 [2230, 2449, 2274, 2552]: 3664 > 3639, deepest 22.00
- TR284 [1767, 6137, 1779, 6142]: 51 > 46, deepest 3.00
- TR287 [2372, 2574, 2748, 3033]: 65659 > 65291, deepest 89.14
- TR287 [2440, 2939, 2608, 3151]: 12693 > 12347, deepest 35.38
- TR287 [2627, 2715, 2774, 2970]: 11877 > 11534, deepest 32.45
- TR287 [1230, 1327, 1645, 1693]: 88974 > 88636, deepest 140.09
- TR287 [2788, 2545, 2862, 2703]: 3384 > 3085, deepest 14.76
- TR287 [2506, 1847, 2643, 1936]: 5889 > 5699, deepest 31.78
- TR54 [1382, 1451, 1409, 1478]: 501 > 478, deepest 10.30
- TR54 [1497, 3081, 1531, 3118]: 767 > 752, deepest 10.05
- TR54 [1502, 1965, 1537, 1998]: 656 > 643, deepest 10.00
- TR54 [1544, 2508, 1578, 2540]: 647 > 641, deepest 8.60

### Real openings the function left exactly as in the plain mask (its own list; I find each of them untouched)

- BD140 [1209, 2612, 1494, 3105]: 72162 px, deepest 92.66, the closing would have cut it in 3, 380 px not raised
- BD140 [1577, 3330, 1833, 3980]: 64033 px, deepest 54.08, the closing would have cut it in 10, 691 px not raised
- SW127 [1263, 4472, 1689, 5467]: 302926 px, deepest 201.10, the closing would have cut it in 2, 753 px not raised
- SW190 [942, 1109, 1746, 2800]: 266940 px, deepest 110.64, the closing would have cut it in 6, 3294 px not raised
- SW190 [1127, 1675, 1343, 2293]: 67887 px, deepest 78.01, the closing would have cut it in 2, 552 px not raised
- SW190 [1533, 1892, 1608, 1995]: 3755 px, deepest 23.85, the closing would have cut it in 2, 58 px not raised
- SW190 [1850, 2075, 2005, 2280]: 15180 px, deepest 50.99, the closing would have cut it in 2, 319 px not raised
- SW190 [1833, 2524, 1995, 2603]: 6704 px, deepest 30.27, the closing would have cut it in 2, 141 px not raised
- SW190 [1887, 3465, 2203, 4830]: 218701 px, deepest 138.24, the closing would have cut it in 2, 1723 px not raised
- SW218 [1645, 1835, 1766, 2008]: 14915 px, deepest 55.01, the closing would have cut it in 2, 163 px not raised
- SW218 [1356, 1850, 1405, 1970]: 3270 px, deepest 16.28, the closing would have cut it in 2, 89 px not raised
- SW218 [1197, 2300, 2028, 3785]: 473889 px, deepest 135.72, the closing would have cut it in 2, 1836 px not raised
- SW218 [840, 2439, 1042, 2667]: 21934 px, deepest 44.20, the closing would have cut it in 4, 382 px not raised
- SW218 [2135, 2661, 2230, 2782]: 5011 px, deepest 28.30, the closing would have cut it in 2, 110 px not raised
- TR251 [1307, 643, 1403, 738]: 4053 px, deepest 24.76, the closing would have cut it in 2, 129 px not raised
- TR251 [1134, 763, 1245, 875]: 5437 px, deepest 29.07, the closing would have cut it in 3, 137 px not raised
- TR251 [833, 1079, 967, 1217]: 8164 px, deepest 36.36, the closing would have cut it in 2, 321 px not raised
- TR251 [576, 1512, 752, 1675]: 11535 px, deepest 41.23, the closing would have cut it in 2, 307 px not raised
- TR284 [2231, 2939, 2275, 3035]: 3567 px, deepest 21.95, the closing would have cut it in 3, 116 px not raised
- TR287 [1250, 675, 1865, 1206]: 180913 px, deepest 172.70, the closing would have cut it in 2, 795 px not raised
- TR287 [1998, 687, 2350, 1701]: 174533 px, deepest 128.14, the closing would have cut it in 2, 1319 px not raised
- TR287 [2109, 5926, 2126, 5945]: 90 px, deepest 2.24, the closing would have cut it in 2, 56 px not raised
- TR94 [2019, 5992, 2064, 6062]: 218 px, deepest 2.24, the closing would have cut it in 3, 176 px not raised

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
| BD140 | 278 | 102 | 2 | 153 | 22 | 1 | 229 | 2 | 1 |
| BD191 | 573 | 28 | 2 | 527 | 17 | 1 | 268 | 0 | 0 |
| BD195A | 910 | 43 | 4 | 822 | 42 | 3 | 1021 | 4 | 2 |
| BD195B | 910 | 43 | 4 | 822 | 42 | 3 | 1021 | 4 | 2 |
| BD197 | 1331 | 96 | 1 | 1120 | 115 | 0 | 90 | 0 | 2 |
| BD201 | 956 | 25 | 1 | 879 | 52 | 0 | 99 | 0 | 2 |
| BD77 | 562 | 46 | 4 | 455 | 59 | 2 | 707 | 0 | 1 |
| SW127 | 455 | 78 | 1 | 293 | 84 | 0 | 111 | 2 | 1 |
| SW184 | 673 | 31 | 2 | 621 | 21 | 0 | 25 | 0 | 0 |
| SW187 | 556 | 37 | 1 | 479 | 40 | 0 | 61 | 3 | 2 |
| SW190 | 2168 | 862 | 1 | 1152 | 154 | 0 | 127 | 1 | 1 |
| SW216 | 357 | 35 | 1 | 314 | 8 | 0 | 40 | 0 | 1 |
| SW218 | 1688 | 215 | 1 | 1364 | 109 | 0 | 57 | 1 | 1 |
| TR157 | 363 | 65 | 2 | 261 | 37 | 0 | 80 | 0 | 0 |
| TR251 | 984 | 138 | 1 | 815 | 31 | 0 | 36 | 24 | 3 |
| TR284 | 780 | 54 | 1 | 685 | 41 | 0 | 117 | 0 | 1 |
| TR287 | 1321 | 316 | 2 | 932 | 72 | 1 | 341 | 0 | 1 |
| TR54 | 239 | 34 | 1 | 186 | 19 | 0 | 78 | 9 | 4 |
| TR94 | 116 | 22 | 1 | 77 | 17 | 0 | 71 | 1 | 1 |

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

Compared per weapon: px lower, px raised, raised regions, largest region px, raised on exact ground, holes before, holes after, new holes from open ground, real openings before, real openings px before, real openings px after, slits before, slits shut, slits over 200 before, slits over 200 shut or 200 or under, new holes deeper than 2, pieces before, pieces after. Differences: 0. Slit lists equal in all 19: True.

## By eye, at 400 % (picture beside mask)

- Slits over 200 px that were shut (3c): BD140 215 px; BD195A/B 295, 391, 221 px; TR251 659 px (two tiles). Each is a line 1 to 2 px wide just inside an edge, on the weapon's own edge line. The weapon is solid there in all five. None is an opening by eye.
- TR94 band, box 2019 5992 2064 6062: lies on the pommel's dark rim line, solid weapon by eye. It is NOT shut: its deepest point is 2.24 px, so by the rule it is a real opening, and the function left it exactly as in the plain mask (218 px before and after). Same kind: TR287 box 2109 5926 2126 5945, 90 px, deepest 2.24 px, soft edge of the pommel collar, solid by eye, left as it is.
- Joined pieces (5): BD195A 1,021 px (two tiles), BD77 707 px, TR287 341 px, BD140 229 px. Each is an edge line 2 to 3 px wide of the same part, parted from it by a line of pixels under half cover 1 to 2 px wide. The picture has no ground between them.
- New holes deeper than 2.0 px: SW127 150 px (pommel's dark rim line, solid by eye), TR251 37 px (a nick in the blade's edge).
- Widest raised spot, BD197 at 3151 5839: a clump of raised pixels mixed with mask pixels on the soft edge of the pommel, solid by eye.
- Smallest real openings: BD197 34 px (exact ground colour inside, a true gap between two cords), TR284 51 px (a light patch at the pommel's lowest point; colour 107 to 129, near the ground colour but not equal).

## Findings

Weight 3: 0. Weight 2: 1. Weight 1: 3.

- 2a. TR94's 218 px hole is in the lead's 2:52 AM list of six slits that may close. By the rule as written it is a real opening (deepest 2.24 px), the function keeps it whole, and it is still a 218 px hole in the closed mask. By eye the weapon is solid there. Five of the six are shut, this one is kept. TR287's 90 px hole is the same case.
- 1a. Test 4 by its letter: no 3x3 block of raised pixels anywhere (0 in all 19), and no raised pixel without a mask pixel among its 8 neighbours. But 26 to 403 raised pixels per weapon sit where the raised run is over 2 px in every direction (widest 2.83 to 4.24 px by my measure): clumps where pixels under half cover were mixed with single mask pixels on a soft edge.
- 1b. The function leaves 23 real openings wholly as in the plain mask, in BD140 2, SW127 1, SW190 6, SW218 5, TR251 4, TR284 1, TR287 3, TR94 1: 13,847 px the closing would raise are not raised, so gaps up to 2 px in the rim of those openings stay open in the closed mask.
- 1c. The closing makes 227 new holes (215 without BD195B) out of ground that was open before, 9 to 713 px per weapon in sum, the largest 150 px (SW127). Six are deeper than 2.0 px (SW127 150 and 29 px, TR251 37 and 20 px, TR284 60 px, TR287 24 px), so by the depth rule they are real openings the plain mask did not have as holes. The function's facts give the same counts.

Outside this job, seen in a look: BD197, between two cords at about x 386 to 402, y 3480 to 3589, the picture shows a neutral grey strip (about 123 to 135, the ground is 110,110,112) where the plain mask is 255: 518 px. UNKNOWN whether that strip is weapon or ground that is not the exact ground colour; by eye it reads as a gap between the cords.
