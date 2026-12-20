# Episodes 37-43 for MoneyViel Kids (batch 24-30 Dec 2026). Same format as episodes_src4.py.
# Run: python3 episodes_src5.py  -> writes episodes/ep037.js .. ep043.js (fails on any wrong maths or too-short text time)
import json, os, re
HASHTAGS = '#MoneyVielKids #KidsStory #MathsForKids'  # RUNBOOK 0u: at most 3 hashtags
EPS = [
dict(no=37, date='2026-12-24', title="Christmas Star Gifts", bg='dusk', checks=[['6*2', 12], ['12/4', 3], ['3*2', 6], ['6*5', 30], ['30-6', 24]],
 next="The Broken Sled! 🛷", lesson_short="Homemade gifts", tl="Homemade Gift",
 beats=[
 {'k':'hook','text':'12 stars<br>by tonight? ⭐','prop':'🎄','cover':True},
 {'k':'say','who':'piggu','text':'Paper stars for<br>my 6 friends! ⭐','prop':'⭐','mp':'wow'},
 {'k':'say','who':'sikka','text':'2 stars each<br>for every friend! ✨','ms':'wink'},
 {'k':'guess','q':'6 friends,<br>2 stars each.<br>How many stars?','ans':{'kind':'stacks','n':6,'step':2,'label':'Friend'},'answer':'12 stars! ⭐','ansSize':104},
 {'k':'say','who':'piggu','text':'But then… shop stars<br>cost 30 coins! 😮','prop':'🎁','mp':'think','dur':4.8},
 {'k':'choice','setup':'3 sheets of paper:<br>6 coins.','q':'Buy shop stars,<br>or make them?','answer':'Make them! ✂️','explain':'30 − 6 = 24<br>coins saved!','hold':5},
 {'k':'say','who':'sikka','text':'Made with love,<br>shared with joy! 💛','ms':'wow'},
 {'k':'win','who':'piggu','text':'12 happy stars<br>for 6 friends! 🎄','prop':'⭐'},
 {'k':'lesson','text':'Homemade gifts<br>are full of love! 🎁','next':'The Broken Sled! 🛷'}],
 story=["It's Christmas Eve! Piggu wants to give paper stars to 6 friends, 2 stars for each friend.", "One sheet of paper makes 4 stars, and each sheet costs 2 coins."],
 guess=["6 friends, 2 stars each. How many stars does Piggu need?", "<strong>Answer: 12 stars!</strong> 6 × 2 = 12. One sheet makes 4 stars, so 12 ÷ 4 = 3 sheets.", "But then Piggu sees shiny stars in a shop for 30 coins. Buy them, or make them? <strong>Make them!</strong> 3 sheets cost 3 × 2 = 6 coins, so 30 − 6 = 24 coins saved, and every star is made with love."],
 activity="With a grown-up, fold and cut a paper star (or draw one). Write a kind word on it and give it to someone in your home.",
 yt="Christmas Star Gifts 🎄 12 Stars by Tonight? | Piggu & Sikka | MoneyViel Kids Ep 37",
 desc="A Christmas money story for kids: Piggu wants to make paper stars for 6 friends. ⭐\nPause and guess: 6 friends, 2 stars each. How many stars?\nBut then… shiny shop stars cost 30 coins!\n\nLesson: Homemade gifts are full of love! 🎁",
 tags=["piggu and sikka", "moneyviel kids", "christmas story for kids", "homemade gifts for kids", "money story for kids", "multiplication story for kids", "kids cartoon money lesson"]),
dict(no=38, date='2026-12-25', title="The Broken Sled", bg='sky', checks=[['40-15', 25], ['15<40', True], ['25>0', True]],
 next="The Leftover Coins! 🪙", lesson_short="Fix before you buy new", tl="Taking Care",
 beats=[
 {'k':'hook','text':'Oh no!<br>The sled! 🛷','prop':'🛷','cover':True},
 {'k':'say','who':'piggu','text':'Our team sled<br>has a crack! 😢','prop':'🛷','mp':'think'},
 {'k':'show','text':'New sled: 40 coins','sub':'Fix it: 15 coins','prop':'🔧','dur':4.6},
 {'k':'guess','q':'New 40, fix 15.<br>How many coins saved<br>if we fix it?','ans':{'kind':'text','text':'40 − 15 = 25'},'answer':'25 coins! ⭐'},
 {'k':'say','who':'sikka','text':'But then… a shiny<br>red sled! 😆','prop':'🛷','ms':'wow','dur':4.6},
 {'k':'choice','setup':'Our old sled<br>still works well.','q':'Buy new, or<br>fix our sled?','answer':'Fix it! 🔧','explain':'Same fun, and<br>25 coins saved!','hold':5},
 {'k':'say','who':'piggu','text':"We'll be gentle<br>with it now! 💪",'mp':'happy'},
 {'k':'win','who':'sikka','text':'Fixed and fast<br>down the hill! 🛷','prop':'🛷'},
 {'k':'lesson','text':'Fix it before<br>you buy new! 🔧','next':'The Leftover Coins! 🪙'}],
 story=["Piggu and Sikka's team sled has a crack! A new sled costs 40 coins.", "A grown-up says the sled can be fixed for 15 coins."],
 guess=["A new sled costs 40 coins and fixing the old one costs 15. How much do they save if they fix it?", "<strong>Answer: 25 coins!</strong> 40 − 15 = 25.", "But then Sikka sees a shiny red sled! Buy new, or fix the old one? <strong>Fix it!</strong> The old sled still works well, and they save 25 coins. Now they ride carefully, so it lasts."],
 activity="Find one toy at home that needs a little fixing, like a loose wheel or a torn page. Fix it together with a grown-up.",
 yt="The Broken Sled 🛷 Fix It or Buy New? | Piggu & Sikka | MoneyViel Kids Ep 38",
 desc="A money story for kids about taking care of things: Piggu and Sikka's team sled has a crack! 🛷\nPause and guess: new sled 40 or fix it for 15. How much is saved?\nBut then… a shiny red sled!\n\nLesson: Fix it before you buy new! 🔧",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "taking care of things", "fix or buy new", "subtraction story for kids", "kids cartoon money lesson"]),
