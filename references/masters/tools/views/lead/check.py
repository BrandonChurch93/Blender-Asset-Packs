#!/usr/bin/env python3
"""Lead's own re-measure of a side view against the approved front. Usage: check.py CODE [CODE ...]"""
import sys, glob, os, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS=None
G=np.array([110,110,112],np.int16)
APP='/home/user/workspace/wap2/references/approved'
V='/home/user/workspace/mw/views'
def mask(p):
    im=np.asarray(Image.open(p).convert('RGB')).astype(np.int16)
    return im, (np.abs(im-G).max(axis=2)>12)
def span(m,axis):
    r=np.where(m.any(axis=axis))[0]
    return (int(r[0]),int(r[-1])) if len(r) else (None,None)
def blobs(m):
    lab,n=ndi.label(m)
    if n==0: return []
    sizes=ndi.sum(m,lab,range(1,n+1))
    big=int(np.argmax(sizes))+1
    out=[]
    main=ndi.binary_dilation(lab==big,iterations=6)
    objs=ndi.find_objects(lab)
    for i,s in enumerate(sizes,1):
        if i==big or s<150: continue
        sl=objs[i-1]
        touching=bool((main[sl]&(lab[sl]==i)).any())
        out.append((int(s),sl[1].start,sl[1].stop-1,sl[0].start,sl[0].stop-1,touching))
    return sorted(out,reverse=True)[:8]
for code in sys.argv[1:]:
    f=[p for p in glob.glob(f'{APP}/*{code} *.png')]
    outs=glob.glob(f'{V}/{code}/out/*.png')
    print('==',code)
    if not f: print('  no approved front'); continue
    fi,fm=mask(f[0]); 
    print('  front',fi.shape[1],'x',fi.shape[0],'corner',tuple(int(x) for x in fi[2,2]),'rows',span(fm,1),'cols',span(fm,0))
    for o in sorted(outs):
        si,sm=mask(o)
        kind=os.path.basename(o).split(code)[1].split(' - ')[0].strip()
        print('  OUT',kind,'|',si.shape[1],'x',si.shape[0],'corner',tuple(int(x) for x in si[2,2]),'rows',span(sm,1),'cols',span(sm,0))
        b=blobs(sm)
        det=[x for x in b if not x[5]]
        print('   detached blobs >=150px (size,x0,x1,y0,y1):',[x[:5] for x in det] if det else 'none')
    for o in sorted(glob.glob(f'{V}/{code}/out/*')):
        if not o.endswith('.png'): print('  file',os.path.basename(o),os.path.getsize(o)//1024,'KB')
