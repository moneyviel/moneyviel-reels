# Main batch 24-30 Dec 2026 (RUNBOOK sections 1, 2, 0m, 0q, 0r, 0u, 0v). Every number is computed here.
# python3 content.py -> items.json (+ short_<date>.json specs for make_short2.js)
import json, os, math
H = os.path.dirname(os.path.abspath(__file__))
def r(n):  # Indian grouping for guides / Indian posts
    s = str(int(round(n))); neg = s.startswith('-'); s = s.lstrip('-')
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ','.join(parts) + ',' + tail
    return ('−' if neg else '') + '₹' + s
def g(n):  # international grouping (cast stories, CAST.md currency rule 5)
    return '₹' + f"{int(round(n)):,}"
CUR = 'Amounts in ₹. The same maths works in any currency.'
ITEMS = []


# ---------------- Thu 24 Dec: Money Word: Opportunity Cost ----------------
cab = 200; bus = 40; days = 22
diff = cab - bus; assert diff == 160
month = diff * days; assert month == 3520
year = month * 12; assert year == 42240
bonus = 5000; ef_month = 25000; ef_pct = bonus * 100 // ef_month; assert ef_pct == 20
coffee = 150; cof_year = coffee * 5 * 52; assert cof_year == 39000
c1 = [{'claim': 'Cab vs bus difference a day', 'computed': f'{r(cab)} − {r(bus)} = {r(diff)}'},
      {'claim': 'A month of workdays', 'computed': f'{r(diff)} × {days} = {r(month)}'},
      {'claim': 'A year', 'computed': f'{r(month)} × 12 = {r(year)}'},
      {'claim': 'Bonus as share of a ₹25,000 monthly essentials', 'computed': f'{r(bonus)} ÷ {r(ef_month)} = {ef_pct}%'},
      {'claim': '₹150 coffee on 5 workdays for 52 weeks', 'computed': f'150 × 5 × 52 = {r(cof_year)}'}]
