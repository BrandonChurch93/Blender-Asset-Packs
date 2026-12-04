"""Lead's own check of a hi-res front view against the approved picture. No picture model.
  python3 check_hires.py CODE [CODE ...]
Independent of the worker's tool: other filters, other weapon rule (picture pixels, not the alpha)."""
import sys, glob, json, numpy as np, cv2
AP = '/home/user/workspace/wap2/references/approved/'
HR = '/home/user/workspace/mw/hires/'
G = np.array([112, 110, 110], np.int16)  # BGR of 110,110,112
# Not approved yet (made ahead of Brandon's pick): the picture is named here, it is not in references/approved.
NOT_APPROVED = {'BD195A': '/home/user/workspace/mw/BD195/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture - 2160x3840.png',
                'BD195B': '/home/user/workspace/mw/BD195/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png'}
def one(code, level=''):
    a = [NOT_APPROVED[code]] if code in NOT_APPROVED else [f for f in glob.glob(AP + '*' + code + '*.png')]
    h = [f for f in glob.glob(HR + code + '/out/*front view at rendered resolution*.png')]
    m = [f for f in glob.glob(HR + code + '/out/*front view outline mask *- *.png') if 'closed for tracing' not in f]
    if len(a) != 1 or len(h) != 1 or len(m) != 1: return print(code, 'FILES?', len(a), len(h), len(m))
    A = cv2.imread(a[0]); H = cv2.imread(h[0]); M = cv2.imread(m[0], 0)
    ah, aw = A.shape[:2]; hh, hw = H.shape[:2]
    r = {'code': code, 'approved': [aw, ah], 'hires': [hw, hh], 'ratio': round(hw / aw, 4), 'ratio_ok': bool(hw * ah == aw * hh),
         'mask_size_ok': bool(M.shape[:2] == H.shape[:2]),
         'corners': [H[0, 0, ::-1].tolist(), H[-1, -1, ::-1].tolist(), H[0, -1, ::-1].tolist(), H[-1, 0, ::-1].tolist()]}
    offg = np.abs(H.astype(np.int16) - G).max(2)
    r['ground_px_not_exact_where_mask_0'] = int(((M == 0) & (offg > 0)).sum())
    r['mask_values'] = int(len(np.unique(M)))
    # weapon in the approved picture, by the picture itself
    wa = np.abs(A.astype(np.int16) - G).max(2) > 12
    for name, R in (('area', cv2.resize(H, (aw, ah), interpolation=cv2.INTER_AREA)), ('lanczos', cv2.resize(H, (aw, ah), interpolation=cv2.INTER_LANCZOS4))):
        d = np.abs(R.astype(np.int16) - A.astype(np.int16)).max(2)[wa]
        r['reduced_' + name] = {'mean': round(float(d.mean()), 3), 'p999': round(float(np.percentile(d, 99.9)), 2), 'max': int(d.max()), 'share_over_4': round(float((d > 4).mean()), 5)}
    Mr = cv2.resize(M, (aw, ah), interpolation=cv2.INTER_AREA) > 127
    r['outline_iou_picture_rule'] = round(float((Mr & wa).sum() / max(1, (Mr | wa).sum())), 5)
    # rows and cols of the weapon, in approved pixels
    ys, xs = np.where(M > 127); r['hires_rows_cols_in_approved_px'] = [round(ys.min() * ah / hh), round(ys.max() * ah / hh), round(xs.min() * aw / hw), round(xs.max() * aw / hw)]
    ys, xs = np.where(wa); r['approved_rows_cols'] = [int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())]
    # sharpness against a plain cubic enlargement (weapon interior only)
    U = cv2.resize(A, (hw, hh), interpolation=cv2.INTER_CUBIC)
    inner = cv2.erode((M > 127).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    gh = cv2.cvtColor(H, cv2.COLOR_BGR2GRAY).astype(np.float32); gu = cv2.cvtColor(U, cv2.COLOR_BGR2GRAY).astype(np.float32)
    lh = cv2.Laplacian(gh, cv2.CV_32F)[inner]; lu = cv2.Laplacian(gu, cv2.CV_32F)[inner]
    r['laplacian_energy_vs_cubic'] = round(float((lh ** 2).mean() / max(1e-9, (lu ** 2).mean())), 3)
    # detail that a reduce-and-enlarge loses (what lives above the approved size)
    def beyond(g):
        s = cv2.resize(cv2.resize(g, (aw, ah), interpolation=cv2.INTER_AREA), (hw, hh), interpolation=cv2.INTER_CUBIC)
        return float(np.sqrt(((g - s)[inner] ** 2).mean()))
    r['rms_beyond_approved_size'] = {'hires': round(beyond(gh), 3), 'cubic_enlarged': round(beyond(gu), 3)}
    print(json.dumps(r))
for c in sys.argv[1:]: one(c)
