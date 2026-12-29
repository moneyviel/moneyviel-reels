# MoneyViel Kids storybook renderer v2 (founder feedback 28 Dec 2026):
# - the speaking character INSIDE the book picture glows + gently bounces (cut-out masks per scene)
# - nothing covers characters: cards ABOVE the picture, subtitles BELOW it
# - Mr. Hoot perches on the top edge of the picture frame; glows/bobs when he narrates
# - page-turn transition with Hoot wing flap between scenes
import json, subprocess, sys, math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import story as _st
_st.W, _st.H = 1920, 1080
from story import font, load_audio, db, wrap, rgba, over, rounded_mask, bg_from, big_card, _num, COL, NAME, VOX, SND, CAST, LOGO, FPS, SR
W, H = 1920, 1080

SQ = 820; SX = 150; SY = 225; RX = 1060; RW = 800          # picture frame
HOOT_H = 200

def subtitle_bar(ch, text, w=800):
    f, fn = font(52, 600), font(40, 700)
    tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    lines = wrap(tmp, text, f, w - 70); lh = 64; h = 78 + lh * len(lines) + 26
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 14, w + 10, h + 14), 36, fill=(30, 20, 50, 70))
    d.rounded_rectangle((0, 0, w, h), 36, fill=(255, 255, 255, 246), outline=COL[ch] + (255,), width=6)
    nm = NAME[ch]; tw = d.textlength(nm, font=fn)
    d.rounded_rectangle((32, 14, 32 + tw + 36, 66), 26, fill=COL[ch] + (255,))
    d.text((50, 18), nm, font=fn, fill='white')
    for i, l in enumerate(lines): d.text((36, 78 + i * lh), l, font=f, fill=(43, 29, 58))
    return rgba(im)

