# Draw a facet plan on the delivered blade (lightness only; colours stay), as the input of design take 3.
# usage: guide.py A|B
import sys, json, numpy as np, cv2
ver=sys.argv[1]
D='/home/user/workspace/mw/SW127/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 2160x3840.png'
im=cv2.imread(D); m=cv2.imread('/home/user/workspace/mw/SW127R/blade_mask.png',0)>0
H,W=m.shape; rows=np.where(m.any(1))[0]; yt,yb=int(rows[0]),int(rows[-1])
xl=np.zeros(H); xr=np.zeros(H)
for y in rows:
    xs=np.where(m[y])[0]; xl[y]=xs[0]; xr[y]=xs[-1]
k=np.ones(31)/31
xl[yt:yb+1]=np.convolve(np.pad(xl[yt:yb+1],15,mode='edge'),k,'valid'); xr[yt:yb+1]=np.convolve(np.pad(xr[yt:yb+1],15,mode='edge'),k,'valid')
def P(u,y):
    y=float(np.clip(y,yt,yb)); yi=int(round(y)); return (xl[yi]+u*(xr[yi]-xl[yi]), y)
rng=np.random.default_rng(127 if ver=='A' else 271)
if ver=='A': levels=[0,.07,.42,.78,1]; kinds=['quad','tri','tri','quad']; step=340; sstep=340; amp=9
else:        levels=[0,.06,.27,.49,.71,.86,1]; kinds=['quad','tri','tri','tri','quad','quad']; step=150; sstep=112; amp=12
def ys_for(st,phase,jit):
    n=int(np.ceil((yb-yt)/st))+1
    ys=[yt]+[yt+(i+phase)*st+rng.uniform(-jit,jit)*st for i in range(1,n)]
    ys=[y for y in ys if y<yb-0.25*st]+[yb]
    return ys
bev=ys_for(step,0,0.15); stp=ys_for(sstep,0.3,0.12)
lines=[]
for i,u in enumerate(levels):
    if u<=levels[1]: ys=bev
    elif u>=levels[-2]-1e-9 and kinds[-1]=='quad' and (i>=len(levels)-(3 if ver=='B' else 2)): ys=stp
    else: ys=ys_for(step,0.5*(i%2),0.18)
    us=[u if (u in (0,1) or u<=levels[1] or ys is stp) else u+rng.uniform(-.045,.045) for _ in ys]
    lines.append([P(uu,y) for uu,y in zip(us,ys)])
polys=[]
for a,b in zip(lines[:-1],lines[1:]):
    if len(a)==len(b) and all(abs(p[1]-q[1])<1 for p,q in zip(a,b)):
        for i in range(len(a)-1): polys.append([a[i],b[i],b[i+1],a[i+1]])
    else:                       # march down both lines, always stepping the one whose next node is higher up
        i=j=0
        while i<len(a)-1 or j<len(b)-1:
            if j==len(b)-1 or (i<len(a)-1 and a[i+1][1]<=b[j+1][1]): polys.append([a[i],b[j],a[i+1]]); i+=1
            else: polys.append([a[i],b[j],b[j+1]]); j+=1
off=np.zeros((H,W),np.float32); ln=np.zeros((H,W),np.uint8)
for n,p in enumerate(polys):
    pts=np.round(np.array(p)*8).astype(np.int32)
    v=rng.uniform(-amp,amp); cv2.fillPoly(off,[pts],float(v),cv2.LINE_AA,3)
    cv2.polylines(ln,[pts],True,255,2,cv2.LINE_AA,3)
# the narrow bevel along the cutting edge reads brighter
bevm=np.zeros((H,W),np.uint8)
for a,b in [(lines[0],lines[1])]:
    pts=np.round(np.array(a+b[::-1])*8).astype(np.int32); cv2.fillPoly(bevm,[pts],255,cv2.LINE_AA,3)
inner=cv2.erode(m.astype(np.uint8)*255,np.ones((5,5),np.uint8))>0
lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32)
L=lab[...,0]
L2=L+off*2.55+(bevm/255.0)*10
L2=L2+(ln/255.0)*0.65*(250-L2)
soft=cv2.GaussianBlur(inner.astype(np.float32),(0,0),1.2)*inner
lab[...,0]=np.clip(L*(1-soft)+L2*soft,0,255)
out=cv2.cvtColor(lab.astype(np.uint8),cv2.COLOR_LAB2BGR); out[~m]=im[~m]
c=json.load(open('design_crop.json')); x0,y0,w,h=c['x'],c['y'],c['w'],c['h']
cv2.imwrite(f'/home/user/workspace/mw/SW127{ver}/design_in3.png',out[y0:y0+h,x0:x0+w])
print(ver,'facets in the plan',len(polys))
cv2.imwrite(f'/tmp/hl/g{ver}.jpg',cv2.resize(out[y0:y0+h,x0+180:x0+1100],None,fx=0.55,fy=0.55,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,92])
