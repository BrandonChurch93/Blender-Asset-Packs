"""The last step for the 19 fronts, after the lead's rulings of December 4, 2026. It writes NO picture and NO plain mask.

  python3 final.py measures CODE...   measures.json brought in step with the files in out/: the counted edge specks, the
                                      mend record, the named places; for a picture mended by the held solve the lock and
                                      the other picture numbers are measured again on the file in out/, and the details
                                      sheet is made again with the mended place as crop 1
  python3 final.py closed CODE...     (on the lead's word only) the closed mask made by closed.py from the plain mask in
                                      out/, written over the old closed mask; its facts into measures.json
  python3 final.py notes CODE...      notes.md from measures.json (hires.py notes)
  python3 final.py prove              sha256 of every picture and mask in out/ against second/mendcheck/before/SHA256SUMS.txt

What is mended, and where (mend.json): SW127, BD77, TR94 one box each, held solve (finish.py); BD195A and BD195B one
strip of the plain mask (mask_mend.py). Everything else is byte for byte what it was.

THE TEST OF RECORD for "of the kind that was mended" (ruled by the lead): pale ground-side specks over 30 TOGETHER WITH
pixels at 0,0,0 that the plain enlargement has not, at the same edge. The weapon-side count alone (pixels within 2 px of
the line more than 40 levels from the plain enlargement) also fires on clean sharpened lines and is not the test.
"plain enlargement" everywhere = OpenCV INTER_LANCZOS4 of the 8-bit approved picture, rounded to 8 bits."""
import sys, os, json, glob, hashlib
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, noblend as nb

g8 = h.G.astype(np.uint8)
J = lambda name: json.load(open(os.path.join(h.OUT, name))) if os.path.exists(os.path.join(h.OUT, name)) else {}
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
MENDED = ("SW127", "BD77", "TR94")
SENTENCE = ("A saw-tooth (pure-black teeth with pale dots beside them) was found at full strength at three places only: on SW127 and BD77 (second looks) and on TR94 (its second look had named the place without calling it a fault; this count showed it to be of the same kind, agreed by eye at 500 %); those three are mended. "
            "No fourth box, ruled by the lead. At the strength of the three there is none: over all 19 no frame pixel is over 12 at the cut-out line outside the three boxes, but 2 px at SW127's rose-gold tip (largest 16.48, named in SW127's notes). "
            "MEASURED by the mend's checker (sweetheart_b_worker, `mw/hires/second/mendcheck/results/`) and by the lead's own pair count (`mw/hires/lead_try/pair_count.json`), with looks at 500 to 900 %. "
            "The same kind, weaker, is named and not mended on BD197 and TR251 (the held solve was tried there and broke the lock), and a faint form is named on TR157 and TR284; see their notes. "
            "All seven places (three mended, four named) lie at the weapon's lower end, file rows about 5,880 to 6,165. MEASURED by the lead on the approved cut-outs: six of the seven (all but SW127) are the six weapons "
            "whose cut-out is cut hardest at the lower end by share of the outline pixels in the lowest 171 frame rows, among the 17 approved, cover stepping from full straight to none within one frame pixel; the notes of those weapons carry the numbers. "
            "That is a link, not a proven cause: the cause of the saw-tooth is UNKNOWN. Why the approved cut-outs are hard at the lower end is UNKNOWN. "
            "A rule over the whole picture was tried and not taken, because it would have spent the lock's margin (BD191: largest 9.04 -> 11.92, 99.9th 1.48 -> 1.68).")
KIND = ("The test of record for \"of the kind that was mended\": pale ground-side specks over 30 together with pixels at 0,0,0 that the plain enlargement has not, at the same edge. "
        "Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines.")

# Places the count names or a checker found, looked at, and ruled "named, not mended" (lead). Boxes in the pixels of the hi-res file.
NAMED = {
    "BD140": [dict(box=[1801, 6021, 1998, 6144], what="The tassel ends: the largest cluster of the counted ground-side specks over 30 (12 pale pixels on mask value 1, in two groups of 8 and 4; found by sweetheart_a_worker by count). "
                   "Not of the kind: no black teeth (weapon side over 40 from plain: 0 px; at 0,0,0: 0 px). The lead's own held solve there cost the lock "
                   "(99.9th 2.36 -> 2.64, largest 7.76 -> 13.92, 5 px over 12), so it is named, not mended. STATED by the lead.")],
    "BD77": [dict(box=[2911, 1284, 3065, 1872], what="Arrow head's left edge, the thin dark outline along the blade's white rim. Named, not of the kind. By the lead's count 21 pure-black pixels the plain enlargement has not and 108 pale pixels, "
                  "most of them on the white rim where the soft mask dips under half cover; by this count 99 weapon-side pixels over 40 from plain in one cluster (most in any one 41 px window: 14) and 62 ground-side pixels over 30, dark, not pale "
                  "(brightness 28 to 56). Seen by the lead at 900 %, by sweetheart_a_worker at 500 % and 100 %, by the maker at 500 % and by the mend's checker (sweetheart_b_worker): one smooth black outline, blacker and crisper than in the plain enlargement, "
                  "with the approved picture's own pale fringe; no saw-tooth, no dots. Lock largest there 1.68 (MEASURED by the checker).")],
    "TR251": [dict(box=[1630, 6030, 2040, 6135], what="Lower rim of the middle lobe: the same kind as the three mended places, weaker. Counted, tried, not mended. "
                   "Counted by the mend's checker (sweetheart_b_worker): 11 pale specks and 16 pure-black pixels the plain enlargement has not; per 100 px of outline 0.98 specks and 1.43 black pixels, against 3.2 to 4.0 and 4.4 to 6.1 in the three mended boxes "
                   "before their mend; lock largest there 9.20. By this count it is the weapon's largest counted place (7 ground-side specks over 30, all paler than the plain enlargement). "
                   "Tried by the lead: the held solve in box [1785, 6030, 1925, 6135] takes the weapon from pass (largest 9.20) to FAIL on \"largest\" (20.04, 8 px over 12). Not mended: the lock's limit binds. "
                   "MEASURED by the checker and by the lead (`mw/hires/lead_try/TR251_f.json`, `pair_count.json`).")],
    "BD201": [dict(box=[4704, 1616, 4833, 1739], what="A smooth black outline with the approved cut-out's own pale rim line outside it, both harder than in the plain enlargement. Named, not of the kind. "
                   "Counted and seen by the lead (`mw/hires/lead_try/pair_count.json`, looks in `mw/hires/lead_try/looks/`).")],
    "BD195A": [dict(box=[1647, 5685, 1790, 6129], what="The largest of seven places of the lead's count: a smooth black outline with the final picture's own pale rim line outside it, both harder than in the plain enlargement. Named, not of the kind. "
                    "Counted and seen by the lead (`mw/hires/lead_try/pair_count.json`, looks in `mw/hires/lead_try/looks/`). The mend's checker (sweetheart_b_worker) saw the same on two stretches (lock largest there 2.84 and 4.36) "
                    "and MEASURED 0 frame pixels over 6 at the cut-out line in the whole weapon. Of the 38 cells that fired in the checker's test, 2 stretches were looked at by the checker and 7 places by the lead; the rest rests on the count.")],
    "SW187": [dict(box=[1944, 784, 1971, 1062], what="Blade edge: 93 weapon-side pixels over 40 from plain in one cluster (most in one 41 px window: 22). Not of the kind: 0 specks over 30, 0 px at 0,0,0, lock in the window largest 0.44. "
                   "Seen at 500 %: a clean bright rim line, sharper than the plain enlargement.")],
    "SW190": [dict(box=[813, 1468, 877, 1612], what="Rim lines: 35 weapon-side pixels over 40 from plain in one cluster (most in one 41 px window: 20). Not of the kind: 0 specks over 30, 0 px at 0,0,0, lock in the window largest 0.68. "
                   "Seen at 500 %: clean sharpened rim lines.")],
    "BD197": [dict(box=[3160, 5880, 3520, 5940], what="Lower rim of the pommel (the bell rim): the same kind as the three mended places, weaker. Counted, tried, not mended. Seen by the mend's checker (sweetheart_b_worker) at 500 % and by the lead at 800 %. "
                   "Checker's count: 10 pale specks and 11 pure-black pixels the plain enlargement has not; per 100 px of outline 1.13 specks and 1.24 black pixels, about a third of the three mended boxes before their mend "
                   "(3.2 to 4.0 and 4.4 to 6.1); lock largest there 10.04. Tried by the lead: the held solve in box [3120, 5860, 3320, 5960] takes the weapon from pass (largest 10.48) to FAIL on \"largest\" (17.52, 13 px over 12). "
                   "Not mended: the lock's limit binds. MEASURED by the checker and by the lead (`mw/hires/lead_try/BD197_f.json`, `pair_count.json`)."),
              dict(box=[386, 3467, 402, 3589], what="The approved picture's own, found by the package checker and measured by the lead in the approved picture: between the thin cord and the tassel, frame x 231 to 241, y 2080 to 2153, "
                   "a wedge of neutral grey (123 to 135; ground 110, 110, 112) that the approved cut-out counts as weapon (cover 255, 220 frame px). By eye a gap between the cords. Build it as a gap. Nothing was changed. STATED by the lead.")],
    "TR157": [dict(box=[860, 5890, 1070, 5990], what="Lower rims, this box and box [2600, 5880, 2810, 5990]: a faint form of the kind that was mended. Named only. Seen by the mend's checker (sweetheart_b_worker) at 500 %: "
                   "a hard black stepped line on the edge (23 of the black pixels are one flat row at y 5985), 3 pale dots in all; lock largest at the line 8.32. MEASURED by the checker.")],
    "TR284": [dict(box=[1600, 6030, 1810, 6130], what="Lower rim: a faint form of the kind that was mended. Named only. Seen by the mend's checker (sweetheart_b_worker) at 500 %: one short run of black teeth, 5 pale dots, "
                   "3 pure-black pixels the plain enlargement has not; lock largest there 8.08. MEASURED by the checker.")],
}
# By eye, of workers who did not make the file; the lead's words.
THIN_EYE = {
    "TR94": ("by eye the picture is solid there (the bell's dark edge line): fill it by hand when tracing", "trickster_b_worker and bardic_worker"),
    "TR287": ("by eye solid (a thin dark line in the soft edge): fill it by hand when tracing", "trickster_b_worker and bardic_worker"),
    "TR284": ("by eye solid, less sure (a dark dash on the pommel's lower edge line)", "trickster_b_worker and bardic_worker"),
    "BD197": ("a real hole: a dot of exact ground inside the pale grey wedge between the cords, the approved picture's own (12 frame px at x 234 to 236, y 2140 to 2145); keep it", "sweetheart_a_worker"),
}
# Counted exactly in whole numbers by sweetheart_b_worker (25 x the reduced value is a whole number); STATED to the maker by the lead.
EXACT = {"SW127": (67, 1), "BD77": (34, 1), "TR94": (72, 3)}
NAMED["BD195B"] = NAMED["BD195A"]
TRIED = {
    "SW127": ["First band mend (the band along the hard cut-out edge enlarged only, capped per channel by the mask's blend): lock 0.1229 / 1.64 / 17.92 / 7 px -> 0.1334 / 3.12 / 47.44 / 517 px over 12; the 99.9th limit of 2.5 broke and the cap shifted hue (345 px bluer than plain by more than 12). The same band with no cap: 0.1292 / 2.40 / 43.88 / 246.",
              "Weapon-side clamps toward the plain enlargement at 60, 40 and 25 levels: 12, 71 and 321 px changed, largest 22.5, 27.8, 32.6; the saw-tooth was still there by eye.",
              "Stretches along the edge: withdrawn by the lead before a picture was made; no numbers.",
              "A ground-side rule over the whole picture, with a put-back at 12: 726 px changed, 70 left; lock 0.1248 / 1.76 / 16.76 / 6. Not taken for all 19 (see the counted specks). Without the put-back threshold: 63,305 px, 99.9th 5.56."],
    "BD77": ["First band mend (the band along the hard cut-out edge enlarged only, capped per channel by the mask's blend): lock 0.1216 / 1.48 / 23.48 / 3 px -> 0.1228 / 1.56 / 21.28 / 51 px over 12. Withdrawn with SW127's, where the same rule broke the 99.9th limit.",
             "Weapon-side clamps toward the plain enlargement at 60, 40 and 25 levels: 0, 11 and 153 px changed (largest 23.7).",
             "Stretches along the edge: withdrawn by the lead before a picture was made; no numbers.",
             "A ground-side rule over the whole picture, with a put-back at 12: 577 px changed, 126 left; lock 0.1229 / 1.60 / 21.00 / 3. Not taken for all 19. Without the put-back threshold: 270,357 px, 99.9th 7.40."],
    "TR94": ["Only the held solve was run here, after it was settled on SW127 and BD77 (what was tried there and not taken is in their notes)."],
}