ITEMS.append(dict(
 date='2026-12-24', weekday='Thursday', category=38, kind='word',
 title='Money Word: Opportunity Cost explained', slug='money-word-opportunity-cost',
 excerpt='Opportunity cost is what you give up when you choose one thing over another. Every rupee spent is a rupee that cannot do another job.',
 content_html=f"""<p><strong>Opportunity cost</strong> is the value of the next-best thing you give up when you make a choice. Money can only do one job at a time. When you spend {r(5000)} on a weekend trip, the real cost is the trip <em>and</em> whatever else that {r(5000)} could have done: a month's grocery top-up, part of an emergency fund, or a bill paid early.</p>
<p>It is not a reason to feel guilty about spending. It is a way to see both sides of a choice before you make it, so the choice is yours on purpose, not by accident.</p>
<h2>A simple ₹ example</h2>
<p>Say you take a cab to work for about {r(cab)} a day. The bus costs about {r(bus)}. The difference looks small: {r(diff)} a day.</p>
<ul>
<li>Over {days} working days: {r(diff)} × {days} = <strong>{r(month)}</strong> a month.</li>
<li>Over a year: {r(month)} × 12 = <strong>{r(year)}</strong>.</li>
</ul>
<p>So the opportunity cost of the cab is not "{r(diff)} a day". It is about {r(year)} a year that could have gone to something else. You may still choose the cab: it saves time, it can feel safer late at night, and your time has value too. That is the point. Opportunity cost does not tell you what to choose. It shows you the full price, so you can choose well.</p>
<h2>Time and money both have opportunity costs</h2>
<p>Opportunity cost is not only about money. An hour spent comparing prices to save {r(50)} may not be worth it. An hour spent setting up an automatic saving transfer can be worth thousands. When you weigh a choice, ask two questions: "What else could this money do?" and "What else could this time do?"</p>
<h2>A common mix-up</h2>
<p>People often think opportunity cost means "the money you lost". It doesn't. It means the best alternative you gave up. If you had two good options, picking one has a cost even if nothing went wrong.</p>
<p>Another mix-up: small daily amounts feel free. A {r(coffee)} coffee on 5 workdays a week for 52 weeks is {r(cof_year)} a year. That can be a fine choice. But it is a choice worth seeing in yearly numbers at least once.</p>
<h2>Where you'll see it</h2>
<ul>
<li>Daily habits: cabs, food delivery, coffee, subscriptions.</li>
<li>Big decisions: renting vs buying, a course vs a job, paying yearly vs monthly.</li>
<li>Bonuses and gifts of money: a {r(bonus)} bonus could be a treat, or {ef_pct}% of one month of essential costs if those are {r(ef_month)}, set aside for emergencies.</li>
<li>Borrowing: interest on a loan is money that cannot be saved or spent on anything else.</li>
</ul>
<p>Want to look up more money words in plain English? Visit <a href="https://moneyviel.com/money-tools/money-words/">MoneyViel Money Words</a>.</p>""",
 small_step=f'Pick one small regular spend and multiply it by the number of days you spend it in a year. Write the yearly number next to it, then decide if it is still worth it to you.',
 jetpack_message=f"What is YOUR ₹160 a day really costing? 🚕\n\nCab {r(cab)} vs bus {r(bus)}: {r(diff)} a day. Over 22 workdays that's {r(month)} a month and {r(year)} a year.\n\nThat's opportunity cost: what else your money could have done. Not guilt, just the full price.\n\nWhich daily spend would YOU check first? 👇\n\n#MoneyViel #PersonalFinance #OpportunityCost #MoneyWords",
 x_caption=f"Opportunity cost = what else your money could have done. Cab {r(cab)} vs bus {r(bus)} is {r(diff)} a day, or {r(year)} a year. Not a reason for guilt, just the full price before you choose. #MoneyViel #PersonalFinance",
 linkedin_hook='Every money choice has a hidden price tag: the next-best thing you gave up.',
 linkedin_bullets=[f'Cab {r(cab)} vs bus {r(bus)}: {r(diff)} a day becomes {r(year)} a year.', 'Opportunity cost is the best alternative given up, not "money lost".', 'Time has an opportunity cost too: weigh both before you decide.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #OpportunityCost',
 yt_title='Opportunity Cost Explained: Guess YOUR Yearly Total #MoneyViel #shorts',
 yt_desc_hook=f'Opportunity cost explained simply: {r(diff)} a day on a cab instead of the bus. Guess the yearly total, then make one real choice.',
 tool_name='Money Words', tool_path='moneyviel.com/money-tools/money-words',
 yt_hashtags='#OpportunityCost #MoneyWords',
 yt_tags='opportunity cost explained, what is opportunity cost, opportunity cost example, opportunity cost in simple words, money words, small daily expenses, how to save money daily',
 featured=dict(title='What Is Opportunity Cost?', emoji='🚕', badge='MONEY WORD', lines='What Is|Opportunity Cost?'),
 pinned_question='A ₹5,000 bonus lands. Treat yourself, or emergency fund? What would YOU do? 👇',
 theme='everyday money fixes',
 short=dict(format='guess', label='MONEY WORD', hook=dict(text='YOUR cab costs ₹160 more a day. Guess the yearly cost?', emoji='🚕'), promise='Guess the yearly price',
  scenes=[dict(type='guess', q=f'{r(diff)} a day, 22 workdays a month. A year?', options=[r(19200), r(year), r(58400)], answer=1, value=year, prefix='₹',
                why=f'{r(diff)} × 22 × 12. That is the opportunity cost.'),
          dict(type='question', open=True, q=f'A {r(bonus)} bonus arrives. YOU choose…', options=[dict(t='A weekend treat', e='🎉'), dict(t='Emergency fund', e='🛟')],
               answer=0, why='Both are fine. Just see what each one gives up.')],
  end=dict(lines=['Every rupee has one job 💡', 'Save this for later'], cta='Comment A or B 👇')),
 mv_tldr=['Opportunity cost = the next-best thing you give up.', f'{r(diff)} a day more on a cab = {r(year)} a year.', 'It shows the full price; it does not tell you what to pick.', 'Time has an opportunity cost too.'],
 mv_try='Multiply one small spend by the days you spend it in a year, then decide.',
 mv_quiz=[{'q': f'A cab costs {r(cab)} and the bus {r(bus)}. Over 22 workdays a month for a year, what is the difference?', 'o': [r(19200), r(year), r(58400)], 'a': 1, 'why': f'{r(diff)} × 22 × 12 = {r(year)}.'},
          {'q': 'What does "opportunity cost" mean?', 'o': ['Money you lost by mistake', 'The best alternative you gave up', 'The price on the tag'], 'a': 1, 'why': 'It is the value of the next-best option you did not choose.'}],
 quora_title='What is opportunity cost, in plain words?',
 quora_lines=['Opportunity cost is the next-best thing you give up when you choose.', f'Example: a cab at {r(cab)} instead of a bus at {r(bus)} is {r(diff)} a day, or {r(year)} a year over 22 workdays a month.', 'It does not say the cab is wrong. It shows the full price so you choose on purpose.', 'Time has an opportunity cost too, so weigh both.'],
 checks=c1))

# ---------------- Fri 25 Dec: Weekend Challenge: 30-minute 2026 money look-back ----------------
deliv = 2400; deliv_y = deliv * 12; assert deliv_y == 28800; half = deliv_y // 2; assert half == 14400
subs = [199, 149, 299]; subs_m = sum(subs); assert subs_m == 647; subs_y = subs_m * 12; assert subs_y == 7764
c2 = [{'claim': 'Food delivery leak a year', 'computed': f'{r(deliv)} × 12 = {r(deliv_y)}; half = {r(half)}'},
      {'claim': 'Three subscriptions', 'computed': f'199 + 149 + 299 = {r(subs_m)} a month; × 12 = {r(subs_y)}'}]
ITEMS.append(dict(
 date='2026-12-25', weekday='Friday', category=66, kind='challenge',
 title='Weekend Challenge: Your 30-Minute 2026 Money Look-Back', slug='weekend-challenge-2026-money-look-back',
 excerpt='Spend 30 minutes this weekend looking back at 2026: your top spends, one win, one leak and one rule for 2027.',
 content_html=f"""<p>This weekend's challenge takes 30 minutes and a cup of tea: <strong>look back at your money in 2026</strong> before the new year starts. Not to judge yourself, just to see clearly. You will finish with one win to celebrate, one leak to fix and one simple rule for 2027.</p>
<p>Most of us plan the new year without ever looking at the old one. But your bank statements already know your habits better than any resolution does.</p>
<h2>Why it helps</h2>
<p>Small regular spends hide well. {r(deliv)} a month on food delivery doesn't feel like much, but it is {r(deliv_y)} a year. Three small subscriptions at {r(199)}, {r(149)} and {r(299)} add up to {r(subs_m)} a month, or {r(subs_y)} a year. A look-back turns monthly blur into yearly numbers you can act on.</p>
<h2>Step by step (about 30 minutes)</h2>
<ol>
<li><strong>Gather the year (5 minutes).</strong> Download your bank and card statements for 2026, or open your payment app's yearly summary if it has one.</li>
<li><strong>Find your top 5 spends (10 minutes).</strong> Group them roughly: rent, food, travel, shopping, bills. You don't need perfect numbers. Round figures are enough.</li>
<li><strong>Circle one win.</strong> Something you did well: a debt cleared, a bill paid early, a month you saved more than usual.</li>
<li><strong>Circle one leak.</strong> One regular spend that gave you less than it cost. Multiply its monthly amount by 12.</li>
<li><strong>Write one rule for 2027.</strong> One line, specific, easy to check. For example: "Food delivery twice a week, not every day" or "Cancel any subscription I haven't used in 30 days."</li>
</ol>
<h2>A quick example</h2>
<p>Say your leak is food delivery at {r(deliv)} a month. Halving it frees {r(half)} over a year. That's a real amount for an emergency fund or next year's festival, without giving up delivery completely.</p>
<h2>How to note the result</h2>
<p>On one page, write: your top 5 spends, your win, your leak (with its yearly number) and your 2027 rule. Stick it somewhere you will see it on 1 January. Then check yourself at the end of January: did the rule hold?</p>
<p>Want a quick score for where your money stands now? Try the free <a href="https://moneyviel.com/money-tools/money-health-report/">Money Health Report</a>.</p>""",
 small_step='Download one 2026 statement today and circle your single biggest regular spend.',
 jetpack_message=f"When did YOU last look back at a whole year of spending? 📅\n\nThis weekend: 30 minutes. Your top 5 spends, one win, one leak (×12), one rule for 2027.\n\n{r(deliv)} a month on delivery = {r(deliv_y)} a year. Half of it = {r(half)} freed.\n\nWhat's YOUR biggest leak? 👇\n\n#MoneyViel #PersonalFinance #MoneyGoals #Budgeting",
 x_caption=f"30-minute weekend challenge: look back at 2026. Top 5 spends, one win, one leak (x12), one rule for 2027. {r(deliv)}/month on delivery = {r(deliv_y)} a year. Save this. #MoneyViel #PersonalFinance",
 linkedin_hook='Before planning 2027, spend 30 minutes looking back at 2026.',
 linkedin_bullets=['List your top 5 spends from the year, roughly.', 'Circle one win and one leak, and multiply the leak by 12.', 'Write one specific rule for 2027 and check it at the end of January.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Budgeting',
 yt_title='Year End Money Review: Rate YOUR 2026 Money Habits #MoneyViel #shorts',
 yt_desc_hook=f'A 30-minute year end money review: top spends, one win, one leak, one rule. Rate your 2026 money habits, then pick your 2027 rule.',
 tool_name='Money Health Report', tool_path='moneyviel.com/money-tools/money-health-report',
 yt_hashtags='#MoneyGoals #Budgeting',
 yt_tags='year end money review, financial review of the year, money habits, how to review your spending, new year money goals, budgeting tips, money leaks',
 featured=dict(title='Your 30-Minute 2026 Money Look-Back', emoji='📅', badge='WEEKEND CHALLENGE', lines='Your 30-Minute|2026 Money Look-Back'),
 pinned_question='Your 2027 money rule in ONE line. What is it? 👇',
 theme='salary and budgeting',
 short=dict(format='rate', label='WEEKEND CHALLENGE', hook=dict(text='Be honest: how did YOUR money do in 2026?', emoji='📅'), promise='Rate yourself in 20 seconds',
  scenes=[dict(type='rate', items=['I know my top 3 spends', 'I saved most months', 'I paid cards in full', 'I cut one leak this year'],
               meaning=['4? Great year 💪', '2–3? Pick one fix', '0–1? Start with a look-back']),
          dict(type='question', open=True, q='YOUR one rule for 2027?', options=[dict(t='Save on salary day', e='💰'), dict(t='Cut one leak', e='🔧')],
               answer=0, why='Both work. One clear rule beats ten resolutions.')],
  end=dict(emoji='📅', lines=['30 minutes. One win, one leak, one rule.'], cta='Comment A or B 👇')),
 mv_tldr=['Spend 30 minutes looking back at 2026 spending.', 'List top 5 spends, one win and one leak.', f'Multiply the leak by 12: {r(deliv)} a month = {r(deliv_y)} a year.', 'Write one specific rule for 2027.'],
 mv_try='Download one 2026 statement and circle your biggest regular spend.',
 mv_quiz=[{'q': f'Food delivery costs {r(deliv)} a month. What is that over a year?', 'o': [r(24000), r(deliv_y), '₹124,800'], 'a': 1, 'why': f'{r(deliv)} × 12 = {r(deliv_y)}.'},
          {'q': 'What makes a good 2027 money rule?', 'o': ['Vague and big', 'One line, specific, easy to check', 'Ten rules at once'], 'a': 1, 'why': 'A specific rule is easy to keep and to check.'}],
 quora_title='How do you review your money at the end of the year?',
 quora_lines=['Take 30 minutes with your 2026 statements.', 'List your top 5 spends roughly, then circle one win and one leak.', f'Multiply the leak by 12: {r(deliv)} a month on delivery is {r(deliv_y)} a year.', 'Write one specific rule for 2027 and check it at the end of January.'],
 checks=c2))

# ---------------- Sat 26 Dec: Family Money: The Viels' "Price It in Hours" game (cast) ----------------
hp = 2499; rate_t = 162.5
hrs = hp / rate_t; assert round(hrs, 1) == 15.4
pm = 300; toy = 900; weeks_t = toy // pm; assert weeks_t == 3
shoes = 1950; hrs2 = shoes / rate_t; assert hrs2 == 12
tut_hrs = 16; tut_earn = 3000 - 400; assert tut_earn / tut_hrs == rate_t
c3 = [{'claim': "Nia's tutoring per hour after bus costs", 'computed': f'({g(3000)} − {g(400)}) ÷ {tut_hrs} = ₹162.50'},
      {'claim': 'Headphones in hours', 'computed': f'{g(hp)} ÷ 162.5 = {hrs:.2f} ≈ 15.4 hours'},
      {'claim': 'Shoes in hours', 'computed': f'{g(shoes)} ÷ 162.5 = {hrs2:.0f} hours'},
      {'claim': 'Toy in weeks of pocket money', 'computed': f'{g(toy)} ÷ {g(pm)} = {weeks_t} weeks'}]
ITEMS.append(dict(
 date='2026-12-26', weekday='Saturday', category=66, kind='family',
 title="Family Money: The Viels' 'Price It in Hours' Game", slug='family-money-price-it-in-hours',
 excerpt='A 10-minute family game: turn any price into hours of work or weeks of pocket money, and watch children think twice about wants.',
 content_html=f"""<p>Ever since Victor, Ronnie and Nia were small, Grandpa Soren had a habit that drove them a little mad. Whenever one of them asked for something new, he would take out his pencil and ask: "How many hours is that?"</p>
<p>It became a family game, and this month Nia played it for real. With her first earnings from tutoring, she worked out that she earns about ₹162.50 an hour after her bus costs. Then a pair of headphones caught her eye at {g(hp)}. Soren slid the pencil across the table. Nia did the maths: {g(hp)} ÷ ₹162.50 ≈ <strong>15.4 hours</strong> of tutoring. "That's almost a whole month of tutoring," she said, and went very quiet. (What she decided is in Sunday's quiz.)</p>
<h2>How the game works</h2>
<p>Pick any price, from a snack to a gadget. Then turn it into something a child can feel: hours of work, weeks of pocket money or number of chores. The price stops being "just a number" and becomes a piece of their own time.</p>
<p>The aim is not to say no to everything. Some things are worth 15 hours. The aim is to make the choice on purpose.</p>
<h2>Try it at home (age tips)</h2>
<ul>
<li><strong>Ages 5–8:</strong> use stars or stickers for small chores. "This toy is 6 stars. How many days of helping is that?" Keep it light and visual.</li>
<li><strong>Ages 9–12:</strong> use weekly pocket money. With {g(pm)} a week, a {g(toy)} toy is {weeks_t} weeks of pocket money. Ask: would you still choose it if you had to wait {weeks_t} weeks?</li>
<li><strong>Ages 13+:</strong> use real hours. If a teen earns from tutoring, art or a weekend job, work out their hourly rate after costs (like Nia's bus fare), then price their wish list in hours. A {g(shoes)} pair of shoes at ₹162.50 an hour is exactly 12 hours.</li>
</ul>
<h2>Tips for grown-ups</h2>
<ul>
<li>Play it about your own spending too. Children copy what you do more than what you say.</li>
<li>Never use it to shame a wish. "That's a lot of hours" is fine; "that's a waste" is not.</li>
<li>Let them keep the final say on their own money. The lesson sticks when the choice is theirs.</li>
<li>Talk about costs of earning, like travel. Nia's real hourly rate was lower than it first looked because of the bus.</li>
</ul>
<p>Mr. Hoot likes to say: "A price tag tells you what something costs. Hours tell you what it costs <em>you</em>."</p>
<p>More family money games are waiting in <a href="https://moneyviel.com/money-tools/kids/">MoneyViel for Kids</a>.</p>
<p><em>{CUR}</em></p>""",
 small_step='At dinner tonight, pick one thing someone wants and price it in hours or weeks of pocket money together.',
 jetpack_message=f"How many HOURS does YOUR next buy cost? ⏳\n\nNia earns about ₹162.50 an hour tutoring, after bus fares. Headphones at {g(hp)}? About 15.4 hours. Almost a month of tutoring.\n\nA 10-minute family game: price wants in hours or weeks of pocket money.\n\nWould YOUR kids still want it? 👇\n\n#MoneyViel #PersonalFinance #KidsAndMoney #FamilyMoney",
 x_caption=f"Family game: turn prices into hours. Nia earns ~₹162.50/hour tutoring; headphones at {g(hp)} = ~15.4 hours, almost a month of tutoring. Try it with your kids using pocket money weeks. #MoneyViel #PersonalFinance",
 linkedin_hook='One question changes how children see prices: "How many hours is that?"',
 linkedin_bullets=['Turn prices into hours of work or weeks of pocket money.', f'At ₹162.50 an hour, {g(hp)} headphones are about 15.4 hours.', 'Count the costs of earning (like travel) to find the real hourly rate.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #KidsAndMoney',
 yt_title="Teach Kids About Money: The 'Price It in Hours' Game #MoneyViel #shorts",
 yt_desc_hook=f'Teach kids about money with one question: how many hours is that? Nia prices {g(hp)} headphones in hours of tutoring. Two real parent choices.',
 tool_name='family money games for kids', tool_path='moneyviel.com/money-tools/kids',
 yt_hashtags='#KidsAndMoney #FamilyMoney',
 yt_tags='teach kids about money, money lessons for kids, value of money for kids, teens and money, pocket money tips, needs vs wants for kids, family money talk',
 featured=dict(title="The 'Price It in Hours' Game", emoji='⏳', badge='FAMILY MONEY', lines="The Viels'|'Price It in Hours' Game"),
 pinned_question='Your teen wants something pricey. Do YOU price it in hours, or just say yes/no? 👇',
 theme='family money tools',
 short=dict(format='thisorthat', label='FAMILY MONEY', hook=dict(text=f'{g(hp)} headphones = how many hours?', emoji='⏳'), promise='Two real parent choices',
  promise_sub='No wrong answers. Just YOU ✋',
  scenes=[dict(type='thisorthat', open=True, q='Your teen earns ₹162.50 an hour. The buy is about 15 hours.', a=dict(e='🛒', title='Let them buy it', lines=['Their money, their call'], result='They own it'),
               b=dict(e='⏳', title='Suggest a 7-day wait', lines=['Then decide again'], result='A calmer choice'), answer='a', why='Both teach. The hours make the choice real.'),
          dict(type='thisorthat', open=True, q='Your 8-year-old wants a toy.', a=dict(e='⭐', title='Price it in chores', lines=['"That\'s 6 stars"'], result='They feel the cost'),
               b=dict(e='🗓️', title='Price it in weeks', lines=['"That\'s 3 weeks"'], result='They learn to wait'), answer='a', why='Both work. Pick what your child understands.')],
  end=dict(emoji='⏳', lines=['Price it in hours. Choose on purpose.'], cta='Comment A or B 👇')),
 mv_tldr=['Turn any price into hours of work or weeks of pocket money.', f'At ₹162.50 an hour, {g(hp)} is about 15.4 hours.', 'Little ones: stars. Middle: weeks. Teens: real hours.', 'Count earning costs like travel for the real rate.'],
 mv_try='Price one family wish in hours or pocket-money weeks at dinner tonight.',
 mv_quiz=[{'q': f'Nia earns ₹162.50 an hour. About how many hours are {g(hp)} headphones?', 'o': ['5 hours', 'About 15.4 hours', '25 hours'], 'a': 1, 'why': f'{g(hp)} ÷ 162.50 ≈ 15.4 hours.'},
          {'q': f'With {g(pm)} pocket money a week, how many weeks is a {g(toy)} toy?', 'o': ['2 weeks', '3 weeks', '9 weeks'], 'a': 1, 'why': f'{g(toy)} ÷ {g(pm)} = 3 weeks.'}],
 quora_title='How do you teach teenagers the value of money?',
 quora_lines=['In a Mr. Hoot story, Grandpa Soren asks one question: "How many hours is that?"', f'Nia earns about ₹162.50 an hour tutoring after bus fares, so {g(hp)} headphones are about 15.4 hours.', 'Younger children can use stars for chores or weeks of pocket money instead.', 'The aim is not to say no, but to make each choice on purpose.'],
 checks=c3))

# ---------------- Sun 27 Dec: Quiz: Nia's First Earnings (saga finale tie-in; post 20:15 after the 20:00 finale pin) ----------------
tut = 2 * 1500; cards = 40 * 50; earned = tut + cards; assert (tut, cards, earned) == (3000, 2000, 5000)
bus_c = 400; paint = 600; costs = bus_c + paint; real = earned - costs; assert real == 4000
t_rate = (tut - bus_c) / 16; c_rate = (cards - paint) / 10; assert t_rate == 162.5 and c_rate == 140
cush, lap, gifts, fun_p = 1200, 1200, 400, 1200; assert cush + lap + gifts + fun_p == real
pcts = [x * 100 // real for x in (cush, lap, gifts, fun_p)]; assert pcts == [30, 30, 10, 30]
was, now = 2499, 1999; off = was - now; assert off == 500; off_pct = round(off * 100 / was); assert off_pct == 20
short_by = now - fun_p; assert short_by == 799
jan = 1500
c4 = [{'claim': 'Earned', 'computed': f'2 × {g(1500)} + 40 × {g(50)} = {g(earned)}'},
      {'claim': 'Real earnings after costs', 'computed': f'{g(earned)} − ({g(bus_c)} + {g(paint)}) = {g(real)}'},
      {'claim': 'Hourly', 'computed': f'tutoring ({g(tut)} − {g(bus_c)}) ÷ 16 = ₹162.50; cards ({g(cards)} − {g(paint)}) ÷ 10 = ₹140'},
      {'claim': 'Four pots', 'computed': f'1,200 + 1,200 + 400 + 1,200 = {g(real)} (30/30/10/30%)'},
      {'claim': 'Sale', 'computed': f'{g(was)} − {g(now)} = {g(off)} (≈{off_pct}%); short {g(now)} − {g(fun_p)} = {g(short_by)}'}]
ITEMS.append(dict(
 date='2026-12-27', weekday='Sunday', category=38, kind='quiz', time='20:15',
 title="Quiz: 3 Questions on Nia's First Earnings", slug='quiz-3-questions-first-earnings',
 excerpt="Nia's first ₹5,000: what did she really earn, what was her time worth, and what did a 'today only' sale test? 3 questions.",
 content_html=f"""<p>This week, in Mr. Hoot's money story on Pinterest, Nia Viel earned her first money: {g(earned)} from a month of maths tutoring for two neighbours' children ({g(1500)} each) and 40 hand-painted cards at a year-end market ({g(50)} each). Here is the whole story in three quick questions. Can you get 3 out of 3?</p>
<h2>Question 1: What did Nia really earn?</h2>
<p>Bus fares to tutoring cost {g(bus_c)}. Paint and card paper cost {g(paint)}. Both came out of her pocket money first. What were her real earnings?</p>
<p>A. {g(earned)}<br>B. {g(real)}<br>C. {g(4600)}</p>
<h2>Question 2: What was an hour of tutoring worth?</h2>
<p>Tutoring paid {g(tut)} for 16 hours, and the bus cost {g(bus_c)}. What did she earn per hour, after the bus?</p>
<p>A. ₹187.50<br>B. ₹162.50<br>C. ₹140</p>
<h2>Question 3: The "today only" sale</h2>
<p>Nia split her {g(real)} into four pots before spending: {g(cush)} for slower months (one tutoring family moves away in January, so tutoring drops to {g(jan)} a month), {g(lap)} towards her college laptop, {g(gifts)} for gifts and {g(fun_p)} for fun. Then her headphones dropped from {g(was)} to {g(now)}, "today only". How much short was her fun pot?</p>
<p>A. {g(500)}<br>B. {g(799)}<br>C. {g(1299)}</p>
<h2>Answers</h2>
<ol>
<li><strong>B, {g(real)}.</strong> {g(earned)} − {g(bus_c)} − {g(paint)} = {g(real)}. Earnings are what is left after the costs of earning.</li>
<li><strong>B, ₹162.50.</strong> ({g(tut)} − {g(bus_c)}) ÷ 16 = ₹162.50. Her cards worked out to ₹140 an hour: ({g(cards)} − {g(paint)}) ÷ 10.</li>
<li><strong>B, {g(short_by)}.</strong> {g(now)} − {g(fun_p)} = {g(short_by)}. She could have borrowed it from her own slow-months pot to save {g(off)} (about {off_pct}% off). She chose to wait until her fun pot could pay, so the cushion stayed full for January.</li>
</ol>
<h2>What Nia learned</h2>
<p>Mr. Hoot's three lessons from the story: count earnings after costs; plan on your smaller months, not your best one; split before you spend. And Nia added her own: "Never trust a countdown clock."</p>
<p>Check your full money health in two minutes with the free <a href="https://moneyviel.com/money-tools/money-health-report/">Money Health Report</a>.</p>
<p><strong>Quote of the week:</strong> "The first money you earn teaches you the most, if you count it twice."</p>
<p><em>{CUR}</em></p>""",
 small_step='If you earn anything on the side, write down what it cost you to earn it this month, and work out your real hourly rate.',
 jetpack_message=f"Your first {g(earned)}… is it really {g(earned)}? 🖌️\n\nNia's bus and paint cost {g(costs)}. Real earnings: {g(real)}. Tutoring: ₹162.50 an hour. Then a 'today only' sale tested her four pots.\n\n3 questions from Nia's story. Can YOU get 3/3? 👇\n\n#MoneyViel #PersonalFinance #MoneyQuiz #FirstSalary",
 x_caption=f"Nia earned {g(earned)}. After bus + paint ({g(costs)}), the real number was {g(real)}. Tutoring alone: ₹162.50 an hour. Then a 'today only' sale. 3 quick questions from her story. #MoneyViel #PersonalFinance",
 linkedin_hook=f'A first {g(earned)} is rarely {g(earned)}. Nia\'s story in three questions.',
 linkedin_bullets=[f'Count earnings after costs: {g(earned)} − {g(costs)} = {g(real)}.', 'Plan on your smaller months when income is new and uneven.', 'Split before you spend: slow months, goals, gifts and fun.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #FirstSalary',
 yt_title='First Earnings Money Quiz: Can YOU Get 2/2? #MoneyViel #shorts',
 yt_desc_hook=f'A first earnings money quiz from Nia\'s story: {g(earned)} earned, {g(costs)} in costs, then a "today only" sale. Two questions and one big choice.',
 tool_name='Money Health Report', tool_path='moneyviel.com/money-tools/money-health-report',
 yt_hashtags='#FirstSalary #MoneyQuiz',
 yt_tags='first earnings money plan, money quiz, teen money tips, side income after costs, how to split your first salary, money tips for students, save or spend',
 featured=dict(title="3 Questions on Nia's First Earnings", emoji='🖌️', badge='QUIZ', lines="3 Questions on|Nia's First Earnings"),
 pinned_question='First earnings: split it, save it all, or spend some and learn? What would YOU do? 👇',
 theme='salary and budgeting',
 short=dict(format='quiz', label='QUIZ', hook=dict(text=f'Nia earned {g(earned)}. Is it really {g(earned)}?', emoji='🖌️'), promise='2 questions + 1 big choice',
  scenes=[dict(type='question', q=f'Earned {g(earned)}. Bus and paint cost {g(costs)}. Real earnings?', options=[dict(t=g(earned), e='💸'), dict(t=g(real), e='💸'), dict(t=g(4600), e='💸')], answer=1, why=f'{g(earned)} − {g(costs)} = {g(real)}.'),
          dict(type='question', q=f'Headphones {g(now)}. Fun pot {g(fun_p)}. Short by?', options=[dict(t=g(500), e='🎧'), dict(t=g(799), e='🎧'), dict(t=g(1299), e='🎧')], answer=1, why=f'{g(now)} − {g(fun_p)} = {g(short_by)}.'),
          dict(type='question', open=True, q=f'Sale ends tonight. Borrow {g(short_by)} from savings?', options=[dict(t='Yes, save the ₹500', e='🛒'), dict(t='No, wait for fun pot', e='⏳')],
               answer=1, why='Both can work. Waiting keeps January safe.')],
  end=dict(lines=['2/2? Money-smart 💪', '1/2? Almost there', '0/2? Watch again'], cta='Comment your score 👇')),
 mv_tldr=[f'Count earnings after costs: {g(earned)} − {g(costs)} = {g(real)}.', 'Work out your real hourly rate: tutoring ₹162.50, cards ₹140.', 'New income is uneven: plan on your smaller months.', 'Split before you spend; a "today only" sale can wait.'],
 mv_try='Write what it cost you to earn your last income, and find your real hourly rate.',
 mv_quiz=[{'q': f'Nia earned {g(earned)}; bus and paint cost {g(costs)}. What were her real earnings?', 'o': [g(earned), g(real), g(4600)], 'a': 1, 'why': f'{g(earned)} − {g(costs)} = {g(real)}.'},
          {'q': f'Headphones cost {g(now)} and her fun pot holds {g(fun_p)}. How much short is she?', 'o': [g(500), g(799), g(1299)], 'a': 1, 'why': f'{g(now)} − {g(fun_p)} = {g(short_by)}.'}],
 quora_title="What should a teenager do with their first earnings?",
 quora_lines=[f'In this Mr. Hoot story, Nia earns {g(earned)} from tutoring and painted cards.', f'After bus fares and paint ({g(costs)}), her real earnings are {g(real)}; tutoring alone works out to about ₹162.50 an hour.', f'She splits it into four pots: {g(cush)} for slow months, {g(lap)} for her laptop, {g(gifts)} for gifts, {g(fun_p)} for fun.', 'A "today only" sale tested the plan; she waited, and January stayed safe.'],
 checks=c4))

# ---------------- Mon 28 Dec: Myth or Fact: Clear all debt before you save anything ----------------
card = 20000; mrate = 3; m_int = card * mrate // 100; assert m_int == 600
y_rate = round(((1 + mrate / 100) ** 12 - 1) * 100, 1); assert y_rate == 42.6
starter = 10000; surprise = 8000
c5 = [{'claim': 'Card interest per month at assumed 3%', 'computed': f'{r(card)} × 3% = {r(m_int)}'},
      {'claim': '3% a month compounded over a year', 'computed': f'1.03^12 − 1 = {y_rate}%'},
      {'claim': 'Starter buffer vs surprise', 'computed': f'{r(surprise)} surprise covered by a {r(starter)} buffer'}]
ITEMS.append(dict(
 date='2026-12-28', weekday='Monday', category=66, kind='myth',
 title='Myth or Fact: Clear All Debt Before You Save Anything', slug='myth-or-fact-clear-debt-before-saving',
 excerpt='Partly true. Costly debt should be cleared fast, but a small emergency buffer first stops the next surprise from going straight back on the card.',
 content_html=f"""<p><strong>Verdict: Partly true.</strong> Clearing costly debt, like a credit card balance, is usually the best "return" you can get. But saving <em>nothing</em> until every rupee of debt is gone often backfires: the next surprise bill goes straight back on the card. Most people do better with a small emergency buffer first, then an all-out attack on costly debt.</p>
<p>The order matters more than the rule. Here is why, with numbers.</p>
<h2>Why the myth sounds right</h2>
<p>Costly debt grows fast. Say you carry {r(card)} on a credit card that charges about {mrate}% a month. This rate is an assumption for learning; check your own statement. That is {r(m_int)} of interest in one month. Over a year, {mrate}% a month compounds to about <strong>{y_rate}%</strong>. Very few savings options come close, so paying this off first makes sense.</p>
<h2>Where it goes wrong</h2>
<p>Imagine you put every spare rupee into the card and keep no savings at all. Then the scooter needs a {r(surprise)} repair. With no buffer, the repair goes on the card, and you are back where you started, sometimes worse.</p>
<p>Now imagine you first kept a small buffer of {r(starter)} aside, while paying more than the minimum on the card and putting no new spending on it. The {r(surprise)} repair comes out of the buffer. The card balance keeps shrinking. You refill the buffer, and carry on.</p>
<h2>What to do instead</h2>
<ul>
<li><strong>Step 1: a starter buffer.</strong> Set aside a small fixed amount, such as {r(starter)} or about one month of essential costs, while paying at least the minimum due on all debts. Never miss a payment.</li>
<li><strong>Step 2: attack costly debt.</strong> Put every spare rupee on the highest-interest debt first (credit cards, personal loans from apps), until it is gone. Stop using the card for new spends while you clear it.</li>
<li><strong>Step 3: build the full emergency fund.</strong> Grow the buffer to 3–6 months of essential costs, then start saving for goals. Cheaper, longer loans (like a home loan) can run alongside.</li>
</ul>
<h2>Two common questions</h2>
<p><strong>What about a home loan or an education loan?</strong> These are usually much cheaper and longer than card debt. Most people keep paying them as scheduled while they build savings; they don't need to be cleared before you save.</p>
<p><strong>How big should the starter buffer be?</strong> Big enough to cover a typical surprise in your life, like a repair or a doctor's visit, but small enough that it doesn't slow down the debt plan for months. Once the costly debt is gone, grow it into a full emergency fund.</p>
<p>If debt feels heavy, or lenders are calling, speak to your bank about a repayment plan, or to a qualified financial counsellor. For a decision this size, a qualified financial adviser can look at your whole picture.</p>
<p>See which debt to clear first with the free <a href="https://moneyviel.com/money-tools/debt-payoff-planner/">Debt Payoff Planner</a>.</p>""",
 small_step='Write down every debt you have with its interest rate, and circle the costliest one.',
 jetpack_message=f"Should YOU save nothing until every debt is gone? 💳\n\nPartly true. A {r(card)} card at an assumed {mrate}% a month costs {r(m_int)} in interest a month (~{y_rate}% a year), so clear it fast.\n\nBut keep a small buffer first, or the next {r(surprise)} surprise goes straight back on the card.\n\nBuffer first or debt first: what's YOUR plan? 👇\n\n#MoneyViel #PersonalFinance #DebtFree #EmergencyFund",
 x_caption=f"Myth: clear all debt before saving anything. Partly true. A card at an assumed {mrate}%/month ≈ {y_rate}%/yr: clear it fast. But keep a small buffer first, or the next surprise goes back on the card. #MoneyViel #PersonalFinance",
 linkedin_hook='"Save nothing until every debt is gone" sounds disciplined. It often backfires.',
 linkedin_bullets=[f'A card at an assumed {mrate}% a month compounds to about {y_rate}% a year: clear it fast.', 'With zero savings, the next surprise bill goes straight back on the card.', 'Order: small buffer, then costly debt, then the full emergency fund.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #DebtFree',
 yt_title='Pay Off Debt or Save First? The Order That Works #MoneyViel #shorts',
 yt_desc_hook=f'Pay off debt or save first? A {r(card)} card at an assumed {mrate}% a month vs a small emergency buffer. Two real choices.',
 tool_name='Debt Payoff Planner', tool_path='moneyviel.com/money-tools/debt-payoff-planner',
 yt_hashtags='#DebtFree #EmergencyFund',
 yt_tags='pay off debt or save first, debt vs emergency fund, credit card debt, how to get out of debt, emergency fund first, debt payoff plan, saving while in debt',
 featured=dict(title='Clear All Debt Before You Save?', emoji='💳', badge='MYTH OR FACT', lines='Clear All Debt|Before You Save Anything?'),
 pinned_question=f'A {r(surprise)} repair tomorrow: would YOUR plan cover it without a card? 👇',
 theme='everyday money fixes',
 short=dict(format='thisorthat', label='MYTH OR FACT', hook=dict(text=f'YOU owe {r(card)} on a card. Save nothing first?', emoji='💳'), promise='See the order that works',
  scenes=[dict(type='thisorthat', q=f'A {r(surprise)} repair hits. Which plan copes?', a=dict(e='💳', title='All spare cash to card', lines=['No savings at all'], result='Repair goes on card'),
               b=dict(e='🛟', title=f'{r(starter)} buffer first', lines=['Then attack the card'], result='Buffer pays repair'), answer='b', why='The buffer stops new debt. Then clear the card.'),
          dict(type='thisorthat', open=True, q='Buffer is ready. Next spare rupee goes to…', a=dict(e='💳', title='Costly card debt', lines=['~3% a month (assumed)'], result='Interest falls fast'),
               b=dict(e='🛟', title='Bigger emergency fund', lines=['Feel safer first'], result='More cushion'), answer='a', why='Both protect you. Costly debt usually goes first.')],
  end=dict(emoji='💳', lines=['Buffer, then debt, then savings.'], cta='Comment A or B 👇')),
 mv_tldr=['Partly true: clear costly debt fast, but not with zero savings.', f'A card at an assumed {mrate}% a month ≈ {y_rate}% a year.', 'A small buffer stops the next surprise going on the card.', 'Order: buffer, costly debt, full emergency fund.'],
 mv_try='List your debts with their interest rates and circle the costliest.',
 mv_quiz=[{'q': f'A {r(card)} card balance at an assumed {mrate}% a month. Interest in one month?', 'o': [r(60), r(m_int), r(6000)], 'a': 1, 'why': f'{r(card)} × {mrate}% = {r(m_int)}.'},
          {'q': 'Why keep a small buffer while paying off a card?', 'o': ['It earns more than the card costs', 'So the next surprise does not go back on the card', 'Banks require it'], 'a': 1, 'why': 'Without a buffer, surprises turn into new debt.'}],
 quora_title='Should I pay off all my debt before saving anything?',
 quora_lines=['Partly. Costly debt like a credit card should go fast, but not with zero savings.', f'A card at an assumed {mrate}% a month costs about {y_rate}% a year, so it is expensive to keep.', f'Yet without a small buffer (say {r(starter)}), the next {r(surprise)} repair goes straight back on the card.', 'Order: small buffer, then costly debt, then the full emergency fund.'],
 checks=c5))

# ---------------- Tue 29 Dec: Story: Victor's gym membership (cast) ----------------
yearly = 18000; monthly = 2000; full_m = monthly * 12; assert full_m == 24000
disc = (full_m - yearly) * 100 // full_m; assert disc == 25
visits = 9; per_visit = yearly // visits; assert per_visit == 2000
went_months = 2; if_monthly = monthly * went_months; assert if_monthly == 4000; lost = yearly - if_monthly; assert lost == 14000
breakeven = yearly / monthly; assert breakeven == 9
trial = monthly * 3; assert trial == 6000
c6 = [{'claim': 'Monthly for a year', 'computed': f'{g(monthly)} × 12 = {g(full_m)}'},
      {'claim': 'Yearly discount', 'computed': f'({g(full_m)} − {g(yearly)}) ÷ {g(full_m)} = {disc}%'},
      {'claim': 'Cost per visit', 'computed': f'{g(yearly)} ÷ {visits} = {g(per_visit)}'},
      {'claim': 'If he had paid monthly for the 2 months he went', 'computed': f'{g(monthly)} × 2 = {g(if_monthly)}; difference {g(lost)}'},
      {'claim': 'Break-even months', 'computed': f'{g(yearly)} ÷ {g(monthly)} = {breakeven:.0f} months'},
      {'claim': '3-month trial', 'computed': f'{g(monthly)} × 3 = {g(trial)}'}]
ITEMS.append(dict(
 date='2026-12-29', weekday='Tuesday', category=66, kind='story',
 title="Story: Victor's ₹18,000 Gym Membership", slug='story-victor-gym-membership',
 excerpt='Victor paid for a year of gym upfront to save 25%. He went 9 times. A New Year story about discounts that only count if you use them.',
 content_html=f"""<p><em>From Mr. Hoot's Money Stories.</em></p>
<p>Last January, Victor Viel walked into a gym full of New Year energy. The monthly plan was {g(monthly)}. The yearly plan was {g(yearly)}, paid upfront. "That's {disc}% off," said the person at the desk. Victor did the maths: {g(monthly)} × 12 = {g(full_m)}. A {g(full_m - yearly)} saving. He paid on the spot.</p>
<p>He went 6 times in January and 3 times in February. Then work got busy, the wedding planning began, and the gym card lived in his wallet for the rest of the year.</p>
<h2>The turning point</h2>
<p>This December, Mira found the renewal email. "It auto-renews on 2 January," she said. "How many times did you go?"</p>
<p>Victor counted. Nine. "So each visit cost you {g(yearly)} ÷ 9 = {g(per_visit)}," said Mira, gently. "If you'd paid monthly for the two months you actually went, it would have cost {g(if_monthly)}."</p>
<p>That was {g(lost)} more than he needed to spend. The {disc}% discount only counted if he kept going. Mr. Hoot has seen this one many times: "The yearly plan rewards the person you plan to be. The monthly plan charges the person you are."</p>
<h2>The lesson</h2>
<p>A yearly plan is cheaper only if you use it. Here, it only breaks even at {breakeven:.0f} months of use and wins after that ({g(yearly)} ÷ {g(monthly)}). Before he knew his real habit, monthly was the safer bet.</p>
<p>So this year Victor turned off the auto-renewal and made a new rule with Mira: <strong>pay monthly for the first 3 months</strong> ({g(trial)}). If he is still going regularly in April, then the yearly plan makes sense. Mira added a second rule: one shared calendar reminder before every renewal date in the house.</p>
<p>Ronnie, listening from the sofa, checked his own phone and found two app subscriptions he had forgotten about. "I'm not saying anything," he said, cancelling both. Nia just laughed.</p>
<h2>Mr. Hoot's 3 lessons</h2>
<ul><li><strong>A discount only counts if you use what you paid for.</strong> Divide the price by real uses, not planned ones.</li><li><strong>Test the habit before you prepay.</strong> A few months at the monthly price is cheap insurance.</li><li><strong>Decide before the renewal date, not after.</strong> Put every auto-renewal in a shared calendar.</li></ul>
<h2>Try this today</h2>
<p>Look at your phone, email and statements for anything you paid for yearly or set to auto-renew: apps, memberships, plans. For each one, ask: how many times did I actually use it this year? Then decide before the renewal date, not after. Three quick questions help: Did I use it at least as often as I planned? Would I buy it again today at this price? Is there a monthly option I can try first?</p>
<p>Want to test money choices like this before you make them? Try the free <a href="https://moneyviel.com/money-tools/life-simulator/">Money Life Simulator</a>.</p>
<p><em>{CUR}</em></p>""",
 small_step='Find one auto-renewal in your email or statements and set a reminder a week before its date.',
 jetpack_message=f"Did YOUR New Year plan last past February? 🏋️\n\nVictor paid {g(yearly)} upfront for a year of gym ({disc}% off). He went 9 times: {g(per_visit)} a visit. Monthly for the 2 months he went: {g(if_monthly)}.\n\nThe discount only counts if you use it.\n\nYearly or monthly: what do YOU pick? 👇\n\n#MoneyViel #PersonalFinance #NewYearGoals #MoneyTips",
 x_caption=f"Victor paid {g(yearly)} upfront for a gym year ({disc}% off). Went 9 times: {g(per_visit)} a visit. Monthly would have cost {g(if_monthly)}. Pay monthly for 3 months first, then decide. #MoneyViel #PersonalFinance",
 linkedin_hook='A 25% discount is worth nothing if you stop using what you paid for.',
 linkedin_bullets=[f'{g(yearly)} upfront vs {g(monthly)} a month: yearly wins only after {breakeven:.0f} months of use.', f'Victor went 9 times: {g(per_visit)} a visit.', 'Rule: pay monthly for 3 months, then switch to yearly if the habit sticks.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #NewYearGoals',
 yt_title='Gym Membership Yearly or Monthly? Victor Found Out #MoneyViel #shorts',
 yt_desc_hook=f'Gym membership yearly or monthly? Victor paid {g(yearly)} upfront for {disc}% off, then went 9 times. Spot the costly line, then make your choice.',
 tool_name='Money Life Simulator', tool_path='moneyviel.com/money-tools/life-simulator',
 yt_hashtags='#NewYearGoals #MoneyTips',
 yt_tags='gym membership yearly or monthly, new year resolution money, annual vs monthly plan, auto renewal subscriptions, is yearly plan worth it, money mistakes, saving money tips',
 featured=dict(title="Victor's ₹18,000 Gym Membership", emoji='🏋️', badge='STORY', lines="Victor's ₹18,000|Gym Membership"),
 pinned_question='New Year plan: pay yearly to stay committed, or monthly to stay flexible? What do YOU do? 👇',
 theme='everyday money fixes',
 short=dict(format='spot', label='STORY', hook=dict(text=f'Victor paid {g(yearly)} for a gym year. Then…', emoji='🏋️'), promise='Spot the costly line',
  scenes=[dict(type='spot', title="Victor's gym year", q='Which line made each visit so costly?', lines=[dict(t=f'Yearly plan, {disc}% off', v=g(yearly)), dict(t='Visits all year', v='9'), dict(t='Auto-renews 2 Jan', v='On'), dict(t='Monthly price', v=g(monthly))],
               answer=1, why=f'9 visits made it {g(per_visit)} a visit.'),
          dict(type='question', open=True, q='YOUR New Year plan: pay how?', options=[dict(t='Yearly, stay committed', e='📅'), dict(t='Monthly for 3 months', e='🗓️')],
               answer=1, why='Both can work. Yearly wins only if you keep going.')],
  end=dict(lines=['A discount counts only if you use it 💡', 'Check one auto-renewal today'], cta='Comment A or B 👇')),
 mv_tldr=[f'Victor paid {g(yearly)} upfront for {disc}% off, then went 9 times.', f'That is {g(per_visit)} a visit; monthly would have cost {g(if_monthly)}.', f'Yearly only pays off if you keep going {breakeven:.0f}+ months.', 'Pay monthly for 3 months first, then decide.'],
 mv_try='Find one auto-renewal and set a reminder a week before it.',
 mv_quiz=[{'q': f'{g(yearly)} for a year, used 9 times. Cost per visit?', 'o': [g(1500), g(per_visit), g(900)], 'a': 1, 'why': f'{g(yearly)} ÷ 9 = {g(per_visit)}.'},
          {'q': f'Yearly {g(yearly)} vs {g(monthly)} a month. At how many months of use do both cost the same?', 'o': ['3', str(int(breakeven)), '12'], 'a': 1, 'why': f'{g(yearly)} ÷ {g(monthly)} = 9 months.'}],
 quora_title='Is a yearly gym membership worth it compared to monthly?',
 quora_lines=[f'In a Mr. Hoot story, Victor pays {g(yearly)} upfront for a gym year, {disc}% off the {g(full_m)} monthly total.', f'He goes 9 times all year: {g(per_visit)} a visit. Paying monthly for the 2 months he went would have cost {g(if_monthly)}.', f'Yearly only pays off if you keep going {breakeven:.0f} months or more.', 'His new rule: pay monthly for 3 months, then switch if the habit sticks.'],
 checks=c6))

# ---------------- Wed 30 Dec: guide: How to set money goals for 2027 ----------------
ef_goal, ef_m = 60000, 12; ef_pm = ef_goal // ef_m; assert ef_pm == 5000
tr_goal, tr_m = 24000, 10; tr_pm = tr_goal // tr_m; assert tr_pm == 2400
lp_goal, lp_m = 45000, 15; lp_pm = lp_goal // lp_m; assert lp_pm == 3000
tot = ef_pm + tr_pm + lp_pm; assert tot == 10400
take = 40000; tot_pct = round(tot * 100 / take); assert tot_pct == 26
avail = 7000; ef_first = ef_pm; left = avail - ef_first; assert left == 2000
trip_late = tr_goal // left; assert trip_late == 12
c7 = [{'claim': 'Emergency fund monthly', 'computed': f'{r(ef_goal)} ÷ {ef_m} = {r(ef_pm)}'},
      {'claim': 'Trip monthly', 'computed': f'{r(tr_goal)} ÷ {tr_m} = {r(tr_pm)}'},
      {'claim': 'Laptop monthly', 'computed': f'{r(lp_goal)} ÷ {lp_m} = {r(lp_pm)}'},
      {'claim': 'Total and share of ₹40,000 take-home', 'computed': f'{r(ef_pm)} + {r(tr_pm)} + {r(lp_pm)} = {r(tot)} ≈ {tot_pct}%'},
      {'claim': 'If only ₹7,000 is available', 'computed': f'{r(avail)} − {r(ef_pm)} = {r(left)}; trip at {r(left)}/month takes {r(tr_goal)} ÷ {r(left)} = {trip_late} months'}]
ITEMS.append(dict(
 date='2026-12-30', weekday='Wednesday', category=38, kind='guide',
 title='How to Set Money Goals for 2027 (With Examples)', slug='set-money-goals-2027',
 excerpt='Give each goal an amount and a date, divide to get a monthly number, then rank goals so the total fits your pay. Emergency fund first.',
 content_html=f"""<p><strong>To set money goals that actually happen, give each goal three things: an amount, a deadline and a monthly number</strong> (amount ÷ months). Then add up the monthly numbers. If the total doesn't fit your pay, rank the goals and move the deadlines of the less urgent ones, rather than giving up on all of them.</p>
<p>"Save more in 2027" is a wish. "{r(ef_goal)} emergency fund by December 2027, {r(ef_pm)} a month" is a goal. Here's how to turn wishes into goals in about 30 minutes.</p>
<h2>Step 1: List your goals by time</h2>
<ul>
<li><strong>Short-term (within a year):</strong> emergency fund, a trip, a festival, a course fee.</li>
<li><strong>Medium-term (1–5 years):</strong> a laptop or two-wheeler in cash, a wedding, a home down payment.</li>
<li><strong>Long-term (5+ years):</strong> children's education, retirement.</li>
</ul>
<p>Write a rough price next to each one. If you don't know the price, look it up today; guesses are usually too low.</p>
<h2>Step 2: Turn each goal into a monthly number</h2>
<p>Here is a worked example for someone who takes home {r(take)} a month:</p>
<ul>
<li>Emergency fund (first target; grow it to 3–6 months of essentials later): {r(ef_goal)} in {ef_m} months = <strong>{r(ef_pm)}</strong> a month.</li>
<li>A family trip: {r(tr_goal)} in {tr_m} months = <strong>{r(tr_pm)}</strong> a month.</li>
<li>A new laptop in cash: {r(lp_goal)} in {lp_m} months = <strong>{r(lp_pm)}</strong> a month.</li>
</ul>
<p>Total: {r(ef_pm)} + {r(tr_pm)} + {r(lp_pm)} = <strong>{r(tot)}</strong> a month, about {tot_pct}% of take-home pay.</p>
<h2>Step 3: Make the total fit</h2>
<p>Suppose, after needs and a little fun, only {r(avail)} a month is realistic. Don't drop everything. Rank instead:</p>
<ol>
<li><strong>Emergency fund first</strong> ({r(ef_pm)}): it protects every other goal from the next surprise.</li>
<li><strong>Then the most time-sensitive goal.</strong> The remaining {r(left)} goes to the trip, which now takes {r(tr_goal)} ÷ {r(left)} = {trip_late} months instead of {tr_m}.</li>
<li><strong>Park the laptop goal</strong> until the emergency fund is full; then its {r(ef_pm)} a month moves across.</li>
</ol>
<p>Moving a date is not failing. It is planning.</p>
<h2>Step 4: Automate and give each goal a home</h2>
<p>Set an automatic transfer on salary day for each goal, ideally into a separate account or a recurring deposit, so goal money doesn't mix with spending money. Name each one ("Trip 2027") so you can see progress.</p>
<p>For long-term goals (5+ years), people often learn about market-linked options such as mutual funds. Any growth you plan with is only an assumption, not a promise, and values can fall as well as rise. For personal investment decisions, speak to a SEBI-registered investment adviser.</p>
<h2>Step 5: Check monthly, review in June</h2>
<p>Once a month, take two minutes to tick each goal. In June, review the plan: pay changes, prices change and goals change. Adjust the monthly numbers rather than abandoning the plan.</p>
<h2>Common mistakes to avoid</h2>
<ul>
<li><strong>Too many goals at once.</strong> Ten goals funded with {r(500)} each rarely finish. Two or three funded properly do.</li>
<li><strong>No price research.</strong> A guessed price is usually too low, so the goal "fails" even when you saved as planned.</li>
<li><strong>Forgetting yearly costs.</strong> Insurance renewals, school fees and festivals arrive every year. Treat them as goals too, with their own monthly numbers.</li>
<li><strong>Using the emergency fund for wants.</strong> If it pays for a sale, it isn't there for the real emergency.</li>
<li><strong>Quitting after one bad month.</strong> Skip a month if you must, then restart. A late goal is still a goal.</li>
</ul>
<h2>Your money goals checklist</h2>
<ol>
<li>List goals as short, medium and long term.</li>
<li>Write a real price and a deadline for each.</li>
<li>Divide to get a monthly number.</li>
<li>Add them up and compare with what you can really save.</li>
<li>Rank: emergency fund first, then the most time-sensitive goal.</li>
<li>Automate transfers on salary day into separate homes.</li>
<li>Tick monthly; review in June.</li>
</ol>
<h2>Quick answers</h2>
<p><strong>How many money goals should I have?</strong> Two or three at a time is easier to fund and track than ten.</p>
<p><strong>Should I save for goals if I have credit card debt?</strong> Usually keep a small buffer, clear costly debt next, then fund goals.</p>
<p><strong>What if my income is irregular?</strong> Plan the monthly numbers on a smaller month, and add extra in good months.</p>
<p>Plan any goal in seconds with the free <a href="https://moneyviel.com/money-tools/goal-planner/">Goal Planner</a>. You may also like <a href="https://moneyviel.com/learn/articles/save-for-festivals-without-debt/">How to Save for Festivals Without Debt</a> and <a href="https://moneyviel.com/learn/articles/monthly-budget-25000-salary/">How to Make a Monthly Budget on a ₹25,000 Salary</a>.</p>""",
 small_step='Write your top 3 money goals for 2027, each with a price and a month. Divide to get the monthly number.',
 jetpack_message=f"Is YOUR 2027 goal a wish or a plan? 🎯\n\nWish: \"save more\". Plan: {r(ef_goal)} emergency fund in {ef_m} months = {r(ef_pm)} a month.\n\nAdd up every goal's monthly number. Too high? Rank them and move dates, don't quit.\n\nWhat's YOUR #1 goal for 2027? 👇\n\n#MoneyViel #PersonalFinance #MoneyGoals #NewYear2027",
 x_caption=f"How to set money goals for 2027: amount + deadline + monthly number. {r(ef_goal)} in {ef_m} months = {r(ef_pm)}/month. Add them up; if too high, rank and move dates. Emergency fund first. #MoneyViel #PersonalFinance",
 linkedin_hook='"Save more in 2027" is a wish. A goal has an amount, a date and a monthly number.',
 linkedin_bullets=[f'{r(ef_goal)} in {ef_m} months = {r(ef_pm)} a month: divide every goal like this.', 'Add up the monthly numbers; if they don\'t fit, rank and move dates.', 'Emergency fund first, then automate each goal on salary day.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #MoneyGoals',
 yt_title='How to Set Money Goals for 2027: Guess the Monthly Number #MoneyViel #shorts',
 yt_desc_hook=f'How to set money goals for 2027: amount, deadline, monthly number. {r(ef_goal)} in {ef_m} months: guess the monthly amount, then make one real choice.',
 tool_name='Goal Planner', tool_path='moneyviel.com/money-tools/goal-planner',
 yt_hashtags='#MoneyGoals #NewYear2027',
 yt_tags='how to set money goals, financial goals for 2027, new year money goals, how to save for a goal, emergency fund goal, smart financial goals, goal based saving',
 featured=dict(title='How to Set Money Goals for 2027', emoji='🎯', badge='GUIDE', lines='How to Set|Money Goals for 2027'),
 pinned_question='Your #1 money goal for 2027, with a price and a month. What is it? 👇',
 theme='salary and budgeting',
 short=dict(format='guess', label='GUIDE', hook=dict(text=f'YOUR 2027 goal: {r(ef_goal)} in 12 months?', emoji='🎯'), promise='Guess the monthly number',
  scenes=[dict(type='guess', q=f'{r(ef_goal)} emergency fund in 12 months. Per month?', options=[r(2500), r(ef_pm), r(6000)], answer=1, value=ef_pm, prefix='₹',
                why='Amount ÷ months. Every goal gets one number.'),
          dict(type='question', open=True, q='Goals need more than YOU can save. You…', options=[dict(t='Move some deadlines', e='🗓️'), dict(t='Drop a goal for now', e='✂️')],
               answer=0, why='Both work. Emergency fund stays first.')],
  end=dict(lines=['Amount + date = monthly number 🎯', 'Save this for 1 January'], cta='Comment A or B 👇')),
 mv_tldr=['A goal = amount + deadline + monthly number.', f'{r(ef_goal)} in {ef_m} months = {r(ef_pm)} a month.', 'If the total is too high, rank goals and move dates.', 'Emergency fund first; automate on salary day.'],
 mv_try='Write 3 money goals for 2027 with a price and a month, and divide.',
 mv_quiz=[{'q': f'A {r(tr_goal)} trip in {tr_m} months. How much a month?', 'o': [r(2000), r(tr_pm), r(3000)], 'a': 1, 'why': f'{r(tr_goal)} ÷ {tr_m} = {r(tr_pm)}.'},
          {'q': 'Your goals need more each month than you can save. What is a good first step?', 'o': ['Give up on all goals', 'Rank them and move some deadlines', 'Borrow on a card'], 'a': 1, 'why': 'Ranking and moving dates keeps the plan alive.'}],
 quora_title='How do I set realistic money goals for the new year?',
 quora_lines=['Give each goal an amount, a deadline and a monthly number (amount ÷ months).', f'Example: {r(ef_goal)} emergency fund in {ef_m} months = {r(ef_pm)} a month.', 'Add up all monthly numbers; if the total is too high, rank goals and move deadlines.', 'Emergency fund first, then automate each goal on salary day.'],
 checks=c7))
if __name__ == '__main__':
    import re
    for it in ITEMS:
        assert len(it['excerpt']) <= 155, (it['date'], len(it['excerpt']))
        assert len(it['yt_title']) <= 100, it['yt_title']
        assert len(it['yt_title'].split(' #')[0]) <= 60, it['yt_title']
        assert len(it['title']) <= 60 or it['kind'] != 'guide', it['title']
        assert len(it['x_caption']) <= 270, (it['date'], len(it['x_caption']))
        assert len(it['yt_hashtags'].split()) == 2
        assert 5 <= len(it['yt_tags'].split(', ')) <= 8, it['yt_tags']
        for q in it['mv_quiz']: assert len(q['o']) == 3 and 0 <= q['a'] < 3
        assert len(it['mv_quiz']) == 2 and 3 <= len(it['mv_tldr']) <= 4
        for t in it['mv_tldr']: assert len(t) < 90, t
        assert any(sc.get('open') for sc in it['short']['scenes']), it['date']
        txt = re.sub('<[^>]+>', ' ', it['content_html'])
        assert 'guarantee' not in txt.lower(), it['date']
        if it['kind'] in ('story', 'family') or it['date'] == '2026-12-27':
            assert CUR in it['content_html']
            assert 'lakh' not in txt and 'crore' not in txt
        if it['kind'] == 'story': assert it['content_html'].startswith("<p><em>From Mr. Hoot's Money Stories.</em></p>")
        sp = it['short']
        for w in [sp['hook']['text']] + [sc.get('q', '') for sc in sp['scenes']] + [sc.get('why', '') for sc in sp['scenes']]:
            if len(w.split()) > 12: print('WARN >12 words:', it['date'], w)
        for sc in sp['scenes']:
            for o in sc.get('options', []):
                t = o['t'] if isinstance(o, dict) else o
                if len(t.split()) > 5: print('WARN option >5 words:', it['date'], t)
        json.dump(it['short'], open(os.path.join(H, f"short_{it['date']}.json"), 'w'), ensure_ascii=False, indent=1)
    json.dump(ITEMS, open(os.path.join(H, 'items.json'), 'w'), ensure_ascii=False, indent=1)
    for it in ITEMS:
        w = len(re.sub('<[^>]+>', ' ', it['content_html']).split())
        print(it['date'], it['kind'], it['short']['format'], w, 'words', len(it['x_caption']), 'x chars', it['title'])
