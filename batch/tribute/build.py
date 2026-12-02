# Tribute payloads (founder request 2 Dec 2026): main Short + post, kids special Short + post.
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'tools', 'kids'))
from episodes_src_tribute import SP
CRK = "© 2026 MoneyViel Kids. All rights reserved. Piggu, Sikka and all MoneyViel Kids characters, stories and music are our own. Sharing the link is welcome; please don't download, re-upload or reuse our videos or characters."
CRM = "© 2026 MoneyViel. All rights reserved. You're welcome to share the link to this video. Please don't download, re-upload, edit or reuse this video (or any part of it) without our written permission."
DISC = '<!-- wp:paragraph {"fontSize":"small"} -->\n<p class="has-small-font-size">This content is for general education only and is not financial, investment, tax or legal advice. Please consult a qualified professional before making financial decisions.</p>\n<!-- /wp:paragraph -->'
P = lambda t: f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
Hh = lambda t: f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->'
EMB = '<!-- wp:embed {"url":"SHORT_URL","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-9-16 wp-has-aspect-ratio"} -->\n<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-9-16 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">\nSHORT_URL\n</div></figure>\n<!-- /wp:embed -->'
e = SP
kdesc = e['desc'] + f"\n\nA story with no voice, made for kids aged 5 to 12 to watch and play along.\nNext time: {e['next']}\n\n#MoneyVielKids #KidsStory #MathsForKids #Shorts\n\n{CRK}"
assert len(e['yt']) <= 100
kbody = [P(e['story'][0]), EMB, Hh('The story')] + [P(x) for x in e['story'][1:]] + [Hh('Pause and guess! 🤔')] + [P(x) for x in e['guess']] + \
  [Hh("Today's lesson ⭐"), P('<strong>Save a little, learn a lot, then share! 💛</strong>'), P('The boy in the story grew up to be Warren Buffett, who was famous for saving patiently, reading every day and giving most of his money away to help others.'),
   Hh('Try it at home'), P(e['activity']), Hh('Next time'), P(f"{e['next']} Come back to find out what happens."),
   P('<em>For parents and teachers: this special story remembers Warren Buffett (1930–2026) through three gentle habits: saving, learning and sharing. We use "coins" instead of a real currency so children everywhere can follow along. This is for learning only.</em>'), DISC]
kexc = "A paper boy saves his coins, keeps reading, and shares. A gentle true story for kids."
assert len(kexc) <= 120
kids = dict(yt=dict(file='mvk-sp001.mp4', title=e['yt'], desc=kdesc, date='2026-12-03', time='4:00 PM'),
  post=dict(title="The Boy Who Saved His Coins: A Saving and Sharing Story for Kids", content='\n\n'.join(kbody), excerpt=kexc, date='2026-12-03T16:05:00',
  img='upload/kids/mvk-sp001-feature.jpg', alt='Piggu the piggy bank and Sikka the coin in The Boy Who Saved His Coins, a MoneyViel Kids special'))
m = json.load(open(os.path.join(H, 'main_item.json')))
mbody = [EMB, '<!-- wp:html -->\n' + m['content_html'] + '\n<!-- /wp:html -->', '<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">Your small step today</h3>\n<!-- /wp:heading -->', P(m['small_step']), DISC]
mdesc = (m['yt_desc_hook'] + "\n\n🔎 Search \"moneyviel.com\" for free money tools\n🌐 moneyviel.com/money-tools\n\nEducation only, not financial advice. Not a comment on any company, share or market.\n\n#MoneyViel #PersonalFinance #MoneyTips " + m['yt_hashtags'] + "\n\n" + CRM)
assert len(m['yt_title']) <= 100 and len(m['excerpt']) <= 155
main = dict(yt=dict(file='mv-tribute-buffett.mp4', title=m['yt_title'], desc=mdesc, date='2026-12-03', time='12:30 PM',
  tags='moneyviel, money viel, moneyviel.com, moneyviel shorts, personal finance, personal finance india, money tips, financial literacy, budgeting, saving money, ' + m['yt_tags']),
  post=dict(title=m['title'], slug=m['slug'], content='\n\n'.join(mbody), excerpt=m['excerpt'], date='2026-12-03T12:30:00', categories=[66],
  meta=dict(jetpack_publicize_message=m['jetpack_message'], mv_tldr='\n'.join(m['mv_tldr']), mv_try=m['mv_try'], mv_quiz=json.dumps(m['mv_quiz'], ensure_ascii=False)),
  img='upload/mv-tribute-buffett.jpg', alt='Remembering Warren Buffett: 5 simple money habits, MoneyViel card'))
json.dump(dict(main=main, kids=kids), open(os.path.join(H, 'payloads.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', len(main['yt']['tags']))
