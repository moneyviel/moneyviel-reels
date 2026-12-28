import sys,json
from rembg import new_session, remove
from PIL import Image
import numpy as np
p,name,pts=sys.argv[1],sys.argv[2],json.loads(sys.argv[3])
im=Image.open(p).convert('RGB'); sc=1024/max(im.size); small=im.resize((int(im.width*sc),int(im.height*sc)))
s=new_session('sam')
r=remove(small,session=s,sam_prompt=[{"type":"point","data":[int(x*sc),int(y*sc)],"label":l} for x,y,l in pts],only_mask=True)
Image.fromarray(np.array(r)).resize(im.size).save(f'mask_{name}.png'); print('ok',name)
