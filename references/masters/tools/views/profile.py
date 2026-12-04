"""Row profiles of the front and a placed view: width of the run of weapon pixels that crosses the long axis, row by row.
  python3 profile.py CODE VIEW_NAME [step]     (VIEW_NAME like side_t1)"""
import sys, glob, json, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
V = '/home/user/workspace/mw/views/'   # the front picture comes from vcommon.front (vcommon.front_source)
G = np.array([110, 110, 112])
def front_mask(code):
    import vcommon; rgb, m, _ = vcommon.front(code); return m, rgb
def axis_col(m):
    r = np.where(m.any(1))[0]; t, b = r[0], r[-1]; lo = m[int(b - 0.10 * (b - t)):b + 1]; c = np.where(lo.any(0))[0]; return int(round((c[0] + c[-1]) / 2))
def run(m, ax):
    """per row: left and right end of the run of weapon pixels through column ax (or -1), and the full extent"""
    H = m.shape[0]; L = np.full(H, -1); R = np.full(H, -1); EL = np.full(H, -1); ER = np.full(H, -1)
    for y in range(H):
        row = m[y]; xs = np.where(row)[0]
        if len(xs): EL[y], ER[y] = xs[0], xs[-1]
        if row[ax]:
            l = ax
            while l > 0 and row[l - 1]: l -= 1
            r = ax
            while r < len(row) - 1 and row[r + 1]: r += 1
            L[y], R[y] = l, r
    return L, R, EL, ER
if __name__ == '__main__':
    code, name = sys.argv[1:3]; step = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    import vcommon; _, frgb = front_mask(code); fm = vcommon.solid(frgb); vm = vcommon.solid(vcommon.placed(code, name))   # same recipe for both, see vcommon.solid
    import vcommon; fa, va = vcommon.axis(code, 'front', fm), vcommon.axis(code, 'side', vm); print('axis col front', fa, 'view', va)
    fL, fR, fEL, fER = run(fm, fa); vL, vR, vEL, vER = run(vm, va)
    for y in range(140, 3700, step):
        print(y, 'front run %4d ext %4d | view run %4d ext %4d' % (fR[y] - fL[y] + 1 if fL[y] >= 0 else 0, fER[y] - fEL[y] + 1 if fEL[y] >= 0 else 0,
                                                              vR[y] - vL[y] + 1 if vL[y] >= 0 else 0, vER[y] - vEL[y] + 1 if vEL[y] >= 0 else 0))
