#!/usr/bin/env python3
"""The lead's sentence on why the places lie at the lower end, counted again with my own code, all 19 (frame size, light).
Cover = mw/<CODE>/final_alpha.png (my own source; compared with the package's "approved picture outline mask" file).
  outline px   cover 128 or more with one of the 8 neighbours under 128 (neighbours past the picture's border not counted)
  full-to-none outline px of cover 250 or more with one of the 8 neighbours at cover 5 or less
  low          the lowest 171 frame rows of the weapon (last row with cover 128 or more, and the 170 above it)
  top          the first 171 rows of the weapon;  rest = all rows but low (top counted in)
Also: do the places lie in those lowest 171 rows, and do the pure-black pixels of the places sit on such steps?
  python3 hardlow.py  -> results/hardlow.json. Reads only."""
import sys, json, glob, numpy as np, cv2
sys.argv = sys.argv[:1]
import mendcheck as mc
PK = mc.WS + "access-test/lead/references/build-aids/"
PLACES = {"SW127": [1515, 5945, 1995, 6147], "BD77": [2243, 5901, 2669, 6147], "TR94": [1500, 5890, 2160, 6165], "BD197": [3160, 5880, 3520, 5940],
          "TR251": [1630, 6030, 2040, 6135], "TR284": [1600, 6030, 1810, 6130]}
res = {}
def nb_min(a):
    """Lowest of the 8 neighbours (not the pixel itself); past the border counts as 255."""
    p = np.pad(a, 1, constant_values=255); out = np.full(a.shape, 255, a.dtype); h, w = a.shape
    for dy in (0, 1, 2):
        for dx in (0, 1, 2):
            if dy == 1 and dx == 1: continue
            np.minimum(out, p[dy:dy + h, dx:dx + w], out=out)
    return out
