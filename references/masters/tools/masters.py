#!/usr/bin/env python3
"""Recipe for the Pack 2 final pictures (Stage 1). See ../PLAN.md.

  masters.py base CODE        cut the close-up from its ground, set it on flat grey, scale to the frame
  masters.py sections CODE    cut the base into overlapping sections and write the prompt
  masters.py join CODE        lay the rendered sections back on the base and join them
  masters.py sheet CODE       reduced JPG, side-by-side with the close-up, checks

Working files live outside the repo in $MASTERS_WORK/<CODE>/ (default /home/user/workspace/mw).
The picture model is called between `sections` and `join`; this script never calls it.
"""
import glob
import hashlib
import json
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
WORK = os.environ.get("MASTERS_WORK", "/home/user/workspace/mw")
CLEAN = os.path.join(REPO, "references", "drafts", "round-5", "clean")
CFG = json.load(open(os.path.join(HERE, "weapons.json")))
T = np.array(CFG["ground"], np.float32)
sys.path.insert(0, HERE)
import matte  # noqa: E402

# a section fails, and is rendered again, when it is not the same picture any more
DRIFT_MAX = 6.5       # mean colour distance to the base inside the weapon (a true section measures about 4)
CHANGED_MAX = 0.003   # share of the weapon in view whose colour moved far from the base
FIT_MIN = 0.975       # correlation with the base after the fit (a true section measures 0.985 to 0.999)
PROMPT = (
    "Image 1 is a close crop from a 3D render of one fantasy weapon on a plain grey background. Render image 1 again at "
    "higher resolution and fidelity: the exact same picture, with the same framing edge to edge, made pin-sharp. Keep "
    "every shape, part, position, material, colour and brightness exactly as in image 1: dark parts stay dark, steel "
    "stays steel, brass stays brass, wood keeps its colour, and plain surfaces stay plain. Do not add ornaments, "
    "engraving, patterns, gems or parts that are not in image 1, and do not remove or move any. Only resolve what is "
    "already there more finely: crisp edges and bevels, clean engraved lines, fine true-to-material surface grain, "
    "accurate reflections, as a finished 3D game model in a high-end real-time engine render; not a drawing, no ink "
    "outlines. Effects are switched off: no sparkles, flares, smoke, mist, light rays or loose particles; glow comes "
    "only from the parts that already glow, and those parts keep exactly the colour and brightness they have in image 1. "
    "{extra}Background: the plain, flat, even mid-grey of image 1, unchanged, no "
    "gradient, no floor, no shadow. No text, letters, numbers, logos or watermarks. No characters, hands, stands or props."
)


def wdir(code):
    d = os.path.join(WORK, code)
    os.makedirs(d, exist_ok=True)
    return d


def closeup_path(code):
    hits = sorted(glob.glob(os.path.join(CLEAN, code + " - *")))
    if not hits:
        raise SystemExit("no close-up for " + code)
    return hits[0]


def source_path(code):
    """The close-up, or a prepared source (source.png in the work folder) when the close-up needed one."""
    p = os.path.join(wdir(code), "source.png")
    return p if os.path.exists(p) else closeup_path(code)


def imread(p):
    im = cv2.imread(p, cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit("cannot read " + p)
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


def imwrite(p, rgb, q=None):
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR) if rgb.ndim == 3 else rgb
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    ok = cv2.imwrite(p, bgr, [cv2.IMWRITE_JPEG_QUALITY, q] if q else [cv2.IMWRITE_PNG_COMPRESSION, 6])
    if not ok:
        raise IOError("could not write " + p)


def bbox_of(alpha, thr=0.5, min_area=40):
    m = (alpha > thr).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    keep = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= min_area]
    x0 = min(st[i, cv2.CC_STAT_LEFT] for i in keep); y0 = min(st[i, cv2.CC_STAT_TOP] for i in keep)
    x1 = max(st[i, cv2.CC_STAT_LEFT] + st[i, cv2.CC_STAT_WIDTH] for i in keep)
    y1 = max(st[i, cv2.CC_STAT_TOP] + st[i, cv2.CC_STAT_HEIGHT] for i in keep)
    return int(x0), int(y0), int(x1), int(y1)


