"""Make gallery thumbnails (WebP) for every kept sheet of rounds 5 and 6 from the lossless PNGs."""
import json, glob, os, sys
from multiprocessing import Pool
from PIL import Image
R5="/home/user/workspace/fwp2/round-5"; OUT="/home/user/workspace/fwp2/gallery/t"
def job(code):
    src=f"{R5}/raw/{code}.png"; dst=f"{OUT}/{code}.webp"
    if os.path.exists(dst) and os.path.getmtime(dst)>=os.path.getmtime(src): 
        return code,None
    im=Image.open(src).convert("RGB"); w,h=im.size
    tw=800 if w>=h else 520
    im=im.resize((tw,round(h*tw/w)),Image.LANCZOS)
    im.save(dst,"WEBP",quality=76,method=4)
    return code,(w,h)
if __name__=="__main__":
    S=[json.load(open(f)) for f in glob.glob(f"{R5}/sheets/*.json")]
    codes=sorted(s["code"] for s in S if s["kind"]!="test" and s["wave"]<=16 and os.path.exists(f"{R5}/raw/{s['code']}.png"))
    print(len(codes),"sheets",flush=True)
    n=0
    with Pool(2) as p:
        for i,(c,sz) in enumerate(p.imap_unordered(job,codes,chunksize=8)):
            n+=sz is not None
            if i%100==0: print(i,flush=True)
    print("done",n,"made",flush=True)
