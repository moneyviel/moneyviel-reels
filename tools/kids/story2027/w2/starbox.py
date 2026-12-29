# star by SAM in a small box at the known star position + straight stem down to the body
import sys,json,glob,subprocess,cv2,numpy as np
U="/mnt/user-data/uploads/01-Ages 4-7 - Pip's Money Adventures/"
sc,sx,sy=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); r=40
p=glob.glob(U+f'*/Images/MVK-{sc}*')[0]; box=[sx-r,sy-r,sx+r,sy+r]
subprocess.run(['python3','boxsam.py',p,'star',json.dumps(box),json.dumps([[sx,sy,1]])],capture_output=True)
st=cv2.imread('bx_star.png',0)>127; k=np.zeros_like(st); k[box[1]:box[3],box[0]:box[2]]=True; st&=k
m=cv2.imread(f'bx_{sc}_pip.png',0)>127
ys,xs=np.where(m & ~st); d=(xs-sx)**2+(ys-sy)**2; d[ys<sy+10]=10**9; j=d.argmin(); bx_,by=int(xs[j]),int(ys[j])
stem=np.zeros(m.shape,np.uint8); cv2.line(stem,(sx,sy),(bx_,by+4),1,11)
cv2.imwrite(f'bx_{sc}_pip.png',(m|st|stem.astype(bool)).astype(np.uint8)*255); print(sc,'star px',int(st.sum()),'stem to',by)
