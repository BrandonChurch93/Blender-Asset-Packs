#!/usr/bin/env python3
"""Consistency check of the WORDS of the published side views against the files. READ ONLY outside its own folder.
  python3 doccheck.py        -> findings.json and report.md in this folder (report.md = the script's findings + hand_read.md if it is there)
Scope: wap2/references/masters/views/ (README.md, the approved weapons' folders, 18 since BD195 was approved on Dec 4, 2026, 1:42 PM, and the folders of fronts named in mw/views/fronts_not_approved.json, none now) against mw/views/lead/status.json, mw/views/landmarks/<CODE>.json,
mw/views/<CODE>/work/landmarks_out.json (and landmarks_strict_out.json), mw/views/<CODE>/out/ and work/, profiles/out/<CODE>/, outlines/out/<CODE>/.
Left out: outlines/README.md, mw/hires/, pilot/. Runs no tool of the views, writes nothing but its own folder.
Weights: 3 = a file, a take or a verdict is wrong; 2 = a number or a named file differs; 1 = a time or a word; 0 = for reading (the script cannot judge it).
Made by trickster_a_worker, Dec 4, 2026."""
import os, re, glob, json, hashlib, subprocess, datetime, csv, io
import numpy as np, cv2
from PIL import Image
from zoneinfo import ZoneInfo
Image.MAX_IMAGE_PIXELS = None
V = '/home/user/workspace/mw/views'; R = '/home/user/workspace/wap2/references/masters/views'; AP = '/home/user/workspace/wap2/references/approved'
HERE = os.path.dirname(os.path.abspath(__file__)); MT = ZoneInfo('America/Boise')
BEGIN = '<!-- second look: begin. Added by the lead; everything above is the view maker\'s own notes. -->'; END = '<!-- second look: end -->'
PRE = 'Fantasy RPG Weapon Pack 2 - '
NOW = datetime.datetime.now(MT).replace(tzinfo=None)
F = []   # findings
def add(code, chk, w, where, text): F.append(dict(code=code, check=chk, weight=w, where=where, text=text))
def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()
def mt(p): return datetime.datetime.fromtimestamp(os.path.getmtime(p), MT).replace(tzinfo=None)
def hm(d): return d.strftime('%b %-d %-I:%M %p')
def rel(p): return p.replace(R + '/', 'views/').replace(V + '/', 'mw/views/')
def short(b, code): return b.replace(PRE, '').replace(code + ' ', '', 1) if b.startswith(PRE) else b
def lineno(text, pos): return text.count('\n', 0, pos) + 1
def bgr(p):
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    return a
status = json.load(open(V + '/lead/status.json')); CODES = sorted(status)
folders = sorted(d for d in os.listdir(R) if os.path.isdir(R + '/' + d) and d != 'pilot')
# Fronts that are not approved (mw/views/fronts_not_approved.json): in scope, under their label. An entry counts only while nothing of the code is in approved/.
NAF = json.load(open(V + '/fronts_not_approved.json')) if os.path.exists(V + '/fronts_not_approved.json') else {}
NA = {c: e for c, e in NAF.items() if not glob.glob(AP + '/*' + c + ' *')}
N_APPROVED = 18      # 17 until BD195 was approved with shaft version B, December 4, 2026, 1:42 PM
BD195_APPROVED = 'BD195' not in NAF and bool(glob.glob(AP + '/*BD195 *'))      # approved with shaft version B, Dec 4, 2026, 1:42 PM
def stale_na(sentence):
    """a sentence with BD195 that still says not approved / made ahead of the pick, and is not about version A, the label or the time before"""
    return bool(re.search(r'not (yet )?approved|ahead of', sentence, re.I)) and not re.search(r'version A|label|no longer|was not|were not|had not|until then|before he chose|when this', sentence, re.I)
def approved_word(sentence):
    """'approved' in a sentence with a not-approved code. Returns 3 = said of it without a 'not'; 0 = for reading (only the folder approved/, or a when/once/if sentence); None = no such word."""
    if not re.search(r'\bapproved\b', sentence): return None
    if re.search(r'not (yet )?approved|is not approved|not approved yet', sentence): return None
    bare = re.sub(r'`?(?:references/)?approved/`?', ' ', sentence)
    if not re.search(r'\bapproved\b', bare): return 0
    if re.search(r'\b(?:when|once|if|until|before|whether)\b[^;]*\bapproved\b', bare, re.I): return 0
    return 3
WORDS = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12}
MON = 'Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec'
WD = {'Mon': 0, 'Tues': 1, 'Wednes': 2, 'Thurs': 3, 'Fri': 4, 'Satur': 5, 'Sun': 6}

# ---------- times ----------
def check_times(code, path, text, file_time, label, base_line=0):
    """every stamp with a date: Dec 3 or 4, 2026, not after now, not after the file's own change time by more than 3 minutes"""
    spans = []; n = 0
    def judge(mon, day, year, h, mi, ap, wd, pos, raw):
        ln = lineno(text, pos) + base_line; where = '%s:%d' % (label, ln)
        if not mon.startswith('Dec') or int(day) not in (3, 4) or (year and int(year) != 2026):
            add(code, 5, 1, where, 'date is not Dec 3 or 4, 2026: "%s"' % raw); return
        if h is None: return
        hh = int(h) % 12 + (12 if ap == 'PM' else 0); t = datetime.datetime(2026, 12, int(day), hh, int(mi))
        if wd is not None and t.weekday() != wd: add(code, 5, 1, where, 'weekday does not fit the date: "%s"' % raw)
        if t > NOW + datetime.timedelta(minutes=1): add(code, 5, 2, where, 'time lies in the future: "%s" (clock now %s)' % (raw, hm(NOW)))
        elif t > file_time + datetime.timedelta(minutes=3): add(code, 5, 1, where, 'time is later than the file\'s own change time: "%s", file changed %s' % (raw, hm(file_time)))
    for m in re.finditer(r'(?:(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day,? )?\b(%s)[a-z]*\.? (\d{1,2})(?:, (\d{4}))?(?:,| at)? (\d{1,2}):(\d{2})(?::\d{2})? ?([AP]M)' % MON, text):
        spans.append(m.span()); n += 1; judge(m.group(2), m.group(3), m.group(4), m.group(5), m.group(6), m.group(7), WD.get(m.group(1)), m.start(), m.group(0))
    for m in re.finditer(r'(?<![\d:])(\d{1,2}):(\d{2})(?::\d{2})? ?([AP]M)(?: Mountain Time| MT)?,? (?:on )?(%s)[a-z]*\.? (\d{1,2})(?:, (\d{4}))?' % MON, text):
        if any(a <= m.start() < b for a, b in spans): continue
        spans.append(m.span()); n += 1; judge(m.group(4), m.group(5), m.group(6), m.group(1), m.group(2), m.group(3), None, m.start(), m.group(0))
    for m in re.finditer(r'\b(%s)[a-z]*\.? (\d{1,2})(?:, (\d{4}))?\b' % MON, text):       # dates without a time
        if any(a <= m.start() < b for a, b in spans): continue
        if re.match(r'(%s)[a-z]* \d' % MON, m.group(0)) and (m.group(1) != 'May' or m.group(0).startswith('May ')): judge(m.group(1), m.group(2), m.group(3), None, None, None, None, m.start(), m.group(0))
    bare = 0
    for m in re.finditer(r'(?<![\d:])(\d{1,2}):(\d{2})(?::\d{2})? ?([AP]M)\b', text):                          # bare times: taken as Dec 4 if AM, Dec 3 if PM (STATED)
        if any(a <= m.start() < b for a, b in spans): continue
        bare += 1; hh = int(m.group(1)) % 12 + (12 if m.group(3) == 'PM' else 0); t = datetime.datetime(2026, 12, 4 if m.group(3) == 'AM' else 3, hh, int(m.group(2)))
        where = '%s:%d' % (label, lineno(text, m.start()) + base_line)
        if t > NOW + datetime.timedelta(minutes=1): add(code, 5, 2, where, 'bare time "%s" lies in the future if it means Dec 4 (clock now %s)' % (m.group(0), hm(NOW)))
        elif t > file_time + datetime.timedelta(minutes=3): add(code, 5, 1, where, 'bare time "%s" is later than the file\'s own change time %s' % (m.group(0), hm(file_time)))
    return n, bare

# ---------- gate numbers ----------
def gate_facts(L, lms):
    rows = L['rows']; cnt = [r for r, l in zip(rows, lms) if r['kind'] not in ('top', 'bottom') or (isinstance(l, dict) and l.get('cols'))]
    n = len(cnt); bad = sum(1 for r in rows if not r['ok'])
    def big(rs, key): return max((r[key] for r in rs if key in r), key=abs, default=None)
    nonend = [r for r in rows if r['kind'] not in ('top', 'bottom')]
    return dict(n=n, bad=bad, pass_=L['gate_pass'], off_nonend=big(nonend, 'side_off_pct'), off_counted=big(cnt, 'side_off_pct'), off_all=big(rows, 'side_off_pct'),
                off_ok=big([r for r in nonend if r['ok']], 'side_off_pct'), w_round=big([r for r in rows if r.get('round')], 'width_off_pct'), w_all=big(rows, 'width_off_pct'),
                w_ok=big([r for r in rows if r['ok']], 'width_off_pct'))
