# Usage: python3 alpha_check.py CODE            -> long slits and strips (100 hi-res px or longer) in both hi-res masks, and whether the approved alpha (mw/CODE/final_alpha.png) has them at the same place
#        python3 alpha_check.py CODE X0 Y0 X1 Y1 -> the same for one hi-res box only, with the mask values across it
# Reads only. Frame pixel = (hi-res + 0.5) * 0.6 - 0.5. Written by trickster_b_worker for the lead's ruling of 1:40 AM MT, Dec 4, 2026.
import sys, glob, numpy as np, cv2
from PIL import Image
code=sys.argv[1]; d='/home/user/workspace/mw/hires/%s/out/'%code
M=np.asarray(Image.open(glob.glob(d+'*outline mask - 3600*.png')[0]).convert('L'))
C=np.asarray(Image.open(glob.glob(d+'*closed for tracing - 3600*.png')[0]).convert('L'))
ap='/home/user/workspace/mw/%s/final_alpha.png'%code
A=np.asarray(Image.open(ap).convert('L')); print(code,'approved alpha',ap,A.shape[::-1])
def parts(X,inv):
    b=((X<128) if inv else (X>=128)).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(b,connectivity=4)
    big=int(np.argmax(st[1:,4]))+1 if n>1 else 0
    return n,lab,st,big
def longones(X,inv,minlen):
    n,lab,st,big=parts(X,inv); out=[]
    for i in range(1,n):
        if i==big: continue
        x,y,w,h,a=[int(v) for v in st[i]]
        if max(w,h)>=minlen and a<=max(w,h)*12: out.append((a,[x,y,x+w,y+h]))
    return sorted(out,reverse=True)
def f(v): return (v+0.5)*0.6-0.5
fa={True:parts(A,True),False:parts(A,False)}
def in_alpha(box,inv):
    n,lab,st,big=fa[inv]; x0,y0,x1,y1=[int(round(f(v))) for v in box]
    sub=lab[max(0,y0-2):y1+3,max(0,x0-2):x1+3]; ids=[k for k in np.unique(sub) if k and k!=big]
    best=max(ids,key=lambda k:st[k][4]) if ids else None
    if best is None: return 'approved alpha: nothing closed there at half cover'
    x,y,w,h,a=[int(v) for v in st[best]]
    return 'approved alpha has it: %d frame px, frame box [%d, %d, %d, %d] (%d long; x 5/3 = %d hi-res px long)'%(a,x,y,x+w,y+h,max(w,h),round(max(w,h)/0.6))
if len(sys.argv)>=6:
    b=[int(v) for v in sys.argv[2:6]]; print('box',b); print(' slit (below half cover):',in_alpha(b,True)); print(' strip (island at half cover):',in_alpha(b,False))
    yc=(b[1]+b[3])//2; xa,xb=b[0]-6,b[2]+6; fy=int(round(f(yc)))
    print(' hi-res row',yc,'x',xa,'..: mask',M[yc,xa:xb].tolist()); print('   closed mask',C[yc,xa:xb].tolist())
    print(' approved alpha row',fy,'x',int(round(f(xa))),'..:',A[fy,int(round(f(xa))):int(round(f(xb)))+1].tolist())
else:
    for nm,X in (('outline mask',M),('closed mask',C)):
        for kind,inv in (('slit (closed region below half cover)',True),('strip (island at half cover)',False)):
            L=longones(X,inv,100); print(nm,kind,'100 px or longer:',len(L))
            for a,b in L[:12]: print('  ',a,'px',b,'->',in_alpha(b,inv))
