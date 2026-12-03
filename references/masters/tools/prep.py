#!/usr/bin/env python3
"""Prepared sources for the two close-ups that could not go straight into the recipe. See ../PLAN.md.

  SW187  the star glints and light streaks on the blade are lens effects; they are taken off in one local edit
  BD140  the close-up is a painted picture; one whole render turns it into a 3D look (same design), and one
         local edit lets the tassel hang free instead of lying on a floor; `restore` gives the blade back the
         steel an early cut took for ground

Each command writes into the weapon's work folder; the result is source.png, which `masters.py base` then uses.
The picture model is called between the `*-in` and `*-out` commands; this script never calls it.
"""
import glob
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import masters as M  # noqa: E402
import matte  # noqa: E402

T = M.T


def fit(moving, ref, mask=None):
    """Bring `moving` into register with `ref` (same size) by one affine fit; mask marks where to compare."""
    g = lambda x: cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
    h, w = ref.shape[:2]
    warp = np.eye(2, 3, dtype=np.float32)
    cc = -1.0
    for s in (0.25, 0.5):
        rs = cv2.resize(g(ref), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        ms = cv2.resize(g(moving), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        mk = None if mask is None else cv2.resize(mask, (rs.shape[1], rs.shape[0]), interpolation=cv2.INTER_NEAREST)
        ws = warp.copy(); ws[:, 2] *= s
        crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7)
        try:
            cc, ws = cv2.findTransformECC(rs, ms, ws, cv2.MOTION_AFFINE, crit, mk, 5)
            warp = ws.copy(); warp[:, 2] /= s
        except cv2.error as e:
            print("  fit failed at scale", s, str(e)[:80])
    out = cv2.warpAffine(moving, warp, (w, h), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_REPLICATE)
    return out, float(cc), warp


def box_mask(shape, x, y, w, h, inset, feather):
    m = np.zeros(shape[:2], np.float32)
    m[y + inset:y + h - inset, x + inset:x + w - inset] = 1.0
    return cv2.GaussianBlur(m, (0, 0), feather)


def cmd_local_in(code, src, x, y, w, h, name):
    """Cut a region out of a picture as the input of a local edit."""
    d = M.wdir(code)
    im = M.imread(src)
    x, y, w, h = int(x), int(y), int(w), int(h)
    M.imwrite(os.path.join(d, "prep", name + "_in.png"), im[y:y + h, x:x + w])
    print(code, name, "input", im[y:y + h, x:x + w].shape)


def cmd_local_out(code, src, edit, x, y, w, h, out, top=0, inset=24, feather=8, fit_rows=None, clear=None):
    """Lay an edited region back into the picture. Only the region changes; the rest stays pixel for pixel.

    top: rows of the region, counted from its top, that keep the source (the edit is used below them).
    fit_rows: 'a:b' rows of the region used for the fit (where the edit did not change anything).
    clear: 'x0:y0:x1:y1' of the source set to flat grey first (the old place of a part the edit moved).
    """
    d = M.wdir(code)
    im = M.imread(src).astype(np.float32)
    x, y, w, h, top, inset, feather = int(x), int(y), int(w), int(h), int(top), int(inset), int(feather)
    ref = im[y:y + h, x:x + w]
    ed = cv2.resize(M.imread(edit).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    mask = None
    if fit_rows:
        a, b = [int(v) for v in fit_rows.split(":")]
        mask = np.zeros((h, w), np.uint8); mask[a:b] = 255
    if clear:                                        # a part of the source that the edit replaces elsewhere
        cx0, cy0, cx1, cy1 = [int(v) for v in clear.split(":")]
        im[cy0:cy1, cx0:cx1] = T
        ref = im[y:y + h, x:x + w]
    al, cc, warp = fit(ed, ref, mask)
    m = box_mask(ref.shape, 0, 0, w, h, inset, feather)
    if top:
        m[:top] = 0
        m = cv2.GaussianBlur(m, (0, 0), 3)
    res = im.copy()
    res[y:y + h, x:x + w] = ref * (1 - m[..., None]) + al * m[..., None]
    M.imwrite(os.path.join(d, out), np.clip(res + 0.5, 0, 255).astype(np.uint8))
    print(f"{code}: {out} written; fit {cc:.3f}, shift {warp[0,2]:.1f},{warp[1,2]:.1f} px, "
          f"scale {warp[0,0]:.4f},{warp[1,1]:.4f}")


def cmd_look(code, render, out="look.png", sigma=30):
    """A whole re-render laid over the close-up: the render's detail, the close-up's colour over broad areas.

    The colour is carried over inside the weapon only, so the painted haze round the close-up stays out.
    """
    d = M.wdir(code)
    close = M.imread(M.closeup_path(code)).astype(np.float32)
    r = cv2.resize(M.imread(render).astype(np.float32), (close.shape[1], close.shape[0]), interpolation=cv2.INTER_AREA)
    al, cc, warp = fit(r, close)
    sigma = float(sigma)
    _, alpha, _ = matte.cut_out(np.clip(al + 0.5, 0, 255).astype(np.uint8), verbose=False)
    A = cv2.erode((alpha > 0.5).astype(np.float32), np.ones((7, 7), np.uint8))
    num = cv2.GaussianBlur((close - al) * A[..., None], (0, 0), sigma)
    den = cv2.GaussianBlur(A, (0, 0), sigma)
    low = num / np.maximum(den, 1e-3)[..., None]
    res = al + low * np.clip(alpha, 0, 1)[..., None]
    M.imwrite(os.path.join(d, out), np.clip(res + 0.5, 0, 255).astype(np.uint8))
    print(f"{code}: {out} written; fit {cc:.3f}, shift {warp[0,2]:.1f},{warp[1,2]:.1f} px; "
          f"colour moved by {float(np.abs(low[A > 0]).mean()):.1f} on average inside the weapon")


def cmd_flat(code, src, out, pad_bottom=0):
    """Cut a picture from its ground, set it on the flat grey, and add clear ground below if asked."""
    d = M.wdir(code)
    rgb = M.imread(src)
    cut = dict(M.CFG["weapons"][code].get("cut") or {})
    res, alpha, info = matte.cut_out(rgb, **cut)
    pad = int(pad_bottom)
    if pad:
        res = np.vstack([res, np.full((pad, res.shape[1], 3), T.astype(np.uint8), np.uint8)])
        alpha = np.vstack([alpha, np.zeros((pad, alpha.shape[1]), alpha.dtype)])
    M.imwrite(os.path.join(d, out), res)
    M.imwrite(os.path.join(d, out[:-4] + "_alpha.png"), np.clip(alpha * 255 + 0.5, 0, 255).astype(np.uint8))
    print(f"{code}: {out} {res.shape[1]}x{res.shape[0]}, weapon box {M.bbox_of(alpha)}")


def cmd_restore(code, src, ref, out, reach=5):
    """Give a prepared source back what an earlier cut took out of the weapon by mistake.

    Inside the weapon's kept outlines (`keep_polys` in weapons.json) every pixel comes from `ref`, the picture
    the source was cut from. Within `reach` pixels of an outline, flat-grey pixels that lie between the weapon's
    own edge pixels in their row are given back as well. Nothing else changes.
    """
    d = M.wdir(code)
    im = M.imread(src)
    rf = M.imread(ref)
    h, w = im.shape[:2]
    hr = min(h, rf.shape[0])
    polys = (M.CFG["weapons"][code].get("cut") or {}).get("keep_polys") or []
    pm = matte._poly_mask(h, w, polys)
    r = int(reach)
    near = cv2.dilate(pm.astype(np.uint8), np.ones((2 * r + 1, 2 * r + 1), np.uint8)) > 0
    own = (im != T.astype(np.uint8)).any(axis=2) & near
    between = np.maximum.accumulate(own, axis=1) & np.maximum.accumulate(own[:, ::-1], axis=1)[:, ::-1]
    mask = pm | (between & near)
    mask[hr:] = False
    was_grey = mask & (im == T.astype(np.uint8)).all(axis=2)
    res = im.copy()
    res[mask] = rf[:h][mask] if rf.shape[0] >= h else np.vstack([rf, im[hr:]])[mask]
    M.imwrite(os.path.join(d, out), res)
    print(f"{code}: {out} written; {int(mask.sum())} pixels inside the kept outlines, "
          f"{int(was_grey.sum())} of them had been cut away and are given back")


if __name__ == "__main__":
    globals()["cmd_" + sys.argv[1].replace("-", "_")](*sys.argv[2:])