def pct_ok(stated, cands, dp):
    """stated like '+0.30' or '0.11'; True if it is one of the candidates at that rounding (sign must fit if a sign is written)"""
    v = float(stated); signed = stated[0] in '+-'
    for c in cands:
        if c is None: continue
        for d in (dp, 1):
            if (round(c, d) == round(v, d)) if signed else (round(abs(c), d) == round(abs(v), d)): return True
    return False
def check_gate_line(code, where, line, G, S, cfg):
    """the lead's gate line (status.json; the README row and the published landmarks.json must be the same string) against the gate files.
    G = facts of the side gate, S = facts of the strict gate or None"""
    passes = G['pass_'] and (S is None or S['pass_'])
    word = 'PASS' if line.startswith('PASS') else ('NOT PASSED' if line.startswith('NOT PASSED') or line.startswith('One line fails') else '?')
    if word == '?': add(code, 3, 0, where, 'verdict word not recognised: "%s"' % line[:40])
    elif (word == 'PASS') != passes: add(code, 3, 3, where, 'verdict "%s" but the gate files say side %s%s' % (line[:30], 'PASS' if G['pass_'] else 'FAIL', '' if S is None else ', strict front ' + ('PASS' if S['pass_'] else 'FAIL')))
    segs = [(line, G)]
    if S is not None and 'Side view against' in line: i = line.index('Side view against'); segs = [(line[:i], S), (line[i:], G)]
    for seg, X in segs:
        which = 'strict gate' if X is S else 'side gate'
        for m in re.finditer(r'(\d+) of (\d+) landmarks', seg):
            if (int(m.group(1)), int(m.group(2))) != (X['bad'], X['n']): add(code, 3, 2, where, '"%s": the %s has %d failed of %d' % (m.group(0), which, X['bad'], X['n']))
        for m in re.finditer(r'(?<!of )\b(\d+) (?:pole and grip )?landmarks( a dagger)?', seg):
            n = int(m.group(1)) * (2 if m.group(2) else 1)
            if n != X['n'] and not re.search(r'\d+ of %s landmarks' % m.group(1), seg): add(code, 3, 2, where, '"%s": the %s counts %d landmarks besides the two ends' % (m.group(0), which, X['n']))
        for m in re.finditer(r'[Tt]he other (\w+) pass', seg):
            k = WORDS.get(m.group(1).lower())
            if k is not None and k != X['n'] - X['bad']: add(code, 3, 2, where, '"%s": %d of %d pass in the %s' % (m.group(0), X['n'] - X['bad'], X['n'], which))
        for m in re.finditer(r'largest row offset ([+-]?\d+\.\d+) %', seg):
            if not pct_ok(m.group(1), [X['off_nonend'], X['off_counted'], X['off_all'], X['off_ok']], 2):
                add(code, 3, 2, where, '"%s": the %s has largest %+.2f %% (parts), %+.2f %% (with counted ends), %+.2f %% (all rows)' % (m.group(0), which, X['off_nonend'], X['off_counted'], X['off_all']))
        for m in re.finditer(r'\(largest ([+-]?\d+\.\d+) %', seg):
            if not pct_ok(m.group(1), [X['off_ok'], X['off_nonend']], 2): add(code, 3, 2, where, '"%s": largest row offset of the passing parts is %+.2f %%' % (m.group(0), X['off_ok']))
        for m in re.finditer(r'(?:largest (?:round-)?width offset|round widths within|widths within|round parts within) ([+-]?\d+\.\d+) %', seg):
            if not pct_ok(m.group(1), [X['w_round'], X['w_all'], X['w_ok']], 1):
                add(code, 3, 2, where, '"%s": the %s has largest round-width offset %s %%, largest of all widths %s %%' % (m.group(0), which, X['w_round'], X['w_all']))
    return word

def table_rows(lines, start):
    out = []; i = start + 2
    while i < len(lines) and lines[i].startswith('|'): out.append((i + 1, [c.strip() for c in lines[i].strip().strip('|').split('|')])); i += 1
    return out
def check_table(code, label, rows, L, what):
    if len(rows) != len(L['rows']): add(code, 3, 2, label, '%s table has %d lines, %s has %d' % (what, len(rows), 'the gate file', len(L['rows'])))
    for (ln, c), r in zip(rows, L['rows']):
        w = r.get('width'); exp = [r['name'], None, str(r['row']['front']), str(r['row']['side']), '%+.2f' % r['side_off_pct'], '%d / %d' % (w['front'], w['side']) if w else '-',
                                   '%+.1f %%' % r['width_off_pct'] if 'width_off_pct' in r else '-', 'ok' if r['ok'] else 'FAIL']
        names = ['name', 'found', 'front row', 'view row', 'offset', 'widths', 'width offset', 'gate']
        if len(c) != 8: add(code, 3, 2, '%s:%d' % (label, ln), '%s table line has %d cells' % (what, len(c))); continue
        CNT['table_lines'] += 1
        for k in (0, 2, 3, 4, 5, 6, 7):
            if c[k] != exp[k]: add(code, 3, 3 if k == 7 else 2, '%s:%d' % (label, ln), '%s table, "%s", %s: notes say "%s", gate file says "%s"' % (what, r['name'], names[k], c[k], exp[k]))

