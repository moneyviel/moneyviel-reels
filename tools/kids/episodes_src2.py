# Episodes 16-22 for MoneyViel Kids (batch 3-9 Dec 2026). Same format as episodes_src.py.
# Run: python3 episodes_src2.py  -> writes episodes/ep016.js .. ep022.js (fails if any maths check is wrong)
import json, os
CAKE = {'svg': '<rect x="18" y="48" width="64" height="34" rx="6" fill="#ffb3d1" stroke="#e0408f" stroke-width="3"/><rect x="18" y="44" width="64" height="12" rx="6" fill="#fff"/><rect x="47" y="26" width="6" height="18" fill="#5bc0ff"/><ellipse cx="50" cy="22" rx="5" ry="7" fill="#ffc533"/>'}
BOOKMARK = {'svg': '<path d="M34 10 H66 V88 L50 74 L34 88 Z" fill="#5bc0ff" stroke="#2f80ed" stroke-width="3"/><circle cx="50" cy="36" r="9" fill="#ffc533"/>'}
BASKET = {'svg': '<path d="M14 44 H86 L76 86 H24 Z" fill="#f2b06b" stroke="#b86b2a" stroke-width="3"/><path d="M30 44 Q50 6 70 44" fill="none" stroke="#b86b2a" stroke-width="5"/><path d="M22 58 H78 M26 72 H74" stroke="#b86b2a" stroke-width="2.5"/>'}
PENCIL = {'svg': '<g transform="rotate(-35 50 50)"><rect x="20" y="42" width="54" height="16" fill="#ffc533" stroke="#c99a2e" stroke-width="2"/><path d="M74 42 L90 50 L74 58 Z" fill="#f6d7a7"/><path d="M85 47.5 L90 50 L85 52.5Z" fill="#3b1f8f"/><rect x="12" y="42" width="8" height="16" fill="#ff5c8a"/></g>'}
EPS = [
dict(no=16, date='2026-12-03', title="Piggu Plans a Party", bg='sun', checks=[['20+30', 50], ['60-50', 10], ['10<=10', True], ['30>10', True]],
 next="The School Fair Stall! 🎪", lesson_short="Party budget",
 beats=[
 {'k':'hook','text':'Party on<br>60 coins? 🎉','prop':'🎉','cover':True},
 {'k':'say','who':'piggu','text':"It's my birthday!<br>I want a BIG party! 🎈",'prop':'🎈','mp':'wow'},
 {'k':'say','who':'sikka','text':"Let's make a<br>party plan first! 📝",'ms':'wink'},
 {'k':'show','text':'Piggu has<br>60 coins 🎉','sub':'Balloons: 20<br>Snacks: 30','prop':'🎈'},
 {'k':'guess','q':'60 coins.<br>Balloons 20 + snacks 30.<br>How many left?','ans':{'kind':'text','text':'60 − 20 − 30 = 10'},'answer':'10 coins left! 🎉'},
 {'k':'say','who':'piggu','text':'But then…<br>what about the CAKE?! 😮','prop':CAKE,'mp':'wow'},
 {'k':'choice','setup':'Big cake: 30 coins<br>Small cake: 10 coins','q':'Which one fits<br>the plan?','answer':'The small cake! 🍰','explain':'10 left = 10 for cake.<br>The plan works!'},
 {'k':'win','who':'piggu','text':'Best party ever,<br>and on budget! 🎉','prop':CAKE},
 {'k':'lesson','text':'Plan first,<br>then party! 🎉','next':'The School Fair Stall! 🎪'}],
 story=["It's Piggu's birthday! \"I want a BIG party!\" says Piggu.", "Sikka smiles. \"Let's make a party plan first.\" Piggu has 60 coins. Balloons cost 20 coins and snacks cost 30 coins."],
 guess=["Piggu has 60 coins. Balloons cost 20 and snacks cost 30. How many coins are left?", "<strong>Answer: 10 coins!</strong> 20 + 30 = 50, and 60 − 50 = 10.", "But then Piggu remembers the cake! A big cake costs 30 coins. A small cake costs 10 coins. Which one fits the plan? <strong>The small cake!</strong> It uses the last 10 coins, so the plan still works."],
 activity="Plan a pretend party on paper. You have 20 coins. Draw 3 things you want and give each a price. Do they fit in 20 coins?",
 yt="Piggu Plans a Party 🎉 Party Budget Story for Kids | MoneyViel Kids Ep 16",
 desc="It's Piggu's birthday! 🎉 Can Piggu have a great party with just 60 coins?\nPause and guess: balloons cost 20, snacks cost 30. How many coins are left?\nBut then… what about the cake?\n\nLesson: Plan first, then party! 🎉"),
dict(no=17, date='2026-12-04', title="The School Fair Stall", bg='mint', checks=[['8*5', 40], ['40-10', 30]],
 next="The Picnic Basket! 🧺", lesson_short="Earning by making",
 beats=[
 {'k':'hook','text':'Can Piggu<br>sell them all? 🎪','prop':BOOKMARK,'cover':True},
 {'k':'say','who':'sikka','text':'The school fair<br>is tomorrow! 🎪','ms':'wow'},
 {'k':'say','who':'piggu','text':"I'll make bookmarks<br>and sell them! 🔖",'prop':BOOKMARK,'mp':'wow'},
 {'k':'show','text':'Each bookmark<br>sells for 5 coins','sub':'Piggu makes 8<br>with paper and crayons','prop':BOOKMARK},
 {'k':'guess','q':'Piggu sells 8 bookmarks.<br>5 coins each.<br>How many coins?','ans':{'kind':'stacks','n':8,'step':5,'label':'Mark'},'answer':'40 coins! 🎉'},
 {'k':'say','who':'sikka','text':'But wait… the paper<br>cost 10 coins! 🤔','ms':'think'},
 {'k':'choice','setup':'Piggu got 40 coins.<br>Paper cost 10 coins.','q':'What did Piggu<br>really earn?','answer':'30 coins! 💪','explain':'40 − 10 = 30.<br>Count what you spend too!'},
 {'k':'win','who':'piggu','text':'I made things<br>and earned coins! 🔖','prop':BOOKMARK},
 {'k':'lesson','text':'Make, sell,<br>then count! 💪','next':'The Picnic Basket! 🧺'}],
 story=["The school fair is tomorrow! Piggu has an idea: \"I'll make bookmarks and sell them!\"", "Piggu makes 8 bookmarks with paper and crayons. Each one sells for 5 coins."],
 guess=["Piggu sells all 8 bookmarks for 5 coins each. How many coins does Piggu get?", "<strong>Answer: 40 coins!</strong> Count by 5s: 5, 10, 15, 20, 25, 30, 35, 40.", "But the paper cost 10 coins. So what did Piggu really earn? <strong>30 coins!</strong> 40 − 10 = 30. Always count what you spend too."],
 activity="Make a bookmark from paper and crayons. Pretend with a grown-up: if you sold it for 5 coins and the paper cost 2 coins, what would you earn? (5 − 2 = 3)",
 yt="The School Fair Stall 🎪 How to Earn Coins Story for Kids | MoneyViel Kids Ep 17",
 desc="The school fair is tomorrow! 🎪 Piggu makes bookmarks to sell.\nPause and guess: 8 bookmarks at 5 coins each. How many coins?\nBut wait… the paper cost something too!\n\nLesson: Make, sell, then count! 💪"),
dict(no=18, date='2026-12-05', title="The Picnic Basket", bg='sky', checks=[['10+5+10', 25], ['30-25', 5], ['20>5', True]],
 next="Sweets to Share! 🍬", lesson_short="Needs first",
 beats=[
 {'k':'hook','text':'What goes in<br>the basket? 🧺','prop':BASKET,'cover':True,'dur':3.5},
 {'k':'say','who':'sikka','text':"Picnic day!<br>We have 30 coins. 🧺",'prop':BASKET,'ms':'wow'},
 {'k':'say','who':'piggu','text':'I want a kite<br>AND sweets! 😆','mp':'wow','dur':4},
 {'k':'sort','q':'Picnic: need or want?','items':[['🍞','Bread','NEED'],['🪁','Kite','WANT'],['💧','Water','NEED'],['🍬','Sweets','WANT']],'think':5},
 {'k':'guess','q':'Bread 10, water 5,<br>fruit 10. From 30 coins,<br>how many left?','ans':{'kind':'text','text':'10 + 5 + 10 = 25<br>30 − 25 = 5'},'answer':'5 coins left! 🍎'},
 {'k':'choice','setup':'But then… a kite<br>for 20 coins! 🪁','q':'Can Piggu<br>buy it today?','answer':'No, not today! 🙂','explain':'Only 5 coins left.<br>Save up for it!','good':False},
 {'k':'win','who':'sikka','text':'Needs in the basket,<br>kite on the list! 🧺','prop':BASKET},
 {'k':'lesson','text':'Needs first,<br>wants later! 🧺','next':'Sweets to Share! 🍬'}],
 story=["It's picnic day! Piggu and Sikka have 30 coins to fill the basket.", "Piggu wants a kite AND sweets! Sikka says, \"Let's sort: what do we NEED for a picnic, and what do we WANT?\" Bread and water are needs. A kite and sweets are wants."],
 guess=["Bread costs 10 coins, water costs 5 coins and fruit costs 10 coins. From 30 coins, how many are left?", "<strong>Answer: 5 coins!</strong> 10 + 5 + 10 = 25, and 30 − 25 = 5.", "Then Piggu sees a kite for 20 coins. Can Piggu buy it today? <strong>Not today.</strong> Only 5 coins are left. Piggu puts the kite on a saving list instead."],
 activity="Pack a pretend picnic basket. Draw 4 things. Circle the NEEDS in green and the WANTS in pink.",
 yt="The Picnic Basket 🧺 Needs vs Wants Game for Kids | MoneyViel Kids Ep 18",
 desc="Picnic day! 🧺 Piggu and Sikka have 30 coins to fill the basket.\nPause and play: bread, kite, water, sweets… need or want?\nThen guess: how many coins are left?\n\nLesson: Needs first, wants later! 🧺"),
dict(no=19, date='2026-12-06', title="Sweets to Share", bg='dusk', checks=[['12/4', 3], ['3*4', 12]],
 next="The Two Shops! 🏷️", lesson_short="Sharing",
 beats=[
 {'k':'hook','text':'Keep them all…<br>or share? 🍬','prop':'🍬','cover':True},
 {'k':'say','who':'piggu','text':'Grandma gave me<br>12 sweets! 🍬','prop':'🍬','mp':'wow'},
 {'k':'say','who':'sikka','text':'Three friends are<br>coming to play! 🎈','ms':'wink'},
 {'k':'say','who':'piggu','text':'Should I keep them<br>all for me? 🤔','mp':'think'},
 {'k':'guess','q':'12 sweets for Piggu<br>and 3 friends.<br>How many each?','ans':{'kind':'text','text':'3 + 3 + 3 + 3 = 12'},'answer':'3 sweets each! 🍬'},
 {'k':'choice','setup':'But then… the friends<br>arrive with no sweets.','q':'Share or<br>keep?','answer':'Share! 💝','explain':'Everyone gets 3.<br>Everyone smiles!'},
 {'k':'win','who':'piggu','text':'Sharing made<br>everyone happy! 💝','prop':'🍬'},
 {'k':'lesson','text':'Sharing feels<br>good! 💝','next':'The Two Shops! 🏷️'}],
 story=["Grandma gives Piggu 12 sweets! \"Yummy!\" says Piggu.", "Then Sikka says three friends are coming to play. Piggu thinks, \"Should I keep them all for me?\""],
 guess=["Piggu shares 12 sweets equally with 3 friends. With Piggu, that makes 4 in all. How many sweets does each one get?", "<strong>Answer: 3 sweets each!</strong> 3 + 3 + 3 + 3 = 12.", "The friends have no sweets of their own. Should Piggu share or keep them? <strong>Share!</strong> Everyone gets 3, and everyone smiles."],
 activity="Take 12 paper squares or toy blocks. Share them equally among 4 cups. How many in each cup? Now try 3 cups!",
 yt="Sweets to Share 🍬 Sharing Story and Maths for Kids | MoneyViel Kids Ep 19",
 desc="Grandma gave Piggu 12 sweets! 🍬 Three friends are coming to play.\nPause and guess: 12 sweets shared by Piggu and 3 friends. How many each?\nKeep them all, or share?\n\nLesson: Sharing feels good! 💝"),
dict(no=20, date='2026-12-07', title="The Two Shops", bg='mint', checks=[['3*6', 18], ['18-15', 3]],
 next="Piggu's Goal Chart! ⭐", lesson_short="Comparing prices",
 beats=[
 {'k':'hook','text':'Which shop<br>is cheaper? 🏷️','prop':PENCIL,'cover':True},
 {'k':'say','who':'piggu','text':'I need 3 pencils<br>for school! ✏️','prop':PENCIL,'mp':'wow'},
 {'k':'show','text':'Shop A: pack of 3<br>for 15 coins','sub':'Shop B: 1 pencil<br>for 6 coins','prop':PENCIL},
 {'k':'say','who':'sikka','text':"Let's compare<br>before we buy! 🔍",'ms':'think'},
 {'k':'guess','q':'3 pencils at Shop B,<br>6 coins each.<br>How many coins?','ans':{'kind':'stacks','n':3,'step':6,'label':'Pencil'},'answer':'18 coins! 😮'},
 {'k':'choice','setup':'Shop A: 15 coins<br>Shop B: 18 coins','q':'Which is cheaper<br>for 3 pencils?','answer':'Shop A! 🏷️','explain':'18 − 15 = 3.<br>Piggu saves 3 coins!'},
 {'k':'say','who':'sikka','text':'A pack is only a deal<br>if you NEED them all! 🙂','ms':'wink'},
 {'k':'win','who':'piggu','text':'I compared and<br>saved 3 coins! 🔍','prop':PENCIL},
 {'k':'lesson','text':'Compare before<br>you buy! 🔍','next':"Piggu's Goal Chart! ⭐"}],
 story=["Piggu needs 3 pencils for school.", "Shop A sells a pack of 3 pencils for 15 coins. Shop B sells 1 pencil for 6 coins. Sikka says, \"Let's compare before we buy!\""],
 guess=["At Shop B, one pencil costs 6 coins. How many coins for 3 pencils?", "<strong>Answer: 18 coins!</strong> 6 + 6 + 6 = 18.", "So which shop is cheaper for 3 pencils? <strong>Shop A!</strong> 18 − 15 = 3, so Piggu saves 3 coins. Sikka adds: a pack is only a good deal if you really need all of them."],
 activity="Play shop with a grown-up. Make two price tags for the same toy, like 8 coins and 10 coins. Which shop would you choose? How much do you save?",
 yt="The Two Shops 🏷️ Compare Prices Story for Kids | MoneyViel Kids Ep 20",
 desc="Piggu needs 3 pencils for school! ✏️ Shop A or Shop B?\nPause and guess: 1 pencil costs 6 coins. How many coins for 3?\nWhich shop is cheaper?\n\nLesson: Compare before you buy! 🔍"),
dict(no=21, date='2026-12-08', title="Piggu's Goal Chart", bg='sky', checks=[['40/5', 8], ['8+1', 9]],
 next="Lights Off, Coins Saved! 💡", lesson_short="Saving for a goal",
 beats=[
 {'k':'hook','text':'Can a chart<br>help Piggu? ⭐','prop':'⚽','cover':True},
 {'k':'say','who':'piggu','text':'I want a new ball!<br>It costs 40 coins. ⚽','prop':'⚽','mp':'wow'},
 {'k':'say','who':'sikka','text':"Let's make a<br>goal chart! ⭐",'ms':'wink'},
 {'k':'show','text':'Save 5 coins<br>every day ⭐','sub':'Colour one star<br>each day!','prop':'⭐'},
 {'k':'guess','q':'5 coins a day.<br>Ball costs 40 coins.<br>How many days?','ans':{'kind':'stacks','n':8,'step':5,'label':'Day'},'answer':'8 days! ⭐'},
 {'k':'choice','setup':'But then… day 4: Piggu<br>spends 5 coins on a sticker!','q':'Will it take<br>longer now?','answer':'Yes, 1 more day! 🐢','explain':'8 + 1 = 9 days.<br>The chart helps!'},
 {'k':'win','who':'piggu','text':'All the stars!<br>My new ball! ⚽','prop':'⚽'},
 {'k':'lesson','text':'A goal chart keeps<br>you on track! ⭐','next':'Lights Off, Coins Saved! 💡'}],
 story=["Piggu wants a new ball. It costs 40 coins.", "Sikka says, \"Let's make a goal chart! Save 5 coins every day and colour one star each day.\""],
 guess=["Piggu saves 5 coins every day. The ball costs 40 coins. How many days will it take?", "<strong>Answer: 8 days!</strong> 5, 10, 15, 20, 25, 30, 35, 40.", "But on day 4, Piggu spends 5 coins on a sticker. Now it takes <strong>1 more day</strong>: 9 days in all. A goal chart helps Piggu stay on track."],
 activity="Make your own goal chart! Draw your goal at the top and 8 stars under it. Colour one star each time you save.",
 yt="Piggu's Goal Chart ⭐ Saving for a Goal Story for Kids | MoneyViel Kids Ep 21",
 desc="Piggu wants a new ball! ⚽ It costs 40 coins.\nPause and guess: saving 5 coins a day, how many days will it take?\nBut then… Piggu spends 5 coins on a sticker on day 4!\n\nLesson: A goal chart keeps you on track! ⭐"),
dict(no=22, date='2026-12-09', title="Lights Off, Coins Saved", bg='dusk', checks=[['2*7', 14]],
 next="The Library Treasure! 📚", lesson_short="Taking care of what we use",
 beats=[
 {'k':'hook','text':'Who left the<br>light on? 💡','prop':'💡','cover':True},
 {'k':'say','who':'sikka','text':'Piggu! The lamp is on<br>in the empty room! 💡','prop':'💡','ms':'wow'},
 {'k':'say','who':'piggu','text':"It's just one lamp.<br>Does it matter? 🤔",'mp':'think'},
 {'k':'show','text':'Using a lamp<br>costs coins 💡','sub':'Say 2 coins a day<br>when left on','prop':'💡'},
 {'k':'guess','q':'2 coins a day<br>for 7 days.<br>How many coins?','ans':{'kind':'stacks','n':7,'step':2,'label':'Day'},'answer':'14 coins! 😮'},
 {'k':'choice','setup':'Piggu leaves the room.<br>What should Piggu do?','q':'Switch off or<br>leave it on?','answer':'Switch it off! 💡','explain':'Switching off empty rooms<br>saves coins for the family.'},
 {'k':'win','who':'piggu','text':'Lights off! I can<br>help my family! 💡','prop':'💡'},
 {'k':'lesson','text':'Switch off,<br>save more! 💡','next':'The Library Treasure! 📚'}],
 story=["Sikka spots a lamp shining in an empty room. \"Piggu! The lamp is on and nobody is there!\"", "\"It's just one lamp,\" says Piggu. \"Does it matter?\" Sikka explains that using lights costs money. Say the lamp costs 2 coins every day it is left on."],
 guess=["The lamp costs 2 coins a day. It is left on for 7 days. How many coins is that?", "<strong>Answer: 14 coins!</strong> 2 × 7 = 14. Small things add up!", "So what should Piggu do when leaving a room? <strong>Switch the light off!</strong> That saves coins for the whole family."],
 activity="Be a Light Detective for one evening! With a grown-up, walk through your home. Is any light on in an empty room? Switch it off and give yourself a star.",
 yt="Lights Off, Coins Saved 💡 Saving Energy Story for Kids | MoneyViel Kids Ep 22",
 desc="Who left the light on? 💡 Sikka finds a lamp shining in an empty room.\nPause and guess: 2 coins a day for 7 days. How many coins?\nWhat should Piggu do when leaving a room?\n\nLesson: Switch off, save more! 💡"),
]
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for e in EPS:
        for expr, want in e['checks']:
            got = eval(expr)
            assert got == want, (e['no'], expr, got, want)
        spec = {k: e[k] for k in ('no', 'title', 'bg', 'checks', 'beats')}
        js = f"// Ep {e['no']}: {e['title']} (generated from episodes_src2.py; maths checks listed in 'checks')\nKIT({json.dumps(spec, ensure_ascii=False, indent=0)});\n"
        open(os.path.join(here, 'episodes', 'ep%03d.js' % e['no']), 'w').write(js)
    print('ok', [e['no'] for e in EPS])