dict(no=39, date='2026-12-26', title="The Leftover Coins", bg='sun', checks=[['50-35', 15], ['15+10', 25], ['10+15', 25]],
 next="Snowflake Cards! ❄️", lesson_short="Save what is left", tl="Saving",
 beats=[
 {'k':'hook','text':'What about<br>the extra coins? 🪙','prop':'🪙','cover':True},
 {'k':'say','who':'piggu','text':'I had 50 coins<br>for the holidays! 😆','mp':'wow','dur':4.8},
 {'k':'show','text':'Spent: 35 coins','sub':'Gifts and treats','prop':'🎁','dur':4.4},
 {'k':'guess','q':'50 coins,<br>35 spent.<br>How many left?','ans':{'kind':'text','text':'50 − 35 = 15'},'answer':'15 coins left! ⭐'},
 {'k':'say','who':'piggu','text':'But then… a big<br>candy bag! 🍬','prop':'🍬','mp':'think','dur':4.6},
 {'k':'choice','setup':'My jar has 10.<br>10 + 15 = 25!','q':'Candy now, or<br>the saving jar?','answer':'The saving jar! 🫙','explain':'Now the jar has<br>25 coins!','hold':5},
 {'k':'say','who':'sikka','text':'Leftovers help<br>your jar grow! 🌱','ms':'wink'},
 {'k':'win','who':'piggu','text':'My jar is<br>bigger now! 🎉','prop':'🪙'},
 {'k':'lesson','text':'Save what<br>is left over! 🪙','next':'Snowflake Cards! ❄️'}],
 story=["Piggu had 50 coins for the holidays and spent 35 on gifts and treats.", "Some coins are left over. What should Piggu do with them?"],
 guess=["Piggu had 50 coins and spent 35. How many are left?", "<strong>Answer: 15 coins!</strong> 50 − 35 = 15.", "But then Piggu sees a big bag of candy. Candy now, or the saving jar? <strong>The saving jar!</strong> The jar already had 10 coins, so now it has 10 + 15 = 25."],
 activity="Make a \"leftover jar\" with a grown-up from a clean jar or box. Each time you have a few pretend coins left after playing shop, put them in. Count them at the end of the week!",
 yt="The Leftover Coins 🪙 Candy or Save? | Piggu & Sikka | MoneyViel Kids Ep 39",
 desc="A money story for kids about saving leftover coins: Piggu had 50 coins for the holidays. 🪙\nPause and guess: 50 coins, 35 spent. How many are left?\nBut then… a big candy bag!\n\nLesson: Save what is left over! 🪙",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "saving money for kids", "leftover money", "subtraction story for kids", "kids cartoon money lesson"]),
