# add a small part to a character outline: SAM inside a small box (+ optional points), union into bx_<scene>_<char>.png
import sys,json,glob,subprocess,cv2,numpy as np
U="/mnt/user-data/uploads/01-Ages 4-7 - Pip's Money Adventures/"
sc,c,box,pts=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]),json.loads(sys.argv[4])
p=glob.glob(U+f'*/Images/MVK-{sc}*')[0]
subprocess.run(['python3','boxsam.py',p,'part',json.dumps(box),json.dumps([[x,y,1] for x,y in pts])],capture_output=True)
m=cv2.imread('bx_part.png',0)>127; k=np.zeros_like(m); k[box[1]:box[3],box[0]:box[2]]=True; m&=k
base=cv2.imread(f'bx_{sc}_{c}.png',0)>127
cv2.imwrite(f'bx_{sc}_{c}.png',(base|m).astype(np.uint8)*255); print(sc,c,'added',int(m.sum()))
