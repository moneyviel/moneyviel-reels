# make outlines exclusive (overlap goes to the character standing in front = lower feet), clean them, save to repo masks
import json,glob,numpy as np,cv2,shutil
B=json.load(open('boxes.json')); OUT='/home/claude/moneyviel-reels/tools/kids/story2027/w2/masks/'
def clean(m):
    m=m.astype(np.uint8)*255
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n>1:
        big=st[1:,4].max(); m=np.isin(lab,[i for i in range(1,n) if st[i,4]>=0.04*big]).astype(np.uint8)*255
    inv=255-m; n,lab,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        if st[i,4]<0.03*(m>0).sum() and st[i,0]>0 and st[i,1]>0 and st[i,0]+st[i,2]<1264 and st[i,1]+st[i,3]<1264: m[lab==i]=255
    _,m=cv2.threshold(cv2.GaussianBlur(m,(0,0),2.5),127,255,cv2.THRESH_BINARY)
    return m>0
for sc,chars in B.items():
    ms={c:cv2.imread(f'bx_{sc}_{c}.png',0)>127 for c in chars}
    # keep inside its box (+20 px)
    for c in ms:
        x0,y0,x1,y1=B[sc][c][0]; k=np.zeros_like(ms[c]); k[max(0,y0-20):y1+20,max(0,x0-20):x1+20]=True; ms[c]&=k
    foot={c:(np.where(m.any(1))[0].max() if m.any() else 0) for c,m in ms.items()}
    for a in ms:
        for b in ms:
            if a!=b and foot[a]<foot[b]: ms[a]&=~cv2.dilate(ms[b].astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)   # a is behind b
    for c,m in ms.items(): cv2.imwrite(OUT+f'mask_{sc}_{c}.png',clean(m).astype(np.uint8)*255)
print('saved')