import os
for code in sorted(c for c in os.listdir(mc.HERE + "before/") if os.path.isdir(mc.HERE + "before/" + c)):
    al = mc.grey(mc.alpha_file(code)); same = None
    if code not in ("BD195A", "BD195B"):
        f = glob.glob(PK + code + "/*approved picture outline mask - *.png")
        same = bool(len(f) == 1 and np.array_equal(mc.grey(f[0]), al))
    if al.shape[0] < al.shape[1] and code != "BD201": raise SystemExit(code)
    lo = nb_min(al); edge = (al >= 128) & (lo < 128); very = edge & (al >= 250) & (lo <= 5)
    rows = np.nonzero((al >= 128).any(axis=1))[0]; y0, y1 = int(rows[0]), int(rows[-1])
    yy = np.arange(al.shape[0])[:, None]; low = (yy >= y1 - 170) & (yy <= y1); top = (yy >= y0) & (yy <= y0 + 170)
    def sh(band): n = int((edge & band).sum()); v = int((very & band).sum()); return dict(full_to_none=v, outline_px=n, percent=round(100.0 * v / max(n, 1), 2))
    r = dict(cover_same_as_the_package_file=same, weapon_rows=[y0, y1], low=sh(low), rest_all_but_low=sh(~low), top=sh(top), middle=sh(~low & ~top))
    # the 171 rows with the most full-to-none px anywhere on the weapon: is the lowest band the place?
    per_row = very.sum(axis=1); cs = np.concatenate([[0], np.cumsum(per_row)]); win = cs[171:] - cs[:-171]; b = int(win.argmax())
    r["band_of_171_rows_with_the_most"] = dict(rows=[b, b + 170], full_to_none=int(win[b]))
    er = edge.sum(axis=1); ce = np.concatenate([[0], np.cumsum(er)]); wn = ce[171:] - ce[:-171]
    rate = np.where(wn >= 200, win / np.maximum(wn, 1), -1.0); b2 = int(rate.argmax())
    r["band_of_171_rows_with_the_highest_share"] = dict(rows=[b2, b2 + 170], full_to_none=int(win[b2]), outline_px=int(wn[b2]), percent=round(100.0 * float(rate[b2]), 2))
    # the highest share in any band of 171 rows that does not touch the lowest 171 rows
    lim = y1 - 170 - 171 + 1
    if lim > 0:
        b3 = int(rate[:lim].argmax()); r["highest_share_in_a_band_clear_of_the_lowest_171_rows"] = dict(rows=[b3, b3 + 170], full_to_none=int(win[b3]), outline_px=int(wn[b3]), percent=round(100.0 * float(rate[b3]), 2))
    if code in PLACES:
        x0, y0b, x1, y1b = PLACES[code]; fr = [y0b * 3 // 5, (y1b - 1) * 3 // 5]
        r["place"] = dict(box=PLACES[code], frame_rows=fr, starts_inside_the_lowest_171_rows=bool(fr[0] >= y1 - 170), black_px_all_in_the_lowest_171_rows=None, lowest_171_rows=[y1 - 170, y1])
        fb = (slice(fr[0], fr[1] + 1), slice(x0 * 3 // 5, (x1 - 1) * 3 // 5 + 1))
        r["place"]["full_to_none_in_the_place"] = int(very[fb].sum()); r["place"]["outline_px_in_the_place"] = int(edge[fb].sum())
        r["place"]["percent"] = round(100.0 * very[fb].sum() / max(int(edge[fb].sum()), 1), 2)
        # the black px of the place (0,0,0 where the plain enlargement is over 8): on a full-to-none px? beside one?
        d = (mc.HERE + "before/" + code + "/") if code in mc.HELD_BOXES else (mc.HIRES + code + "/out/")
        pb, mb, cb = mc.three(d); P = mc.rgb(pb)[y0b:y1b, x0:x1]; Ap = mc.rgb(mc.approved_file(code))
        U = np.clip(cv2.resize(Ap.astype(np.float32), (Ap.shape[1] * 5 // 3, Ap.shape[0] * 5 // 3), interpolation=cv2.INTER_LANCZOS4)[y0b:y1b, x0:x1] + 0.5, 0, 255).astype(np.uint8)
        ys, xs = np.nonzero((P == 0).all(axis=2) & (U.max(axis=2) > 8)); fy, fx = (ys + y0b) * 3 // 5, (xs + x0) * 3 // 5
        near = cv2.dilate(very.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        hardhalf = edge & ((al.astype(np.int16) - lo) >= 128); nearhalf = cv2.dilate(hardhalf.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        r["place"]["black_px"] = dict(px=int(len(ys)), on_a_full_to_none_frame_px=int(very[fy, fx].sum()), on_or_beside_one=int(near[fy, fx].sum()),
                                      on_an_outline_frame_px=int(edge[fy, fx].sum()), on_or_beside_a_step_of_half_or_more=int(nearhalf[fy, fx].sum()),
                                      cover_there_lowest=int(al[fy, fx].min()) if len(ys) else None, cover_there_250_or_more=int((al[fy, fx] >= 250).sum()))
        # the other way: of the full-to-none px in the place, how many have a black px in their own 5/3 footprint
        r["place"]["black_px_all_in_the_lowest_171_rows"] = bool(len(fy) == 0 or (fy.min() >= y1 - 170 and fy.max() <= y1))
        r["place"]["outline_px_on_or_beside_a_full_to_none_px"] = int((edge & near)[fb].sum())
        got = np.zeros(al.shape, bool); got[fy, fx] = True
        r["place"]["full_to_none_px_with_a_black_px_on_them"] = int((very[fb] & got[fb]).sum())
    res[code] = r; print(code, same, r["weapon_rows"], "low", list(r["low"].values()), "rest", list(r["rest_all_but_low"].values()), "top", list(r["top"].values()), "highest", list(r["band_of_171_rows_with_the_highest_share"].values()), "clear of low", list(r.get("highest_share_in_a_band_clear_of_the_lowest_171_rows", {}).values()), flush=True)
    if "place" in r: print("   place: outline px", r["place"]["outline_px_in_the_place"], "on or beside full-to-none", r["place"]["outline_px_on_or_beside_a_full_to_none_px"], flush=True)
json.dump(res, open(mc.HERE + "results/hardlow.json", "w"), indent=1)
