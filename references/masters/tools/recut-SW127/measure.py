import json, numpy as np, cv2
D='/home/user/workspace/mw/SW127/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture - 2160x3840.png'
dl=cv2.imread(D); M=cv2.imread('/home/user/workspace/mw/SW127R/blade_mask.png',0)>0
a=cv2.imread('/home/user/workspace/mw/SW127/final_alpha.png',0)
xb=np.array(json.load(open('xb.json'))); H,W=M.shape
G=np.array([112,110,110],np.float32)
side=np.zeros((H,W),bool)                      # the blade's side of the spine line, above the blade's lowest corner
for y in range(100,2522):
    side[y,:(W if y<660 else max(0,xb[y]))]=True
inner=cv2.erode(M.astype(np.uint8),np.ones((9,9),np.uint8))>0
gray=lambda im: cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
lap=lambda im: float(cv2.Laplacian(gray(im),cv2.CV_32F)[inner].var())
def tone(im):
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32); L=lab[...,0][inner]*100/255; C=np.hypot(lab[...,1]-128,lab[...,2]-128)[inner]
    return round(float(L.mean()),1),round(float(C.mean()),1)
res={'blade_mask_px':int(M.sum()),'delivered_tone_L_C':tone(dl)}
for c in 'AB':
    f=cv2.imread(f'/home/user/workspace/mw/SW127{c}/recut_final.png'); b=cv2.imread(f'/home/user/workspace/mw/SW127{c}/base.png')
    T=cv2.imread(f'/home/user/workspace/mw/SW127{c}/design_t3_frame.png').astype(np.float32)
    diff=(f!=dl).any(2)
    tk=(np.abs(T-G).max(2)>=28)&side; dv=(a>127)&side
    j=json.load(open(f'/home/user/workspace/mw/SW127{c}/join.json'))
    res[c]=dict(differ_outside_blade=int((diff&~M).sum()), differ_inside_blade=int((diff&M).sum()),
        blade_px_same_as_delivered=int((~diff&M).sum()),
        outline_match_of_design_take_pct=round(100*float((tk&dv).sum()/(tk|dv).sum()),2),
        outline_match_final_pct=round(100*float((((np.abs(f.astype(np.float32)-G).max(2)>=28)&M)&((a>127)&M)).sum()/(((np.abs(f.astype(np.float32)-G).max(2)>=28)&M)|((a>127)&M)).sum()),2),
        sharpness_vs_delivered=round(lap(f)/lap(dl),2), sharpness_vs_new_base=round(lap(f)/lap(b),2), tone_L_C=tone(f),
        ground_exact=bool((f[a==0]==np.array([112,110,110],np.uint8)).all()),
        sections=[dict(n=s['section'],take=s['file'],fit=round(s['ecc'],3),drift=round(s['colour_drift'],1),changed_pct=round(100*s['changed_of_weapon'],2),takes=s['takes']) for s in j['sections']])
json.dump(res,open('/home/user/workspace/mw/SW127R/measures.json','w'),indent=1); print(json.dumps(res,indent=1))
