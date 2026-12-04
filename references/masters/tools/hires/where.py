import sys; sys.path.insert(0,'.')
import hires as h, numpy as np, cv2, glob
code=sys.argv[1]; thr=float(sys.argv[2]) if len(sys.argv)>2 else 8
A8,al,tall=h.load_weapon(code); A=A8.astype(np.float32); FH,FW=al.shape
H8=h.rd(glob.glob(f'../{code}/out/*front view at rendered resolution*x*.png')[0])
if not tall: H8=np.ascontiguousarray(H8.transpose(1,0,2))
R=h.down(H8.astype(np.float32),(FW,FH)); d=np.abs(R-A).max(2)
ys,xs=np.where(d>thr); print(len(ys),'px >',thr,'; alpha//32 there:',np.unique(al[ys,xs]//32,return_counts=True))
sat=(A8[ys,xs].max(1)>=250)|(A8[ys,xs].min(1)<=5); print('of them at a saturated approved pixel:',int(sat.sum()))
n,lab,st,cen=cv2.connectedComponentsWithStats((d>thr).astype(np.uint8),connectivity=8)
o=np.argsort(-st[1:,4])[:8]+1
for i in o: print('cluster',st[i],'max',d[lab==i].max())
i=d.argmax(); y,x=divmod(i,FW); print('max at',x,y,d[y,x],'alpha',al[y-1:y+2,x-1:x+2].tolist(), 'A',A8[y,x],'R',R[y,x], 'A row',A8[y,x-3:x+4,1],'R row',R[y,x-3:x+4,1].round(0))
X,Y=int(x*5/3),int(y*5/3)
U=cv2.resize(A8,(H8.shape[1],H8.shape[0]),interpolation=cv2.INTER_LANCZOS4)
c=lambda im:cv2.resize(im[max(0,Y-60):Y+60,max(0,X-80):X+80],None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST)
h.wr(f'../{code}/look/max3x.png',np.hstack([c(U),c(H8)]))
