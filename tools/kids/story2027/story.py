# MoneyViel Kids storybook renderer (2027 cast). Vertical 1080x1920 Shorts.
# Storybook style: book illustration with slow Ken Burns, speaker badge (bounce + glow), word-for-word subtitles.
import json, subprocess, sys, math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = '/home/claude/moneyviel-reels'
FONT = REPO + '/tools/kids/Fredoka.ttf'
VOX = REPO + '/upload/kids/voices/handover_week/'
SND = REPO + '/upload/kids/sound2027/'
CAST = REPO + '/tools/kids/cast_art/'
LOGO = REPO + '/upload/kids/logo2027/MoneyViel-Kids-logo-2027_transparent_4096.png'
W, H, FPS, SR = 1080, 1920, 30, 48000
COL = {'hoot': (255, 176, 32), 'duggu': (76, 195, 255), 'chia': (167, 120, 255), 'pip': (255, 111, 165)}
NAME = {'hoot': 'Mr. Hoot', 'duggu': 'Duggu', 'chia': 'Chia', 'pip': 'Pip'}
HEADFRAC = {'duggu': .36, 'chia': .36, 'pip': .62, 'hoot': .55}

def font(sz, wt=600):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f

def load_audio(f, ch=1):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    a = np.frombuffer(b, np.float32).copy()
    return a.reshape(-1, ch) if ch > 1 else a

def db(x): return 10 ** (x / 20)

def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def rgba(img): return np.array(img.convert('RGBA'))

def over(dst, src, x, y, alpha=1.0):
    """alpha-composite RGBA numpy src onto RGB dst at x,y (clipped)."""
    h, w = src.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]
    alpha = min(1.0, max(0.0, float(alpha)))
    if alpha <= 0: return
    a = (s[:, :, 3:4].astype(np.float32) / 255.0) * alpha
    d = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (d * (1 - a) + s[:, :, :3].astype(np.float32) * a).astype(np.uint8)

def rounded_mask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return m

# ---------- static assets ----------
def portrait(ch, size=250):
    im = Image.open(CAST + ch + '.png').convert('RGBA'); im = im.crop(im.getbbox())
    head = im.crop((0, 0, im.width, int(im.height * HEADFRAC[ch])))
    s = size / max(head.width, head.height) * 1.05
    head = head.resize((int(head.width * s), int(head.height * s)), Image.LANCZOS)
    disc = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    bg = Image.new('RGBA', (size, size), (255, 250, 238, 255))
    bg.alpha_composite(head, ((size - head.width) // 2, size - head.height + int(size * .04)))
    disc.paste(bg, (0, 0), m)
    ring = Image.new('RGBA', (size + 24, size + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(ring)
    d.ellipse((0, 0, size + 23, size + 23), fill=COL[ch] + (255,)); d.ellipse((7, 7, size + 16, size + 16), fill=(255, 255, 255, 255))
    ring.alpha_composite(disc, (12, 12))
    glow = Image.new('RGBA', (size + 140, size + 140), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((40, 40, size + 100, size + 100), fill=COL[ch] + (230,))
    glow = glow.filter(ImageFilter.GaussianBlur(26))
    return rgba(ring), rgba(glow)

def subtitle_card(ch, text, w=700):
    f, fn = font(50, 600), font(40, 700)
    tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    lines = wrap(tmp, text, f, w - 60)
    lh = 62; h = 80 + lh * len(lines) + 30
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 14, w + 10, h + 14), 36, fill=(30, 20, 50, 70))
    d.rounded_rectangle((0, 0, w, h), 36, fill=(255, 255, 255, 245), outline=COL[ch] + (255,), width=6)
    d.text((32, 18), NAME[ch], font=fn, fill=COL[ch])
    for i, l in enumerate(lines): d.text((32, 76 + i * lh), l, font=f, fill=(43, 29, 58))
    return rgba(im)

def big_card(lines, sub=None, accent=(255, 176, 32), w=960):
    f1, f2 = font(66, 700), font(48, 600)
    tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    L = []
    for t in lines: L += wrap(tmp, t, f1, w - 80)
    S = wrap(tmp, sub, f2, w - 80) if sub else []
    h = 60 + 80 * len(L) + 66 * len(S) + 50
    im = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 18, w + 12, h + 18), 48, fill=(30, 20, 50, 90))
    d.rounded_rectangle((0, 0, w, h), 48, fill=(255, 252, 244, 250), outline=accent + (255,), width=10)
    y = 50
    for t in L:
        tw = d.textlength(t, font=f1); d.text(((w - tw) / 2, y), t, font=f1, fill=(59, 31, 143)); y += 80
    for t in S:
        tw = d.textlength(t, font=f2); d.text(((w - tw) / 2, y + 6), t, font=f2, fill=(224, 64, 143)); y += 66
    return rgba(im)

def scene_img(path, size=1000):
    im = Image.open(path).convert('RGB'); s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    im = im.resize((int(size * 1.12), int(size * 1.12)), Image.LANCZOS)
    return np.array(im)

def bg_from(path):
    im = Image.open(path).convert('RGB').resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(10))
    a = np.array(im.resize((W, H), Image.BILINEAR)).astype(np.float32)
    a = a * 0.55 + np.array([40, 26, 70], np.float32) * 0.45
    return a.astype(np.uint8)

