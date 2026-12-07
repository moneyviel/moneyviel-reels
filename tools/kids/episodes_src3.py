# Episodes 23-29 for MoneyViel Kids (batch 10-16 Dec 2026). Same format as episodes_src2.py.
# Run: python3 episodes_src3.py  -> writes episodes/ep023.js .. ep029.js
# Fails if any maths check is wrong, or if any text is on screen for less than (words / 2.5) + 1.5 s (RUNBOOK 0m C),
# or if an answer is held for less than 4 s (guess) / 3.5 s (twist), or if an episode is outside 45-58 s.
import json, os, re
HASHTAGS = '#MoneyVielKids #KidsStory #MathsForKids'  # RUNBOOK 0u: at most 3 hashtags
NOTEBOOK = {'svg': '<rect x="24" y="12" width="54" height="76" rx="6" fill="#5bc0ff" stroke="#2f80ed" stroke-width="3"/><rect x="24" y="12" width="12" height="76" rx="4" fill="#2f80ed"/><path d="M44 32 H70 M44 44 H70 M44 56 H64" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'}
COIN = {'svg': '<circle cx="50" cy="50" r="36" fill="#e39b00"/><circle cx="50" cy="47" r="36" fill="#ffc533"/><circle cx="50" cy="47" r="27" fill="none" stroke="#e39b00" stroke-width="4"/><path d="M50 30 L55 42 L68 43 L58 51 L61 64 L50 57 L39 64 L42 51 L32 43 L45 42 Z" fill="#fff3c4"/>'}  # plain play coin (not a real currency)
EPS = [
dict(no=23, date='2026-12-10', title="The Library Treasure", bg='sun', checks=[['3*10', 30], ['30>10', True], ['3*2', 6], ['6<=7', True], ['7-6', 1]],
 next="Piggu Checks the Change! 🔍", lesson_short="Free fun", tl="Free Fun",
 beats=[
 {'k':'hook','text':'A treasure for<br>0 coins? 📚','prop':'📚','cover':True},
 {'k':'say','who':'piggu','text':'I want 3<br>new books! 📚','prop':'📚','mp':'wow'},
 {'k':'guess','q':'3 new books.<br>10 coins each.<br>How many coins?','ans':{'kind':'stacks','n':3,'step':10,'label':'Book'},'answer':'30 coins! 😮'},
 {'k':'say','who':'piggu','text':'But then… I only<br>have 10! 😮','mp':'think'},
 {'k':'say','who':'sikka','text':'I know a FREE<br>treasure! 💡','ms':'wink'},
 {'k':'show','text':'The library! 📚','sub':'Borrow books<br>for 0 coins!','prop':'📚','dur':4.2},
 {'k':'choice','setup':'Return in 7 days.<br>Piggu reads 1 book<br>every 2 days.','q':'Done in time?','answer':'Yes! 6 days! 📚','explain':'3 × 2 = 6 days.<br>1 day to spare!','hold':5.2},
 {'k':'win','who':'piggu','text':'3 books, 0 coins.<br>What a treasure! 📚','prop':'📚'},
 {'k':'lesson','text':'Some of the best<br>fun is free! 📚','next':'Piggu Checks the Change! 🔍'}],
 story=["Piggu is bored. \"I want 3 new books!\" says Piggu. Each new book costs 10 coins.", "But Piggu only has 10 coins. Sikka smiles: \"I know a treasure that is free!\" Off they go to the library, where you can borrow books and take them home."],
 guess=["Each new book costs 10 coins. How many coins for 3 new books?", "<strong>Answer: 30 coins!</strong> 10 + 10 + 10 = 30. Piggu only has 10, so buying them all is not possible today.", "At the library, Piggu borrows 3 books for 0 coins. The books go back in 7 days, and Piggu reads 1 book every 2 days. Will Piggu finish in time? <strong>Yes!</strong> 3 × 2 = 6 days, with 1 day to spare. Bringing books back on time is how we take care of the library."],
 activity="Make a \"Free Fun\" list with a grown-up. Draw 5 fun things that cost 0 coins, like the library, the park, drawing or a dance party at home. Tick one off this week!",
 yt="The Library Treasure 📚 Can Fun Cost 0 Coins? | Piggu & Sikka | MoneyViel Kids Ep 23",
 desc="A money story for kids about free fun: Piggu wants 3 new books but only has 10 coins. 📚\nPause and guess: 3 books at 10 coins each. How many coins?\nBut then… Sikka knows a treasure that costs 0 coins!\n\nLesson: Some of the best fun is free! 📚",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "free fun for kids", "library story for kids", "maths story for kids", "kids cartoon money lesson"]),
