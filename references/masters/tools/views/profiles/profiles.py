"""The outlines as numbers: per row of the frame, where the weapon starts and ends in the front and in the side view.

    python3 /home/user/workspace/mw/views/profiles/profiles.py            every weapon that has an entry in lead/status.json
    python3 /home/user/workspace/mw/views/profiles/profiles.py SW216 TR94   only the named ones (they must be in status.json)

Reads (never writes): wap2/references/approved/, mw/<CODE>/final_alpha.png, mw/views/<CODE>/work and /out, mw/views/landmarks/,
mw/views/lead/status.json, mw/views/fronts_not_approved.json.  Writes only mw/views/profiles/out/<CODE>/.  See README.md beside this file.

A weapon whose front is NOT APPROVED: if there is no picture of it in approved/ AND mw/views/fronts_not_approved.json lists the code,
the front picture and its mask are taken from that entry (keys "picture", "mask", "why"; optional "label"). Every output then says so:
a second head line in the CSV, "front_not_approved": true with the why in landmarks.json, and the title of the check picture.
A weapon that has a picture in approved/ is never read from that list.
"""
import sys, os, glob, json, re, csv
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

WS = '/home/user/workspace/'
APPROVED = WS + 'wap2/references/approved/'; MW = WS + 'mw/'; V = MW + 'views/'; OUT = V + 'profiles/out/'
STATUS = V + 'lead/status.json'; NOT_APPROVED = V + 'fronts_not_approved.json'
G = np.array([110, 110, 112], np.uint8)
FIRST = ('# Weapon pixels come from the cut-out masks (half cover or more). Side-view widths of flat parts (blades, wings, plates) '
         "are the picture model's guess, not a measure; widths of round parts agree with the front as far as landmarks.json says.")
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', int(n))
LINE = (0, 255, 60); MARK = (255, 140, 0)


class Stop(Exception):
    pass


def rgb(path):
    a = cv2.imread(path, cv2.IMREAD_COLOR)
    if a is None: raise Stop('cannot read ' + path)
    return cv2.cvtColor(a, cv2.COLOR_BGR2RGB)


def grey(path):
    a = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if a is None: raise Stop('cannot read ' + path)
    return a


def one(pattern, what):
    f = sorted(glob.glob(pattern))
    if len(f) != 1: raise Stop('%s: expected one file, found %d (%s)' % (what, len(f), pattern))
    return f[0]


def check(mask, pic, label):
    """does this mask belong to this picture? prints the shares the lead asked for"""
    if mask.shape != pic.shape[:2]: raise Stop('%s: mask %s and picture %s are not the same size' % (label, mask.shape[::-1], pic.shape[1::-1]))
    ground = (pic == G).all(2); off12 = np.abs(pic.astype(np.int16) - G.astype(np.int16)).max(2) > 12
    n = int(mask.sum()); a = float((mask & ground).sum()) / max(n, 1); b = float((~mask & off12).sum()) / max(int((~mask).sum()), 1)
    iou = float((mask & off12).sum()) / max(int((mask | off12).sum()), 1)
    rec = dict(view=label, size=[int(pic.shape[1]), int(pic.shape[0])], mask_px=n, mask_px_exactly_ground_pct=round(100 * a, 4),
               non_mask_px_more_than_12_levels_off_ground_pct=round(100 * b, 4), overlap_with_colour_rule_pct=round(100 * iou, 2))
    print('   check %-8s size %dx%d | mask pixels that are exactly ground %.4f %% | non-mask pixels more than 12 levels off ground %.4f %% | overlap with the colour rule %.2f %%'
          % (label, pic.shape[1], pic.shape[0], 100 * a, 100 * b, 100 * iou))
    if a > 0.02 or b > 0.02 or iou < 0.90: raise Stop('%s: the mask does not belong to its picture (see the numbers above)' % label)
    return rec