# ---------- one weapon ----------
PANEL_MEAN, PANEL_P = 3.0, 60   # set after the first run, see report
SUM = {}; STALE = {}; CNT = dict(table_lines=0, blender=0, bd195=0, json_landmarks=0)
def weapon(code):
    st = status[code]; pub = R + '/' + code
    cfg = json.load(open('%s/landmarks/%s.json' % (V, code))); work = '%s/%s/work/' % (V, code); out = '%s/%s/out/' % (V, code)
    LO = json.load(open(work + 'landmarks_out.json')); strict = cfg.get('front') == 'strict'
    LSO = json.load(open(work + 'landmarks_strict_out.json')) if strict else None
    kept = cfg['side']; sfront = cfg.get('strict_front') if strict else None
    files = sorted(os.listdir(pub)); info = dict(files=len(files))
    srcdirs = [out, '%s/profiles/out/%s/' % (V, code), '%s/outlines/out/%s/' % (V, code)]
    notes_pub = [f for f in files if f.endswith('and back views - notes.md')]
    # ----- check 7c: names
    for b in files:
        if not b.startswith(PRE + code + ' '): add(code, 7, 2, rel(pub + '/' + b), 'file name does not begin "%s%s "' % (PRE, code))
    # ----- check 1: bytes
    same = 0
    for b in files:
        src = [d + b for d in srcdirs if os.path.exists(d + b)]; p = pub + '/' + b
        if not src: add(code, 1, 3, rel(p), 'NO SOURCE: not in out/, profiles/out/ or outlines/out/ (changed %s)' % hm(mt(p))); continue
        if len(src) > 1: add(code, 1, 0, rel(p), 'two sources hold this name: %s' % ', '.join(rel(s) for s in src))
        s = src[0]
        if b in notes_pub:
            t = open(p).read(); top = t[:t.index(BEGIN)].rstrip() + '\n' if BEGIN in t else t.rstrip() + '\n'
            if BEGIN not in t: add(code, 1, 1, rel(p), 'the notes have no second-look block (no begin mark)')
            elif END not in t[t.index(BEGIN):] or t[t.index(END) + len(END):].strip(): add(code, 1, 1, rel(p), 'the second-look block has no end mark, or text stands after it')
            WR = re.compile(r'Written \w+day \w+ \d+, \d{4}, \d{1,2}:\d{2} [AP]M Mountain Time'); so = open(s).read().rstrip() + '\n'
            if top != so and WR.sub('W', top) == WR.sub('W', so):
                same += 1; add(code, 1, 1, rel(p), 'same words as out/\'s notes but for the "Written" stamp: published "%s", out/ "%s" (notes.py was run again in out/ after publishing; nothing else differs)' % (WR.search(top).group(0)[8:], WR.search(so).group(0)[8:]))
            elif top != so:
                a, c = top.rstrip().split('\n'), so.rstrip().split('\n'); d = [i for i in range(min(len(a), len(c))) if a[i] != c[i]]
                add(code, 1, 3, rel(p), 'STALE NOTES: the part above the mark is not out/\'s notes: %d and %d lines, %d lines differ, first at line %s: published "%s" | out/ "%s" (published changed %s, out/ %s)'
                    % (len(a), len(c), len(d) + abs(len(a) - len(c)), d[0] + 1 if d else min(len(a), len(c)) + 1, a[d[0]][:90] if d else '', c[d[0]][:90] if d else '', hm(mt(p)), hm(mt(s))))
            else: same += 1
        elif md5(p) != md5(s): STALE.setdefault((code, os.path.dirname(rel(s)), mt(s) > mt(p)), []).append((short(b, code), os.path.getsize(p), hm(mt(p)), os.path.getsize(s), hm(mt(s))))
        else: same += 1
    for d in srcdirs:
        if not os.path.isdir(d): add(code, 1, 2, rel(d), 'source folder is not there'); continue
        for f in sorted(os.listdir(d)):
            if f not in files and f != 'STOPPED.txt': add(code, 1, 2, rel(d + f), 'in the source folder but NOT PUBLISHED (changed %s)' % hm(mt(d + f)))
        if os.path.exists(d + 'STOPPED.txt'): add(code, 1, 1, rel(d + 'STOPPED.txt'), 'source carries STOPPED.txt')
    for b in st.get('files', []):
        if b not in files: add(code, 1, 2, 'status.json %s files' % code, 'names "%s", which is not in the published folder' % short(b, code))
    info['same'] = same
    # ----- check 2: the take
    lying = any(f.endswith('3840x2160.png') for f in files)
    if LO['side'] != kept: add(code, 2, 3, rel(work + 'landmarks_out.json'), 'gate file is for take %s, settings say %s' % (LO['side'], kept))
    if strict and LSO['side'] != sfront: add(code, 2, 3, rel(work + 'landmarks_strict_out.json'), 'strict gate file is for take %s, settings say %s' % (LSO['side'], sfront))
    def same_px(pubname, take, what):
        a = bgr(pub + '/' + pubname); b = bgr(work + take + '.png')
        if b is None: add(code, 2, 3, rel(pub + '/' + pubname), 'work/%s.png is not there' % take); return
        if lying: b = np.ascontiguousarray(np.rot90(b, 1))
        if a.shape != b.shape: add(code, 2, 3, rel(pub + '/' + pubname), '%s: size %s, work/%s.png turned back is %s' % (what, a.shape, take, b.shape)); return
        n = int((a != b).any(2).sum())
        if n: add(code, 2, 3, rel(pub + '/' + pubname), '%s is NOT the kept take: %d px differ from work/%s.png (take changed %s, published %s)' % (what, n, take, hm(mt(work + take + '.png')), hm(mt(pub + '/' + pubname))))
        return a
    vpng = [f for f in files if re.search(r' (side|top) view - \d+x\d+\.png$', f)]; spng = [f for f in files if re.search(r' strict front view - \d+x\d+\.png$', f)]
    side_img = None
    if len(vpng) != 1: add(code, 2, 3, rel(pub), '%d side/top view PNG in the folder' % len(vpng))
    else: side_img = same_px(vpng[0], kept, 'published view PNG')
    if strict:
        if len(spng) != 1: add(code, 2, 3, rel(pub), 'strict weapon with %d strict front PNG' % len(spng))
        else: same_px(spng[0], sfront, 'published strict front PNG')
    elif spng: add(code, 2, 2, rel(pub), 'a strict front PNG is published but the settings are not strict')
    sheet = [f for f in files if re.search(r' front, (side|top) and back views - \d+x\d+\.jpg$', f)]
    for b in sheet:      # the sheet cannot be made again here: times only
        dep = work + kept + '.png'
        if mt(dep) > mt(pub + '/' + b) + datetime.timedelta(seconds=5): add(code, 2, 0, rel(pub + '/' + b), 'for reading: the sheet (%s) is older than the kept take\'s file %s (%s); by time only, the take may have been written again with the same bytes' % (hm(mt(pub + '/' + b)), rel(dep), hm(mt(dep))))
        try:   # the sheet's side panel against the kept take reduced as sheet.py reduces it (guide lines left out)
            S_ = np.asarray(Image.open(pub + '/' + b).convert('RGB')).astype(int); tk = cv2.cvtColor(cv2.imread(dep), cv2.COLOR_BGR2RGB); i_ = 2 if strict else 1
            if lying:
                x0, y0, cw, ch = 0, 100 + i_ * (44 + 1080) + 44, 1920, 1080; tk = np.ascontiguousarray(np.rot90(tk, 1)); keep = np.ones((ch, cw), bool)
                for r in LO['rows']: keep[:, max(0, int(round(r['row']['front'] * 0.5)) - 2):int(round(r['row']['front'] * 0.5)) + 3] = False
            else:
                x0, y0, cw, ch = 430 + i_ * 1080, 156, 1080, 1920; keep = np.ones((ch, cw), bool); keep[:, :3] = False
                for r in LO['rows']: keep[max(0, int(round(r['row']['front'] * 0.5)) - 2):int(round(r['row']['front'] * 0.5)) + 3] = False
            ex = np.asarray(Image.fromarray(tk).resize((cw, ch), Image.LANCZOS)).astype(int); d_ = np.abs(S_[y0:y0 + ch, x0:x0 + cw] - ex).max(2)[keep]
            info['sheet_panel'] = (round(float(d_.mean()), 2), int(np.percentile(d_, 99.9)))
            if d_.mean() > PANEL_MEAN or np.percentile(d_, 99.9) > PANEL_P: add(code, 2, 3, rel(pub + '/' + b), 'the sheet\'s %s panel is NOT the kept take `%s` reduced: mean difference %.2f levels, 999 in 1000 px within %d levels (limits of this check: %.1f and %d)' % ('top' if lying else 'side', kept, d_.mean(), np.percentile(d_, 99.9), PANEL_MEAN, PANEL_P))
        except Exception as e: add(code, 2, 0, rel(pub + '/' + b), 'for reading: could not compare the sheet\'s panel with the take (%r)' % e)
    if len(sheet) != 1: add(code, 2, 2, rel(pub), '%d sheets in the folder' % len(sheet))
    T = None; np_ = None
    if len(notes_pub) != 1: add(code, 2, 3, rel(pub), '%d notes files in the folder' % len(notes_pub))
    else:
        np_ = pub + '/' + notes_pub[0]; T = open(np_).read(); NL = T.split('\n'); lab = '%s notes' % code
        top_end = lineno(T, T.index(BEGIN)) if BEGIN in T else len(NL) + 1
        for m in re.finditer(r'^- `([^`]+ (side|top) view - [^`]+\.png)` \(take `(\w+)`\)', T, re.M):
            if m.group(3) != kept: add(code, 2, 3, '%s:%d' % (lab, lineno(T, m.start())), 'Files line names take `%s`, the settings\' kept take is `%s`' % (m.group(3), kept))
            if m.group(1) not in files: add(code, 4, 2, '%s:%d' % (lab, lineno(T, m.start())), 'Files line names "%s", not in the folder' % short(m.group(1), code))
        if not re.search(r'^- `[^`]+ (side|top) view - [^`]+\.png` \(take `\w+`\)', T, re.M): add(code, 2, 1, lab, 'no Files line that names the take of the view PNG')
        for m in re.finditer(r'^- `[^`]+ strict front view - [^`]+\.png` \(take `(\w+)`\)', T, re.M):
            if m.group(1) != sfront: add(code, 2, 3, '%s:%d' % (lab, lineno(T, m.start())), 'Files line names strict front take `%s`, settings say `%s`' % (m.group(1), sfront))
        # Takes table
        if '## Takes' in T:
            i0 = NL.index('## Takes'); keptset = {}
            for i in range(i0 + 1, len(NL)):
                if NL[i].startswith('## '): break
                if NL[i].startswith('| ') and not NL[i].startswith('| take') and not NL[i].startswith('|---'):
                    c = [x.strip() for x in NL[i].strip().strip('|').split('|')]
                    if len(c) >= 3 and re.match(r'(\*\*)?(yes|kept)', c[2], re.I):
                        m = re.search(r'\bas `?((?:side|top|front|back)_t\w+)`?', c[2]); keptset[m.group(1) if m else c[0].strip('`')] = i + 1
            want = {kept} | ({sfront} if sfront else set())
            for k in want - set(keptset): add(code, 2, 3, '%s Takes table' % lab, 'kept take `%s` (settings) is not marked kept in the Takes table; marked kept: %s' % (k, ', '.join('`%s` (line %d)' % kv for kv in keptset.items()) or 'none'))
            for k in set(keptset) - want: add(code, 2, 2, '%s:%d' % (lab, keptset[k]), 'Takes table marks `%s` as kept; the settings\' kept take is `%s`%s' % (k, kept, (' and strict front `%s`' % sfront) if sfront else ''))
        else: add(code, 2, 1, lab, 'no "## Takes" heading')
        m = re.search(r'^Hand mends of `(\w+)`', T, re.M)
        rec = json.load(open(work + kept + '.json')) if os.path.exists(work + kept + '.json') else {}
        hmend = rec.get('hand_mend'); hmend = [hmend] if isinstance(hmend, str) else (hmend or [])
        if hmend and not m: add(code, 6, 2, lab, 'the kept take\'s record has %d hand-mend lines, the notes have no "Hand mends of" part' % len(hmend))
        if m and m.group(1) != kept: add(code, 2, 3, '%s:%d' % (lab, lineno(T, m.start())), '"Hand mends of `%s`", kept take is `%s`' % (m.group(1), kept))
        for h in hmend:
            if '- ' + h not in T: add(code, 6, 2, lab, 'hand-mend line of the record is not in the notes word for word: "%s..."' % h[:110])
        # placed takes table against the records
        for i, l in enumerate(NL[:top_end]):
            m = re.match(r'\| ((?:side|top|front|back)_t\w+) \| (\S+\.png) \| ([\d.]+) \| (\d+)-(\d+) \| (\d+)-(\d+)', l)
            if m:
                rp = work + m.group(1) + '.json'
                if not os.path.exists(rp): add(code, 6, 2, '%s:%d' % (lab, i + 1), 'Placed takes table names `%s`, no such record in work/' % m.group(1)); continue
                r = json.load(open(rp)); exp = (r['take'], '%.4f' % r['scale'], r['view_rows'][0], r['view_rows'][1], r['view_cols'][0], r['view_cols'][1]); got = (m.group(2), m.group(3)) + tuple(int(x) for x in m.groups()[3:])
                if exp != got: add(code, 6, 2, '%s:%d' % (lab, i + 1), 'Placed takes table, `%s`: notes say %s, record says %s' % (m.group(1), got, exp))
    # published landmarks.json
    pl = [f for f in files if f.endswith(' landmarks.json')]; PJ = None
    if len(pl) != 1: add(code, 2, 2, rel(pub), '%d landmarks.json in the folder' % len(pl))
    else:
        PJ = json.load(open(pub + '/' + pl[0])); lab2 = '%s landmarks.json' % code
        if PJ.get('side_view_take') != kept: add(code, 2, 3, lab2, 'side_view_take "%s", settings say "%s"' % (PJ.get('side_view_take'), kept))
        if PJ.get('strict_front_take') != sfront: add(code, 2, 3, lab2, 'strict_front_take "%s", settings say "%s"' % (PJ.get('strict_front_take'), sfront))
        for view, e in PJ.get('files', {}).items():
            for k, p in e.items():
                if isinstance(p, str) and p.startswith('/') and not os.path.exists(p): add(code, 4, 2, lab2, 'files.%s.%s names %s, which is not there' % (view, k, p))
            vt = kept if view in ('side', 'top', 'topview') else (sfront if (strict and view == 'front') else None)
            if vt:
                if os.path.basename(e.get('mask', '')) != vt + '_mask.png': add(code, 2, 3, lab2, 'files.%s.mask is %s, the kept take\'s mask is %s_mask.png' % (view, os.path.basename(e.get('mask', '')), vt))
                elif os.path.exists(e['mask']):
                    for dfile in [f for f in files if (' landmarks.json' in f or ' outline by ' in f)]:
                        if mt(e['mask']) > mt(pub + '/' + dfile) + datetime.timedelta(seconds=5): add(code, 1, 3, rel(pub + '/' + dfile), 'OLDER than the mask it is made from (%s, changed %s; this file %s): made before the take was changed' % (rel(e['mask']), hm(mt(e['mask'])), hm(mt(pub + '/' + dfile))))
                    for mc in PJ.get('mask_checks', []):
                        if mc.get('view') == view:
                            n = int((cv2.imread(e['mask'], 0) > 127).sum())
                            if n != mc.get('mask_px'): add(code, 1, 3, lab2, 'mask_checks.%s.mask_px says %s, the mask %s holds %d px at half cover now: the outline numbers are from an older mask' % (view, mc.get('mask_px'), os.path.basename(e['mask']), n))
                if os.path.basename(e.get('picture', '')) not in files and view != 'front': add(code, 2, 2, lab2, 'files.%s.picture "%s" is not in the published folder' % (view, short(os.path.basename(e.get('picture', '')), code)))
        for key, L in (('landmarks_front_against_side', LO), ('landmarks_approved_against_strict_front', LSO)):
            blk = PJ.get(key) or next((PJ[k] for k in PJ if k.startswith('landmarks_') and isinstance(PJ[k], dict) and ((k.endswith('strict_front')) == (L is LSO)) ), None)
            if L is None:
                continue
            if blk is None: add(code, 3, 2, lab2, 'no block "%s"' % key); continue
            if blk.get('take') != L['side']: add(code, 2, 3, lab2, '%s.take "%s", gate file is for "%s"' % (key, blk.get('take'), L['side']))
            if blk.get('length_px') != L['height_px']: add(code, 3, 2, lab2, '%s.length_px %s, gate file %s' % (key, blk.get('length_px'), L['height_px']))
            if len(blk['landmarks']) != len(L['rows']): add(code, 3, 2, lab2, '%s has %d landmarks, gate file %d' % (key, len(blk['landmarks']), len(L['rows'])))
            for a, r in zip(blk['landmarks'], L['rows']):
                w = r.get('width') or {}; u_ = 'column' if 'front_column' in a else 'row'; f_, s_ = ('approved', 'front') if 'approved_row' in a else ('front', next((k[:-len(u_) - 1] for k in a if k.endswith('_' + u_) and k != 'front_' + u_), 'side'))
                exp = {'name': r['name'], f_ + '_' + u_: r['row']['front'], s_ + '_' + u_: r['row']['side'], 'offset_pct_of_length': r['side_off_pct'], f_ + '_width': w.get('front'), s_ + '_width': w.get('side'), 'width_offset_pct': r.get('width_off_pct'), 'inside_the_gate': r['ok'], 'round': r.get('round'), 'kind': r['kind']}
                CNT['json_landmarks'] += 1
                for k in exp:
                    if k not in a: add(code, 3, 1, lab2, '%s, "%s": no key "%s"' % (key, r['name'], k))
                    elif a[k] != exp[k]: add(code, 3, 3 if k == 'inside_the_gate' else 2, lab2, '%s, "%s", %s: published %s, gate file %s' % (key, r['name'], k, a[k], exp[k]))
        if PJ.get('gate') != st['gate']: add(code, 3, 2, lab2, '"gate" is not status.json\'s gate line: published "%s..." | status "%s..."' % (str(PJ.get('gate'))[:100], st['gate'][:100]))
        if PJ.get('cautions') != st['cautions']: add(code, 3, 1, lab2, '"cautions" is not status.json\'s line: published "%s..." | status "%s..."' % (str(PJ.get('cautions'))[:100], st['cautions'][:100]))
    # CSV against the mask of the kept take (upright weapons): left and right end of every row
    for b in [f for f in files if f.endswith('.csv') and ' outline by row' in f]:
        rows = list(csv.reader(l for l in open(pub + '/' + b) if not l.startswith('#'))); hd = rows[0]
        mp = work + kept + '_mask.png'
        if 'side_left' in hd and os.path.exists(mp):
            m = cv2.imread(mp, 0) > 127; il, ir, i0 = hd.index('side_left'), hd.index('side_right'), 0; bad = 0; n = 0; first = None; seen = set()
            for r in rows[1:]:
                y = int(r[0]); seen.add(y); xs = np.where(m[y])[0]; exp = (str(xs[0]), str(xs[-1])) if len(xs) else ('', ''); n += 1
                if (r[il], r[ir]) != exp:
                    bad += 1; first = first or (y, (r[il], r[ir]), exp)
            miss = [int(y) for y in np.where(m.any(1))[0] if int(y) not in seen]
            if bad or miss: add(code, 1, 3, rel(pub + '/' + b), 'CSV is not the kept take\'s mask (%s_mask.png): %d of %d rows have another left or right end%s; %d mask rows are missing in the CSV' % (kept, bad, n, (', first at row %d: CSV %s, mask %s' % first) if first else '', len(miss)))
            info['csv_rows'] = n
    for b in [f for f in files if f.endswith('.csv') and ' outline by column' in f]:
        rows = list(csv.reader(l for l in open(pub + '/' + b) if not l.startswith('#'))); hd = rows[0]; mp = work + kept + '_mask.png'; tcol = [h for h in hd if h.endswith('_top') and not h.startswith('front')]
        if tcol and os.path.exists(mp):
            m = np.rot90(cv2.imread(mp, 0) > 127, 1); it, ib = hd.index(tcol[0]), hd.index(tcol[0][:-4] + '_bottom'); bad = 0; n = 0; first = None
            for r in rows[1:]:
                x = int(r[0]); ys = np.where(m[:, x])[0]; exp = (str(ys[0]), str(ys[-1])) if len(ys) else ('', ''); n += 1
                if (r[it], r[ib]) != exp: bad += 1; first = first or (x, (r[it], r[ib]), exp)
            if bad: add(code, 1, 3, rel(pub + '/' + b), 'CSV is not the kept take\'s mask (%s_mask.png): %d of %d columns have another top or bottom end, first at column %d: CSV %s, mask %s' % ((kept, bad, n) + first))
            info['csv_rows'] = n
        else: add(code, 1, 0, rel(pub + '/' + b), 'for reading: the by-column CSV was not compared with the mask (columns %s)' % hd)
    # outline curves: the json names its picture and mask
    for b in [f for f in files if f.endswith(' outline polygons.json')]:
        J = json.load(open(pub + '/' + b)); lab3 = rel(pub + '/' + b); view = J.get('view', '')
        vt = kept if re.match(r'(side|top)', view) else (sfront if view.startswith('strict') else None)
        mf = (J.get('check') or {}).get('mask_file', '')
        if J.get('picture') and not os.path.exists(J['picture']): add(code, 4, 2, lab3, '"picture" names %s, which is not there' % J['picture'])
        if vt:
            if os.path.basename(mf) != vt + '_mask.png': add(code, 2, 3, lab3, 'traced from %s, the kept take\'s mask is %s_mask.png' % (os.path.basename(mf), vt))
            elif os.path.exists(mf):
                if mt(mf) > mt(pub + '/' + b) + datetime.timedelta(seconds=5): add(code, 1, 3, lab3, 'OLDER than the mask it is traced from (%s changed %s; this file %s)' % (rel(mf), hm(mt(mf)), hm(mt(pub + '/' + b))))
                area = sum(p.get('area_px', 0) for p in J.get('pieces', [])); n = int((cv2.imread(mf, 0) > 127).sum())
                info.setdefault('area', []).append((view, round(area), n, round(100.0 * (area - n) / n, 3)))
        if J.get('frame') and tuple(J['frame']) != ((3840, 2160) if lying else (2160, 3840)): add(code, 4, 2, lab3, 'frame %s' % J['frame'])
        svg = b.replace(' outline polygons.json', ' outline for Blender.svg')
        if svg not in files: add(code, 4, 2, lab3, 'no SVG beside it ("%s")' % short(svg, code))
        else:
            h = open(pub + '/' + svg).read(1500); m = re.search(r'viewBox="0 0 (\d+) (\d+)"', h)
            if not m: add(code, 4, 0, rel(pub + '/' + svg), 'no viewBox "0 0 W H" in the first 1500 characters')
            elif (int(m.group(1)), int(m.group(2))) != tuple(J.get('frame', [])): add(code, 4, 2, rel(pub + '/' + svg), 'viewBox %sx%s, the polygons file says frame %s' % (m.group(1), m.group(2), J.get('frame')))
    # ----- check 3: the gate
    G = gate_facts(LO, cfg['landmarks']); S = gate_facts(LSO, cfg.get('strict_landmarks', cfg['landmarks'])) if strict else None
    info.update(n=G['n'], bad=G['bad'], gate='PASS' if G['pass_'] else 'FAIL', off=G['off_nonend'], w=G['w_round'], strict=('PASS' if S['pass_'] else 'FAIL') if S else '-')
    if T is not None:
        lab = '%s notes' % code; heads = [i for i, l in enumerate(NL[:top_end]) if l.startswith('| landmark | found |')]
        sec = lambda i: next((NL[j] for j in range(i, -1, -1) if NL[j].startswith('## ')), '')
        main = [i for i in heads if sec(i) == '## Numbers']; st_ = [i for i in heads if sec(i) == '## Strict front']
        if len(main) != 1: add(code, 3, 2, lab, '%d landmark tables under "## Numbers"' % len(main))
        else: check_table(code, lab, table_rows(NL, main[0]), LO, 'Numbers')
        if strict:
            if len(st_) != 1: add(code, 3, 2, lab, 'strict weapon with %d tables under "## Strict front"' % len(st_))
            else: check_table(code, lab, table_rows(NL, st_[0]), LSO, 'Strict front')
        m = re.search(r'^Gate \(every landmark[^)]*\): \*\*(\w+)\*\*\. Largest offset ([+-]\d+\.\d+) % \((.*?)\)\. MEASURED', T, re.M)
        if not m: add(code, 3, 2, lab, 'no line "Gate (every landmark ...): **PASS|FAIL**. Largest offset ..."')
        else:
            ln = lineno(T, m.start())
            if (m.group(1) == 'PASS') != LO['gate_pass']: add(code, 3, 3, '%s:%d' % (lab, ln), 'notes say gate **%s**, gate file says %s' % (m.group(1), 'PASS' if LO['gate_pass'] else 'FAIL'))
            worst = max(LO['rows'], key=lambda r: abs(r['side_off_pct']))   # over ALL rows, the two ends too, as tools/notes.py writes it since 2:09 AM Dec 4 (before: the rows that are not ends)
            if m.group(2) != '%+.2f' % worst['side_off_pct'] or m.group(3) != worst['name']: add(code, 3, 2, '%s:%d' % (lab, ln), 'notes say largest offset %s %% (%s), gate file %+.2f %% (%s)' % (m.group(2), m.group(3), worst['side_off_pct'], worst['name']))
        m = re.search(r'^Strict front gate: \*\*(\w+)\*\*', T, re.M)
        if strict and (not m or (m.group(1) == 'PASS') != LSO['gate_pass']): add(code, 3, 3, lab, 'strict front gate word in the notes: %s; gate file says %s' % (m.group(1) if m else 'none', 'PASS' if LSO['gate_pass'] else 'FAIL'))
        m = re.search(r'^Weapon length (\d+) px \((?:row|col)s (\d+) to (\d+) in the front\)', T, re.M)
        if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (LO['height_px'], LO['front_rows'][0], LO['front_rows'][1]):
            add(code, 3, 2, lab, 'weapon length line: notes %s, gate file (%d, %d, %d)' % (m.groups() if m else 'none', LO['height_px'], LO['front_rows'][0], LO['front_rows'][1]))
        m = re.search(r'^- Front the (?:side|top) view is placed on: `([^`]+)`', T, re.M)
        if m and m.group(1) != LO['front_file']: add(code, 3, 2, lab, 'front named in the notes is not the gate file\'s front_file')
        if m and not os.path.exists(m.group(1)): add(code, 4, 2, lab, 'front named in the notes is not there: %s' % m.group(1))
        # canvas and ground line against the ground check file and the picture
        m = re.search(r'^Canvas and ground \(MEASURED\): (.*?), (\d+)x(\d+), (\w+)\. Farther than 8 px from the weapon\'s outline (\d+) pixels.*?soft blended edge: (\d+) px not exactly the ground colour, reaching ([\d.]+) px', T, re.M)
        gc = json.load(open(work + 'ground_check.json')) if os.path.exists(work + 'ground_check.json') else None
        if m and gc:
            got = (m.group(1), int(m.group(2)), int(m.group(3)), m.group(4), int(m.group(5)), int(m.group(6)), float(m.group(7))); exp = (gc['file'], gc['size'][0], gc['size'][1], gc['mode'], gc['not_ground_farther_than_8px'], gc['soft_edge_px'], gc['soft_edge_reach_px'])
            if got != exp: add(code, 3, 2, '%s:%d' % (lab, lineno(T, m.start())), 'canvas and ground line: notes %s, ground_check.json %s' % (got[1:], exp[1:]))
            if vpng and Image.open(pub + '/' + vpng[0]).size != (got[1], got[2]): add(code, 4, 2, lab, 'canvas line says %dx%d, the PNG is %s' % (got[1], got[2], Image.open(pub + '/' + vpng[0]).size))
            if vpng and Image.open(pub + '/' + vpng[0]).mode != got[3]: add(code, 4, 2, lab, 'canvas line says mode %s, the PNG is %s' % (got[3], Image.open(pub + '/' + vpng[0]).mode))
        elif not m: add(code, 3, 1, lab, 'no "Canvas and ground (MEASURED)" line found')
    word = check_gate_line(code, 'status.json %s gate' % code, st['gate'], G, S, cfg)
    info['word'] = word
    # numbers of the gate line that are not in the kept take's gate files: for reading
    vals = set(); pairs = set()
    for L in [LO] + ([LSO] if strict else []):
        for r in L['rows']:
            vals.add(round(abs(r['side_off_pct']), 2)); vals.add(round(abs(r['side_off_pct']), 1)); pairs.add((r['row']['front'], r['row']['side']))
            if 'width_off_pct' in r: vals.add(round(abs(r['width_off_pct']), 1))
            if r.get('width'): pairs.add((r['width']['front'], r['width']['side']))
    for src, txt in (('status.json %s gate' % code, st['gate']), ('status.json %s cautions' % code, st['cautions'])):
        for m in re.finditer(r'([+-]?\d+(?:\.\d+)?) %', txt):
            v = abs(float(m.group(1)))
            if v not in vals and v not in (0.5, 5.0): add(code, 3, 0, src, 'for reading: "%s" is not an offset of the kept take\'s gate table (history, or stale?): "...%s..."' % (m.group(0), txt[max(0, m.start() - 70):m.end() + 20]))
        for m in list(re.finditer(r'\b(\d{2,4}) ?/ ?(\d{2,4})\b', txt)) + list(re.finditer(r'front row (\d+), side row (\d+)', txt)) + list(re.finditer(r'(\d+) px in the front, (\d+) px in the side', txt)):
            if (int(m.group(1)), int(m.group(2))) not in pairs: add(code, 3, 0, src, 'for reading: the pair "%s" is not a row pair or a width pair of the kept take\'s gate table: "...%s..."' % (m.group(0), txt[max(0, m.start() - 70):m.end() + 20]))
    # ----- check 4: names and sizes
    for b in files:
        m = re.search(r' - (\d+)x(\d+)\.(png|jpg)$', b)
        if b.endswith(('.png', '.jpg')):
            im = Image.open(pub + '/' + b)
            if not m: add(code, 4, 1, rel(pub + '/' + b), 'picture name carries no size')
            elif im.size != (int(m.group(1)), int(m.group(2))): add(code, 4, 3, rel(pub + '/' + b), 'name says %sx%s, the file is %dx%d' % (m.group(1), m.group(2), im.size[0], im.size[1]))
    if T is not None:
        for m in re.finditer(r'Fantasy RPG Weapon Pack 2 - ([A-Z]{2}\d+) [^`\n|*"<>]+?\.(?:png|jpg|md|csv|svg|json|txt)\b', T):
            nm = m.group(0); c2 = m.group(1)
            if '...' in nm: continue
            hit = [d for d in (R + '/' + c2, AP, '%s/%s/out' % (V, c2), '/home/user/workspace/mw/' + c2, R + '/pilot', os.path.dirname(R)) if os.path.exists(d + '/' + nm)]
            if not hit: add(code, 4, 2, '%s notes:%d' % (code, lineno(T, m.start())), 'names a file that is in none of: published folder, approved/, out/, mw/%s/, pilot/, references/masters/: "%s"' % (c2, nm.replace(PRE, '')))
            elif R + '/' + c2 not in hit and AP not in hit: add(code, 4, 0, '%s notes:%d' % (code, lineno(T, m.start())), 'for reading: names "%s", found only in %s' % (nm.replace(PRE, ''), ', '.join(rel(h) for h in hit)))
    # ----- check 5: times
    if T is not None:
        n, bare = check_times(code, np_, T, mt(np_), '%s notes' % code); info['stamps'] = (n, bare)
        m = re.search(r'Written (\w+day) (Dec \d+, \d{4}, \d{1,2}:\d{2} [AP]M) Mountain Time', open(out + notes_pub[0]).read() if os.path.exists(out + notes_pub[0]) else T)
        srcn = out + notes_pub[0]
        if not m: add(code, 5, 1, '%s notes' % code, 'no "Written <day> Dec N, 2026, H:MM AM Mountain Time" stamp')
        elif os.path.exists(srcn):
            t = datetime.datetime.strptime(m.group(2), '%b %d, %Y, %I:%M %p'); d = (mt(srcn) - t).total_seconds() / 60.0
            if not -1.0 <= d <= 3.0: add(code, 5, 1, '%s notes:3' % code, '"Written %s" but out/\'s notes file changed %s (%.0f minutes apart): the file was changed after notes.py wrote it, or copied' % (m.group(2), hm(mt(srcn)), d))
    try:
        tp = datetime.datetime.strptime('2026 ' + st['published'], '%Y %B %d, %I:%M %p')
        if tp > NOW + datetime.timedelta(minutes=1): add(code, 5, 2, 'status.json %s published' % code, '"%s" lies in the future (clock now %s)' % (st['published'], hm(NOW)))
        if tp.day not in (3, 4) or tp.month != 12: add(code, 5, 1, 'status.json %s published' % code, 'not Dec 3 or 4: "%s"' % st['published'])
        for b in files:
            if re.search(r' (side view|top view|strict front view) - \d+x\d+\.png$| front, (side|top) and back views - \d+x\d+\.jpg$', b) and mt(pub + '/' + b) > tp + datetime.timedelta(minutes=2):
                add(code, 5, 1, 'status.json %s published' % code, '"published %s" but %s carries the time %s: copied in later without a new line in status.json?' % (st['published'], short(b, code), hm(mt(pub + '/' + b))))
        info['published'] = st['published']
    except ValueError: add(code, 5, 1, 'status.json %s published' % code, 'cannot read the stamp "%s"' % st.get('published'))
    # ----- check 6: the lead's block and stale words
    if T is not None and BEGIN in T:
        sl = '%s/second/%s/second_look.md' % (V, code); ld = '%s/lead/named/%s.md' % (V, code); addl = []
        if os.path.exists(sl):
            t = open(sl).read().strip().split('\n'); body = [('#' + x) if x.startswith('## ') else x for x in t[1:]]
            addl += ['## Second look', '', 'A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.', ''] + body
        else: add(code, 6, 2, '%s notes' % code, 'the notes carry a second-look block but %s is not there' % rel(sl))
        if os.path.exists(ld): addl += ['', '## What the lead did with it', ''] + open(ld).read().strip().split('\n')
        blk = T[T.index(BEGIN) + len(BEGIN):T.index(END)].strip() if END in T else T[T.index(BEGIN) + len(BEGIN):].strip(); exp = '\n'.join(addl).strip()
        if blk != exp:
            a, c = blk.split('\n'), exp.split('\n'); d = [i for i in range(min(len(a), len(c))) if a[i] != c[i]]
            add(code, 6, 2, '%s notes:%d' % (code, lineno(T, T.index(BEGIN)) + 2 + (d[0] if d else min(len(a), len(c)))), 'STALE BLOCK: the appended block is not what second_look.md + lead/named/%s.md give now (%d and %d lines; second_look.md changed %s, named file %s, notes %s): published "%s" | now "%s"'
                % (code, len(a), len(c), hm(mt(sl)) if os.path.exists(sl) else '-', hm(mt(ld)) if os.path.exists(ld) else '-', hm(mt(np_)), a[d[0]][:80] if d else '', c[d[0]][:80] if d else ''))
        if not os.path.exists(ld): add(code, 6, 0, '%s notes' % code, 'for reading: no lead/named/%s.md, so the block has no "What the lead did with it"' % code)
        # take names in the lead's words that are not the kept take
        b0 = lineno(T, T.index(BEGIN)); i_lead = T.find('## What the lead did with it')
        if i_lead > 0:
            lt = T[i_lead:]
            for m in re.finditer(r'\b(?:side|top|front|back)_t\d+\w*', lt):
                if m.group(0) not in (kept, sfront): add(code, 6, 0, '%s notes:%d' % (code, lineno(T, i_lead + m.start())), 'for reading: the lead\'s lines name `%s`; the kept take is `%s`: "...%s..."' % (m.group(0), kept, lt[max(0, m.start() - 80):m.end() + 60].replace('\n', ' ')))
    for src, txt in (('status.json %s gate' % code, st['gate']), ('status.json %s cautions' % code, st['cautions'])):
        for m in re.finditer(r'\b(?:side|top|front|back)_t\d+\w*', txt):
            if m.group(0) not in (kept, sfront): add(code, 6, 0, src, 'for reading: names `%s`; the kept take is `%s`: "...%s..."' % (m.group(0), kept, txt[max(0, m.start() - 80):m.end() + 60]))
    # counts of exact-ground px quoted with a box: measured again on the published picture
    if T is not None and side_img is not None and not lying:
        Gd = np.array([112, 110, 110]); gm = (side_img[..., :3] == Gd).all(2); nbox = 0
        for m in re.finditer(r'(\d[\d,]*) px\b([^.;|\n]{0,45}?)rows (?:about )?(\d+) to (\d+), cols (?:about )?(\d+) to (\d+)', T):
            ctx = (T[max(0, m.start() - 45):m.start()] + m.group(0)).lower()
            if ('exact ground' not in ctx and 'exact-ground' not in ctx) or 'px and up' in ctx: continue
            n = int(m.group(1).replace(',', '')); y0, y1, x0, x1 = (int(m.group(k)) for k in (3, 4, 5, 6)); now = int(gm[y0:y1 + 1, x0:x1 + 1].sum()); nbox += 1
            if now != n:
                ln = lineno(T, m.start()); inlead = BEGIN in T and m.start() > T.index(BEGIN)
                add(code, 6, 0, '%s notes:%d' % (code, ln), '%s"%s": the published picture now holds %d px of exact ground in that box%s' % ('for reading: ', m.group(0)[:110], now, ' (in the appended block: history unless the lead\'s lines say what was done)' if inlead else ''))
        info['boxes'] = nbox
    # ----- check 7: rules of the house
    for p in [pub + '/' + f for f in files if f.endswith(('.md', '.json', '.svg', '.csv'))]:
        if os.path.getsize(p) > 3_000_000: continue
        t = open(p, errors='replace').read()
        if p.endswith(('.svg', '.csv')): t = t[:3000]
        for m in re.finditer(r'[^.\n|]*\bBlender\b[^.\n|]*', t):
            CNT['blender'] += 1
            s = m.group(0)
            if re.search(r'\b(tested|tried|imported|opened|loaded|verified|checked|works|worked|ran|proved|proven|confirmed)\b', s, re.I) and not re.search(r'\b(not|never|no one|nobody|nothing|untested|un-tested)\b', s, re.I):
                add(code, 7, 3, '%s:%d' % (rel(p), lineno(t, m.start())), 'speaks of Blender with a word of testing and no "not": "%s"' % s.strip()[:200])
        for m in re.finditer(r'[^.\n|]*\bBD195\b[^.\n|]*', t):
            CNT['bd195'] += 1
            w_ = approved_word(m.group(0)) if 'BD195' in NAF else None      # only while BD195 is on the not-approved list (it left it Dec 4, 2:00 PM)
            if BD195_APPROVED and stale_na(m.group(0)): add(code, 7, 3, '%s:%d' % (rel(p), lineno(t, m.start())), 'BD195 is approved, but: "%s"' % m.group(0).strip()[:200])
            if w_ is not None: add(code, 7, w_, '%s:%d' % (rel(p), lineno(t, m.start())), '%s"approved" in a sentence with BD195: "%s"' % ('' if w_ else 'for reading (the folder approved/, or a when/once/if sentence; no claim that it is approved): ', m.group(0).strip()[:200]))
    SUM[code] = info