dict(no=24, date='2026-12-11', title="Piggu Checks the Change", bg='mint', checks=[['20-15', 5], ['10-5', 5], ['15+5', 20]],
 next="The Winter Jars! ❄️", lesson_short="Check your change", tl="Counting Change",
 beats=[
 {'k':'hook','text':'Is the change<br>right? 🔍','prop':COIN,'cover':True},
 {'k':'say','who':'piggu','text':'I need a notebook<br>for school! 📒','prop':NOTEBOOK,'mp':'wow'},
 {'k':'show','text':'Notebook:<br>15 coins','sub':'Piggu pays<br>with 20 coins','prop':NOTEBOOK,'dur':4.2},
 {'k':'guess','q':'Piggu pays 20.<br>The notebook is 15.<br>How much change?','ans':{'kind':'text','text':'20 − 15 = 5'},'answer':'5 coins change! ⭐'},
 {'k':'say','who':'sikka','text':'Always count<br>your change! 🔍','ms':'think'},
 {'k':'say','who':'piggu','text':'But then… the shop<br>gave me 10! 😮','prop':COIN,'mp':'wow','dur':4.6},
 {'k':'choice','setup':'Piggu got 10 coins.<br>The right change is 5.','q':'Keep the extra<br>or give it back?','answer':'Give it back! 💛','explain':'10 − 5 = 5 extra.<br>Honest is best!','hold':4.8},
 {'k':'win','who':'piggu','text':'I counted, and<br>I was honest! 💛','prop':NOTEBOOK},
 {'k':'lesson','text':'Count your change,<br>be honest! 💛','next':'The Winter Jars! ❄️'}],
 story=["Piggu needs a notebook for school. It costs 15 coins, and Piggu pays with 20 coins.", "Sikka says, \"Always count your change!\""],
 guess=["Piggu pays 20 coins for a notebook that costs 15 coins. How much change should Piggu get?", "<strong>Answer: 5 coins!</strong> 20 − 15 = 5. Check: 15 + 5 = 20.", "But the shop gave Piggu 10 coins by mistake! Keep the extra or give it back? <strong>Give it back!</strong> 10 − 5 = 5 extra coins. Piggu counts, tells the shopkeeper kindly and gives the 5 coins back. Honest is best."],
 activity="Play shop at home with a grown-up. Make price tags (like 7 or 12 coins) and pay with 20 paper coins. Count your change out loud. Did the shopkeeper get it right?",
 yt="Piggu Checks the Change 🔍 Is the Change Right? | Piggu & Sikka | MoneyViel Kids Ep 24",
 desc="A money story for kids about counting your change: Piggu buys a notebook for 15 coins and pays with 20. 🔍\nPause and guess: how much change should Piggu get?\nBut then… the shop gives Piggu too many coins!\n\nLesson: Count your change, be honest! 💛",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "counting change for kids", "honesty story for kids", "subtraction story for kids", "kids cartoon money lesson"]),
