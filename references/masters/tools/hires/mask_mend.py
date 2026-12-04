"""Named places where only the outline masks are mended (entries of ../mend.json with "mend": "masks only").
The picture is never read for writing and never written.

  python3 mask_mend.py try CODE...    numbers, crops at 300 % in ../tries/, and the mended masks as files in ../CODE/work/mask_mend/
                                      (nothing in out/ is written)
  python3 mask_mend.py write CODE...  the plain outline mask into ../CODE/out/ (mask before kept in ../CODE/work/before_mend/);
                                      picture and closed mask are not written

The fault: the hi-res outline mask is the approved cover enlarged (bicubic) and then pushed, in 8 passes, until reducing
it gives the approved cover back. At a step of the cover from about half to full that push overshoots: it digs a slit of
one pixel under half cover just outside the full part, and leaves a ridge of one pixel over half cover beside it.
The mend, inside the named box only: wherever the mask and the plainly enlarged cover lie on different sides of half
cover, the mask takes the enlarged cover's value. Elsewhere in the box, and everywhere outside it, byte for byte."""
import sys, os, json, glob, shutil
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, noblend as nb, ab


def mend_mask(m8, E8, box):
    x0, y0, x1, y1 = box
    new = m8.copy()
    sub = new[y0:y1, x0:x1]; e = E8[y0:y1, x0:x1]
    dis = (sub >= 128) != (e >= 128)
    sub[dis] = e[dis]
    return new


def tell_mask(m8, alpha8):
    FH, FW = alpha8.shape
    rm = h.down(m8.astype(np.float32), (FW, FH)) / 255.0
    a, b = rm > 0.5, alpha8 > 127
    dev = np.abs(rm - alpha8.astype(np.float32) / 255.0)
    return dict(iou=round(float((a & b).sum() / max(1, (a | b).sum())), 6), flips=int((b & ~a).sum()), bitten=int((b & (rm < 0.4)).sum()),
                mean_dev=round(float(dev[alpha8 > 0].mean()), 5), largest_dev=round(float(dev.max()), 4)), dev