for c in CODES:
    try: weapon(c)
    except Exception as e:
        import traceback; add(c, 0, 3, 'doccheck.py', 'THE SCRIPT STOPPED on this weapon: %s | %s' % (repr(e), traceback.format_exc().strip().split('\n')[-3].strip()))

for (code, sd, newer), L_ in sorted(STALE.items()):
    add(code, 1, 2 if newer else 3, sd + '/', '%d published file%s NOT the bytes of the source; the source is %s (%s): %s' % (len(L_), 's are' if len(L_) > 1 else ' is', 'NEWER: made again after publishing and not published again' if newer else 'OLDER than the published file', L_[0][4] if newer else L_[0][2],
        '; '.join('%s (published %d bytes %s, source %d bytes %s)' % x for x in L_)))
# ---------- README ----------
rp = R + '/README.md'; RT = open(rp).read(); RL = RT.split('\n')
if folders != CODES: add('README', 6, 3, 'views/', 'folders %s; status.json has %s' % (sorted(set(folders) - set(CODES)), sorted(set(CODES) - set(folders))))
na_in = sorted(c for c in NA if c in CODES); n_appr = len(CODES) - len(na_in)
if len(folders) != N_APPROVED + len(na_in): add('README', 6, 3, 'views/', '%d weapon folders, not %d (%d approved%s)' % (len(folders), N_APPROVED + len(na_in), N_APPROVED, ''.join(' + %s not approved' % c for c in na_in)))
m = re.search(r'^- (?:(\d+) of the|(All)) %d approved weapons' % N_APPROVED, RT, re.M)
if not m or (N_APPROVED if m.group(2) else int(m.group(1))) != n_appr: add('README', 6, 2, 'README.md', '"%s": status.json has %d approved weapons%s' % (m.group(0) if m else 'no count line', n_appr, ''.join(' and %s (not approved)' % c for c in na_in)))
# a not-approved front must carry its label wherever it is published
for c in na_in:
    e = NA[c]
    if not os.path.exists(e.get('picture', '')): add(c, 7, 3, 'mw/views/fronts_not_approved.json', 'the front named for %s is not there: %s' % (c, e.get('picture')))
    for f_ in sorted(os.listdir(R + '/' + c)) if os.path.isdir(R + '/' + c) else []:
        if f_.endswith('and back views - notes.md'):
            t_ = open(R + '/' + c + '/' + f_).read(); top_ = t_[:t_.index(BEGIN)] if BEGIN in t_ else t_
            if e.get('line') and e['line'] not in top_: add(c, 7, 3, rel(R + '/' + c + '/' + f_), 'the notes do not carry the not-approved line of fronts_not_approved.json: "%s..."' % e['line'][:80])
            if not re.search(r'not approved', top_[:600], re.I): add(c, 7, 3, rel(R + '/' + c + '/' + f_), 'the head of the notes (first 600 characters) does not say "not approved"')
        if f_.endswith('landmarks.json'):
            if not re.search(r'not approved', open(R + '/' + c + '/' + f_).read(), re.I): add(c, 7, 3, rel(R + '/' + c + '/' + f_), 'the published landmarks.json nowhere says "not approved"')
    row_ = next((l for l in RL if re.match(r'\| %s ' % c, l)), None)
    if row_ is None or 'NOT APPROVED' not in row_.split('|')[1]: add('README', 7, 3, 'README.md', 'the table row of %s does not say NOT APPROVED in its first cell' % c)
    if not re.search(r'^- [^\n]*\b%s\b[^\n]*NOT APPROVED' % c, RT, re.M): add('README', 7, 3, 'README.md', 'no line under "Where it stands" says that %s is NOT APPROVED' % c)
