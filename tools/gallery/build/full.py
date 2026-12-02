"""Make the lightbox images (WebP, long edge 1920) for every kept sheet of rounds 5 and 6 from the lossless PNGs."""
import json, glob, os
from multiprocessing import Pool
from PIL import Image
R5="/home/user/workspace/fwp2/round-5"; OUT="/home/user/workspace/fwp2/gallery/f"
def job(code):
    src=f"{R5}/raw/{code}.png"; dst=f"{OUT}/{code}.webp"
    if os.path.exists(dst) and os.path.getmtime(dst)>=os.path.getmtime(src):
        return code,False
    im=Image.open(src).convert("RGB"); w,h=im.size
    L=1920
    sz=(L,round(h*L/w)) if w>=h else (round(w*L/h),L)
    im.resize(sz,Image.LANCZOS).save(dst+".tmp","WEBP",quality=80,method=4)
    os.replace(dst+".tmp",dst)
    return code,True
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True)
    S=[json.load(open(f)) for f in glob.glob(f"{R5}/sheets/*.json")]
    codes=sorted(s["code"] for s in S if s["kind"]!="test" and s["wave"]<=16 and os.path.exists(f"{R5}/raw/{s['code']}.png"))
    print(len(codes),"sheets",flush=True); n=0
    with Pool(2) as p:
        for i,(c,made) in enumerate(p.imap_unordered(job,codes,chunksize=4)):
            n+=made
            if i%100==0: print(i,flush=True)
    print("done",n,"made",flush=True)
