# Episodes 30-36 for MoneyViel Kids (batch 17-23 Dec 2026). Same format as episodes_src2.py.
# Run: python3 episodes_src4.py  -> writes episodes/ep030.js .. ep036.js
# Fails if any maths check is wrong, or if any text is on screen for less than (words / 2.5) + 1.5 s (RUNBOOK 0m C),
# or if an answer is held for less than 4 s (guess) / 3.5 s (twist), or if an episode is outside 45-58 s.
import json, os, re
HASHTAGS = '#MoneyVielKids #KidsStory #MathsForKids'  # RUNBOOK 0u: at most 3 hashtags
NOTEBOOK = {'svg': '<rect x="24" y="12" width="54" height="76" rx="6" fill="#5bc0ff" stroke="#2f80ed" stroke-width="3"/><rect x="24" y="12" width="12" height="76" rx="4" fill="#2f80ed"/><path d="M44 32 H70 M44 44 H70 M44 56 H64" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'}
COIN = {'svg': '<circle cx="50" cy="50" r="36" fill="#e39b00"/><circle cx="50" cy="47" r="36" fill="#ffc533"/><circle cx="50" cy="47" r="27" fill="none" stroke="#e39b00" stroke-width="4"/><path d="M50 30 L55 42 L68 43 L58 51 L61 64 L50 57 L39 64 L42 51 L32 43 L45 42 Z" fill="#fff3c4"/>'}  # plain play coin (not a real currency)
EPS = [
dict(no=30, date='2026-12-17', title="The Gift Budget", bg='dusk', checks=[['40/4', 10], ['10*4', 40], ['40-15', 25], ['25<30', True], ['15-10', 5]],
 next="Helping Hands! ⛄", lesson_short="Budget for gifts", tl="Budgeting",
 beats=[
 {'k':'hook','text':'4 gifts,<br>40 coins? 🎁','prop':'🎁','cover':True},
 {'k':'say','who':'piggu','text':'Gifts for my<br>4 best friends! 🎁','prop':'🎁','mp':'wow'},
 {'k':'say','who':'sikka','text':"Let's make a<br>gift budget! 📝",'ms':'wink'},
 {'k':'guess','q':'40 coins for<br>4 gifts, the same each.<br>How many per gift?','ans':{'kind':'stacks','n':4,'step':10,'label':'Gift'},'answer':'10 coins each! ⭐','ansSize':104},
 {'k':'say','who':'piggu','text':'But then… this toy<br>costs 15! 😮','prop':'🧸','mp':'think','dur':4.6},
 {'k':'choice','setup':'15 for one gift?<br>Then only 25 left<br>for 3 more gifts.','q':'Spend 15, or<br>keep it at 10?','answer':'Keep it at 10! 🎁','explain':'3 gifts of 10<br>need 30!','hold':5},
 {'k':'say','who':'sikka','text':'Add a card you<br>draw yourself! 💛','ms':'wink'},
 {'k':'win','who':'piggu','text':'4 happy friends,<br>right on budget! 🎉','prop':'🎁'},
 {'k':'lesson','text':'Plan your gift<br>budget first! 🎁','next':'Helping Hands! ⛄'}],
 story=["Piggu wants to give gifts to 4 best friends. Piggu has saved 40 coins.", "Sikka says, \"Let's make a gift budget first, so every friend gets a gift!\""],
 guess=["Piggu has 40 coins for 4 gifts, the same amount for each. How many coins per gift?", "<strong>Answer: 10 coins each!</strong> 10 + 10 + 10 + 10 = 40.", "But then Piggu sees a toy for 15 coins. If Piggu spends 15 on one gift, only 25 coins are left for the other 3 friends, and 3 gifts of 10 need 30. <strong>Keep it at 10!</strong> Piggu picks a 10-coin gift and draws a card to go with it. Every friend gets a gift."],
 activity="Make a gift plan with a grown-up. Draw 4 people you love and 20 paper coins. Share the coins so each person gets the same. How many each? (5!) Then draw a card for one of them.",
 yt="The Gift Budget 🎁 4 Gifts, 40 Coins? | Piggu & Sikka | MoneyViel Kids Ep 30",
 desc="A money story for kids about a gift budget: Piggu has 40 coins and 4 best friends. 🎁\nPause and guess: 40 coins for 4 gifts, the same for each. How many coins per gift?\nBut then… Piggu sees a toy that costs 15!\n\nLesson: Plan your gift budget first! 🎁",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "gift budget for kids", "budgeting for kids", "division story for kids", "kids cartoon money lesson"]),