def load_scene(sc):
    """sc: {path, chars:{name: mask_png}} -> base RGB (S x S) + per-char cutout data"""
    im = Image.open(sc['path']).convert('RGB'); s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((1264, 1264), Image.LANCZOS)
    cr = sc.get('crop')  # optional [x, y, size] in 1264-px book coordinates, to show only part of a picture
    if cr: im = im.crop((cr[0], cr[1], cr[0] + cr[2], cr[1] + cr[2])).resize((1264, 1264), Image.LANCZOS)
    base = np.array(im); chars = {}
    for name, mp in sc.get('chars', {}).items():
        m = cv2.imread(mp, 0); m = cv2.resize(m, (1264, 1264))
        if cr: m = cv2.resize(m[cr[1]:cr[1] + cr[2], cr[0]:cr[0] + cr[2]], (1264, 1264))
        _, m = cv2.threshold(m, 127, 255, cv2.THRESH_BINARY)
        raw_area = int((m > 0).sum())
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        if n > 1:
            big = st[1:, 4].max(); keep = [i for i in range(1, n) if st[i, 4] >= 120]
            m = np.where(np.isin(lab, keep), 255, 0).astype(np.uint8)
        kept = int((m > 0).sum())
        assert kept >= 0.95 * raw_area, f"mask {mp}: only {kept/raw_area:.0%} of the character kept"
        print('mask', os.path.basename(mp), f"{kept/raw_area:.1%} kept", flush=True)
        nfrag = cv2.connectedComponentsWithStats(m)[0] - 1
        m0 = m.copy(); a0 = max(1, int((m0 > 0).sum()))
        for k in ((25, 13) if nfrag > 10 else (13,)):  # fragmented outline (e.g. Pip's glowing jars/lights) -> merge pieces into one clean body
            m = cv2.morphologyEx(m0, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
            if (m > 0).sum() <= 1.10 * a0: break
        cs_, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(m); cv2.drawContours(m, cs_, -1, 255, -1)
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats(m)
        if n2 > 2: m = np.where(np.isin(lab2, [i for i in range(1, n2) if st2[i, 4] >= 0.01 * st2[1:, 4].sum()]), 255, 0).astype(np.uint8)
        _, m = cv2.threshold(cv2.GaussianBlur(m, (0, 0), 3), 127, 255, cv2.THRESH_BINARY)  # smooth jagged edge
        # QUALITY GATE (founder rule 29 Dec 2026): glow/bounce must be smooth and perfect -> outline must be one clean body
        cs_q, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); aq = max(1, int((m > 0).sum()))
        rough = sum(cv2.arcLength(c_, True) for c_ in cs_q) / math.sqrt(aq); grow = aq / a0 - 1
        assert len(cs_q) <= 3 and rough <= 11 and grow <= 0.12, f"REDO MASK {mp}: {len(cs_q)} pieces, edge roughness {rough:.1f}, grew {grow:+.0%}"
        print('outline', os.path.basename(mp), f"{nfrag} pieces -> {cv2.connectedComponentsWithStats(m)[0]-1}", flush=True)
        m = cv2.GaussianBlur(m, (3, 3), 0)
        x, y, w, h = cv2.boundingRect((m > 20).astype(np.uint8)); pad = 40
        x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(1264, x + w + pad), min(1264, y + h + pad)
        cut = np.dstack([base[y0:y1, x0:x1], m[y0:y1, x0:x1]])
        mt = m[y0:y1, x0:x1]; rim = cv2.dilate(mt, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); haze = cv2.GaussianBlur(cv2.dilate(mt, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))), (0, 0), 12); gm = np.maximum(cv2.GaussianBlur(rim, (0, 0), 2), (haze.astype(np.float32) * 0.8).astype(np.uint8))
        glow = np.dstack([np.full(gm.shape + (3,), COL[name], np.uint8), gm])
        chars[name] = dict(cut=cut, glow=glow, x0=x0, y0=y0, foot=(x + w / 2 - x0, y + h - y0))
    # glows never paint over other characters standing in front/behind (occlusion)
    full = {}
    for name, c in chars.items():
        m_ = np.zeros((1264, 1264), np.uint8); h_, w_ = c['cut'].shape[:2]; m_[c['y0']:c['y0'] + h_, c['x0']:c['x0'] + w_] = c['cut'][:, :, 3]; full[name] = m_
    # (a) a character's cut-out never includes pixels of another character in front of it
    for name, c in chars.items():
        h_, w_ = c['cut'].shape[:2]
        for o, m_ in full.items():
            if o == name: continue
            ov = cv2.dilate(m_, np.ones((5, 5), np.uint8))[c['y0']:c['y0'] + h_, c['x0']:c['x0'] + w_]
            # only the character drawn IN FRONT (lower foot line) wins the overlap
            if chars[o]['y0'] + chars[o]['foot'][1] > c['y0'] + c['foot'][1]:
                c['cut'][:, :, 3] = (c['cut'][:, :, 3].astype(np.float32) * (1 - ov.astype(np.float32) / 255)).astype(np.uint8)
    for name, c in chars.items():
        others = np.zeros((1264, 1264), np.uint8)
        for o, m_ in full.items():
            if o != name: others = np.maximum(others, cv2.dilate(m_, np.ones((13, 13), np.uint8)))
        h_, w_ = c['glow'].shape[:2]; occ = others[c['y0']:c['y0'] + h_, c['x0']:c['x0'] + w_].astype(np.float32) / 255
        c['glow'][:, :, 3] = (c['glow'][:, :, 3].astype(np.float32) * (1 - occ)).astype(np.uint8)
    return base, chars

def smooth_env(t_in, t_left, r=0.2):
    """0..1 fade-in at line start and fade-out at line end (smoothstep), so glow/bounce never pop"""
    x = max(0.0, min(1.0, t_in / r, t_left / r)); return x * x * (3 - 2 * x)

def stretch(rgba_img, sx, sy, anchor):
    h, w = rgba_img.shape[:2]; ax, ay = anchor
    M = np.float32([[sx, 0, ax * (1 - sx)], [0, sy, ay * (1 - sy)]])
    return cv2.warpAffine(rgba_img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))

def over_rgba_on(dst, src, x, y, alpha=1.0):
    h, w = src.shape[:2]; d = dst[y:y + h, x:x + w].astype(np.float32)
    alpha = min(1.0, max(0.0, float(alpha)))
    a = src[:, :, 3:4].astype(np.float32) / 255 * alpha
    dst[y:y + h, x:x + w] = (d * (1 - a) + src[:, :, :3].astype(np.float32) * a).astype(np.uint8)

