#!/usr/bin/env python3
"""Independent check of a mend of the high-resolution fronts. Reads only; writes only inside its own folder.
By sweetheart_b_worker, December 4, 2026. It does not import the maker's code and does not read the maker's arrays.

  python3 mendcheck.py [--before DIR] [--tag TAG] [--boxes named|none] CODE [CODE ...]

"before"  = DIR/<CODE>/ (default: before/, the hi-res front and its two masks as they stood in the build repo
            clone at 2:16 AM, copied before anything was overwritten; checksums in before/SHA256SUMS.txt)
"after"   = mw/hires/<CODE>/out/ as it is on disk when this runs (checksums written into the JSON)

Two kinds of change are kept apart in every number:
 (a) NAMED PLACES: the boxes of mw/hires/mend.json. Inside a box the weapon side and the mask may change by design.
     Reported there: how many changed pixels lie on the weapon side, how far from the half-cover line, whether
     every changed pixel ends between the old hi-res value and the plain enlargement's value (1 level allowed),
     mask pixels changed and whether any crossed half cover (128).
 (b) EVERYWHERE ELSE (with --boxes none: everywhere): the lead's seven conditions, strict.
   1 only ground-side pixels change (outline mask under 128); counts at mask 0, 1, 2 to 7, 8 to 127
   2 every changed pixel ends between the exact ground and the plain enlargement, channel by channel, 1 level allowed
   3 both masks byte for byte as before; every pixel at half cover or more byte for byte as before
   4 mask 0 means exact ground, for both masks
   5 the specks are gone: two counts, before against after, whole picture and at the named places
   6 the lock did not get worse (measures.json before against after), and my own measure against the file's
   7 file facts: PNG, 8 bit, RGB, no alpha, only IHDR, IDAT, IEND; size unchanged

The plain enlargement is made here from the approved picture, x 5/3, three ways:
   L4 = Lanczos with 4 lobes (OpenCV INTER_LANCZOS4, on floating point values, cut to 0..255)  <- used for the verdict
   L3 = Lanczos with 3 lobes (Pillow LANCZOS, 8 bit)
   BC = bicubic (Pillow BICUBIC, 8 bit)
Why L4 for the verdict: the notes of the hi-res fronts say the plain enlargement is Lanczos, and the tool's is the
4-lobe kind; a check against another kernel would count the kernels' difference at a hard edge as a fault of the
mend. The other two are always given beside it.
Boxes are x0, y0, x1, y1 in the pixels of the file as it lies on disk.
"""
import argparse, glob, hashlib, json, os, struct, subprocess, sys, zlib
import numpy as np, cv2
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
cv2.setNumThreads(2)
WS = "/home/user/workspace/"
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
HIRES = WS + "mw/hires/"
APPROVED = WS + "wap2/references/approved/"
MASTERS = WS + "wap2/references/masters/full/"
G8 = np.array([110, 110, 112], np.uint8)
GF = G8.astype(np.float32)
ALLOW2 = 1.0                # levels allowed for rounding in condition 2 and in "between old and enlargement"
LIMIT_LARGEST = 12.0        # the lock's limit for "largest" (stated in measures.json: lock.limits.max)
CELL = 128                  # hi-res px: the size of a "place" when the changed pixels are counted by place
# places the lead named for a look in every case (beside the boxes of mend.json)
LEAD_PLACES = {"BD77": [[2243, 5901, 2669, 6147]], "SW127": [[1520, 5950, 1990, 6145], [2259, 1106, 2299, 1147]]}
TAGS = {"BD195A": "(shaft as picked)", "BD195B": "(shaft with invented marks)"}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def now():
    return subprocess.run(["date", "+%Y-%m-%d %I:%M:%S %p %Z"], env=dict(os.environ, TZ="America/Boise"), capture_output=True, text=True).stdout.strip()


def three(d):
    pic = glob.glob(d + "* front view at rendered resolution*x*.png")
    m = [f for f in glob.glob(d + "* front view outline mask*x*.png") if "closed for tracing" not in f]
    c = glob.glob(d + "* front view outline mask closed for tracing*x*.png")
    assert len(pic) == len(m) == len(c) == 1, (d, pic, m, c)
    return pic[0], m[0], c[0]


def approved_file(code):
    if code == "BD195A":
        return MASTERS + "Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture - 2160x3840.png"
    if code == "BD195B":
        return MASTERS + "Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png"
    hits = glob.glob(APPROVED + "Fantasy RPG Weapon Pack 2 - %s *.png" % code)
    assert len(hits) == 1, (code, hits)
    return hits[0]


def alpha_file(code):
    return WS + "mw/%s/final_alpha.png" % ("BD195" if code in TAGS else code)


def rgb(p):
    im = Image.open(p)
    assert im.mode == "RGB", (p, im.mode)
    return np.asarray(im)


def grey(p):
    im = Image.open(p)
    assert im.mode == "L", (p, im.mode)
    return np.asarray(im)


