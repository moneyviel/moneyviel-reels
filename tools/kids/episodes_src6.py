# Episode 44 (goodbye Short, 31 Dec 2026) for MoneyViel Kids (batch 24-30 Dec 2026). Same format as episodes_src4.py.
# Run: python3 episodes_src6.py  -> writes episodes/ep037.js .. ep043.js (fails on any wrong maths or too-short text time)
import json, os, re
HASHTAGS = '#MoneyVielKids #KidsStory #MathsForKids'  # RUNBOOK 0u: at most 3 hashtags
EPS = [
dict(no=44, date='2026-12-31', title="Goodbye for now, Piggu & Sikka!", bg='dusk', checks=[['4*5', 20], ['30-20', 10]],
 next="Meet the NEW Money Club! 🎉", lesson_short="Plan and share", tl="Goodbye",
 beats=[
 {'k':'hook','text':'Why is Piggu<br>packing a bag? 🤔','prop':'🧳','cover':True},
 {'k':'say','who':'piggu','text':'We\'re off round the world! 🌍<br>I\'ll send postcards home.','prop':'🌍','mp':'wow','dur':5.4},
 {'k':'say','who':'sikka','text':'We have 30 coins for postcards.<br>Each one costs 5! 📮','ms':'wink','dur':5.9},
 {'k':'guess','q':'4 postcards.<br>5 coins each.<br>How many coins?','ans':{'kind':'stacks','n':4,'step':5,'label':'Card'},'answer':'20 coins! 📮','ansSize':104},
 {'k':'choice','setup':'30 − 20 = 10<br>coins left.','q':'Buy sweets, or leave<br>10 in the Club jar?','answer':'Club jar! 💛','explain':'Share what<br>you can!','hold':5},
 {'k':'win','who':'piggu','text':'See you on<br>a postcard! 🎉','prop':'🌍'},
 {'k':'lesson','text':'Plan your money,<br>share what you can! ⭐','next':"Meet the NEW Money Club! 🎉"}],
 story=["Piggu and Sikka are off on a round-the-world coin trip!", "They have 30 coins for postcards, and each postcard costs 5 coins."],
 guess=["4 postcards, 5 coins each. How many coins?", "<strong>Answer: 20 coins!</strong> 4 × 5 = 20.", "30 − 20 = 10 coins left. Buy sweets, or leave 10 coins in the Club jar? <strong>Leave them in the Club jar!</strong> Share what you can."],
 activity="Make a postcard with a grown-up: draw your favourite place and write one money tip on the back for a friend.",
 yt="Goodbye for now, Piggu & Sikka! 👋 Postcard Money Maths | Piggu & Sikka | MoneyViel Kids Ep 44",
 desc="Piggu and Sikka are off on a round-the-world coin trip! 🌍\nPause and guess: 4 postcards at 5 coins each. How many coins?\nThen: buy sweets, or leave 10 coins in the Club jar?\n\nLesson: Plan your money, share what you can! ⭐\nNext: meet the NEW Money Club! 🎉",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "sharing for kids", "multiplication story for kids", "kids cartoon money lesson"]),
]

# ---- readability / timing checks (RUNBOOK 0m C, SERIES.md pause-and-guess rules) ----
def words(t):
    t = re.sub(r'<[^>]+>', ' ', t).replace('&amp;', '&')
    return len([w for w in t.split() if re.search(r'[A-Za-z0-9]', w)])
def need(t): return words(t) / 2.5 + 1.5
def timing(e):
    errs, total = [], 0.0
    for b in e['beats']:
        k = b['k']
        if k == 'hook': d = b.get('dur', 4); vis = [(b['text'], d - (0 if b.get('cover') else 0.1))]
        elif k == 'say': d = b.get('dur', 4.5); vis = [(b['text'], d - 0.3)]
        elif k == 'show': d = b.get('dur', 4); vis = [(b['text'], d)] + ([(b['sub'], d - 0.6)] if b.get('sub') else [])
        elif k == 'guess':
            th, hold = b.get('think', 6), b.get('hold', 5); A = 1.5 + th
            extra = b['ans']['n'] * 0.35 + 0.3 if b['ans']['kind'] == 'stacks' else 0.5
            d = A + extra + hold; vis = [(b['q'], d - 0.5), (b['answer'], hold)]
            if b['ans']['kind'] == 'text': vis.append((b['ans']['text'], extra + hold))
            if hold < 4: errs.append('guess answer held < 4 s')
        elif k == 'choice':
            th, hold = b.get('think', 3), b.get('hold', 4); A = 1 + th; d = A + hold
            vis = [(b['setup'], d), (b['q'], d - 0.5), (b['answer'], hold), (b['explain'], hold - 0.5)]
            if hold < 3.5: errs.append('twist answer held < 3.5 s')
        elif k == 'win': d = b.get('dur', 5); vis = [(b['text'], d - 0.4)]
        elif k == 'lesson': d = b.get('dur', 6); vis = [(b['text'], d), ('Next time: ' + b['next'], d - 1.5)]
        for t, v in vis:
            if v + 1e-9 < need(t): errs.append(f"{k}: '{t}' {v:.1f}s < {need(t):.1f}s")
            if words(t) > 12: errs.append(f"{k}: '{t}' has {words(t)} words")
        total += d
    if not 45 <= total <= 58: errs.append(f'duration {total:.2f}s outside 45-58')
    return total, errs

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for e in EPS:
        for expr, want in e['checks']:
            got = eval(expr)
            assert got == want, (e['no'], expr, got, want)
        total, errs = timing(e)
        assert not errs, (e['no'], errs)
        spec = {k: e[k] for k in ('no', 'title', 'bg', 'checks', 'beats')}
        spec['safe'] = True  # epkit.js: Ep 23+ layout with all top text below y 380
        js = f"// Ep {e['no']}: {e['title']} (generated from episodes_src6.py; maths checks listed in 'checks')\nKIT({json.dumps(spec, ensure_ascii=False, indent=0)});\n"
        open(os.path.join(here, 'episodes', 'ep%03d.js' % e['no']), 'w').write(js)
        print(e['no'], e['date'], e['title'], f'{total:.2f}s')
    # continuity: each episode's "next" must be the next episode's title
    for a, b in zip(EPS, EPS[1:]):
        assert a['next'].startswith(b['title']), (a['no'], a['next'], b['title'])
    print('ok', [e['no'] for e in EPS])