LOW_PLACE = ("BD77", "TR94", "BD197", "TR251", "TR157", "TR284")


def lower_end(code):
    """The lead's measure of the approved cut-out at frame size (mw/hires/lead_try/hard_low.py, hard_low.json): outline pixels whose cover steps
    from full straight to none (cover 250 or more with a neighbour of 5 or less among its 8), in the lowest 171 frame rows against the rest."""
    allw = J("lead_try/hard_low.json"); d = allw.get(code)
    if not d or code not in LOW_PLACE + ("SW127", "BD140", "BD201"):
        return None
    pc = {c: 100.0 * v["very_low"][0] / v["very_low"][1] for c, v in allw.items()}; assert len(pc) == 17
    six = (min(pc[c] for c in LOW_PLACE), max(pc[c] for c in LOW_PLACE)); o11 = [pc[c] for c in pc if c not in LOW_PLACE]; rest11 = (min(o11), max(o11)); sw = pc["SW127"]
    assert len(o11) == 11 and rest11[0] == 0 and (round(six[0], 2), round(six[1], 2), round(rest11[1], 2), round(sw, 2)) == (4.00, 5.76, 2.93, 0.76)
    lo, m_ = d["very_low"][:2]; r, n_ = d["very_top"][0] + d["very_rest"][0], d["very_top"][1] + d["very_rest"][1]
    num = f"{lo:,} of {m_:,} outline pixels in the lowest 171 frame rows ({100.0 * lo / m_:.2f} %), against {r:,} of {n_:,} along the rest of the outline ({100.0 * r / n_:.3f} %)"
    src = " MEASURED by the lead on the approved cut-out at frame size (`mw/hires/lead_try/hard_low.py`, numbers in `hard_low.json`)."
    if code in LOW_PLACE:
        t = ("What the place shares with the other places of the kind: it lies where the approved cut-out most often steps from full cover straight to none within one frame pixel, with no soft pixel between: " + num
             + f"; the six weapons named for such places but SW127 have {six[0]:.2f} to {six[1]:.2f} % such steps in their lowest rows (this one {100.0 * lo / m_:.2f} %), "
             f"the other eleven approved weapons {rest11[0]:.0f} to {rest11[1]:.2f} %, SW127 with {sw:.2f} % among them. This is a link, not a proven cause. Counted by the checker, the pure-black pixels of the places sit on or beside such a step "
             "two to three times as often as the outline there does, but most such steps carry no tooth, a third to a half of the teeth are not at one, and the share does not sort the places by strength "
             "(TR157 and TR284, the faint ones, have the highest). The cause is UNKNOWN, and so is why the approved cut-out is hard at the lower end. "
             "MEASURED by the lead on the approved cut-out at frame size (`mw/hires/lead_try/hard_low.py`, numbers in `hard_low.json`); counted again to the pixel by the checker with his own code "
             "(`mw/hires/second/mendcheck/results/hardlow.json`).")
        src = ""
    elif code == "SW127":
        t = ("Why the place lies at the lower end: not explained by the cut-out's hardness. On the pale crystal the approved cut-out has few steps from full cover straight to none: " + num
             + "; the six other weapons with a place at the lower end have 4.00 to 5.76 % there. The cause here is UNKNOWN beyond what `mw/hires/why_largest.json` says about the failing pixels." + src)
    elif code == "BD201":
        t = ("On \"the lowest 171 frame rows\" for this weapon: it lies on its side in its picture, so those rows are a long side of the weapon, not an end (remark of the package checker, bardic_worker). "
             "Steps from full cover straight to none in the approved cut-out: " + num + "." + src)
    else:
        t = ("The tassel ends lie at the weapon's lower end too. Steps from full cover straight to none in the approved cut-out: " + num
             + "; the six weapons with a place of the mended kind at the lower end have 4.00 to 5.76 % there." + src)
    return dict(text=t, steps_full_to_none_in_the_lowest_171_frame_rows=[lo, m_], along_the_rest_of_the_outline=[r, n_], measured_by="the lead, mw/hires/lead_try/hard_low.json")


def mend_entries(code, kind):
    return [j for j in J("mend.json").get(code, []) if j.get("mend") == kind]


def before_file(code, path):
    return os.path.join(h.OUT, code, "work", "before_mend", os.path.basename(path))