def runs_of(line):
    d = np.diff(np.concatenate(([0], line.astype(np.int8), [0])))
    return list(zip(np.where(d == 1)[0].tolist(), (np.where(d == -1)[0] - 1).tolist()))


def profile(mask):
    """per line along the length (mask rows): list of runs across"""
    return [runs_of(mask[i]) if mask[i].any() else [] for i in range(mask.shape[0])]


def edge_gap(mask, pic):
    """how far the mask's outermost edge sits inside the picture's own outermost pixel more than 12 levels off the ground (px, per line)"""
    off = np.abs(pic.astype(np.int16) - G.astype(np.int16)).max(2) > 12
    both = mask.any(1) & off.any(1)
    w = mask.shape[1]
    ml = mask.argmax(1); mr = w - 1 - mask[:, ::-1].argmax(1); ol = off.argmax(1); orr = w - 1 - off[:, ::-1].argmax(1)
    d = np.concatenate([(ml - ol)[both], (orr - mr)[both]]).astype(float)
    return dict(median_px=float(np.median(d)), p99_px=float(np.percentile(d, 99)), max_px=float(d.max()), min_px=float(d.min()),
                lines_over_8px=int(((ml - ol)[both] > 8).sum() + ((orr - mr)[both] > 8).sum()), lines=int(both.sum()))


def gather(code, status):
    """the views of one weapon: label, mask (bool), picture (RGB), files. All in the frame of the approved picture."""
    S = json.load(open(V + 'landmarks/%s.json' % code))
    na = None
    if not glob.glob(APPROVED + 'Fantasy RPG Weapon Pack 2 - %s * final picture* - *.png' % code) and os.path.exists(NOT_APPROVED):
        e = json.load(open(NOT_APPROVED)).get(code)                # only a weapon with no approved picture is looked up here
        if e:
            for k in ('picture', 'mask'):
                if not os.path.exists(e.get(k, '')): raise Stop('%s: fronts_not_approved.json names a %s that is not there (%s)' % (code, k, e.get(k)))
            m = re.search(r'picture is version (\w+)', e.get('why', ''))
            na = dict(why=e.get('why', ''), label=e.get('label') or (('version %s, ' % m.group(1)) if m else '') + "made ahead of Brandon's pick")
    ap = e['picture'] if na else one(APPROVED + 'Fantasy RPG Weapon Pack 2 - %s * final picture* - *.png' % code, code + ' approved picture')
    name = re.search(r' - %s (.*?) final picture' % re.escape(code), os.path.basename(ap)).group(1)
    A = rgb(ap); lying = A.shape[1] > A.shape[0]
    ground = (A == G).all(2)
    cands = [p for p in [MW + code + '/final_alpha.png'] + sorted(glob.glob(MW + code + '?/final_alpha.png')) if os.path.exists(p)]
    if na: cands = [e['mask']]                              # the mask the list names, no other
    best = None
    for p in cands:                                    # the alpha that is this picture's own: ground wherever it is clear
        al = grey(p)
        if al.shape != A.shape[:2]: continue
        bad = int(((al == 0) & ~ground).sum())
        if best is None or bad < best[0]: best = (bad, p, al)
    if best is None: raise Stop('no final_alpha.png of the right size in ' + MW + code)
    print('   front alpha %s (pixels clear in the alpha but not ground in the picture: %d)' % (best[1], best[0]))
    strict = S.get('front') == 'strict'
    views = [dict(label='approved' if strict else 'front', mask=best[2] >= 128, pic=A, mask_file=best[1], pic_file=ap)]
    un = (lambda a: np.ascontiguousarray(np.rot90(a, 1))) if lying else (lambda a: a)       # work files of a lying weapon are turned; turn them back
    if strict:
        t = S['strict_front']; mf = V + code + '/work/' + t + '_mask.png'
        pf = one(V + code + '/out/*strict front view - *.png', code + ' strict front view')
        views.append(dict(label='front', mask=un(grey(mf)) >= 128, pic=rgb(pf), mask_file=mf, pic_file=pf, take=t))
    t = S['side']; kind = 'top' if lying else 'side'; mf = V + code + '/work/' + t + '_mask.png'
    pf = [x for x in sorted(glob.glob(V + code + '/out/*%s view - *.png' % kind)) if 'strict' not in x]
    if len(pf) != 1: raise Stop('%s: expected one %s view picture in out/, found %d' % (code, kind, len(pf)))
    views.append(dict(label='topview' if lying else 'side', mask=un(grey(mf)) >= 128, pic=rgb(pf[0]), mask_file=mf, pic_file=pf[0], take=t))
    if na: views[0]['not_approved'] = na
    return name, lying, views, S