# ---------- build ----------
def build(spec_path, out_mp4):
    spec = json.load(open(spec_path))
    gap = spec.get('gap', 0.2)
    # audio timeline
    events, t = [], spec.get('lead', 0.15)
    for b in spec['beats']:
        if b['type'] == 'line':
            a = load_audio(VOX + b['id'] + '.wav'); dur = len(a) / SR
            events.append(dict(b, t0=t, t1=t + dur, audio=a)); t += dur + gap
        elif b['type'] == 'pause':
            events.append(dict(b, t0=t, t1=t + b['dur'])); t += b['dur'] + gap
    end_t0 = t; total = t + spec.get('endcard', 1.3)
    N = int(total * SR)
    voice = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    tick, sp = load_audio(SND + 'tick.mp3'), load_audio(SND + 'sparkle.mp3')
    def put(buf, a, t0, g=1.0):
        i = int(t0 * SR); j = min(N, i + len(a)); buf[i:j] += a[:j - i] * g
    for e in events:
        if 'audio' in e: put(voice, e['audio'], e['t0'])
        if e.get('sfx') == 'sparkle': put(fx, sp, e['t0'], db(-9))
        if e['type'] == 'pause' and e.get('tick'): put(fx, tick[:int(e['dur'] * SR)], e['t0'], db(-7))
    bg = load_audio(SND + 'bgloop_seamless.mp3'); bg = np.tile(bg, int(N / len(bg)) + 1)[:N]
    env = np.convolve(np.abs(voice), np.ones(int(.15 * SR)) / (.15 * SR), 'same')
    duck = np.convolve(np.where(env > 0.01, db(-23), db(-15)), np.ones(int(.3 * SR)) / (.3 * SR), 'same').astype(np.float32)
    fade = np.ones(N, np.float32); fade[:int(.3 * SR)] = np.linspace(0, 1, int(.3 * SR)); fade[-int(.6 * SR):] = np.linspace(1, 0, int(.6 * SR))
    jing = load_audio(SND + 'jingle.mp3')[:int(spec.get('endcard', 1.3) * SR)]
    jing[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR))
    mix = voice + fx + bg * duck * fade
    put(mix, jing, end_t0, db(-4))
    mix /= max(1, np.abs(mix).max() / 0.95)
    wav = out_mp4 + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', wav], input=mix.tobytes(), check=True)

    # visuals: scenes are set per beat ('scene'); persist until changed
    scenes, cur = [], None
    for e in events:
        if e.get('scene'): cur = e['scene']
        e['scene_path'] = cur
    sc_cache, bg_cache = {}, {}
    port = {c: portrait(c) for c in COL}
    subs = {e['id']: subtitle_card(e['who'], e['text']) for e in events if e['type'] == 'line'}
    cards = {}
    for e in events:
        if e.get('card'): cards[id(e)] = big_card(e['card'], e.get('card_sub'), COL.get(e.get('who', 'hoot'), (255, 176, 32)))
    logo = Image.open(LOGO).convert('RGBA'); logo.thumbnail((250, 250)); logo_s = rgba(logo)
    logo2 = Image.open(LOGO).convert('RGBA'); logo2.thumbnail((860, 860)); logo_b = rgba(logo2)
    hook = big_card([spec['hook']], None, (255, 92, 138), 940) if spec.get('hook') else None
    endc = big_card([spec['end_text']], spec.get('end_sub'), (122, 92, 255), 900)
    nums = {n: rgba(_num(n)) for n in range(1, 10)}
    SQ = 1000; SX, SY = (W - SQ) // 2, 250
    mask = np.array(rounded_mask(SQ, SQ, 54)).astype(np.float32)[:, :, None] / 255
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out_mp4], stdin=subprocess.PIPE)
    nf = int(total * FPS)
    scene_start = {}
    for fi in range(nf):
        t = fi / FPS
        e = next((x for x in events if x['t0'] <= t < x['t1'] + gap), events[-1] if t >= events[-1]['t0'] else events[0])
        in_end = t >= end_t0
        sp_ = e['scene_path']
        if sp_ not in sc_cache: sc_cache[sp_] = scene_img(sp_, SQ); bg_cache[sp_] = bg_from(sp_)
        if sp_ not in scene_start: scene_start[sp_] = t
        frame = bg_cache[sp_].copy()
        # Ken Burns: slow zoom + drift since this scene started
        img = sc_cache[sp_]; k = min(1, (t - scene_start[sp_]) / 9.0)
        z = 1.0 + 0.10 * (1 - k); big = img.shape[0]
        crop = int(big / (1.12 * (1 + 0.10 * k)) * 1.12 / 1.12)
        crop = int(big / (1.0 + 0.10 * k) / 1.12 * 1.0 * 1.12 / 1.12)
        cs = int(big / 1.12 / (1 + 0.08 * k) * 1.0)
        ox = int((big - cs) * (0.5 + 0.25 * math.sin(k * 1.2) * spec.get('pan', 1)))
        oy = int((big - cs) * 0.5)
        view = cv2.resize(img[oy:oy + cs, ox:ox + cs], (SQ, SQ), interpolation=cv2.INTER_AREA)
        region = frame[SY:SY + SQ, SX:SX + SQ].astype(np.float32)
        frame[SY:SY + SQ, SX:SX + SQ] = (region * (1 - mask) + view.astype(np.float32) * mask).astype(np.uint8)
        over(frame, logo_s, 40, 40)
        # speaker badge + subtitle
        if not in_end and e['type'] == 'line':
            ch = e['who']; lt = t - e['t0']; speaking = lt < (e['t1'] - e['t0'])
            bounce = (abs(math.sin(lt * 7.5)) * 16 if speaking else 0)
            pop = min(1, lt / 0.18); s_ = 0.85 + 0.15 * pop
            ring, glow = port[ch]
            ga = 0.55 + 0.45 * abs(math.sin(lt * 4)) if speaking else 0.3
            px, py = 40, 1290 - int(bounce)
            over(frame, glow, px - 58, py - 58, ga)
            over(frame, ring, px, py)
            sub = subs[e['id']]; over(frame, sub, 330, 1300, pop)
        if not in_end and e.get('card') and t >= e['t0'] + e.get('card_at', 0):
            c = cards[id(e)]; a = min(1, (t - e['t0'] - e.get('card_at', 0)) / 0.25)
            over(frame, c, (W - c.shape[1]) // 2, SY + SQ // 2 - c.shape[0] // 2, a)
            if e['type'] == 'pause' and e.get('count'):
                n = int(math.ceil(e['t1'] - t)); n = max(1, min(9, n))
                nn = nums[n]; over(frame, nn, (W - nn.shape[1]) // 2, SY + SQ // 2 + c.shape[0] // 2 - 40)
        if hook is not None and t < 2.6:
            a = min(1, t / 0.2) * (1 if t < 2.3 else (2.6 - t) / 0.3)
            over(frame, hook, (W - hook.shape[1]) // 2, 70 + SY // 3, a)
        if in_end:
            a = min(1, (t - end_t0) / 0.25)
            frame = (frame.astype(np.float32) * (1 - 0.6 * a)).astype(np.uint8)
            over(frame, logo_b, (W - logo_b.shape[1]) // 2, 420, a)
            over(frame, endc, (W - endc.shape[1]) // 2, 1000, a)
        ff.stdin.write(frame.tobytes())
    ff.stdin.close(); ff.wait()
    os.remove(wav)
    return total

def _num(n):
    im = Image.new('RGBA', (170, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((5, 5, 165, 165), fill=(255, 92, 138, 255), outline=(255, 255, 255, 255), width=8)
    f = font(100, 700); tw = d.textlength(str(n), font=f); d.text(((170 - tw) / 2, 18), str(n), font=f, fill='white')
    return im

if __name__ == '__main__':
    print(build(sys.argv[1], sys.argv[2]))
