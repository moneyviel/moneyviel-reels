exec(open('brand.py').read().split('# ---------- EMBLEM')[0])
from PIL import Image,ImageDraw,ImageFilter
em=Image.open('emblem_2048.png')
endf='/home/claude/vf_open/endframe.png'
# ---- THUMBNAIL TEMPLATE 1280x720 ----
W,H=1280,720
bg=Image.open('/home/claude/vf_open/g_3.4.png').convert('RGBA').resize((W,H)).filter(ImageFilter.GaussianBlur(4))
bg.alpha_composite(Image.new('RGBA',(W,H),(10,5,2,110)))
import cv2,numpy as _np
_im=cv2.imread('/home/claude/moneyviel-reels/upload/vielfiles/raw_3.png')[460:720,600:950].copy()
_m=_np.zeros(_im.shape[:2],_np.uint8);_b=_np.zeros((1,65));_f=_np.zeros((1,65))
cv2.grabCut(_im,_m,(8,4,_im.shape[1]-16,_im.shape[0]-4),_b,_f,8,cv2.GC_INIT_WITH_RECT)
_a=_np.where((_m==1)|(_m==3),255,0).astype(_np.uint8);_a=cv2.GaussianBlur(_a,(5,5),0)
_r=cv2.cvtColor(_im,cv2.COLOR_BGR2RGBA);_r[...,3]=_a
v=Image.fromarray(_r)
v=v.resize((int(v.width*2.2),int(v.height*2.2)),Image.LANCZOS)
# soft vertical fade at left edge of face crop
bg.alpha_composite(v,(W-v.width+20,H-v.height))
d=ImageDraw.Draw(bg)
bg.alpha_composite(gold_text(W,H,"FREE",F(CIN,150,'Black'),(40,230),anchor='lm',stroke=5,glow=20))
bg.alpha_composite(gold_text(W,H,"GIFT?",F(CIN,150,'Black'),(40,390),anchor='lm',stroke=5,glow=20))
# red danger tag
d=ImageDraw.Draw(bg); d.rounded_rectangle((44,470,420,540),radius=14,fill=(196,32,40,255))
d.text((232,505),"DON'T SHARE THE OTP",font=F(MON,30,'ExtraBold'),fill=(255,255,255,255),anchor='mm')
bg.alpha_composite(em.resize((120,120),Image.LANCZOS),(40,575))
text(bg,(175,620),"THE VIEL FILES · FILE 01",F(MON,26,'Bold'),(250,226,160,255),anchor='lm',shadow=5)
bg.convert('RGB').save('thumbnail_template_file01.jpg',quality=95)
# ---- STYLE BOARD 3000x2000 ----
W,H=3000,2100; B=Image.new('RGBA',(W,H),(18,11,6,255)); d=ImageDraw.Draw(B)
B.alpha_composite(gold_text(W,H,"THE VIEL FILES · SERIES LOOK",F(CIN,90,'Black'),(W//2,110),stroke=3,glow=15))
text(B,(W//2,200),"Rulebook for every episode, short and thumbnail",F(MON,40,'Medium'),(240,220,180,255),shadow=4)
# palette
pal=[("Story Gold","#E8B65A"),("Deep Wood","#3B2414"),("Night Blue","#1C2D52"),("Warm Cream","#FFF0CD"),("Danger Red (scams/debt only)","#C42028")]
x=120
for n,h in pal:
    c=tuple(int(h[i:i+2],16) for i in (1,3,5)); d.rounded_rectangle((x,300,x+480,520),radius=24,fill=c+(255,),outline=(240,200,110,255),width=3)
    text(B,(x+240,570),n,F(MON,30,'SemiBold'),(255,240,205,255),shadow=3); text(B,(x+240,615),h,F(MON,28,'Medium'),(200,180,140,255),shadow=0); x+=560
# fonts
B.alpha_composite(gold_text(W,H,"Cinzel Black: titles",F(CIN,70,'Black'),(120,760),anchor='lm',stroke=2))
text(B,(120,860),"Montserrat: captions, labels and numbers  ·  Poppins:",F(MON,44,'SemiBold'),(255,240,205,255),anchor='lm',shadow=4)
text(B,(1345,858),"हिंदी टेक्स्ट",F(POP,48),(255,240,205,255),anchor='lm',shadow=4)
# sample cards
def card(x,y,w,h,title,body,accent=(240,200,110,255),fill=(16,9,4,235)):
    d.rounded_rectangle((x,y,x+w,y+h),radius=30,fill=fill,outline=accent,width=4)
    text(B,(x+w//2,y+70),title,F(MON,34,'ExtraBold'),accent,shadow=0)
    text(B,(x+w//2,y+h//2+30),body,F(MON,46,'Bold'),(255,244,220,255),shadow=0)
card(120,960,880,300,"MONEY RULE","Keep 6 months of expenses")
card(1060,960,880,300,"THE NUMBER","₹50,000 → ₹1,23,000")
card(2000,960,880,300,"DANGER","Never share your OTP",accent=(230,70,70,255),fill=(40,8,10,235))
card(120,1320,880,300,"TIME CARD","3 days later…")
card(1060,1320,880,300,"MEANWHILE","At Ronnie's office…")
card(2000,1320,880,300,"CLIFFHANGER","To be continued…")
# caption sample (word highlight)
y=1760; d.rounded_rectangle((420,y-70,2580,y+130),radius=26,fill=(0,0,0,170))
words=["Put","the","phone","down,","Victor."]; f=F(MON,60,'ExtraBold'); xx=560
for i,wd in enumerate(words):
    col=(255,206,84,255) if i==2 else (255,255,255,255); ImageDraw.Draw(B).text((xx,y-10),wd,font=f,fill=col); xx+=ImageDraw.Draw(B).textlength(wd+" ",font=f)
text(B,(W//2,y+80),"Captions: spoken word lights up in gold (English and Hindi tracks)",F(MON,30,'Medium'),(220,200,160,255),shadow=0)
B.alpha_composite(em.resize((150,150),Image.LANCZOS),(W-200,40))
B.convert('RGB').save('series_look_board.jpg',quality=93)
print('ok')