rows = {}
for i, l in enumerate(RL):
    m = re.match(r'\| ([A-Z]{2}\d+) [^|]*\| `([A-Z]{2}\d+)/` \| (.*) \| (.*) \|$', l)
    if m: rows[m.group(1)] = (i + 1, m.group(3), m.group(4), m.group(2))
for c in CODES:
    if c not in rows: add('README', 6, 3, 'README.md', 'no table row for %s (or the row says "not yet")' % c); continue
    ln, g, ca, fo = rows[c]
    if g != status[c]['gate']:
        k = next((i for i in range(min(len(g), len(status[c]['gate']))) if g[i] != status[c]['gate'][i]), min(len(g), len(status[c]['gate'])))
        add('README', 6, 2, 'README.md:%d' % ln, '%s row, gate cell is not status.json\'s line; they part at character %d: README "...%s" | status "...%s"' % (c, k, g[max(0, k - 30):k + 70], status[c]['gate'][max(0, k - 30):k + 70]))
    if ca != status[c]['cautions']: add('README', 6, 2, 'README.md:%d' % ln, '%s row, cautions cell is not status.json\'s line' % c)
    if fo != c: add('README', 6, 2, 'README.md:%d' % ln, '%s row names the folder %s' % (c, fo))
for c in rows:
    if c not in CODES: add('README', 6, 2, 'README.md:%d' % rows[c][0], 'table row for %s, which status.json does not have' % c)
