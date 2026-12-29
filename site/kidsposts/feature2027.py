# Featured image 1200x675 for MoneyViel Kids 2027 website posts (same look as week1-feature.jpg)
import sys, glob
sys.path.insert(0, 'tools/kids/story2027')
from story import font
from PIL import Image, ImageDraw, ImageFilter
BOOK = "/mnt/user-data/uploads/01-Ages 4-7 - Pip's Money Adventures/"
def pic(code): return glob.glob(BOOK + f'*/Images/MVK-{code}*')[0]
def make(out, lines, sub, badge, pics):
    W, H = 1200, 675
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(H):                                  # blue -> pink gradient
        t = y / H; d.line((0, y, W, y), fill=(int(160 + 95 * t), int(214 - 10 * t), int(250 - 20 * t)))
    im = bg.convert('RGBA'); d = ImageDraw.Draw(im)
    y = 170
    for txt, col in lines:
        d.text((48, y), txt, font=font(78, 800), fill=col); y += 92
    for s in sub: d.text((52, y + 8), s, font=font(32, 700), fill=(40, 30, 90)); y += 44
    f = font(38, 800); tw = d.textlength(badge, font=f)
    d.rounded_rectangle((44, y + 30, 44 + tw + 48, y + 96), 33, fill=(59, 31, 143)); d.text((68, y + 63), badge, font=f, fill='white', anchor='lm')
    S = 300
    for k, p in enumerate(pics):
        x0 = 568 + k * 316; y0 = 238
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0 + 6, y0 + 10, x0 + S + 6, y0 + S + 10), 26, fill=(60, 30, 90, 90))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        ImageDraw.Draw(im).rounded_rectangle((x0 - 8, y0 - 8, x0 + S + 8, y0 + S + 8), 30, fill='white')
        ph = Image.open(pic(p)).convert('RGB').resize((S, S)); m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, S - 1, S - 1), 24, fill=255)
        im.paste(ph, (x0, y0), m)
    lg = Image.open('upload/kids/logo2027/MoneyViel-Kids-logo-2027_on-white_4096.png').convert('RGBA'); lg.thumbnail((230, 150))
    d = ImageDraw.Draw(im); d.rounded_rectangle((W - lg.width - 70, 26, W - 40, 26 + lg.height + 30), 26, fill='white'); im.alpha_composite(lg, (W - lg.width - 55, 41))
    d.text((W - 40, H - 30), '© MoneyViel Kids', font=font(26, 700), fill=(59, 31, 143), anchor='rm')
    im.convert('RGB').save(out, quality=90)
INK, PINK = (59, 31, 143), (224, 64, 143)
make('upload/kids/yt2027/week2-feature.jpg', [('This Week', INK), ('with the', INK), ('Money Club', PINK)],
     ["Chia's lemonade, Duggu's shoes", '+ the giant coin jar'], 'Week 2 · 2027', ['B6-03', 'B4-02'])
make('upload/kids/yt2027/big-4jars-feature.jpg', [("Pip's 4 Jars", INK), ('The Big', PINK), ('Story', PINK)],
     ['Save · Spend · Share · Grow', 'A money story for kids'], 'Sunday 10 January', ['B3-02', 'B3-04'])