def cmd_try(code):
    jobs = [j for j in json.load(open(h.MEND_P)).get(code, []) if j.get("mend") == "masks only"]
    pic, msk, cls = nb.files(code)
    _, alpha8, tall = h.load_weapon(code)
    if not tall:
        alpha8 = np.ascontiguousarray(alpha8.T)
    H8 = h.rd(pic); offg = (H8 != h.G.astype(np.uint8)).any(axis=2); del H8
    res = dict(places=[])
    stage = os.path.join(h.OUT, code, "work", "mask_mend"); os.makedirs(stage, exist_ok=True)
    for which, path in (("outline mask", msk), ("closed mask", cls)):
        m8 = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
        E8 = ab.enlarged_alpha(alpha8, (m8.shape[1], m8.shape[0]))
        new = m8
        for j in jobs:
            new = mend_mask(new, E8, j["box"])
        ch = new != m8
        inb = ab.hires_boxes(dict(m8=m8), [j["box"] for j in jobs])
        t0, dev0 = tell_mask(m8, alpha8); t1, dev1 = tell_mask(new, alpha8)
        fb = ab.frame_boxes(dict(fsize=(alpha8.shape[1], alpha8.shape[0])), [j["box"] for j in jobs])
        mc0, slit0, ridge0 = ab.mask_class(m8, E8); mc1, slit1, ridge1 = ab.mask_class(new, E8)
        r = dict(which=which, changed_px=int(ch.sum()), changed_outside_boxes_px=int((ch & ~inb).sum()), raised_px=int((new > m8).sum()), lowered_px=int((new < m8).sum()),
                 largest_change=int(np.abs(new.astype(np.int16) - m8.astype(np.int16)).max()), taken_across_half_cover_px=int(((new >= 128) != (m8 >= 128)).sum()),
                 mask_0_where_picture_is_not_ground_px=int(((new == 0) & offg).sum()),
                 reduced_against_the_cover_before=t0, reduced_against_the_cover_after=t1,
                 largest_dev_in_box_before=round(float(dev0[fb].max()), 4), largest_dev_in_box_after=round(float(dev1[fb].max()), 4),
                 slit_px_in_boxes_before=int((slit0 & inb).sum()), slit_px_in_boxes_after=int((slit1 & inb).sum()),
                 ridge_px_in_boxes_before=int((ridge0 & inb).sum()), ridge_px_in_boxes_after=int((ridge1 & inb).sum()),
                 slit_px_whole_mask_before=mc0["slit"]["px"], slit_px_whole_mask_after=mc1["slit"]["px"])
        res[which] = r
        print(code, which, json.dumps(r), flush=True)
        cv2.imwrite(os.path.join(stage, os.path.basename(path)), new)
        for n, j in enumerate(jobs, 1):
            x0, y0, x1, y1 = j["box"]; win = [x0 - 24, y0 - 8, x1 + 24, y1 + 8]
            g = lambda M: cv2.cvtColor(ab.zoom(np.dstack([M] * 3), win, 3), cv2.COLOR_RGB2BGR)
            bw = lambda M: g(((M >= 128) * 255).astype(np.uint8))
            mk = np.dstack([((new >= 128) * 255).astype(np.uint8)] * 3); mk[ch] = (200, 30, 30)
            tiles = [g(m8), g(new), g(E8), bw(m8), bw(new), cv2.cvtColor(ab.zoom(mk, win, 3), cv2.COLOR_RGB2BGR)]
            bar = np.full((tiles[0].shape[0], 8, 3), (0, 160, 255), np.uint8)
            row = np.hstack(sum([[t, bar] for t in tiles], [])[:-1])
            head = np.full((54, row.shape[1], 3), 20, np.uint8)
            for k, tx in enumerate((f"{code} {which}, box {win} at 300 %.", "1 before  2 after  3 cover enlarged  4 before, at half cover", "5 after, at half cover  6 after, changed pixels red")):
                cv2.putText(head, tx, (4, 15 + 17 * k), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (235, 235, 235), 1, cv2.LINE_AA)
            p = os.path.join(h.OUT, "tries", f"{code}_mask_strip_{which.replace(' ', '_')}_{n}_300.png")
            cv2.imwrite(p, np.vstack([head, row])); print(p, flush=True)
    p = os.path.join(h.OUT, "mask_mend_try.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = res; json.dump(o, open(p, "w"), indent=1)


def sha(p):
    import hashlib
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def cmd_write(code):
    """The plain outline mask only, into ../CODE/out/ (the closed mask is not written here; it is built from the plain
    mask by closed.py). The mask before is kept in ../CODE/work/before_mend/. Picture and all other files stay."""
    jobs = [j for j in json.load(open(h.MEND_P)).get(code, []) if j.get("mend") == "masks only"]
    if not jobs:
        raise SystemExit(code + ": no masks-only box in mend.json; nothing is written")
    pic, msk, cls = nb.files(code)
    _, alpha8, tall = h.load_weapon(code)
    if not tall:
        alpha8 = np.ascontiguousarray(alpha8.T)
    keep = os.path.join(h.OUT, code, "work", "before_mend"); os.makedirs(keep, exist_ok=True)
    kp = os.path.join(keep, os.path.basename(msk))
    if not os.path.exists(kp):
        shutil.copy2(msk, kp)
    m8 = cv2.imread(kp, cv2.IMREAD_GRAYSCALE)
    E8 = ab.enlarged_alpha(alpha8, (m8.shape[1], m8.shape[0]))
    new = m8
    for j in jobs:
        new = mend_mask(new, E8, j["box"])
    ch = new != m8; inb = ab.hires_boxes(dict(m8=m8), [j["box"] for j in jobs])
    H8 = h.rd(pic); m0 = int(((new == 0) & (H8 != h.G.astype(np.uint8)).any(axis=2)).sum()); del H8
    t0, _ = tell_mask(m8, alpha8); t1, _ = tell_mask(new, alpha8)
    if (ch & ~inb).any() or m0 or t1["bitten"] or t1["iou"] < 0.999:
        raise SystemExit(f"{code}: not clean ({int((ch & ~inb).sum())} px outside the box, {m0} at mask 0 not ground, {t1}); nothing is written")
    sp, sc = sha(pic), sha(cls)
    h.wr(msk, new)
    assert (cv2.imread(msk, cv2.IMREAD_GRAYSCALE) == new).all() and sha(pic) == sp and sha(cls) == sc
    r = dict(mask=msk, sha256=sha(msk), sha256_before=sha(kp), changed_px=int(ch.sum()), changed_outside_boxes_px=0, raised_px=int((new > m8).sum()), lowered_px=int((new < m8).sum()),
             mask_0_where_picture_is_not_ground_px=m0, reduced_against_the_cover_before=t0, reduced_against_the_cover_after=t1,
             picture_sha256=sp, closed_mask_sha256_not_rewritten=sc, boxes=[j["box"] for j in jobs])
    print(code, json.dumps(r), flush=True)
    p = os.path.join(h.OUT, "mask_mend_written.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = r; json.dump(o, open(p, "w"), indent=1)


if __name__ == "__main__":
    for code in sys.argv[2:]:
        {"try": cmd_try, "write": cmd_write}[sys.argv[1]](code)
