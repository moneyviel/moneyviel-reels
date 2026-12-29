# MoneyViel Kids storybook renderer v4 (week of 4-10 Jan 2027)
# One renderer for both layouts:  LAYOUT=v (Shorts 1080x1920, default)  |  LAYOUT=h (long video 1920x1080)
# New in v4 (founder 29 Dec 2026: global audience + Hindi, endings that make kids want what happens next):
#  - bilingual: English voices drive the mp4; a matching Hindi audio track (<out>_hi.m4a) is built on the SAME timeline
#    (each line gets max(English, Hindi) time, so neither language is ever cut)
#  - "Pip's Secret Door" code card (4 digit slots, newest digit glows) - used in lines and on the end card
#  - seed -> sprout -> plant card (GROW jar idea)
#  - coin card: stacks fit for any count (10 per stack ok) + optional coloured jar labels under the stacks
#  - 'song' beat in both layouts
# Everything from v2 kept: speaking character glows + bounces smoothly inside the picture (mask quality gate),
# Mr. Hoot on the frame, cards never cover characters, page-turn, count-down pauses, end card with jingle.
import json, subprocess, sys, math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
LAYOUT = os.environ.get('LAYOUT', 'v')
import story as _st
if LAYOUT == 'h': _st.W, _st.H = 1920, 1080
from story import font, load_audio, db, wrap, rgba, over, rounded_mask, bg_from, big_card, _num, COL, NAME, VOX, SND, CAST, LOGO, FPS, SR
from story2 import load_scene, smooth_env, stretch, over_rgba_on
W, H = _st.W, _st.H

if LAYOUT == 'h':
    # founder 30 Dec: more margin at the bottom of the long video (picture ends ~90 px above the bottom edge)
    SQ = 760; SX = 170; SY = 215; RX = 1060; RW = 800; HOOT_H = 200; SUBW = 800
else:
    SQ = 960; SX = (W - SQ) // 2; SY = 530; RX = None; RW = None; HOOT_H = 250; SUBW = 980

JAR = {'SAVE': (52, 178, 86), 'SPEND': (40, 132, 255), 'SHARE': (255, 136, 24), 'GROW': (150, 80, 230)}
INK = (59, 31, 143); PINK = (224, 64, 143)


def subtitle_bar(ch, text, w=SUBW):
    f, fn = font(52 if LAYOUT == 'v' else 44, 600), font(40 if LAYOUT == 'v' else 34, 700)
    tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    lh = 64 if LAYOUT == 'v' else 54
    lines = wrap(tmp, text, f, w - 70); h = 78 + lh * len(lines) + 26
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 14, w + 10, h + 14), 36, fill=(30, 20, 50, 70))
    d.rounded_rectangle((0, 0, w, h), 36, fill=(255, 255, 255, 246), outline=COL[ch] + (255,), width=6)
    nm = NAME[ch]; tw = d.textlength(nm, font=fn)
    d.rounded_rectangle((32, 14, 32 + tw + 36, 66), 26, fill=COL[ch] + (255,))
    d.text((50, 18), nm, font=fn, fill='white')
    for i, l in enumerate(lines): d.text((36, 78 + i * lh), l, font=f, fill=(43, 29, 58))
    return rgba(im)


def hoot_sprite():
    im = Image.open(CAST + 'hoot.png').convert('RGBA'); im = im.crop(im.getbbox())
    s = HOOT_H / im.height; im = im.resize((int(im.width * s), HOOT_H), Image.LANCZOS)
    a = np.array(im); a[:, :, 3] = np.where(a[:, :, 3] > 128, a[:, :, 3], 0)
    gm = cv2.GaussianBlur(cv2.dilate(a[:, :, 3], np.ones((11, 11), np.uint8)), (0, 0), 12)
    pad = 40; g = np.zeros((a.shape[0] + 2 * pad, a.shape[1] + 2 * pad, 4), np.uint8)
    g[:, :, :3] = COL['hoot']; g[pad:-pad, pad:-pad, 3] = gm
    g[:, :, 3] = cv2.GaussianBlur(g[:, :, 3], (0, 0), 10)
    return a, g