# ----------------------------------------------------------------------------- base
def cmd_base(code):
    w = CFG["weapons"][code]
    d = wdir(code)
    src = source_path(code)
    rgb = imread(src)
    cut = dict(w.get("cut") or {})
    out, alpha, info = matte.cut_out(rgb, **cut)
    x0, y0, x1, y1 = bbox_of(alpha)
    FW, FH = w["frame"]
    fill = w.get("fill", CFG["fill"])
    if w.get("place"):
        # the weapon keeps the place it had when its cut-out is mended later, so the sections that did not change stay good
        M = np.array(w["place"], np.float32); s = float(M[0, 0])
    else:
        s = min(fill * FH / (y1 - y0), fill * FW / (x1 - x0))
        # affine: scale about the bbox centre, to the frame centre
        cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        M = np.array([[s, 0, FW / 2.0 - s * cx], [0, s, FH / 2.0 - s * cy]], np.float32)
    base = cv2.warpAffine(out, M, (FW, FH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT,
                          borderValue=[float(v) for v in T])
    a = cv2.warpAffine(alpha, M, (FW, FH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    base = base.astype(np.float32)
    base[a < 0.02] = T
    base = np.clip(base + 0.5, 0, 255).astype(np.uint8)
    imwrite(os.path.join(d, "base.png"), base)
    imwrite(os.path.join(d, "base_alpha.png"), np.clip(a * 255 + 0.5, 0, 255).astype(np.uint8))
    bx0, by0, bx1, by1 = bbox_of(a)
    meta = dict(code=code, source=os.path.relpath(src, REPO) if src.startswith(REPO) else src, scale=float(s),
                M=M.tolist(), bbox_src=[x0, y0, x1, y1], bbox=[bx0, by0, bx1, by1], frame=[FW, FH], matte=info)
    json.dump(meta, open(os.path.join(d, "base.json"), "w"), indent=1)
    print(f"{code}: base {FW}x{FH}, scale {s:.3f}, weapon {bx1-bx0}x{by1-by0} px "
          f"({(by1-by0)/FH*100:.0f}% of height, {(bx1-bx0)/FW*100:.0f}% of width)")


# ----------------------------------------------------------------------------- sections
def plan_tiles(w, balpha, bbox, margin=60, ov_min=160):
    """Closer sections: rows down the weapon, one or two sections to a row.

    Tall frames use 4:3 sections (1440x1080 px of the frame, rendered at 2400x1792, so 1.67 times closer than
    the final picture). The wide frame (the hand cannon) is handled turned on its side: 3:4 sections along the gun.
    """
    FW, FH = w["frame"]
    tall = FH >= FW
    if w.get("tiles"):
        return [dict(row=t[0], col=t[1], x=t[2], y=t[3], w=t[4], h=t[5], **({"over": True} if len(t) > 6 and t[6] else {}))
                for t in w["tiles"]]
    A = balpha if tall else balpha.T
    W_, H_ = (FW, FH) if tall else (FH, FW)
    x0, y0, x1, y1 = bbox if tall else (bbox[1], bbox[0], bbox[3], bbox[2])
    tw, th = w.get("tile", [1440, 1080])
    tw = min(tw, W_)
    a, b = max(0, y0 - margin), min(H_, y1 + margin)
    n = max(1, math.ceil((b - a - ov_min) / (th - ov_min)))
    ys = [int(round(min(max(0, (a + b) / 2 - th / 2), H_ - th)))] if n == 1 else \
         [int(round(a + i * (b - th - a) / (n - 1))) for i in range(n)]
    tiles = []
    for r, y in enumerate(ys):
        cols = np.flatnonzero((A[y:y + th] > 0.3).any(axis=0))
        if len(cols) == 0:
            continue
        e0, e1 = int(cols.min()), int(cols.max()) + 1
        clamp = lambda v: int(min(max(0, round(v)), W_ - tw))
        if e1 - e0 + 40 <= tw:                       # the row fits one section, with a little air each side
            xs = [clamp((e0 + e1) / 2 - tw / 2)]
        else:
            xs = [clamp(e0 - margin), clamp(e1 + margin - tw)]
        for c, x in enumerate(xs):
            tiles.append(dict(row=r, col=c, x=x, y=y, w=tw, h=th))
    if not tall:
        tiles = [dict(row=t["row"], col=t["col"], x=t["y"], y=t["x"], w=t["h"], h=t["w"]) for t in tiles]
    return tiles


def build_prompt(code):
    """One wording for every section of every weapon. `extra` holds a weapon's own line, if it needs one."""
    extra = CFG["weapons"][code].get("extra", "")
    if extra and not extra.endswith(" "):
        extra += " "
    return PROMPT.format(extra=extra)


def cmd_sections(code):
    w = CFG["weapons"][code]
    d = wdir(code)
    meta = json.load(open(os.path.join(d, "base.json")))
    base = imread(os.path.join(d, "base.png"))
    balpha = cv2.imread(os.path.join(d, "base_alpha.png"), cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255.0
    tiles = plan_tiles(w, balpha, meta["bbox"])
    os.makedirs(os.path.join(d, "sections"), exist_ok=True)
    prompt = build_prompt(code)
    for i, t in enumerate(tiles):
        crop = base[t["y"]:t["y"] + t["h"], t["x"]:t["x"] + t["w"]]
        t["n"] = i + 1
        t["file"] = os.path.join(d, "sections", f"{code}_s{i+1}_in.png")
        t["aspect"] = "4:3" if t["w"] > t["h"] else "3:4"
        imwrite(t["file"], crop)
    json.dump(dict(code=code, model="nano_banana_pro", prompt=prompt, tiles=tiles),
              open(os.path.join(d, "sections.json"), "w"), indent=1)
    print(f"{code}: {len(tiles)} sections " + ", ".join(f"r{t['row']+1}c{t['col']+1}({t['x']},{t['y']})" for t in tiles))


# ----------------------------------------------------------------------------- join
def _gray(x):
    return cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)


def align_tile(tile, ref):
    """Bring a rendered section into register with the base section by one affine fit.

    The model returns 2400x1792, which is not quite the section's shape, and may shift the picture by a few pixels.
    No per-pixel warp is used: a dense warp misreads repeating parts (chimes, strings) and bends detail.
    """
    h, w = ref.shape[:2]
    warp = np.eye(2, 3, dtype=np.float32)
    cc = -1.0
    for s in (0.25, 0.5):
        rs = cv2.resize(_gray(ref), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        ts = cv2.resize(_gray(tile), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        ws = warp.copy(); ws[:, 2] *= s
        try:
            crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-7)
            cc, ws = cv2.findTransformECC(rs, ts, ws, cv2.MOTION_AFFINE, crit, None, 5)
            warp = ws.copy(); warp[:, 2] /= s
        except cv2.error:
            pass
    out = cv2.warpAffine(tile, warp, (w, h), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_REPLICATE)
    return out, dict(ecc=float(cc), affine=[[round(float(v), 5) for v in r] for r in warp])


def seam_path(cost):
    """Cheapest left-to-right path through cost (rows x cols); returns the row for each column."""
    R, C = cost.shape
    acc = np.empty((R, C), np.float64); acc[:, 0] = cost[:, 0]
    back = np.zeros((R, C), np.int8)
    idx = np.arange(R)
    for x in range(1, C):
        prev = acc[:, x - 1]
        st = np.stack([np.concatenate([[np.inf], prev[:-1]]), prev, np.concatenate([prev[1:], [np.inf]])])
        k = st.argmin(axis=0)
        acc[:, x] = cost[:, x] + st[k, idx]
        back[:, x] = k - 1
    path = np.empty(C, np.int32)
    r = int(acc[:, -1].argmin())
    for x in range(C - 1, -1, -1):
        path[x] = r
        r = min(max(r + int(back[r, x]), 0), R - 1)
    return path


def _cut_mask(A, B, along_rows, feather):
    """Mask (1 = take B) for laying B over A where both show the same overlap; the cut follows the cheapest path."""
    cost = cv2.GaussianBlur(np.abs(A - B).sum(axis=2), (0, 0), 2.0) + 0.05
    if along_rows:                                   # overlap is a horizontal band; path runs left to right
        edge = max(8, int(0.15 * cost.shape[0]))
        cost[:edge] += 1e4; cost[-edge:] += 1e4
        path = seam_path(cost)
        m = (np.arange(cost.shape[0])[:, None] >= path[None, :]).astype(np.float32)
    else:                                            # overlap is a vertical band; path runs top to bottom
        edge = max(8, int(0.15 * cost.shape[1]))
        cost[:, :edge] += 1e4; cost[:, -edge:] += 1e4
        path = seam_path(np.ascontiguousarray(cost.T))
        m = (np.arange(cost.shape[1])[None, :] >= path[:, None]).astype(np.float32)
    return m, path


def _soft_span(n, lo, hi, s_lo, s_hi):
    """Over n pixels: 1 from lo to hi, 0 outside, each end a soft step of its own width."""
    i = np.arange(n)
    a = cv2.GaussianBlur((i >= lo).astype(np.float32).reshape(-1, 1), (0, 0), s_lo).ravel()
    b = cv2.GaussianBlur((i < hi).astype(np.float32).reshape(-1, 1), (0, 0), s_hi).ravel()
    return np.clip(a + b - 1.0, 0.0, 1.0)


def cmd_join(code, sigma=28.0, feather=4.0):
    w = CFG["weapons"][code]
    d = wdir(code)
    FW, FH = w["frame"]
    tall = FH >= FW
    base = imread(os.path.join(d, "base.png")).astype(np.float32)
    balpha = cv2.imread(os.path.join(d, "base_alpha.png"), cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255.0
    sec = json.load(open(os.path.join(d, "sections.json")))
    tiles = sec["tiles"]
    if not tall:                                     # work turned on its side, turn back at the end
        base = np.ascontiguousarray(base.transpose(1, 0, 2)); balpha = np.ascontiguousarray(balpha.T)
    # `keep_crisp` (a weapon's own): {"k": 1.2, "boxes": [[x0, y0, x1, y1], ...], "not": [[x, y, radius], ...]} in
    # full-frame pixels; it and the weapon's `tone_sigma` work inside the boxes (everywhere if none) and not on the
    # round parts named in `not` (pearls whose speckle in the base is grain, not detail); the rest is joined plainly
    kc = w.get("keep_crisp") or {}
    kc_k = float(kc.get("k", 0)) if isinstance(kc, dict) else float(kc)
    kc_where = np.ones(base.shape[:2], np.float32)
    kc_part = bool(isinstance(kc, dict) and (kc.get("boxes") or kc.get("not")))
    if kc_part:
        if kc.get("boxes"):
            kc_where[:] = 0.0
            for bx in kc["boxes"]:
                bx = bx if tall else [bx[1], bx[0], bx[3], bx[2]]
                kc_where[int(bx[1]):int(bx[3]), int(bx[0]):int(bx[2])] = 1.0
        for cx, cy, r in kc.get("not", []):
            cv2.circle(kc_where, (int(round(cx)), int(round(cy))) if tall else (int(round(cy)), int(round(cx))), int(r), 0.0, -1)
        kc_where = cv2.GaussianBlur(kc_where, (0, 0), 4.0)
    # `tone_soft` (px): the weapon's `tone_sigma` fades out over this much at the boxes' borders, so that a border
    # which crosses a plain facet shows no step in tone; the round parts in `not` stay sharply out of it.
    # `edge` (px): neither `keep_crisp` nor the weapon's `tone_sigma` works this close to the weapon's outline, so the
    # close-up's dark drawn outline never comes back in pieces and the section keeps its own crisp rim line there
    kc_tone = kc_where
    if kc_part and kc.get("boxes") and kc.get("tone_soft"):
        kc_tone = np.zeros(base.shape[:2], np.float32)
        for bx in kc["boxes"]:
            bx = bx if tall else [bx[1], bx[0], bx[3], bx[2]]
            kc_tone[int(bx[1]):int(bx[3]), int(bx[0]):int(bx[2])] = 1.0
        kc_tone = cv2.GaussianBlur(kc_tone, (0, 0), float(kc["tone_soft"]))
        notm = np.zeros(base.shape[:2], np.float32)
        for cx, cy, r in kc.get("not", []):
            cv2.circle(notm, (int(round(cx)), int(round(cy))) if tall else (int(round(cy)), int(round(cx))), int(r), 1.0, -1)
        kc_tone = kc_tone * (1.0 - cv2.GaussianBlur(notm, (0, 0), 4.0))
    kc_crisp, kc_inner = kc_where, None
    if isinstance(kc, dict) and kc.get("edge"):
        e = int(kc["edge"])
        inner = cv2.erode((balpha > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * e + 1, 2 * e + 1)))
        inner = cv2.GaussianBlur(inner.astype(np.float32), (0, 0), 2.0)
        kc_crisp = kc_where * inner
        kc_tone = kc_tone * inner         # beside the outline the section is joined as the plain recipe joins it
        kc_inner = inner
    merged, report = {}, []
    for t in tiles:
        x, y, tw, th = (t["x"], t["y"], t["w"], t["h"]) if tall else (t["y"], t["x"], t["h"], t["w"])
        ref = base[y:y + th, x:x + tw]
        am = balpha[y:y + th, x:x + tw] > 0.3
        best = None
        for outp in ([t["out"]] if t.get("out") else takes_of(d, code, t["n"])):   # every take; the truest one is used
            tile = imread(outp).astype(np.float32)
            if not tall:
                tile = np.ascontiguousarray(tile.transpose(1, 0, 2))
            tile = cv2.resize(tile, (tw, th), interpolation=cv2.INTER_AREA)
            al, info = align_tile(tile, ref)
            # where a section changed the design, its colour over an area is far from the base
            dlow = np.linalg.norm(cv2.GaussianBlur(al, (0, 0), 6) - cv2.GaussianBlur(ref, (0, 0), 6), axis=2)
            agree = w.get("agree", 60.0)
            if kc_part:                                  # the weapon's own `agree` holds where `keep_crisp` works
                agree = np.where(kc_where[y:y + th, x:x + tw] > 0.5, agree, 60.0)
            bad = (dlow > agree).astype(np.uint8)
            bad = cv2.morphologyEx(bad, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
            drift = float(dlow[am].mean()) if am.any() else 0.0
            changed = float((bad.astype(bool) & am).sum() / max(1, am.sum()))
            score = drift + 100.0 * changed + (20.0 if info["ecc"] < 0.97 else 0.0)
            if best is None or score < best[0]:
                best = (score, outp, al, info, dlow, bad, drift, changed)
        score, outp, al, info, dlow, bad, drift, changed = best
        # a weapon made mostly of glowing crystal comes back a shade off in tone everywhere; the join sets that back,
        # so such a weapon may carry its own, wider limit for tone alone (`drift_max`); changed parts and fit stay as they are
        info["fails"] = bool(drift > w.get("drift_max", DRIFT_MAX) or changed > CHANGED_MAX or info["ecc"] < FIT_MIN)
        badf = cv2.GaussianBlur(cv2.dilate(bad, np.ones((21, 21), np.uint8)).astype(np.float32), (0, 0), 8)
        if kc_inner is not None and "agree" in w:
            # beside the outline the plain limit holds (60), not the weapon's own `agree`: where the plain recipe
            # keeps the base's rim line, it stays
            bad0 = cv2.morphologyEx((dlow > 60.0).astype(np.uint8), cv2.MORPH_OPEN,
                                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
            badf0 = cv2.GaussianBlur(cv2.dilate(bad0, np.ones((21, 21), np.uint8)).astype(np.float32), (0, 0), 8)
            it = kc_inner[y:y + th, x:x + tw]
            badf = badf * it + badf0 * (1 - it)
        # the base's colour, the section's detail. `tone_sigma` (a weapon's own, smaller value) makes thin coloured
        # parts, such as a glowing inlaid line, keep the base's tone too
        m = al + cv2.GaussianBlur(ref - al, (0, 0), float(w.get("tone_sigma", sigma)))
        if kc_part:
            # outside the boxes and on the parts named in `not`, the tone stays as the plain recipe joins it
            wt = kc_tone[y:y + th, x:x + tw][..., None]
            m = m * wt + (al + cv2.GaussianBlur(ref - al, (0, 0), sigma)) * (1 - wt)
        if kc_k:
            # never less crisp than the base: where a section lost a fine line or a facet's edge that the base has
            # (the base's fine detail is `k` times the section's there), the base's own pixels stay
            hb = np.abs(ref - cv2.GaussianBlur(ref, (0, 0), 2.0)).sum(axis=2)
            hm = np.abs(m - cv2.GaussianBlur(m, (0, 0), 2.0)).sum(axis=2)
            eb, em = cv2.GaussianBlur(hb, (0, 0), 5.0), cv2.GaussianBlur(hm, (0, 0), 5.0)
            kc = np.clip((eb - kc_k * em - 1.0) / (0.25 * eb + 1.0), 0.0, 1.0)
            kc = cv2.GaussianBlur(kc, (0, 0), 3.0) * kc_crisp[y:y + th, x:x + tw]
            m = m * (1 - kc[..., None]) + ref * kc[..., None]
            info["kept_crisp_of_weapon"] = float(((kc > 0.5) & am).sum() / max(1, am.sum()))
        m = m * (1 - badf[..., None]) + ref * badf[..., None]
        info.update(section=t["n"], file=os.path.basename(outp), takes=len(takes_of(d, code, t["n"])),
                    changed_px=int(bad.sum()), changed_of_weapon=changed, colour_drift=drift)
        cv2.imwrite(os.path.join(d, "sections", f"{code}_s{t['n']}_changed.png"),
                    bad * 255 if tall else np.ascontiguousarray((bad * 255).T))
        merged[t["n"]] = (m, x, y, tw, th)
        report.append(info)
        print(f"  section {t['n']}: {os.path.basename(outp)[len(code)+1:-4]} of {info['takes']} take(s), fit {info['ecc']:.3f}, "
              f"colour drift {drift:.1f}, changed {changed*100:.2f}% of the weapon in view"
              + ("   <-- FAILS: render this section again (3 takes at most)" if info["fails"] else ""))
    # rows: one or two sections side by side; then the rows are stacked. Every cut follows the cheapest path.
    rows = {}
    for t in tiles:
        if not t.get("over"):
            rows.setdefault(t["row"], []).append(t)
    out = base.copy()
    prev_bottom = None
    for r in sorted(rows):
        ts = sorted(rows[r], key=lambda t: t["col"])
        m0, x0, y0, tw, th = merged[ts[0]["n"]]
        strip = base[y0:y0 + th].copy()
        strip[:, x0:x0 + tw] = m0
        for t in ts[1:]:
            m1, x1, _, tw1, _ = merged[t["n"]]
            o0, o1 = x1, min(x0 + tw, x1 + tw1)
            mask = np.ones((th, tw1), np.float32)
            if o1 - o0 > 16:
                cm, _ = _cut_mask(strip[:, o0:o1], m1[:, :o1 - o0], False, feather)
                mask[:, :o1 - o0] = cm
            mask = cv2.GaussianBlur(mask, (0, 0), feather)
            mask[:, min(o1 - o0, tw1 - 1) + int(4 * feather):] = 1.0
            reg = strip[:, x1:x1 + tw1]
            reg[:] = reg * (1 - mask[..., None]) + m1 * mask[..., None]
            x0, tw = x1, tw1
        if prev_bottom is None or y0 >= prev_bottom:
            out[y0:y0 + th] = strip
        else:
            ov = prev_bottom - y0
            mask = np.ones((th, strip.shape[1]), np.float32)
            cm, _ = _cut_mask(out[y0:prev_bottom], strip[:ov], True, feather)
            mask[:ov] = cm
            mask = cv2.GaussianBlur(mask, (0, 0), feather)
            mask[ov + int(4 * feather):] = 1.0
            reg = out[y0:y0 + th]
            reg[:] = reg * (1 - mask[..., None]) + strip * mask[..., None]
        prev_bottom = y0 + th
    # a closer section for one small part (a gem, a collar) is set over the joined rows, with a soft border well
    # inside its frame; only if it stayed the same picture, else the rows' own rendering of the part stays
    for t in tiles:
        if not t.get("over"):
            continue
        info = [r for r in report if r["section"] == t["n"]][0]
        if info["fails"]:
            info["used"] = False
            print(f"  section {t['n']} (set over the rows) fails and is left out")
            continue
        m, x, y, tw, th = merged[t["n"]]
        inset = max(16, int(0.06 * min(tw, th)))
        lo, hi, soft = [inset, inset], [tw - inset, th - inset], [[inset / 3.0] * 2, [inset / 3.0] * 2]
        if t.get("use"):
            # `use` (full-frame x0, y0, x1, y1): a side that lies further in than the soft border is put there instead,
            # on a real edge of the part (a collar's lower edge), with a short step, so no border crosses a plain surface
            u = t["use"] if tall else [t["use"][1], t["use"][0], t["use"][3], t["use"][2]]
            e = float(t.get("use_soft", 2.0))
            for k, o in ((0, x), (1, y)):
                if u[k] - o > lo[k]:
                    lo[k], soft[k][0] = u[k] - o, e
                if u[k + 2] - o < hi[k]:
                    hi[k], soft[k][1] = u[k + 2] - o, e
        mask = np.outer(_soft_span(th, lo[1], hi[1], *soft[1]), _soft_span(tw, lo[0], hi[0], *soft[0])).astype(np.float32)
        reg = out[y:y + th, x:x + tw]
        reg[:] = reg * (1 - mask[..., None]) + m * mask[..., None]
        info["used"] = True
    # `keep_base` (a weapon's own): boxes (x0, y0, x1, y1) in full-frame pixels in which the close-up's own pixels
    # stay. For a part too narrow for the measure to see that the sections left it out: a stem's 10 px centre that
    # was given back to the cut-out after the sections had been rendered
    # An entry may also be an outline, a list of [x, y] points: for a strip along an edge where the cut-out has since
    # dropped a glow line that the sections had already drawn; there the base's edge and its clear ground hold
    for bx in w.get("keep_base", []):
        mk = np.zeros(base.shape[:2], np.float32)
        if isinstance(bx[0], (list, tuple)):
            pts = np.array(bx, np.float32)
            cv2.fillPoly(mk, [np.round(pts if tall else pts[:, ::-1]).astype(np.int32)], 1.0)
        else:
            bx = bx if tall else [bx[1], bx[0], bx[3], bx[2]]
            mk[int(bx[1]):int(bx[3]), int(bx[0]):int(bx[2])] = 1.0
        mk = cv2.GaussianBlur(mk, (0, 0), 1.5)[..., None]
        out = out * (1 - mk) + base * mk
    if not tall:
        out = np.ascontiguousarray(out.transpose(1, 0, 2)); balpha = np.ascontiguousarray(balpha.T)
        base = np.ascontiguousarray(base.transpose(1, 0, 2))
    joined = np.clip(out + 0.5, 0, 255).astype(np.uint8)
    imwrite(os.path.join(d, "joined_raw.png"), joined)
    # the ground goes back to the one flat grey; the weapon's own edge pixels are kept
    S = cv2.GaussianBlur(balpha, (0, 0), 2.0)
    # what is well inside the base's weapon stays: a pale part the colour of the ground (the grey underside of a white
    # petal) is not ground. Only the edge itself is cut again.
    inside = cv2.erode((balpha > 0.5).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    # a part whose own colour is the new ground's colour (a grey petal underside, a pearl in shade) cannot be told
    # from ground by colour at its edge either, so there the base's outline holds right up to the edge
    inside |= (balpha > 0.5) & (np.linalg.norm(base - T.astype(np.float32), axis=2) < w.get("ground_like", 35.0))
    fin, falpha, minfo = matte.cut_out(joined, sal=S, ground=T, verbose=False, keep_mask=inside,
                                       allow_holes=(w.get("cut") or {}).get("allow_holes", True))
    # the cut's edge band reads a ground-coloured part as half clear; where the base's outline holds, so does its alpha
    falpha = np.where(inside, np.maximum(falpha, balpha), falpha).astype(np.float32)
    # nothing may stay where the base had clear ground well outside the weapon (a haze the model put back)
    far = (S < 0.02) & (falpha > 0)
    fin[far] = T.astype(np.uint8); falpha[far] = 0.0
    fname = final_name(code)
    imwrite(os.path.join(d, fname), fin)
    imwrite(os.path.join(d, "final_alpha.png"), np.clip(falpha * 255 + 0.5, 0, 255).astype(np.uint8))
    fa, ba = falpha > 0.5, balpha > 0.5
    lap = lambda im, m: float(cv2.Laplacian(_gray(im), cv2.CV_32F)[m].var())
    mm = cv2.erode(ba.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    res = dict(code=code, file=fname, model=sec.get("model"), sections=report,
               outline_match=float((fa & ba).sum() / max(1, (fa | ba).sum())),
               sharpness_gain=lap(fin, mm) / max(1e-6, lap(base.astype(np.uint8), mm)),
               ground_exact=bool((fin[falpha == 0] == T.astype(np.uint8)).all()),
               ground_share=float((falpha == 0).mean()), bbox=list(bbox_of(falpha)),
               stray_px=int(far.sum()))
    json.dump(res, open(os.path.join(d, "join.json"), "w"), indent=1)
    print(f"{code}: joined -> {fname}\n  outline match {res['outline_match']*100:.1f}%, sharpness x{res['sharpness_gain']:.2f}, "
          f"ground exact: {res['ground_exact']}"
          + (f"\n  {res['stray_px']} pixels the sections put on clear ground were set back to grey; "
             "look at the check views there" if res['stray_px'] > 400 else ""))


def takes_of(d, code, n):
    """Rendered sections are saved as <CODE>_s<section>_t<take>.png."""
    import re
    hits = [p for p in glob.glob(os.path.join(d, "sections", f"{code}_s{n}_t*.png")) if re.search(r"_t\d+\.png$", p)]
    if not hits:
        raise SystemExit(f"no rendered section {n} for {code}")
    return sorted(hits)


def final_name(code, ext="png", size=None, what="final picture"):
    w = CFG["weapons"][code]
    size = size or f"{w['frame'][0]}x{w['frame'][1]}"
    return f"Fantasy RPG Weapon Pack 2 - {code} {w['name']} {what} - {size}.{ext}"


# ----------------------------------------------------------------------------- sheet
def _font(size):
    from PIL import ImageFont
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def cmd_sheet(code):
    """Reduced JPG, the close-up beside the final picture, half-size check views, checksum."""
    from PIL import Image, ImageDraw
    w = CFG["weapons"][code]
    d = wdir(code)
    FW, FH = w["frame"]
    fin = imread(os.path.join(d, final_name(code)))
    close = imread(closeup_path(code))
    # reduced JPG: 2,100 px on the long side
    k = 2100.0 / max(FW, FH)
    rw, rh = int(round(FW * k)), int(round(FH * k))
    red = cv2.resize(fin, (rw, rh), interpolation=cv2.INTER_AREA)
    rname = final_name(code, "jpg", f"{rw}x{rh}")
    imwrite(os.path.join(d, rname), red, q=92)
    # close-up left, final right, at most 2,100 px tall
    head, gap = 96, 28
    if FH >= FW:
        ph = 2100 - head
        a = cv2.resize(close, (int(round(close.shape[1] * ph / close.shape[0])), ph), interpolation=cv2.INTER_AREA)
        b = cv2.resize(fin, (int(round(FW * ph / FH)), ph), interpolation=cv2.INTER_AREA)
    else:
        pw = 1860
        a = cv2.resize(close, (pw, int(round(close.shape[0] * pw / close.shape[1]))), interpolation=cv2.INTER_AREA)
        b = cv2.resize(fin, (pw, int(round(FH * pw / FW))), interpolation=cv2.INTER_AREA)
        ph = max(a.shape[0], b.shape[0])
    W = a.shape[1] + gap + b.shape[1]
    canvas = np.full((head + ph, W, 3), 34, np.uint8)
    canvas[head:head + a.shape[0], :a.shape[1]] = a
    canvas[head:head + b.shape[0], a.shape[1] + gap:] = b
    im = Image.fromarray(canvas); dr = ImageDraw.Draw(im)
    dr.text((24, 14), f"{w['no']}  {code}  {w['name']}", font=_font(34), fill=(235, 235, 235))
    dr.text((24, 58), "Close-up (round 5), as picked", font=_font(24), fill=(170, 170, 170))
    dr.text((a.shape[1] + gap + 24, 58), f"Final picture, {FW}x{FH}", font=_font(24), fill=(170, 170, 170))
    sname = final_name(code, "jpg", f"{W}x{head + ph}", what="close-up and final picture")
    for old in glob.glob(os.path.join(d, final_name(code, "jpg", "*", what="close-up and final picture"))):
        os.remove(old)
    im.save(os.path.join(d, sname), quality=90)
    # half-size views for the check at full size (two or three per weapon)
    half = cv2.resize(fin, (FW // 2, FH // 2), interpolation=cv2.INTER_AREA)
    for old in glob.glob(os.path.join(d, "check_*.jpg")):
        os.remove(old)
    n = 3 if FH >= FW else 2
    for i in range(n):
        if FH >= FW:
            y0 = int(i * (half.shape[0] - 760) / (n - 1)); part = half[y0:y0 + 760]
        else:
            x0 = int(i * (half.shape[1] - 1040) / (n - 1)); part = half[:, x0:x0 + 1040]
        imwrite(os.path.join(d, f"check_{i+1}.jpg"), part, q=90)
    fp = os.path.join(d, final_name(code))
    sha = hashlib.sha256(open(fp, "rb").read()).hexdigest()
    info = dict(full=final_name(code), full_bytes=os.path.getsize(fp), sha256=sha, reduced=rname, side_by_side=sname)
    json.dump(info, open(os.path.join(d, "sheet.json"), "w"), indent=1)
    print(f"{code}: {rname}; {sname}; full PNG {os.path.getsize(fp)/1e6:.1f} MB, sha256 {sha[:16]}...; "
          f"check views check_1..{n}.jpg (half size)")


def cmd_crop(code, x, y, cw=1200, ch=900):
    """A piece of the final picture at full size, beside the same piece of the base: crop CODE x y [w h]."""
    d = wdir(code)
    x, y, cw, ch = int(x), int(y), int(cw), int(ch)
    fin = imread(os.path.join(d, final_name(code))); base = imread(os.path.join(d, "base.png"))
    out = np.hstack([base[y:y + ch, x:x + cw], fin[y:y + ch, x:x + cw]])
    p = os.path.join(d, f"crop_{x}_{y}.jpg")
    imwrite(p, out, q=92)
    print(p, "(left: base, the close-up enlarged; right: final)")


# ----------------------------------------------------------------------------- publish
def write_prompt_file(code):
    import datetime, zoneinfo
    w = CFG["weapons"][code]
    d = wdir(code)
    sec = json.load(open(os.path.join(d, "sections.json")))
    jn = json.load(open(os.path.join(d, "join.json")))
    meta = json.load(open(os.path.join(d, "base.json")))
    now = datetime.datetime.now(zoneinfo.ZoneInfo("America/Boise")).strftime("%B %-d, %Y, %-I:%M %p Mountain Time")
    L = [f"Fantasy RPG Weapon Pack 2 - {w['no']} {code} {w['name']} - prompt for the final picture", "",
         f"Written {now} by masters.py.", "",
         f"Picture model: {sec.get('model', 'nano_banana_pro')} (the model the close-ups were made with).",
         f"Source: {meta['source']}",
         f"Base: the source cut from its ground, set on flat grey RGB {CFG['ground']}, enlarged {meta['scale']:.3f} times "
         f"to fill {int(CFG['fill']*100)}% of the {w['frame'][0]}x{w['frame'][1]} frame. No picture model in this step.",
         _sections_line(sec["tiles"]), "",
         "Prompt, the same for every section (image 1 is the section cut from the base):", "", sec["prompt"], ""]
    plain = PROMPT.format(extra="")
    own = lambda pr: _own_sentence(pr, plain)
    if own(sec["prompt"]):
        L += [f"The weapon's own sentence in that prompt: \"{own(sec['prompt'])}\"", ""]
    seen = set()
    for e in sec.get("earlier_prompts", []):
        takes = [t for t in e["takes"] if t not in seen]; seen.update(e["takes"])
        was = own(e["prompt"])
        L += [f"Until {e['until']} the prompt " + (f"had this own sentence instead: \"{was}\"" if was else
              "had no own sentence for this weapon") + ". It was changed after a misreading came back in the takes. "
              "Takes rendered with that wording: " + (", ".join(takes) or "none") + ".", ""]
    for fn, head in (("source_prompt.txt", "Prompt used to prepare the source before the base (see PLAN.md):"),
                     ("tassel_prompt.txt", "Prompt of the one local edit that lets the tassel hang free:")):
        if os.path.exists(os.path.join(d, fn)):
            L += [head, "", open(os.path.join(d, fn)).read().strip(), ""]
    cut = w.get("cut") or {}
    if cut:
        L += ["Cut-out settings set by hand for this weapon after the check of all 19 cut-outs "
              "(points in close-up pixels; see matte.py):",
              "  " + "; ".join(f"{k}: {len(v)} set" if isinstance(v, list) else f"{k}: {v}" for k, v in cut.items()), ""]
    L += ["Sections used (the truest take of each; MEASURED against the base):"]
    for t, r in zip(sec["tiles"], jn["sections"]):
        L.append(f"  section {t['n']}: " + ("set over the joined rows" if t.get("over") else f"row {t['row']+1}, column {t['col']+1}")
                 + f", at x {t['x']} y {t['y']}; {r['file']}, "
                 f"{r['takes']} take(s) rendered; fit {r['ecc']:.3f}, colour drift {r['colour_drift']:.1f}, "
                 f"changed {r['changed_of_weapon']*100:.2f}%" + ("; base pixels kept where it changed" if r.get('fails') else ""))
    L += ["", f"Joined picture (MEASURED): outline match with the close-up {jn['outline_match']*100:.1f}%, "
              f"sharpness {jn['sharpness_gain']:.2f} times the enlarged close-up, ground exactly flat: {jn['ground_exact']}."]
    p = os.path.join(d, final_name(code, "txt", "prompt"))
    open(p, "w").write("\n".join(L) + "\n")
    return p


def cmd_publish(code):
    """Copy this weapon's files into the repo and commit and push them. One at a time (file lock)."""
    import fcntl, shutil, subprocess
    w = CFG["weapons"][code]
    d = wdir(code)
    sh = json.load(open(os.path.join(d, "sheet.json")))
    notes = os.path.join(d, "notes.md")
    if not os.path.exists(notes):
        raise SystemExit(f"write {notes} first (what was unclear and the reading; what is hard to build)")
    pfile = write_prompt_file(code)
    mdir = os.path.join(REPO, "references", "masters")
    os.makedirs(os.path.join(mdir, "full"), exist_ok=True)
    with open(os.path.join(WORK, ".gitlock"), "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        files = []
        for src, dst in [(os.path.join(d, sh["full"]), os.path.join(mdir, "full", sh["full"])),
                         (os.path.join(d, sh["reduced"]), os.path.join(mdir, sh["reduced"])),
                         (pfile, os.path.join(mdir, os.path.basename(pfile))),
                         (notes, os.path.join(mdir, final_name(code, "md", "notes")))]:
            shutil.copyfile(src, dst); files.append(dst)
        run = lambda *a: subprocess.run(a, cwd=REPO, check=True, capture_output=True, text=True).stdout.strip()
        run("git", "add", "--", *files)
        if not run("git", "status", "--porcelain", "--", *files):
            print(f"{code}: nothing new to commit"); return
        msg = (f"Pack 2 final picture: {w['no']} {code} {w['name']}\n\nFull-size PNG, reduced JPG, prompt and notes. "
               f"Not approved yet.\n\nCo-authored-by: Perplexity <noreply@perplexity.ai>")
        run("git", "commit", "-m", msg, "--", *files)
        for _ in range(4):
            try:
                run("git", "pull", "--rebase", "--autostash", "origin", "main")
                run("git", "push", "origin", "HEAD:main"); break
            except subprocess.CalledProcessError as e:
                err = (e.stderr or "")[-300:]
        else:
            raise SystemExit(f"{code}: push failed: {err}")
        print(f"{code}: committed and pushed, {run('git', 'rev-parse', '--short', 'HEAD')}")


def _own_sentence(prompt, plain):
    """The part of a prompt that is not in the wording shared by every weapon."""
    a = 0
    while a < min(len(prompt), len(plain)) and prompt[a] == plain[a]:
        a += 1
    b = 0
    while b < min(len(prompt), len(plain)) - a and prompt[-1 - b] == plain[-1 - b]:
        b += 1
    return prompt[a:len(prompt) - b].strip()


def _sections_line(tiles):
    size = lambda t: f"{t['w']}x{t['h']} px of the frame, rendered at {'2400x1792' if t['aspect'] == '4:3' else '1792x2400'}"
    if len({size(t) for t in tiles}) == 1:
        return f"Sections: {len(tiles)}, each {size(tiles[0])} with the one prompt below and joined."
    return (f"Sections: {len(tiles)}, all rendered with the one prompt below and joined. "
            + "; ".join(f"section {t['n']}: {size(t)}" + (" (a closer section of one part, set over the joined rows)"
                                                           if t.get("over") else "") for t in tiles) + ".")


def cmd_prompt(code):
    """Write the weapon's present prompt into its section record without cutting the sections again."""
    p = os.path.join(wdir(code), "sections.json")
    import datetime, zoneinfo
    sec = json.load(open(p))
    new = build_prompt(code)
    if new != sec["prompt"]:                         # the record keeps the wording the earlier takes were made with
        now = datetime.datetime.now(zoneinfo.ZoneInfo("America/Boise")).strftime("%-I:%M %p Mountain Time")
        have = sorted(os.path.basename(f) for f in glob.glob(os.path.join(wdir(code), "sections", f"{code}_s*_t*.png")))
        sec.setdefault("earlier_prompts", []).append(dict(until=now, prompt=sec["prompt"], takes=have))
    sec["prompt"] = new
    json.dump(sec, open(p, "w"), indent=1)
    print(f"{code}: prompt in sections.json is now {len(sec['prompt'])} characters")


def _slot():
    """At most two heavy steps at a time on this machine (it has two processors)."""
    import fcntl, time
    fs = [open(os.path.join(WORK, f".slot{i}"), "w") for i in (0, 1)]
    while True:
        for f in fs:
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return f
            except OSError:
                pass
        time.sleep(1.0)


if __name__ == "__main__":
    cmd = sys.argv[1]
    _held = _slot() if cmd in ("base", "join", "sheet") else None
    if cmd == "crop":
        cmd_crop(*sys.argv[2:])
    else:
        for c in sys.argv[2:]:
            globals()["cmd_" + cmd](c)