dict(no=25, date='2026-12-12', title="The Winter Jars", bg='sky', checks=[['45/3', 15], ['15*3', 45], ['15+15+15', 45]],
 next="Two Wishes, 20 Coins! 🤔", lesson_short="Save, spend, share", tl="Save, Spend and Share",
 beats=[
 {'k':'hook','text':'Three jars<br>in the snow? ❄️','prop':'❄️','cover':True},
 {'k':'say','who':'sikka','text':'Our snow-day jobs<br>earned 45 coins! ❄️','prop':'❄️','ms':'wow'},
 {'k':'say','who':'piggu','text':'Can I spend it ALL<br>on cocoa? ☕','prop':'☕','mp':'wow','dur':4.6},
 {'k':'say','who':'sikka','text':"Let's use 3 jars:<br>save, spend, share! 🫙",'ms':'wink','dur':5},
 {'k':'guess','q':'45 coins in<br>3 equal jars.<br>How many in each?','ans':{'kind':'stacks','n':3,'step':15,'label':'Jar'},'answer':'15 in each jar! ⭐','ansSize':104},
 {'k':'say','who':'piggu','text':'But then… why a<br>SHARE jar? 🤔','mp':'think','dur':4.6},
 {'k':'choice','setup':'Share jar: 15 coins.<br>The winter giving box<br>needs warm socks. 🧦','q':'Cocoa for Piggu,<br>or socks to give?','answer':'Socks to give! 🧦','explain':'Cocoa comes from<br>the spend jar! ☕','hold':4.5},
 {'k':'win','who':'piggu','text':'Socks for others,<br>cocoa for me! ☕','prop':'🧦'},
 {'k':'lesson','text':'Save, spend<br>and share! ❄️','next':'Two Wishes, 20 Coins! 🤔'}],
 story=["It's a snowy day! Piggu and Sikka did snow-day jobs at home and earned 45 coins.", "\"Can I spend it all on hot cocoa?\" asks Piggu. Sikka has a better idea: \"Let's use 3 jars: save, spend and share!\""],
 guess=["Piggu and Sikka put 45 coins into 3 equal jars. How many coins go in each jar?", "<strong>Answer: 15 coins in each jar!</strong> 15 + 15 + 15 = 45.", "Then Piggu asks what the share jar is for. The winter giving box needs warm socks. Cocoa for Piggu, or socks to give? <strong>Socks to give!</strong> The share jar helps others, and the cocoa can come from the spend jar."],
 activity="Make 3 paper jars and label them SAVE, SPEND and SHARE. Share 12 paper coins equally into the jars. How many in each? (4!)",
 yt="The Winter Jars ❄️ Where Should the Coins Go? | Piggu & Sikka | MoneyViel Kids Ep 25",
 desc="A money story for kids about saving, spending and sharing: Piggu and Sikka earn 45 coins on a snowy day. ❄️\nPause and guess: 45 coins in 3 equal jars. How many in each jar?\nBut then… what is the share jar for?\n\nLesson: Save, spend and share! ❄️",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "save spend share jars", "sharing story for kids", "division story for kids", "kids cartoon money lesson"]),