dict(no=31, date='2026-12-18', title="Helping Hands", bg='sky', checks=[['3*5', 15], ['15*2', 30], ['15+15', 30]],
 next="The Warm Scarf! 🧣", lesson_short="Earning by helping", tl="Helping and Earning",
 beats=[
 {'k':'hook','text':'Can helping<br>earn coins? ⛄','prop':'⛄','cover':True},
 {'k':'say','who':'piggu','text':'I want to earn<br>some coins! 💪','mp':'wow'},
 {'k':'show','text':'Home jobs:<br>5 coins each','sub':'Sweep, fold,<br>water the plants','prop':'🌱','dur':4.6},
 {'k':'guess','q':'3 jobs a day.<br>5 coins each.<br>How many a day?','ans':{'kind':'stacks','n':3,'step':5,'label':'Job'},'answer':'15 coins a day! ⭐','ansSize':104},
 {'k':'say','who':'piggu','text':'But then… oops!<br>Water spilled! 😮','prop':'🌱','mp':'think','dur':5},
 {'k':'choice','setup':'The plants still<br>need water.','q':'Rush to the next job,<br>or do it well?','answer':'Do it well! 💪','explain':'Wipe up, then water<br>slowly and carefully.','hold':5},
 {'k':'say','who':'sikka','text':'2 days of good jobs:<br>15 + 15 = 30! ⭐','ms':'wow','dur':5.5},
 {'k':'win','who':'piggu','text':'I helped well and<br>earned 30 coins! 💪','prop':'⛄'},
 {'k':'lesson','text':'Help well,<br>earn well! 💪','next':'The Warm Scarf! 🧣'}],
 story=["It's a cold winter week. Piggu wants to earn some coins by helping at home.", "A grown-up gives 5 coins for each home job: sweeping, folding clothes and watering the plants."],
 guess=["Piggu does 3 jobs a day, and each job earns 5 coins. How many coins a day?", "<strong>Answer: 15 coins a day!</strong> 5 + 5 + 5 = 15.", "But then Piggu rushes, and the water spills! Rush to the next job, or do it well? <strong>Do it well!</strong> Piggu wipes up and waters the plants slowly. After 2 days of good jobs, Piggu has 15 + 15 = 30 coins."],
 activity="With a grown-up, make a \"Helping Hands\" chart with 3 small home jobs. Draw a star each time a job is done well. How many stars by the weekend?",
 yt="Helping Hands ⛄ Can Helping Earn Coins? | Piggu & Sikka | MoneyViel Kids Ep 31",
 desc="A money story for kids about earning by helping: Piggu does home jobs for 5 coins each. ⛄\nPause and guess: 3 jobs a day, 5 coins each. How many coins a day?\nBut then… Piggu rushes and the water spills!\n\nLesson: Help well, earn well! 💪",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "earning money for kids", "chores story for kids", "multiplication story for kids", "kids cartoon money lesson"]),
dict(no=32, date='2026-12-19', title="The Warm Scarf", bg='mint', checks=[['20+25', 45], ['45>30', True], ['30-20', 10]],
 next="Piggu's Coin Diary! 📒", lesson_short="Needs first", tl="Needs and Wants",
 beats=[
 {'k':'hook','text':'Scarf or<br>robot? 🧣','prop':'🧣','cover':True},
 {'k':'say','who':'piggu','text':'Brrr! My neck<br>is so cold! 🥶','mp':'think'},
 {'k':'show','text':'Warm scarf: 20','sub':'Toy robot: 25','prop':'🤖'},
 {'k':'guess','q':'Scarf 20 + robot 25.<br>How much<br>for both?','ans':{'kind':'text','text':'20 + 25 = 45'},'answer':'45 coins! 😮'},
 {'k':'say','who':'sikka','text':'But then… you only<br>have 30 coins! 🤔','ms':'think','dur':4.6},
 {'k':'choice','setup':'Cold neck today.<br>The robot is fun.','q':'Need or want<br>first?','answer':'The scarf first! 🧣','explain':'30 − 20 = 10 left.<br>Nice and warm!','hold':5},
 {'k':'say','who':'sikka','text':'Save the 10<br>for the robot? 💡','ms':'wink'},
 {'k':'win','who':'piggu','text':'Warm and cozy,<br>10 coins saved! 🧣','prop':'🧣'},
 {'k':'lesson','text':'Needs first,<br>then wants! 🧣','next':"Piggu's Coin Diary! 📒"}],
 story=["It's snowing, and Piggu's neck is very cold! Piggu has 30 coins.", "At the winter market, a warm scarf costs 20 coins and a toy robot costs 25 coins."],
 guess=["A scarf costs 20 coins and a robot costs 25 coins. How much for both?", "<strong>Answer: 45 coins!</strong> 20 + 25 = 45. But Piggu only has 30 coins.", "Need or want first? <strong>The scarf first!</strong> Staying warm is a need, and the robot is a want. 30 − 20 = 10 coins left, and Piggu can keep saving them for the robot."],
 activity="Play \"Need or Want?\" with a grown-up. Draw 6 things, like a coat, a toy, water, sweets, shoes and a game. Put them in two piles: NEED and WANT.",
 yt="The Warm Scarf 🧣 Need or Want First? | Piggu & Sikka | MoneyViel Kids Ep 32",
 desc="A money story for kids about needs and wants: Piggu is cold, but the toy robot looks fun. 🧣\nPause and guess: scarf 20 + robot 25. How much for both?\nBut then… Piggu only has 30 coins!\n\nLesson: Needs first, then wants! 🧣",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "needs and wants for kids", "winter story for kids", "addition story for kids", "kids cartoon money lesson"]),
