# Cut a new blade into the delivered picture. Outside the blade mask every pixel is the delivered picture's own.
# usage: compose.py <frame picture holding the new blade> <out.png>
import sys, numpy as np, cv2
D='/home/user/workspace/mw/SW127/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 2160x3840.png'
G=np.array([112,110,110],np.float32)   # ground, BGR
def compose(T):
    dl=cv2.imread(D); M=cv2.imread('/home/user/workspace/mw/SW127R/blade_mask.png',0)>0
    a=cv2.imread('/home/user/workspace/mw/SW127/final_alpha.png',0).astype(np.float32)/255.0
    Tf=T.astype(np.float32)
    band=M & ~(cv2.erode(M.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(51,51)))>0)
    ground_like=band & (np.abs(Tf-G).max(2)<28)
    # only ground that is joined to the outside of the weapon counts (a notch in the edge, a thinner outline)
    outside=(a<=0.02)
    n,lab=cv2.connectedComponents(((ground_like|outside)).astype(np.uint8),connectivity=8)
    keep=np.zeros(n,bool); keep[np.unique(lab[outside])]=True; keep[0]=False
    ground_like&=keep[lab]
    notsolid=cv2.dilate(ground_like.astype(np.uint8),np.ones((7,7),np.uint8))>0
    solid=M & ~notsolid & (a>=0.98)
    # every blade pixel that is not solid takes the colour of the nearest solid blade pixel
    _,idx=cv2.distanceTransformWithLabels((~solid).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(solid); lut=np.zeros((idx.max()+1,3),np.float32); lut[idx[ys,xs]]=Tf[ys,xs]
    F=lut[idx]
    out=dl.copy().astype(np.float32)
    out[M]=(a[...,None]*F+(1-a[...,None])*G)[M]
    out=np.clip(out+0.5,0,255).astype(np.uint8)
    out[~M]=dl[~M]
    return out,int(notsolid[M].sum()),int((ground_like).sum())
if __name__=='__main__':
    o,ns,gl=compose(cv2.imread(sys.argv[1])); cv2.imwrite(sys.argv[2],o); print('blade px filled from a neighbour (edge band and notches):',ns,'| of them ground showing inside the outline:',gl)