dict(no=26, date='2026-12-13', title="Two Wishes, 20 Coins", bg='dusk', checks=[['20+20', 40], ['40>20', True], ['20-20', 0]],
 next="Sikka's Coin Puzzle! 🧩", lesson_short="Making choices", tl="Making Choices",
 beats=[
 {'k':'hook','text':'Two wishes,<br>one choice? 🤔','prop':'🪀','cover':True},
 {'k':'say','who':'piggu','text':'20 coins! I want<br>it ALL! 😆','mp':'wow'},
 {'k':'show','text':'Yo-yo: 20 coins','sub':'Puzzle: 20 coins','prop':'🧩'},
 {'k':'guess','q':'Yo-yo 20.<br>Puzzle 20.<br>How much for both?','ans':{'kind':'text','text':'20 + 20 = 40'},'answer':'40 coins! 😮'},
 {'k':'say','who':'sikka','text':'But then… you only<br>have 20 coins! 🤔','ms':'think','dur':4.6},
 {'k':'say','who':'sikka','text':"Pick the one you'll<br>use the most! 💡",'ms':'wink','dur':4.6},
 {'k':'choice','setup':'Piggu already has<br>a yo-yo at home! 🪀','q':'Yo-yo or<br>puzzle?','answer':'The puzzle! 🧩','explain':'New to play with,<br>not two yo-yos!','hold':4.8},
 {'k':'win','who':'piggu','text':'I chose what<br>I love most! 🧩','prop':'🧩'},
 {'k':'lesson','text':"Can't have it all?<br>Pick what matters! 💡",'next':"Sikka's Coin Puzzle! 🧩"}],
 story=["Piggu has 20 coins. \"I want it all!\" says Piggu. A yo-yo costs 20 coins and a puzzle costs 20 coins.", "Sikka says, \"Pick the one you'll use the most!\""],
 guess=["A yo-yo costs 20 coins and a puzzle costs 20 coins. How much for both?", "<strong>Answer: 40 coins!</strong> 20 + 20 = 40. But Piggu only has 20 coins, so Piggu can buy just one.", "Then Piggu remembers: there is already a yo-yo at home! Yo-yo or puzzle? <strong>The puzzle!</strong> Something new to play with, instead of two yo-yos."],
 activity="Draw 2 things you would love to have. Pretend you have enough coins for only ONE. Which one would you use the most? Tell a grown-up why.",
 yt="Two Wishes, 20 Coins 🤔 Yo-Yo or Puzzle? | Piggu & Sikka | MoneyViel Kids Ep 26",
 desc="A money story for kids about making choices: Piggu has 20 coins and wants a yo-yo AND a puzzle. 🤔\nPause and guess: yo-yo 20, puzzle 20. How much for both?\nBut then… Piggu only has 20 coins!\n\nLesson: Can't have it all? Pick what matters! 💡",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "making choices for kids", "needs and wants for kids", "addition story for kids", "kids cartoon money lesson"]),
dict(no=27, date='2026-12-14', title="Sikka's Coin Puzzle", bg='sun', checks=[['10+10+5', 25], ['5*5', 25], ['5+5+5+5+5', 25]],
 next="The Wait-and-See List! 📝", lesson_short="Making amounts", tl="Coin Counting",
 beats=[
 {'k':'hook','text':'How do you<br>make 25? 🧩','prop':'🚂','cover':True},
 {'k':'say','who':'piggu','text':'This toy train<br>costs 25 coins! 🚂','prop':'🚂','mp':'wow'},
 {'k':'show','text':'Big coin = 10','sub':'Small coin = 5','prop':COIN},
 {'k':'say','who':'sikka','text':"Let's make 25<br>two ways! 🧩",'ms':'wink'},
 {'k':'guess','q':'2 big coins and<br>1 small coin.<br>How much?','ans':{'kind':'text','text':'10 + 10 + 5 = 25'},'answer':'25! The train! 🚂'},
 {'k':'say','who':'piggu','text':'But then… I have<br>NO big coins! 😮','mp':'think','dur':4.6},
 {'k':'choice','setup':'Piggu has only<br>small coins (5 each).','q':'How many<br>make 25?','answer':'5 small coins! ⭐','explain':'5 + 5 + 5 + 5 + 5 = 25.<br>Same amount!','hold':5.2},
 {'k':'win','who':'sikka','text':'Different coins,<br>same 25! 🚂','prop':'🚂'},
 {'k':'lesson','text':'Different coins,<br>same amount! ⭐','next':'The Wait-and-See List! 📝'}],
 story=["Piggu wants a toy train. It costs 25 coins.", "Sikka explains the coins: a big coin is worth 10, and a small coin is worth 5. \"Let's make 25 two ways!\""],
 guess=["Piggu has 2 big coins (10 each) and 1 small coin (5). How much is that?", "<strong>Answer: 25!</strong> 10 + 10 + 5 = 25. Just right for the train.", "But what if Piggu has NO big coins, only small coins worth 5 each? How many make 25? <strong>5 small coins!</strong> 5 + 5 + 5 + 5 + 5 = 25. Different coins can make the same amount."],
 activity="Cut out paper coins: some marked 10 and some marked 5. How many different ways can you make 20? (Try 10 + 10, then 10 + 5 + 5, then 5 + 5 + 5 + 5.)",
 yt="Sikka's Coin Puzzle 🧩 How Do You Make 25? | Piggu & Sikka | MoneyViel Kids Ep 27",
 desc="A coin counting story for kids: Piggu wants a toy train that costs 25 coins. 🚂\nPause and guess: 2 big coins (10 each) and 1 small coin (5). How much?\nBut then… Piggu has no big coins!\n\nLesson: Different coins, same amount! ⭐",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "coin counting for kids", "counting by 5s", "maths story for kids", "kids cartoon money lesson"]),
