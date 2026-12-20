# Builds yt.json + posts.json (short_url filled in later, placeholder SHORT_URL) for batch b1224.
import json, os
H = os.path.dirname(os.path.abspath(__file__))
items = json.load(open(os.path.join(H, 'items.json')))
BASE = 'moneyviel, money viel, moneyviel.com, moneyviel shorts, personal finance, personal finance india, money tips, financial literacy, budgeting, saving money'
CR = "© 2026 MoneyViel. All rights reserved. You're welcome to share the link to this video. Please don't download, re-upload, edit or reuse this video (or any part of it) without our written permission."
DISC = '<!-- wp:paragraph {"fontSize":"small"} -->\n<p class="has-small-font-size">This content is for general education only and is not financial, investment, tax or legal advice. Please consult a qualified professional before making financial decisions.</p>\n<!-- /wp:paragraph -->'
yt, posts = [], []
for it in items:
    cast = it['kind'] in ('story', 'family') or it['date'] == '2026-12-27'
    desc = it['yt_desc_hook'] + f"\n🌐 {it['tool_path']}\n🔎 Search \"moneyviel.com\" for the free {it['tool_name']}\n\n"
    if cast: desc += 'Amounts in ₹. The same maths works in any currency.\n'
    if it['kind'] in ('word', 'myth'): desc += 'All rates are assumptions for learning, not a promise of any return or cost.\n'
    if it['kind'] in ('word', 'guide'): desc += 'For personal investment decisions, speak to a SEBI-registered investment adviser.\n'
    if it['kind'] == 'myth': desc += 'For a decision this size, speak to a qualified financial adviser.\n'
    desc += 'Education only, not financial advice.\n\n#MoneyViel ' + it['yt_hashtags'].split()[0] + '\n\n' + CR   # GATE 1: #MoneyViel + 1 topic (+ #shorts in title) = 3 distinct
    tl = ['moneyviel'] + it['yt_tags'].split(', ')[:7]   # GATE 1: 5-8 exact-match tags, no generic base list
    assert 5 <= len(tl) <= 8 and len(set(tl)) == len(tl)
    tags = ', '.join(tl)
    yt.append(dict(date=it['date'], time=it.get('time', '19:30'), file=f"{it['date']}-{it['kind']}.mp4", title=it['yt_title'], desc=desc, tags=tags, pinned_question=it['pinned_question']))
    embed = '<!-- wp:embed {"url":"SHORT_URL","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-9-16 wp-has-aspect-ratio"} -->\n<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-9-16 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">\nSHORT_URL\n</div></figure>\n<!-- /wp:embed -->'
    content = embed + '\n\n<!-- wp:html -->\n' + it['content_html'] + '\n<!-- /wp:html -->\n\n<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">Your small step today</h3>\n<!-- /wp:heading -->\n<!-- wp:paragraph -->\n<p>' + it['small_step'] + '</p>\n<!-- /wp:paragraph -->\n\n' + DISC
    posts.append(dict(title=it['title'], slug=it['slug'], status='future', date=it['date'] + 'T' + it.get('time', '19:30') + ':00', categories=[it['category']], excerpt=it['excerpt'], content=content,
        meta=dict(jetpack_publicize_message=it['jetpack_message'], mv_tldr='\n'.join(it['mv_tldr']), mv_try=it['mv_try'], mv_quiz=json.dumps(it['mv_quiz'], ensure_ascii=False)),
        img=f"upload/{it['date']}-{it['kind']}.jpg", imgname=f"moneyviel-{it['slug']}.jpg", alt=f"{it['featured']['title']} – MoneyViel", short_url=None))
json.dump(yt, open(os.path.join(H, 'yt.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(posts, open(os.path.join(H, 'posts.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', len(yt), len(posts))
