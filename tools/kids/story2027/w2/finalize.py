# make outlines exclusive (overlap goes to the character standing in front = lower feet), clean them, save to repo masks
import json,glob,numpy as np,cv2,shutil
B=json.load(open('boxes.json')); OUT='/home/claude/moneyviel-reels/tools/kids/story2027/w2/masks/'
IMG={}
def antenna_hull(m,sc):
    # Pip's antenna v3: inside a narrow hull from star to antenna base keep ONLY pixels that differ from the wall behind
    # (the brass stem and gold star), never a wedge of background
    body=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))
    n,lab,st,_=cv2.connectedComponentsWithStats(body)
    if n<2: return m
    body=lab==(1+int(np.argmax(st[1:,4])))
    up=(m&~body).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(up)
    if n<2: return m
    ys,xs=np.where(m); ty=ys.min(); tx=int(xs[ys==ty].mean())
    k=lab[ty,tx] if lab[ty,tx] else 1+int(np.argmin(st[1:,1]))
    ant=lab==k; ay,ax=np.where(ant); by=ay.max(); bx=int(ax[ay==by].mean())
    if by-ty<30: return m
    pts=np.vstack([np.column_stack([ax,ay]),[[bx-12,by+10],[bx+12,by+10]]]).astype(np.int32)
    h=np.zeros(m.shape,np.uint8); cv2.fillPoly(h,[cv2.convexHull(pts)],1); R=(h>0)&~body
    if sc not in IMG:
        from PIL import Image
        IMG[sc]=np.array(Image.open(glob.glob("/mnt/user-data/uploads/01-Ages 4-7 - Pip's Money Adventures/"+f'*/Images/MVK-{sc}*')[0]).convert('RGB').resize((1264,1264))).astype(np.float32)
    im=IMG[sc]; ring=(cv2.dilate(R.astype(np.uint8),np.ones((25,25),np.uint8))>0)&~R&~body
    wall=np.median(im[ring],0) if ring.any() else np.median(im[R],0)
    diff=np.sqrt(((im-wall)**2).sum(2))>38
    stem=R&diff; stem=cv2.morphologyEx(stem.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))>0
    stem=cv2.dilate(stem.astype(np.uint8),np.ones((3,3),np.uint8))>0
    return (m&~R)|(stem&(h>0))
FILL_ALL={('B2-06','chia'),('B1-06','pip'),('B4-04','pip'),('B3-05','hoot')}
CLOSE_BIG={('B2-06','chia'),('B3-05','hoot'),('B2-06','duggu'),('B4-04','pip')}
def clean(m,fill_all=False):
    m=m.astype(np.uint8)*255
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n>1:
        bi=1+int(np.argmax(st[1:,4])); near=cv2.dilate((lab==bi).astype(np.uint8),np.ones((61,61),np.uint8))>0
        m=np.isin(lab,[i for i in range(1,n) if st[i,4]>=0.04*st[bi,4] or (st[i,4]>=400 and (near&(lab==i)).any())]).astype(np.uint8)*255
    inv=255-m; n,lab,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        if (fill_all or st[i,4]<0.03*(m>0).sum()) and st[i,0]>0 and st[i,1]>0 and st[i,0]+st[i,2]<1264 and st[i,1]+st[i,3]<1264: m[lab==i]=255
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
    if 'pip' in ms:
        others=np.zeros_like(ms['pip'])
        for c,m in ms.items():
            if c!='pip': others|=cv2.dilate((cv2.imread(f'bx_{sc}_{c}.png',0)>127).astype(np.uint8)|m.astype(np.uint8),np.ones((9,9),np.uint8))>0
        new=antenna_hull(ms['pip'],sc); ms['pip']=(new&~others)|(ms['pip']&new)
    for c,m in ms.items(): cv2.imwrite(OUT+f'mask_{sc}_{c}.png',clean(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))>0 if (sc,c) in CLOSE_BIG else m,(sc,c) in FILL_ALL).astype(np.uint8)*255)
print('saved')