dict(no=40, date='2026-12-27', title="Snowflake Cards", bg='mint', checks=[['6*5', 30], ['30-5', 25]],
 next="The Dripping Tap! 💧", lesson_short="Earning by making", tl="Making and Earning",
 beats=[
 {'k':'hook','text':'Can paper<br>earn coins? ❄️','prop':'❄️','cover':True},
 {'k':'say','who':'sikka','text':"Let's make cards<br>for the fair! ❄️",'ms':'wow'},
 {'k':'show','text':'6 cards,<br>5 coins each','sub':'Paper cost: 5','prop':'✂️','dur':4.6},
 {'k':'guess','q':'6 cards,<br>5 coins each.<br>How many coins?','ans':{'kind':'stacks','n':6,'step':5,'label':'Card'},'answer':'30 coins! ⭐','ansSize':104},
 {'k':'say','who':'piggu','text':"Paper cost 5, so<br>we'd earn 25! 😆",'mp':'wow','dur':4.8},
 {'k':'choice','setup':'2 cards got<br>smudged ink. 😮','q':'Sell them anyway,<br>or make them again?','answer':'Redo them! ✂️','explain':'Spare paper, so<br>still 25 earned!','hold':5.5},
 {'k':'win','who':'piggu','text':'Happy buyers,<br>happy us! 🎉','prop':'❄️'},
 {'k':'lesson','text':'Make it well,<br>earn it well! ❄️','next':'The Dripping Tap! 💧'}],
 story=["There's a winter fair at school! Piggu and Sikka make snowflake cards to sell for 5 coins each.", "The paper and glitter cost 5 coins."],
 guess=["They will sell 6 cards for 5 coins each. How many coins will they get?", "<strong>Answer: 30 coins!</strong> 6 × 5 = 30. The paper cost 5, so they will earn 30 − 5 = 25 coins.", "But then, before the fair, they see that 2 cards got smudged. Sell them anyway, or make them again? <strong>Make them again!</strong> Buyers should get good cards. They use spare paper, so they still earn 25 coins and every buyer is happy."],
 activity="Make one snowflake card with a grown-up: fold paper, cut small shapes and open it up. Give it to someone you love.",
 yt="Snowflake Cards ❄️ Can Paper Earn Coins? | Piggu & Sikka | MoneyViel Kids Ep 40",
 desc="A money story for kids about earning by making: Piggu and Sikka make snowflake cards for the school fair. ❄️\nPause and guess: 6 cards, 5 coins each. How many coins?\nBut then… 2 cards got smudged!\n\nLesson: Make it well, earn it well! ❄️",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "earning money for kids", "school fair story", "multiplication story for kids", "kids cartoon money lesson"]),