def not_approved_line(na):
    return '# FRONT NOT APPROVED (%s): the front columns come from a picture Brandon has not approved; they can change with his pick.' % na['label']


def write_csv(path, lying, views, lo, hi):
    a, b, w = ('top', 'bottom', 'height') if lying else ('left', 'right', 'width')
    head = ['column' if lying else 'row']
    for v in views: head += ['%s_%s' % (v['label'], k) for k in (a, b, w, 'spans', 'runs')]
    with open(path, 'w', newline='') as f:
        f.write(FIRST + '\n')
        if views[0].get('not_approved'): f.write(not_approved_line(views[0]['not_approved']) + '\n')
        wr = csv.writer(f, lineterminator='\n'); wr.writerow(head)
        for i in range(lo, hi + 1):
            line = [i]
            for v in views:
                r = v['prof'][i]
                line += [r[0][0], r[-1][1], r[-1][1] - r[0][0] + 1, len(r), ';'.join('%d-%d' % x for x in r)] if r else ['', '', '', '', '']
            wr.writerow(line)


def check_picture(path_stub, code, name, lying, views, lo, hi):
    """front and side side by side, the CSV's outermost edges drawn on them, lines with more than one run marked at the margin"""
    pad, strip, head = 40, 18, 64
    panels = []
    L0, L1 = max(0, lo - pad), hi + pad
    for v in views:
        pic = v['pic'].transpose(1, 0, 2) if lying else v['pic']            # work with the length running down
        L1v = min(L1, pic.shape[0] - 1)
        ac = [x for r in v['prof'] if r for x in (r[0][0], r[-1][1])]
        c0, c1 = max(0, min(ac) - pad), min(pic.shape[1] - 1, max(ac) + pad)
        panels.append((v, pic[L0:L1v + 1, c0:c1 + 1], c0))
    long_px = L1 - L0 + 1
    if lying: s = min(1.0, 2400.0 / long_px, (2000.0 - head - (30 + strip) * len(panels)) / sum(p[1].shape[1] for p in panels))
    else: s = min(1.0, (2000.0 - head - 34) / long_px)
    ims = []
    for v, crop, c0 in panels:
        im = Image.fromarray(crop).resize((max(1, int(round(crop.shape[1] * s))), max(1, int(round(crop.shape[0] * s)))), Image.LANCZOS)
        d = ImageDraw.Draw(im); left, right, marks = [], [], []
        def flush():
            for pts in (left, right):
                if len(pts) > 1: d.line(pts, fill=LINE, width=2)
                elif pts: d.point(pts, fill=LINE)
            left.clear(); right.clear()
        for i in range(L0, L0 + crop.shape[0]):
            r = v['prof'][i] if i < len(v['prof']) else []
            if not r: flush(); continue
            y = (i - L0 + 0.5) * s
            left.append(((r[0][0] - c0 + 0.5) * s, y)); right.append(((r[-1][1] - c0 + 0.5) * s, y))
            if len(r) > 1: marks.append(int(y))
        flush()
        full = Image.new('RGB', (im.width + strip, im.height), (22, 22, 24)); full.paste(im, (strip, 0)); d2 = ImageDraw.Draw(full)
        for y in set(marks): d2.line([(3, y), (strip - 4, y)], fill=MARK)
        if lying: full = full.transpose(Image.TRANSPOSE)
        ims.append((v, full))
    f = F(20)
    names = {'approved': 'APPROVED (turned)', 'front': 'FRONT' if len(views) == 2 else 'STRICT FRONT', 'side': 'SIDE', 'topview': 'TOP VIEW'}
    na = views[0].get('not_approved')
    if na: names[views[0]['label']] += ' (NOT APPROVED)'
    if lying:
        W = max(im.width for _, im in ims); H = head + sum(im.height + 30 for _, im in ims)
    else:
        W = sum(im.width for _, im in ims) + 12 * (len(ims) - 1); H = head + 34 + max(im.height for _, im in ims)
    t1 = '%s %s: the outline from the CSV drawn back on the pictures' % (code, name)
    if na: t1 += '. FRONT NOT APPROVED (%s)' % na['label']
    t2 = 'Green: outermost %s. Orange marks in the dark margin: %s with more than one run.' % (('top and bottom per column', 'columns') if lying else ('left and right per row', 'rows'))
    W = max(W, int(max(f.getlength(t1), f.getlength(t2))) + 24)
    sheet = Image.new('RGB', (W, H), (22, 22, 24)); d = ImageDraw.Draw(sheet)
    d.text((12, 6), t1, font=f, fill=(240, 240, 240)); d.text((12, 34), t2, font=F(18), fill=(190, 190, 192))
    if na:                                                # the warning once more in orange, over the same words
        k = t1.index('FRONT NOT APPROVED'); d.text((12 + f.getlength(t1[:k]), 6), t1[k:], font=f, fill=(255, 150, 40))
    x, y = 0, head
    for v, im in ims:
        d.text((x + 12, y + 4), names[v['label']], font=F(18), fill=(240, 240, 240))
        if lying: sheet.paste(im, (0, y + 30)); y += im.height + 30
        else: sheet.paste(im, (x, y + 34)); x += im.width + 12
    for old in glob.glob(path_stub + ' - *.jpg'): os.remove(old)
    p = '%s - %dx%d.jpg' % (path_stub, W, H); sheet.save(p, quality=90); return p, s


