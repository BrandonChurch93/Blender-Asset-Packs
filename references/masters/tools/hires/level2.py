"""Level 2 pilot (a test, not rolled out): do plates rendered three times closer than the frame give a front view at
twice the approved size that is sharp at the pixel and still the same picture?

  python3 level2.py plates [CODE]     cut the plate inputs from the level 1 pictures -> ../level2-pilot/plates/, plates.json
  (the plates are rendered by the lead's picture tool, nano_banana_pro, see ../level2-pilot/notes)
  python3 level2.py join CODE         join the zone at 2x, measure, write sheet and looks -> ../level2-pilot/CODE/

Writes only in ../level2-pilot/."""
import sys, os, json, glob, time
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h

P2 = os.path.join(h.OUT, "level2-pilot")
PW, PH = 801, 597          # a plate in frame pixels (about 800x597: the model returns 2400x1792, three times that)
ZONES = {
    "TR287": dict(what="the horse's head", plates=[(720, 1074), (1359, 1074), (720, 1551), (1359, 1551)]),
    "SW187": dict(what="the guard with the heart gem", plates=[(621, 2379), (1200, 2259)]),
}
G = np.array([110, 110, 112], np.float32)


def l1_path(code):
    return glob.glob(os.path.join(h.OUT, code, "out", "*front view at rendered resolution - *.png"))[0]


def cmd_plates(codes):
    os.makedirs(os.path.join(P2, "plates"), exist_ok=True)
    pj = os.path.join(P2, "plates.json")
    plan = json.load(open(pj)) if os.path.exists(pj) else {}
    for code in codes:
        z = ZONES[code]
        L1 = h.rd(l1_path(code))
        prompt = json.load(open(os.path.join(h.MW, code, "sections.json")))["prompt"]
        ps = []
        for n, (x, y) in enumerate(z["plates"], 1):
            assert x % 3 == 0 and y % 3 == 0
            X0, Y0, X1, Y1 = x * 5 // 3, y * 5 // 3, (x + PW) * 5 // 3, (y + PH) * 5 // 3
            f = os.path.join(P2, "plates", f"{code}_p{n}_in.png")
            h.wr(f, L1[Y0:Y1, X0:X1])
            ps.append(dict(n=n, x=x, y=y, w=PW, h=PH, file=f, in_size=[X1 - X0, Y1 - Y0], aspect="4:3",
                           out=os.path.join(P2, "plates", f"{code}_p{n}_t1")))
            print(code, n, (x, y, PW, PH), "->", (X1 - X0, Y1 - Y0), f)
        plan[code] = dict(what=z["what"], prompt=prompt, model="nano_banana_pro", level1_picture=l1_path(code), plates=ps)
    json.dump(plan, open(os.path.join(P2, "plates.json"), "w"), indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "plates":
        cmd_plates(sys.argv[2:] or list(ZONES))
    elif sys.argv[1] == "join":
        import level2_join
        for c in sys.argv[2:]:
            level2_join.join(c)