def _card_bg(w, h, accent):
    im = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 18, w + 12, h + 18), 44, fill=(30, 20, 50, 90))
    d.rounded_rectangle((0, 0, w, h), 44, fill=(255, 252, 244, 250), outline=accent + (255,), width=10)
    return im, d


def coin_card(cols, per, shown, w, label, jars=None):
    h = 340 if jars else 300
    im, d = _card_bg(w, h, (255, 111, 165))
    f = font(46, 700); tw = d.textlength(label, font=f); d.text(((w - tw) / 2, 22), label, font=f, fill=INK)
    cw = (w - 60) / cols; cx0 = 30; base = 262
    ch = min(22, (base - 118) / per)                      # stacks always fit under the title (10 per stack ok)
    fs, fj = font(28, 700), font(30, 800)
    for c in range(shown):
        x = cx0 + c * cw + cw / 2; r = min(cw * 0.38, 66)
        for k in range(per):
            y = base - k * ch
            d.ellipse((x - r, y - 10, x + r, y + 10), fill=(214, 150, 20), outline=(150, 95, 10), width=2)
            d.ellipse((x - r, y - 14, x + r, y + 6), fill=(255, 205, 60), outline=(170, 110, 15), width=2)
        if jars:
            jl = jars[c]; col = JAR.get(jl, PINK); jw = d.textlength(jl, font=fj)
            d.rounded_rectangle((x - jw / 2 - 14, base + 22, x + jw / 2 + 14, base + 66), 20, fill=col + (255,))
            d.text((x - jw / 2, base + 26), jl, font=fj, fill='white')
        else:
            tl = str(c + 1); ttw = d.textlength(tl, font=fs); d.text((x - ttw / 2, base + 4 - per * ch - 40), tl, font=fs, fill=PINK)
    return rgba(im)


