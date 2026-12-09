# Builds the BA4 website post payload from the spec's post block. usage: python3 build_post.py VIDEO_ID > post.json
import json,re,sys,subprocess
vid=sys.argv[1]
js=subprocess.run(['node','-e',"global.BIG=s=>console.log(JSON.stringify(s.post));require('/home/claude/moneyviel-reels/tools/kids/big/ba004.js')"],capture_output=True,text=True).stdout
P=json.loads(js)
def para(t): return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
def h2(t): return f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->'
url=f'https://www.youtube.com/watch?v={vid}'
emb=('<!-- wp:embed {"url":"%s","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->\n'
 '<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">\n%s\n</div></figure>\n<!-- /wp:embed -->')%(url,url)
B=[para("It's Sikka's birthday tomorrow, and Piggu wants to throw a surprise party! Piggu, Sikka, Granny Owl and Mr Hop are back in Big Adventure 4. Watch, play the games and collect all 11 stars. ⭐"),emb,h2('The story')]
B+=[para(s) for s in P['story']]
B+=[h2('Play along: the games'),'<!-- wp:list -->\n<ul class="wp-block-list">'+''.join(f'<li>{g}</li>' for g in P['games'])+'</ul>\n<!-- /wp:list -->',
 h2("Today's lesson ⭐"),para('<strong>Make a list, keep a little spare! 🎂</strong>'),h2('Try it at home'),para(P['activity']),
 h2('Next Big Adventure'),para('Treasure Map of Saving 🗺️ Come back to find out what happens!'),
 para('<em>For parents and teachers: MoneyViel Kids stories teach simple money ideas through play. We use "coins" instead of a real currency so children everywhere can follow along. This is for learning only.</em>'),
 '<!-- wp:paragraph {"fontSize":"small"} -->\n<p class="has-small-font-size">This content is for general education only and is not financial, investment, tax or legal advice. Please consult a qualified professional before making financial decisions.</p>\n<!-- /wp:paragraph -->']
out=dict(title="The Birthday Party Plan: A Money Adventure for Kids (Big Adventure 4)",slug="the-birthday-party-plan-a-money-adventure-for-kids-big-adventure-4",
 status="future",date="2026-12-16T17:05:00",categories=[67],comment_status="closed",ping_status="closed",
 excerpt="Piggu plans a surprise party for Sikka with 60 coins! Play 7 money games and collect 11 stars!",content='\n\n'.join(B))
print(json.dumps(out,ensure_ascii=False))
