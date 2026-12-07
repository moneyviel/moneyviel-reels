# Kids batch payloads: pending/kids-yt-<a>-<b>.json + pending/kids-posts-<a>-<b>.json (SHORT_URL filled at upload time)
# usage: python3 build_kids_payloads.py [episodes_srcN]   (default episodes_src2 = Ep 16-22; episodes_src3 = Ep 23-29)
import json, os, re, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SRC = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else 'episodes_src2')
EPS = SRC.EPS
TAGLINE = getattr(SRC, 'HASHTAGS', '#MoneyVielKids #KidsStory #MathsForKids #Shorts')
CR = "© 2026 MoneyViel Kids. All rights reserved. Piggu, Sikka and all MoneyViel Kids characters, stories and music are our own. Sharing the link is welcome; please don't download, re-upload or reuse our videos or characters."
P = lambda t: f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
Hh = lambda t: f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->'
yt, posts = [], []
for e in EPS:
    n = e['no']; nxt = e['next']
    desc = e['desc'] + f"\n\nA story with no voice, made for kids aged 5 to 12 to watch and play along.\nNext time: {nxt}\n\n{TAGLINE}\n\n{CR}"
    assert len(e['yt']) <= 100
    assert not re.search(r'https?://|www\.|comment below|\bprize', desc, re.I), n  # RUNBOOK 2c: no links, no prizes, no comment asks
    item = dict(ep=n, date=e['date'], file=f'mvk-ep{n:03d}.mp4', title=e['yt'], desc=desc)
    if 'tags' in e: assert 5 <= len(e['tags']) <= 8 and sum(map(len, e['tags'])) < 450; item.update(tags=e['tags'], time='18:00', made_for_kids=True, playlist='Piggu & Sikka Stories: Money Shorts for Kids (in order)')
    yt.append(item)
    lesson = [b for b in e['beats'] if b['k'] == 'lesson'][0]['text'].replace('<br>', ' ')
    intro = e['story'][0]
    body = [P(intro),
        '<!-- wp:embed {"url":"SHORT_URL","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-9-16 wp-has-aspect-ratio"} -->\n<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-9-16 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">\nSHORT_URL\n</div></figure>\n<!-- /wp:embed -->',
        Hh('The story')] + [P(x) for x in e['story'][1:]] + [Hh('Pause and guess! 🤔')] + [P(x) for x in e['guess']] + \
        [Hh("Today's lesson ⭐"), P(f'<strong>{lesson}</strong>'), Hh('Try it at home'), P(e['activity']), Hh('Next time'), P(f'{nxt} Come back to find out what happens.'),
         P('<em>For parents and teachers: MoneyViel Kids stories teach simple money ideas through play. We use "coins" instead of a real currency so children everywhere can follow along. This is for learning only.</em>'),
         '<!-- wp:paragraph {"fontSize":"small"} -->\n<p class="has-small-font-size">This content is for general education only and is not financial, investment, tax or legal advice. Please consult a qualified professional before making financial decisions.</p>\n<!-- /wp:paragraph -->']
    TL = {16: 'Party Budget', 17: 'Money-Making', 18: 'Needs and Wants', 19: 'Sharing', 20: 'Compare Prices', 21: 'Saving Goal', 22: 'Saving Energy'}
    title = f"{e['title']}: A {e.get('tl') or TL[n]} Story for Kids (Episode {n})"
    hook = [b for b in e['beats'] if b['k'] == 'hook'][0]['text'].replace('<br>', ' ')
    exc = f"{hook} Piggu and Sikka's money story, Episode {n}."
    assert len(exc) <= 120, (n, len(exc))
    posts.append(dict(n=n, title=title, content='\n\n'.join(body), excerpt=exc, date=e['date'] + 'T18:05:00',
        categories=[67], comment_status='closed', ping_status='closed', status='future',
        img=f'upload/kids/mvk-ep{n:03d}-feature.jpg', alt=f"Piggu the piggy bank and Sikka the coin in {e['title']}, MoneyViel Kids Episode {n}"))
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'pending')
rng = f"{EPS[0]['no']}-{EPS[-1]['no']}"
json.dump(yt, open(os.path.join(R, f'kids-yt-{rng}.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(posts, open(os.path.join(R, f'kids-posts-{rng}.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', [p['title'] for p in posts])
