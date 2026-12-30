from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np
CIN='/tmp/Cinzel.ttf'; MON='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
POP='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; POPM='/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
GOLD=[(0,(255,248,214)),(0.4,(247,214,120)),(0.52,(201,140,40)),(0.64,(240,196,96)),(1,(176,112,30))]
def F(p,s,v=None):
    f=ImageFont.truetype(p,s)
    if v: f.set_variation_by_name(v)
    return f
def grad(H,y0,y1,stops=GOLD):
    yv=np.clip((np.arange(H)-y0)/max(1,y1-y0),0,1); g=np.zeros((H,3))
    for i in range(len(stops)-1):
        a,ca=stops[i];b,cb=stops[i+1];sel=(yv>=a)&(yv<=b);t=((yv-a)/(b-a))[sel][:,None];g[sel]=np.array(ca)*(1-t)+np.array(cb)*t
    return g
def gold_text(W,H,txt,f,xy,anchor='mm',stroke=3,shadow=True,glow=0):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).text(xy,txt,font=f,fill=255,anchor=anchor)
    ms=Image.new('L',(W,H),0); ImageDraw.Draw(ms).text(xy,txt,font=f,fill=255,anchor=anchor,stroke_width=stroke,stroke_fill=255)
    bb=m.getbbox(); out=Image.new('RGBA',(W,H),(0,0,0,0))
    if glow:
        gl=Image.new('RGBA',(W,H),(255,200,110,255)); gl.putalpha(m.filter(ImageFilter.GaussianBlur(glow)).point(lambda v:int(v*.4))); out.alpha_composite(gl)
    if shadow:
        sh=Image.new('RGBA',(W,H),(10,4,0,255)); sh.putalpha(ms.filter(ImageFilter.GaussianBlur(max(2,stroke*2.5))).point(lambda v:int(v*.9))); out.alpha_composite(sh,(0,int(stroke*1.5)))
    st=Image.new('RGBA',(W,H),(92,52,12,255)); st.putalpha(ms); out.alpha_composite(st)
    g=grad(H,bb[1],bb[3]); gi=Image.fromarray(np.repeat(g[:,None,:],W,1).astype(np.uint8)).convert('RGBA'); gi.putalpha(m); out.alpha_composite(gi)
    return out
def text(img,xy,t,f,col,anchor='mm',shadow=8):
    W,H=img.size
    if shadow:
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).text(xy,t,font=f,fill=255,anchor=anchor)
        s=Image.new('RGBA',(W,H),(0,0,0,255)); s.putalpha(m.filter(ImageFilter.GaussianBlur(shadow)).point(lambda v:int(v*.85))); img.alpha_composite(s)
    ImageDraw.Draw(img).text(xy,t,font=f,fill=col,anchor=anchor)