ex = V + '/lead/extra.json'
if os.path.exists(ex):
    a = RT.index('## Where it stands'); b = RT.index('## What the pilot found'); sec = RT[a:b]
    for i, l in enumerate(json.load(open(ex)).get('lines', [])):
        if l not in sec: add('README', 6, 2, 'README.md "Where it stands"', 'line %d of lead/extra.json is not in the README word for word (extra.json changed %s, README %s): "%s..."' % (i + 1, hm(mt(ex)), hm(mt(rp)), l[:110]))
if mt(V + '/lead/status.json') > mt(rp) + datetime.timedelta(seconds=5): add('README', 6, 1, 'README.md', 'status.json was changed (%s) after the README (%s); rows compared above' % (hm(mt(V + '/lead/status.json')), hm(mt(rp))))
nR, bR = check_times('README', rp, RT, mt(rp), 'README.md')
m = re.search(r'^(December \d+, \d{4}, \d{1,2}:\d{2} [AP]M) Mountain Time\.', RT, re.M)
if m:
    t = datetime.datetime.strptime(m.group(1), '%B %d, %Y, %I:%M %p'); d = (mt(rp) - t).total_seconds() / 60.0
    if not -1.0 <= d <= 3.0: add('README', 5, 1, 'README.md:%d' % lineno(RT, m.start()), 'the stamp "%s" and the file\'s change time %s are %.0f minutes apart' % (m.group(1), hm(mt(rp)), d))
