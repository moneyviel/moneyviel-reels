# MoneyViel Kids - "counting scenes" (founder rule 30 Dec 2026): whenever a line states a count or names an object,
# the picture area must show EXACTLY that. When no book picture does, we draw a scene in the book's warm style:
# cream wall, wooden table, real-looking gold coins, objects cut out of the book art, and the speaking character
# (cut out of a book picture) standing at the side so it can glow and bounce like in every other scene.
# Output per board: <name>.png (1264x1264 scene) + mask_<name>_<who>.png for each character sprite on it.
import os, sys, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from story import font

S = 2                      # draw at 2x, then downscale = smooth edges
N = 1264 * S
INK = (59, 31, 143)
JAR = {'SAVE': (52, 178, 86), 'SPEND': (40, 132, 255), 'SHARE': (255, 136, 24), 'GROW': (150, 80, 230)}
DOOR = (56 * S, 846 * S, 468 * S, 1026 * S)   # where Pip's open door (with its coins) sits on the map boards
SPR = os.environ.get('SPRITES', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprites/'))


def base(table_y=0.70):
    """cream wall with soft light + wooden table top"""
    y = np.linspace(0, 1, N)[:, None]; x = np.linspace(-1, 1, N)[None, :]
    wall = np.zeros((N, N, 3), np.float32)
    glow = np.clip(1 - (x ** 2 * 0.5 + (y - 0.25) ** 2 * 1.4), 0, 1)
    for i, (a, b) in enumerate(zip((236, 214, 178), (252, 240, 214))):
        wall[:, :, i] = a + (b - a) * glow
    ty = int(N * table_y)
    t = np.linspace(0, 1, N - ty)[:, None]
    wood = np.zeros((N - ty, N, 3), np.float32)
    for i, (a, b) in enumerate(zip((196, 132, 72), (150, 92, 44))):
        wood[:, :, i] = a + (b - a) * t
    rng = np.random.default_rng(7)
    for k in range(26):                                   # wood grain
        yy = rng.integers(0, N - ty); amp = rng.uniform(2, 6) * S; ph = rng.uniform(0, 6)
        xs = np.arange(N); ys = (yy + amp * np.sin(xs / (90 * S) + ph)).astype(int)
        ok = (ys >= 0) & (ys < N - ty)
        wood[ys[ok], xs[ok]] *= rng.uniform(0.86, 0.94)
    wall[ty:] = wood
    wall[ty:ty + 10 * S] = (226, 170, 104)                 # table edge highlight
    wall[ty + 10 * S:ty + 16 * S] *= 0.8
    v = np.clip(1 - ((x * 0.9) ** 2 + ((y - 0.5) * 1.1) ** 2) * 0.32, 0.72, 1)   # vignette
    wall *= v[:, :, None]
    return Image.fromarray(wall.clip(0, 255).astype(np.uint8)).convert('RGBA'), ty


def coin(d, cx, cy, r, side=False):
    """one gold coin seen from the front"""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(176, 112, 14), outline=(122, 74, 8), width=max(2, r // 10))
    d.ellipse((cx - r * .86, cy - r * .86, cx + r * .86, cy + r * .86), fill=(246, 192, 48))
    d.ellipse((cx - r * .7, cy - r * .7, cx + r * .7, cy + r * .7), outline=(204, 140, 22), width=max(2, r // 12))
    d.ellipse((cx - r * .55, cy - r * .62, cx - r * .05, cy - r * .2), fill=(255, 236, 150))      # shine
    f = font(int(r * 0.9), 800); d.text((cx, cy + r * 0.04), '$' if side else '', font=f, fill=(190, 120, 20), anchor='mm')


def stack(d, cx, by, w, n, th=None):
    """a tower of n coins seen from the side, bottom at by. returns top y"""
    th = th or int(w * 0.16)
    for k in range(n):
        y = by - k * th
        d.rounded_rectangle((cx - w / 2, y - th, cx + w / 2, y), radius=th // 2, fill=(206, 138, 24), outline=(132, 80, 8), width=S)
        d.line((cx - w / 2 + 4 * S, y - th * 0.45, cx + w / 2 - 4 * S, y - th * 0.45), fill=(244, 188, 64), width=max(1, th // 4))
    top = by - n * th
    d.ellipse((cx - w / 2, top - th * 0.9, cx + w / 2, top + th * 0.5), fill=(250, 200, 60), outline=(150, 92, 10), width=S)
    d.ellipse((cx - w * .3, top - th * .55, cx + w * .3, top + th * .2), outline=(214, 150, 30), width=S)
    return top - th


def jar(img, cx, by, w, h, label, coins):
    """glass jar with coloured lid and label, containing `coins` coins stacked inside (visible)"""
    col = JAR[label]; d = ImageDraw.Draw(img)
    glass = Image.new('RGBA', img.size, (0, 0, 0, 0)); g = ImageDraw.Draw(glass)
    g.rounded_rectangle((cx - w / 2, by - h, cx + w / 2, by), radius=int(w * 0.22), fill=(225, 240, 250, 90), outline=(255, 255, 255, 220), width=4 * S)
    img.alpha_composite(glass)
    if coins:                                                      # coins inside, front-facing so a child can count them
        r = int(w * 0.15); rows = []; left = coins
        while left > 0: rows.append(min(2 if len(rows) % 2 else 3, left)) if True else None; left -= rows[-1]
        for ri, k in enumerate(rows):
            y = by - 20 * S - r - ri * (2 * r + 6 * S)
            for j in range(k): coin(d, cx + (j - (k - 1) / 2) * (2 * r + 6 * S), y, r)
    shine = Image.new('RGBA', img.size, (0, 0, 0, 0)); s = ImageDraw.Draw(shine)
    s.rounded_rectangle((cx - w / 2 + 10 * S, by - h + 30 * S, cx - w / 2 + 22 * S, by - 30 * S), radius=6 * S, fill=(255, 255, 255, 110))
    img.alpha_composite(shine)
    d.rounded_rectangle((cx - w / 2 - 6 * S, by - h - 26 * S, cx + w / 2 + 6 * S, by - h + 6 * S), radius=10 * S, fill=col + (255,), outline=tuple(int(c * .7) for c in col) + (255,), width=3 * S)
    f = font(int(w * 0.2), 800); tw = d.textlength(label, font=f)
    d.rounded_rectangle((cx - tw / 2 - 12 * S, by + 14 * S, cx + tw / 2 + 12 * S, by + 14 * S + w * 0.26), radius=10 * S, fill=col + (255,))
    d.text((cx, by + 14 * S + w * 0.13), label, font=f, fill='white', anchor='mm')


def paste_sprite(img, name, cx, by, h):
    sp = Image.open(SPR + name + '.png').convert('RGBA'); s = h * S / sp.height
    sp = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
    x0, y0 = int(cx - sp.width / 2), int(by - sp.height)
    img.alpha_composite(sp, (x0, y0))
    m = Image.new('L', img.size, 0); m.paste(sp.split()[3], (x0, y0)); return m


def title(img, lines, y=60):
    d = ImageDraw.Draw(img)
    for i, (t, sz, col) in enumerate(lines):
        f = font(sz * S, 800)
        d.text((N / 2 + 3 * S, y * S + 3 * S), t, font=f, fill=(255, 255, 255, 200), anchor='mt')
        d.text((N / 2, y * S), t, font=f, fill=col, anchor='mt'); y += int(sz * 1.25)


def tag(img, cx, cy, text, col=(224, 64, 143)):
    d = ImageDraw.Draw(img); f = font(46 * S, 800); tw = d.textlength(text, font=f)
    d.rounded_rectangle((cx - tw / 2 - 22 * S, cy - 36 * S, cx + tw / 2 + 22 * S, cy + 36 * S), radius=30 * S, fill=(255, 255, 255, 245), outline=col + (255,), width=6 * S)
    d.text((cx, cy), text, font=f, fill=col, anchor='mm')


def obj(img, name, cx, by, h):
    sp = Image.open(SPR + name + '.png').convert('RGBA'); s = h * S / sp.height
    sp = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((cx - sp.width * .45, by - 12 * S, cx + sp.width * .45, by + 12 * S), fill=(60, 30, 10, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8 * S)))
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(by - sp.height)))
    return sp.width / S


def finish(img, masks, name, out):
    im = img.resize((1264, 1264), Image.LANCZOS).convert('RGB'); im.save(f'{out}/{name}.png')
    for who, m in masks.items():
        m.resize((1264, 1264), Image.LANCZOS).point(lambda v: 255 if v > 110 else 0).save(f'{out}/mask_{name}_{who}.png')


def build_all(out):
    os.makedirs(out, exist_ok=True)
    P = lambda v: v * S
    # ---------- Ep 2 ----------
    img, ty = base(); title(img, [('Lemons + sugar', 76, INK), ('= 10 coins', 76, (224, 64, 143))])
    obj(img, 'lemons', P(330), ty + P(70), 300); obj(img, 'sugar', P(640), ty + P(70), 300)
    d = ImageDraw.Draw(img)
    for k in range(10): coin(d, P(860 + (k % 5) * 76), ty + P(60) + (k // 5) * P(80), P(34))
    tag(img, P(1012), ty - P(60), '10 coins'); finish(img, {}, 'b2_supplies', out)

    def cups(name, ttl, show_total, who=None):
        img, ty = base(0.70); title(img, ttl); d = ImageDraw.Draw(img); masks = {}
        x0 = 105 if who else 150; dx = 150 if who else 165
        for k in range(6):
            cx = P(x0 + k * dx)
            obj(img, 'cup', cx, ty - P(10), 170)
            for j in range(5):                                  # 5 coins: 3 bottom + 2 top, on the table in front of the cup
                row = 0 if j < 3 else 1; col = j if j < 3 else j - 3; nrow = 3 if row == 0 else 2
                coin(d, cx + (col - (nrow - 1) / 2) * P(44), ty + P(70) - row * P(46), P(22))
        tag(img, P(450 if who else 600), ty + P(185), '6 cups x 5 coins = 30 coins' if show_total else '6 cups, 5 coins each', (52, 150, 70) if show_total else (224, 64, 143))
        if who: masks[who] = paste_sprite(img, who, P(1090), P(1240), 640)
        finish(img, masks, name, out)
    cups('b2_cups_said', [('6 cups sold', 74, INK), ('5 coins each', 60, (224, 64, 143))], False, 'duggu')
    cups('b2_cups_q', [('6 cups x 5 coins', 74, INK), ('= ? coins', 74, (224, 64, 143))], False)
    cups('b2_cups_a', [('6 x 5 = 30 coins!', 80, INK)], True)
    cups('b2_cups_a_duggu', [('We earned 30 coins!', 80, INK)], True, 'duggu')

    img, ty = base(0.72); title(img, [('30 - 10 = 20 coins', 80, INK), ('what we really earned', 54, (224, 64, 143))]); d = ImageDraw.Draw(img)
    obj(img, 'lemons', P(150), ty + P(10), 170); obj(img, 'sugar', P(330), ty + P(10), 170)
    for k in range(10): coin(d, P(140 + (k % 5) * 58), ty + P(70) + (k // 5) * P(60), P(25))   # 10 coins paid for lemons + sugar
    tag(img, P(256), ty + P(230), '10 spent', (200, 60, 60))
    for k in range(20): coin(d, P(470 + (k % 5) * 58), ty + P(40) + (k // 5) * P(50), P(23))   # 20 coins left = earned
    tag(img, P(586), ty + P(270), '20 earned!', (52, 150, 70))
    masks = {'chia': paste_sprite(img, 'chia', P(1080), P(1240), 640)}; finish(img, masks, 'b2_take', out)

    img, ty = base(0.74); title(img, [('20 coins shared', 80, INK)]); d = ImageDraw.Draw(img)
    for side, (nm, col) in enumerate((('Chia', (170, 60, 255)), ('Duggu', (40, 132, 255)))):
        bx = P(110 + side * 440)
        for k in range(10): coin(d, bx + (k % 5) * P(66), ty + P(50) + (k // 5) * P(70), P(29))
        tag(img, bx + P(132), ty + P(210), f'{nm} 10', col)
    masks = {'pip': paste_sprite(img, 'pip', P(1060), P(1230), 560)}; finish(img, masks, 'b2_split', out)

    # ---------- Ep 3 ----------
    img, ty = base(0.72); title(img, [('Duggu has 40 coins', 76, INK)]); d = ImageDraw.Draw(img)
    for k in range(4): stack(d, P(130 + k * 110), ty + P(30), P(90), 10)
    tag(img, P(295), ty + P(130), '40 coins', (40, 132, 255))
    obj(img, 'shoes', P(760), ty + P(40), 190); tag(img, P(760), ty - P(190), 'Shoes 40', (224, 64, 143))
    obj(img, 'ball', P(1060), ty + P(40), 220); tag(img, P(1060), ty - P(230), 'Football 40', (224, 64, 143))
    finish(img, {}, 'b3_price', out)

    def needwant(name, answer, who=None):
        img, ty = base(0.72); d = ImageDraw.Draw(img); masks = {}
        title(img, [('Shoes or football?', 76, INK), ('Which one is a NEED?' if not answer else 'Needs first!', 60, (224, 64, 143))])
        sx, bx = (330, 760) if not who else (250, 620)
        obj(img, 'shoes', P(sx), ty + P(40), 220); obj(img, 'ball', P(bx), ty + P(40), 250)
        if answer:
            tag(img, P(sx), ty + P(140), 'NEED', (52, 150, 70)); tag(img, P(bx), ty + P(140), 'WANT', (224, 64, 143))
        else:
            tag(img, P(sx), ty + P(140), '?', INK); tag(img, P(bx), ty + P(140), '?', INK)
        if who: masks[who] = paste_sprite(img, who, P(1060), P(1230), 560)
        finish(img, masks, name, out)
    needwant('b3_need_q', False); needwant('b3_need_a', True, 'pip')

    # ---------- Ep 4 ----------
    def towers(name, n_full, ttl, labels, who=None, partial=0):
        img, ty = base(0.78); title(img, ttl); d = ImageDraw.Draw(img); masks = {}
        n = n_full + (1 if partial else 0); span = 840 if who else 1080; x0 = 92 if who else 92
        dx = span / max(n, 10)
        for k in range(n):
            cx = P(x0 + dx * k + dx / 2 - 20); cnt = 10 if k < n_full else partial
            stack(d, cx, ty + P(30), P(dx * 0.72), cnt, th=P(30))
            if labels == 'num': tag(img, cx, ty + P(130), str(k + 1), INK) if False else d.text((cx, ty + P(120)), str(k + 1), font=font(P(52), 800), fill=INK, anchor='mm')
            if labels == 'tens': d.text((cx, ty + P(120)), str((k + 1) * 10), font=font(P(40 if dx < 100 else 46), 800), fill=INK, anchor='mm')
        if who: masks[who] = paste_sprite(img, who, P(1095), P(1250), 620)
        finish(img, masks, name, out)
    towers('b4_build', 4, [('Towers of 10!', 84, INK), ('10 coins in every tower', 56, (224, 64, 143))], 'none', 'duggu', partial=6)
    towers('b4_q', 10, [('10 towers x 10 coins', 76, INK), ('= ? coins', 76, (224, 64, 143))], 'num')
    towers('b4_a', 10, [('10 x 10 = 100 coins!', 80, INK), ('count in tens', 56, (224, 64, 143))], 'tens')
    towers('b4_a_chia', 10, [('100 coins!', 84, INK)], 'tens', 'chia')

    # ---------- Big story (landscape uses the same 1264 square inside its frame) ----------
    img, ty = base(0.74); title(img, [('Chia has 20 coins', 80, INK)]); d = ImageDraw.Draw(img)
    for k in range(2): stack(d, P(160 + k * 130), ty + P(40), P(110), 10)
    tag(img, P(225), ty + P(140), '20 coins', (170, 60, 255))
    # her wishes: a star sticker, a balloon, sweets (drawn) in a thought bubble
    bub = Image.new('RGBA', img.size, (0, 0, 0, 0)); b = ImageDraw.Draw(bub)
    b.rounded_rectangle((P(400), P(300), P(880), P(640)), radius=P(80), fill=(255, 255, 255, 235), outline=(170, 60, 255, 255), width=P(5))
    for r_, (x_, y_) in ((26, (820, 680)), (16, (860, 720))): b.ellipse((P(x_ - r_), P(y_ - r_), P(x_ + r_), P(y_ + r_)), fill=(255, 255, 255, 235), outline=(170, 60, 255, 255), width=P(4))
    img.alpha_composite(bub); d = ImageDraw.Draw(img)
    cx, cy, R = P(500), P(470), P(62)                                    # star sticker
    pts = [(cx + R * math.cos(math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else .45), cy - R * math.sin(math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else .45)) for k in range(10)]
    d.polygon(pts, fill=(255, 200, 40), outline=(200, 130, 10)); d.text((cx, P(570)), 'sticker', font=font(P(30), 700), fill=INK, anchor='mm')
    d.ellipse((P(600), P(360), P(700), P(480)), fill=(230, 60, 90), outline=(160, 30, 60), width=P(3))  # balloon
    d.ellipse((P(620), P(380), P(645), P(410)), fill=(255, 170, 185)); d.line((P(650), P(480), P(640), P(545)), fill=(120, 80, 60), width=P(3))
    d.text((P(650), P(570)), 'balloon', font=font(P(30), 700), fill=INK, anchor='mm')
    for k, colr in enumerate(((255, 120, 170), (90, 200, 120))):                       # wrapped sweets
        y_ = P(420 + k * 70); d.ellipse((P(745), y_ - P(24), P(815), y_ + P(24)), fill=colr, outline=(120, 60, 60), width=P(2))
        d.polygon([(P(745), y_), (P(720), y_ - P(20)), (P(720), y_ + P(20))], fill=colr); d.polygon([(P(815), y_), (P(840), y_ - P(20)), (P(840), y_ + P(20))], fill=colr)
    d.text((P(780), P(570)), 'sweets', font=font(P(30), 700), fill=INK, anchor='mm')
    masks = {'chia': paste_sprite(img, 'chia', P(1080), P(1240), 640)}; finish(img, masks, 'big_wish', out)

    def jars(name, ttl, counts, pile=0, who=None, qmark=False):
        img, ty = base(0.74); title(img, ttl); d = ImageDraw.Draw(img); masks = {}
        xs = ([170, 380, 590, 800] if who else [200, 450, 700, 950]) if not pile else [460, 640, 820, 1000]
        for k, lab in enumerate(['SAVE', 'SPEND', 'SHARE', 'GROW']):
            jar(img, P(xs[k]), ty + P(20), P(160), P(250), lab, counts[k])
            if qmark: ImageDraw.Draw(img).text((P(xs[k]), ty - P(120)), '?', font=font(P(90), 800), fill=INK, anchor='mm')
        if pile:
            for k in range(pile // 10): stack(d, P(130 + k * 130), ty + P(40), P(110), 10)
            tag(img, P(195), ty + P(140), f'{pile} coins', (224, 64, 143))
        if who: masks[who] = paste_sprite(img, who, P(1095), P(1245), 600)
        finish(img, masks, name, out)
    jars('big_jars_q', [('20 coins, 4 jars', 76, INK), ('How many in each jar?', 60, (224, 64, 143))], [0, 0, 0, 0], pile=20, qmark=True)
    jars('big_jars_a', [('5 coins in each jar!', 76, INK), ('4 x 5 = 20', 64, (224, 64, 143))], [5, 5, 5, 5])
    jars('big_jars_a_duggu', [('5 coins in each jar!', 76, INK)], [5, 5, 5, 5], who='duggu')
    jars('big_jars_a_pip', [('5 coins in every jar!', 76, INK)], [5, 5, 5, 5], who='pip')

    def car(name, answer, who=None):
        img, ty = base(0.74); d = ImageDraw.Draw(img); masks = {}
        if not answer:
            title(img, [('The car costs 2 coins', 70, INK), ('5 SPEND coins - 2 = ?', 64, (224, 64, 143))])
            jar(img, P(330), ty + P(20), P(170), P(270), 'SPEND', 5)
            obj(img, 'car', P(800), ty + P(40), 190); tag(img, P(800), ty - P(200), 'Car = 2 coins', (40, 132, 255))
        else:
            title(img, [('5 - 2 = 3 coins left!', 76, INK), ('the other jars are still full', 50, (224, 64, 143))])
            for k, (lab, n) in enumerate((('SAVE', 5), ('SPEND', 3), ('SHARE', 5), ('GROW', 5))):
                jar(img, P(140 + k * 200), ty + P(20), P(140), P(230), lab, n)
            obj(img, 'car', P(400), ty + P(255), 140); d = ImageDraw.Draw(img)
            for k in range(2): coin(d, P(600 + k * 64), ty + P(205), P(28))
            tag(img, P(632), ty + P(280) - P(10), '2 paid', (40, 132, 255))
        if who: masks[who] = paste_sprite(img, who, P(1095), P(1245), 560)
        finish(img, masks, name, out)
    car('big_car_q', False); car('big_car_a', True, 'pip')

    img, ty = base(0.74); title(img, [('SHARE coins help others!', 74, INK)]); d = ImageDraw.Draw(img)
    jar(img, P(300), ty + P(20), P(190), P(290), 'SHARE', 5)
    d = ImageDraw.Draw(img); hx, hy = P(700), P(560)                   # arrow from the SHARE jar to a big heart
    d.line((P(430), P(560), P(560), P(560)), fill=JAR['SHARE'], width=P(12)); d.polygon([(P(560), P(532)), (P(600), P(560)), (P(560), P(588))], fill=JAR['SHARE'])
    R = P(80); hc = P(840); hy = P(540)                               # heart: two circles + a point
    for sx_ in (-1, 1): d.ellipse((hc + sx_ * 0.7 * R - R, hy - R, hc + sx_ * 0.7 * R + R, hy + R), fill=(234, 70, 110))
    d.polygon([(hc - 1.62 * R, hy + 0.4 * R), (hc + 1.62 * R, hy + 0.4 * R), (hc, hy + 2.2 * R)], fill=(234, 70, 110))
    tag(img, P(840), ty + P(110), 'help others', (234, 70, 110))
    masks = {'chia': paste_sprite(img, 'chia', P(1095), P(1245), 600)}; finish(img, masks, 'big_share', out)

    def seedb(name, who=None, ttl=None):
        img, ty = base(0.80); title(img, ttl or [('A tiny seed... grows!', 76, INK), ('with time and care', 56, (224, 64, 143))]); d = ImageDraw.Draw(img); masks = {}
        n = 4; x0, dx = (110, 230) if who else (150, 280); by = ty + P(20)
        for p in range(n):
            cx = P(x0 + p * dx)
            d.polygon([(cx - P(70), by - P(90)), (cx + P(70), by - P(90)), (cx + P(52), by), (cx - P(52), by)], fill=(196, 104, 54), outline=(130, 64, 30))
            d.rectangle((cx - P(78), by - P(106), cx + P(78), by - P(86)), fill=(214, 122, 66), outline=(130, 64, 30))
            d.ellipse((cx - P(66), by - P(116), cx + P(66), by - P(92)), fill=(96, 62, 36))
            if p == 0: d.ellipse((cx - P(16), by - P(128), cx + P(16), by - P(104)), fill=(170, 120, 60), outline=(110, 70, 30), width=P(2))
            else:
                top = by - P(110) - P([0, 70, 150, 230][p]); d.line((cx, by - P(104), cx, top), fill=(62, 160, 70), width=P(8 + 2 * p))
                for j in range(p + 1):
                    yy = by - P(140) - j * P(48); sgn = 1 if j % 2 == 0 else -1
                    d.ellipse((cx + (P(4) if sgn > 0 else -P(60)), yy - P(16), cx + (P(60) if sgn > 0 else -P(4)), yy + P(14)), fill=(86, 196, 86), outline=(40, 120, 50), width=P(2))
                if p == 3:
                    for (ox, oy) in ((-40, 10), (38, 30), (0, -12)): coin(d, cx + P(ox), top + P(oy), P(22))
                    if ttl: tag(img, cx, by + P(70), 'GROW', JAR['GROW'])
            if p < n - 1: d.polygon([(cx + P(100), by - P(180)), (cx + P(130), by - P(165)), (cx + P(100), by - P(150))], fill=(224, 64, 143))
        if who: masks[who] = paste_sprite(img, who, P(1095), P(1245), 600)
        finish(img, masks, name, out)
    seedb('big_seed'); seedb('big_seed_chia', 'chia', [('GROW coins are like seeds!', 70, INK), ('they grow with time', 56, (224, 64, 143))])

    def mapb(name, who=None):
        img, ty = base(0.80); title(img, [('A map to the Hidden Market!', 64, INK)]); masks = {}
        masks['pip'] = paste_sprite(img, 'pip_open', P(250), P(1180), 640)
        d = ImageDraw.Draw(img); px0, py0, px1, py1 = P(470), P(300), P(1210 if not who else 960), P(820)
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((px0 + P(10), py0 + P(16), px1 + P(10), py1 + P(16)), radius=P(26), fill=(60, 30, 10, 110))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(P(10)))); d = ImageDraw.Draw(img)
        d.rounded_rectangle((px0, py0, px1, py1), radius=P(26), fill=(244, 222, 170), outline=(176, 130, 70), width=P(6))
        # the map comes OUT OF Pip's open door (expert check 30 Dec): a parchment roll lies in the door, covering the coins, and unrolls into the big map
        rx0, ry0, rx1, ry1 = DOOR
        d.polygon([(rx1 - P(30), ry0 + P(6)), (px0 + P(4), py1 - P(150)), (px0 + P(4), py1 - P(20)), (rx1 - P(30), ry1 - P(6))], fill=(238, 214, 160), outline=(176, 130, 70))
        d.rounded_rectangle((rx0, ry0, rx1, ry1), radius=(ry1 - ry0) // 2, fill=(244, 222, 170), outline=(150, 108, 56), width=P(5))
        d.ellipse((rx0, ry0, rx0 + (ry1 - ry0) * 0.6, ry1), fill=(222, 196, 140), outline=(150, 108, 56), width=P(4))
        for k in range(3): d.line((rx0 + P(80) + k * P(60), (ry0 + ry1) / 2, rx0 + P(110) + k * P(60), (ry0 + ry1) / 2), fill=(190, 60, 60), width=P(6))
        d.rectangle(((rx0 + rx1) / 2 - P(10), ry0, (rx0 + rx1) / 2 + P(10), ry1), fill=(190, 60, 60))
        w_ = px1 - px0; pts = [(px0 + w_ * a, py0 + (py1 - py0) * b) for a, b in ((.08, .8), (.25, .6), (.42, .78), (.58, .4), (.72, .55), (.86, .3))]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            n_ = int(math.hypot(x2 - x1, y2 - y1) / P(22))
            for k in range(0, n_, 2): d.line((x1 + (x2 - x1) * k / n_, y1 + (y2 - y1) * k / n_, x1 + (x2 - x1) * (k + 1) / n_, y1 + (y2 - y1) * (k + 1) / n_), fill=(190, 60, 60), width=P(7))
        coin(d, pts[0][0], pts[0][1], P(26))
        sx, sy = pts[-1]
        d.rectangle((sx - P(60), sy, sx + P(60), sy + P(80)), fill=(255, 246, 228), outline=(130, 64, 30), width=P(3))
        for k in range(5): d.polygon([(sx - P(72) + k * P(29), sy), (sx - P(43) + k * P(29), sy), (sx - P(52) + k * P(29), sy - P(40)), (sx - P(62) + k * P(29), sy - P(40))], fill=((230, 60, 70) if k % 2 == 0 else (255, 255, 255)))
        d.line((sx - P(26), sy + P(22), sx + P(26), sy + P(62)), fill=(190, 60, 60), width=P(8)); d.line((sx + P(26), sy + P(22), sx - P(26), sy + P(62)), fill=(190, 60, 60), width=P(8))
        for tx, tyy in ((.3, .25), (.62, .8)):
            x_, y_ = px0 + w_ * tx, py0 + (py1 - py0) * tyy
            d.ellipse((x_ - P(26), y_ - P(36), x_ + P(26), y_ + P(12)), fill=(86, 170, 86)); d.rectangle((x_ - P(5), y_ + P(10), x_ + P(5), y_ + P(30)), fill=(120, 80, 40))
        if who: masks[who] = paste_sprite(img, who, P(1110), P(1245), 600)
        finish(img, masks, name, out)
    mapb('big_map'); mapb('big_map_chia', 'chia')


if __name__ == '__main__':
    build_all(sys.argv[1])
