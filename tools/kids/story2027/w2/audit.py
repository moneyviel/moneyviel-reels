# per-scene audit: every character outline in its own colour at large size + overlap and size stats
import glob,json,sys,numpy as np,cv2
from PIL import Image,ImageDraw
U="/mnt/user-data/uploads/01-Ages 4-7 - Pip's Money Adventures/"
M='/home/claude/moneyviel-reels/tools/kids/story2027/w2/masks/'
C={'duggu':(0,140,255),'chia':(170,60,255),'pip':(255,40,120),'hoot':(255,170,0)}
scenes=sorted({p.split('mask_')[1].rsplit('_',1)[0] for p in glob.glob(M+'mask_*.png')})
rep=[]
for sc in (sys.argv[1:] or scenes):
    im=np.array(Image.open(glob.glob(U+f'*/Images/MVK-{sc}*')[0]).convert('RGB').resize((1264,1264))).astype(np.float32)
    ms={c:(cv2.resize(cv2.imread(f,0),(1264,1264))>127) for f in glob.glob(M+f'mask_{sc}_*.png') for c in [f.rsplit('_',1)[1][:-4]]}
    tiles=[]
    for c,m in ms.items():
        o=im.copy(); o[m]=o[m]*0.45+np.array(C[c])*0.55
        cs,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); o=o.astype(np.uint8).copy(); cv2.drawContours(o,cs,-1,(255,255,255),3)
        t=Image.fromarray(o).resize((632,632)); ImageDraw.Draw(t).text((8,8),f'{sc} {c}',fill='yellow'); tiles.append(t)
        for c2,m2 in ms.items():
            if c2>c:
                ov=(m&m2).sum()/max(1,min(m.sum(),m2.sum()))
                if ov>0.005: rep.append(f'{sc} {c}/{c2} overlap {ov:.1%}')
        rep.append(f'{sc} {c} area {m.mean():.3f} pieces {cv2.connectedComponents(m.astype(np.uint8))[0]-1}')
    sh=Image.new('RGB',(632*len(tiles),632))
    for i,t in enumerate(tiles): sh.paste(t,(632*i,0))
    sh.save(f'aud_{sc}.jpg',quality=80)
print('\n'.join(rep))
