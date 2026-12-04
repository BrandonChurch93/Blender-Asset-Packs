# job D part a: every file of the package against its source, by sha256; pictures against my job C records. Reads only.
import json, os, glob, hashlib, time
W = '/home/user/workspace'; B = W + '/access-test/lead/references/build-aids'
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
CS = json.load(open('res_partC_closedsame.json'))['results']; CT = json.load(open('res_closedtest.json'))
T0 = os.path.getmtime('prevD/res_manifest.json') if False else None
jobC = os.path.getmtime('res_partC_closedsame.json')  # written during job C
res = dict(pictures=0, pictures_same_as_a_source=0, pictures_newer_than_job_C=[], pictures_no_source=[], text=dict(notes=[0, 0], measures=[0, 0], second_look=[0, 0]), text_differ=[], masks_with_job_C_hash=[0, 0], other_text={})
srcsha = {}
def ssha(p):
    if p not in srcsha: srcsha[p] = sha(p)
    return srcsha[p]
for d in sorted(glob.glob(B + '/*/')) + [B + '/not-approved/BD195/']:
    if d.endswith('not-approved/'): continue
    code = os.path.basename(d.rstrip('/'))
    for f in sorted(os.listdir(d)):
        p = d + f; s = sha(p); ext = f.rsplit('.', 1)[-1].lower()
        if code == 'BD195': hc = ['BD195A', 'BD195B']
        else: hc = [code]
        if ext in ('png', 'jpg', 'svg'):
            res['pictures'] += 1
            cands = [W + '/mw/hires/%s/out/%s' % (h, f) for h in hc] + [W + '/wap2/references/masters/views/%s/%s' % (code, f), W + '/wap2/references/approved/' + f, W + '/wap2/references/masters/' + f]
            cands = [c for c in cands if os.path.exists(c)]
            if not cands: res['pictures_no_source'].append(code + '/' + f)
            elif any(ssha(c) == s for c in cands): res['pictures_same_as_a_source'] += 1
            else: res['pictures_no_source'].append('DIFFERS ' + code + '/' + f)
            if os.path.getmtime(p) > jobC or any(os.path.getmtime(c) > jobC for c in cands): res['pictures_newer_than_job_C'].append(code + '/' + f)
            if 'outline mask closed for tracing' in f:
                for h in hc:
                    if ('as picked' in f) == (h == 'BD195A') or code != 'BD195':
                        res['masks_with_job_C_hash'][0] += 1; res['masks_with_job_C_hash'][1] += int(CS[h]['sha256'] == s) if h in CS else 0
            elif 'front view outline mask - ' in f and '3600' in f or ('front view outline mask' in f and '6400x3600' in f and 'closed' not in f):
                for h in hc:
                    if code != 'BD195' or ('as picked' in f) == (h == 'BD195A'):
                        res['masks_with_job_C_hash'][0] += 1; res['masks_with_job_C_hash'][1] += int(CT[h]['plain_mask_sha256'] == s)
        else:
            kind = 'second_look' if f.endswith('second look.md') else 'measures' if f.endswith('rendered resolution - measures.json') or ('rendered resolution' in f and f.endswith('measures.json')) else 'notes' if 'rendered resolution' in f and f.endswith('notes.md') else None
            if kind is None: res['other_text'][ext] = res['other_text'].get(ext, 0) + 1; continue
            h = hc[0] if code != 'BD195' else ('BD195A' if 'as picked' in f else 'BD195B')
            src = W + '/mw/hires/second/%s/look.md' % h if kind == 'second_look' else W + '/mw/hires/%s/out/%s' % (h, 'measures.json' if kind == 'measures' else f)
            res['text'][kind][0] += 1
            if os.path.exists(src) and sha(src) == s: res['text'][kind][1] += 1
            else: res['text_differ'].append([code + '/' + f, 'source there' if os.path.exists(src) else 'no source at ' + src])
res['job_C_time_utc'] = time.strftime('%H:%M:%S', time.gmtime(jobC))
print(json.dumps({k:v for k,v in res.items() if k!='pictures_no_source'}, indent=0)[:3000]); print('no same-named source (masks and BD195 finals, covered by check.py bytes):', len(res['pictures_no_source']), [x for x in res['pictures_no_source'] if x.startswith('DIFFERS')]); json.dump(res, open('res_d2.json', 'w'), indent=1)