def png_facts(p):
    """Read the PNG's chunks myself."""
    b = open(p, "rb").read()
    ok_sig = b[:8] == b"\x89PNG\r\n\x1a\n"
    pos = 8; chunks = []; ihdr = None; crc_bad = 0
    while pos < len(b):
        n, typ = struct.unpack(">I4s", b[pos:pos + 8])
        data = b[pos + 8:pos + 8 + n]
        crc = struct.unpack(">I", b[pos + 8 + n:pos + 12 + n])[0]
        if zlib.crc32(typ + data) & 0xffffffff != crc:
            crc_bad += 1
        if typ == b"IHDR":
            ihdr = struct.unpack(">IIBBBBB", data)
        chunks.append(typ.decode("latin1")); pos += 12 + n
    kinds = sorted(set(chunks))
    return dict(signature_ok=ok_sig, width=ihdr[0], height=ihdr[1], bit_depth=ihdr[2], colour_type=ihdr[3], interlace=ihdr[6],
                chunk_kinds=kinds, idat_chunks=chunks.count("IDAT"), bad_crc=crc_bad, bytes=len(b),
                trailing_bytes=len(b) - pos, first_chunk=chunks[0], last_chunk=chunks[-1])


# ----------------------------------------------------------------------------- my own measures
W35 = np.array([[1, 2 / 3, 0, 0, 0], [0, 1 / 3, 1, 1 / 3, 0], [0, 0, 0, 2 / 3, 1]], np.float64) * 0.6   # 5 hi-res px -> 3 frame px, by area


