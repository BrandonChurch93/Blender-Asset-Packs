import os, glob, shutil, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
O='/home/user/workspace/mw/SW127R/out/'; os.makedirs(O,exist_ok=True)
for f in glob.glob(O+'*.png')+glob.glob(O+'*.jpg'): os.remove(f)
N='Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar '
D='/home/user/workspace/mw/SW127/'+N+'final picture - 2160x3840.png'
font=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
rd=lambda p: cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB)
pics=[('As delivered',rd(D))]
for c in 'AB':
    src=f'/home/user/workspace/mw/SW127{c}/recut_final.png'
    shutil.copyfile(src,O+N+f'final picture with recut blade {c} - 2160x3840.png')
    im=rd(src); pics.append((f'Recut {c}',im))
    Image.fromarray(cv2.resize(im,(1181,2100),interpolation=cv2.INTER_AREA)).save(O+N+f'final picture with recut blade {c} - 1181x2100.jpg',quality=92)
# three whole pictures side by side
head,gap=96,28; ph=2100-head; pw=int(round(2160*ph/3840))
W=3*pw+2*gap; cv=np.full((head+ph,W,3),34,np.uint8)
for i,(_,im) in enumerate(pics): cv[head:,i*(pw+gap):i*(pw+gap)+pw]=cv2.resize(im,(pw,ph),interpolation=cv2.INTER_AREA)
im=Image.fromarray(cv); dr=ImageDraw.Draw(im)
dr.text((24,14),'S4  SW127  Prism scimitar: the blade as delivered, recut A and recut B',font=font(34),fill=(235,235,235))
for i,(lab,_) in enumerate(pics): dr.text((i*(pw+gap)+24,58),lab,font=font(24),fill=(170,170,170))
im.save(O+N+f'blade as delivered, recut A and recut B - {W}x{head+ph}.jpg',quality=90)
# full-size details: one pixel of the picture is one pixel here
cw,ch,lab_h=640,940,44; boxes=[('tip',790,130),('middle',700,1150)]
W2=3*cw+2*gap; H2=head+2*(ch+lab_h); cv=np.full((H2,W2,3),34,np.uint8)
for r,(_,x,y) in enumerate(boxes):
    for i,(_,im_) in enumerate(pics): cv[head+r*(ch+lab_h):head+r*(ch+lab_h)+ch,i*(cw+gap):i*(cw+gap)+cw]=im_[y:y+ch,x:x+cw]
im=Image.fromarray(cv); dr=ImageDraw.Draw(im)
dr.text((24,14),'S4  SW127  Prism scimitar: recut blade, full-size details',font=font(34),fill=(235,235,235))
dr.text((24,58),'One pixel of the picture is one pixel here. Same boxes in all three columns: tip x 790 to 1430, y 130 to 1070; middle x 700 to 1340, y 1150 to 2090.',font=font(24),fill=(170,170,170))
for r,(nm,x,y) in enumerate(boxes):
    for i,(lab,_) in enumerate(pics): dr.text((i*(cw+gap)+16,head+r*(ch+lab_h)+ch+8),f'{lab}, {nm} of the blade',font=font(22),fill=(200,200,200))
im.save(O+N+f'recut blade full-size details - {W2}x{H2}.jpg',quality=92)
for f in sorted(os.listdir(O)): print(f, os.path.getsize(O+f))