dict(no=41, date='2026-12-28', title="The Dripping Tap", bg='sky', checks=[['2*7', 14]],
 next="Piggu's Year in Coins! ⭐", lesson_short="Don't waste what we use", tl="Saving Water",
 beats=[
 {'k':'hook','text':'Drip, drip…<br>what a waste! 💧','prop':'💧','cover':True},
 {'k':'say','who':'sikka','text':'The tap drips<br>all day long! 💧','prop':'💧','ms':'think'},
 {'k':'show','text':'2 buckets wasted<br>every day','sub':'Drip, drip, drip!','prop':'🪣','dur':4.8},
 {'k':'guess','q':'2 buckets a day<br>for 7 days.<br>How many buckets?','ans':{'kind':'stacks','n':7,'step':2,'label':'Day'},'answer':'14 buckets! 😮','ansSize':104},
 {'k':'say','who':'piggu','text':'But then… I leave<br>it on to brush! 🪥','prop':'🪥','mp':'think','dur':5.0},
 {'k':'choice','setup':'Water costs coins<br>for the family.','q':'Leave it running,<br>or turn it off?','answer':'Turn it off! 💧','explain':'And tell a grown-up<br>about the drip!','hold':5},
 {'k':'win','who':'piggu','text':'Tap fixed! Water<br>and coins saved! 🎉','prop':'💧'},
 {'k':'lesson','text':"Don't waste<br>what we use! 💧",'next':"Piggu's Year in Coins! ⭐"}],
 story=["Drip, drip, drip! The tap in Piggu's home is dripping all day long.", "Sikka puts a bucket under it. By night, 2 buckets of water are wasted!"],
 guess=["2 buckets of water are wasted every day. How many buckets in 7 days?", "<strong>Answer: 14 buckets!</strong> 2 × 7 = 14. That's a lot of water!", "But then Piggu leaves the tap running while brushing! Leave it running, or turn it off? <strong>Turn it off!</strong> Water costs coins for the family. Piggu tells a grown-up about the drip, and the tap gets fixed."],
 activity="Go on a \"water detective\" walk at home with a grown-up. Check every tap: is any of them dripping? Turn taps off while you brush your teeth.",
 yt="The Dripping Tap 💧 Drip, Drip… What a Waste! | Piggu & Sikka | MoneyViel Kids Ep 41",
 desc="A money story for kids about not wasting water: the tap in Piggu's home drips all day. 💧\nPause and guess: 2 buckets a day for 7 days. How many buckets?\nBut then… Piggu leaves the tap running!\n\nLesson: Don't waste what we use! 💧",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "saving water for kids", "dont waste water", "multiplication story for kids", "kids cartoon money lesson"]),
dict(no=42, date='2026-12-29', title="Piggu's Year in Coins", bg='sun', checks=[['4*25', 100], ['100-40', 60], ['20+20', 40]],
 next="Piggu's New Year Goal! 🎯", lesson_short="Look back, plan ahead", tl="Year Review",
 beats=[
 {'k':'hook','text':'How much did<br>I save this year? ⭐','prop':'🪙','cover':True,'dur':4.5},
 {'k':'say','who':'piggu','text':"Let's count my<br>jar for the year! 🫙",'mp':'wow','dur':4.8},
 {'k':'guess','q':'4 stacks,<br>25 coins each.<br>How many coins?','ans':{'kind':'stacks','n':4,'step':25,'label':'Stack'},'answer':'100 coins! 🎉','ansSize':104},
 {'k':'say','who':'piggu','text':'But then… a party<br>for all 100? 😆','prop':'🎉','mp':'wow','dur':4.6},
 {'k':'choice','setup':'Party: 40 coins.<br>100 − 40 = 60.','q':'Spend it all,<br>or keep some?','answer':'Keep 60 saved! 🫙','explain':'Fun now, and<br>coins for later!','hold':5},
 {'k':'say','who':'sikka','text':'40 for the party:<br>20 for food, 20 for games! 🎈','ms':'wink','dur':5.8},
 {'k':'win','who':'piggu','text':'What a year!<br>Thank you, Sikka! ⭐','prop':'🪙'},
 {'k':'lesson','text':'Look back,<br>plan ahead! ⭐','next':"Piggu's New Year Goal! 🎯"}],
 story=["It's the last week of the year! Piggu opens the saving jar to count every coin.", "Sikka helps make 4 neat stacks of coins."],
 guess=["4 stacks of 25 coins each. How many coins did Piggu save this year?", "<strong>Answer: 100 coins!</strong> 25 + 25 + 25 + 25 = 100.", "But then Piggu wants a big party with all 100 coins! Spend it all, or keep some? <strong>Keep some!</strong> The party costs 40 coins (20 for food, 20 for games), so 100 − 40 = 60 coins stay saved for next year."],
 activity="With a grown-up, draw 3 good money things you did this year (like saving, sharing or fixing something). Then draw one goal for next year.",
 yt="Piggu's Year in Coins ⭐ How Much Did I Save? | Piggu & Sikka | MoneyViel Kids Ep 42",
 desc="An end-of-year money story for kids: Piggu counts the saving jar for the whole year. ⭐\nPause and guess: 4 stacks of 25 coins. How many coins?\nBut then… a party for all 100 coins?\n\nLesson: Look back, plan ahead! ⭐",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "saving money for kids", "end of year story for kids", "counting coins for kids", "kids cartoon money lesson"]),
