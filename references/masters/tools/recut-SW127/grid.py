# grid.py img x0 y0 x1 y1 k out [step]  : crop with a labelled grid (full-frame coordinates)
import sys, cv2, numpy as np
p=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2:6]); k=float(sys.argv[6]); out=sys.argv[7]; step=int(sys.argv[8]) if len(sys.argv)>8 else 50
im=cv2.imread(p)[y0:y1,x0:x1]
im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST if k>=3 else cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
for x in range((x0//step+1)*step,x1,step):
    X=int((x-x0)*k); cv2.line(im,(X,0),(X,im.shape[0]),(0,255,255),1); cv2.putText(im,str(x),(X+2,12),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,0,255),1)
for y in range((y0//step+1)*step,y1,step):
    Y=int((y-y0)*k); cv2.line(im,(0,Y),(im.shape[1],Y),(0,255,255),1); cv2.putText(im,str(y),(2,Y-2),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,0,255),1)
cv2.imwrite(out,im); print(out,im.shape)
