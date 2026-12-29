# hand-checked details re-applied after finalize.py (finalize rebuilds every mask)
import cv2,numpy as np,glob,subprocess,json
M='/home/claude/moneyviel-reels/tools/kids/story2027/w2/masks/'
U="/mnt/user-data/uploads/01-Ages 4-7 - Pip's Money Adventures/"
exec(open('finalize.py').read().split('for sc,chars in B.items():')[0])
m=cv2.imread('bx_B1-06_pip.png',0)>127; cv2.imwrite(M+'mask_B1-06_pip.png',clean(antenna_hull(m,'B1-06'),True).astype(np.uint8)*255)
p=glob.glob(U+'*/Images/MVK-B6-08*')[0]; m=cv2.imread(M+'mask_B6-08_pip.png',0)>127; m[875:,:890]=False
for box,pt in (([905,880,960,935],[930,900]),([1055,880,1110,960],[1082,915])):
    subprocess.run(['python3','boxsam.py',p,'leg',json.dumps(box),json.dumps([[pt[0],pt[1],1]])],capture_output=True)
    l=cv2.imread('bx_leg.png',0)>127; k=np.zeros_like(l); k[box[1]:box[3],box[0]:box[2]]=True; m|=l&k
n,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); m=np.isin(lab,[i for i in range(1,n) if st[i,4]>=600]); cv2.imwrite(M+'mask_B6-08_pip.png',m.astype(np.uint8)*255)
m=cv2.imread(M+'mask_B3-05_pip.png',0)>127; m[785:845,365:405]=False
s_=np.zeros(m.shape,np.uint8); cv2.polylines(s_,[np.array([[364,786],[352,805],[343,825],[340,850]],np.int32)],False,1,9); m|=s_>0
n,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); m=np.isin(lab,[i for i in range(1,n) if st[i,4]>=600]); cv2.imwrite(M+'mask_B3-05_pip.png',m.astype(np.uint8)*255)
print('postfix done')
