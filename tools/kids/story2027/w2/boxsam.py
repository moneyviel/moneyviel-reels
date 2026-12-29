import sys,json
from rembg import new_session, remove
from PIL import Image
import numpy as np
p,name,box,pts=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]),json.loads(sys.argv[4])
im=Image.open(p).convert('RGB').resize((1264,1264)); sc=1024/1264; small=im.resize((1024,1024))
pr=([{"type":"rectangle","data":[int(v*sc) for v in box],"label":1}] if box else [])+[{"type":"point","data":[int(x*sc),int(y*sc)],"label":l} for x,y,l in pts]
r=remove(small,session=new_session('sam'),sam_prompt=pr,only_mask=True)
Image.fromarray(np.array(r)).resize((1264,1264)).save(f'bx_{name}.png'); print('ok',name)
