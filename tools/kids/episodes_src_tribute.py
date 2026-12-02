# Special (not numbered in the series): "The Boy Who Saved His Coins" - founder-requested tribute, Dec 2026.
# Run: python3 episodes_src_tribute.py -> writes episodes/sp001.js (fails if a maths check is wrong)
import json, os
NEWS = {'svg': '<rect x="16" y="22" width="68" height="56" rx="4" fill="#fff" stroke="#3b1f8f" stroke-width="3"/><rect x="24" y="30" width="52" height="10" fill="#3b1f8f"/><path d="M24 48 H50 M24 56 H50 M24 64 H50 M56 48 H76 M56 56 H76 M56 64 H76" stroke="#6b5a8a" stroke-width="3"/>'}
SP = dict(no=101, date='2026-12-03', title="The Boy Who Saved His Coins", bg='sun', badge='Special ⭐', checks=[['5*6', 30]],
 next="Piggu Plans a Party! 🎉", lesson_short="Save, learn, share",
 beats=[
 {'k':'hook','text':'A paper boy<br>with a big idea! 📰','prop':NEWS,'cover':True},
 {'k':'say','who':'sikka','text':'Granny Owl told us<br>a TRUE story! 🦉','ms':'wow','dur':4},
 {'k':'show','text':'Long ago, a boy<br>delivered newspapers','sub':'Early every morning,<br>before school!',},
 {'k':'say','who':'piggu','text':'Did he spend<br>all his coins? 🍬','mp':'think','dur':4},
 {'k':'show','text':'No! He saved<br>his coins 🪙','sub':'A little,<br>again and again'},
 {'k':'guess','q':'Say he saves 5 coins<br>a day for 6 days.<br>How many coins?','ans':{'kind':'stacks','n':6,'step':5,'label':'Day'},'answer':'30 coins! 🎉'},
 {'k':'say','who':'sikka','text':'He kept saving<br>and kept READING! 📚','ms':'wink','dur':4},
 {'k':'choice','setup':'He grew up and had<br>LOTS and LOTS of coins.','q':'What did he<br>choose to do?','answer':'Share them! 💛','explain':'He gave most of it<br>to help other people.'},
 {'k':'win','who':'piggu','text':'Save a little, learn<br>a lot, then share! 💛','prop':'💛'},
 {'k':'lesson','text':'His name was<br>Warren Buffett. 💛','next':'Piggu Plans a Party! 🎉'}],
 story=["Granny Owl told Piggu and Sikka a true story.", "Long ago, a boy delivered newspapers early every morning, before school. Did he spend all his coins? No! He saved them, a little, again and again."],
 guess=["Say the boy saves 5 coins a day for 6 days. How many coins is that?", "<strong>Answer: 30 coins!</strong> Count by 5s: 5, 10, 15, 20, 25, 30.", "He kept saving and he kept reading. When he grew up, he had lots and lots of coins. What did he choose to do? <strong>He shared them!</strong> He gave most of it to help other people."],
 activity="Draw a coin jar with three parts: SAVE, LEARN (for a book) and SHARE. Colour one coin in each part.",
 yt="The Boy Who Saved His Coins 📰 Save, Learn & Share Story for Kids | MoneyViel Kids",
 desc="A paper boy with a big idea! 📰 Granny Owl tells Piggu and Sikka a true story.\nPause and guess: 5 coins a day for 6 days. How many coins?\nWhen he grew up, what did he choose to do with his coins?\n\nLesson: Save a little, learn a lot, then share! 💛")
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for expr, want in SP['checks']:
        assert eval(expr) == want, (expr, want)
    spec = {k: SP[k] for k in ('no', 'badge', 'title', 'bg', 'checks', 'beats')}
    open(os.path.join(here, 'episodes', 'sp001.js'), 'w').write(f"// Special: {SP['title']} (generated from episodes_src_tribute.py)\nKIT({json.dumps(spec, ensure_ascii=False, indent=0)});\n")
    print('ok sp001')
