import json,glob,subprocess,sys,numpy as np,cv2
U="/mnt/user-data/uploads/01-Ages 4-7 - Pip's Money Adventures/"
sc,c,box,parts,neg=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]),json.loads(sys.argv[4]),json.loads(sys.argv[5])
p=glob.glob(U+f'*/Images/MVK-{sc}*')[0]; u=None
for i,pt in enumerate(parts):
    subprocess.run(['python3','boxsam.py',p,f'pt_{i}','null',json.dumps([[pt[0],pt[1],1]]+[[x,y,0] for x,y in neg])],capture_output=True)
    m=cv2.imread(f'bx_pt_{i}.png',0)>127
    k=np.zeros_like(m); k[box[1]:box[3],box[0]:box[2]]=True
    if (m&~k).sum()>0.25*m.sum(): print('part',i,'spills outside box - skipped'); continue
    m&=k; u=m if u is None else (u|m)
cv2.imwrite(f'bx_{sc}_{c}.png',u.astype(np.uint8)*255); print('ok',sc,c)