def ring(D,width):
    """gold ring RGBA of diameter D"""
    o=Image.new('RGBA',(D,D),(0,0,0,0)); m=Image.new('L',(D,D),0); d=ImageDraw.Draw(m)
    d.ellipse((0,0,D-1,D-1),fill=255); d.ellipse((width,width,D-1-width,D-1-width),fill=0)
    g=grad(D,0,D,[(0,(255,240,190)),(0.3,(230,180,80)),(0.5,(150,95,25)),(0.75,(240,196,96)),(1,(160,100,25))])
    gi=Image.fromarray(np.repeat(g[:,None,:],D,1).astype(np.uint8)).convert('RGBA'); gi.putalpha(m); o.alpha_composite(gi)
    d2=ImageDraw.Draw(o); d2.ellipse((width//2,width//2,D-1-width//2,D-1-width//2),outline=(255,244,200,150),width=max(1,width//8))
    return o
# ---------- EMBLEM ----------
src=Image.open('coinbox.png').convert('RGB')
cb=src.crop((400,70,1000,670)).resize((1600,1600),Image.LANCZOS)
cb=ImageEnhance.Contrast(cb).enhance(1.08); cb=cb.filter(ImageFilter.UnsharpMask(3,80,2))
D=2048; em=Image.new('RGBA',(D,D),(0,0,0,0))
inner=Image.new('RGBA',(D,D),(0,0,0,0)); mk=Image.new('L',(D,D),0); ImageDraw.Draw(mk).ellipse((150,150,D-150,D-150),fill=255)
bg=Image.new('RGBA',(D,D),(20,10,4,255)); bg.paste(cb.convert('RGBA'),(224,224)); 
vig=Image.new('L',(D,D),0); ImageDraw.Draw(vig).ellipse((150,150,D-150,D-150),fill=255); vig=vig.filter(ImageFilter.GaussianBlur(120))
dark=Image.new('RGBA',(D,D),(14,7,2,255)); dark.putalpha(Image.fromarray(255-np.asarray(vig)).point(lambda v:int(v*.75))); bg.alpha_composite(dark)
bg.putalpha(mk); em.alpha_composite(bg)
em.alpha_composite(ring(D-200,110),(100,100))
ImageDraw.Draw(em)
em.save('emblem_2048.png')
# ---------- LOGOS ----------
def wordmark(W,H,cx,cy,size,sub=True):
    o=Image.new('RGBA',(W,H),(0,0,0,0))
    o.alpha_composite(gold_text(W,H,"THE VIEL FILES",F(CIN,size,'Black'),(cx,cy),stroke=max(2,size//40),glow=size//6))
    if sub:
        text(o,(cx,cy+int(size*0.95)),"A  MONEYVIEL  ORIGINAL  SERIES",F(MON,int(size*0.22),'SemiBold'),(250,226,160,255),shadow=max(2,size//30))
    return o
# horizontal transparent 4000x1200
W,H=4000,1200; L=Image.new('RGBA',(W,H),(0,0,0,0))
e=em.resize((1000,1000),Image.LANCZOS); L.alpha_composite(e,(60,100))
fs=300; wm=Image.new('RGBA',(W,H),(0,0,0,0))
wm.alpha_composite(gold_text(W,H,"THE VIEL FILES",F(CIN,fs,'Black'),(1150,540),anchor='lm',stroke=7,glow=40))
text(wm,(1160,800),"A  MONEYVIEL  ORIGINAL  SERIES",F(MON,74,'SemiBold'),(250,226,160,255),anchor='lm',shadow=8)
L.alpha_composite(wm); L=L.crop(L.getbbox()); L.save('logo_horizontal.png')
# stacked square avatar 2048 on dark bg
S=2048; A=Image.new('RGBA',(S,S),(16,9,4,255))
g=Image.new('L',(S,S),0); ImageDraw.Draw(g).ellipse((200,100,S-200,S-300),fill=255); g=g.filter(ImageFilter.GaussianBlur(250))
gl=Image.new('RGBA',(S,S),(110,62,18,255)); gl.putalpha(g.point(lambda v:int(v*.7))); A.alpha_composite(gl)
A.alpha_composite(em.resize((1250,1250),Image.LANCZOS),(399,120))
A.alpha_composite(gold_text(S,S,"THE VIEL FILES",F(CIN,190,'Black'),(S//2,1560),stroke=5,glow=30))
text(A,(S//2,1760),"A  MONEYVIEL  ORIGINAL  SERIES",F(MON,58,'SemiBold'),(250,226,160,255),shadow=6)
A.convert('RGB').save('logo_square_2048.png')
# watermark 300px emblem
em.resize((300,300),Image.LANCZOS).save('watermark_300.png')
# YouTube banner 2560x1440
B=Image.open('/home/claude/vf_open/endframe.png').convert('RGBA').resize((2560,1440),Image.LANCZOS)
B=B.filter(ImageFilter.GaussianBlur(3)); dk=Image.new('RGBA',B.size,(10,5,2,150)); B.alpha_composite(dk)
band=Image.new('L',B.size,0); ImageDraw.Draw(band).rectangle((0,480,2560,960),fill=255); band=band.filter(ImageFilter.GaussianBlur(80))
bd=Image.new('RGBA',B.size,(8,4,2,255)); bd.putalpha(band.point(lambda v:int(v*.6))); B.alpha_composite(bd)
B.alpha_composite(em.resize((380,380),Image.LANCZOS),(520,530))
B.alpha_composite(gold_text(2560,1440,"THE VIEL FILES",F(CIN,150,'Black'),(940,680),anchor='lm',stroke=4,glow=25))
text(B,(945,800),"One family. Real money decisions. A new file every episode.",F(MON,44,'SemiBold'),(255,240,205,255),anchor='lm',shadow=6)
B.convert('RGB').save('youtube_banner_2560x1440.jpg',quality=95)
# ---------- TITLE CARD TEMPLATE ----------
def title_card(num,en,hi,bgpath,out,S=2):
    W,H=1920*S,1080*S
    bg=Image.open(bgpath).convert('RGBA').resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(6*S))
    bg.alpha_composite(Image.new('RGBA',(W,H),(10,5,2,165)))
    c=bg
    # frame
    d=ImageDraw.Draw(c); m=70*S
    for k,col,wd in ((0,(92,52,12,255),8),(6,(240,200,110,255),3),(14,(240,200,110,140),1)):
        d.rectangle((m+k*S,m+k*S,W-m-k*S,H-m-k*S),outline=col,width=wd*S)
    for (x,y) in ((m,m),(W-m,m),(m,H-m),(W-m,H-m)):
        d.ellipse((x-9*S,y-9*S,x+9*S,y+9*S),fill=(255,226,150,255))
    c.alpha_composite(em.resize((230*S,230*S),Image.LANCZOS),(W//2-115*S,int(H*0.13)))
    text(c,(W//2,int(H*0.43)),f"FILE  {num:02d}",F(MON,40*S,'Bold'),(240,200,110,255),shadow=6*S)
    c.alpha_composite(gold_text(W,H,en.upper(),F(CIN,120*S,'Black'),(W//2,int(H*0.56)),stroke=3*S,glow=20*S))
    dd=ImageDraw.Draw(c); y=int(H*0.655)
    dd.line((W//2-300*S,y,W//2+300*S,y),fill=(240,200,110,220),width=2*S)
    text(c,(W//2,int(H*0.735)),hi,F(POP,64*S),(255,240,205,255),shadow=6*S)
    text(c,(W//2,int(H*0.86)),"THE VIEL FILES  ·  A MONEYVIEL ORIGINAL",F(MON,26*S,'SemiBold'),(240,200,110,230),shadow=4*S)
    c.convert('RGB').save(out,quality=95)
title_card(1,"The Free Gift","मुफ़्त गिफ्ट",'/home/claude/vf_open/g_3.4.png','titlecard_file01_4k.jpg')
print('done')