def do(code, status):
    print('== ' + code)
    name, lying, views, S = gather(code, status)
    checks = []
    for v in views:
        checks.append(check(v['mask'], v['pic'], v['label']))
        m = v['mask'].T if lying else v['mask']; p = v['pic'].transpose(1, 0, 2) if lying else v['pic']
        v['prof'] = profile(m); v['gap'] = edge_gap(m, p)
        idx = [i for i, r in enumerate(v['prof']) if r]; v['lo'], v['hi'] = idx[0], idx[-1]
        v['multi'] = sum(1 for r in v['prof'] if len(r) > 1)
        print('   %-8s %s %d to %d | lines with more than one run %d | mask edge inside the colour-rule edge: median %.0f px, 99 %% of lines within %.0f px, largest %.0f px, lines over 8 px %d'
              % (v['label'], 'columns' if lying else 'rows', v['lo'], v['hi'], v['multi'], v['gap']['median_px'], v['gap']['p99_px'], v['gap']['max_px'], v['gap']['lines_over_8px']))
    lo, hi = min(v['lo'] for v in views), max(v['hi'] for v in views)
    d = OUT + code + '/'; os.makedirs(d, exist_ok=True)
    base = d + 'Fantasy RPG Weapon Pack 2 - %s %s ' % (code, name)
    word = 'column' if lying else 'row'
    vs = {2: 'front and top' if lying else 'front and side', 3: 'approved, strict front and side'}[len(views)]
    for old in glob.glob(base + 'outline by *.csv'): os.remove(old)
    cpath = base + 'outline by %s, %s.csv' % (word, vs); write_csv(cpath, lying, views, lo, hi)
    # landmarks: what landmarks.py already wrote, nothing measured again
    def marks(fn, a, b):
        p = V + code + '/work/' + fn
        if not os.path.exists(p): return None
        L = json.load(open(p)); out = []
        for r in L['rows']:
            e = {'name': r['name'], 'kind': r['kind'], '%s_%s' % (a, word): r['row']['front'], '%s_%s' % (b, word): r['row']['side'],
                 'offset_pct_of_length': r['side_off_pct'], 'round': bool(r.get('round')),
                 '%s_width' % a: (r.get('width') or {}).get('front'), '%s_width' % b: (r.get('width') or {}).get('side'),
                 'width_offset_pct': r.get('width_off_pct'), 'inside_the_gate': bool(r.get('ok'))}
            out.append(e)
        return dict(take=L['side'], measured_on=os.path.basename(L['front_file']), length_px=L['height_px'],
                    ends_by_landmarks_py={a: L['front_rows'], b: L['side_rows']}, landmarks=out)
    side_label = views[-1]['label']
    st = status[code]
    J = dict(code=code, name=name, frame=[int(views[0]['pic'].shape[1]), int(views[0]['pic'].shape[0])], ground_rgb=[110, 110, 112],
             length_runs_along='columns' if lying else 'rows', gate=st.get('gate'), cautions=st.get('cautions'),
             side_view_take=S['side'], strict_front_take=S.get('strict_front') if len(views) == 3 else None,
             weapon_ends_in_the_csv={v['label']: [v['lo'], v['hi']] for v in views},
             note=('Landmark %ss and widths are copied from landmarks.py, which measures the pictures by colour (more than 12 levels off the ground). '
                   'The CSV uses the cut-out masks (half cover or more); a mask edge sits a few px inside the colour edge, see mask_edge_inside_colour_edge_px.' % word),
             mask_edge_inside_colour_edge_px={v['label']: v['gap'] for v in views},
             mask_checks=checks, files={v['label']: dict(picture=v['pic_file'], mask=v['mask_file']) for v in views})
    na = views[0].get('not_approved')
    if na:
        J['front_not_approved'] = True; J['front_not_approved_label'] = 'FRONT NOT APPROVED (%s)' % na['label']; J['front_not_approved_why'] = na['why']
    J['landmarks_front_against_%s' % side_label] = marks('landmarks_out.json', 'front', side_label)
    if len(views) == 3: J['landmarks_approved_against_strict_front'] = marks('landmarks_strict_out.json', 'approved', 'front')
    json.dump(J, open(base + 'landmarks.json', 'w'), indent=1, ensure_ascii=False)
    ppath, s = check_picture(base + 'outline by %s drawn back on the pictures' % word, code, name, lying, views, lo, hi)
    print('   wrote %s (%d lines), landmarks.json, %s (scale %.3f)' % (os.path.basename(cpath), hi - lo + 1, os.path.basename(ppath), s))
    return dict(code=code, lines=hi - lo + 1)


if __name__ == '__main__':
    status = json.load(open(STATUS)); codes = sys.argv[1:] or list(status); done, stopped = [], []
    for c in codes:
        if c not in status: print('== %s\n   STOPPED: no entry in lead/status.json' % c); stopped.append(c); continue
        flag = OUT + c + '/STOPPED.txt'                 # says that the files beside it are from an earlier run
        try:
            done.append(do(c, status)['code'])
            if os.path.exists(flag): os.remove(flag)
        except Stop as e:
            print('   STOPPED: %s' % e); stopped.append(c)
            if os.path.isdir(OUT + c):
                open(flag, 'w').write('%s stopped in the last run of profiles.py: %s\nThe other files in this folder are from an earlier run that went through; '
                                      'they may no longer match the pictures.\n' % (c, e))
    print('done %d: %s' % (len(done), ' '.join(done))); print('stopped %d: %s' % (len(stopped), ' '.join(stopped)))