# ----------------------------------------------------------------------------- a picture mended by the held solve
def remeasure(code, m):
    """The numbers of measures.json that depend on the picture, measured again on the file in out/ (the same code as
    hires.measure). Not measured again, because they need the build's weights and the mend does not change them: the
    detail share and the enlarged-only areas; the three gain numbers "where detail / where enlarged only" (marked)."""
    A8, alpha8, tall = h.load_weapon(code); assert tall
    pic, msk, cls = nb.files(code)
    H8 = h.rd(pic); mask8 = cv2.imread(msk, cv2.IMREAD_GRAYSCALE); old = h.rd(before_file(code, pic))
    FH, FW = A8.shape[:2]; HH, HW = H8.shape[:2]
    A = A8.astype(np.float32); wpn = alpha8 > 0
    U8 = np.clip(h.up(A, (HW, HH)) + 0.5, 0, 255).astype(np.uint8)
    boxes = [j["box"] for j in mend_entries(code, "held solve")]
    fb = np.zeros((FH, FW), bool); hb = np.zeros((HH, HW), bool)
    for x0, y0, x1, y1 in boxes:
        fb[max(0, int(y0 / h.K) - 1):int(y1 / h.K) + 2, max(0, int(x0 / h.K) - 1):int(x1 / h.K) + 2] = True; hb[y0:y1, x0:x1] = True

    def lock(P8):
        dif = np.abs(h.down(P8.astype(np.float32), (FW, FH)) - A)
        def num(sel):
            dw = dif[sel]
            return dict(px=int(sel.sum()), mean=round(float(dw.mean(axis=0, dtype=np.float64).max()), 4), p999=round(float(np.percentile(dw, 99.9, axis=0).max()), 3),
                        largest=round(float(dw.max()), 2), px_over_12=int((dif.max(axis=2)[sel] > h.LOCK["max"]).sum()))
        return dif, dict(whole=num(wpn), outside_the_box=num(wpn & ~fb), inside_the_box=num(wpn & fb))
    _, L0 = lock(old); dif, L1 = lock(H8)
    dw = dif[wpn]; mean_c = dw.mean(axis=0, dtype=np.float64); p999_c = np.percentile(dw, 99.9, axis=0); max_c = dw.max(axis=0)
    dmax = dif.max(axis=2) * wpn
    over = (dmax > h.LOCK["max"]).astype(np.uint8)
    nO, labO, stO, _ = cv2.connectedComponentsWithStats(cv2.dilate(over, np.ones((9, 9), np.uint8)), connectivity=8)
    places = []
    er = cv2.erode(alpha8, np.ones((5, 5), np.uint8))
    for i in range(1, nO):
        x, y, ww, hh = [int(stO[i, k]) for k in range(4)]; sel = (labO == i) & (over > 0)
        places.append(dict(box=[x, y, x + ww, y + hh], px=int(sel.sum()), largest=round(float(dmax[sel].max()), 1), on_outline=bool((alpha8[sel] < 255).any() or (er[sel] < 255).any()),
                           in_the_mended_box=bool(fb[sel].all())))
    places.sort(key=lambda a: -a["largest"])
    r = m["reduced_vs_approved"]
    r.update(mean_abs=[round(float(v), 4) for v in mean_c], p999=[round(float(v), 3) for v in p999_c], max=[round(float(v), 2) for v in max_c],
             mean_worst=round(float(mean_c.max()), 4), p999_worst=round(float(p999_c.max()), 3), max_worst=round(float(max_c.max()), 2),
             px_over_largest_limit=int(over.sum()), places_over_largest_limit=places)
    lk = m["lock"]
    lk.update(mean_ok=r["mean_worst"] <= h.LOCK["mean"], p999_ok=r["p999_worst"] <= h.LOCK["p999"], max_ok=r["max_worst"] <= h.LOCK["max"])
    m["corner"] = [int(v) for v in H8[0, 0]]
    lk["pass"] = all(v for k, v in lk.items() if k.endswith("_ok"))
    assert abs(L1["whole"]["largest"] - r["max_worst"]) < 0.006 and L1["whole"]["px_over_12"] == r["px_over_largest_limit"]
    # gain, as hires.measure and hires.build
    gray = lambda x: cv2.cvtColor(x, cv2.COLOR_RGB2GRAY).astype(np.float32)
    inner = cv2.erode((mask8 > 127).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    lap = lambda x: float(cv2.Laplacian(gray(x), cv2.CV_32F)[inner].var())
    def grad(x):
        g = gray(x); gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
        return float((gx * gx + gy * gy)[inner].mean())
    def beyond(x):
        x = x.astype(np.float32); d = x - h.up(h.down(x, (FW, FH)), (HW, HH))
        return float(np.sqrt((d[inner] ** 2).mean()))
    ground = ~(cv2.resize((alpha8 > 0).astype(np.float32), (HW, HH), interpolation=cv2.INTER_LINEAR) > 0)
    C = U8.astype(np.float32)
    for it in range(h.IBP_ITERS):
        np.clip(C, 0, 255, out=C); C[ground] = h.G
        C += h.up(A - h.down(C, (FW, FH)), (HW, HH))
    C8 = np.clip(C + 0.5, 0, 255).astype(np.uint8); del C
    lu, lc, lh = lap(U8), lap(C8), lap(H8)
    g = m["gain"]
    assert abs(round(lc / max(1e-6, lu), 3) - g["control_laplacian_ratio"]) < 0.0015, "the control is not the build's control"
    g.update(laplacian_ratio=round(lh / max(1e-6, lu), 3), gradient_ratio=round(grad(H8) / max(1e-6, grad(U8)), 3), laplacian_ratio_over_control=round(lh / max(1e-6, lc), 3))
    g["beyond_approved_resolution_rms"]["rendered"] = round(beyond(H8), 3)
    g["measured_before_the_mend_and_kept"] = ["laplacian_ratio_where_detail", "laplacian_ratio_where_enlarged_only", "gradient_ratio_where_detail"]
    del C8
    m["ground_exact"] = bool((H8[ground] == g8).all()) and not bool(mask8[ground].any())
    m["other_filters"] = h.other_filters(A8, alpha8, H8, U8)
    m["overshoot"] = h.overshoot(A8, alpha8, H8, mask8)
    h.softness(m, H8, tall)
    offg = (H8 != g8).any(axis=2)
    m["mask_rule"].update(mask_0_but_not_ground_px=int(((mask8 == 0) & offg).sum()), mask_over_0_and_exactly_ground_px=int(((mask8 > 0) & ~offg).sum()))
    # the mend record
    dry = J("finish_dry.json")[code]; wrt = J("finish_written.json")[code]
    ch = (H8 != old).any(axis=2)
    blk = lambda P: (P == 0).all(axis=2) & (U8.max(axis=2) > 8)
    fbox = [[max(0, int(x0 / h.K) - 1), max(0, int(y0 / h.K) - 1), int(x1 / h.K) + 2, int(y1 / h.K) + 2] for x0, y0, x1, y1 in boxes]
    rec = dict(rule="held solve", box=boxes[0], boxes=boxes, frame_boxes_with_one_px_margin=fbox,
               method="Inside the box, the band along the cut-out line is solved again from the plain enlargement toward the approved picture, each pixel held between the lowest and highest value the approved picture has within one frame pixel.",
               changed_px=int(ch.sum()), changed_outside_the_boxes_px=int((ch & ~hb).sum()), share_of_weapon_px=round(float(ch.sum()) / max(1, int((mask8 >= 128).sum())), 5),
               sha256_before=sha(before_file(code, pic)), sha256_after=sha(pic),
               plain_mask_same_as_before=sha(msk) == sha(before_file(code, msk)) if os.path.exists(before_file(code, msk)) else None,
               px_at_0_0_0_where_plain_is_over_8=dict(in_the_box_before=int((blk(old) & hb).sum()), in_the_box_after=int((blk(H8) & hb).sum()), elsewhere=int((blk(H8) & ~hb).sum())),
               lock_before=L0, lock_after=L1, places=[])
    assert rec["changed_px"] == wrt["changed_px"] and rec["changed_outside_the_boxes_px"] == 0 and rec["sha256_after"] == wrt["sha256"]
    for k in ("whole",):
        for q in ("mean", "p999", "largest", "px_over_12"):
            assert abs(L1[k][q] - dry["lock_after_held_solve"][k][q]) < 0.006, (k, q)
    for j, p in zip(mend_entries(code, "held solve"), dry["places"]):
        assert j["box"] == p["box"]
        x0, y0, x1, y1 = j["box"]
        rec["places"].append(dict(box=j["box"], frame_box=[int(x0 / h.K), int(y0 / h.K), int(np.ceil(x1 / h.K)), int(np.ceil(y1 / h.K))], what=j["what"], found_by=j["found_by"],
                                  band_px=p["band_px"], changed_px=p["changed_px"], changed_weapon_side_px=p["changed_weapon_side_px"], changed_ground_side_px=p["changed_ground_side_px"],
                                  largest_change=p["largest_change"], in_the_box_before=p["before"], in_the_box_after=p["after"]))
    rec["tried_and_not_taken"] = TRIED.get(code, [])
    rec["px_over_12_counted_exactly"], rec["px_at_exactly_12"] = EXACT[code]
    rec["px_over_12_counted_exactly_by"] = ("MEASURED by sweetheart_b_worker in whole numbers (25 x the reduced value is a whole number); STATED to the maker by the lead. "
                                            "The tool's own count in single precision, the same for all 19, is reduced_vs_approved.px_over_largest_limit.")
    m["edge_mend"] = rec
    m.pop("mend", None)
    m["files"]["picture_bytes"] = os.path.getsize(pic)
    sheet(code, m, U8, H8, old)
    return m


MEAN_NOTE = ("Each mean is summed in double precision (float64) over the weapon's frame pixels, per channel, the worst channel given. "
             "Until December 4, 2026 the tool summed them in single precision, which was off by up to 5 in the fourth decimal; the 99.9th percentile, the largest and the counts were not touched by that.")


def lock_again(code, write=False):
    """Any of the 19: the lock's numbers measured again on the picture in out/, in the working frame of hires.measure (BD201 turned).
    The means are summed in double precision. Everything else (99.9th, largest, counts, verdict) must come out as measures.json
    has it: if one moves, nothing is written and the move is returned. Returns a record for the table."""
    mp = os.path.join(h.OUT, code, "out", "measures.json"); m = json.load(open(mp))
    A8, alpha8, tall = h.load_weapon(code)
    pic, msk, cls = nb.files(code)
    turn = (lambda x: x) if tall else (lambda x: np.ascontiguousarray(x.transpose(1, 0, 2)))
    H8 = turn(h.rd(pic)); FH, FW = A8.shape[:2]
    assert H8.shape[:2] == (FH * 5 // 3, FW * 5 // 3)
    A = A8.astype(np.float32); wpn = alpha8 > 0
    dmap = lambda P8: np.abs(h.down(P8.astype(np.float32), (FW, FH)) - A)
    def num(dif, sel):
        dw = dif[sel]
        return dict(px=int(sel.sum()), mean=round(float(dw.mean(axis=0, dtype=np.float64).max()), 4), p999=round(float(np.percentile(dw, 99.9, axis=0).max()), 3),
                    largest=round(float(dw.max()), 2), px_over_12=int((dif.max(axis=2)[sel] > h.LOCK["max"]).sum()))
    dif = dmap(H8); dw = dif[wpn]
    mean64 = dw.mean(axis=0, dtype=np.float64); mean32 = dw.mean(axis=0); p999_c = np.percentile(dw, 99.9, axis=0); max_c = dw.max(axis=0)
    over = int(((dif.max(axis=2) * wpn) > h.LOCK["max"]).sum())
    r = m["reduced_vs_approved"]; lk = m["lock"]; moved = []
    new = dict(p999=[round(float(v), 3) for v in p999_c], max=[round(float(v), 2) for v in max_c], p999_worst=round(float(p999_c.max()), 3), max_worst=round(float(max_c.max()), 2),
               weapon_px=int(wpn.sum()), px_over_largest_limit=over)
    for k, v in new.items():
        if r.get(k, 0 if k == "px_over_largest_limit" else None) != v:
            moved.append((k, r.get(k), v))
    rec = dict(code=code, mean_in_measures_before=r["mean_worst"], mean_single_measured_now=round(float(mean32.max()), 4), mean_double=round(float(mean64.max()), 4),
               mean_double_unrounded=float(mean64.max()), p999=new["p999_worst"], largest=new["max_worst"], px_over_12=over, verdict_before="PASS" if lk["pass"] else "FAIL")
    r2 = dict(mean_abs=[round(float(v), 4) for v in mean64], mean_worst=round(float(mean64.max()), 4))
    mean_ok = r2["mean_worst"] <= h.LOCK["mean"]
    if mean_ok != lk["mean_ok"]:
        moved.append(("mean_ok", lk["mean_ok"], mean_ok))
    e = m.get("edge_mend") if code in MENDED else None
    if e:
        assert tall
        old = h.rd(before_file(code, pic)); fb = np.zeros((FH, FW), bool)
        for x0, y0, x1, y1 in [j["box"] for j in mend_entries(code, "held solve")]:
            fb[max(0, int(y0 / h.K) - 1):int(y1 / h.K) + 2, max(0, int(x0 / h.K) - 1):int(x1 / h.K) + 2] = True
        d0 = dmap(old); del old
        L = dict(lock_before={k: num(d0, s_) for k, s_ in (("whole", wpn), ("outside_the_box", wpn & ~fb), ("inside_the_box", wpn & fb))},
                 lock_after={k: num(dif, s_) for k, s_ in (("whole", wpn), ("outside_the_box", wpn & ~fb), ("inside_the_box", wpn & fb))})
        for ba in L:
            for part in L[ba]:
                for q in ("px", "p999", "largest", "px_over_12"):
                    if L[ba][part][q] != e[ba][part][q]:
                        moved.append((f"edge_mend.{ba}.{part}.{q}", e[ba][part][q], L[ba][part][q]))
                rec[f"{ba}.{part}"] = [e[ba][part]["mean"], L[ba][part]["mean"]]
        assert L["lock_after"]["whole"]["mean"] == r2["mean_worst"]
    rec["moved"] = moved
    if write and not moved:
        r.update(r2); r["mean_summed_in"] = MEAN_NOTE
        if e:
            for ba in L:
                for part in L[ba]:
                    e[ba][part]["mean"] = L[ba][part]["mean"]
        lk["mean_ok"] = mean_ok; lk["pass"] = all(v for k, v in lk.items() if k.endswith("_ok"))
        assert ("PASS" if lk["pass"] else "FAIL") == rec["verdict_before"]
        json.dump(m, open(mp, "w"), indent=1)
        rec["written"] = True
    return rec


def cmd_means(codes, write):
    """Test first (means_dry), then write (means): one weapon at a time."""
    out = []
    for code in codes:
        rec = lock_again(code, write=write); out.append(rec)
        print(f"{code}: mean in measures {rec['mean_in_measures_before']:.4f}; single now {rec['mean_single_measured_now']:.4f}; double {rec['mean_double']:.4f} ({rec['mean_double_unrounded']:.6f}); "
              f"99.9th {rec['p999']} largest {rec['largest']} over 12: {rec['px_over_12']}; {rec['verdict_before']}; moved: {rec['moved'] or 'nothing'}" + ("; WRITTEN" if rec.get("written") else ""), flush=True)
    name = "means_written.json" if write else "means_test.json"
    json.dump(out, open(os.path.join(h.OUT, name), "w"), indent=1)


def sheet(code, m, U8, H8, old8):
    """The details sheet of a mended picture, made again ONLY if one of its crops shows the mended box: the same six
    crops at the same places, same layout as hires.write_outputs. Crops that do not touch the box are the same pixels
    as before (checked against the old sheet). The old sheet is kept in work/before_final/."""
    from PIL import Image, ImageDraw
    import shutil
    od = os.path.join(h.OUT, code, "out"); name = h.weapon_name(code); scode, tag, word = h.shown(code)
    cw, ch, gap, lab, head = 500, 480, 16, 30, 70
    x0, y0, x1, y1 = m["edge_mend"]["box"]
    def part(c):
        a0, b0, a1, b1 = c["hires_box"]; w_, h_ = max(0, min(a1, x1) - max(a0, x0)), max(0, min(b1, y1) - max(b0, y0))
        return w_ * h_
    crops = m["crops"]; hit = [c["n"] for c in crops if part(c) > 0]
    m["edge_mend"]["sheet_crops_that_show_the_box"] = [dict(n=c["n"], hires_box=c["hires_box"], px_of_the_box_shown=part(c), share_of_the_box=round(part(c) / ((x1 - x0) * (y1 - y0)), 3),
                                                            px_that_differ_from_the_picture_before=int((H8[c["hires_box"][1]:c["hires_box"][3], c["hires_box"][0]:c["hires_box"][2]] != old8[c["hires_box"][1]:c["hires_box"][3], c["hires_box"][0]:c["hires_box"][2]]).any(axis=2).sum()))
                                                       for c in crops if part(c) > 0]
    if not hit:
        m["edge_mend"]["sheet"] = "not made again: no crop on it touches the mended box"
        return
    assert all(c["hires_box"][2] - c["hires_box"][0] == cw and c["hires_box"][3] - c["hires_box"][1] == ch for c in crops)
    cols, rows = 2, (len(crops) + 1) // 2; pw = 2 * cw + 6
    SW, SH = cols * pw + (cols + 1) * gap, head + rows * (ch + lab + gap)
    im = Image.new("RGB", (SW, SH), (34, 34, 34)); dr = ImageDraw.Draw(im)
    dr.text((gap, 8), f"{scode} {name}{tag}: details at full size (100 %)", font=h._font(28), fill=(235, 235, 235))
    dr.text((gap, 42), f"In each pair: left the {word} picture enlarged by 5/3, right the front view at rendered resolution", font=h._font(18), fill=(170, 170, 170))
    tiles = {}
    for i, c in enumerate(crops):
        x, y = c["hires_box"][:2]; kind = c["kind"]
        cc, rr = i % cols, i // cols; ox, oy = gap + cc * (pw + gap), head + rr * (ch + lab + gap)
        pair = np.full((ch, pw, 3), 34, np.uint8); pair[:, :cw] = U8[y:y + ch, x:x + cw]; pair[:, cw + 6:] = H8[y:y + ch, x:x + cw]
        im.paste(Image.fromarray(pair), (ox, oy + lab))
        fx0, fy0 = int(x / h.K), int(y / h.K)
        dr.text((ox, oy + 4), f"{i+1}. {kind}; frame x {fx0} to {int((x+cw)/h.K)}, y {fy0} to {int((y+ch)/h.K)}", font=h._font(18), fill=(210, 210, 210))
        tiles[c["n"]] = (ox, oy, pw, lab + ch)
        if c["n"] in hit:
            c["note"] = "Shows the mended box (this crop was made again after the mend; the other crops are the same pixels as before)."
        else:
            assert (H8[y:y + ch, x:x + cw] == old8[y:y + ch, x:x + cw]).all()
    olds = glob.glob(os.path.join(od, "*full-size details*.jpg")); assert len(olds) == 1
    keep = os.path.join(h.OUT, code, "work", "before_final"); os.makedirs(keep, exist_ok=True)
    if not os.path.exists(os.path.join(keep, os.path.basename(olds[0]))):
        shutil.copy2(olds[0], os.path.join(keep, os.path.basename(olds[0])))
    was = np.array(Image.open(os.path.join(keep, os.path.basename(olds[0]))).convert("RGB")).astype(np.int16)
    p = os.path.join(od, f"Fantasy RPG Weapon Pack 2 - {scode} {name} rendered resolution beside the {word} picture enlarged{tag}, full-size details - {SW}x{SH}.jpg")
    assert p == olds[0] and was.shape == (SH, SW, 3)
    for q in (92, 88, 84, 80):
        im.save(p, quality=q)
        if os.path.getsize(p) < 2.9e6:
            break
    assert SH <= 2100 and os.path.getsize(p) < 3e6
    now = np.array(Image.open(p).convert("RGB")).astype(np.int16); d = np.abs(now - was).max(axis=2)
    inhit = np.zeros(d.shape, bool)
    for n in hit:
        ox, oy, w_, h_ = tiles[n]; inhit[max(0, oy - 16):oy + h_ + 16, max(0, ox - 16):ox + w_ + 16] = True
    m["edge_mend"]["sheet"] = dict(made_again=True, crops_made_again=hit, jpeg_quality=q, old_sheet_kept="work/before_final/",
                                   decoded_px_that_differ_from_the_old_sheet_outside_those_crops=int((d[~inhit] > 0).sum()), largest_difference_outside_those_crops=int(d[~inhit].max()),
                                   decoded_px_that_differ_inside_those_crops=int((d[inhit] > 0).sum()))
    look = os.path.join(h.OUT, code, "look"); os.makedirs(look, exist_ok=True)
    arr = np.array(im)
    for n in hit:
        ox, oy, w_, h_ = tiles[n]
        Image.fromarray(arr[oy:oy + h_, ox:ox + w_]).save(os.path.join(look, f"{code}_look_mended_crop_{n}.jpg"), quality=93)
    m["files"]["sheet"] = os.path.basename(p); m["files"]["sheet_bytes"] = os.path.getsize(p)


# ----------------------------------------------------------------------------- measures for every weapon
def cmd_measures(code, words_only=False):
    """words_only: write the sentences and the named places again; measure nothing again (the picture's numbers stay as measured)."""
    od = os.path.join(h.OUT, code, "out"); mp = os.path.join(od, "measures.json")
    keep = os.path.join(h.OUT, code, "work", "before_final"); os.makedirs(keep, exist_ok=True)
    if not os.path.exists(os.path.join(keep, "measures.json")):
        import shutil; shutil.copy2(mp, os.path.join(keep, "measures.json"))
    m = json.load(open(mp))
    counts = J("ab_counts.json")
    if code not in counts:
        raise SystemExit(code + ": not in ab_counts.json yet")
    if code in MENDED and not words_only:
        m = remeasure(code, m)
        cl = counts[code]["lock"]
        assert abs(cl["largest"] - m["reduced_vs_approved"]["max_worst"]) < 0.006, "the count table was not made on the mended picture"
    if code in MENDED and words_only:
        m["edge_mend"]["tried_and_not_taken"] = TRIED.get(code, [])        # words: as they stand in this file now
    if code in MENDED:
        e = m["edge_mend"]; sc = e.get("sheet_crops_that_show_the_box") or []
        sh = glob.glob(os.path.join(od, "*full-size details*.jpg")); kf = os.path.join(keep, os.path.basename(sh[0]))
        same = os.path.exists(kf) and sha(sh[0]) == sha(kf)
        if isinstance(e["sheet"], dict):
            e["sheet"]["byte_for_byte_the_sheet_before"] = bool(same)
        for cr in m["crops"]:
            hc = [x for x in sc if x["n"] == cr["n"]]
            if hc and hc[0]["px_that_differ_from_the_picture_before"] == 0 and same:
                cr["note"] = f"Shows {hc[0]['share_of_the_box']*100:.0f} % of the mended box, a part where no pixel was changed: this crop shows what it showed before the mend."
            elif hc:
                cr["note"] = "Shows the mended box (this crop was made again after the mend; the other crops are the same pixels as before)."
    c = dict(counts[code]); c.pop("lock", None)
    c["sentence"] = SENTENCE; c["test_of_record"] = KIND
    le = lower_end(code)
    if le:
        c["lower_end"] = le
    else:
        c.pop("lower_end", None)
    m["edge_specks_counted_not_mended"] = c
    named = [dict(box=j["box"], what=j["what"], found_by=j.get("found_by", "")) for j in mend_entries(code, "named, not mended")] + NAMED.get(code, [])
    if named:
        m["named_not_mended"] = named
    else:
        m.pop("named_not_mended", None)
    w = J("mask_mend_written.json").get(code)
    if w and not words_only:
        pic, msk, cls = nb.files(code)
        assert sha(msk) == w["sha256"] and sha(pic) == w["picture_sha256"]
        j = mend_entries(code, "masks only")[0]
        m["mask_mend"] = dict(box=j["box"], what=j["what"], found_by=j["found_by"], **{k: w[k] for k in ("changed_px", "changed_outside_boxes_px", "raised_px", "lowered_px", "mask_0_where_picture_is_not_ground_px",
                              "reduced_against_the_cover_before", "reduced_against_the_cover_after", "sha256_before", "sha256")})
        t = J("mask_mend_try.json").get(code, {}).get("outline mask", {})
        m["mask_mend"].update({k: t[k] for k in ("slit_px_in_boxes_before", "slit_px_in_boxes_after", "ridge_px_in_boxes_before", "ridge_px_in_boxes_after", "largest_dev_in_box_before", "largest_dev_in_box_after") if k in t})
        m["files"]["mask_bytes"] = os.path.getsize(msk)
    json.dump(m, open(mp, "w"), indent=1)
    r = m["reduced_vs_approved"]
    print(f"{code}: measures.json written; lock {'PASS' if m['lock']['pass'] else 'FAIL'} {r['mean_worst']:.4f} / {r['p999_worst']:.3f} / {r['max_worst']:.2f} / {r.get('px_over_largest_limit', 0)} px over 12"
          + (f"; mended, {m['edge_mend']['changed_px']} px; inside {m['edge_mend']['lock_after']['inside_the_box']}; outside {m['edge_mend']['lock_after']['outside_the_box']}; sheet: {m['edge_mend']['sheet']}; crops {m['edge_mend']['sheet_crops_that_show_the_box']}" if code in MENDED else "") + (f"; named places {len(named)}" if named else ""), flush=True)


# ----------------------------------------------------------------------------- the closed mask (closed.py, trickster_b_worker)
def cmd_closed(code, write=True):
    import closed as cl
    pic, msk, cls = nb.files(code)
    plain = cv2.imread(msk, cv2.IMREAD_UNCHANGED); assert plain.ndim == 2 and plain.dtype == np.uint8
    H8 = h.rd(pic); ground = (H8 == g8).all(axis=2); del H8
    closed, facts = cl.closed_from_plain(plain, ground=ground)
    od = os.path.join(h.OUT, code, "out"); mp = os.path.join(od, "measures.json")
    if write:
        import shutil
        keep = os.path.join(h.OUT, code, "work", "before_final"); os.makedirs(keep, exist_ok=True)
        for f_ in (cls, mp):                                         # the old closed mask and the old measures.json are kept
            if not os.path.exists(os.path.join(keep, os.path.basename(f_))):
                shutil.copy2(f_, os.path.join(keep, os.path.basename(f_)))
        sp, sm = sha(pic), sha(msk)
        h.wr(cls, closed)
        tr = J(os.path.join("tries", "closed_trial", "trial.json")).get(code)
        assert tr and tr["compare"]["px_that_differ"] == 0 and sha(cls) == tr["compare"]["sha256"] == tr["compare"]["theirs_sha256"], "not the file of the trial"
        back = cv2.imread(cls, cv2.IMREAD_UNCHANGED)
        on_file = cl.count(plain, back, ground)
        same = bool((back == closed).all()) and all(on_file[k] == facts[k] for k in on_file)
        assert same and sha(pic) == sp and sha(msk) == sm
        facts.update(counted_on_the_file_read_back=same, sha256=sha(cls), plain_mask_sha256=sm)
        m = json.load(open(mp))
        if "pinholes_before_after" in m["closed_mask"]:               # frame-size counts on the approved cut-out, made by the build; kept under their own key
            m["approved_outline_edge"] = dict(pinholes_6_or_under=m["closed_mask"]["pinholes_before_after"][0], specks_6_or_under=m["closed_mask"]["specks_before_after"][0])
        assert "approved_outline_edge" in m
        m["closed_mask"] = dict(file=os.path.basename(cls), **facts)
        m["mask_rule"].update(closed_mask_px_raised_from_0_to_1=0,    # the closed mask has no such step of its own: it is the plain mask plus raised pixels
                              closed_mask_0_but_not_ground_px=facts["closed_0_but_not_ground_px"])
        json.dump(m, open(mp, "w"), indent=1)
    else:
        p = os.path.join(h.OUT, "closed_dry.json"); o = json.load(open(p)) if os.path.exists(p) else {}
        o[code] = facts; json.dump(o, open(p, "w"), indent=1)
    hh = facts["holes"]
    print(f"{code} closed mask {'WRITTEN' if write else 'dry'}: raised {facts['px_raised']} px in {facts['places_raised']} places, lower than plain {facts['px_lower_than_plain']}, real openings {hh['real_openings_before']} > {hh['real_openings_after']}, "
          f"rule holds {facts['real_openings_rule_holds']}, slits {hh['slits_before']} > {hh['slits_after']}, thin holes kept {len(hh['thin_holes_kept_by_the_rule'])}, raised on exact ground {facts['raised_px_on_exact_ground']}, closed 0 but not ground {facts['closed_0_but_not_ground_px']}", flush=True)


def cmd_closed_trial(code):
    """The closed mask made by the very code path of cmd_closed, but written into tries/closed_trial/<CODE>/ and
    compared, pixel for pixel, with trickster_b_worker's own file in second/closedcheck/<CODE>/. Nothing in out/."""
    import closed as cl, time
    while int(open("/proc/meminfo").read().split("MemAvailable:")[1].split()[0]) < 1400000:      # other workers' jobs share the machine
        time.sleep(5)
    pic, msk, cls = nb.files(code)
    plain = cv2.imread(msk, cv2.IMREAD_UNCHANGED); assert plain.ndim == 2 and plain.dtype == np.uint8
    H8 = h.rd(pic); ground = (H8 == g8).all(axis=2); del H8
    closed, facts = cl.closed_from_plain(plain, ground=ground)
    td = os.path.join(h.OUT, "tries", "closed_trial", code); os.makedirs(td, exist_ok=True)
    p = os.path.join(td, os.path.basename(cls)); h.wr(p, closed)
    back = cv2.imread(p, cv2.IMREAD_UNCHANGED); on_file = cl.count(plain, back, ground)
    same = bool((back == closed).all()) and all(on_file[k] == facts[k] for k in on_file)
    theirs_p = os.path.join(h.OUT, "second", "closedcheck", code, os.path.basename(cls))
    res = dict(code=code, trial=p, sha256=sha(p), plain_mask_sha256=sha(msk), counted_on_the_file_read_back=same, closed_py_sha256=sha(cl.__file__))
    if os.path.exists(theirs_p):
        t = cv2.imread(theirs_p, cv2.IMREAD_UNCHANGED); d = t != back
        res.update(theirs=theirs_p, theirs_sha256=sha(theirs_p), same_size=t.shape == back.shape, px_that_differ=int(d.sum()))
        if d.any():
            ys, xs = np.nonzero(d); res["differ_box"] = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
            res["differ_mine_higher_px"] = int((back > t).sum()); res["differ_theirs_higher_px"] = int((t > back).sum())
        tf = os.path.join(os.path.dirname(theirs_p), "facts.json")
        if os.path.exists(tf):
            tfj = json.load(open(tf)); tfj = tfj.get(code, tfj)
            res["facts_keys_that_differ"] = sorted(k for k in facts if k in tfj and json.dumps(tfj[k], sort_keys=True) != json.dumps(facts[k], sort_keys=True))
            res["facts_keys_only_mine"] = sorted(set(facts) - set(tfj)); res["facts_keys_only_theirs"] = sorted(set(tfj) - set(facts))
    else:
        res["theirs"] = None
    fp = os.path.join(h.OUT, "tries", "closed_trial", "trial.json"); o = json.load(open(fp)) if os.path.exists(fp) else {}
    o[code] = dict(compare=res, facts=facts); json.dump(o, open(fp, "w"), indent=1)
    hh = facts["holes"]
    print(f"{code} trial: differ from trickster_b's file {res.get('px_that_differ')} px {res.get('differ_box', '')}; raised {facts['px_raised']} in {facts['places_raised']} places, lower {facts['px_lower_than_plain']}, "
          f"real openings {hh['real_openings_before']} > {hh['real_openings_after']}, rule {facts['real_openings_rule_holds']}, thin kept {[(q['box'], q['px_before']) for q in hh['thin_holes_kept_by_the_rule']]}, "
          f"0 but not ground {facts['closed_0_but_not_ground_px']}, read back same {same}, facts differ {res.get('facts_keys_that_differ')}", flush=True)


ORDER = ("BD77", "BD140", "BD191", "BD195A", "BD195B", "BD197", "BD201", "SW127", "SW184", "SW187", "SW190", "SW216", "SW218", "TR54", "TR94", "TR157", "TR251", "TR284", "TR287")


def cmd_table():
    """One table file for the lead from ab_counts.json: mw/hires/ab_counts_table.md. Counts only."""
    d = J("ab_counts.json"); miss = [c for c in ORDER if c not in d]
    bx = lambda q: f"{q['box']} {q['px']} px" if q else "none"
    L = ["# Edge specks, counted, not mended: all 19 fronts", "",
         "MEASURED by `mw/hires/tools/ab.py counts` on the files in `out/` as they are now (SW127, BD77, TR94 after the held solve; BD195A and BD195B with the mended mask strip). Counts only; nothing was changed.",
         "Boxes are [x0, y0, x1, y1] in the pixels of the file. \"Plain\" = the approved picture enlarged by INTER_LANCZOS4. A cluster = pixels joined within a 41 px reach." + (f" NOT YET COUNTED: {miss}." if miss else ""), "",
         "## 1. Ground-side specks", "",
         "Narrow test: a pixel of the true outside (ground joined edge to edge) with mask value 0 or 1 of 255, more than T levels outside the span ground..plain at that pixel AND more than T beyond anything the approved picture has within one frame pixel.",
         "Wide test: the same without the mask limit, at every mask value under half cover (128). \"Sentence\" = is the lead's sentence \"They lie on mask value 1 of 255 or just above\" borne out (95 % or more of the wide count over 10 at mask value 8 or less)?", "",
         "| Weapon | narrow over 10 | over 30 | at mask 0 | at mask 1 | paler than plain (of over 10) | largest | wide over 10 | wide over 30 | wide over 10: share at mask 1 or less | at 8 or less | wide over 30: share at 8 or less | Sentence |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in ORDER:
        if c in miss:
            continue
        g = d[c]["ground_side_specks"]; w = g["same_test_at_any_mask_value_under_half_cover"]
        L.append(f"| {c} | {g['over_10']:,} | {g['over_30']} | {g['over_10_at_mask_0']} | {g['over_10_at_mask_1']:,} | {g['over_10_paler_than_plain']:,} | {g['largest']} | {w['over_10']:,} | {w['over_30']} | "
                 f"{w['over_10_share_at_mask_1_or_less']*100:.1f} % | {w['over_10_share_at_mask_8_or_less']*100:.1f} % | {w['over_30_share_at_mask_8_or_less']*100:.1f} % | {'yes' if w['over_10_share_at_mask_8_or_less'] >= 0.95 else 'NO'} |")
    L += ["", "## 2. Where they sit (narrow test)", "",
          "| Weapon | largest cluster over 10 | clusters over 30 | largest clusters over 30 | most over 30 in one 41 px window | that window | px at 0,0,0 that plain has not, within 20 px of the largest over-30 cluster |",
          "|---|---|---|---|---|---|---|"]
    for c in ORDER:
        if c in miss:
            continue
        g = d[c]["ground_side_specks"]; cl = g["largest_clusters_over_30"]
        L.append(f"| {c} | {bx(g.get('largest_cluster_over_10'))} | {g['clusters_over_30']} | {'; '.join(bx(q) for q in cl[:3]) or 'none'} | {g['most_over_30_in_one_41_px_window']} | {g.get('that_window') or ''} | "
                 f"{cl[0]['px_at_0_0_0_that_plain_has_not_within_20_px'] if cl else ''} |")
    L += ["", "## 3. Weapon side, black pixels, the lock", "",
          "Weapon side: pixels within 2 px inside the half-cover line more than 60 / 40 levels from plain. This count alone is NOT the test for \"of the kind that was mended\": it also counts clean sharpened lines.",
          "The test of record is the pair: pale specks over 30 together with pixels at 0,0,0 that plain has not, at the same edge. Lock = mean / 99.9th / largest / frame px over 12, whole weapon.", "",
          "| Weapon | over 60 | over 40 | clusters over 40 | largest cluster over 40 | most over 40 in one 41 px window | px at 0,0,0 that plain has not (whole picture) | lock |",
          "|---|---|---|---|---|---|---|---|"]
    for c in ORDER:
        if c in miss:
            continue
        w = d[c]["weapon_side"]; k = d[c]["lock"]; cl = w["largest_clusters_over_40"]
        L.append(f"| {c} | {w['over_60']} | {w['over_40']} | {w['clusters_over_40']} | {bx(cl[0]) if cl else 'none'} | {w['most_over_40_in_one_41_px_window']} | {d[c].get('px_at_0_0_0_that_plain_has_not', '')} | "
                 f"{k['mean']:.4f} / {k['p999']:.2f} / {k['largest']:.2f} / {k['px_over_12']} |")
    L += ["", "## 4. The plain outline mask against the cover enlarged plainly (bicubic)", "",
          "Slit = mask under half cover where the enlarged cover is over it; ridge = the other way round. The class of BD195's mended strip.", "",
          "| Weapon | slit px | groups | of 10 px or more | longest slit | ridge px | groups | of 10 px or more | longest ridge |", "|---|---|---|---|---|---|---|---|---|"]
    for c in ORDER:
        if c in miss:
            continue
        k = d[c]["mask"]; a, b = k["slit"], k["ridge"]
        L.append(f"| {c} | {a['px']:,} | {a['groups']:,} | {a['groups_of_10_px_or_more']} | {bx(a['largest'][0]) if a['largest'] else 'none'} | {b['px']:,} | {b['groups']:,} | {b['groups_of_10_px_or_more']} | {bx(b['largest'][0]) if b['largest'] else 'none'} |")
    bf = dict(J("ab_counts_before_mend.json")); fr = J("ab_counts_first_run.json")
    if "TR94" in fr and "TR94" not in bf:
        bf["TR94"] = fr["TR94"]                    # the first run was made before TR94's mend
    bf = {c: v for c, v in bf.items() if c in MENDED}
    if bf:
        L += ["", "## 5. The mended weapons before their mend (same count, on the files before)", "",
              "| Weapon | narrow over 10 | over 30 | weapon side over 60 | over 40 | lock |", "|---|---|---|---|---|---|"]
        for c in ORDER:
            if c in bf and "ground_side_specks" in bf[c]:
                g, w, k = bf[c]["ground_side_specks"], bf[c]["weapon_side"], bf[c]["lock"]
                L.append(f"| {c} | {g['over_10']:,} | {g['over_30']} | {w['over_60']} | {w['over_40']} | {k['mean']:.4f} / {k['p999']:.2f} / {k['largest']:.2f} / {k['px_over_12']} |")
    L.append("")
    open(os.path.join(h.OUT, "ab_counts_table.md"), "w").write("\n".join(L))
    print("\n".join(L))


def cmd_prove():
    want = {}
    for l in open(os.path.join(h.OUT, "second", "mendcheck", "before", "SHA256SUMS.txt")):
        l = l.rstrip("\n")
        if l.strip():
            s, n = l.split(None, 1); want[n.lstrip("*")] = s
    out = dict(same=[], differ=[])
    for n, s in sorted(want.items()):
        if not n.endswith(".png"):
            continue
        code = n.split("/")[0]; p = os.path.join(h.OUT, code, "out", os.path.basename(n))
        kind = "picture" if "rendered resolution" in n else "closed mask" if "closed for tracing" in n else "plain mask"
        (out["same"] if sha(p) == s else out["differ"]).append(f"{code} {kind}")
    for kind in ("picture", "plain mask", "closed mask"):
        print(f"{kind}: same as before {sum(1 for v in out['same'] if v.endswith(kind))}, differ {[v.split()[0] for v in out['differ'] if v.endswith(kind)]}", flush=True)
    json.dump(out, open(os.path.join(h.OUT, "final_prove.json"), "w"), indent=1)


# ----------------------------------------------------------------------------- lines for the notes (called by hires.cmd_notes)
def _lk(n):
    return f"{n['mean']:.4f} / {n['p999']:.2f} / {n['largest']:.2f} / {n['px_over_12']}"


def held(m):
    return (m.get("edge_mend") or {}).get("rule") == "held solve"


def lock_lines(code, m):
    """For a picture mended by the held solve: where the pixels over the limit for "largest" lie now, and why, as the state is NOW."""
    e = m["edge_mend"]; a, b = e["lock_after"], e["lock_before"]; r = m["reduced_vs_approved"]
    pl = r["places_over_largest_limit"]; pin = [p for p in pl if p["in_the_mended_box"]]; pout = [p for p in pl if not p["in_the_mended_box"]]
    fmt = lambda ps: "; ".join(f"{p['box']} ({p['px']} px, up to {p['largest']})" for p in ps)
    L = [f"- The {r['px_over_largest_limit']} pixels over the limit for the largest difference (frame boxes): {a['inside_the_box']['px_over_12']} lie inside the mended box {e['box']} (in frame pixels, with one frame pixel of margin: {e['frame_boxes_with_one_px_margin'][0]}), in {len(pin)} place(s): {fmt(pin)}; "
         + (f"{a['outside_the_box']['px_over_12']} lie outside it: {fmt(pout)}." if pout else f"none lies outside it (largest outside {a['outside_the_box']['largest']:.2f}).")]
    w = J("why_largest.json").get(code)
    t = (f"- Why \"largest\" fails, as the picture is now. Before the mend {b['whole']['px_over_12']} pixels were over the limit (largest {b['whole']['largest']:.2f}): {b['inside_the_box']['px_over_12']} at this very edge, inside the box, and {b['outside_the_box']['px_over_12']} outside it. ")
    if w:
        x0, y0, x1, y1 = e["frame_boxes_with_one_px_margin"][0]
        out = [q for q in w["pixels"] if not (x0 <= q["frame_xy"][0] < x1 and y0 <= q["frame_xy"][1] < y1)]
        assert len(w["pixels"]) == b["whole"]["px_over_12"] and len(out) == b["outside_the_box"]["px_over_12"]
        t += (f"Measured per failing pixel before the mend (`mw/hires/tools/why_largest.py`, numbers in `mw/hires/why_largest.json`): the best any picture with values 0 to 255 and flat ground could reach for this weapon, as it was built, was {w['largest_best_possible_as_built']:.1f}; still over the limit. ")
    t += (f"After the mend {a['inside_the_box']['px_over_12']} pixels inside the box are over the limit (largest {a['inside_the_box']['largest']:.2f}), on purpose: the lock step that came closer to the approved picture there is what made the black saw-tooth and the pale dots. "
          "The held solve keeps that edge inside the approved picture's own values, and such a picture does not give a hard cut-out edge back within 12 levels. "
          "So inside the box the picture now is NOT the closest that can be reached; it is the one that looks like the approved edge. ")
    if a["outside_the_box"]["px_over_12"]:
        t += f"Outside the box {a['outside_the_box']['px_over_12']} pixels are over the limit (largest {a['outside_the_box']['largest']:.2f}), the same as before the mend"
        if w:
            kinds = sorted(set(q["kind"] for q in out))
            t += " (" + "; ".join(f"frame pixel {q['frame_xy']} {q['now']:.2f}, kind \"{q['kind']}\", best possible as built {q['best_possible']['as_built']:.1f}" for q in out) + ")"
        t += ". "
    else:
        t += f"Outside the box no pixel is over the limit (largest {a['outside_the_box']['largest']:.2f}), as before the mend. "
    t += "The limit is not changed and this stays a FAIL, on largest only."
    x = (f"- The count of {r['px_over_largest_limit']} is the tool's own, in single precision, the same way for all 19. Counted exactly in whole numbers by the mend's checker (sweetheart_b_worker; 25 times the reduced value is a whole number): "
         f"{e['px_over_12_counted_exactly']} pixels over 12, and {e['px_at_exactly_12']} standing at exactly 12.00, which single precision puts a hair over or under. "
         f"To keep the two counts apart: by the tool {r['px_over_largest_limit']} = {a['inside_the_box']['px_over_12']} in the mended box + {a['outside_the_box']['px_over_12']} outside it; "
         f"counted exactly {e['px_over_12_counted_exactly']} = {e['px_over_12_counted_exactly'] - a['outside_the_box']['px_over_12']} + {a['outside_the_box']['px_over_12']}"
         + (f" (the {a['outside_the_box']['px_over_12']} outside are at the rose-gold tip, the same before and after the mend, largest {a['outside_the_box']['largest']:.2f})." if code == "SW127" else "."))
    return L + [t, x]


def fail_plain(code, m):
    """BD195A / BD195B: one plain line (ordered by the lead) that the picture fails "largest" and that nothing was mended there."""
    if code not in ("BD195A", "BD195B") or m["lock"]["pass"]:
        return []
    r = m["reduced_vs_approved"]; pl = r["places_over_largest_limit"]; w = J("why_largest.json").get(code, {})
    edge = [p for p in pl if p["on_outline"]]
    return [f"- Said plainly: this picture FAILS \"largest\" ({r['px_over_largest_limit']} pixels over 12, largest {r['max_worst']:.2f}). "
            + ("None of them is at the cut-out line" if not edge else f"{sum(p['px'] for p in edge)} of them are at the cut-out line")
            + ": they are small bright glints on dark metal inside the staff (what they are: STATED by the lead). "
            + (f"The best any picture can reach for this weapon as built is {w['largest_best_possible_as_built']:.2f} (`mw/hires/why_largest.json`). " if w else "")
            + "Nothing was mended there. Not approved: made ahead of Brandon's pick, from a source picture that is not in `references/approved`."]


def mend_lines(code, m):
    e = m.get("edge_mend") if held(m) else None; L = []
    if e:
        L += ["", "## Mended after the second look (MEASURED)", ""]
        z = e["px_at_0_0_0_where_plain_is_over_8"]
        for n, j in enumerate(e["places"], 1):
            b, a = j["in_the_box_before"], j["in_the_box_after"]
            L.append(f"{n}. Box {j['box']} in the pixels of this picture (frame box {j['frame_box']}). {j['what']} Found by {j['found_by']}.")
            L.append("   - What the held solve is: inside the box, a band along the cut-out line (full up to 2.0 px either side of the half-cover line of the outline mask, fading out at 3.5 px, and over the last 6 px to the box border) "
                     "is solved again from the plain enlargement, in ten passes that pull the reduced picture toward the approved one. In every pass each band pixel is held, per channel, between the lowest and the highest value the approved picture has "
                     "within one frame pixel (3 x 3), so nothing in the band is blacker or paler than the approved picture is there, and exact ground under mask 0 stays exact ground.")
            L.append(f"   - Band {j['band_px']:,} px. Changed {j['changed_px']:,} px ({j['changed_weapon_side_px']:,} at half cover or more, {j['changed_ground_side_px']:,} under it), by up to {j['largest_change']} levels; "
                     f"that is {e['share_of_weapon_px']*100:.2f} % of the weapon's pixels.")
            if e.get("sheet_crops_that_show_the_box"):
                sc = e["sheet_crops_that_show_the_box"]; t = "   - On the details sheet: " + "; ".join(f"crop {c['n']} shows {c['share_of_the_box']*100:.0f} % of the box" for c in sc) + ". "
                if e["sheet"].get("byte_for_byte_the_sheet_before"):
                    t += "No pixel was changed in the part it shows, so the sheet, made again, is byte for byte the file it was. To see the mend: `mw/hires/" + code + "/look/" + code + "_look_mend_now_1.jpg` to `_3.jpg` (rows: before, now, plain enlargement; 5 times size)."
                else:
                    t += ("The sheet was made again for that crop only; its other crops are the same pixels as before (the sheet before is kept in `mw/hires/" + code + "/work/before_final/`). "
                          "Closer: `mw/hires/" + code + "/look/" + code + "_look_mend_now_1.jpg` to `_3.jpg` (rows: before, now, plain enlargement; 5 times size).")
                L.append(t)
            else:
                L.append("   - On the details sheet: no crop touches the box, so the sheet is the file it was. To see the mend: `mw/hires/" + code + "/look/" + code + "_look_mend_now_1.jpg` to `_3.jpg` (rows: before, now, plain enlargement; 5 times size).")
            L.append(f"   - In the box, before then after: ground-side pixels beyond the approved picture's values within one frame pixel by more than 10 levels: {b['ground_side_beyond_approved_local_range_over_10']} then {a['ground_side_beyond_approved_local_range_over_10']}; "
                     f"by more than 30: {b['ground_side_beyond_approved_local_range_over_30']} then {a['ground_side_beyond_approved_local_range_over_30']}; "
                     f"weapon-side pixels within 2 px of the line more than 40 levels from the plain enlargement: {b['weapon_side_within_2_px_from_plain_over_40']} then {a['weapon_side_within_2_px_from_plain_over_40']}; "
                     f"pixels at 0,0,0 where the plain enlargement is over 8: {z['in_the_box_before']} then {z['in_the_box_after']}" + (f" ({z['elsewhere']} more lie elsewhere in the picture, not touched)" if z['elsewhere'] else "") + ".")
        a, b = e["lock_after"], e["lock_before"]
        L.append(f"- The lock, mean / 99.9th percentile / largest / frame pixels over 12 (limits {h.LOCK['mean']} / {h.LOCK['p999']} / {h.LOCK['max']:.0f}; not changed). "
                 f"Inside the box (the weapon's frame pixels under it, one frame pixel of margin), before: {_lk(b['inside_the_box'])}; after: {_lk(a['inside_the_box'])}. "
                 f"Outside the box, before: {_lk(b['outside_the_box'])}; after: {_lk(a['outside_the_box'])}. "
                 f"Whole weapon, before: {_lk(b['whole'])}; after: {_lk(a['whole'])}.")
        L.append(f"- Outside the box not one pixel differs from the file before the mend (MEASURED: {e['changed_outside_the_boxes_px']} pixels differ outside; the file before is kept in `mw/hires/{code}/work/before_mend/`, "
                 f"sha256 before {e['sha256_before']}, after {e['sha256_after']}). The plain outline mask is byte for byte the same.")
        if e.get("tried_and_not_taken"):
            L.append("- Tried and not taken (MEASURED at the time; lock as mean / 99.9th / largest / px over 12; the mean of each trial's result was summed in single precision then "
                     "and was not measured again, so it can be off in the fourth decimal: the 19 means of the lock moved by 0 to 5 in that digit when summed in double precision. "
                     "A mean before an arrow is the picture before the mend, in double precision):")
            L += ["   - " + t for t in e["tried_and_not_taken"]]
    w = m.get("mask_mend")
    if w:
        t0, t1 = w["reduced_against_the_cover_before"], w["reduced_against_the_cover_after"]
        L += ["", "## Mended after the second look: one strip of the plain outline mask (MEASURED)", "",
              f"- Box {w['box']} in the pixels of the mask. {w['what']} Found by {w['found_by']}.",
              "- Why the mask had it and the cover has not: the mask is not taken from the picture's colours. It is the final picture's cover enlarged (bicubic) and then pushed, in 8 passes, until reducing it gives the cover back. "
              "Where the cover steps from about half to full within one frame pixel that push overshoots: it digs a slit one pixel wide just under half cover and leaves a ridge beside it. The same kind of ringing as the counted edge specks.",
              f"- The mend, in this box only: wherever the mask and the plainly enlarged cover lie on different sides of half cover, the mask takes the enlarged cover's value. {w['changed_px']} px changed ({w['raised_px']} raised, {w['lowered_px']} lowered), "
              f"{w['changed_outside_boxes_px']} outside the box. Slit pixels in the box {w.get('slit_px_in_boxes_before', '?')} then {w.get('slit_px_in_boxes_after', '?')}; ridge pixels {w.get('ridge_px_in_boxes_before', '?')} then {w.get('ridge_px_in_boxes_after', '?')}.",
              f"- Reduced against the cover, before then after: intersection over union {t0['iou']:.6f} then {t1['iou']:.6f}; pixels just under half cover {t0['flips']} then {t1['flips']}; bitten {t0['bitten']} then {t1['bitten']}; "
              f"largest difference in the box {w.get('largest_dev_in_box_before', 0):.3f} then {w.get('largest_dev_in_box_after', 0):.3f} of full cover (whole mask {t0['largest_dev']:.3f} then {t1['largest_dev']:.3f}). "
              f"Mask 0 where the picture is not ground: {w['mask_0_where_picture_is_not_ground_px']}. The picture is byte for byte the same.",
              "- The same slits and ridges are counted over the whole mask below; only this strip was seen as a fault and mended."]
    return L


def specks_lines(m):
    c = m.get("edge_specks_counted_not_mended")
    if not c:
        return []
    g, w, mk, wd = c["ground_side_specks"], c["weapon_side"], c["mask"], c["ground_side_specks"]["same_test_at_any_mask_value_under_half_cover"]
    box = lambda q: f"box {q['box']}, {q['px']} px"
    L = ["", "## Edge specks, counted, not mended (MEASURED)", "",
         "- Counted on this file by `mw/hires/tools/ab.py counts`. The count changes nothing. Boxes are in the pixels of this picture. A cluster is pixels joined within a 41 px reach.",
         f"- Ground-side specks: {g['over_10']:,} pixels more than 10 levels off, {g['over_30']:,} more than 30 (largest {g['largest']}). The test: a pixel of the true outside (ground joined edge to edge, more than 600 px) "
         "with mask value 0 or 1 of 255 that is that far outside the span between exact ground and the plain enlargement at that pixel, and also that far beyond anything the approved picture has within one frame pixel. "
         f"At mask value 0: {g['over_10_at_mask_0']}; at mask value 1: {g['over_10_at_mask_1']:,}. Paler than the plain enlargement: {g['over_10_paler_than_plain']:,} of the {g['over_10']:,}; the rest are darker.",
         "- Largest cluster over 10: " + (box(g["largest_cluster_over_10"]) if g.get("largest_cluster_over_10") else "none") + ". Over 30: "
         + ("; ".join(box(q) for q in g["largest_clusters_over_30"]) if g["largest_clusters_over_30"] else "none") + f". Most over 30 in any one 41 px window: {g['most_over_30_in_one_41_px_window']}."]
    s8, s1 = wd["over_10_share_at_mask_8_or_less"], wd["over_10_share_at_mask_1_or_less"]
    L.append(f"- The pixels of this count lie on mask value 0 or 1 of 255, all of them: the test looks nowhere else. With the mask used as cover a pixel at mask value 1 shows with 1/255 of its weight; "
             f"the farthest of them ({g['largest']} levels off) moves a composite by {g['largest'] / 255:.2f} of a level. They do not show.")
    t = (f"- The same test at every mask value under half cover (128): {wd['over_10']:,} pixels over 10 ({wd['over_30']:,} over 30); {s1*100:.1f} % of them at mask value 1 or less, {s8*100:.1f} % at 8 or less"
         + (f"; of those over 30, {wd['over_30_share_at_mask_8_or_less']*100:.1f} % at 8 or less. " if wd["over_30"] else ". "))
    if s8 >= 0.95:
        t += "They lie on mask value 1 of 255 or just above; with the mask used as cover they do not show."
    else:
        t += (f"So \"they lie on mask value 1 of 255 or just above\" holds for the count above, not for this wider one: {100 - s8*100:.1f} % of it sits at mask values 9 to 127, on the soft edge itself, "
              "where the picture's edge is sharper than the plain enlargement (see the overshoot line under \"What was gained\"). With the mask used as cover such a pixel shows by its mask value's share. "
              "Not looked at one by one: what they look like is UNKNOWN beyond the looks recorded in these notes.")
    L.append(t)
    L.append(f"- Weapon side, within 2 px inside the half-cover line ({w['band_px']:,} px): pixels more than 60 levels from the plain enlargement: {w['over_60']}; more than 40: {w['over_40']}, in {w['clusters_over_40']} clusters. "
             + ("Largest clusters over 40: " + "; ".join(box(q) for q in w["largest_clusters_over_40"]) + f". Most in any one 41 px window: {w['most_over_40_in_one_41_px_window']}." if w["largest_clusters_over_40"] else "No cluster."))
    L.append(f"- Pixels at 0,0,0 where the plain enlargement is not 0,0,0, whole picture: {c.get('px_at_0_0_0_that_plain_has_not', 0):,} (this counts every such pixel, also inside dark parts where the plain enlargement is 1 to 8).")
    L.append(f"- Outline mask against the cover enlarged plainly (bicubic): slits (mask under half cover where the enlarged cover is over it) {mk['slit']['px']:,} px in {mk['slit']['groups']:,} groups, {mk['slit']['groups_of_10_px_or_more']} of 10 px or more; "
             f"ridges (the other way round) {mk['ridge']['px']:,} px in {mk['ridge']['groups']:,} groups, {mk['ridge']['groups_of_10_px_or_more']} of 10 px or more. "
             + ("Longest slits: " + "; ".join(box(q) for q in mk["slit"]["largest"][:3]) + ". " if mk["slit"]["largest"] else "")
             + ("Longest ridges: " + "; ".join(box(q) for q in mk["ridge"]["largest"][:3]) + "." if mk["ridge"]["largest"] else ""))
    L.append("- " + c["sentence"])
    if c.get("lower_end"):
        L.append("- " + c["lower_end"]["text"])
    L.append("- " + c["test_of_record"])
    nm = m.get("named_not_mended")
    if nm:
        L += ["", "## Named places, not mended", ""]
        for n, j in enumerate(nm, 1):
            L.append(f"{n}. Box {j['box']} in the pixels of this picture. {j['what']}" + (f" Found by {j['found_by']}." if j.get("found_by") else ""))
    return L


def mask_lines(code, m):
    """The outline masks section. The "Extra file" sentence is trickster_b_worker's (second/closedcheck/DROP_IN.md), word for word but for
    "gaps of one or two pixels" (was "one-pixel gaps"), changed on the lead's order: the rule also shuts two-pixel gaps (package checker, report_C.md part f)."""
    cm, mr = m["closed_mask"], m["mask_rule"]
    assert cm.get("made_by"), "the closed mask in out/ is not closed.py's yet"
    h_, q = cm["holes"], cm["pieces"]; ao = m["approved_outline_edge"]
    bx = lambda s_: f"box {s_['box'][0]},{s_['box'][1]}-{s_['box'][2]},{s_['box'][3]}"
    slits = "; ".join(f"{bx(s_)}: {s_['px_before']} px, {s_['px_left']} left" for s_ in h_["slits_over_200_list"] if s_["px_left"] <= 200) or "none"
    thin = "; ".join(f"{bx(s_)}: {s_['px_before']} px, {s_['px_after']} after, deepest point {s_['deepest_px']} px" for s_ in h_["thin_holes_kept_by_the_rule"]) or "none"
    newd = "; ".join(f"{bx(s_)}: {s_['px']} px" for s_ in h_["new_deeper_than_2_list"]) or "none"
    return ["", "## The outline masks", "",
            f"- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: {mr['mask_0_but_not_ground_px']} pixels break it in the first mask, {cm['closed_0_but_not_ground_px']} in the second). "
            f"It is held from the mask's side, so the picture and the lock are not touched: {mr['mask_px_raised_from_0_to_1']:,} pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) "
            f"carry mask value 1 of 255. The other way round is allowed: {mr['mask_over_0_and_exactly_ground_px']:,} pixels have a mask above 0 and are exactly ground.",
            "- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.",
            f"- The approved cut-out's edge is not clean at the pixel level: at half cover it has {ao['pinholes_6_or_under']} pinholes and {ao['specks_6_or_under']} loose specks of 6 pixels or fewer (MEASURED on the approved outline, at its own size). They come from the cut-out, not from this step.",
            f"- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: gaps of one or two pixels between parts of the same piece and thin slits just inside an edge, "
            f"{h_['slits_over_200_shut_or_now_200_or_under']} of them over 200 px ({slits}). No real opening is touched beyond its rim. "
            f"MEASURED on the file: {cm['px_raised']:,} pixels raised in {cm['places_raised']:,} places, none lowered, none farther than {cm['farthest_raised_from_plain_half_cover_px']} px from the plain mask at half cover; "
            f"real openings (holes deeper than 2.0 px) {h_['real_openings_before']} before, {h_['real_openings_after']} after, each still one hole ({cm['bridges_put_back']} bridges, {cm['bridges_put_back_px']} px, left open to keep them whole); "
            f"slits {h_['slits_before']:,} before, {h_['slits_after']} after; new holes where the mouth of a bay was shut {h_['new_from_bays_whose_mouth_was_shut']} ({h_['new_px_in_sum']:,} px in sum; deeper than 2.0 px: {newd}); "
            f"pieces {q['before']:,} before, {q['after']} after, {q['specks_6_or_under_after']} of them 6 px or under: drop pieces under 200 px when tracing ({q['under_200_px_after']} here), or use the outline curves. "
            f"Thin holes kept by the rule: {thin}. "
            f"{cm['raised_px_in_clumps_wider_than_2']} raised pixels lie in clumps wider than 2 px (widest {cm['raised_clump_widest_px']} px) where single mask pixels lie scattered on a soft edge. "
            f"{cm['raised_px_on_exact_ground']} raised pixels lie on exact ground in the picture, so \"mask over 0 means weapon\" is not a rule of this file. The picture itself is not changed by it.",
            *([f"- The thin hole kept by the rule, looked at: {THIN_EYE[code][0]}. By eye of {THIN_EYE[code][1]}, who did not make the file."] if h_["thin_holes_kept_by_the_rule"] else []),
            f"- Made by `mw/hires/tools/closed.py` (trickster_b_worker) from the first mask in this folder and counted again on the file read back from disk ({'the same numbers' if cm['counted_on_the_file_read_back'] else 'NOT the same numbers'}). Boxes are x0,y0-x1,y1 in the pixels of the mask."]


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "prove":
        cmd_prove()
    if cmd == "table":
        cmd_table()
    if cmd in ("means", "means_dry"):
        cmd_means(sys.argv[2:], write=cmd == "means"); sys.exit(0)
    for code in sys.argv[2:]:
        if cmd == "measures":
            cmd_measures(code)
        elif cmd == "words":
            cmd_measures(code, words_only=True)
        elif cmd == "closed":
            cmd_closed(code)
        elif cmd == "closed_trial":
            cmd_closed_trial(code)
        elif cmd == "closed_dry":
            cmd_closed(code, write=False)
        elif cmd == "notes":
            h.cmd_notes(code)
