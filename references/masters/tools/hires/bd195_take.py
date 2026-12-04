#!/usr/bin/env python3
"""BD195 version B (shaft with invented marks): check that the shaft take on disk made the delivered picture,
and get the fit that alt.json does not record.

  bd195_take.py check
    Runs the `lay` step of /home/user/workspace/work/alt_marks.py again in memory (its own functions, read only;
    nothing is written in mw/BD195 or work/), compares the result with the delivered picture B, and writes
      mw/hires/BD195B/work/alt_fit.json       the affine of the shaft take (same form as join.json), the comparison
      mw/hires/BD195B/work/alt_take_toned.png the take with the two tone steps that the delivered picture got after the
                                              take was laid in (alt_marks.py: the inlay brought to the picked marks'
                                              colour; then the "tone_step" of alt.json, whose script is not on disk,
                                              taken from before_tone.png), applied in the take's own pixels, marks only
"""
import json, os, sys
sys.dont_write_bytecode = True
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, bd195
sys.path.insert(0, "/home/user/workspace/work")
import alt_marks as am          # read only: glyphs, old_mask, STRIP, region; M = masters.py (align_tile)


def cmd_check():
    M = am.M
    RX, RY, RW, RH = am.RX, am.RY, am.RW, am.RH
    alt = json.load(open(os.path.join(am.A, "alt.json")))
    fin = M.imread(bd195.picture_path("BD195A"))
    B = M.imread(bd195.picture_path("BD195B"))
    comp = M.imread(os.path.join(am.A, "alt_comp.png")).astype(np.float32)
    ref = comp[RY:RY + RH, RX:RX + RW]
    take = M.imread(os.path.join(am.A, f"alt_t{alt['take']}.png")).astype(np.float32)
    ed = cv2.resize(take, (RW, RH), interpolation=cv2.INTER_AREA)
    al, info = M.align_tile(ed, ref)
    m = al + cv2.GaussianBlur(ref - al, (0, 0), 14)
    x0, y0, x1, y1 = am.STRIP
    mask = np.zeros(fin.shape[:2], np.float32); mask[y0 + 8:y1 - 8, x0 + 8:x1 - 8] = 1.0
    mask = cv2.GaussianBlur(mask, (0, 0), 4)
    mask[:y0] = 0; mask[y1:] = 0; mask[:, :x0] = 0; mask[:, x1:] = 0
    out = fin.astype(np.float32)
    reg = out[RY:RY + RH, RX:RX + RW]; mk = mask[RY:RY + RH, RX:RX + RW][..., None]
    reg[:] = reg * (1 - mk) + m * mk
    cov, _ = am.glyphs(fin.shape)
    bright = lambda im, msk: np.median(im[msk][im[msk].sum(axis=1) >= np.percentile(im[msk].sum(axis=1), 60)], axis=0)
    want = bright(fin.astype(np.float32), am.old_mask(fin) > 0)
    have = bright(out, cov > 0.5)
    gain = np.clip(want / np.maximum(have, 1.0), 0.8, 1.5)
    soft = cv2.GaussianBlur(cv2.dilate(cov, np.ones((5, 5), np.uint8)), (0, 0), 1.5)[..., None]
    tone = 1 + (gain[None, None] - 1) * soft                      # frame pixels, 3 channels
    out8 = np.clip(out * tone + 0.5, 0, 255).astype(np.uint8)
    d = np.abs(out8.astype(int) - B.astype(int)).max(axis=2)
    res = dict(take=f"alt/alt_t{alt['take']}.png", region=[RX, RY, RW, RH], strip=list(am.STRIP), affine=info["affine"], ecc=info["ecc"],
               ecc_in_alt_json=alt["fit"], colour_gain=[float(v) for v in gain], colour_gain_in_alt_json=alt["colour_gain"],
               relaid_vs_delivered=dict(pixels_that_differ=int((d > 0).sum()), largest=int(d.max()),
                                        differ_by_more_than_1=int((d > 1).sum())),
               blend_weight_over_half_box=[int(v) for v in (lambda ys, xs: (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))(*np.nonzero(mask > 0.5))])
    # alt.json names one more step ("tone_step": middles of the wider invented shapes lifted and warmed, mark pixels only).
    # Its script is not on disk; alt/before_tone.png is the picture before it. So: the re-laid picture must equal
    # before_tone.png, and the last step is taken as the ratio between the delivered picture and before_tone.png.
    bt = M.imread(os.path.join(am.A, "before_tone.png"))
    d0 = np.abs(out8.astype(int) - bt.astype(int)).max(axis=2)
    d1 = np.abs(B.astype(int) - bt.astype(int)).max(axis=2)
    ys, xs = np.nonzero(d1 > 0)
    res["relaid_vs_before_tone"] = dict(pixels_that_differ=int((d0 > 0).sum()), largest=int(d0.max()))
    res["last_tone_step"] = dict(script="not on disk", pixels_changed=int((d1 > 0).sum()), largest=int(d1.max()),
                                 box=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
                                 taken_as="per-pixel ratio (delivered + 1) / (before_tone + 1), kept between 0.5 and 2")
    ratio = np.clip((B.astype(np.float32) + 1) / (bt.astype(np.float32) + 1), 0.5, 2.0)
    res["last_tone_step"]["ratio_min_max"] = [float(ratio.min()), float(ratio.max())]
    tone = tone * ratio
    # the tone steps in the take's own pixels: take p = (aff s + 0.5) k - 0.5, s in region pixels
    Ht, Wt = take.shape[:2]
    kx, ky = Wt / RW, Ht / RH
    to3 = lambda a: np.vstack([np.array(a, np.float64), [0, 0, 1]])
    fwd = (to3([[kx, 0, 0.5 * kx - 0.5], [0, ky, 0.5 * ky - 0.5]]) @ to3(info["affine"]))[:2]
    tone_t = cv2.warpAffine(tone[RY:RY + RH, RX:RX + RW].astype(np.float32), fwd, (Wt, Ht), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    wd = os.path.join(h.OUT, "BD195B", "work"); os.makedirs(wd, exist_ok=True)
    h.wr(bd195.toned_take_path(), np.clip(take * tone_t + 0.5, 0, 255).astype(np.uint8))
    json.dump(res, open(os.path.join(wd, "alt_fit.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    globals()["cmd_" + sys.argv[1]](*sys.argv[2:])