def reduce_area(P8):
    """Area average, 5 x 5 hi-res pixels onto 3 x 3 frame pixels, exact weights, in double precision per channel."""
    HH, HW = P8.shape[:2]
    out = np.empty((HH * 3 // 5, HW * 3 // 5, P8.shape[2] if P8.ndim == 3 else 1), np.float32)
    P = P8 if P8.ndim == 3 else P8[..., None]
    for c in range(P.shape[2]):
        a = P[..., c].astype(np.float32).reshape(HH // 5, 5, HW)
        a = np.einsum("ja,yax->yjx", W35.astype(np.float32), a).reshape(HH * 3 // 5, HW // 5, 5)
        out[..., c] = np.einsum("kb,yxb->yxk", W35.astype(np.float32), a).reshape(HH * 3 // 5, HW * 3 // 5)
    return out


def lock_measure(P8, A8, wpn):
    R = reduce_area(P8)
    dif = np.abs(R - A8.astype(np.float32))
    dw = dif[wpn]
    dmax = dif.max(axis=2) * wpn
    return dict(mean=[round(float(v), 4) for v in dw.mean(axis=0, dtype=np.float64)],
                p999=[round(float(v), 3) for v in np.percentile(dw, 99.9, axis=0)],
                largest=[round(float(v), 2) for v in dw.max(axis=0)],
                mean_worst=round(float(dw.mean(axis=0, dtype=np.float64).max()), 4),
                # the file's mean is summed in single precision down a long column, which reads a little high; kept to compare like with like
                mean_worst_single_precision=round(float(dw.mean(axis=0).max()), 4), p999_worst=round(float(np.percentile(dw, 99.9, axis=0).max()), 3),
                largest_worst=round(float(dw.max()), 2), weapon_px=int(wpn.sum()), px_over_largest_limit=int((dmax > LIMIT_LARGEST).sum()))


def overlap(m8, alpha8):
    rm = reduce_area(m8)[..., 0] / 255.0
    a, b = rm > 0.5, alpha8 > 127
    return round(float((a & b).sum() / max(1, (a | b).sum())), 6)


def local_range(A8):
    k = np.ones((3, 3), np.uint8)
    return cv2.erode(A8, k), cv2.dilate(A8, k)


def count_noblend(P8, m8, lo_f, hi_f):
    """noblend.py's rule 2, written again from its text and code. A pixel on the ground side (mask 0 or 1) is counted
    when it is beyond the approved picture's lowest or highest value in the 3 x 3 frame pixels round the frame pixel
    it falls in (hi-res pixel i -> frame pixel i * 3 // 5) AND further from the ground than a blend by the mask allows,
    by more than 2 (px), more than 10 (over_10), more than 30 (over_30). Returns counts and the coordinates."""
    sel = (m8 <= 1) & (P8 != G8).any(axis=2)
    ys, xs = np.nonzero(sel)
    p = P8[ys, xs].astype(np.float32); m = (m8[ys, xs].astype(np.float32) / 255.0)[:, None]
    d = p - GF
    ex1 = np.maximum(d - m * (255.0 - GF), -d - m * GF).max(axis=1)
    fy, fx = ys * 3 // 5, xs * 3 // 5
    over = (p - hi_f[fy, fx]).max(axis=1); under = (lo_f[fy, fx] - p).max(axis=1)
    e = np.minimum(np.maximum(over, under), ex1)
    r = dict(off_ground_px=int((ex1 > 2).sum()), px=int((e > 2).sum()), over_10=int((e > 10).sum()), over_30=int((e > 30).sum()),
             over_10_brighter=int(((e > 10) & (over >= under)).sum()), over_10_darker=int(((e > 10) & (under > over)).sum()),
             largest=round(float(e.max()), 1) if len(e) else 0.0)
    k = e > 10
    return r, dict(y=ys[k], x=xs[k], e=e[k])


def count_speck4(P8, m8, la):
    """speck4.py's rule, written again: ground side of the outline mask (under 128), brightness more than 30 off the
    ground, and more than 24 beyond everything the approved picture enlarged (Lanczos, Pillow) has within 2 px (5 x 5)."""
    lh = 0.299 * P8[..., 0].astype(np.float32) + 0.587 * P8[..., 1] + 0.114 * P8[..., 2]
    g = 110.228; k = np.ones((5, 5), np.uint8)
    out = m8 < 128
    br = out & (lh - g > 30); dk = out & (g - lh > 30)
    over = lh - cv2.dilate(la, k); under = cv2.erode(la, k) - lh
    br &= over > 24; dk &= under > 24
    b = br | dk
    ys, xs = np.nonzero(b)
    r = dict(brighter=int(br.sum()), darker=int(dk.sum()), px=int(b.sum()), brighter_mask_8_or_less=int((br & (m8 <= 8)).sum()),
             darker_mask_8_or_less=int((dk & (m8 <= 8)).sum()),
             largest_brighter=round(float(over[br].max()), 0) if br.any() else 0, largest_darker=round(float(under[dk].max()), 0) if dk.any() else 0)
    return r, dict(y=ys, x=xs)


def in_box(pts, b):
    return int(((pts["x"] >= b[0]) & (pts["x"] < b[2]) & (pts["y"] >= b[1]) & (pts["y"] < b[3])).sum())


def mask_bins(m):
    return {"mask 0": int((m == 0).sum()), "mask 1": int((m == 1).sum()), "mask 2 to 7": int(((m >= 2) & (m <= 7)).sum()),
            "mask 8 to 127": int(((m >= 8) & (m <= 127)).sum()), "mask 128 to 255 (weapon side)": int((m >= 128).sum())}


def between(p, a, b, allow=ALLOW2):
    """How far p lies outside the span of a and b (levels, worst channel); 0 or less = inside. Arrays n x 3, float."""
    lo = np.minimum(a, b); hi = np.maximum(a, b)
    return np.maximum(p - hi, lo - p).max(axis=1) - allow


def places(ys, xs, n=3):
    """The cells of CELL x CELL hi-res px with the most points: [(count, box of the points in the cell)]."""
    if len(ys) == 0:
        return []
    key = (ys // CELL).astype(np.int64) * 100000 + xs // CELL
    u, cnt = np.unique(key, return_counts=True)
    out = []
    for i in np.argsort(-cnt)[:n]:
        s = key == u[i]
        out.append(dict(px=int(cnt[i]), box=[int(xs[s].min()), int(ys[s].min()), int(xs[s].max()) + 1, int(ys[s].max()) + 1]))
    return out


# ----------------------------------------------------------------------------- one weapon
def check(code, before_dir, boxes_mode):
    out_dir = HIRES + code + "/out/"
    bd = before_dir + code + "/"
    pb, mb_p, cb_p = three(bd); pa, ma_p, ca_p = three(out_dir)
    res = dict(code=code, run_at=now(), before_dir=bd, after_dir=out_dir, boxes_mode=boxes_mode,
               files=dict(picture=os.path.basename(pa), mask=os.path.basename(ma_p), mask_closed=os.path.basename(ca_p)),
               sha256=dict(before=dict(picture=sha(pb), mask=sha(mb_p), mask_closed=sha(cb_p)),
                           after=dict(picture=sha(pa), mask=sha(ma_p), mask_closed=sha(ca_p), measures=sha(out_dir + "measures.json"))))
    L = []                                                   # verdict lines
    def say(cond, verdict, text):
        L.append("%-7s %-13s %-5s %s" % (code, cond, verdict, text))
    assert os.path.basename(pb) == os.path.basename(pa) and os.path.basename(mb_p) == os.path.basename(ma_p) and os.path.basename(cb_p) == os.path.basename(ca_p)

    B = rgb(pb); A = rgb(pa)
    Mb = grey(mb_p); Ma = grey(ma_p); Cb = grey(cb_p); Ca = grey(ca_p)
    same_size = B.shape == A.shape
    assert same_size and Mb.shape == Ma.shape == Cb.shape == Ca.shape == A.shape[:2], "sizes differ: %s %s" % (B.shape, A.shape)
    HH, HW = A.shape[:2]
    ch = (B != A).any(axis=2)
    n_ch = int(ch.sum()); res["changed_px"] = n_ch

    # named boxes
    mend_p = HIRES + "mend.json"
    named = [j["box"] for j in json.load(open(mend_p)).get(code, [])] if os.path.exists(mend_p) else []
    res["named_boxes_mend_json"] = named; res["mend_json_sha256"] = sha(mend_p) if os.path.exists(mend_p) else None
    inbox = np.zeros((HH, HW), bool)
    if boxes_mode == "named":
        for b in named:
            inbox[b[1]:b[3], b[0]:b[2]] = True
    look_boxes = named + [b for b in LEAD_PLACES.get(code, []) if b not in named]

    Ap = rgb(approved_file(code)); alpha = grey(alpha_file(code))
    res["approved_picture"] = dict(file=approved_file(code), sha256=sha(approved_file(code)), alpha_file=alpha_file(code), alpha_sha256=sha(alpha_file(code)))
    assert Ap.shape[0] * 5 // 3 == HH and Ap.shape[1] * 5 // 3 == HW and alpha.shape == Ap.shape[:2]
    alpha_not_this_picture = int(((alpha == 0) & (Ap != G8).any(axis=2)).sum())
    res["approved_picture"]["alpha_0_but_not_ground_px"] = alpha_not_this_picture

    sa_y, sa_x = np.nonzero(ch & inbox)                       # (a) named places
    sb_y, sb_x = np.nonzero(ch & ~inbox)                      # (b) everywhere else
    res["changed_px_in_named_boxes"] = int(len(sa_y)); res["changed_px_outside_named_boxes"] = int(len(sb_y))
    say("changed", "", "%d pixels changed%s" % (n_ch, (" (%d inside the named boxes of mend.json, %d outside)" % (len(sa_y), len(sb_y))) if inbox.any() else ""))

    # the three enlargements, kept only at the changed pixels
    ys_all, xs_all = np.nonzero(ch)
    enl = {}; la = None; U8_L4 = None
    if True:
        U = cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4)
        np.clip(U, 0, 255, out=U)
        enl["L4"] = U[ys_all, xs_all].copy()
        U8_L4 = (U + 0.5).astype(np.uint8); del U
        im = Image.fromarray(Ap)
        U3 = np.asarray(im.resize((HW, HH), Image.LANCZOS))
        enl["L3"] = U3[ys_all, xs_all].astype(np.float32)
        la = 0.299 * U3[..., 0].astype(np.float32) + 0.587 * U3[..., 1] + 0.114 * U3[..., 2]; del U3
        UB = np.asarray(im.resize((HW, HH), Image.BICUBIC))
        enl["BC"] = UB[ys_all, xs_all].astype(np.float32); del UB
    a_sel = inbox[ys_all, xs_all]                              # which of the changed pixels are in named boxes
    p_new = A[ys_all, xs_all].astype(np.float32); p_old = B[ys_all, xs_all].astype(np.float32)
    mb_at = Mb[ys_all, xs_all]

    # ---------------- (a) named places
    if inbox.any():
        na = {}
        sel = a_sel
        na["changed_px"] = int(sel.sum())
        na["by_mask_before"] = mask_bins(mb_at[sel])
        na["largest_change_levels"] = int(np.abs(p_new[sel] - p_old[sel]).max()) if sel.any() else 0
        # distance from the half-cover line: centre of the pixel to the centre of the nearest pixel on the other side, less half a pixel
        wside = (Mb >= 128).astype(np.uint8)
        far_w = far_g = 0.0; wbox = None
        for b in named:
            x0, y0, x1, y1 = max(0, b[0] - 40), max(0, b[1] - 40), min(HW, b[2] + 40), min(HH, b[3] + 40)
            w = wside[y0:y1, x0:x1]; c = (ch & inbox)[y0:y1, x0:x1]
            dw = cv2.distanceTransform(w, cv2.DIST_L2, 5); dg = cv2.distanceTransform(1 - w, cv2.DIST_L2, 5)
            if (c & (w > 0)).any():
                far_w = max(far_w, float(dw[c & (w > 0)].max()) - 0.5)
            if (c & (w == 0)).any():
                far_g = max(far_g, float(dg[c & (w == 0)].max()) - 0.5)
        na["weapon_side_changed_px"] = int((mb_at[sel] >= 128).sum())
        na["weapon_side_farthest_from_half_cover_line_hires_px"] = round(far_w, 2)
        na["ground_side_changed_px"] = int((mb_at[sel] < 128).sum())
        na["ground_side_farthest_from_half_cover_line_hires_px"] = round(far_g, 2)
        na["between_old_and_enlargement"] = {}
        for k in ("L4", "L3", "BC"):
            ex = between(p_new[sel], p_old[sel], enl[k][sel])
            # three-way: old, enlargement, ground (the mend also caps a pixel at what a blend with the ground allows)
            lo = np.minimum(np.minimum(p_old[sel], enl[k][sel]), GF); hi = np.maximum(np.maximum(p_old[sel], enl[k][sel]), GF)
            ex3 = np.maximum(p_new[sel] - hi, lo - p_new[sel]).max(axis=1) - ALLOW2
            na["between_old_and_enlargement"][k] = dict(px_outside=int((ex > 0).sum()), largest_outside_levels=round(float(ex.max() + ALLOW2), 1) if (ex > 0).any() else 0.0,
                                                        px_outside_also_counting_the_ground=int((ex3 > 0).sum()),
                                                        largest_outside_also_counting_the_ground=round(float(ex3.max() + ALLOW2), 1) if (ex3 > 0).any() else 0.0)
            if k == "L4":
                bad = np.nonzero(sel)[0][ex > 0]
                na["places_outside_L4"] = places(ys_all[bad], xs_all[bad], 3)
        for nm, m0, m1 in (("mask", Mb, Ma), ("mask_closed", Cb, Ca)):
            d = m0 != m1
            na[nm] = dict(px_changed_in_boxes=int((d & inbox).sum()), px_changed_outside_boxes=int((d & ~inbox).sum()),
                          largest_change=int(np.abs(m0.astype(np.int16) - m1).max()),
                          px_crossing_half_cover=int(((m0 >= 128) != (m1 >= 128)).sum()),
                          from_to=sorted({"%d>%d" % (a_, b_) for a_, b_ in zip(m0[d][:5000].tolist(), m1[d][:5000].tolist())})[:12])
        res["named_places"] = na
        b = na["between_old_and_enlargement"]
        say("named a", "", "%d changed in the named boxes: %d on the weapon side (farthest %.1f px from the half-cover line), %d on the ground side (farthest %.1f px); largest change %d levels" % (
            na["changed_px"], na["weapon_side_changed_px"], far_w, na["ground_side_changed_px"], far_g, na["largest_change_levels"]))
        say("named b", "PASS" if b["L4"]["px_outside"] == 0 else "FAIL", "ends between the old value and the plain enlargement (1 level allowed): outside L4 %d px (largest %.1f), L3 %d (%.1f), BC %d (%.1f); counting the ground as a third end: L4 %d, L3 %d, BC %d" % (
            b["L4"]["px_outside"], b["L4"]["largest_outside_levels"], b["L3"]["px_outside"], b["L3"]["largest_outside_levels"], b["BC"]["px_outside"], b["BC"]["largest_outside_levels"],
            b["L4"]["px_outside_also_counting_the_ground"], b["L3"]["px_outside_also_counting_the_ground"], b["BC"]["px_outside_also_counting_the_ground"]))
        cross = na["mask"]["px_crossing_half_cover"] + na["mask_closed"]["px_crossing_half_cover"]
        say("named c", "PASS" if cross == 0 else "FAIL", "masks inside the boxes: outline mask %d px changed (largest %d level), closed mask %d px (largest %d); pixels crossing half cover: %d and %d" % (
            na["mask"]["px_changed_in_boxes"], na["mask"]["largest_change"], na["mask_closed"]["px_changed_in_boxes"], na["mask_closed"]["largest_change"],
            na["mask"]["px_crossing_half_cover"], na["mask_closed"]["px_crossing_half_cover"]))

    # ---------------- (b) the seven conditions
    sel = ~a_sel
    where = "outside the named boxes" if inbox.any() else "whole picture"
    # 1
    bins = mask_bins(mb_at[sel]); n_w = bins["mask 128 to 255 (weapon side)"]
    c1 = dict(where=where, changed_px=int(sel.sum()), by_mask_before=bins, weapon_side_changed_px=n_w,
              by_closed_mask_before=mask_bins(Cb[ys_all, xs_all][sel]))
    if n_w:
        c1["places"] = places(ys_all[sel][mb_at[sel] >= 128], xs_all[sel][mb_at[sel] >= 128], 3)
    res["cond1"] = c1
    say("cond 1", "PASS" if n_w == 0 else "FAIL", "%s: %d changed; on the weapon side (mask 128 or more): %d; at mask 0: %d, 1: %d, 2 to 7: %d, 8 to 127: %d" % (
        where, c1["changed_px"], n_w, bins["mask 0"], bins["mask 1"], bins["mask 2 to 7"], bins["mask 8 to 127"]))
    # 2
    c2 = dict(where=where, allow_levels=ALLOW2, verdict_by="L4")
    for k in ("L4", "L3", "BC"):
        g = np.broadcast_to(GF, p_new[sel].shape)
        ex = between(p_new[sel], g, enl[k][sel])
        c2[k] = dict(px_outside=int((ex > 0).sum()), largest_outside_levels=round(float(ex.max() + ALLOW2), 1) if (ex > 0).any() else 0.0)
        if k == "L4" and (ex > 0).any():
            bad = np.nonzero(sel)[0][ex > 0]
            c2["places"] = places(ys_all[bad], xs_all[bad], 3)
            j = bad[np.argmax(ex[ex > 0])]
            c2["worst_pixel"] = dict(xy=[int(xs_all[j]), int(ys_all[j])], before=p_old[j].astype(int).tolist(), after=p_new[j].astype(int).tolist(), enlargement_L4=[round(float(v), 1) for v in enl["L4"][j]])
    # also: did the change move every pixel toward the span (never away)? how many moved further from the ground than before
    if sel.any():
        d_new = np.abs(p_new[sel] - GF).max(axis=1); d_old = np.abs(p_old[sel] - GF).max(axis=1)
        c2["px_further_from_ground_than_before"] = int((d_new > d_old).sum())
        c2["px_now_exact_ground"] = int((d_new == 0).sum())
    res["cond2"] = c2
    say("cond 2", "PASS" if c2["L4"]["px_outside"] == 0 else "FAIL", "%s: changed pixels not between ground and the plain enlargement (1 level allowed): L4 %d px (largest %.1f levels beyond) <- verdict; L3 %d (%.1f); BC %d (%.1f)" % (
        where, c2["L4"]["px_outside"], c2["L4"]["largest_outside_levels"], c2["L3"]["px_outside"], c2["L3"]["largest_outside_levels"], c2["BC"]["px_outside"], c2["BC"]["largest_outside_levels"]))
    # 3
    c3 = dict(where=where)
    for nm, m0, m1, f0, f1 in (("mask", Mb, Ma, mb_p, ma_p), ("mask_closed", Cb, Ca, cb_p, ca_p)):
        d = m0 != m1
        c3[nm] = dict(file_same=sha(f0) == sha(f1), px_differ=int(d.sum()), px_differ_outside_named_boxes=int((d & ~inbox).sum()),
                      px_crossing_half_cover=int(((m0 >= 128) != (m1 >= 128)).sum()))
    c3["picture_px_changed_at_half_cover_or_more"] = n_w
    c3["picture_px_changed_at_half_cover_or_more_closed_mask"] = int((Cb[ys_all, xs_all][sel] >= 128).sum())
    res["cond3"] = c3
    bad3 = c3["mask"]["px_differ_outside_named_boxes"] + c3["mask_closed"]["px_differ_outside_named_boxes"] + n_w
    say("cond 3", "PASS" if bad3 == 0 else "FAIL", "%s: outline mask %s (%d px differ), closed mask %s (%d px differ); picture pixels at half cover or more that changed: %d (by the closed mask: %d)" % (
        where, "file byte for byte the same" if c3["mask"]["file_same"] else "FILE DIFFERS", c3["mask"]["px_differ_outside_named_boxes"],
        "file byte for byte the same" if c3["mask_closed"]["file_same"] else "FILE DIFFERS", c3["mask_closed"]["px_differ_outside_named_boxes"], n_w, c3["picture_px_changed_at_half_cover_or_more_closed_mask"]))
    # 4 (whole picture, after; before for comparison)
    ngA = (A != G8).any(axis=2); ngB = (B != G8).any(axis=2)
    c4 = dict(after=dict(mask_0_not_ground_px=int(((Ma == 0) & ngA).sum()), closed_mask_0_not_ground_px=int(((Ca == 0) & ngA).sum()),
                         mask_over_0_but_exact_ground_px=int(((Ma > 0) & ~ngA).sum())),
              before=dict(mask_0_not_ground_px=int(((Mb == 0) & ngB).sum()), closed_mask_0_not_ground_px=int(((Cb == 0) & ngB).sum()),
                          mask_over_0_but_exact_ground_px=int(((Mb > 0) & ~ngB).sum())))
    if c4["after"]["mask_0_not_ground_px"] or c4["after"]["closed_mask_0_not_ground_px"]:
        yy, xx = np.nonzero(((Ma == 0) | (Ca == 0)) & ngA); c4["places"] = places(yy, xx, 3)
    res["cond4"] = c4
    say("cond 4", "PASS" if c4["after"]["mask_0_not_ground_px"] + c4["after"]["closed_mask_0_not_ground_px"] == 0 else "FAIL",
        "whole picture: pixels with mask 0 that are not 110,110,112: outline mask %d, closed mask %d (before: %d and %d); mask over 0 but exact ground: %d (before %d)" % (
            c4["after"]["mask_0_not_ground_px"], c4["after"]["closed_mask_0_not_ground_px"], c4["before"]["mask_0_not_ground_px"], c4["before"]["closed_mask_0_not_ground_px"],
            c4["after"]["mask_over_0_but_exact_ground_px"], c4["before"]["mask_over_0_but_exact_ground_px"]))
    del ngA, ngB
    # 5
    lo_f, hi_f = local_range(Ap)
    nb_b, pts_nb_b = count_noblend(B, Mb, lo_f, hi_f); nb_a, pts_nb_a = count_noblend(A, Ma, lo_f, hi_f)
    nb_u, _ = count_noblend(U8_L4, Ma, lo_f, hi_f)
    s4_b, pts_s4_b = count_speck4(B, Mb, la); s4_a, pts_s4_a = count_speck4(A, Ma, la)
    c5 = dict(noblend_rule2=dict(before=nb_b, after=nb_a, plain_enlargement_L4_with_the_mask_after=nb_u), speck4=dict(before=s4_b, after=s4_a), at_places=[])
    for b in look_boxes:
        c5["at_places"].append(dict(box=b, noblend_over_10=[in_box(pts_nb_b, b), in_box(pts_nb_a, b)],
                                    noblend_over_30=[in_box(dict(x=pts_nb_b["x"][pts_nb_b["e"] > 30], y=pts_nb_b["y"][pts_nb_b["e"] > 30]), b),
                                                     in_box(dict(x=pts_nb_a["x"][pts_nb_a["e"] > 30], y=pts_nb_a["y"][pts_nb_a["e"] > 30]), b)],
                                    speck4=[in_box(pts_s4_b, b), in_box(pts_s4_a, b)]))
    c5["places_left_noblend_over_10"] = places(pts_nb_a["y"], pts_nb_a["x"], 3)
    c5["places_left_speck4"] = places(pts_s4_a["y"], pts_s4_a["x"], 3)
    res["cond5"] = c5
    left = nb_a["over_30"] + s4_a["px"]
    more = nb_a["over_10"] > nb_b["over_10"] or nb_a["over_30"] > nb_b["over_30"] or s4_a["px"] > s4_b["px"]
    v5 = "PASS" if left == 0 and not more else ("FAIL" if more else "LEFT")
    say("cond 5", v5, "whole picture, before -> after: noblend's rule more than 10 beyond: %d -> %d (the plain enlargement itself has %d), more than 30: %d -> %d; speck4's rule: %d -> %d (brighter %d -> %d, darker %d -> %d)" % (
        nb_b["over_10"], nb_a["over_10"], nb_u["over_10"], nb_b["over_30"], nb_a["over_30"], s4_b["px"], s4_a["px"], s4_b["brighter"], s4_a["brighter"], s4_b["darker"], s4_a["darker"]))
    for p in c5["at_places"]:
        say("cond 5", "PASS" if p["noblend_over_30"][1] + p["speck4"][1] == 0 else "LEFT", "at %s: noblend more than 10: %d -> %d, more than 30: %d -> %d; speck4: %d -> %d" % (
            p["box"], p["noblend_over_10"][0], p["noblend_over_10"][1], p["noblend_over_30"][0], p["noblend_over_30"][1], p["speck4"][0], p["speck4"][1]))
    del la, U8_L4
    # 6
    mB = json.load(open(bd + "measures_before.json")); mA = json.load(open(out_dir + "measures.json"))
    def six(m):
        r, o = m["reduced_vs_approved"], m["outline"]
        return dict(mean=r["mean_worst"], p999=r["p999_worst"], largest=r["max_worst"], px_over_largest_limit=r["px_over_largest_limit"],
                    outline_overlap=o["iou"], farthest_outside_frame_px=o["farthest_outside_frame_px"], lock_pass=m["lock"]["pass"],
                    lock_flags={k: v for k, v in m["lock"].items() if k.endswith("_ok")})
    fB, fA = six(mB), six(mA)
    wpn = alpha > 0
    mine_A = lock_measure(A, Ap, wpn); mine_A["outline_overlap"] = overlap(Ma, alpha)
    mine_B = lock_measure(B, Ap, wpn) if n_ch else dict(mine_A)
    if n_ch:
        mine_B["outline_overlap"] = overlap(Mb, alpha)
    # the same over my own idea of "the weapon's pixels": every frame pixel of the approved picture that is not exact ground
    own = lock_measure(A, Ap, (Ap != G8).any(axis=2))
    worse = [k for k in ("mean", "p999", "largest", "px_over_largest_limit", "farthest_outside_frame_px") if fA[k] > fB[k]] + (["outline_overlap"] if fA["outline_overlap"] < fB["outline_overlap"] else [])
    agree = dict(mean=abs(mine_A["mean_worst_single_precision"] - fA["mean"]) <= 0.00011, p999=abs(mine_A["p999_worst"] - fA["p999"]) <= 0.0051, largest=abs(mine_A["largest_worst"] - fA["largest"]) <= 0.011,
                 px_over_largest_limit=mine_A["px_over_largest_limit"] == fA["px_over_largest_limit"], outline_overlap=abs(mine_A["outline_overlap"] - fA["outline_overlap"]) <= 0.0000011)
    res["cond6"] = dict(file_before=fB, file_after=fA, worse_in_file=worse, mine_after=mine_A, mine_before=mine_B, mine_agrees_with_file_after=agree,
                        mine_after_over_every_not_ground_frame_px=own, weapon_px_rule="frame pixels where the approved picture's outline (final_alpha.png) is over 0")
    say("cond 6", "PASS" if not worse else "FAIL", "measures.json before -> after: mean %.4f -> %.4f, 99.9th %.3f -> %.3f, largest %.2f -> %.2f, px over the limit of 12: %d -> %d, outline overlap %.6f -> %.6f, farthest outside %.3f -> %.3f%s" % (
        fB["mean"], fA["mean"], fB["p999"], fA["p999"], fB["largest"], fA["largest"], fB["px_over_largest_limit"], fA["px_over_largest_limit"], fB["outline_overlap"], fA["outline_overlap"],
        fB["farthest_outside_frame_px"], fA["farthest_outside_frame_px"], ("; WORSE: " + ", ".join(worse)) if worse else "; nothing worse"))
    say("cond 6", "PASS" if all(agree.values()) else "FAIL", "my own measure of the picture after (reduced by area averaging, over the weapon's %d frame px): mean %.4f in double precision (%.4f summed in single precision as the file does), 99.9th %.3f, largest %.2f, px over 12: %d, overlap %.6f; %s (my measure before: mean %.4f, 99.9th %.3f, largest %.2f, px over 12: %d)" % (
        mine_A["weapon_px"], mine_A["mean_worst"], mine_A["mean_worst_single_precision"], mine_A["p999_worst"], mine_A["largest_worst"], mine_A["px_over_largest_limit"], mine_A["outline_overlap"],
        "agrees with the file" if all(agree.values()) else "DOES NOT AGREE with the file in: " + ", ".join(k for k, v in agree.items() if not v),
        mine_B["mean_worst"], mine_B["p999_worst"], mine_B["largest_worst"], mine_B["px_over_largest_limit"]))
    # 7
    fa = png_facts(pa); fb = png_facts(pb)
    ok7 = (fa["signature_ok"] and fa["bit_depth"] == 8 and fa["colour_type"] == 2 and fa["chunk_kinds"] == ["IDAT", "IEND", "IHDR"] and fa["bad_crc"] == 0 and fa["trailing_bytes"] == 0
           and (fa["width"], fa["height"]) == (fb["width"], fb["height"]) and fa["first_chunk"] == "IHDR" and fa["last_chunk"] == "IEND")
    fm = {nm: png_facts(p) for nm, p in (("mask", ma_p), ("mask_closed", ca_p))}
    res["cond7"] = dict(picture_after=fa, picture_before=fb, masks_after=fm)
    say("cond 7", "PASS" if ok7 else "FAIL", "picture: PNG %d x %d (before %d x %d), %d bit, colour type %d (2 = RGB, no alpha), chunks %s, %d bytes (before %d); masks: colour type %d and %d (0 = grey), %d bit, chunks %s" % (
        fa["width"], fa["height"], fb["width"], fb["height"], fa["bit_depth"], fa["colour_type"], " ".join(fa["chunk_kinds"]), fa["bytes"], fb["bytes"],
        fm["mask"]["colour_type"], fm["mask_closed"]["colour_type"], fm["mask"]["bit_depth"], " ".join(sorted(set(fm["mask"]["chunk_kinds"]) | set(fm["mask_closed"]["chunk_kinds"])))))

    # ---------------- not one of the seven, added after the first look (SW127, 2:40 AM): grey pits inside the weapon.
    # The outline mask has pinholes (value under 128 where the closed mask says weapon). A change that pulls such a pixel
    # toward the ground makes a grey dot inside the weapon. Counted three ways, all pixels in the picture's own units:
    #  pinhole  changed pixels with outline mask under 128 and closed mask 128 or more; of them pulled toward the ground by over 10 levels
    #  dent     changed pixels pulled toward the ground by over 10 levels, whose 8 neighbours after are on average over 30 levels
    #           off the ground and over 25 further off than the pixel itself
    #  pit      any pixel under 12 levels off the ground whose 8 neighbours are on average over 40 off: before against after
    dA = np.abs(A.astype(np.int16) - G8.astype(np.int16)).max(axis=2).astype(np.float32); dB = np.abs(B.astype(np.int16) - G8.astype(np.int16)).max(axis=2).astype(np.float32)
    k8 = np.ones((3, 3), np.float32) / 8.0; k8[1, 1] = 0
    nbA = cv2.filter2D(dA, -1, k8); nbB = cv2.filter2D(dB, -1, k8)
    pin = ch & (Mb < 128) & (Cb >= 128)
    dent = ch & ((dB - dA) > 10) & (nbA > 30) & (dA < nbA - 25)
    pitA = (dA < 12) & (nbA > 40); pitB = (dB < 12) & (nbB > 40)
    yy, xx = np.nonzero(dent)
    res["grey_pits"] = dict(changed_px_in_pinholes_of_the_outline_mask=int(pin.sum()), of_them_pulled_toward_ground_by_over_10=int((pin & ((dB - dA) > 10)).sum()),
                            of_them_exact_ground_now=int((pin & (dA == 0) & (dB > 0)).sum()),
                            dent_px=int(dent.sum()), dent_groups=int(cv2.connectedComponents(dent.astype(np.uint8), connectivity=8)[0] - 1),
                            dent_by_closed_mask=mask_bins(Cb[dent]), dent_places=places(yy, xx, 3),
                            pit_px_before=int(pitB.sum()), pit_px_after=int(pitA.sum()), pit_px_new=int((pitA & ~pitB).sum()), pit_px_gone=int((pitB & ~pitA).sum()))
    gp = res["grey_pits"]
    say("grey pits", "PASS" if gp["dent_px"] == 0 and gp["pit_px_new"] == 0 else "FAIL", "added check, not one of the seven: changed pixels in pinholes of the outline mask (under 128 where the closed mask says weapon): %d, of them pulled toward the ground by over 10 levels: %d (exact ground now: %d); dents (pulled over 10 toward the ground among neighbours that stay far off it): %d px in %d groups; grey pits in the whole picture %d -> %d (new %d, gone %d)" % (
        gp["changed_px_in_pinholes_of_the_outline_mask"], gp["of_them_pulled_toward_ground_by_over_10"], gp["of_them_exact_ground_now"], gp["dent_px"], gp["dent_groups"], gp["pit_px_before"], gp["pit_px_after"], gp["pit_px_new"], gp["pit_px_gone"]))
    del dA, dB, nbA, nbB

    # places to look at
    res["places_most_changed"] = places(ys_all, xs_all, 3)
    res["look_boxes"] = look_boxes
    res["verdicts"] = L
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("codes", nargs="+")
    ap.add_argument("--before", default=HERE + "before/")
    ap.add_argument("--tag", default="run")
    ap.add_argument("--boxes", default="named", choices=["named", "none"])
    a = ap.parse_args()
    bdir = a.before if a.before.endswith("/") else a.before + "/"
    os.makedirs(HERE + "results", exist_ok=True)
    jp = HERE + "results/%s.json" % a.tag
    allr = json.load(open(jp)) if os.path.exists(jp) else {}
    for code in a.codes:
        r = check(code, bdir, a.boxes)
        allr[code] = r
        print("\n".join(r["verdicts"]), flush=True)
        json.dump(allr, open(jp, "w"), indent=1)
        open(HERE + "results/%s.txt" % a.tag, "w").write("\n".join(l for c in allr for l in allr[c]["verdicts"]) + "\n")