dict(no=28, date='2026-12-15', title="The Wait-and-See List", bg='mint', checks=[['15+25+10', 50], ['50>30', True], ['30>=25', True], ['30-25', 5]],
 next="The Hole in the Pocket! 👖", lesson_short="Wait before you buy", tl="Patience",
 beats=[
 {'k':'hook','text':'Want it ALL…<br>right now? 📝','prop':'📝','cover':True},
 {'k':'say','who':'piggu','text':'I want a car, a kite<br>AND stickers! 😆','mp':'wow','dur':5},
 {'k':'show','text':'Car 15, kite 25,<br>stickers 10','sub':'Piggu has<br>30 coins','prop':'🪁','dur':5},
 {'k':'guess','q':'Car 15 + kite 25<br>+ stickers 10.<br>How much for all?','ans':{'kind':'text','text':'15 + 25 + 10 = 50'},'answer':'50 coins! 😮'},
 {'k':'say','who':'sikka','text':"Over 30! Let's write<br>a list and wait. 📝",'ms':'think','dur':5.5},
 {'k':'say','who':'piggu','text':'But then… a whole<br>week of waiting? 😮','mp':'think','dur':4.6},
 {'k':'choice','setup':'One week later, Piggu<br>still wants only the kite.','q':'Can Piggu buy it<br>with 30 coins?','answer':'Yes! 5 coins left! 🪁','explain':'30 − 25 = 5.<br>Waiting helped!','good':True},
 {'k':'win','who':'piggu','text':'I waited and<br>got my kite! 🪁','prop':'🪁'},
 {'k':'lesson','text':'Write it down,<br>wait, then choose! 📝','next':'The Hole in the Pocket! 👖'}],
 story=["Piggu wants a toy car, a kite AND stickers! The car costs 15 coins, the kite costs 25 coins and the stickers cost 10 coins. Piggu has 30 coins.", "Sikka says, \"That's more than 30! Let's write a wait-and-see list and wait one week.\""],
 guess=["Car 15 + kite 25 + stickers 10. How much for all three?", "<strong>Answer: 50 coins!</strong> 15 + 25 + 10 = 50. That is more than Piggu's 30 coins.", "One week later, Piggu still wants only the kite. Can Piggu buy it with 30 coins? <strong>Yes!</strong> 30 − 25 = 5, so 5 coins are left. Waiting helped Piggu find what really mattered."],
 activity="Make your own wait-and-see list. Write or draw 3 things you want. Wait one week, then look again with a grown-up. Do you still want all of them?",
 yt="The Wait-and-See List 📝 Wait or Buy It All? | Piggu & Sikka | MoneyViel Kids Ep 28",
 desc="A money story for kids about waiting before you buy: Piggu wants a car, a kite AND stickers, but has 30 coins. 📝\nPause and guess: car 15 + kite 25 + stickers 10. How much for all?\nBut then… Sikka says wait a whole week!\n\nLesson: Write it down, wait, then choose! 📝",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "patience story for kids", "wait before you buy", "addition story for kids", "kids cartoon money lesson"]),