def hoot_sprite():
    im = Image.open(CAST + 'hoot.png').convert('RGBA'); im = im.crop(im.getbbox())
    s = HOOT_H / im.height; im = im.resize((int(im.width * s), HOOT_H), Image.LANCZOS)
    a = np.array(im); a[:, :, 3] = np.where(a[:, :, 3] > 128, a[:, :, 3], 0)
    gm = cv2.GaussianBlur(cv2.dilate(a[:, :, 3], np.ones((11, 11), np.uint8)), (0, 0), 12)
    pad = 40; g = np.zeros((a.shape[0] + 2 * pad, a.shape[1] + 2 * pad, 4), np.uint8)
    g[:, :, :3] = COL['hoot']; g[pad:-pad, pad:-pad, 3] = gm
    g[:, :, 3] = cv2.GaussianBlur(g[:, :, 3], (0, 0), 10)
    return a, g


def coin_card(cols, per, shown, w, label):
    im = Image.new('RGBA', (w + 24, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 18, w + 12, 318), 44, fill=(30, 20, 50, 90))
    d.rounded_rectangle((0, 0, w, 300), 44, fill=(255, 252, 244, 250), outline=(255, 111, 165, 255), width=10)
    f = font(46, 700); tw = d.textlength(label, font=f); d.text(((w - tw) / 2, 22), label, font=f, fill=(59, 31, 143))
    cw = (w - 60) / cols; cx0 = 30; base = 262; ch = 22
    fs = font(28, 700)
    for c in range(shown):
        x = cx0 + c * cw + cw / 2
        for k in range(per):
            y = base - k * ch
            d.ellipse((x - cw * 0.38, y - 10, x + cw * 0.38, y + 10), fill=(214, 150, 20), outline=(150, 95, 10), width=2)
            d.ellipse((x - cw * 0.38, y - 14, x + cw * 0.38, y + 6), fill=(255, 205, 60), outline=(170, 110, 15), width=2)
        tl = str(c + 1); ttw = d.textlength(tl, font=fs); d.text((x - ttw / 2, base + 4 - per * ch - 40), tl, font=fs, fill=(224, 64, 143))
    return rgba(im)