def door_card(digits, w, title="Pip's Secret Door", glow_i=None, pulse=0.0, opened=False):
    if opened: title = 'The door is OPEN!'
    """digits: list of 4 (int or None). glow_i: index of the newest digit (pulses)."""
    h = 300; im, d = _card_bg(w, h, (255, 176, 32))
    # the door (left)
    dx0, dy0, dw, dh = 34, 36, 150, 232
    if opened:                                              # door swung open: golden light pours out
        light = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(light)
        ld.rounded_rectangle((dx0 - 14, dy0 - 14, dx0 + dw + 14, dy0 + dh + 14), 80, fill=(255, 214, 90, 170))
        im.alpha_composite(light.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im)
        d.rounded_rectangle((dx0, dy0, dx0 + dw, dy0 + dh), 70, fill=(255, 236, 160, 255), outline=(232, 172, 40, 255), width=8)
        for k_ in range(5):
            d.line((dx0 + dw // 2, dy0 + dh - 20, dx0 + 20 + k_ * (dw - 40) // 4, dy0 + 30), fill=(255, 255, 255, 200), width=4)
        d.polygon([(dx0 + 4, dy0 + 20), (dx0 + 44, dy0 + 40), (dx0 + 44, dy0 + dh - 30), (dx0 + 4, dy0 + dh - 4)], fill=(120, 70, 220, 255), outline=(232, 172, 40, 255))
    else:
        grad = Image.new('RGBA', (dw, dh)); gd = ImageDraw.Draw(grad)
        for i in range(dh):                                     # purple -> deep violet gradient
            k = i / dh; gd.line((0, i, dw, i), fill=(int(150 - 60 * k), int(90 - 50 * k), int(255 - 90 * k), 255))
        msk = Image.new('L', (dw, dh), 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, dw - 1, dh - 1), 70, fill=255)
        im.paste(grad, (dx0, dy0), msk); d = ImageDraw.Draw(im)
        d.rounded_rectangle((dx0, dy0, dx0 + dw, dy0 + dh), 70, outline=(232, 172, 40, 255), width=8)
        for yy in (dy0 + 70, dy0 + 150): d.line((dx0 + 18, yy, dx0 + dw - 18, yy), fill=(255, 214, 110, 160), width=3)
        lx, ly = dx0 + dw - 42, dy0 + dh // 2 + 8                 # golden lock
        d.arc((lx - 18, ly - 44, lx + 18, ly - 6), 180, 360, fill=(240, 190, 40, 255), width=8)
        d.rounded_rectangle((lx - 26, ly - 22, lx + 26, ly + 26), 10, fill=(255, 205, 60, 255), outline=(170, 110, 15, 255), width=3)
        d.ellipse((lx - 6, ly - 6, lx + 6, ly + 6), fill=(90, 50, 10, 255)); d.rectangle((lx - 2, ly, lx + 2, ly + 14), fill=(90, 50, 10, 255))
        d.ellipse((dx0 + dw // 2 - 8, dy0 + 18, dx0 + dw // 2 + 8, dy0 + 34), fill=(255, 220, 90, 255))   # star on top
    # title + 4 slots (right)
    rx0 = dx0 + dw + 40; rw = w - rx0 - 30
    ft = font(46, 800); tw = d.textlength(title, font=ft); d.text((rx0 + (rw - tw) / 2, 34), title, font=ft, fill=INK)
    sw = min(112, (rw - 3 * 22) / 4); gx = rx0 + (rw - (4 * sw + 3 * 22)) / 2; sy = 112
    fd = font(88, 800)
    for i, v in enumerate(digits):
        x = gx + i * (sw + 22)
        if v is not None and i == glow_i and pulse > 0:
            gl = Image.new('RGBA', im.size, (0, 0, 0, 0)); g = int(8 + 10 * pulse)
            ImageDraw.Draw(gl).rounded_rectangle((x - g, sy - g, x + sw + g, sy + 140 + g), 30 + g, fill=(255, 190, 30, int(120 + 120 * pulse)))
            im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(9))); d = ImageDraw.Draw(im)
        fill = (255, 205, 60, 255) if v is not None else (236, 230, 246, 255)
        d.rounded_rectangle((x, sy, x + sw, sy + 140), 26, fill=fill, outline=(150, 80, 230, 255), width=6)
        s = str(v) if v is not None else '?'; ts = d.textlength(s, font=fd)
        d.text((x + (sw - ts) / 2, sy + 14), s, font=fd, fill=INK if v is not None else (180, 168, 205))
    return rgba(im)


def seed_card(w, stage, label='Time + care = it grows!'):
    """4 panels: seed in soil -> sprout -> small plant -> big plant with golden coin fruits. stage 1..4 = panels shown"""
    h = 330; im, d = _card_bg(w, h, (150, 80, 230))
    f = font(44, 800); tw = d.textlength(label, font=f); d.text(((w - tw) / 2, 20), label, font=f, fill=INK)
    pw = (w - 60) / 4; base = 290
    for p in range(stage):
        cx = 30 + p * pw + pw / 2
        d.polygon([(cx - 52, base - 64), (cx + 52, base - 64), (cx + 38, base), (cx - 38, base)], fill=(196, 104, 54, 255), outline=(130, 64, 30, 255))
        d.rectangle((cx - 58, base - 76, cx + 58, base - 62), fill=(214, 122, 66, 255), outline=(130, 64, 30, 255))
        d.ellipse((cx - 50, base - 84, cx + 50, base - 66), fill=(96, 62, 36, 255))
        if p == 0:
            d.ellipse((cx - 13, base - 94, cx + 13, base - 76), fill=(170, 120, 60, 255), outline=(110, 70, 30, 255), width=2)
        else:
            top = base - 80 - [0, 46, 92, 130][p]
            d.line((cx, base - 78, cx, top), fill=(62, 160, 70, 255), width=6 + p)
            for j in range(p):
                yy = base - 100 - j * 34; s = 1 if j % 2 == 0 else -1
                d.ellipse((cx + (2 if s > 0 else -40), yy - 12, cx + (40 if s > 0 else -2), yy + 10), fill=(86, 196, 86, 255), outline=(40, 120, 50, 255), width=2)
            if p == 3:
                for (ox, oy) in ((-30, top + 6), (28, top + 18), (0, top - 8)):
                    d.ellipse((cx + ox - 15, oy - 15, cx + ox + 15, oy + 15), fill=(255, 205, 60, 255), outline=(170, 110, 15, 255), width=3)
        if p < 3:
            ax = cx + pw / 2; d.polygon([(ax - 10, base - 130), (ax + 8, base - 120), (ax - 10, base - 110)], fill=(255, 111, 165, 255))
    return rgba(im)


def map_card(w, label='A map to the Hidden Market!'):
    h = 330; im, d = _card_bg(w, h, (52, 178, 86))
    f = font(44, 800); tw = d.textlength(label, font=f); d.text(((w - tw) / 2, 20), label, font=f, fill=INK)
    px0, py0, px1, py1 = 40, 84, w - 40, 306
    d.rounded_rectangle((px0, py0, px1, py1), 22, fill=(244, 222, 170, 255), outline=(176, 130, 70, 255), width=5)
    pts = [(px0 + 50, py1 - 40), (px0 + 160, py1 - 90), (px0 + 300, py1 - 50), (px0 + 430, py0 + 70), (px1 - 230, py0 + 110), (px1 - 110, py0 + 60)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = int(math.hypot(x2 - x1, y2 - y1) / 22)
        for k in range(n):
            if k % 2 == 0:
                d.line((x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n, x1 + (x2 - x1) * (k + 1) / n, y1 + (y2 - y1) * (k + 1) / n), fill=(190, 60, 60, 255), width=6)
    for (tx, ty) in ((px0 + 220, py0 + 40), (px0 + 560, py1 - 50)):   # little trees
        d.ellipse((tx - 22, ty - 30, tx + 22, ty + 10), fill=(86, 170, 86, 255)); d.rectangle((tx - 4, ty + 8, tx + 4, ty + 24), fill=(120, 80, 40, 255))
    sx, sy = px1 - 110, py0 + 60                                       # market stall with striped roof
    d.rectangle((sx - 50, sy + 10, sx + 50, sy + 70), fill=(255, 246, 228, 255), outline=(130, 64, 30, 255), width=3)
    for k in range(5): d.polygon([(sx - 60 + k * 24, sy + 10), (sx - 36 + k * 24, sy + 10), (sx - 44 + k * 24, sy - 22), (sx - 52 + k * 24, sy - 22)], fill=((230, 60, 70) if k % 2 == 0 else (255, 255, 255)) + (255,))
    d.line((sx - 60, sy + 10, sx + 60, sy + 10), fill=(130, 64, 30, 255), width=3)
    d.line((sx - 22, sy + 30, sx + 22, sy + 58), fill=(190, 60, 60, 255), width=7); d.line((sx + 22, sy + 30, sx - 22, sy + 58), fill=(190, 60, 60, 255), width=7)
    d.ellipse((px0 + 32, py1 - 58, px0 + 68, py1 - 22), fill=(255, 205, 60, 255), outline=(170, 110, 15, 255), width=3)   # start: a coin
    return rgba(im)


def _frame():
    im = Image.new('RGBA', (SQ + 28, SQ + 28), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, SQ + 27, SQ + 27), 62, outline=(255, 246, 228, 255), width=14)
    return im


def _mix(voice, fx, N, spec, end_t0, nobg=None):
    bg = load_audio(SND + 'bgloop_seamless.mp3'); bg = np.tile(bg, int(N / len(bg)) + 1)[:N]
    env = np.convolve(np.abs(voice), np.ones(int(.15 * SR)) / (.15 * SR), 'same')
    duck = np.convolve(np.where(env > 0.01, db(-23), db(-15)), np.ones(int(.3 * SR)) / (.3 * SR), 'same').astype(np.float32)
    fade = np.ones(N, np.float32); fade[:int(.3 * SR)] = np.linspace(0, 1, int(.3 * SR)); fade[-int(1.8 * SR):-int(.3 * SR)] = np.linspace(1, 0, int(1.5 * SR)); fade[-int(.3 * SR):] = 0
    if nobg is not None: duck = duck * np.convolve(1 - nobg, np.ones(int(.4 * SR)) / (.4 * SR), 'same').astype(np.float32)   # no music bed under the song
    mix = voice + fx + bg * duck * fade
    if spec.get('endcard', 1.6) > 0.5:
        jing = load_audio(SND + 'jingle.mp3')[:int((spec['endcard'] - 0.3) * SR)]; jing[-int(.8 * SR):] *= np.linspace(1, 0, int(.8 * SR))
        i = int(end_t0 * SR); j = min(N, i + len(jing)); mix[i:j] += jing[:j - i] * db(-5)
    return mix / max(1, np.abs(mix).max() / 0.95)


def build(spec_path, out_mp4):
    spec = json.load(open(spec_path)); gap = spec.get('gap', 0.12)
    vox = spec.get('vox', VOX); vox_hi = spec.get('vox_hi')
    events, t = [], spec.get('lead', 0.6)
    for b in spec['beats']:
        if b['type'] == 'line':
            a = load_audio(vox + b['id'] + '.wav'); ah = load_audio(vox_hi + b['id'] + '.wav') if vox_hi else a
            dur = max(len(a), len(ah)) / SR
            events.append(dict(b, t0=t, t1=t + dur, audio=a, audio_hi=ah)); t += dur + gap
        elif b['type'] == 'song':
            a = load_audio(SND + b['file']);
            if b.get('max'): a = a[:int(b['max'] * SR)]; a[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
            dur = len(a) / SR; events.append(dict(b, t0=t, t1=t + dur, audio=a, audio_hi=a)); t += dur + gap
        elif b['type'] == 'pause':
            events.append(dict(b, t0=t, t1=t + b['dur'])); t += b['dur'] + gap
    end_t0 = t - gap + spec.get('hold', 0.7); total = end_t0 + spec.get('endcard', 1.6); N = int(total * SR)
    voice, voice_hi, fx = np.zeros(N, np.float32), np.zeros(N, np.float32), np.zeros(N, np.float32)
    tick, sp = load_audio(SND + 'tick.mp3'), load_audio(SND + 'sparkle.mp3')
    def put(buf, a, t0, g=1.0):
        i = int(t0 * SR); j = min(N, i + len(a)); buf[i:j] += a[:j - i] * g
    cur = None
    for e in events:
        if 'audio' in e:
            g = db(-4) if e['type'] == 'song' else 1.0
            put(voice, e['audio'], e['t0'], g); put(voice_hi, e['audio_hi'], e['t0'], g)
        if e.get('sfx') == 'sparkle' or e.get('door_new') is not None: put(fx, sp, e['t0'] + e.get('door_at', 0), db(-9))
        if e['type'] == 'pause' and e.get('tick'): put(fx, tick[:int(e['dur'] * SR)], e['t0'], db(-7))
        if e.get('scene'): cur = e['scene']
        e['sc'] = cur
    nobg = np.zeros(N, np.float32)
    for e in events:
        if e['type'] == 'song': nobg[int(e['t0'] * SR):int(e['t1'] * SR)] = 1
    wav = out_mp4 + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', wav],
                   input=_mix(voice, fx, N, spec, end_t0, nobg).tobytes(), check=True)
    if vox_hi:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000',
                        '-c:a', 'aac', '-b:a', '192k', out_mp4[:-4] + '_hi.m4a'], input=_mix(voice_hi, fx, N, spec, end_t0, nobg).tobytes(), check=True)

    scenes = {}; subs = {e['id']: subtitle_bar(e['who'], e['text']) for e in events if e['type'] == 'line'}
    nums = {n: rgba(_num(n)) for n in range(1, 10)}
    hoot, hglow = hoot_sprite(); HX = SX + SQ - hoot.shape[1] - 30; HY = SY - HOOT_H + 18
    CW = RW if LAYOUT == 'h' else HX - SX - 40                     # card width
    def card_pos(c):                                                # cards never cover the picture
        return (RX, SY + 10) if LAYOUT == 'h' else (SX + 10, max(175, SY - c.shape[0] - 10))
    BW = 980 if LAYOUT == 'v' else RW                              # wide cards shown BELOW the picture (song lyrics, no subtitles there)
    cards = {id(e): big_card(e['card'], e.get('card_sub'), COL.get(e.get('who', 'hoot'), (255, 176, 32)), BW if e.get('card_below') else CW) for e in events if e.get('card')}
    cards2 = {id(e): big_card(e['card2'], e.get('card2_sub'), (255, 92, 138), BW if e.get('card_below') else CW) for e in events if e.get('card2')}
    tops = {id(e): big_card(e['card_top'], e.get('card_top_sub'), (255, 176, 32), CW) for e in events if e.get('card_top')}
    logo = Image.open(LOGO).convert('RGBA'); logo.thumbnail((240, 240) if LAYOUT == 'v' else (200, 200)); logo_s = rgba(logo)
    endc = big_card([spec.get('end_text', 'See you next time!')], spec.get('end_sub'), (122, 92, 255), 900) if spec.get('endcard', 1.6) > 0.5 else None
    end_door = spec.get('end_door')
    logo2 = Image.open(LOGO).convert('RGBA'); logo2.thumbnail(((560, 560) if end_door else (860, 860)) if LAYOUT == 'v' else ((300, 300) if end_door else (440, 440))); logo_b = rgba(logo2)
    mask = np.array(rounded_mask(SQ, SQ, 50)).astype(np.float32)[:, :, None] / 255
    frame_border = rgba(_frame())
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out_mp4], stdin=subprocess.PIPE)
    scene_t0, prev_sc = {}, None
    cache = {}
    def cached(k, fn):
        if k not in cache: cache[k] = fn()
        return cache[k]
    for fi in range(int(total * FPS)):
        t = fi / FPS
        e = next((x for x in events if x['t0'] <= t < x['t1'] + gap), events[-1] if t >= events[-1]['t0'] else events[0])
        sc = e['sc']; key = sc['path'] + str(sc.get('crop'))
        if key not in scenes:
            scenes[key] = (load_scene(sc), bg_from(sc['path']))
            # QUALITY GATE (founder 29 Dec): an outline may never include any part of another character
            fm = {}
            for n_, f_ in sc.get('chars', {}).items():
                mm = cv2.resize(cv2.imread(f_, 0), (1264, 1264)) > 127
                if sc.get('crop'): cr_ = sc['crop']; mm = cv2.resize(mm[cr_[1]:cr_[1] + cr_[2], cr_[0]:cr_[0] + cr_[2]].astype(np.uint8), (1264, 1264)) > 0
                fm[n_] = mm
            # GLOW v4 (expert check 29 Dec): rebuilt per character -
            #  * hidden only where a character standing IN FRONT covers it (never by characters behind)
            #  * fades out over the bottom 18% so it never runs along a counter, chest or jar the character stands behind
            #  * Mr. Hoot's golden glow is stronger so it shows on warm pictures
            (b0_, ch_), _bg = scenes[key]
            foot_ = {n_: c_['y0'] + c_['foot'][1] for n_, c_ in ch_.items()}
            if sc.get('depth'): foot_ = {n_: sc['depth'].get(n_, 0) * 10000 + v_ for n_, v_ in foot_.items()}   # hand-checked front/back order where feet are hidden (e.g. behind a counter)
            for n_, c_ in ch_.items():
                mt = c_['cut'][:, :, 3]; hh, ww = mt.shape
                rim = cv2.dilate(mt, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); haze = cv2.GaussianBlur(cv2.dilate(mt, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))), (0, 0), 12)
                gm = np.maximum(cv2.GaussianBlur(rim, (0, 0), 2), (haze.astype(np.float32) * 0.8).astype(np.uint8)).astype(np.float32)
                if n_ == 'hoot': gm = np.minimum(255, gm * 1.35)
                ys_ = np.where(mt.max(1) > 20)[0]; top_, bot_ = ys_.min(), ys_.max(); fs_ = bot_ - 0.18 * (bot_ - top_)
                rows = np.arange(hh, dtype=np.float32); ramp = np.clip((bot_ - rows) / max(1.0, bot_ - fs_), 0, 1); gm *= ramp[:, None]
                front = np.zeros((1264, 1264), np.uint8)
                for o_, m_ in fm.items():
                    if o_ != n_ and foot_.get(o_, 0) > foot_[n_]: front = np.maximum(front, cv2.dilate(m_.astype(np.uint8) * 255, np.ones((9, 9), np.uint8)))
                occ = front[c_['y0']:c_['y0'] + hh, c_['x0']:c_['x0'] + ww].astype(np.float32) / 255
                g_ = c_['glow']; g_[:, :, 3] = (gm * (1 - occ)).astype(np.uint8)
                if n_ == 'hoot': g_[:, :, :3] = (255, 200, 50)
            for a_ in fm:
                for b_ in fm:
                    if a_ < b_:
                        ov_ = (fm[a_] & fm[b_]).sum() / max(1, min(fm[a_].sum(), fm[b_].sum()))
                        assert ov_ <= 0.01, f"REDO MASKS {sc['path'][-40:]}: {a_} and {b_} outlines overlap {ov_:.1%}"
        if key not in scene_t0: scene_t0[key] = t
        (base, chars), bgimg = scenes[key]
        img = base.copy()
        speaking = e['type'] in ('line', 'song') and e['t0'] <= t < e['t1'] and t < end_t0
        who = e.get('who') if speaking else None
        lt = t - e['t0']
        if who in chars:
            c = chars[who]; env = smooth_env(lt, e['t1'] - t); amp = env * (0.5 - 0.5 * math.cos(lt * 2 * math.pi * 1.7))
            g = c['glow'].copy(); g[:, :, 3] = (g[:, :, 3].astype(np.float32) * (env * (0.7 + 0.3 * amp / max(env, 1e-3)))).astype(np.uint8)
            over_rgba_on(img, g, c['x0'], c['y0'])
            cut = c['cut'].copy(); cut[:, :, :3] = np.clip(cut[:, :, :3].astype(np.int16) + 14, 0, 255).astype(np.uint8)
            cut = stretch(cut, 1 + 0.012 * amp, 1 + 0.03 * amp, c['foot'])
            over_rgba_on(img, cut, c['x0'], c['y0'])
        k = 0 if sc.get('still') else min(1, (t - scene_t0[key]) / 10.0); cs = int(1264 / (1.0 + 0.07 * k))       # Ken Burns (counting scenes stay still)
        ox = int((1264 - cs) * (0.5 + 0.3 * math.sin(k * 1.4) * sc.get('pan', 1))); oy = int((1264 - cs) * 0.45)
        view = cv2.resize(img[oy:oy + cs, ox:ox + cs], (SQ, SQ), interpolation=cv2.INTER_AREA)
        frame = bgimg.copy()
        region = frame[SY:SY + SQ, SX:SX + SQ].astype(np.float32)
        frame[SY:SY + SQ, SX:SX + SQ] = (region * (1 - mask) + view.astype(np.float32) * mask).astype(np.uint8)
        over(frame, frame_border, SX - 14, SY - 14)
        if prev_sc is not None and prev_sc != key and t - scene_t0[key] < 0.45:     # page turn
            p = (t - scene_t0[key]) / 0.45; wipe = int(SQ * (1 - p))
            old = scenes[prev_sc][0][0]; ov = cv2.resize(old, (SQ, SQ), interpolation=cv2.INTER_AREA)
            if wipe > 0: frame[SY:SY + SQ, SX:SX + wipe] = ov[:, SQ - wipe:]
            if wipe > 8: frame[SY:SY + SQ, SX + wipe - 8:SX + wipe] = (frame[SY:SY + SQ, SX + wipe - 8:SX + wipe] * 0.5).astype(np.uint8)
        if t - scene_t0[key] >= 0.45: prev_sc = key
        if who == 'hoot' and 'hoot' not in chars:                                   # Mr. Hoot on the frame
            henv = smooth_env(lt, e['t1'] - t); bob = henv * (0.5 - 0.5 * math.cos(lt * 2 * math.pi * 1.7)) * 12; ga = henv * (0.7 + 0.3 * (0.5 - 0.5 * math.cos(lt * 2 * math.pi * 1.2)))
            over(frame, hglow, HX - 40, HY - 40 - int(bob), ga); over(frame, hoot, HX, HY - int(bob))
        elif 'hoot' not in chars:
            flapping = prev_sc is not None and t - scene_t0[key] < 0.45
            over(frame, hoot, HX, HY - (int(abs(math.sin(t * 20)) * 10) if flapping else 0))
        over(frame, logo_s, 36, 36 if LAYOUT == 'v' else 20)
        if e['type'] == 'line' and e['t0'] <= t < e['t1'] + gap:
            s_ = subs[e['id']]; a_ = min(1, lt / 0.15)
            if LAYOUT == 'h': over(frame, s_, RX, SY + SQ - s_.shape[0] + 10, a_)
            else: over(frame, s_, (W - s_.shape[1]) // 2, SY + SQ + 30, a_)
        if t < end_t0:
            if e.get('coins'):
                cols, per, lab = e['coins'][:3]; tmpl = e['coins'][3] if len(e['coins']) > 3 else None; jars = e['coins'][4] if len(e['coins']) > 4 else None
                lt2 = t - e['t0'] - e.get('coins_at', 0)
                if lt2 >= 0:
                    shown = max(1, min(cols, int(lt2 / e.get('coin_step', 0.18)) + 1))
                    cc = cached(('coin', id(e), shown), lambda: coin_card(cols, per, shown, CW, lab if shown == cols else (tmpl.format(n=shown, total=shown * per) if tmpl else f"{shown * per} coins"), jars))
                    over(frame, cc, *card_pos(cc), min(1, lt2 / 0.2))
            if e.get('door') is not None and lt >= e.get('door_at', 0):
                ld = lt - e.get('door_at', 0); gi = e.get('door_new'); pulse = round(0.5 - 0.5 * math.cos(ld * 2 * math.pi * 1.2), 1) if gi is not None else 0
                dc = cached(('door', tuple(x if x is not None else -1 for x in e['door']), gi, pulse, e.get('door_open', False)), lambda: door_card(e['door'], CW, glow_i=gi, pulse=pulse, opened=e.get('door_open', False)))
                over(frame, dc, *card_pos(dc), min(1, ld / 0.25))
            if e.get('seed') and lt >= e.get('seed_at', 0):
                ls = lt - e.get('seed_at', 0); stg = 4 if e.get('seed_step', 0.7) <= 0 else max(1, min(4, int(ls / e['seed_step' ] if 'seed_step' in e else ls / 0.7) + 1))
                scd = cached(('seed', stg), lambda: seed_card(CW, stg)); over(frame, scd, *card_pos(scd), min(1, ls / 0.25))
            if e.get('card_top'):
                ct = tops[id(e)]; over(frame, ct, *card_pos(ct), min(1, lt / 0.25) if lt < 0.3 and e is events[0] else 1)
            if e.get('map') and lt >= e.get('map_at', 0):
                mc = cached(('map',), lambda: map_card(CW)); over(frame, mc, *card_pos(mc), min(1, (lt - e.get('map_at', 0)) / 0.25))
            if e.get('card') and t >= e['t0'] + e.get('card_at', 0):
                c = cards[id(e)]; a = min(1, (t - e['t0'] - e.get('card_at', 0)) / 0.25)
                if e.get('card2') and t >= e['t0'] + e['card2_at']:
                    c = cards2[id(e)]; a = min(1, (t - e['t0'] - e['card2_at']) / 0.25)
                if e.get('card_below') and LAYOUT == 'v': over(frame, c, (W - c.shape[1]) // 2, SY + SQ + 40, a)
                else: over(frame, c, *card_pos(c), a)
                if e['type'] == 'pause' and e.get('count'):
                    n = max(1, min(9, int(math.ceil(e['t1'] - t))))
                    if LAYOUT == 'h': over(frame, nums[n], RX + RW // 2 - 85, SY + 420)
                    else: over(frame, nums[n], (W - 170) // 2, SY + SQ + 40)
        if endc is not None and t >= end_t0:
            a = min(1, (t - end_t0) / 0.25)
            frame = (frame.astype(np.float32) * (1 - 0.6 * a)).astype(np.uint8)
            if LAYOUT == 'v':
                ly = 300 if end_door else 420
                over(frame, logo_b, (W - logo_b.shape[1]) // 2, ly, a)
                ey = ly + logo_b.shape[0] + 40 if end_door else 1000
                over(frame, endc, (W - endc.shape[1]) // 2, ey, a)
                if end_door:
                    dc = cached(('enddoor',), lambda: door_card(end_door, 900)); over(frame, dc, (W - dc.shape[1]) // 2, ey + endc.shape[0] + 40, a)
            else:
                blocks = [logo_b, endc] + ([cached(('enddoor',), lambda: door_card(end_door, 900))] if end_door else [])
                tot_h = sum(b.shape[0] for b in blocks) + 30 * (len(blocks) - 1); y = (H - tot_h) // 2
                for b in blocks: over(frame, b, (W - b.shape[1]) // 2, y, a); y += b.shape[0] + 30
        ff.stdin.write(frame.tobytes())
    ff.stdin.close(); ff.wait(); os.remove(wav); return total


if __name__ == '__main__':
    print(build(sys.argv[1], sys.argv[2]))