else: add('README', 5, 1, 'README.md', 'no date line under "Where it stands"')
for m in re.finditer(r'`((?:\.\./)?[\w./-]+/[\w./-]*)`', RT):
    p = m.group(1)
    if '...' in p or '<' in p or p.startswith('http'): continue
    if not os.path.exists(os.path.normpath(R + '/' + p)) and not re.match(r'[A-Z]{2}\d+/$', p):
        root_ = os.path.exists(os.path.normpath('/home/user/workspace/wap2/' + p))
        add('README', 4, 0 if root_ else 1, 'README.md:%d' % lineno(RT, m.start()), ('for reading: path `%s` is there from the repo root, not from the README\'s folder' if root_ else 'path `%s` is not there (looked from the README\'s folder and from the repo root)') % p)
for m in re.finditer(r'Fantasy RPG Weapon Pack 2 - ([A-Z]{2}\d+) [^`\n|*"<>]+?\.(?:png|jpg|md|csv|svg|json|txt)\b', RT):
    nm = m.group(0)
    if '...' in nm: continue
    if not any(os.path.exists(d + '/' + nm) for d in (R + '/' + m.group(1), AP, R + '/pilot')): add('README', 4, 2, 'README.md:%d' % lineno(RT, m.start()), 'names a file that is not in the weapon\'s folder, approved/ or pilot/: "%s"' % nm.replace(PRE, ''))
for m in re.finditer(r'[^.\n|]*\bBlender\b[^.\n|]*', RT):
    s = m.group(0)
    if re.search(r'\b(tested|tried|imported|opened|loaded|verified|checked|works|worked|ran|proved|proven|confirmed)\b', s, re.I) and not re.search(r'\b(not|never|no one|nobody|nothing|untested)\b', s, re.I):
        add('README', 7, 3, 'README.md:%d' % lineno(RT, m.start()), 'speaks of Blender with a word of testing and no "not": "%s"' % s.strip()[:200])
