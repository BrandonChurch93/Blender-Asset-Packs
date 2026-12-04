"""Shared paths and the front picture for the view tools. Shared script: only the tools' owner (trickster_a_worker) edits it."""
import glob, json, os, re, numpy as np, cv2
A = '/home/user/workspace/wap2/references/approved/'; V = '/home/user/workspace/mw/views/'
G = np.array([110, 110, 112], np.uint8); W, H = 2160, 3840

def approved_file(code):
    f = glob.glob(A + 'Fantasy RPG Weapon Pack 2 - %s * final picture* - *.png' % code)   # also "final picture with recut blade A - 2160x3840.png" 
    if len(f) != 1: raise SystemExit('expected one approved final picture for %s, found %d' % (code, len(f)))
    return f[0]
def name_of(code):
    return re.search(r' - %s (.*?) final picture' % re.escape(code), os.path.basename(approved_file(code))).group(1)
def base(code): return 'Fantasy RPG Weapon Pack 2 - %s %s' % (code, name_of(code))
def settings(code):
    p = V + 'landmarks/%s.json' % code
    return json.load(open(p)) if os.path.exists(p) else {}
def landscape(code):
    """True if the approved picture is 3840x2160 (long axis lying). The tools then work on it turned a quarter turn
    clockwise (left end up) and sheet.py turns the out files back."""
    return os.path.basename(approved_file(code)).endswith('3840x2160.png')
def front_file(code, approved=False):
    """the picture the side view is placed on: the approved final picture, or, if landmarks/<CODE>.json says "front": "strict",
    the accepted strict front take work/<strict_front>.png. approved=True always gives the approved picture."""
    S = settings(code)
    return V + code + '/work/' + S['strict_front'] + '.png' if (S.get('front') == 'strict' and not approved) else approved_file(code)
def to_work(rgb, code): return np.ascontiguousarray(np.rot90(rgb, -1)) if landscape(code) else rgb     # quarter turn clockwise
def from_work(rgb, code): return np.ascontiguousarray(np.rot90(rgb, 1)) if landscape(code) else rgb
def front(code, approved=False):
    """front picture in working position (long axis upright), its weapon mask (more than 3 levels off the ground), its file"""
    f = front_file(code, approved); rgb = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB)
    if f == approved_file(code): rgb = to_work(rgb, code)        # work files are already in working position
    return rgb, np.abs(rgb.astype(int) - G.astype(int)).max(2) > 3, f
def solid(rgb, t=12):
    """the weapon as the MEASURING tools see it, the same recipe for the front and for a placed take: every pixel of the picture itself
    that is more than t levels off the ground colour in any channel. (The cut-out mask of a placed take sits 3 to 5 px inside the drawn
    edge, so it must not be compared with the front's outline: found by sweetheart_a_worker on SW184, Dec 4.)"""
    return np.abs(rgb.astype(int) - G.astype(int)).max(2) > t
def placed(code, name):
    """a placed take work/<name>.png as RGB, in working position"""
    return cv2.cvtColor(cv2.imread(V + code + '/work/' + name + '.png'), cv2.COLOR_BGR2RGB)
def axis(code, key, mask):
    """column of the long axis: "axis": {"front": n, "side": n} in landmarks/<CODE>.json if given, else the middle of the weapon's lowest tenth"""
    a = settings(code).get('axis', {}).get(key)
    if a is not None: return int(a)
    r = np.where(mask.any(1))[0]; t, b = r[0], r[-1]; lo = mask[int(b - 0.10 * (b - t)):b + 1]; c = np.where(lo.any(0))[0]; return int(round((c[0] + c[-1]) / 2))
