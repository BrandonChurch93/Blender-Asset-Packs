# Two small mends on recut B, inside the blade only (model's own pixels, smoothed by hand; no other picture used):
# 1. the fine dotted grain the design take drew in the tip (rows 152-800; section 1 is the base there) is smoothed
#    with an edge-keeping filter, so the facet lines stay;
# 2. a faint burst of short light strokes beside a fracture plane near x 940, y 1730 is painted over from its surround.
import numpy as np, cv2
p='/home/user/workspace/mw/SW127B/recut_final.png'; f=cv2.imread(p); o=f.copy()
M=cv2.imread('/home/user/workspace/mw/SW127R/blade_mask.png',0)>0
inner=cv2.erode(M.astype(np.uint8),np.ones((7,7),np.uint8))>0
y0,y1=140,860; reg=f[y0:y1].copy()
bl=cv2.bilateralFilter(reg,7,16,3)
w=np.zeros(f.shape[:2],np.float32); w[152:760]=1; w=cv2.GaussianBlur(w,(0,0),25)*inner
ww=w[y0:y1][...,None]; f[y0:y1]=np.clip(reg*(1-ww)+bl*ww+0.5,0,255).astype(np.uint8)
bx=(922,1706,958,1752); x0,ya,x1,yb=bx; sub=f[ya:yb,x0:x1]
g=cv2.cvtColor(sub,cv2.COLOR_BGR2GRAY).astype(np.float32); med=cv2.medianBlur(sub,9); gm=cv2.cvtColor(med,cv2.COLOR_BGR2GRAY).astype(np.float32)
mk=((g-gm)>4).astype(np.uint8); mk[:, :4]=0; mk[:, -6:]=0; mk=cv2.dilate(mk,np.ones((3,3),np.uint8))
f[ya:yb,x0:x1]=cv2.inpaint(sub,mk*255,3,cv2.INPAINT_TELEA)
f[~M]=o[~M]
cv2.imwrite(p,f); print('grain: px changed',int((f!=o).any(2)[:900].sum()),'| burst: px painted over',int(mk.sum()))
a=f[1660:1800,865:1005]; b=f[270:410,1200:1340]
cv2.imwrite('/tmp/hl/z2.png',np.hstack([cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST),cv2.resize(b,None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST)]))
cv2.imwrite('/tmp/hl/fB_v1b.jpg',np.hstack([o[130:910,820:1440],f[130:910,820:1440]]),[cv2.IMWRITE_JPEG_QUALITY,93])
# 1b. the strip beside the back of the point (x 1232-1300, y 262-425), where the grain is densest, gets a stronger pass
o2=f.copy(); xs0,ys0,xs1,ys1=1222,250,1310,440
sub=f[ys0:ys1,xs0:xs1]; bl=cv2.bilateralFilter(cv2.bilateralFilter(sub,9,30,4),9,30,4)
w=np.zeros(f.shape[:2],np.float32); w[262:425,1232:1300]=1; w=cv2.GaussianBlur(w,(0,0),5)*inner; ww=w[ys0:ys1,xs0:xs1][...,None]
f[ys0:ys1,xs0:xs1]=np.clip(sub*(1-ww)+bl*ww+0.5,0,255).astype(np.uint8); f[~M]=o[~M]
cv2.imwrite(p,f); print('strip: px changed',int((f!=o2).any(2).sum()))
b=f[270:410,1200:1340]; cv2.imwrite('/tmp/hl/z3.png',np.hstack([cv2.resize(o[270:410,1200:1340],None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST),cv2.resize(b,None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST)]))
