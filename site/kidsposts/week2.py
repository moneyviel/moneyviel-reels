import json
def P(t, cls=None):
    if cls: return f'<!-- wp:paragraph {{"fontSize":"small"}} -->\n<p class="has-small-font-size">{t}</p>\n<!-- /wp:paragraph -->'
    return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
def H(t, lvl=2):
    if lvl == 2: return f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->'
    return f'<!-- wp:heading {{"level":{lvl}}} -->\n<h{lvl} class="wp-block-heading">{t}</h{lvl}>\n<!-- /wp:heading -->'
def E(url, ar):
    cls = f'wp-embed-aspect-{ar} wp-has-aspect-ratio'
    return (f'<!-- wp:embed {{"url":"{url}","type":"video","providerNameSlug":"youtube","responsive":true,"className":"{cls}"}} -->\n'
            f'<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube {cls}"><div class="wp-block-embed__wrapper">\n{url}\n</div></figure>\n<!-- /wp:embed -->')
PARENTS = '<em>For parents and teachers: MoneyViel Kids stories teach simple money ideas through play. We use “coins” instead of a real currency so children everywhere can follow along. This is for learning only.</em>'
DISC = 'This content is for general education only and is not financial, investment, tax or legal advice. Please consult a qualified professional before making financial decisions.'
HINDI = 'Watch in Hindi too: on YouTube, tap ⚙ Settings → Audio track → Hindi.'

big = [
 P("Pip has four money jars, and today we find out why! In Pip’s big story, Chia learns that every coin gets a job, Duggu buys a racing car, and Pip’s secret door finally opens. Watch, pause and guess, and sing along. ⭐"),
 E('https://youtu.be/vfaw6Tw8Ta0', '16-9'),
 P(HINDI),
 H('The story'),
 P("Chia has 20 coins. She wants stickers, a balloon and sweets! But Duggu says: ask Pip about his jars first."),
 P("Pip shows his four money jars. Every coin gets a job. Green is SAVE, for later. Blue is SPEND, for now. Orange is SHARE, to help others. Purple is GROW, to make more."),
 H('Pause and guess! (1)', 3),
 P("20 coins and 4 jars. How many coins go in each jar?"),
 P("<strong>Answer:</strong> 5 coins in each jar. 5 + 5 + 5 + 5 = 20, so 4 jars of 5 make 20."),
 H('Pause and guess! (2)', 3),
 P("The next day, at Mr. Hoot’s shop, Duggu sees a blue racing car. It costs 2 coins. Duggu wants to use ALL his coins, but Chia says: only your SPEND coins! Duggu has 5 SPEND coins. How many are left after he buys the car?"),
 P("<strong>Answer:</strong> 3 coins. 5 − 2 = 3. And the other jars are still full!"),
 H('Share and grow', 3),
 P("Chia’s SHARE coins can help others, and sharing makes Duggu’s heart feel warm. Then Mr. Hoot explains the GROW jar: a tiny seed grows into a big plant, with time and care. Money can grow too, when grown-ups keep it in a bank for a long, long time. So GROW coins are like seeds!"),
 H('Sing along', 3),
 P("Save a little, spend a little, share with friends, and watch it grow! Green, blue, orange, purple, Pip’s four jars, here we go! 🎵"),
 H('The secret door', 3),
 P("All week, Pip’s secret door needed a 4-number code: 2, then 4, then 1. Today Pip finds the last number: 5, because there are 5 coins in every jar! The code is 2, 4, 1, 5… and the door opens. Inside: a map to a hidden market!"),
 H('Today’s lesson ⭐'),
 P("Every coin has a job: save, spend, share and grow."),
 H('Try it at home'),
 P("Make your own four jars! With a grown-up, take 4 paper cups and colour or label them SAVE (green), SPEND (blue), SHARE (orange) and GROW (purple). Draw 20 paper coins, cut them out, and put 5 in each cup. Then play shop: what can you buy with only your SPEND coins?"),
 H('Coming next'),
 P("The Hidden Market adventure! What will Duggu, Chia and Pip find with the map? 🗺️"),
 P(PARENTS), P(DISC, 1)]