dict(no=33, date='2026-12-20', title="Piggu's Coin Diary", bg='sun', checks=[['5+10+5', 20], ['30-20', 10], ['5+5', 10]],
 next="The Team Jar! 🤝", lesson_short="Write down your spending", tl="Tracking Spending",
 beats=[
 {'k':'hook','text':'Where did<br>my coins go? 📒','prop':'📒','cover':True},
 {'k':'say','who':'piggu','text':'I had 30 coins.<br>Now only 10! 😮','mp':'wow','dur':4.8},
 {'k':'say','who':'sikka','text':"Let's look in your<br>coin diary! 📒",'prop':'📒','ms':'wink'},
 {'k':'show','text':'Snack 5, comic 10,<br>snack 5','sub':'Piggu wrote<br>every spend!','prop':'📒','dur':4.6},
 {'k':'guess','q':'5 + 10 + 5.<br>How much did<br>Piggu spend?','ans':{'kind':'text','text':'5 + 10 + 5 = 20'},'answer':'20 coins! ⭐'},
 {'k':'say','who':'piggu','text':'But then… snacks<br>cost me 10! 🍬','prop':'🍬','mp':'think','dur':4.6},
 {'k':'choice','setup':'Snacks: 5 + 5 = 10.<br>The diary shows it!','q':'Write it down,<br>or just remember?','answer':'Write it down! 📒','explain':'Now Piggu knows<br>where coins go.','hold':5},
 {'k':'win','who':'piggu','text':'My diary solved<br>the mystery! 📒','prop':'📒'},
 {'k':'lesson','text':'Write down<br>what you spend! 📒','next':'The Team Jar! 🤝'}],
 story=["Piggu had 30 coins. Now there are only 10! \"Where did my coins go?\" asks Piggu.", "Sikka smiles: \"Let's look in your coin diary!\" Piggu wrote down every spend: a snack for 5, a comic for 10 and another snack for 5."],
 guess=["A snack for 5, a comic for 10 and a snack for 5. How much did Piggu spend?", "<strong>Answer: 20 coins!</strong> 5 + 10 + 5 = 20, and 30 − 20 = 10 left. The mystery is solved!", "The diary also shows that snacks cost 5 + 5 = 10 coins. Write it down, or just remember? <strong>Write it down!</strong> A coin diary shows where the coins go."],
 activity="Make a coin diary with a grown-up: fold paper into a little book. Play shop for a day and write every pretend spend. Add them up at bedtime!",
 yt="Piggu's Coin Diary 📒 Where Did the Coins Go? | Piggu & Sikka | MoneyViel Kids Ep 33",
 desc="A money story for kids about writing down what you spend: Piggu had 30 coins, and now only 10! 📒\nPause and guess: 5 + 10 + 5. How much did Piggu spend?\nBut then… the diary shows something surprising!\n\nLesson: Write down what you spend! 📒",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "tracking spending for kids", "money diary for kids", "addition story for kids", "kids cartoon money lesson"]),
