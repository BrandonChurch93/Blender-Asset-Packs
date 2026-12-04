# Blade mask of the delivered SW127 picture: the crystal blade only.
# Follows the dark drawn line on the blade side of the rose-gold spine, heart frame and guard.
import numpy as np, cv2, json
D='/home/user/workspace/mw/SW127/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 2160x3840.png'
im=cv2.cvtColor(cv2.imread(D),cv2.COLOR_BGR2RGB).astype(np.int32); a=cv2.imread('/home/user/workspace/mw/SW127/final_alpha.png',0)
L=(im.sum(2)/3.0); red=(im[...,0]-im[...,2])
H,W=a.shape
xb=np.full(H,-1,np.int32)
def track(y0,x0,ys,lo,hi):
    x=x0
    for y in ys:
        cand=np.arange(x+lo,x+hi+1)
        sc=L[y,cand]-0.6*np.clip(red[y,cand],0,80)+1.5*np.abs(cand-x)
        j=int(sc.argmin())
        if L[y,cand[j]]>175: return y        # the dark line is lost
        x=int(cand[j]); xb[y]=x
    return None
# start on the line at y 760 (read off a grid view: x about 1318)
c=np.arange(1300,1336); x760=int(c[(L[760,c]-0.6*np.clip(red[760,c],0,80)).argmin()])
xb[760]=x760
up=track(760,x760,range(759,640,-1),-2,3)
dn=track(760,x760,range(761,2600),-7,2)
print('start x at y760',x760,'| lost going up at y',up,'| lost going down at y',dn)
json.dump([int(v) for v in xb],open('/home/user/workspace/work/recut/xb.json','w'))
vis=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_RGB2BGR)
for y in range(H):
    if xb[y]>0: vis[y,xb[y]]=(0,255,0)
cv2.imwrite('/tmp/hl/track.png',vis)
print([ (y,int(xb[y])) for y in list(range(660,700,4))+list(range(700,2600,150))+list(range(2400,2560,10))])

# ---- the mask itself
m=np.zeros((H,W),np.uint8)
for y in range(H):
    if y<660: xr=W                     # above the spine tip the blade runs to its own outline
    elif xb[y]>0: xr=xb[y]             # left of the dark line
    else: xr=0
    m[y,:xr]=255
m[2522:]=0   # the blade's lowest corner; below it the same line borders the guard
m=cv2.bitwise_and(m,(a>0).astype(np.uint8)*255)
# keep only the biggest piece (drops ribbon or guard parts left of the line low down)
n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
k=1+int(st[1:,4].argmax()); m=((lab==k)*255).astype(np.uint8)
cv2.imwrite('/home/user/workspace/mw/SW127R/blade_mask.png',m)
ys,xs=np.where(m>0); print('blade mask px',int((m>0).sum()),'bbox',xs.min(),ys.min(),xs.max(),ys.max(),'pieces before',n-1)
vis=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_RGB2BGR)
cn,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(vis,cn,-1,(0,255,0),1)
cv2.imwrite('/tmp/hl/maskvis.png',vis)
cv2.imwrite('/tmp/hl/maskvis_small.jpg',cv2.resize(vis[100:2650,500:1500],None,fx=0.4,fy=0.4,interpolation=cv2.INTER_AREA))
