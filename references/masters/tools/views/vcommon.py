"""Shared paths and the front picture for the view tools. Shared script: only the tools' owner (trickster_a_worker) edits it."""
import glob, json, os, re, numpy as np, cv2
A = '/home/user/workspace/wap2/references/approved/'; V = '/home/user/workspace/mw/views/'
G = np.array([110, 110, 112], np.uint8); W, H = 2160, 3840

O = V + 'fronts_not_approved.json'   # {CODE: {"picture": path, "mask": path, "why": "..."}}: fronts used AHEAD of Brandon's pick; approved/ always wins
_said = set()
def _say(line):
    if line not in _said: _said.add(line); print(line, flush=True)
def front_source(code):
    """THE finder of the front picture; every view tool gets the front through it (approved_file, name_of, landscape, front_file, front).
    Returns a dict: picture (path), mask (path or None), approved (True/False), why.
    1. One file for the code in approved/: that file, as always. An entry for the code in fronts_not_approved.json is then ignored (one line printed).
    2. No file in approved/ and an entry in fronts_not_approved.json: that picture, with one printed line saying so. It must be named like an
       approved one (".. - CODE name final picture.. - 2160x3840.png"), because the weapon's name and lying / upright are read from the file name.
    The "mask" of an entry is the cut-out alpha that belongs to the picture. The view tools never read a mask file for a front: they take the
    front's weapon from the picture's own pixels off the ground colour, the same for every weapon, so the gate numbers mean the same. For a
    front that is not approved the mask is CHECKED against the picture in front() and the result is printed."""
    f = glob.glob(A + 'Fantasy RPG Weapon Pack 2 - %s * final picture* - *.png' % code)   # also "final picture with recut blade A - 2160x3840.png"
    ov = json.load(open(O)).get(code) if os.path.exists(O) else None
    if len(f) == 1:
        if ov: _say('NOTE: %s is in approved/: the approved picture is used and the entry in fronts_not_approved.json is ignored (take it out of that file).' % code)
        return dict(picture=f[0], mask=None, approved=True, why='')
    if len(f) > 1 or not ov: raise SystemExit('expected one approved final picture for %s, found %d%s' % (code, len(f), '' if f else ' (and no entry for it in ' + O + ')'))
    pic, mask = ov.get('picture', ''), ov.get('mask') or None
    if not os.path.isfile(pic): raise SystemExit('fronts_not_approved.json: the picture of %s is not there: %s' % (code, pic))
    if mask and not os.path.isfile(mask): raise SystemExit('fronts_not_approved.json: the mask of %s is not there: %s' % (code, mask))
    if os.path.abspath(pic).startswith(os.path.abspath(A)): raise SystemExit('fronts_not_approved.json: the picture of %s lies in approved/; a front that is not approved must not be put there' % code)
    if not re.search(r' - %s (.*?) final picture.* - (2160x3840|3840x2160)\.png$' % re.escape(code), os.path.basename(pic)):
        raise SystemExit('fronts_not_approved.json: the picture of %s must be named ".. - %s <name> final picture.. - 2160x3840.png" (or 3840x2160)' % (code, code))
    _say('FRONT NOT APPROVED: %s uses %s (from fronts_not_approved.json; not approved; made ahead of Brandon\'s pick)' % (code, pic))
    return dict(picture=pic, mask=mask, approved=False, why=ov.get('why', ''), line=ov.get('line') or None, notes_head=ov.get('notes_head') or [])
def approved_file(code):
    """path of the front picture (the old name is kept: for a code in fronts_not_approved.json and not in approved/ it is that picture)"""
    return front_source(code)['picture']
def front_note(code):
    """None for an approved front; else the line for the notes and the sheet"""
    S = front_source(code)
    return None if S['approved'] else 'Front used: %s (not approved; made ahead of Brandon\'s pick)' % os.path.basename(S['picture'])
def front_word(code): return 'approved front' if front_source(code)['approved'] else 'front (not approved yet)'
def front_line(code):
    """the entry's own sentence ("line" in fronts_not_approved.json) for the sheet's header band and the notes' head; None for an approved front or an entry without one"""
    return front_source(code).get('line')
def front_head(code):
    """lines for the head of the notes, right under the title ("notes_head" in fronts_not_approved.json; the "line" is put in if the list lacks it); [] for an approved front"""
    S = front_source(code); h = list(S.get('notes_head') or [])
    return h + [S['line']] if S.get('line') and S['line'] not in h else h
def picture_word(code, cap=False):
    """what the strict-front wording calls the picture a strict front is measured against"""
    return ('The approved picture' if cap else 'the approved picture') if front_source(code)['approved'] else ('The front (not approved)' if cap else 'the front (not approved)')
def name_of(code):
    return re.search(r' - %s (.*?) final picture' % re.escape(code), os.path.basename(approved_file(code))).group(1)
def base(code): return 'Fantasy RPG Weapon Pack 2 - %s %s' % (code, name_of(code))
def settings(code):
    p = V + 'landmarks/%s.json' % code
    return json.load(open(p)) if os.path.exists(p) else {}
def landscape(code):
    """True if the front picture is 3840x2160 (long axis lying). The tools then work on it turned a quarter turn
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
    m = np.abs(rgb.astype(int) - G.astype(int)).max(2) > 3
    S = front_source(code)
    if not S['approved'] and S['mask'] and f == S['picture']:   # a front that is not approved: check the mask that belongs to it against the picture
        al = cv2.imread(S['mask'], cv2.IMREAD_UNCHANGED); al = al[..., -1] if al.ndim == 3 else al
        if al.shape != cv2.imread(f).shape[:2]: raise SystemExit('fronts_not_approved.json: the mask of %s is %dx%d, the picture is not' % (code, al.shape[1], al.shape[0]))
        al = to_work(al, code); ng = (rgb != G).any(2); a, b = int((ng & (al == 0)).sum()), int((~ng & (al > 0)).sum())
        _say('  its mask %s: %d px of the picture are off the ground where the mask is empty, %d px are exact ground where the mask is not empty%s'
             % (os.path.basename(S['mask']), a, b, '' if a + b <= 0.001 * ng.sum() else '  ** THE MASK DOES NOT BELONG TO THIS PICTURE: tell the lead **'))
    return rgb, m, f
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
