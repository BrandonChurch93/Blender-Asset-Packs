# Fit a design take (a picture of the 9:16 crop) back onto the full frame.
# usage: fit.py take.png out_frame.png  -> the delivered frame with the crop area replaced by the fitted take
import sys, json, numpy as np, cv2
D='/home/user/workspace/mw/SW127/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 2160x3840.png'
c=json.load(open('/home/user/workspace/work/recut/design_crop.json')); x0,y0,w,h=c['x'],c['y'],c['w'],c['h']
def fit(take_path):
    full=cv2.imread(D); ref=full[y0:y0+h,x0:x0+w]
    bm=cv2.imread('/home/user/workspace/mw/SW127R/blade_mask.png',0)[y0:y0+h,x0:x0+w]
    t=cv2.imread(take_path); t=cv2.resize(t,(w,h),interpolation=cv2.INTER_AREA)
    g1=cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY).astype(np.float32); g2=cv2.cvtColor(t,cv2.COLOR_BGR2GRAY).astype(np.float32)
    # fit on everything that is not blade (spine, pearls, heart, wing, outline against the ground)
    msk=(cv2.dilate(bm,np.ones((9,9),np.uint8))==0).astype(np.uint8)*255
    s=0.5
    a1=cv2.resize(g1,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); a2=cv2.resize(g2,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); mm=cv2.resize(msk,(a1.shape[1],a1.shape[0]),interpolation=cv2.INTER_NEAREST)
    M=np.eye(2,3,dtype=np.float32)
    cc,M=cv2.findTransformECC(a1,a2,M,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),mm,5)
    M[:,2]/=s
    out=cv2.warpAffine(t,M,(w,h),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    fr=full.copy(); fr[y0:y0+h,x0:x0+w]=out
    return fr,float(cc),M
if __name__=='__main__':
    fr,cc,M=fit(sys.argv[1]); cv2.imwrite(sys.argv[2],fr); print('fit',round(cc,4),np.round(M,4).tolist())