dict(no=34, date='2026-12-21', title="The Team Jar", bg='sky', checks=[['20+20', 40], ['60/10', 6], ['6/2', 3]],
 next="Piggu Adds It Up! ✅", lesson_short="Saving together", tl="Saving Together",
 beats=[
 {'k':'hook','text':'One sled,<br>two friends? 🤝','prop':'🛷','cover':True},
 {'k':'say','who':'piggu','text':'A sled costs 40!<br>I have 20. 😮','prop':'🛷','mp':'think','dur':4.8},
 {'k':'say','who':'sikka','text':'I have 20 too!<br>A team jar? 🤝','ms':'wink','dur':4.8},
 {'k':'guess','q':'Piggu 20 +<br>Sikka 20.<br>Enough for 40?','ans':{'kind':'text','text':'20 + 20 = 40'},'answer':'Yes! 40 coins! 🛷'},
 {'k':'say','who':'piggu','text':'But then… who<br>rides first? 🤔','prop':'🛷','mp':'think'},
 {'k':'choice','setup':'60 minutes of snow.<br>Turns of 10 minutes.','q':'How many turns<br>for each friend?','answer':'3 turns each! 🛷','explain':'60 ÷ 10 = 6 turns.<br>Take turns: fair!','hold':5.2},
 {'k':'win','who':'sikka','text':'Saved together,<br>shared together! 🤝','prop':'🛷'},
 {'k':'lesson','text':'Save together,<br>share fairly! 🤝','next':'Piggu Adds It Up! ✅'}],
 story=["A snowy hill! Piggu wants a sled that costs 40 coins, but Piggu has only 20.", "Sikka has 20 coins too. \"Let's make a team jar and buy one sled together!\""],
 guess=["Piggu has 20 coins and Sikka has 20 coins. Is that enough for a 40-coin sled?", "<strong>Answer: Yes!</strong> 20 + 20 = 40.", "But then, how do they share the sled? They have 60 minutes of snow time and take turns of 10 minutes. How many turns each? <strong>3 turns each!</strong> 60 ÷ 10 = 6 turns, and 6 ÷ 2 = 3. Taking turns is fair."],
 activity="Make a team jar with a family member or friend for something you can share, like a board game. Draw it on paper and colour in a part each time you both add a pretend coin.",
 yt="The Team Jar 🤝 One Sled, Two Friends? | Piggu & Sikka | MoneyViel Kids Ep 34",
 desc="A money story for kids about saving together: a sled costs 40 coins, and Piggu has only 20. 🛷\nPause and guess: Piggu 20 + Sikka 20. Enough for 40?\nBut then… who rides first?\n\nLesson: Save together, share fairly! 🤝",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "saving together for kids", "sharing and taking turns", "addition story for kids", "kids cartoon money lesson"]),
dict(no=35, date='2026-12-22', title="Piggu Adds It Up", bg='dusk', checks=[['12+8', 20], ['20<=25', True], ['25-20', 5], ['20+10', 30], ['30>25', True]],
 next="The Strong Pencil! ✏️", lesson_short="Add it up before you pay", tl="Shopping Maths",
 beats=[
 {'k':'hook','text':'Enough coins…<br>or not? ✅','prop':'✅','cover':True},
 {'k':'say','who':'piggu','text':'I have 25 coins<br>for the shop! 😆','mp':'wow','dur':4.8},
 {'k':'show','text':'Book 12,<br>crayons 8','sub':'Add it up<br>before you pay!','prop':'📚','dur':4.6},
 {'k':'guess','q':'Book 12 + crayons 8.<br>Is 25 enough?','ans':{'kind':'text','text':'12 + 8 = 20'},'answer':'Yes! 5 left! ✅'},
 {'k':'say','who':'piggu','text':'But then… stickers<br>for 10 too! 😆','mp':'wow','dur':4.6},
 {'k':'choice','setup':'20 + 10 = 30.<br>Piggu has 25.','q':'Pay now, or<br>put one back?','answer':'Put one back! ✅','explain':'30 is more than 25.<br>Stickers can wait.','hold':5.2},
 {'k':'win','who':'piggu','text':'I added it up,<br>no surprise! ✅','prop':'📚'},
 {'k':'lesson','text':'Add it up<br>before you pay! ✅','next':'The Strong Pencil! ✏️'}],
 story=["Piggu goes to the shop with 25 coins to buy a book and crayons for the holidays.", "Sikka says, \"Add it up before you pay!\" The book costs 12 coins and the crayons cost 8 coins."],
 guess=["A book for 12 and crayons for 8. Is 25 coins enough?", "<strong>Answer: Yes!</strong> 12 + 8 = 20, and 25 − 20 = 5 coins left.", "But then Piggu wants stickers for 10 coins too. 20 + 10 = 30, which is more than 25. Pay now, or put one back? <strong>Put one back!</strong> The stickers can wait for another day."],
 activity="Play shop with a grown-up. Put price tags on 4 toys (like 3, 5, 6 and 8). With 15 paper coins, which ones can you buy? Add them up before you pay!",
 yt="Piggu Adds It Up ✅ Enough Coins or Not? | Piggu & Sikka | MoneyViel Kids Ep 35",
 desc="A money story for kids about adding up before you pay: Piggu has 25 coins for a book and crayons. ✅\nPause and guess: book 12 + crayons 8. Is 25 enough?\nBut then… Piggu wants stickers too!\n\nLesson: Add it up before you pay! ✅",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "adding up money for kids", "shopping story for kids", "addition story for kids", "kids cartoon money lesson"]),
