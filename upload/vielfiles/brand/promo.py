exec(open('brand.py').read().split('# ---------- EMBLEM')[0])
from PIL import Image,ImageDraw,ImageFilter
em=Image.open('emblem_2048.png'); src='/home/claude/vf_open/endframe.png'
def base(W,H,blur=3,dark=150):
    im=Image.open(src).convert('RGBA'); r=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im.width-W)//2; im=im.crop((x,0,x+W,H)).filter(ImageFilter.GaussianBlur(blur))
    im.alpha_composite(Image.new('RGBA',(W,H),(10,5,2,dark))); return im
# playlist cover 1280x720
W,H=1280,720; P=base(W,H)
P.alpha_composite(em.resize((300,300),Image.LANCZOS),(W//2-150,70))
P.alpha_composite(gold_text(W,H,"THE VIEL FILES",F(CIN,96,'Black'),(W//2,445),stroke=3,glow=16))
text(P,(W//2,525),"A MONEYVIEL ORIGINAL SERIES",F(MON,28,'SemiBold'),(250,226,160,255),shadow=4)
text(P,(W//2,600),"Season 1  ·  English + हिंदी",F(POP,30) ,(255,240,205,255),shadow=4)
P.convert('RGB').save('playlist_cover_1280x720.jpg',quality=95)
# launch post 1080x1350
def post(W,H,out,line2):
    Q=base(W,H,blur=2,dark=140); s=W/1080
    band=Image.new('L',(W,H),0); ImageDraw.Draw(band).rectangle((0,int(H*.5),W,H),fill=255); band=band.filter(ImageFilter.GaussianBlur(int(90*s)))
    b=Image.new('RGBA',(W,H),(8,4,2,255)); b.putalpha(band.point(lambda v:int(v*.75))); Q.alpha_composite(b)
    Q.alpha_composite(em.resize((int(420*s),int(420*s)),Image.LANCZOS),(W//2-int(210*s),int(H*.08)))
    text(Q,(W//2,int(H*.46)),"COMING SOON ON MONEYVIEL",F(MON,int(34*s),'Bold'),(240,200,110,255),shadow=5)
    Q.alpha_composite(gold_text(W,H,"THE VIEL",F(CIN,int(130*s),'Black'),(W//2,int(H*.56)),stroke=4,glow=20))
    Q.alpha_composite(gold_text(W,H,"FILES",F(CIN,int(130*s),'Black'),(W//2,int(H*.66)),stroke=4,glow=20))
    text(Q,(W//2,int(H*.76)),"One family. Real money decisions.",F(MON,int(40*s),'SemiBold'),(255,244,220,255),shadow=5)
    text(Q,(W//2,int(H*.81)),line2,F(MON,int(40*s),'SemiBold'),(255,244,220,255),shadow=5)
    text(Q,(W//2,int(H*.90)),"English + हिंदी",F(POP,int(36*s)),(250,226,160,255),shadow=5)
    lg=Image.open('/home/claude/vf_open/logo.png').convert('RGBA'); lw=int(240*s); lg=lg.resize((lw,int(lg.height*lw/lg.width)),Image.LANCZOS)
    Q.alpha_composite(lg,(W//2-lw//2,int(H*.935)))
    Q.convert('RGB').save(out,quality=95)
post(1080,1350,'launch_post_1080x1350.jpg',"Every file opens a secret.")
post(1000,1500,'launch_pin_1000x1500.jpg',"Every file opens a secret.")
print('ok')
