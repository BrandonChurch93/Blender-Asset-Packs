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

Scheme v2 (--scheme v2 --T N, the lead's order of 2:42 AM) checks the pixels by side, not by box:
 ground side (outline mask under 128), all 19 and in the boxes too: condition 2, and "span clamp only" (a channel that
   changed was outside the span of ground and plain enlargement before and sits at the span's end now), and "true
   outside only" (no changed pixel in a ground region of 600 px or less, none where the closed mask says weapon)
 weapon side (128 or more), named boxes only: all within 2.0 px inside the half-cover line; each ends within T of the
   plain enlargement and between its old value and the plain enlargement; none moved toward the ground unless the
   plain enlargement lies that way; my lock measure over the whole weapon, outside the boxes, inside the boxes
 condition 8: the count of grey pits must not rise (a pixel under 12 levels off the ground whose 8 neighbours average
   over 40 off); a new pit where the plain enlargement is itself not near the ground is a FAIL in any case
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
# the order that stands (the lead, three mails after 2:50 AM on December 4, 2026; cited by what they say):
HELD_BOXES = {"SW127": [[1515, 5945, 1995, 6147]], "BD77": [[2243, 5901, 2669, 6147]], "TR94": [[1500, 5890, 2160, 6165]]}     # mended by the "held solve"
GROUND_BOXES = {"SW127": [[2262, 1108, 2298, 1146]]}                                      # mended by the narrow ground-side rule with the put-back
LEAD_TRY = {"SW127": dict(changed_px=6919, mean=0.1248, p999=1.72, largest=25.4, px_over_12=68),   # STATED by the lead from its own try (mw/hires/lead_try/held.py), the held solve alone
            "BD77": dict(changed_px=4156, mean=0.1222, p999=1.52, largest=26.4, px_over_12=34),
            "TR94": dict(changed_px=8497, mean=0.1187, p999=1.04, largest=25.12, px_over_12=73)}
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
def lock_regions(P8, A8, regions):
    """My lock measure over several sets of frame pixels at once: {name: boolean frame mask}."""
    dif = np.abs(reduce_area(P8) - A8.astype(np.float32))
    out = {}
    for nm, w in regions.items():
        if not w.any():
            out[nm] = dict(frame_px=0); continue
        dw = dif[w]
        out[nm] = dict(frame_px=int(w.sum()), mean=round(float(dw.mean(axis=0, dtype=np.float64).max()), 4), p999=round(float(np.percentile(dw, 99.9, axis=0).max()), 3),
                       largest=round(float(dw.max()), 2), px_over_largest_limit=int((dw.max(axis=1) > LIMIT_LARGEST).sum()))
    return out


# ----------------------------------------------------------------------------- the order of 2:50 AM: (a') held clamp, (b') stretches
def to_frame(sel, FH, FW):
    """Frame pixels that hold a part of any chosen hi-res pixel (a hi-res pixel x lies on frame pixels 3x // 5 and (3x + 2) // 5)."""
    ys, xs = np.nonzero(sel); f = np.zeros((FH, FW), bool)
    for fy in (ys * 3 // 5, np.minimum((ys * 3 + 2) // 5, FH - 1)):
        for fx in (xs * 3 // 5, np.minimum((xs * 3 + 2) // 5, FW - 1)):
            f[fy, fx] = True
    return f


def from_frame(f, ys, xs):
    """For hi-res pixels: does any frame pixel they lie on have the flag?"""
    FH, FW = f.shape; r = np.zeros(len(ys), bool)
    for fy in (ys * 3 // 5, np.minimum((ys * 3 + 2) // 5, FH - 1)):
        for fx in (xs * 3 // 5, np.minimum((xs * 3 + 2) // 5, FW - 1)):
            r |= f[fy, fx]
    return r


def under_frame(f, HH, HW):
    """All hi-res pixels that lie on a flagged frame pixel."""
    FH, FW = f.shape; ys = np.arange(HH); xs = np.arange(HW); W = np.zeros((HH, HW), bool)
    for fy in (ys * 3 // 5, np.minimum((ys * 3 + 2) // 5, FH - 1)):
        for fx in (xs * 3 // 5, np.minimum((xs * 3 + 2) // 5, FW - 1)):
            W |= f[fy][:, fx]
    return W


def true_outside(m8, least=600):
    """Ground side (outline mask under 128) in regions of more than `least` hi-res px, regions joined by sides."""
    n, lab, st, _ = cv2.connectedComponentsWithStats((m8 < 128).astype(np.uint8), connectivity=4)
    big = st[:, cv2.CC_STAT_AREA] > least; big[0] = False
    return big[lab]


def frame_diff(P8, A8, wpn):
    return np.abs(reduce_area(P8) - A8.astype(np.float32)).max(axis=2) * wpn


def out_of_span(P, slo, shi):
    """How far a pixel lies outside the span of ground and plain enlargement, worst channel, levels (0 or less = inside)."""
    Pi = P.astype(np.int16)
    return np.maximum((Pi - shi).max(axis=2), (slo.astype(np.int16) - Pi).max(axis=2))


def beyond_range(P, lo_f, hi_f):
    """How far a pixel lies beyond the approved picture's lowest and highest value in the 3 x 3 frame pixels round the
    frame pixel it falls in (hi-res pixel i -> frame pixel i * 3 // 5), worst channel, levels (0 or less = inside)."""
    HH, HW = P.shape[:2]; fy = (np.arange(HH) * 3 // 5)[:, None]; fx = (np.arange(HW) * 3 // 5)[None, :]
    out = np.full((HH, HW), -32768, np.int16)
    for c in range(3):
        Pc = P[..., c].astype(np.int16)
        np.maximum(out, Pc - hi_f[..., c][fy, fx], out=out); np.maximum(out, lo_f[..., c][fy, fx].astype(np.int16) - Pc, out=out)
    return out


def my_hold(S, select, slo, shi, A8, wpn, dS, rounds=40):
    """The ground-side rule in my own code, from picture S: the pixels `select(S)` names are limited to the span; where a
    weapon frame pixel then lies over max(12, its difference in S), the hi-res pixels on it get their old values back;
    again until none is left."""
    take = select(S)
    C = S.copy(); C[take] = np.clip(S[take], slo[take], shi[take])
    back = np.zeros(take.shape, bool); n = 0
    for n in range(1, rounds + 1):
        worse = frame_diff(C, A8, wpn) > np.maximum(LIMIT_LARGEST, dS) + 0.005
        if not worse.any():
            break
        W = under_frame(worse, *take.shape) & (C != S).any(axis=2)
        if not W.any():
            break
        C[W] = S[W]; back |= W
    return C, take, back, n


def left_check(S, B, A, Mb, A8, alpha, Up8, fbx, select, pts_nb_a, pts_s4_a, plain_over_10, what, region=None):
    """Condition 5 as ordered, and the hold. Nothing of the maker's is read: "left" is found in the picture itself (a pixel
    the rule's own selection still names in the picture after). S = the picture the ground-side rule started from,
    B = the 2:16 AM picture, fbx = the frame pixels of the named boxes (the hold is judged outside them)."""
    HH, HW = A.shape[:2]; FH, FW = A8.shape[:2]; wpn = alpha > 0
    outside = true_outside(Mb)
    slo = np.minimum(Up8, G8); shi = np.maximum(Up8, G8)
    dB = frame_diff(B, A8, wpn); dS = dB if S is B else frame_diff(S, A8, wpn); dA = frame_diff(A, A8, wpn)
    r = {}; lines = []
    # the hold: no weapon frame pixel above max(12, before)
    up = wpn & (dA > np.maximum(LIMIT_LARGEST, dB) + 0.01)
    upS = wpn & (dA > np.maximum(LIMIT_LARGEST, dS) + 0.01)
    rise = (dA - dB)[wpn & ~fbx]
    r["hold"] = dict(frame_px_above_max_12_or_before=int(up.sum()), outside_named_boxes=int((up & ~fbx).sum()), inside_named_boxes=int((up & fbx).sum()),
                     inside_named_boxes_against_the_state_the_ground_rule_started_from=int((upS & fbx).sum()),
                     largest_rise_outside_named_boxes=round(float(rise.max()), 2) if len(rise) else 0.0, frame_px_that_rose_by_over_0_5=int((wpn & (dA > dB + 0.5)).sum()),
                     frame_px_that_rose_by_over_0_5_outside_named_boxes=int((wpn & ~fbx & (dA > dB + 0.5)).sum()),
                     frame_px_that_fell_by_over_0_5=int((wpn & (dA < dB - 0.5)).sum()), places=places(*np.nonzero(up & ~fbx), 3) if (up & ~fbx).any() else [])
    q = r["hold"]
    lines.append(("hold", "PASS" if q["outside_named_boxes"] == 0 else "FAIL", "weapon frame pixels whose difference from the approved picture now lies above max(12, what it was before): %d outside the named boxes (must be 0), %d inside them (%d against the picture the ground-side rule started from); largest rise of one frame pixel outside the boxes %.2f; frame pixels that rose by over 0.5: %d (outside the boxes %d), that fell by over 0.5: %d" % (
        q["outside_named_boxes"], q["inside_named_boxes"], q["inside_named_boxes_against_the_state_the_ground_rule_started_from"], q["largest_rise_outside_named_boxes"],
        q["frame_px_that_rose_by_over_0_5"], q["frame_px_that_rose_by_over_0_5_outside_named_boxes"], q["frame_px_that_fell_by_over_0_5"])))
    # left pixels and the frame pixels they lie on
    lim = np.maximum(LIMIT_LARGEST, dS)
    L = select(A)
    FL = to_frame(L, FH, FW)
    js = np.zeros((FH, FW), bool); jn = np.zeros((FH, FW), bool); k3 = np.ones((3, 3), np.uint8)
    fyy, fxx = np.mgrid[0:FH, 0:FW]
    for a in range(3):
        for b in range(3):
            cls = FL & (fyy % 3 == a) & (fxx % 3 == b)
            if not cls.any():
                continue
            Wm = under_frame(cls, HH, HW) & L
            T = A.copy(); T[Wm] = np.clip(A[Wm], slo[Wm], shi[Wm])
            over = frame_diff(T, A8, wpn) > lim - 0.005          # at the limit within the rounding of my reduction counts as over
            js |= cls & over; jn |= cls & (cv2.dilate(over.astype(np.uint8), k3) > 0)
            del T
    ys, xs = np.nonzero(L)
    p_self = from_frame(js, ys, xs); p_near = from_frame(jn, ys, xs)
    # my own run of the rule from S, in rounds
    C, take, back, rounds = my_hold(S, select, slo, shi, A8, wpn, dS)
    mineL = select(C)
    p_mine = mineL[ys, xs]
    unexplained = ~p_near & ~p_mine
    fb_px = from_frame(fbx, ys, xs)
    dif = (C != A).any(axis=2)
    dy, dx = np.nonzero(dif); dif_box = from_frame(fbx, dy, dx)
    r["left"] = dict(the_rules_own_selection=what, taken_px_by_my_count=int(take.sum()), left_px=int(len(ys)), left_px_at_named_boxes=int(fb_px.sum()), frame_px_with_a_left_px=int(FL.sum()),
                     left_px_rightly_left_by_its_own_frame_px=int(p_self.sum()), left_px_rightly_left_by_its_own_or_a_touching_frame_px=int(p_near.sum()),
                     left_px_that_would_have_held_by_that_test=int((~p_near).sum()), of_them_left_by_my_own_run_in_rounds_too=int((~p_near & p_mine).sum()),
                     left_px_unexplained=int(unexplained.sum()), left_px_unexplained_outside_named_boxes=int((unexplained & ~fb_px).sum()),
                     my_own_run=dict(rounds=rounds, put_back_px=int(back.sum()), left_px=int(mineL.sum()), px_where_my_result_differs_from_the_picture=int(dif.sum()),
                                     of_them_outside_named_boxes=int((~dif_box).sum()), places=places(dy, dx, 3)),
                     unexplained_places=places(ys[unexplained], xs[unexplained], 3) if unexplained.any() else [],
                     left_at=[[int(a), int(b)] for a, b in zip(xs[:400], ys[:400])])
    q = r["left"]
    lines.append(("cond 5", "PASS" if q["left_px_unexplained"] == 0 else "FAIL", "the \"left\" pixels (%s; still so in the picture after): %d on %d frame pixels (%d of the pixels at the named boxes); clamping the left pixels of one frame pixel in my own code puts that frame pixel over max(12, before) for %d of them, that one or a touching one for %d; would have held by that test: %d, of which my own run of the whole rule in rounds leaves %d too; unexplained: %d (must be 0; outside the named boxes %d)" % (
        what, q["left_px"], q["frame_px_with_a_left_px"], q["left_px_at_named_boxes"], q["left_px_rightly_left_by_its_own_frame_px"], q["left_px_rightly_left_by_its_own_or_a_touching_frame_px"],
        q["left_px_that_would_have_held_by_that_test"], q["of_them_left_by_my_own_run_in_rounds_too"], q["left_px_unexplained"], q["left_px_unexplained_outside_named_boxes"])))
    m = q["my_own_run"]
    lines.append(("cond 5", "PASS" if m["px_where_my_result_differs_from_the_picture"] == 0 else "NOTE", "my own run of the ground-side rule (takes %d, %d rounds, %d put back, %d left): pixels where its result differs from the picture after: %d (outside the named boxes: %d)" % (
        q["taken_px_by_my_count"], m["rounds"], m["put_back_px"], m["left_px"], m["px_where_my_result_differs_from_the_picture"], m["of_them_outside_named_boxes"])))
    # the specks that remain: each under a rightly left frame pixel?
    okpx = np.zeros((HH, HW), bool); okpx[ys[p_near | p_mine], xs[p_near | p_mine]] = True
    def split(pt, k=None):
        y, x = (pt["y"], pt["x"]) if k is None else (pt["y"][k], pt["x"][k])
        o = outside[y, x] & (Mb[y, x] <= 1) & (region[y, x] if region is not None else True); ok = okpx[y, x] & o; notsel = o & ~L[y, x]
        return dict(px=int(len(y)), not_the_rules_pinholes_slits_or_mask_over_1=int((~o).sum()), the_rules_ground=int(o.sum()), rightly_left=int(ok.sum()),
                    not_in_the_rules_selection_so_within_10_of_the_span_or_of_the_approved_range=int(notsel.sum()), left_but_not_excused=int((o & ~ok & ~notsel).sum()),
                    left_but_not_excused_at=[[int(a), int(b)] for a, b in zip(x[o & ~ok & ~notsel][:20], y[o & ~ok & ~notsel][:20])],
                    not_in_selection_at=[[int(a), int(b)] for a, b in zip(x[notsel][:20], y[notsel][:20])], not_the_rules_at=[[int(a), int(b)] for a, b in zip(x[~o][:20], y[~o][:20])])
    s30 = split(pts_nb_a, pts_nb_a["e"] > 30); s4 = split(pts_s4_a); s10 = split(pts_nb_a)
    r["specks_after"] = dict(over_30=s30, speck4=s4, over_10=s10, plain_enlargement_own_over_10=int(plain_over_10))
    k_ns = "not_in_the_rules_selection_so_within_10_of_the_span_or_of_the_approved_range"
    bad = s30["left_but_not_excused"] + s4["left_but_not_excused"] + s30[k_ns] + s4[k_ns]
    over10 = s10["the_rules_ground"] - s10["rightly_left"] > plain_over_10
    lines.append(("cond 5", "PASS" if bad == 0 and not over10 else "FAIL", "specks after: over 30: %d (not the rule's ground, that is pinholes, slits, mask over 1 or outside the rule's box: %d; the rule's ground: %d, of them rightly left %d, not in the rule's selection %d, left but not excused %d); speck4's kind: %d (not the rule's ground %d; the rule's ground %d, rightly left %d, not in the selection %d, not excused %d); over 10 on the rule's ground: %d, of them rightly left %d, the rest %d against the plain enlargement's own %d" % (
        s30["px"], s30["not_the_rules_pinholes_slits_or_mask_over_1"], s30["the_rules_ground"], s30["rightly_left"], s30[k_ns], s30["left_but_not_excused"],
        s4["px"], s4["not_the_rules_pinholes_slits_or_mask_over_1"], s4["the_rules_ground"], s4["rightly_left"], s4[k_ns], s4["left_but_not_excused"],
        s10["the_rules_ground"], s10["rightly_left"], s10["the_rules_ground"] - s10["rightly_left"], plain_over_10)))
    return r, lines


def held_band(Mb, box, pad=16):
    """The weight of the held solve, rebuilt from the lead's words: w = clip((3.5 - dist) / 1.5, 0, 1) by the distance from
    the half-cover line of the outline mask on both sides (centre of the pixel to the centre of the nearest pixel on the
    other side, less half a pixel), times clip((pixels inside the box border + 1) / 6, 0, 1). The distance is taken twice:
    as OpenCV's 5 x 5 measure gives it (what the solve's own code uses) and exactly. Returns the crop's origin and both w."""
    HH, HW = Mb.shape
    x0, y0, x1, y1 = max(0, box[0] - pad), max(0, box[1] - pad), min(HW, box[2] + pad), min(HH, box[3] + pad)
    ins = (Mb[y0:y1, x0:x1] >= 128).astype(np.uint8)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    edge_in = np.minimum.reduce([xx - box[0], box[2] - 1 - xx, yy - box[1], box[3] - 1 - yy]).astype(np.float32)
    w_box = np.clip((edge_in + 1) / 6.0, 0, 1)
    out = []
    for kind in (5, cv2.DIST_MASK_PRECISE):
        d = np.where(ins > 0, cv2.distanceTransform(ins, cv2.DIST_L2, kind), cv2.distanceTransform(1 - ins, cv2.DIST_L2, kind)) - 0.5
        out.append((np.clip((3.5 - d) / 1.5, 0, 1) * w_box).astype(np.float32)); out.append(d)
    return (x0, y0, x1, y1), out[0], out[1], out[2], out[3]


def _edge_and_seeds(B, Mb, Up8, box, pad=40):
    """In one box (with a margin): weapon side, its edge pixels (a ground-side pixel beside them), the seeds of rule (b')
    (weapon side, within 2 px of the line centre to centre, worst channel over 40 from the plain enlargement, inside the box),
    and my reading of the stretches: edge pixels within 6 px of the piece of edge a seed lies at."""
    HH, HW = Mb.shape
    x0, y0, x1, y1 = max(0, box[0] - pad), max(0, box[1] - pad), min(HW, box[2] + pad), min(HH, box[3] + pad)
    ins = (Mb[y0:y1, x0:x1] >= 128).astype(np.uint8)
    depth = cv2.distanceTransform(ins, cv2.DIST_L2, 5)
    off = np.abs(B[y0:y1, x0:x1].astype(np.int16) - Up8[y0:y1, x0:x1].astype(np.int16)).max(axis=2)
    inb = np.zeros(ins.shape, bool); inb[box[1] - y0:box[3] - y0, box[0] - x0:box[2] - x0] = True
    seeds = (ins > 0) & (depth <= 2.01) & (off > 40) & inb
    edge = (ins > 0) & (cv2.erode(ins, cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))) == 0)
    far = lambda sel: cv2.distanceTransform((~sel).astype(np.uint8), cv2.DIST_L2, 5) if sel.any() else np.full(ins.shape, 1e9, np.float32)
    seed_edge = edge & (far(seeds) <= 2.01)
    stretch = edge & (far(seed_edge) <= 6.01)
    return (x0, y0, x1, y1), ins, depth, inb, seeds, edge, stretch, far


def stretch_zone(B, Mb, Up8, named):
    """Hi-res pixels within 4 px (3.5 and half a pixel) of a stretch of edge, by my reading of rule (b')."""
    Z = np.zeros(Mb.shape, bool)
    for box in named:
        (x0, y0, x1, y1), ins, depth, inb, seeds, edge, stretch, far = _edge_and_seeds(B, Mb, Up8, box)
        Z[y0:y1, x0:x1] |= (far(stretch) <= 4.0) & inb
    return Z


def stretches(B, A, Mb, Up8, named, ch):
    out = []; lines = []
    for box in named:
        (x0, y0, x1, y1), ins, depth, inb, seeds, edge, stretch, far = _edge_and_seeds(B, Mb, Up8, box)
        c = ch[y0:y1, x0:x1] & inb; cw = c & (ins > 0); cg = c & (ins == 0)
        dS = far(stretch)
        touched = edge & inb & (far(cw) <= 2.01)                       # edge pixels with a changed weapon-side pixel within 2 px
        # along the box, where the changed weapon-side pixels lie (columns of 40 px)
        xs = np.nonzero(cw)[1] + x0
        cols = {}
        for v in (xs // 40) * 40:
            cols[int(v)] = cols.get(int(v), 0) + 1
        d = dict(box=box, edge_px_in_box=int((edge & inb).sum()), seeds_px=int(seeds.sum()), stretch_edge_px_by_my_reading=int((stretch & inb).sum()),
                 edge_px_with_a_changed_weapon_px_within_2=int(touched.sum()), of_them_outside_my_stretches=int((touched & ~stretch).sum()),
                 changed_weapon_side_px=int(cw.sum()), changed_ground_side_px=int(cg.sum()),
                 changed_weapon_side_px_over_4_from_a_stretch=int((cw & (dS > 4.0)).sum()), farthest_changed_weapon_px_from_a_stretch=round(float(dS[cw].max()), 1) if cw.any() else 0.0,
                 farthest_changed_weapon_px_from_a_seed=round(float(far(seeds)[cw].max()), 1) if cw.any() and seeds.any() else None,
                 changed_weapon_px_by_column_of_40=dict(sorted(cols.items())))
        if (cw & (dS > 4.0)).any():
            yy, xx = np.nonzero(cw & (dS > 4.0)); d["places_outside_stretches"] = places(yy + y0, xx + x0, 3)
        out.append(d)
        lines.append(("weapon 2", "PASS" if d["changed_weapon_side_px_over_4_from_a_stretch"] == 0 else "FAIL",
                      "box %s: edge of the weapon in the box %d hi-res px; seeds (weapon side, within 2 px of the line, over 40 from the plain enlargement) %d px; stretches by my reading (edge within 6 px of a seed's piece of edge) %d edge px = %.0f %% of the edge; edge px that have a changed weapon-side pixel within 2 px: %d (%d of them outside my stretches); weapon-side pixels changed %d, of them more than 4 px (3.5 and half a pixel) from a stretch: %d (must be 0; farthest %.1f px from a stretch, %s from a seed)" % (
                          box, d["edge_px_in_box"], d["seeds_px"], d["stretch_edge_px_by_my_reading"], 100.0 * d["stretch_edge_px_by_my_reading"] / max(1, d["edge_px_in_box"]),
                          d["edge_px_with_a_changed_weapon_px_within_2"], d["of_them_outside_my_stretches"], d["changed_weapon_side_px"], d["changed_weapon_side_px_over_4_from_a_stretch"],
                          d["farthest_changed_weapon_px_from_a_stretch"], d["farthest_changed_weapon_px_from_a_seed"])))
    return out, lines


def check(code, before_dir, boxes_mode, scheme="v1", T=None, plain="L4", after_dir=None):
    out_dir = (after_dir + code + "/") if after_dir else HIRES + code + "/out/"
    has_measures = os.path.exists(out_dir + "measures.json")
    stale = has_measures and scheme == "v4" and sha(out_dir + "measures.json") == sha(before_dir + code + "/measures_before.json")   # not written again yet: it still describes the picture before
    has_measures = has_measures and not stale
    bd = before_dir + code + "/"
    pb, mb_p, cb_p = three(bd); pa, ma_p, ca_p = three(out_dir)
    res = dict(code=code, run_at=now(), before_dir=bd, after_dir=out_dir, boxes_mode=boxes_mode, scheme=scheme, T=T, plain_for_verdict=plain,
               files=dict(picture=os.path.basename(pa), mask=os.path.basename(ma_p), mask_closed=os.path.basename(ca_p)),
               sha256=dict(before=dict(picture=sha(pb), mask=sha(mb_p), mask_closed=sha(cb_p)),
                           after=dict(picture=sha(pa), mask=sha(ma_p), mask_closed=sha(ca_p), measures=sha(out_dir + "measures.json") if has_measures else None)))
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
    V4 = scheme == "v4"
    if V4:                                                   # the three boxes of the lead's last order, whatever mend.json says; a difference is written down
        res["mend_json_boxes_not_in_the_order"] = [b for b in named if b not in HELD_BOXES.get(code, []) + GROUND_BOXES.get(code, [])]
        res["order_boxes_not_in_mend_json"] = [b for b in HELD_BOXES.get(code, []) + GROUND_BOXES.get(code, []) if b not in named]
        named = HELD_BOXES.get(code, []) + GROUND_BOXES.get(code, [])
        inbox[:] = False
        for b in named:
            inbox[b[1]:b[3], b[0]:b[2]] = True
    look_boxes = named + [b for b in LEAD_PLACES.get(code, []) if b not in named]
    named_used = named if boxes_mode == "named" or V4 else []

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
        off = lambda P: np.abs(P.astype(np.int16) - G8.astype(np.int16)).max(axis=2).astype(np.uint8)
        dUp = off(U8_L4) if plain == "L4" else None
        Up8 = U8_L4 if plain == "L4" else None
        im = Image.fromarray(Ap)
        U3 = np.asarray(im.resize((HW, HH), Image.LANCZOS))
        enl["L3"] = U3[ys_all, xs_all].astype(np.float32)
        if plain == "L3": dUp = off(U3); Up8 = U3.copy()
        la = 0.299 * U3[..., 0].astype(np.float32) + 0.587 * U3[..., 1] + 0.114 * U3[..., 2]; del U3
        UB = np.asarray(im.resize((HW, HH), Image.BICUBIC))
        enl["BC"] = UB[ys_all, xs_all].astype(np.float32)
        if plain == "BC": dUp = off(UB); Up8 = UB.copy()
        del UB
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
        say("named b", ("PASS" if b["L4"]["px_outside"] == 0 else "FAIL") if not V4 else "NOTE", ("not a condition of the held solve (it is held by the approved picture's own range instead): " if V4 else "") + "ends between the old value and the plain enlargement (1 level allowed): outside L4 %d px (largest %.1f), L3 %d (%.1f), BC %d (%.1f); counting the ground as a third end: L4 %d, L3 %d, BC %d" % (
            b["L4"]["px_outside"], b["L4"]["largest_outside_levels"], b["L3"]["px_outside"], b["L3"]["largest_outside_levels"], b["BC"]["px_outside"], b["BC"]["largest_outside_levels"],
            b["L4"]["px_outside_also_counting_the_ground"], b["L3"]["px_outside_also_counting_the_ground"], b["BC"]["px_outside_also_counting_the_ground"]))
        cross = na["mask"]["px_crossing_half_cover"] + na["mask_closed"]["px_crossing_half_cover"]
        say("named c", "PASS" if cross == 0 and not (V4 and na["mask"]["px_changed_in_boxes"] + na["mask_closed"]["px_changed_in_boxes"]) else "FAIL", "masks inside the boxes: outline mask %d px changed (largest %d level), closed mask %d px (largest %d); pixels crossing half cover: %d and %d" % (
            na["mask"]["px_changed_in_boxes"], na["mask"]["largest_change"], na["mask_closed"]["px_changed_in_boxes"], na["mask_closed"]["largest_change"],
            na["mask"]["px_crossing_half_cover"], na["mask_closed"]["px_crossing_half_cover"]))

    # ---------------- (b) the seven conditions
    V3 = scheme == "v3"
    V2 = scheme in ("v2", "v3")
    sel = np.ones(len(a_sel), bool) if V2 else ~a_sel
    where = "whole picture" if V2 or not inbox.any() else "outside the named boxes"
    # 1
    bins = mask_bins(mb_at[sel]); n_w = bins["mask 128 to 255 (weapon side)"]
    if V2:                              # scheme v2: the weapon side may change inside the named boxes only (checked under "weapon")
        n_w = int(((mb_at >= 128) & ~a_sel).sum())
    c1 = dict(where=where, changed_px=int(sel.sum()), by_mask_before=bins, weapon_side_changed_px=n_w,
              by_closed_mask_before=mask_bins(Cb[ys_all, xs_all][sel]))
    if n_w:
        c1["places"] = places(ys_all[sel][mb_at[sel] >= 128], xs_all[sel][mb_at[sel] >= 128], 3)
    res["cond1"] = c1
    say("cond 1", "PASS" if n_w == 0 else "FAIL", "%s: %d changed; on the weapon side (mask 128 or more)%s: %d; at mask 0: %d, 1: %d, 2 to 7: %d, 8 to 127: %d%s" % (
        where, c1["changed_px"], " outside the named boxes" if V2 else "", n_w, bins["mask 0"], bins["mask 1"], bins["mask 2 to 7"], bins["mask 8 to 127"],
        ("; weapon side inside the named boxes: %d (see the weapon lines)" % int(((mb_at >= 128) & a_sel).sum())) if V2 else ""))
    # 2
    sel1 = sel
    sel = (mb_at < 128) if V2 else sel1                       # scheme v2: condition 2 is about every ground-side pixel that changed, in the boxes too
    c2 = dict(where=where + (", ground side" if V2 else ""), allow_levels=ALLOW2, verdict_by=plain, px=int(sel.sum()))
    for k in ("L4", "L3", "BC"):
        g = np.broadcast_to(GF, p_new[sel].shape)
        ex = between(p_new[sel], g, enl[k][sel])
        c2[k] = dict(px_outside=int((ex > 0).sum()), largest_outside_levels=round(float(ex.max() + ALLOW2), 1) if (ex > 0).any() else 0.0)
        # a span clamp, channel by channel: a channel that changed was outside the span before and sits at the span's end now
        lo_ = np.minimum(g, enl[k][sel]); hi_ = np.maximum(g, enl[k][sel]); o_ = p_old[sel]; n_ = p_new[sel]
        chg = o_ != n_
        was_in = chg & (o_ >= lo_ - ALLOW2) & (o_ <= hi_ + ALLOW2)
        not_end = chg & (np.abs(n_ - np.clip(o_, lo_, hi_)) > ALLOW2)
        c2[k].update(channels_changed=int(chg.sum()), changed_channels_that_were_already_in_the_span=int(was_in.sum()), changed_channels_not_at_the_span_end=int(not_end.sum()),
                     px_with_such_a_channel=int((was_in | not_end).any(axis=1).sum()) if len(o_) else 0)
        if k == plain and (ex > 0).any():
            bad = np.nonzero(sel)[0][ex > 0]
            c2["places"] = places(ys_all[bad], xs_all[bad], 3)
            j = bad[np.argmax(ex[ex > 0])]
            c2["worst_pixel"] = dict(xy=[int(xs_all[j]), int(ys_all[j])], before=p_old[j].astype(int).tolist(), after=p_new[j].astype(int).tolist(), enlargement=[round(float(v), 1) for v in enl[plain][j]])
    # also: did the change move every pixel toward the span (never away)? how many moved further from the ground than before
    if sel.any():
        d_new = np.abs(p_new[sel] - GF).max(axis=1); d_old = np.abs(p_old[sel] - GF).max(axis=1)
        c2["px_further_from_ground_than_before"] = int((d_new > d_old).sum())
        c2["px_now_exact_ground"] = int((d_new == 0).sum())
    res["cond2"] = c2
    say("cond 2", "PASS" if c2[plain]["px_outside"] == 0 else "FAIL", "%s: %d changed pixels; not between ground and the plain enlargement (1 level allowed): L4 %d px (largest %.1f levels beyond), L3 %d (%.1f), BC %d (%.1f); verdict by %s" % (
        c2["where"], c2["px"], c2["L4"]["px_outside"], c2["L4"]["largest_outside_levels"], c2["L3"]["px_outside"], c2["L3"]["largest_outside_levels"], c2["BC"]["px_outside"], c2["BC"]["largest_outside_levels"], plain))
    if V3:
        zone = stretch_zone(B, Mb, Up8, named_used)[ys_all, xs_all][mb_at < 128]
        g = np.broadcast_to(GF, p_new[mb_at < 128].shape); u_ = Up8[ys_all, xs_all][mb_at < 128].astype(np.float32)
        lo_ = np.minimum(g, u_); hi_ = np.maximum(g, u_); o_ = p_old[mb_at < 128]; n_ = p_new[mb_at < 128]
        chg = o_ != n_; notc = (chg & ((o_ >= lo_) & (o_ <= hi_) | (n_ != np.clip(o_, lo_, hi_)))).any(axis=1)
        btw = between(n_, o_, u_) > 0
        c2["span_clamp_exact_8_bit"] = dict(ground_side_changed_px=int(len(o_)), in_stretch_zones=int(zone.sum()), not_a_pure_span_clamp_px=int(notc.sum()),
                                            not_a_pure_span_clamp_px_outside_stretch_zones=int((notc & ~zone).sum()), not_a_pure_span_clamp_px_in_stretch_zones=int((notc & zone).sum()),
                                            of_those_in_zones_not_between_old_and_plain=int((notc & zone & btw).sum()))
        q = c2["span_clamp_exact_8_bit"]
        say("cond 2", "PASS" if q["not_a_pure_span_clamp_px_outside_stretch_zones"] == 0 and q["of_those_in_zones_not_between_old_and_plain"] == 0 else "FAIL",
            "span clamp only, exact in 8 bits by %s (new = old limited to the span of ground and the plain enlargement, channel by channel; a channel in the span untouched): of %d ground-side pixels changed, %d are not that; outside the stretches of (b'): %d (must be 0); inside the stretches (the band works on both sides there): %d, of them not between the old value and the plain enlargement: %d" % (
                plain, q["ground_side_changed_px"], q["not_a_pure_span_clamp_px"], q["not_a_pure_span_clamp_px_outside_stretch_zones"], q["not_a_pure_span_clamp_px_in_stretch_zones"], q["of_those_in_zones_not_between_old_and_plain"]))
    elif V2:
        q = c2[plain]
        say("cond 2", "PASS" if q["px_with_such_a_channel"] == 0 else "FAIL", "span clamp only (by %s, 1 level allowed): of %d changed channels, %d were already inside the span before, %d do not sit at the span's end now (pixels with such a channel: %d); by the other two: L4 %d, L3 %d, BC %d pixels" % (
            plain, q["channels_changed"], q["changed_channels_that_were_already_in_the_span"], q["changed_channels_not_at_the_span_end"], q["px_with_such_a_channel"],
            c2["L4"]["px_with_such_a_channel"], c2["L3"]["px_with_such_a_channel"], c2["BC"]["px_with_such_a_channel"]))
    sel = sel1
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
    if V4:
        held = HELD_BOXES.get(code, []); gboxes = GROUND_BOXES.get(code, [])
        band = np.zeros((HH, HW), bool); bandE = np.zeros((HH, HW), bool); hb = np.zeros((HH, HW), bool); gb = np.zeros((HH, HW), bool)
        far5 = farE = 0.0; nE = 0
        for bx in held:
            (x0, y0, x1, y1), w5, d5, wE, dE = held_band(Mb, bx)
            band[y0:y1, x0:x1] |= w5 > 0; bandE[y0:y1, x0:x1] |= wE > 0; hb[bx[1]:bx[3], bx[0]:bx[2]] = True
            c = ch[y0:y1, x0:x1] & hb[y0:y1, x0:x1]
            if c.any():
                far5 = max(far5, float(d5[c].max())); farE = max(farE, float(dE[c].max())); nE += int((dE[c] >= 3.5).sum())
        for bx in gboxes:
            gb[bx[1]:bx[3], bx[0]:bx[2]] = True
        outside_t = true_outside(Mb); slo = np.minimum(Up8, G8); shi = np.maximum(Up8, G8)
        lo_f, hi_f = local_range(Ap)
        osB = out_of_span(B, slo, shi); byB = beyond_range(B, lo_f, hi_f)
        selB = outside_t & (Mb <= 1) & gb & (osB > 10) & (byB > 10)
        isG = ch & selB & ~band & (A == np.clip(B, slo, shi)).all(axis=2)
        isH = ch & band
        other = ch & ~isH & ~isG
        wsd = Mb >= 128
        v4 = dict(held_boxes=held, ground_rule_boxes=gboxes, band_px=int(band.sum()), band_px_by_exact_distance=int(bandE.sum()),
                  changed_in_band=int(isH.sum()), changed_in_band_weapon_side=int((isH & wsd).sum()), changed_in_band_ground_side=int((isH & ~wsd).sum()),
                  band_px_not_changed=int((band & ~ch).sum()),
                  ground_rule_px=int(isG.sum()), ground_rule_px_by_mask={"mask 0": int((isG & (Mb == 0)).sum()), "mask 1": int((isG & (Mb == 1)).sum())},
                  ground_rule_selection_before_px=int(selB.sum()),
                  others=int(other.sum()), others_outside_the_boxes=int((other & ~hb & ~gb).sum()), others_in_held_box_outside_band=int((other & hb).sum()),
                  others_in_ground_box=int((other & gb).sum()), others_weapon_side=int((other & wsd).sum()),
                  farthest_changed_px_from_line_solves_measure=round(far5, 2), farthest_changed_px_from_line_exact=round(farE, 2), changed_px_at_3_5_or_more_exact=nE,
                  largest_change_in_band=int(np.abs(A.astype(np.int16) - B.astype(np.int16)).max(axis=2)[isH].max()) if isH.any() else 0)
        if other.any():
            yy, xx = np.nonzero(other); v4["others_places"] = places(yy, xx, 3)
        say("H1", "PASS" if v4["others"] == 0 and v4["ground_rule_px"] == 0 else "FAIL", "(the tip box is named, not mended: any change in it fails) %d changed: %d in the band of the held solve (w over 0, rebuilt by me: %d band px, %d of them not changed; weapon side %d, ground side %d; largest change %d levels), %d by the ground-side rule in the tip box (mask 0: %d, mask 1: %d; the rule's selection before: %d px); others %d (must be 0): outside the boxes %d, in the held box outside the band %d, in the tip box not the rule's %d; farthest changed pixel from the half-cover line %.2f px by the solve's own measure of distance, %.2f measured exactly; changed pixels at 3.5 px or more measured exactly: %d" % (
            n_ch, v4["changed_in_band"], v4["band_px"], v4["band_px_not_changed"], v4["changed_in_band_weapon_side"], v4["changed_in_band_ground_side"], v4["largest_change_in_band"], v4["ground_rule_px"],
            v4["ground_rule_px_by_mask"]["mask 0"], v4["ground_rule_px_by_mask"]["mask 1"], v4["ground_rule_selection_before_px"], v4["others"], v4["others_outside_the_boxes"],
            v4["others_in_held_box_outside_band"], v4["others_in_ground_box"], v4["farthest_changed_px_from_line_solves_measure"], v4["farthest_changed_px_from_line_exact"], v4["changed_px_at_3_5_or_more_exact"]))
        say("cond 1", "PASS" if v4["others_weapon_side"] == 0 else "FAIL", "inside the boxes: changed pixels on the weapon side that are not in the band of the held solve: %d (must be 0); in the band the weapon side changes by design (%d px)" % (
            v4["others_weapon_side"], v4["changed_in_band_weapon_side"]))
        gsel = isG[ys_all, xs_all]; hg = (isH & ~wsd)[ys_all, xs_all]
        c2v = {}
        for k in ("L4", "L3", "BC"):
            ex = between(p_new[gsel], np.broadcast_to(GF, p_new[gsel].shape), enl[k][gsel]); exh = between(p_new[hg], np.broadcast_to(GF, p_new[hg].shape), enl[k][hg])
            c2v[k] = dict(ground_rule_px_not_between=int((ex > 0).sum()), largest=round(float(ex.max() + ALLOW2), 1) if (ex > 0).any() else 0.0,
                          band_ground_side_px_not_between=int((exh > 0).sum()), band_largest=round(float(exh.max() + ALLOW2), 1) if (exh > 0).any() else 0.0)
        v4["cond2"] = c2v
        say("cond 2", "PASS" if c2v[plain]["ground_rule_px_not_between"] == 0 else "FAIL", "the ground-side rule's %d pixels: not between ground and the plain enlargement (1 level allowed): L4 %d, L3 %d, BC %d; verdict by %s. For the record, not a condition of the held solve: of the band's %d changed ground-side pixels, not between ground and the plain enlargement: L4 %d (largest %.1f beyond), L3 %d, BC %d" % (
            v4["ground_rule_px"], c2v["L4"]["ground_rule_px_not_between"], c2v["L3"]["ground_rule_px_not_between"], c2v["BC"]["ground_rule_px_not_between"], plain, v4["changed_in_band_ground_side"],
            c2v["L4"]["band_ground_side_px_not_between"], c2v["L4"]["band_largest"], c2v["L3"]["band_ground_side_px_not_between"], c2v["BC"]["band_ground_side_px_not_between"]))
        md = int((Mb != Ma).sum()) + int((Cb != Ca).sum())
        say("cond 3", "PASS" if md == 0 and v4["others_weapon_side"] == 0 else "FAIL", "inside the boxes too: mask pixels that differ (both masks, whole picture): %d (must be 0); picture pixels at half cover or more that changed outside the band of the held solve: %d (must be 0)" % (md, v4["others_weapon_side"]))
        # H2: in the band nothing lies outside the approved picture's own local range
        kept_ground = (Mb == 0) & (B == G8).all(axis=2)
        byA = beyond_range(A, lo_f, hi_f)
        bnd = band & ~kept_ground
        h2 = dict(band_px=int(band.sum()), exact_ground_at_mask_0_in_band=int((band & kept_ground).sum()),
                  before=dict(outside_range=int((bnd & (byB > 0)).sum()), by_over_10=int((bnd & (byB > 10)).sum()), by_over_30=int((bnd & (byB > 30)).sum())),
                  after=dict(outside_range=int((bnd & (byA > 0)).sum()), by_over_10=int((bnd & (byA > 10)).sum()), by_over_30=int((bnd & (byA > 30)).sum()),
                             largest=int(byA[bnd].max()) if bnd.any() else 0))
        if h2["after"]["outside_range"]:
            yy, xx = np.nonzero(bnd & (byA > 0)); h2["places"] = places(yy, xx, 3)
        v4["H2"] = h2
        say("H2", "PASS" if h2["after"]["outside_range"] == 0 else "FAIL", "in the band (%d px, not counting %d that are exact ground at mask 0): pixels outside the approved picture's lowest and highest within one frame pixel, in any channel: before %d (by over 10: %d, over 30: %d) -> after %d (over 10: %d, over 30: %d; must be 0)" % (
            h2["band_px"], h2["exact_ground_at_mask_0_in_band"], h2["before"]["outside_range"], h2["before"]["by_over_10"], h2["before"]["by_over_30"],
            h2["after"]["outside_range"], h2["after"]["by_over_10"], h2["after"]["by_over_30"]))
        lost = int((kept_ground & (A != G8).any(axis=2)).sum())
        v4["H3"] = dict(exact_ground_at_mask_0_before_px=int(kept_ground.sum()), of_them_not_exact_ground_after=lost, mask_px_that_differ=md)
        say("H3", "PASS" if lost == 0 and md == 0 else "FAIL", "pixels that were exact ground at mask 0 before and are not exact ground after: %d (must be 0); masks byte for byte: %s (grey pits: see condition 8)" % (
            lost, "yes, both" if sha(mb_p) == sha(ma_p) and sha(cb_p) == sha(ca_p) else "NO"))
        res["v4"] = v4
        del osB, byB, byA

    if V2:
        # ---- (a) the ground side runs only on the true outside: ground regions (outline mask under 128) of more than 600 hi-res px
        gside = (Mb < 128).astype(np.uint8)
        gsel = mb_at < 128
        tr = dict(ground_side_changed_px=int(gsel.sum()), in_named_boxes=int((gsel & a_sel).sum()))
        for conn in (4, 8):
            n_, lab_, st_, _ = cv2.connectedComponentsWithStats(gside, connectivity=conn)
            sz = st_[lab_[ys_all[gsel], xs_all[gsel]], cv2.CC_STAT_AREA]
            tr["in_ground_regions_of_600_px_or_less_%d_connected" % conn] = int((sz <= 600).sum())
            tr["smallest_ground_region_touched_px_%d_connected" % conn] = int(sz.min()) if len(sz) else None
            if conn == 4 and (sz <= 600).any():
                tr["places"] = places(ys_all[gsel][sz <= 600], xs_all[gsel][sz <= 600], 3)
            del lab_
        tr["where_the_closed_mask_says_weapon"] = int((Cb[ys_all, xs_all][gsel] >= 128).sum())
        res["ground_true_outside"] = tr
        say("ground", "PASS" if tr["in_ground_regions_of_600_px_or_less_4_connected"] + tr["where_the_closed_mask_says_weapon"] == 0 else "FAIL",
            "true outside only: %d ground-side pixels changed (%d of them in the named boxes); in ground regions of 600 px or less: %d (regions joined by sides), %d (joined by corners too); smallest region touched %s px; where the closed mask says weapon: %d" % (
                tr["ground_side_changed_px"], tr["in_named_boxes"], tr["in_ground_regions_of_600_px_or_less_4_connected"], tr["in_ground_regions_of_600_px_or_less_8_connected"],
                tr["smallest_ground_region_touched_px_4_connected"], tr["where_the_closed_mask_says_weapon"]))
        # ---- (b) the weapon side, named boxes only: an outlier clamp against the plain enlargement
        wsel = mb_at >= 128
        dline = cv2.distanceTransform(1 - gside, cv2.DIST_L2, 5)[ys_all[wsel], xs_all[wsel]]      # centre to the centre of the nearest ground-side pixel
        wp = dict(weapon_side_changed_px=int(wsel.sum()), outside_named_boxes=int((wsel & ~a_sel).sum()), T=T,
                  farthest_inside_centre_to_nearest_ground_side_centre=round(float(dline.max()), 2) if wsel.any() else 0.0,
                  farthest_inside_from_the_line=round(float(dline.max()) - 0.5, 2) if wsel.any() else 0.0,
                  px_over_2_from_the_line=int((dline - 0.5 > 2.0).sum()), px_over_2_centre_to_centre=int((dline > 2.0).sum()),
                  largest_change_levels=int(np.abs(p_new[wsel] - p_old[wsel]).max()) if wsel.any() else 0)
        o_, n_ = p_old[wsel], p_new[wsel]
        dgo = np.abs(o_ - GF).max(axis=1); dgn = np.abs(n_ - GF).max(axis=1)
        for k in ("L4", "L3", "BC"):
            u_ = enl[k][wsel]
            far_new = np.abs(n_ - u_).max(axis=1); far_old = np.abs(o_ - u_).max(axis=1)
            btw = between(n_, o_, u_)
            chg = o_ != n_
            # per channel: a channel that changed was more than T from the plain enlargement and sits at T from it now
            d = dict(px_not_between_old_and_plain=int((btw > 0).sum()), largest_beyond=round(float(btw.max() + ALLOW2), 1) if (btw > 0).any() else 0.0,
                     largest_distance_from_plain_after=round(float(far_new.max()), 1) if len(far_new) else 0.0)
            if T is not None:
                d.update(px_ending_over_T_from_plain=int((far_new > T + ALLOW2).sum()),
                         changed_channels=int(chg.sum()), changed_channels_that_were_within_T=int((chg & (np.abs(o_ - u_) <= T - ALLOW2)).sum()),
                         changed_channels_not_at_T_from_plain=int((chg & (np.abs(np.abs(n_ - u_) - T) > ALLOW2)).sum()),
                         px_that_were_within_T_in_every_channel=int((far_old <= T - ALLOW2).sum()))
            # toward the ground: the pixel is nearer the ground than before; "plain lies that way": the plain enlargement is nearer the ground than the old value
            tow = dgn < dgo; du = np.abs(u_ - GF).max(axis=1)
            d.update(px_moved_toward_ground=int(tow.sum()), of_them_plain_does_not_lie_that_way=int((tow & (du >= dgo)).sum()))
            wp[k] = d
        res["weapon_side"] = wp
        q = wp[plain]
        wp["px_over_3_5_from_the_line"] = int((dline - 0.5 > 3.5).sum()); wp["px_over_3_5_centre_to_centre"] = int((dline > 3.5).sum())
        deep = 3.5 if V3 else 2.0; nd = wp["px_over_3_5_from_the_line"] if V3 else wp["px_over_2_from_the_line"]; ndc = wp["px_over_3_5_centre_to_centre"] if V3 else wp["px_over_2_centre_to_centre"]
        say("weapon 1", "PASS" if wp["outside_named_boxes"] == 0 and nd == 0 else "FAIL",
            "%d weapon-side pixels changed, %d outside the named boxes; farthest inside the half-cover line %.2f px (%.2f from its centre to the nearest ground-side centre); more than %.1f px inside: %d (centre to centre: %d); largest change %d levels" % (
                wp["weapon_side_changed_px"], wp["outside_named_boxes"], wp["farthest_inside_from_the_line"], wp["farthest_inside_centre_to_nearest_ground_side_centre"],
                deep, nd, ndc, wp["largest_change_levels"]))
        if T is not None and not V3:
            say("weapon 2", "PASS" if q["px_ending_over_T_from_plain"] == 0 and q["changed_channels_that_were_within_T"] == 0 else "FAIL",
                "T = %s, by %s (1 level allowed): pixels ending more than T from the plain enlargement: %d (largest distance after %.1f); changed channels that were within T before: %d of %d; changed channels not at T from the plain now: %d; by the other two, ending over T: L4 %d, L3 %d, BC %d" % (
                    T, plain, q["px_ending_over_T_from_plain"], q["largest_distance_from_plain_after"], q["changed_channels_that_were_within_T"], q["changed_channels"], q["changed_channels_not_at_T_from_plain"],
                    wp["L4"]["px_ending_over_T_from_plain"], wp["L3"]["px_ending_over_T_from_plain"], wp["BC"]["px_ending_over_T_from_plain"]))
        say("weapon 3", "PASS" if q["px_not_between_old_and_plain"] == 0 and q["of_them_plain_does_not_lie_that_way"] == 0 else "FAIL",
            "by %s: not between the old value and the plain enlargement (1 level allowed): %d px (largest %.1f beyond); moved toward the ground: %d, of them the plain enlargement does not lie that way: %d; by the other two, not between: L4 %d, L3 %d, BC %d" % (
                plain, q["px_not_between_old_and_plain"], q["largest_beyond"], q["px_moved_toward_ground"], q["of_them_plain_does_not_lie_that_way"],
                wp["L4"]["px_not_between_old_and_plain"], wp["L3"]["px_not_between_old_and_plain"], wp["BC"]["px_not_between_old_and_plain"]))
        if V3:
            st, lines = stretches(B, A, Mb, Up8, named_used, ch)
            res["stretches"] = st
            for l in lines:
                say(*l)
        del gside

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
    nb_u, pts_nb_u = count_noblend(U8_L4, Ma, lo_f, hi_f)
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
    if V4:
        _fbx = np.zeros(Ap.shape[:2], bool)
        for b in held:
            _fbx[max(0, b[1] * 3 // 5 - 1):b[3] * 3 // 5 + 2, max(0, b[0] * 3 // 5 - 1):b[2] * 3 // 5 + 2] = True
        _sel = lambda P: outside_t & (Mb <= 1) & gb & (out_of_span(P, slo, shi) > 10) & (beyond_range(P, lo_f, hi_f) > 10)
        own10 = sum(in_box(pts_nb_u, b) for b in gboxes)
        _S = B
        if isG.any() or isH.any():                           # the picture the ground-side rule started from: the picture after, with the rule's own pixels put back
            _S = A.copy(); _S[isG] = B[isG]
        h5, lines = left_check(_S, B, A, Mb, Ap, alpha, Up8, _fbx, _sel, pts_nb_a, pts_s4_a, own10, "mask 0 or 1 in the true outside, in the tip box, over 10 outside the span of ground and plain enlargement and over 10 beyond the approved picture's values within one frame pixel", region=gb)
        res["cond5_left"] = h5
        for l in lines:
            if gboxes or l[0] != "cond 5":
                say(*l)
    if V3:
        _out = true_outside(Mb); _slo = np.minimum(Up8, G8); _shi = np.maximum(Up8, G8)
        _fbx = cv2.dilate(to_frame(inbox, *Ap.shape[:2]).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        h5, lines = left_check(B, B, A, Mb, Ap, alpha, Up8, _fbx, lambda P: _out & (out_of_span(P, _slo, _shi) > 0), pts_nb_a, pts_s4_a, nb_u["over_10"], "true outside, outside the span of ground and plain enlargement")
        res["cond5_left"] = h5
        for l in lines:
            say(*l)
    del la, U8_L4
    # 6
    mB = json.load(open(bd + "measures_before.json")); mA = json.load(open(out_dir + "measures.json")) if has_measures else None
    def six(m):
        r, o = m["reduced_vs_approved"], m["outline"]
        return dict(mean=r["mean_worst"], p999=r["p999_worst"], largest=r["max_worst"], px_over_largest_limit=r["px_over_largest_limit"],
                    outline_overlap=o["iou"], farthest_outside_frame_px=o["farthest_outside_frame_px"], lock_pass=m["lock"]["pass"],
                    lock_flags={k: v for k, v in m["lock"].items() if k.endswith("_ok")})
    fB, fA = six(mB), six(mA if has_measures else mB)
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
    if not has_measures:
        say("cond 6", "UNKNOWN", ("measures.json in %s is byte for byte the file from before the mend (not written again yet)" if stale else "no measures.json in %s") % out_dir + ": the file's numbers after cannot be read; the next lines are my own measure only")
    else:
      flags_lost = [k for k, v in fB["lock_flags"].items() if v and not fA["lock_flags"].get(k, False)] + [k for k in ("farthest_outside_frame_px", "outline_overlap") if k in worse]
      res["cond6"]["lock_flags_lost_in_file"] = flags_lost
      say("cond 6", ("PASS" if not flags_lost else "FAIL") if V3 or V4 else ("PASS" if not worse else "FAIL"), ("the lock's verdicts in the file: %s; " % ("none lost" if not flags_lost else "LOST: " + ", ".join(flags_lost)) if V3 or V4 else "") + "measures.json before -> after: mean %.4f -> %.4f, 99.9th %.3f -> %.3f, largest %.2f -> %.2f, px over the limit of 12: %d -> %d, outline overlap %.6f -> %.6f, farthest outside %.3f -> %.3f%s" % (
        fB["mean"], fA["mean"], fB["p999"], fA["p999"], fB["largest"], fA["largest"], fB["px_over_largest_limit"], fA["px_over_largest_limit"], fB["outline_overlap"], fA["outline_overlap"],
        fB["farthest_outside_frame_px"], fA["farthest_outside_frame_px"], ("; WORSE: " + ", ".join(worse)) if worse else "; nothing worse"))
    mw = [k for k, kb in (("mean", "mean_worst"), ("99.9th", "p999_worst"), ("largest", "largest_worst"), ("px over 12", "px_over_largest_limit")) if mine_A[kb] > mine_B[kb] + 1e-9]
    res["cond6"]["worse_in_my_measure"] = mw
    lim_ok = (mine_A["mean_worst"] <= 0.30 or mine_B["mean_worst"] > 0.30) and (mine_A["p999_worst"] <= 2.5 or mine_B["p999_worst"] > 2.5)
    say("cond 6", ("PASS" if lim_ok else "FAIL") if V3 or V4 else ("PASS" if not mw else "FAIL"), "my own measure before -> after: mean %.4f -> %.4f, 99.9th %.3f -> %.3f, largest %.2f -> %.2f, px over 12: %d -> %d%s; limits (mean 0.30, 99.9th 2.5) kept after: %s" % (
        mine_B["mean_worst"], mine_A["mean_worst"], mine_B["p999_worst"], mine_A["p999_worst"], mine_B["largest_worst"], mine_A["largest_worst"], mine_B["px_over_largest_limit"], mine_A["px_over_largest_limit"],
        ("; WORSE: " + ", ".join(mw)) if mw else "; nothing worse", "yes" if mine_A["mean_worst"] <= 0.30 and mine_A["p999_worst"] <= 2.5 else "NO"))
    say("cond 6", ("PASS" if all(agree.values()) else "FAIL") if has_measures else "UNKNOWN", ("" if has_measures else "(no file after: compared with the file BEFORE) ") + "my own measure of the picture after (reduced by area averaging, over the weapon's %d frame px): mean %.4f in double precision (%.4f summed in single precision as the file does), 99.9th %.3f, largest %.2f, px over 12: %d, overlap %.6f; %s (my measure before: mean %.4f, 99.9th %.3f, largest %.2f, px over 12: %d)" % (
        mine_A["weapon_px"], mine_A["mean_worst"], mine_A["mean_worst_single_precision"], mine_A["p999_worst"], mine_A["largest_worst"], mine_A["px_over_largest_limit"], mine_A["outline_overlap"],
        "agrees with the file" if all(agree.values()) else "DOES NOT AGREE with the file in: " + ", ".join(k for k, v in agree.items() if not v),
        mine_B["mean_worst"], mine_B["p999_worst"], mine_B["largest_worst"], mine_B["px_over_largest_limit"]))
    if (V2 or V4) and named_used:
        fbx = np.zeros(alpha.shape, bool)
        for b in named_used:                                          # the frame pixels a box touches, one more on every side
            fbx[max(0, b[1] * 3 // 5 - 1):b[3] * 3 // 5 + 2, max(0, b[0] * 3 // 5 - 1):b[2] * 3 // 5 + 2] = True   # the same frame pixels as the maker's ab.py takes, so that the numbers can be laid side by side
        regs = {"whole weapon": wpn, "outside the named boxes": wpn & ~fbx, "inside the named boxes": wpn & fbx}
        la_, lb_ = lock_regions(A, Ap, regs), (lock_regions(B, Ap, regs) if n_ch else None)
        lb_ = lb_ or la_
        res["lock_by_region"] = dict(before=lb_, after=la_)
        for nm in regs:
            x, y = lb_[nm], la_[nm]
            w_ = [k for k in ("mean", "p999", "largest", "px_over_largest_limit") if y[k] > x[k]]
            lim = nm == "whole weapon"                           # the limit of 2.5 is for the whole weapon; a part is only compared with itself before
            if V4 and nm == "outside the named boxes":
                v_ = "PASS" if all(x[k] == y[k] for k in ("mean", "p999", "largest", "px_over_largest_limit")) else "FAIL"      # number for number what it was
            elif V3 or V4:
                if nm == "whole weapon":
                    v_ = "PASS" if (y["p999"] <= 2.5 or x["p999"] > 2.5) and (y["mean"] <= 0.30 or x["mean"] > 0.30) else "FAIL"
                elif nm == "outside the named boxes":
                    v_ = "PASS" if y["largest"] <= max(LIMIT_LARGEST, x["largest"]) + 0.01 and y["px_over_largest_limit"] <= x["px_over_largest_limit"] else "FAIL"
                else:
                    v_ = "PASS" if not w_ else "NOTE"
            else:
                v_ = "PASS" if not w_ and (y["p999"] <= 2.5 or not lim) else "FAIL"
            say("lock", v_, ("my measure, %s (%d frame px), before -> after: mean %.4f -> %.4f, 99.9th %.3f -> %.3f" + (" (limit 2.5)" if lim else "") + ", largest %.2f -> %.2f, px over 12: %d -> %d%s") % (
                nm, y["frame_px"], x["mean"], y["mean"], x["p999"], y["p999"], x["largest"], y["largest"], x["px_over_largest_limit"], y["px_over_largest_limit"], ("; ROSE: " + ", ".join(w_)) if w_ else "; nothing rose"))
        if V4 and code in LEAD_TRY:
            t = LEAD_TRY[code]; y = la_["whole weapon"]; sp = mine_A["mean_worst_single_precision"]
            ag = dict(changed_px=v4["changed_in_band"] == t["changed_px"], mean=abs(sp - t["mean"]) <= 0.00011, p999=abs(y["p999"] - t["p999"]) <= 0.0051, largest=abs(y["largest"] - t["largest"]) <= 0.051, px_over_12=y["px_over_largest_limit"] == t["px_over_12"])
            res["lead_try"] = dict(stated=t, mine=dict(changed_in_band=v4["changed_in_band"], mean_single_precision=sp, p999=y["p999"], largest=y["largest"], px_over_12=y["px_over_largest_limit"]), agrees=ag)
            say("H4", "PASS" if all(ag.values()) else "NOTE", "against the lead's own try of the held solve (STATED by the lead): changed in the band %d (lead %d); whole weapon mean %.4f as the file sums it (lead %.4f), 99.9th %.3f (lead %.2f), largest %.2f (lead %.1f), px over 12: %d (lead %d); %s" % (
                v4["changed_in_band"], t["changed_px"], sp, t["mean"], y["p999"], t["p999"], y["largest"], t["largest"], y["px_over_largest_limit"], t["px_over_12"],
                "agrees" if all(ag.values()) else "differs in: " + ", ".join(k for k, v in ag.items() if not v)))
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
                            pit_px_before=int(pitB.sum()), pit_px_after=int(pitA.sum()), pit_px_new=int((pitA & ~pitB).sum()), pit_px_gone=int((pitB & ~pitA).sum()),
                            pit_px_new_where_the_plain_enlargement_is_12_or_more_off_the_ground=int((pitA & ~pitB & (dUp >= 12)).sum()),
                            pit_px_new_where_the_closed_mask_says_weapon=int((pitA & ~pitB & (Cb >= 128)).sum()))
    gp = res["grey_pits"]
    yy, xx = np.nonzero(pitA & ~pitB); gp["new_pit_places"] = places(yy, xx, 3)
    npit = pitA & ~pitB
    gp.update(pit_px_new_on_the_weapon_side=int((npit & (Mb >= 128)).sum()), pit_px_new_that_were_over_40_off_the_ground_before=int((npit & (dB > 40)).sum()),
              pit_px_new_on_the_weapon_side_that_were_over_40_off_before=int((npit & (Mb >= 128) & (dB > 40)).sum()),
              new_pits_at=[[int(x), int(y)] for y, x in zip(*np.nonzero(npit))][:200])
    say("cond 8", ("PASS" if gp["pit_px_after"] <= gp["pit_px_before"] else "FAIL") if V4 else ("PASS" if gp["pit_px_after"] <= gp["pit_px_before"] and gp["pit_px_new_where_the_plain_enlargement_is_12_or_more_off_the_ground"] == 0 else "FAIL"),
        ("the count does not rise; for the record: new ones on the weapon side %d, new ones that were over 40 off the ground before %d (on the weapon side %d). " % (
            gp["pit_px_new_on_the_weapon_side"], gp["pit_px_new_that_were_over_40_off_the_ground_before"], gp["pit_px_new_on_the_weapon_side_that_were_over_40_off_before"]) if V4 and gp["pit_px_after"] <= gp["pit_px_before"] else "") +
        "grey pits (a pixel under 12 levels off the ground whose 8 neighbours average over 40 off), whole picture: %d -> %d (new %d, gone %d); new ones where the plain enlargement is itself 12 or more off the ground: %d; new ones where the closed mask says weapon: %d" % (
            gp["pit_px_before"], gp["pit_px_after"], gp["pit_px_new"], gp["pit_px_gone"], gp["pit_px_new_where_the_plain_enlargement_is_12_or_more_off_the_ground"], gp["pit_px_new_where_the_closed_mask_says_weapon"]))
    say("grey pits", "PASS" if gp["dent_px"] == 0 and gp["of_them_pulled_toward_ground_by_over_10"] == 0 else "NOTE", "more on the same: changed pixels in pinholes of the outline mask (under 128 where the closed mask says weapon): %d, of them pulled toward the ground by over 10 levels: %d (exact ground now: %d); dents (pulled over 10 toward the ground among neighbours that stay far off it): %d px in %d groups; grey pits in the whole picture %d -> %d (new %d, gone %d)" % (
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
    ap.add_argument("--after", default=None, help="a folder with <CODE>/ holding the three files to check, instead of mw/hires/<CODE>/out/ (for tries that are not in out/ yet)")
    ap.add_argument("--boxes", default="named", choices=["named", "none"])
    ap.add_argument("--scheme", default="v1", choices=["v1", "v2", "v3", "v4"], help="v4 = the order that stands (held solve in SW127's and BD77's big box, narrow ground-side rule with the put-back in SW127's tip box, everything else byte for byte); v2 = the lead's order of 2:42 AM (span clamp on the true outside, T clamp on the weapon side in the named boxes); v3 = the order of 2:50 AM (the span clamp held to the lock; the band of the plain enlargement along the stretches of broken edge in the named boxes)")
    ap.add_argument("--T", type=float, default=None, help="scheme v2: the weapon-side limit against the plain enlargement, levels")
    ap.add_argument("--plain", default="L4", choices=["L4", "L3", "BC"], help="the plain enlargement used for the verdicts; the other two are given beside it")
    a = ap.parse_args()
    bdir = a.before if a.before.endswith("/") else a.before + "/"
    os.makedirs(HERE + "results", exist_ok=True)
    jp = HERE + "results/%s.json" % a.tag
    allr = json.load(open(jp)) if os.path.exists(jp) else {}
    for code in a.codes:
        r = check(code, bdir, a.boxes, a.scheme, a.T, a.plain, (a.after if a.after.endswith("/") else a.after + "/") if a.after else None)
        allr[code] = r
        print("\n".join(r["verdicts"]), flush=True)
        json.dump(allr, open(jp, "w"), indent=1)
        open(HERE + "results/%s.txt" % a.tag, "w").write("\n".join(l for c in allr for l in allr[c]["verdicts"]) + "\n")