dict(no=43, date='2026-12-30', title="Piggu's New Year Goal", bg='dusk', checks=[['120-60', 60], ['60/10', 6], ['60/5', 12], ['60+10*6', 120]],
 next="Goodbye for now! 👋", lesson_short="Set a saving goal", tl="Saving Goal",
 beats=[
 {'k':'hook','text':'A goal for<br>the New Year? 🎯','prop':'🎯','cover':True},
 {'k':'say','who':'piggu','text':'A big art box:<br>120 coins! 🎨','prop':'🎨','mp':'wow','dur':5.0},
 {'k':'say','who':'sikka','text':'You saved 60.<br>60 more to go! 📝','ms':'wink','dur':5.0},
 {'k':'guess','q':'60 more to go.<br>Save 10 a week.<br>How many weeks?','ans':{'kind':'stacks','n':6,'step':10,'label':'Week'},'answer':'6 weeks! ⭐','ansSize':104},
 {'k':'say','who':'piggu','text':'But then… only 5<br>a week? Hmm. 🤔','mp':'think','dur':4.6},
 {'k':'choice','setup':'5 a week means<br>12 weeks.','q':'Give up, or keep<br>going slowly?','answer':'Keep going! 💪','explain':'Slow is still<br>getting there!','hold':5},
 {'k':'say','who':'sikka','text':'Draw your goal<br>on the jar! 🎨','ms':'wow'},
 {'k':'win','who':'piggu','text':'My New Year goal<br>is ready! 🎯','prop':'🎨'},
 {'k':'lesson','text':'Make a goal,<br>make a plan! 🎯','next':"Goodbye for now! 👋"}],
 story=["The New Year is coming! Piggu wants a big art box that costs 120 coins.", "Piggu already saved 60 coins this year. Sikka says, \"Let's make a goal plan for the rest!\""],
 guess=["Piggu needs 60 more coins and saves 10 coins a week. How many weeks?", "<strong>Answer: 6 weeks!</strong> 60 ÷ 10 = 6, and 60 + 60 = 120.", "But then Piggu thinks some weeks there may be only 5 coins to save. 60 ÷ 5 = 12 weeks. Give up, or keep going slowly? <strong>Keep going!</strong> Slow saving still gets there."],
 activity="Draw your own goal with a grown-up: what would you like to save for? Draw a jar with one line for each week of your plan, and colour one line each week.",
 yt="Piggu's New Year Goal 🎯 How Many Weeks? | Piggu & Sikka | MoneyViel Kids Ep 43",
 desc="A New Year money story for kids about a saving goal: Piggu wants a big art box for 120 coins. 🎯\nPause and guess: 60 more to go, 10 a week. How many weeks?\nBut then… what if it's only 5 a week?\n\nLesson: Make a goal, make a plan! 🎯",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "saving goal for kids", "new year story for kids", "division story for kids", "kids cartoon money lesson"]),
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
        js = f"// Ep {e['no']}: {e['title']} (generated from episodes_src5.py; maths checks listed in 'checks')\nKIT({json.dumps(spec, ensure_ascii=False, indent=0)});\n"
        open(os.path.join(here, 'episodes', 'ep%03d.js' % e['no']), 'w').write(js)
        print(e['no'], e['date'], e['title'], f'{total:.2f}s')
    # continuity: each episode's "next" must be the next episode's title
    for a, b in zip(EPS, EPS[1:]):
        assert a['next'].startswith(b['title']), (a['no'], a['next'], b['title'])
    print('ok', [e['no'] for e in EPS])