dict(no=36, date='2026-12-23', title="The Strong Pencil", bg='mint', checks=[['3*5', 15], ['15-10', 5], ['10<15', True]],
 next="A festive winter special! ✨", lesson_short="Cheap can cost more", tl="Smart Buying",
 beats=[
 {'k':'hook','text':'Cheap… or<br>strong? ✏️','prop':'✏️','cover':True},
 {'k':'say','who':'piggu','text':'Oh no! My cheap<br>pencil broke! 😮','prop':'✏️','mp':'think'},
 {'k':'show','text':'Cheap pencil: 5','sub':'It breaks<br>every week!','prop':'✏️','dur':4.6},
 {'k':'guess','q':'3 cheap pencils,<br>5 coins each.<br>How much?','ans':{'kind':'stacks','n':3,'step':5,'label':'Pencil'},'answer':'15 coins! 😮','ansSize':104},
 {'k':'say','who':'sikka','text':'But then… a strong<br>pencil costs 10! 💡','prop':'✏️','ms':'wink','dur':4.6},
 {'k':'choice','setup':'1 strong pencil: 10.<br>It lasts all 3 weeks.','q':'Strong pencil,<br>or cheap again?','answer':'The strong one! ✏️','explain':'15 − 10 = 5 coins<br>saved!','hold':5},
 {'k':'win','who':'piggu','text':'One good pencil,<br>5 coins saved! ✏️','prop':'✏️'},
 {'k':'lesson','text':'Cheap can<br>cost more! ✏️','next':'A festive winter special! ✨'}],
 story=["Oh no! Piggu's pencil broke again! It was a cheap pencil for 5 coins, and it breaks every week.", "Sikka shows Piggu a strong pencil. It costs 10 coins and lasts all 3 weeks, and longer."],
 guess=["Piggu buys 3 cheap pencils, one each week, for 5 coins each. How much is that?", "<strong>Answer: 15 coins!</strong> 5 + 5 + 5 = 15.", "The strong pencil costs 10 coins and lasts all 3 weeks. Strong pencil, or cheap again? <strong>The strong one!</strong> 15 − 10 = 5 coins saved, and no more broken pencils."],
 activity="Look around your home with a grown-up. Find one thing that has lasted a long time, like a lunchbox or shoes. Talk about why it lasted. Draw it!",
 yt="The Strong Pencil ✏️ Cheap or Strong? | Piggu & Sikka | MoneyViel Kids Ep 36",
 desc="A money story for kids about why cheap can cost more: Piggu's 5-coin pencil breaks every week! ✏️\nPause and guess: 3 cheap pencils, 5 coins each. How much?\nBut then… a strong pencil costs 10!\n\nLesson: Cheap can cost more! ✏️",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "smart buying for kids", "cheap vs good quality", "multiplication story for kids", "kids cartoon money lesson"]),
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
        js = f"// Ep {e['no']}: {e['title']} (generated from episodes_src4.py; maths checks listed in 'checks')\nKIT({json.dumps(spec, ensure_ascii=False, indent=0)});\n"
        open(os.path.join(here, 'episodes', 'ep%03d.js' % e['no']), 'w').write(js)
        print(e['no'], e['date'], e['title'], f'{total:.2f}s')
    # continuity: each episode's "next" must be the next episode's title
    for a, b in zip(EPS, EPS[1:]):
        assert a['next'].startswith(b['title']), (a['no'], a['next'], b['title'])
    print('ok', [e['no'] for e in EPS])