wk = [
 P("What a week for the Money Club! Chia runs a lemonade stand, Duggu chooses between shoes and a shiny football, and a giant jar of coins gets counted the easy way. Watch each story, pause and guess, then try the activity. ⭐"),
 P(HINDI),
 H('Story 1: Chia’s big idea 🍋'),
 E('https://youtube.com/shorts/AglEtcnbUEQ', '9-16'),
 P("Chia and Duggu make a lemonade stand. Lemons and sugar cost 10 coins. They sell 6 cups, at 5 coins each."),
 H('Pause and guess!', 3),
 P("6 cups, 5 coins each. How many coins?"),
 P("<strong>Answer:</strong> 30 coins. 6 × 5 = 30. You can also count in fives: 5, 10, 15, 20, 25, 30."),
 H('The twist', 3),
 P("Chia remembers: the lemons and sugar cost 10 coins. So they really earned 30 − 10 = 20 coins. Pip shares them fairly: 10 coins for Chia and 10 for Duggu. First take away what you spent, then you know what you earned!"),
 H('Story 2: Shoes or a shiny football? 👟⚽'),
 E('https://youtube.com/shorts/RVlriQj0ppQ', '9-16'),
 P("Duggu’s school shoes are too small. But look, a shiny new football! Duggu has 40 coins. The shoes cost 40, and the football costs 40 too. Chia reminds him: you already have a football at home!"),
 H('Pause and guess!', 3),
 P("Shoes or football: which one is a NEED?"),
 P("<strong>Answer:</strong> The shoes are a NEED, because Duggu needs shoes that fit for school. The football is a WANT. Needs come first, wants can wait! Duggu buys the shoes."),
 H('Story 3: The giant coin jar 🫙'),
 E('https://youtube.com/shorts/uRYKOa4tW3w', '9-16'),
 P("A GIANT jar of coins! Chia starts counting, 1, 2, 3, 4… and loses count. Duggu has an idea: make towers of 10!"),
 H('Pause and guess!', 3),
 P("10 towers, with 10 coins in each tower. How many coins?"),
 P("<strong>Answer:</strong> 100 coins. 10 × 10 = 100. Count the towers in tens: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100. Big counts are easy in tens!"),
 H('Sing along: Pip’s Four Jars Song 🎵'),
 E('https://youtube.com/shorts/WC01T6Tlozc', '9-16'),
 P("Save a little, spend a little, share with friends, and watch it grow! Green, blue, orange, purple, Pip’s four jars, here we go! Watch the full story in Pip’s 4 Jars: The Big Story on our YouTube channel."),
 H('Pip’s secret code 🔐'),
 P("This week Pip’s secret door showed one number in each story: 2, then 4, then 1. The last number was hiding in Pip’s four jars, and the door opened in the big story!"),
 H('This week’s lesson ⭐'),
 P("Think before you spend: take away what you spent, put needs before wants, and count big amounts in tens."),
 H('Try it at home'),
 P("Play “Need or Want?” With a grown-up, draw 6 things on small pieces of paper, like shoes, a toothbrush, water, a toy car, sweets and a football. Make two piles: NEED and WANT. Talk about why. Then pick one want and plan how many coins you would save for it."),
 H('Coming next'),
 P("The Hidden Market adventure! Where will Pip’s map take Duggu and Chia? 🗺️"),
 P(PARENTS), P(DISC, 1)]

posts = {
 'big': dict(title="Pip’s 4 Jars: The Big Story – A Save, Spend, Share and Grow Story for Kids",
             slug='pips-4-jars-the-big-story-money-story-for-kids', date='2027-01-10T17:05:00',
             excerpt="Every coin has a job! Pip’s four jars, a racing car, a sing-along song and the secret door finally opens.",
             content='\n\n'.join(big), feature='upload/kids/yt2027/big-4jars-feature.jpg'),
 'wk2': dict(title="This Week with the Money Club: Chia’s Lemonade, Duggu’s Shoes and the Giant Coin Jar",
             slug='this-week-with-the-money-club-week-2-2027', date='2027-01-10T18:05:00',
             excerpt="A lemonade stand, needs vs wants, and counting 100 coins in tens. Pause, guess and play!",
             content='\n\n'.join(wk), feature='upload/kids/yt2027/week2-feature.jpg')}
json.dump(posts, open('site/kidsposts/week2.json', 'w'), ensure_ascii=False, indent=1)
print({k: len(v['content']) for k, v in posts.items()})