for m in re.finditer(r'[^.\n|]*\bBD195\b[^.\n|]*', RT):
    w_ = approved_word(m.group(0)) if 'BD195' in NAF else None
    if BD195_APPROVED and stale_na(m.group(0)): add('README', 7, 3, 'README.md:%d' % lineno(RT, m.start()), 'BD195 is approved, but: "%s"' % m.group(0).strip()[:200])
    if w_ is not None: add('README', 7, w_, 'README.md:%d' % lineno(RT, m.start()), '%s"approved" in a sentence with BD195: "%s"' % ('' if w_ else 'for reading (the folder approved/, or a when/once/if sentence; no claim that it is approved): ', m.group(0).strip()[:200]))
for m in re.finditer(r'\b(?:side|top|front|back)_t\d+\w*', RT):
    ln = lineno(RT, m.start()); c = next((k for k in rows if rows[k][0] == ln), None)
    kept_c = json.load(open('%s/landmarks/%s.json' % (V, c)))['side'] if c else None
    if c is None or m.group(0) != kept_c: add('README', 6, 0, 'README.md:%d' % ln, 'for reading: names `%s`%s: "...%s..."' % (m.group(0), (' (kept take of %s is `%s`)' % (c, kept_c)) if c else '', RT[max(0, m.start() - 80):m.end() + 60].replace('\n', ' ')))
bd = glob.glob(AP + '/*BD195*')
if bd and 'BD195' in NAF: add('RULES', 7, 3, 'references/approved/', 'BD195 files in approved/: %s' % ', '.join(os.path.basename(b) for b in bd))
st_times = check_times('status', V + '/lead/status.json', json.dumps({k: [v['gate'], v['cautions']] for k, v in status.items()}), NOW, 'status.json gate and cautions lines')

json.dump(dict(run=hm(NOW), findings=F, summary=SUM), open(HERE + '/findings.json', 'w'), indent=1, default=str)
# ---------- report ----------
o = ['# Words against files: the published side views', '',
     'Made by `doccheck.py` (trickster_a_worker). Clock at the run: **%s, 2026, Mountain Time** (MEASURED, the machine\'s clock in America/Boise).' % hm(NOW), '',
     'Scope: `wap2/references/masters/views/README.md` and the %d weapon folders, against `mw/views/lead/status.json`, `mw/views/landmarks/<CODE>.json`, `<CODE>/work/landmarks_out.json` (and `landmarks_strict_out.json`), `<CODE>/out/`, `<CODE>/work/`, `profiles/out/<CODE>/`, `outlines/out/<CODE>/`. Left out: `outlines/README.md`, `mw/hires/`, `pilot/`. Nothing was changed; no view tool was run.%s' % (len(folders), ' In scope under its label: %s, whose front is NOT APPROVED (front and label from `mw/views/fronts_not_approved.json`); the script asks that the notes, the published landmarks.json and the README say so, flags "approved" said of it, and flags any file of it in `references/approved/`.' % ', '.join(sorted(NA)) if NA else ''), '',
     'Everything in the tables below is MEASURED by the script unless a line says "for reading" (the script found the place, a person must judge it). My own reading is in the part "Read by hand" and is labelled STATED.', '',
     'Weights: **3** a file, a take or a verdict is wrong; **2** a number or a named file differs; **1** a time or a word; **0** for reading.', '']
CH = {0: 'script', 1: 'bytes', 2: 'take', 3: 'gate', 4: 'names, sizes', 5: 'times', 6: 'stale words', 7: 'house rules'}
o += ['## Overview', '', '| weapon | files | same bytes as source | kept take | gate files | 1 bytes | 2 take | 3 gate | 4 names | 5 times | 6 stale | 7 rules |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
def cell(code, k):
    fs = [f for f in F if f['code'] == code and f['check'] == k]; hard = [f for f in fs if f['weight'] > 0]; soft = len(fs) - len(hard)
    return ('OK' if not hard else '**%d**' % len(hard)) + (' (+%d to read)' % soft if soft else '')
for c in CODES:
    i = SUM.get(c, {}); cfg = json.load(open('%s/landmarks/%s.json' % (V, c)))
    o.append('| %s | %s | %s | %s | %s | %s |' % (c, i.get('files', '?'), i.get('same', '?'), '`%s`' % cfg['side'] + (', strict `%s`' % cfg['strict_front'] if cfg.get('front') == 'strict' else ''),
             'side %s, %s of %s failed%s' % (i.get('gate'), i.get('bad'), i.get('n'), '' if i.get('strict', '-') == '-' else '; strict %s' % i['strict']), ' | '.join(cell(c, k) for k in range(1, 8))))
o.append('| README | - | - | - | - | %s |' % ' | '.join(cell('README', k) for k in range(1, 8)))
o += ['', 'Read by the script: %d lines of the notes\' gate tables and %d landmarks of the published landmarks.json files against the gate files; %d sentences with the word Blender and %d with BD195 in the %d folders.' % (CNT['table_lines'], CNT['json_landmarks'], CNT['blender'], CNT['bd195'], len(folders))]
o += ['', 'Counts: %d findings with a weight, %d places for reading. Weapons with nothing weighted: %s.' % (sum(1 for f in F if f['weight'] > 0), sum(1 for f in F if f['weight'] == 0), ', '.join(c for c in CODES if not any(f['weight'] > 0 for f in F if f['code'] == c)) or 'none'), '']
for c in CODES + ['README', 'RULES', 'status']:
    fs = [f for f in F if f['code'] == c]
    if c in ('RULES', 'status') and not fs: continue
    o += ['## %s%s' % (c, (' ' + status[c]['name']) if c in status else ''), '']
    if c in SUM:
        i = SUM[c]; o += ['MEASURED: %s files published, %s the same bytes as their source (notes: the part above the mark). Gate files: side %s, %s landmarks besides the ends, %s failed, largest row offset of the parts %s %%, largest round-width offset %s %%%s. Stamps with a date read: %s; bare times: %s. Exact-ground boxes measured again: %s. Sheet\'s panel against the kept take reduced: mean difference %s levels, 999 in 1000 px within %s levels. CSV lines compared with the kept take\'s mask: %s.%s'
              % (i.get('files'), i.get('same'), i.get('gate'), i.get('n'), i.get('bad'), i.get('off'), i.get('w'), '' if i.get('strict', '-') == '-' else '; strict front gate %s' % i['strict'], i.get('stamps', ('?', '?'))[0], i.get('stamps', ('?', '?'))[1], i.get('boxes', 0), i.get('sheet_panel', ('?', '?'))[0], i.get('sheet_panel', ('?', '?'))[1], i.get('csv_rows', '?'),
                 (' Outline curves, area of the rings against the mask\'s px: ' + '; '.join('%s %d / %d (%+.3f %%)' % a for a in i['area']) + '.') if i.get('area') else ''), '']
    if not fs: o += ['OK: nothing found.', '']; continue
    o += ['| check | weight | where | finding |', '|---|---|---|---|']
    for f in sorted(fs, key=lambda f: (-f['weight'], f['check'])): o.append('| %d %s | %d | %s | %s |' % (f['check'], CH[f['check']], f['weight'], f['where'].replace('|', '/'), f['text'].replace('|', '/').replace('\n', ' ')))
    o.append('')
o += ['## Weighted findings of the script in one list (heaviest first)', '', 'The list the lead must fix, script and reading together, is further down.', '']
hard = sorted([f for f in F if f['weight'] > 0], key=lambda f: (-f['weight'], f['check'], f['code']))
ol = [f for f in hard if 'NEWER' in f['text'] and '/outlines/out/' in f['where']]; rest = [f for f in hard if f not in ol]
if ol: rest.insert(0, dict(weight=max(f['weight'] for f in ol), code='%d weapons (%s)' % (len(ol), ', '.join(f['code'] for f in ol)), where='mw/views/outlines/out/<CODE>/', text='%d published outline files (SVG and polygons.json) are NOT the bytes of the source; the source was made again after publishing (file by file in each weapon\'s table)' % sum(int(f['text'].split(' ')[0]) for f in ol)))
o += ['%d. [%d] %s, %s: %s' % (k + 1, f['weight'], f['code'], f['where'], f['text']) for k, f in enumerate(rest)] or ['Nothing.']
o.append('')
hp = HERE + '/hand_read.md'
if os.path.exists(hp): o += [open(hp).read().rstrip(), '']
open(HERE + '/report.md', 'w').write('\n'.join(o) + '\n')
print('clock', hm(NOW), '| weighted findings', len(hard), '| for reading', sum(1 for f in F if f['weight'] == 0), '| by weight', {w: sum(1 for f in F if f['weight'] == w) for w in (3, 2, 1, 0)})
print('by check', {CH[k]: sum(1 for f in F if f['check'] == k and f['weight'] > 0) for k in CH})