dict(no=29, date='2026-12-16', title="The Hole in the Pocket", bg='sky', checks=[['5*3', 15], ['40-5-5-5', 25], ['40-15', 25]],
 next="The Gift Budget! 🎁", lesson_short="Keep coins safe", tl="Keeping Coins Safe",
 beats=[
 {'k':'hook','text':'Where are the<br>coins going? 😮','prop':'👖','cover':True},
 {'k':'say','who':'piggu','text':'My 40 coins live<br>in my pocket! 👖','prop':'👖','mp':'wow','dur':4.6},
 {'k':'show','text':'Every day,<br>5 coins go missing!','sub':'Day 1, day 2,<br>day 3…','prop':'👖','dur':5},
 {'k':'guess','q':'40 coins. 5 lost<br>a day for 3 days.<br>How many left?','ans':{'kind':'text','text':'40 − 5 − 5 − 5 = 25'},'answer':'25 coins left! 😮'},
 {'k':'say','who':'piggu','text':'But then… where<br>do they go? 😟','mp':'think'},
 {'k':'say','who':'sikka','text':'Look! A HOLE<br>in your pocket! 🔍','prop':'👖','ms':'wow'},
 {'k':'choice','setup':'Where should Piggu<br>keep the coins?','q':'In a pocket, or<br>safe at home?','answer':'Safe at home! 🏠','explain':'A jar at home,<br>with a grown-up!','hold':4.8},
 {'k':'win','who':'piggu','text':'My coins are<br>safe now! 🏠','prop':'🏠'},
 {'k':'lesson','text':'Keep your coins<br>in a safe place! 🏠','next':'The Gift Budget! 🎁'}],
 story=["Piggu keeps 40 coins in a pocket. But every day, 5 coins go missing!", "Day 1, day 2, day 3… Piggu is puzzled. Where are the coins going?"],
 guess=["Piggu has 40 coins. 5 go missing each day for 3 days. How many are left?", "<strong>Answer: 25 coins!</strong> 5 + 5 + 5 = 15 missing, and 40 − 15 = 25.", "Then Sikka finds it: a hole in Piggu's pocket! Where should Piggu keep the coins? <strong>Safe at home</strong>, in a jar, with a grown-up's help."],
 activity="Make a safe coin home! Decorate a jar or box with a grown-up and give it a name. Put your pretend coins inside and keep it in one safe spot.",
 yt="The Hole in the Pocket 👖 Where Are the Coins Going? | Piggu & Sikka | MoneyViel Kids Ep 29",
 desc="A money story for kids about keeping coins safe: every day, 5 of Piggu's coins go missing! 👖\nPause and guess: 40 coins, 5 go missing each day for 3 days. How many are left?\nBut then… where are the coins going?\n\nLesson: Keep your coins in a safe place! 🏠",
 tags=["piggu and sikka", "moneyviel kids", "money story for kids", "keep money safe for kids", "subtraction story for kids", "mystery story for kids", "kids cartoon money lesson"]),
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
        js = f"// Ep {e['no']}: {e['title']} (generated from episodes_src3.py; maths checks listed in 'checks')\nKIT({json.dumps(spec, ensure_ascii=False, indent=0)});\n"
        open(os.path.join(here, 'episodes', 'ep%03d.js' % e['no']), 'w').write(js)
        print(e['no'], e['date'], e['title'], f'{total:.2f}s')
    # continuity: each episode's "next" must be the next episode's title
    for a, b in zip(EPS, EPS[1:]):
        assert a['next'].split('!')[0] == b['title'], (a['no'], a['next'], b['title'])
    print('ok', [e['no'] for e in EPS])