def build(spec_path, out_mp4):
    spec = json.load(open(spec_path)); gap = spec.get('gap', 0.12)
    events, t = [], spec.get('lead', 0.6)
    for b in spec['beats']:
        if b['type'] == 'line':
            a = load_audio(VOX + b['id'] + '.wav'); dur = len(a) / SR
            events.append(dict(b, t0=t, t1=t + dur, audio=a)); t += dur + gap
        elif b['type'] == 'song':
            a = load_audio(SND + b['file']); dur = len(a) / SR
            events.append(dict(b, t0=t, t1=t + dur, audio=a)); t += dur + gap
        elif b['type'] == 'pause':
            events.append(dict(b, t0=t, t1=t + b['dur'])); t += b['dur'] + gap
    end_t0 = t - gap + spec.get('hold', 0.7); total = end_t0 + spec.get('endcard', 1.6); N = int(total * SR)
    voice = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    tick, sp, flap = load_audio(SND + 'tick.mp3'), load_audio(SND + 'sparkle.mp3'), None
    def put(buf, a, t0, g=1.0):
        i = int(t0 * SR); j = min(N, i + len(a)); buf[i:j] += a[:j - i] * g
    cur = None
    for e in events:
        if 'audio' in e: put(voice, e['audio'], e['t0'])
        if e.get('sfx') == 'sparkle': put(fx, sp, e['t0'], db(-9))
        if e['type'] == 'pause' and e.get('tick'): put(fx, tick[:int(e['dur'] * SR)], e['t0'], db(-7))
        if e.get('scene'): cur = e['scene']
        e['sc'] = cur
    bg = load_audio(SND + 'bgloop_seamless.mp3'); bg = np.tile(bg, int(N / len(bg)) + 1)[:N]
    env = np.convolve(np.abs(voice), np.ones(int(.15 * SR)) / (.15 * SR), 'same')
    duck = np.convolve(np.where(env > 0.01, db(-23), db(-15)), np.ones(int(.3 * SR)) / (.3 * SR), 'same').astype(np.float32)
    fade = np.ones(N, np.float32); fade[:int(.3 * SR)] = np.linspace(0, 1, int(.3 * SR)); fade[-int(1.8 * SR):-int(.3 * SR)] = np.linspace(1, 0, int(1.5 * SR)); fade[-int(.3 * SR):] = 0
    mix = voice + fx + bg * duck * fade
    if spec.get('endcard', 1.6) > 0.5:
        jing = load_audio(SND + 'jingle.mp3')[:int((spec['endcard'] - 0.3) * SR)]; jing[-int(.8 * SR):] *= np.linspace(1, 0, int(.8 * SR)); put(mix, jing, end_t0, db(-5))
    mix /= max(1, np.abs(mix).max() / 0.95)
    wav = out_mp4 + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', wav], input=mix.tobytes(), check=True)

    scenes = {}; subs = {e['id']: subtitle_bar(e['who'], e['text']) for e in events if e['type'] == 'line'}
    nums = {n: rgba(_num(n)) for n in range(1, 10)}
    hoot, hglow = hoot_sprite(); HX = SX + SQ - hoot.shape[1] - 30; HY = SY - HOOT_H + 18
    cards = {id(e): big_card(e['card'], e.get('card_sub'), COL.get(e.get('who', 'hoot'), (255, 176, 32)), RW) for e in events if e.get('card')}
    cards2 = {id(e): big_card(e['card2'], e.get('card2_sub'), (255, 92, 138), RW) for e in events if e.get('card2')}
    logo = Image.open(LOGO).convert('RGBA'); logo.thumbnail((240, 240)); logo_s = rgba(logo)
    logo2 = Image.open(LOGO).convert('RGBA'); logo2.thumbnail((860, 860)); logo_b = rgba(logo2)
    endc = big_card([spec.get('end_text', 'See you next time!')], spec.get('end_sub'), (122, 92, 255), 900) if spec.get('endcard', 1.6) > 0.5 else None
    mask = np.array(rounded_mask(SQ, SQ, 50)).astype(np.float32)[:, :, None] / 255
    frame_border = rgba(_frame())
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out_mp4], stdin=subprocess.PIPE)
    scene_t0, prev_sc = {}, None
    coin_cache = {}
    for fi in range(int(total * FPS)):
        t = fi / FPS
        e = next((x for x in events if x['t0'] <= t < x['t1'] + gap), events[-1] if t >= events[-1]['t0'] else events[0])
        sc = e['sc']; key = sc['path']
        if key not in scenes: scenes[key] = (load_scene(sc), bg_from(sc['path']))
        if key not in scene_t0: scene_t0[key] = t
        (base, chars), bgimg = scenes[key]
        img = base.copy()
        speaking = e['type'] == 'line' and e['t0'] <= t < e['t1'] and t < end_t0
        who = e.get('who') if speaking else None
        lt = t - e['t0']
        if who in chars:
            c = chars[who]; env = smooth_env(lt, e['t1'] - t); amp = env * (0.5 - 0.5 * math.cos(lt * 2 * math.pi * 1.7))
            g = c['glow'].copy(); g[:, :, 3] = (g[:, :, 3].astype(np.float32) * (env * (0.7 + 0.3 * amp / max(env, 1e-3)))).astype(np.uint8)
            over_rgba_on(img, g, c['x0'], c['y0'])
            cut = c['cut'].copy(); cut[:, :, :3] = np.clip(cut[:, :, :3].astype(np.int16) + 14, 0, 255).astype(np.uint8)
            cut = stretch(cut, 1 + 0.012 * amp, 1 + 0.03 * amp, c['foot'])
            over_rgba_on(img, cut, c['x0'], c['y0'])
        # Ken Burns
        k = min(1, (t - scene_t0[key]) / 10.0); cs = int(1264 / (1.0 + 0.07 * k))
        ox = int((1264 - cs) * (0.5 + 0.3 * math.sin(k * 1.4) * sc.get('pan', 1))); oy = int((1264 - cs) * 0.45)
        view = cv2.resize(img[oy:oy + cs, ox:ox + cs], (SQ, SQ), interpolation=cv2.INTER_AREA)
        frame = bgimg.copy()
        region = frame[SY:SY + SQ, SX:SX + SQ].astype(np.float32)
        frame[SY:SY + SQ, SX:SX + SQ] = (region * (1 - mask) + view.astype(np.float32) * mask).astype(np.uint8)
        over(frame, frame_border, SX - 14, SY - 14)
        # page turn on scene change
        if prev_sc is not None and prev_sc != key and t - scene_t0[key] < 0.45:
            p = (t - scene_t0[key]) / 0.45; wipe = int(SQ * (1 - p))
            old = scenes[prev_sc][0][0]; ov = cv2.resize(old, (SQ, SQ), interpolation=cv2.INTER_AREA)
            frame[SY:SY + SQ, SX:SX + wipe] = ov[:, SQ - wipe:] if wipe > 0 else frame[SY:SY + SQ, SX:SX]
            if wipe > 8: frame[SY:SY + SQ, SX + wipe - 8:SX + wipe] = (frame[SY:SY + SQ, SX + wipe - 8:SX + wipe] * 0.5).astype(np.uint8)
        if t - scene_t0[key] >= 0.45: prev_sc = key
        # Mr. Hoot on the frame
        if who == 'hoot' and 'hoot' not in chars:
            henv = smooth_env(lt, e['t1'] - t); bob = henv * (0.5 - 0.5 * math.cos(lt * 2 * math.pi * 1.7)) * 12; ga = henv * (0.7 + 0.3 * (0.5 - 0.5 * math.cos(lt * 2 * math.pi * 1.2)))
            over(frame, hglow, HX - 40, HY - 40 - int(bob), ga); over(frame, hoot, HX, HY - int(bob))
        elif 'hoot' not in chars:
            flapping = prev_sc is not None and t - scene_t0[key] < 0.45
            dy = int(abs(math.sin(t * 20)) * 10) if flapping else 0
            over(frame, hoot, HX, HY - dy)
        over(frame, logo_s, 36, 36)
        if e['type'] == 'line' and e['t0'] <= t < e['t1'] + gap:
            s_ = subs[e['id']]; over(frame, s_, RX, SY + SQ - s_.shape[0] + 10, min(1, lt / 0.15))
        if e.get('coins') and t < end_t0:
            cols, per, lab = e['coins']; lt2 = t - e['t0']
            shown = max(1, min(cols, int(lt2 / 0.18) + 1))
            key2 = (id(e), shown)
            if key2 not in coin_cache: coin_cache[key2] = coin_card(cols, per, shown, HX - SX - 40, lab if shown == cols else f"Day {shown}: {shown * per} coins")
            cc = coin_cache[key2]; over(frame, cc, SX + 10, max(175, SY - cc.shape[0] - 6), min(1, lt2 / 0.2))
        if e.get('card') and t >= e['t0'] + e.get('card_at', 0) and t < end_t0:
            c = cards[id(e)]; a = min(1, (t - e['t0'] - e.get('card_at', 0)) / 0.25)
            if e.get('card2') and t >= e['t0'] + e['card2_at']:
                c = cards2[id(e)]; a = min(1, (t - e['t0'] - e['card2_at']) / 0.25)
            cx = RX; cy = SY + 10
            over(frame, c, cx, cy, a)
            if e['type'] == 'pause' and e.get('count'):
                n = max(1, min(9, int(math.ceil(e['t1'] - t)))); over(frame, nums[n], RX + RW // 2 - 85, SY + 420)
        if spec.get('hook') and t < 2.4 and not e.get('card'):
            pass
        if endc is not None and t >= end_t0:
            a = min(1, (t - end_t0) / 0.25)
            frame = (frame.astype(np.float32) * (1 - 0.6 * a)).astype(np.uint8)
            over(frame, logo_b, (W - logo_b.shape[1]) // 2, 420, a); over(frame, endc, (W - endc.shape[1]) // 2, 1000, a)
        ff.stdin.write(frame.tobytes())
    ff.stdin.close(); ff.wait(); os.remove(wav); return total

def _frame():
    im = Image.new('RGBA', (SQ + 28, SQ + 28), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, SQ + 27, SQ + 27), 62, outline=(255, 246, 228, 255), width=14)
    return im

if __name__ == '__main__':
    print(build(sys.argv[1], sys.argv[2]))
