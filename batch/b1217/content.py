# Main batch 17-23 Dec 2026 (RUNBOOK sections 1, 2, 0m, 0q, 0r, 0u, 0v). Every number is computed here.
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

# ---------------- Thu 17 Dec: Money Word: Compound Interest ----------------
# Concept only. All rates are assumptions for learning.
P1 = 10000; rate = 8; yrs = 10
comp = P1 * (1 + rate / 100) ** yrs; simple = P1 + P1 * rate / 100 * yrs
comp_i = round(comp); assert comp_i == 21589 and simple == 18000
extra = comp_i - int(simple); assert extra == 3589
y1 = P1 * rate // 100; y10 = round(P1 * (1 + rate / 100) ** (yrs - 1) * rate / 100); assert y1 == 800 and y10 == 1599
card_m = 3; card_y = round(((1 + card_m / 100) ** 12 - 1) * 100, 1); assert card_y == 42.6
r72 = 72 // rate; assert r72 == 9
c1 = [{'claim': f'{r(P1)} at assumed {rate}% compounded yearly, {yrs} years', 'computed': f'{r(P1)} × 1.08^{yrs} = {r(comp_i)}'},
      {'claim': 'Simple interest, same rate and years', 'computed': f'{r(P1)} + {yrs} × {r(y1)} = {r(simple)}'},
      {'claim': 'Extra from compounding', 'computed': f'{r(comp_i)} − {r(simple)} = {r(extra)}'},
      {'claim': 'Interest in year 1 vs year 10', 'computed': f'{r(y1)} vs {r(P1)} × 1.08^9 × 8% = {r(y10)}'},
      {'claim': 'Card balance at about 3% a month, compounded, in a year', 'computed': f'1.03^12 − 1 = {card_y}%'},
      {'claim': 'Rule of 72 at 8%', 'computed': f'72 ÷ {rate} = {r72} years to roughly double'}]
ITEMS.append(dict(
 date='2026-12-17', weekday='Thursday', category=38, kind='word',
 title='Money Word: Compound Interest explained', slug='money-word-compound-interest',
 excerpt='Compound interest is interest earned on interest. Over time it makes savings grow faster, and unpaid debts grow faster too.',
 content_html=f"""<p><strong>Compound interest</strong> means you earn interest not only on the money you put in, but also on the interest it has already earned. Each year, the interest joins your money, and next year's interest is worked out on the bigger total.</p>
<p>That is why time matters so much. In the early years the difference looks tiny. Later it becomes the biggest part of the growth. And it works both ways: on savings it helps you, on an unpaid debt it works against you.</p>
<h2>A simple ₹ example</h2>
<p>Asha puts {r(P1)} aside and leaves it for {yrs} years. Let us assume it earns {rate}% a year. This rate is only an assumption for learning, not a promise of any return.</p>
<ul>
<li><strong>Simple interest</strong> (interest only on the first {r(P1)}): {r(y1)} every year, so {yrs} × {r(y1)} = {r(yrs * y1)} of interest. Total: <strong>{r(simple)}</strong>.</li>
<li><strong>Compound interest</strong> (interest on the growing total): {r(P1)} × 1.08 × 1.08 … ten times = <strong>{r(comp_i)}</strong>.</li>
</ul>
<p>Same money, same rate, same years. Compounding added {r(extra)} more, just by leaving the interest in. In year 1 the interest was {r(y1)}. In year 10 it was about {r(y10)}, almost double, because it was earned on a bigger pile.</p>
<p>A quick shortcut called the "rule of 72" gives a rough feel: divide 72 by the yearly rate to see about how many years it takes money to double. At an assumed {rate}%, 72 ÷ {rate} = about {r72} years. It is an estimate, not an exact answer.</p>
<h2>The other side: debt compounds too</h2>
<p>If a credit card bill is not paid in full, the unpaid amount can be charged interest of around {card_m}% a month, depending on the card. Next month, interest is charged on that interest too. Over a year, {card_m}% a month compounds to about <strong>{card_y}% a year</strong> (1.03 multiplied by itself 12 times, minus 1). That is compounding working against you, and it is why clearing costly debt is usually the first step before saving for the long term.</p>
<h2>A common mix-up</h2>
<p>Many people think compound interest is only for big investors. It is not. It works on any amount, and the most important ingredient is time, not size. A small amount left alone for many years can grow more than a bigger amount left for a short time.</p>
<p>Another mix-up: a "high rate" is not the same as a high return you can count on. Any return on investments can go up and down, and past growth does not promise future growth. Savings accounts and deposits pay a stated rate; market-linked investments do not promise one.</p>
<h2>Where you'll see it</h2>
<ul>
<li>Savings accounts and fixed deposits (interest added to your balance).</li>
<li>Long-term saving, such as a monthly SIP, where growth can build on growth over many years (with market ups and downs).</li>
<li>Credit cards, loans and late payments, where unpaid interest gets charged interest.</li>
</ul>
<p>See how monthly saving can grow over time with the free <a href="https://moneyviel.com/money-tools/sip-calculator/">SIP Calculator</a>, and see what a few years of delay can cost with <a href="https://moneyviel.com/money-tools/cost-of-waiting/">The Cost of Waiting</a>. More plain-English terms: <a href="https://moneyviel.com/money-words/">MoneyViel Money Words</a>. For personal investment decisions, speak to a SEBI-registered investment adviser.</p>""",
 small_step='Write down one debt you pay interest on and one saving that earns interest. Next to each, write whether compounding is working for you or against you.',
 jetpack_message=f"Is time working FOR you or AGAINST you? ⏳\n\n{r(P1)} at an assumed {rate}% for {yrs} years: simple interest gives {r(simple)}. Compound interest gives {r(comp_i)}. That's interest earning interest.\n\nBut an unpaid card at about {card_m}% a month compounds to ~{card_y}% a year.\n\nWhich side are YOU on? 👇\n\n#MoneyViel #PersonalFinance #CompoundInterest #MoneyWords",
 x_caption=f"Compound interest = interest on interest. {r(P1)} at an assumed {rate}% for {yrs} yrs: {r(simple)} simple vs {r(comp_i)} compound. It works on debt too: about {card_m}% a month on a card ≈ {card_y}% a year. #MoneyViel #PersonalFinance",
 linkedin_hook='Compound interest is the quiet force behind both long-term savings and runaway debt.',
 linkedin_bullets=[f'{r(P1)} at an assumed {rate}% for {yrs} years: {r(simple)} with simple interest, {r(comp_i)} with compounding.', 'Time matters more than size: the last years add the most.', f'An unpaid card at about {card_m}% a month compounds to about {card_y}% a year.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #CompoundInterest',
 yt_title='Compound Interest Explained: Guess the 10-Year Total #MoneyViel #shorts',
 yt_desc_hook=f'Compound interest explained simply: {r(P1)} at an assumed {rate}% for {yrs} years. Guess the total, then make one real choice.',
 tool_name='SIP Calculator', tool_path='moneyviel.com/money-tools/sip-calculator',
 yt_hashtags='#CompoundInterest #MoneyWords',
 yt_tags='compound interest explained, what is compound interest, compound interest in simple words, compound vs simple interest, rule of 72, money words, power of compounding',
 featured=dict(title='What Is Compound Interest?', emoji='⏳', badge='MONEY WORD', lines='What Is|Compound Interest?'),
 pinned_question='Spare money each month: prepay the loan, or save it? What would YOU do? 👇',
 theme='saving and investing basics',
 short=dict(format='guess', label='MONEY WORD', hook=dict(text='Can YOU guess what ₹10,000 becomes?', emoji='⏳'), promise='Guess the 10-year total',
  scenes=[dict(type='guess', q=f'{r(P1)} grows {rate}% a year (assumed). After {yrs} years?', options=[r(simple), r(comp_i), '₹80,000'], answer=1, value=comp_i, prefix='₹',
                why='Interest earns interest. Simple interest gives only ₹18,000.'),
          dict(type='question', open=True, q='Spare ₹2,000 a month. Prepay the home loan, or save?', options=[dict(t='Prepay the loan', e='🏠'), dict(t='Save it every month', e='🌱')],
               answer=0, why='Both use compounding: one cuts interest, one grows money.')],
  end=dict(lines=['Time is the secret ingredient ⏳', 'Save this for later'], cta='Comment A or B 👇')),
 mv_tldr=['Compound interest = interest earned on interest.', f'{r(P1)} at an assumed {rate}% for {yrs} yrs: {r(simple)} simple, {r(comp_i)} compound.', 'Time matters more than size: later years add the most.', f'Debt compounds too: ~{card_m}% a month on a card ≈ {card_y}% a year.'],
 mv_try='Write one debt and one saving you have. Next to each, write "for me" or "against me".',
 mv_quiz=[{'q': f'{r(P1)} earns an assumed {rate}% a year, compounded, for {yrs} years. About how much is it then?', 'o': [r(simple), r(comp_i), '₹80,000'], 'a': 1, 'why': f'Interest earns interest: {r(P1)} × 1.08^{yrs} ≈ {r(comp_i)}.'},
          {'q': f'An unpaid card balance is charged about {card_m}% a month. Roughly what is that over a year?', 'o': ['36%', f'About {card_y}%', '3%'], 'a': 1, 'why': f'Interest on interest: 1.03^12 − 1 ≈ {card_y}%.'}],
 quora_title='What is compound interest, in plain words?',
 quora_lines=['Compound interest means your interest starts earning interest too.', f'Example: {r(P1)} at an assumed {rate}% a year for {yrs} years becomes {r(comp_i)}, versus {r(simple)} with simple interest.', 'The later years add the most, so time matters more than the amount.', f'It works on debt too: about {card_m}% a month on an unpaid card is about {card_y}% a year.'],
 checks=c1))

# ---------------- Fri 18 Dec: Weekend Challenge: 52-week saving amount ----------------
step = 10; weeks = 52
total10 = sum(step * k for k in range(1, weeks + 1)); assert total10 == 13780
last10 = step * weeks; assert last10 == 520
flat = total10 // weeks; assert flat * weeks == total10 and flat == 265
step50 = 50; total50 = sum(step50 * k for k in range(1, weeks + 1)); assert total50 == 68900; last50 = step50 * weeks; assert last50 == 2600
step20 = 20; total20 = sum(step20 * k for k in range(1, weeks + 1)); assert total20 == 27560; last20 = step20 * weeks; assert last20 == 1040
dec_weeks = 4; dec_load10 = sum(step * k for k in range(weeks - dec_weeks + 1, weeks + 1)); assert dec_load10 == 2020
c2 = [{'claim': f'{step} rising by {step} each week for {weeks} weeks', 'computed': f'{step} × (1 + 2 + … + 52) = {step} × 1,378 = {r(total10)}'},
      {'claim': 'Last week amount (₹10 step)', 'computed': f'{step} × {weeks} = {r(last10)}'},
      {'claim': 'Same total, flat weekly amount', 'computed': f'{r(total10)} ÷ {weeks} = {r(flat)}'},
      {'claim': '₹20 step total / last week', 'computed': f'{r(total20)} / {r(last20)}'},
      {'claim': '₹50 step total / last week', 'computed': f'{r(total50)} / {r(last50)}'},
      {'claim': 'Last 4 weeks of the ₹10 version (December)', 'computed': f'490 + 500 + 510 + 520 = {r(dec_load10)}'}]
ITEMS.append(dict(
 date='2026-12-18', weekday='Friday', category=66, kind='challenge',
 title="Weekend Challenge: Pick Your 2027 52-Week Saving Amount", slug='weekend-challenge-52-week-saving-amount',
 excerpt=f'Pick one small weekly step this weekend: ₹10, rising by ₹10 a week, adds up to {r(total10)} in 2027. Choose an amount you can keep.',
 content_html=f"""<p>This weekend's challenge takes 20 minutes: <strong>choose your 2027 saving challenge amount</strong>, and get everything ready so week 1 starts on Friday, 1 January.</p>
<p>The popular "52-week" idea is simple. In week 1 you save a small amount. Each week you add the same small step. With a step of {r(step)}, you save {r(step)} in week 1, {r(2 * step)} in week 2, and so on, up to {r(last10)} in week 52. By the end of the year that is <strong>{r(total10)}</strong>, without one big sacrifice.</p>
<h2>Why it helps</h2>
<p>Most saving plans fail because they start too big. A tiny first week feels easy, so you begin. By the time the weekly amount grows, saving has become a habit. And because you choose the step, it fits your pay, not someone else's.</p>
<h2>Step by step (about 20 minutes)</h2>
<ol>
<li><strong>Pick your step</strong> using the table below. The test: could you manage the <em>last</em> week's amount in a normal week? If not, pick a smaller step.</li>
<li><strong>Pick where the money goes.</strong> A separate savings account, a recurring deposit or a simple envelope, anywhere it will not mix with spending money.</li>
<li><strong>Pick a day.</strong> Payday week or every Friday. Set a weekly phone reminder.</li>
<li><strong>Make a 52-box chart</strong> on paper. Write each week's amount in its box. Ticking a box is half the fun.</li>
<li><strong>Write the goal</strong> at the top: what will this money be for? An emergency fund, next year's festival, a course.</li>
</ol>
<h2>Choose your step</h2>
<ul>
<li>{r(step)} step: week 52 is {r(last10)}, year total <strong>{r(total10)}</strong>.</li>
<li>{r(step20)} step: week 52 is {r(last20)}, year total <strong>{r(total20)}</strong>.</li>
<li>{r(step50)} step: week 52 is {r(last50)}, year total <strong>{r(total50)}</strong>.</li>
</ul>
<p>One honest warning: in the rising version, the biggest weeks land in December, when festivals and year-end costs arrive. With a {r(step)} step, the last four weeks alone need {r(dec_load10)}. Two fixes: run the list backwards (start with {r(last10)} in January, when motivation is high, and end with {r(step)}), or save the same {r(flat)} every week. All three ways reach the same {r(total10)}.</p>
<h2>How to note the result</h2>
<p>On Sunday evening, write three things in your notes: the step you chose, where the money will go, and your week 1 date. Then tick your first box on 1 January. If you miss a week, do not quit. Just pick up the next box.</p>
<p>Want one money habit to go with each week, too? Try the free <a href="https://moneyviel.com/money-tools/52-week-challenge/">52-Week Money Challenge</a>.</p>""",
 small_step=f'Draw a 52-box chart tonight, write {r(step)} in box 1, and set a Friday reminder on your phone.',
 jetpack_message=f"Could YOU save {r(total10)} in 2027 without feeling it? 🗓️\n\nWeek 1: {r(step)}. Week 2: {r(2 * step)}. Add {r(step)} each week. Week 52: {r(last10)}.\n\nThis weekend: pick your step, pick where the money goes, set a Friday reminder.\n\nWhich step will YOU pick? 👇\n\n#MoneyViel #PersonalFinance #SavingMoney #52WeekChallenge",
 x_caption=f"Could you save {r(total10)} in 2027? Week 1: {r(step)}, week 2: {r(2 * step)}, add {r(step)} a week. This weekend pick your step, your savings spot and a Friday reminder. Save this. #MoneyViel #PersonalFinance",
 linkedin_hook=f'A {r(step)} start can become {r(total10)} in a year. The trick is the habit, not the amount.',
 linkedin_bullets=[f'The 52-week idea: save {r(step)} in week 1 and add {r(step)} every week.', f'A {r(step)} step totals {r(total10)}; {r(step20)} totals {r(total20)}; {r(step50)} totals {r(total50)}.', f'December gets heavy, so run it backwards or save a flat {r(flat)} a week.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #SavingMoney',
 yt_title='52 Week Saving Challenge: Rate YOUR Saving Habits #MoneyViel #shorts',
 yt_desc_hook=f'The 52 week saving challenge for 2027: a {r(step)} step adds up to {r(total10)}. Rate your saving habits, then pick your style.',
 tool_name='52-Week Money Challenge', tool_path='moneyviel.com/money-tools/52-week-challenge',
 yt_hashtags='#52WeekChallenge #SavingMoney',
 yt_tags='52 week saving challenge, 52 week money challenge, new year money saving challenge, money saving challenge chart, how to save money, saving habits, 2027 money goals',
 featured=dict(title='Pick Your 2027 Saving Amount', emoji='🗓️', badge='WEEKEND CHALLENGE', lines='Pick Your 2027|52-Week Saving Amount'),
 pinned_question=f'Rising (₹10 → ₹520) or flat {r(flat)} every week: which would YOU keep up? 👇',
 theme='salary and budgeting',
 short=dict(format='rate', label='WEEKEND CHALLENGE', hook=dict(text='Could YOU save ₹13,780 in 2027?', emoji='🗓️'), promise='Rate yourself in 20 seconds',
  scenes=[dict(type='rate', items=['I save before I spend', 'I have a 2027 goal', 'My savings are separate', 'I kept a habit 3 months'],
               meaning=['4? Start week 1 💪', '2–3? Pick a small step', '0–1? Start with ₹10']),
          dict(type='question', open=True, q=f'Same {r(total10)} total. Which style suits YOU?', options=[dict(t='Rising ₹10 → ₹520', e='📈'), dict(t=f'Flat {r(flat)} a week', e='➖')],
               answer=0, why='Rising starts easy. Flat avoids a heavy December.')],
  end=dict(emoji='🗓️', lines=['52 boxes. One small step a week.'], cta='Comment A or B 👇')),
 mv_tldr=[f'Save {r(step)} in week 1 and add {r(step)} a week: {r(total10)} by week 52.', 'Pick a step whose last week you could still manage.', 'Keep the money apart from spending money.', f'Heavy December? Run it backwards or save {r(flat)} flat.'],
 mv_try=f'Draw a 52-box chart, write {r(step)} in box 1 and set a Friday reminder.',
 mv_quiz=[{'q': f'You save {r(step)} in week 1 and add {r(step)} every week. What is the total after 52 weeks?', 'o': [r(last10), r(total10), r(step * weeks)], 'a': 1, 'why': f'{r(step)} × (1 + 2 + … + 52) = {r(total10)}.'},
          {'q': f'You want the same {r(total10)} but an even amount every week. How much a week?', 'o': [r(flat), r(last10), r(step)], 'a': 0, 'why': f'{r(total10)} ÷ 52 = {r(flat)}.'}],
 quora_title=f'Could you save {r(total10)} in 2027 starting with just {r(step)}?',
 quora_lines=[f'The 52-week idea: save {r(step)} in week 1, then add {r(step)} each week, up to {r(last10)} in week 52.', f'That adds up to {r(total10)} by the end of the year.', 'Pick a step whose LAST week you could still afford, and keep the money in a separate place.', f'December weeks are the heaviest, so you can run it backwards or save a flat {r(flat)} a week.'],
 checks=c2))

# ---------------- Sat 19 Dec: Family Money: New Year coin jar count (Viel cast, flashback) ----------------
coins = {1: 120, 2: 90, 5: 140, 10: 86}
jar = sum(k * v for k, v in coins.items()); assert jar == 1860
third = jar // 3; assert third * 3 == jar and third == 620
n_coins = sum(coins.values()); assert n_coins == 436
c3 = [{'claim': 'Coin jar total', 'computed': ' + '.join(f'{v} × ₹{k}' for k, v in coins.items()) + f' = {g(jar)}'},
      {'claim': 'Number of coins', 'computed': f'120 + 90 + 140 + 86 = {n_coins}'},
      {'claim': 'Three equal jars (treat, save, give)', 'computed': f'{g(jar)} ÷ 3 = {g(third)} each'}]
ITEMS.append(dict(
 date='2026-12-19', weekday='Saturday', category=66, kind='family',
 title="Family Money: The Viels' New Year Coin Jar Count", slug='family-money-new-year-coin-jar-count',
 excerpt='A 15-minute year-end game: empty the coin jar, count it together, and let the children split it into treat, save and give.',
 content_html=f"""<p>Every 31 December, when Victor, Ronnie and Nia were small, Grandma Rosa did the same thing after dinner. She carried the big glass coin jar to the kitchen table, tipped it out with a crash, and said: "Right. Let's see what this family saved without noticing."</p>
<p>It became the Viels' favourite year-end game. It takes about 15 minutes, needs nothing but a jar of coins, and quietly teaches counting, sharing and planning. Here is how to play it with your children.</p>
<h2>How the Viels played it</h2>
<p>All year, loose coins went into the jar: change from shopping, coins found in coat pockets, the odd one under the sofa. On the night, each child got a job. Nia, the youngest, sorted coins into piles by size. Ronnie counted each pile in tens. Victor, the eldest, wrote the totals on paper.</p>
<p>One year the piles looked like this:</p>
<ul>
<li>120 coins of ₹1 = ₹120</li>
<li>90 coins of ₹2 = ₹180</li>
<li>140 coins of ₹5 = ₹700</li>
<li>86 coins of ₹10 = ₹860</li>
</ul>
<p>That is {n_coins} coins and <strong>{g(jar)}</strong> in total. Grandpa Soren always gasped at the total as if it were treasure, and the children loved that part most.</p>
<h2>The vote: treat, save, give</h2>
<p>Then came the real lesson. Rosa set out three empty jars: <strong>Treat</strong>, <strong>Save</strong> and <strong>Give</strong>. The family's one rule: every jar gets something. The children discussed, argued a little, and voted.</p>
<p>The year Ronnie wanted it all for treats, Victor did the maths out loud: split equally, {g(jar)} ÷ 3 = <strong>{g(third)}</strong> per jar. "{g(third)} of treats is still a lot of treats," said Ronnie, and the vote passed. The treat jar paid for a family outing to the cinema, the save jar started next year's school-supplies fund, and the give jar went to a neighbour's food drive that the children chose.</p>
<p>Mr. Hoot, who has watched many families count many jars, puts it simply: "Children remember what they counted with their own hands."</p>
<h2>Try it at home (age tips)</h2>
<ul>
<li><strong>Ages 5–8:</strong> sort coins by size and colour, make towers of 10, count the towers. Let them drop coins into the three jars.</li>
<li><strong>Ages 9–12:</strong> multiply each pile (coins × value), add the totals, and split the money three ways. Let them check the split with a calculator.</li>
<li><strong>Ages 13+:</strong> ask them to propose the plan: what each jar is for, what it will cost, and what happens if the treat costs more than its jar.</li>
</ul>
<h2>Tips for grown-ups</h2>
<ul>
<li>Keep it light. The aim is fun with numbers, not a lecture.</li>
<li>Let children decide inside a simple rule ("every jar gets something"). Small sums are the cheapest place to learn.</li>
<li>Don't compare with other families. Every jar is a good jar.</li>
<li>Start a new jar the same night, so next year's count begins at once.</li>
</ul>
<p>More family money games are waiting in <a href="https://moneyviel.com/money-tools/kids/">MoneyViel for Kids</a>.</p>
<p><em>{CUR}</em></p>""",
 small_step='Put an empty jar by the door tonight, tell the family every loose coin goes in, and mark 31 December as count night.',
 jetpack_message=f"When did YOUR family last count the coin jar? 🫙\n\nEvery 31 Dec, Grandma Rosa tipped it out: {n_coins} coins, {g(jar)}. The kids sorted, counted and voted: treat, save, give. {g(third)} each.\n\n15 minutes. Counting, sharing, planning.\n\nWould YOUR kids vote for treats? 👇\n\n#MoneyViel #PersonalFinance #KidsAndMoney #FamilyMoney",
 x_caption=f"A 15-minute year-end game: empty the coin jar, let the kids sort and count it ({n_coins} coins, {g(jar)} for the Viels), then vote: treat, save, give. {g(third)} each. Try it on 31 Dec. #MoneyViel #PersonalFinance",
 linkedin_hook='One of the simplest money lessons for children happens at the kitchen table on 31 December.',
 linkedin_bullets=['Empty the family coin jar and let children sort and count it.', 'Split it three ways: treat, save and give, with one rule: every jar gets something.', 'Small sums are the cheapest place for children to practise choices.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #KidsAndMoney',
 yt_title="Teach Kids About Money: The New Year Coin Jar Game #MoneyViel #shorts",
 yt_desc_hook=f'Teach kids about money with a 15-minute New Year coin jar game: count it together ({g(jar)}), then treat, save and give. Two real parent choices.',
 tool_name='family money games for kids', tool_path='moneyviel.com/money-tools/kids',
 yt_hashtags='#KidsAndMoney #FamilyMoney',
 yt_tags='teach kids about money, money games for kids, coin jar game, kids saving habits, save spend share jars, new year family activity, family money talk',
 featured=dict(title='The New Year Coin Jar Count', emoji='🫙', badge='FAMILY MONEY', lines="The Viels' New Year|Coin Jar Count"),
 pinned_question='Kids vote to spend it ALL on treats. Do YOU let the vote stand? 👇',
 theme='family money tools',
 short=dict(format='thisorthat', label='FAMILY MONEY', hook=dict(text=f'The kids counted {g(jar)}. Now they vote.', emoji='🫙'), promise='Two real parent choices',
  promise_sub='No wrong answers. Just YOU ✋',
  scenes=[dict(type='thisorthat', open=True, q='The kids vote: all coins on treats.', a=dict(e='🗳️', title='Let the vote stand', lines=['They learn from it'], result='Their choice'),
               b=dict(e='🫙', title='Every jar gets some', lines=[f'{g(third)} each: treat, save, give'], result='A simple rule'), answer='a', why='Both teach. Small sums make cheap lessons.'),
          dict(type='thisorthat', open=True, q='Who picks where the Give jar goes?', a=dict(e='🧒', title='The children', lines=['They choose the cause'], result='They care more'),
               b=dict(e='🧑', title='The parents', lines=['You pick a trusted cause'], result='Safe and simple'), answer='a', why='Kids choosing builds care. Parents choosing keeps it safe.')],
  end=dict(emoji='🫙', lines=['One jar. One count. One vote.'], cta='Comment A or B 👇')),
 mv_tldr=['Empty the coin jar on 31 Dec and count it together.', 'Little ones sort, middle ones multiply, teens plan.', 'Split three ways: treat, save, give. Every jar gets some.', 'Start next year\'s jar the same night.'],
 mv_try='Put an empty jar by the door today and tell everyone loose coins go in it.',
 mv_quiz=[{'q': f'The Viels counted 120 × ₹1, 90 × ₹2, 140 × ₹5 and 86 × ₹10. What was the total?', 'o': [g(1600), g(jar), g(2160)], 'a': 1, 'why': f'₹120 + ₹180 + ₹700 + ₹860 = {g(jar)}.'},
          {'q': f'{g(jar)} split equally into treat, save and give jars is how much per jar?', 'o': [g(third), g(930), g(600)], 'a': 0, 'why': f'{g(jar)} ÷ 3 = {g(third)}.'}],
 quora_title='What is a simple year-end money game for kids?',
 quora_lines=['In this Mr. Hoot story, Grandma Rosa empties the family coin jar every 31 December.', f'The children sort and count it ({n_coins} coins, {g(jar)} one year).', f'Then they vote on three jars: treat, save and give, {g(third)} each, with one rule: every jar gets something.', 'Little ones sort, older children multiply and split, teens plan what each jar is for.'],
 checks=c3))

# ---------------- Sun 20 Dec: Quiz: Ronnie's Trip Test (saga finale tie-in) ----------------
pay = 20000; save_p = 2000; needs = 12000; fam = 3000; fun = 3000
assert save_p + needs + fam + fun == pay and save_p * 10 == pay
trip = 12000; party = 2500
fun_by_trip = (fun - party) + fun + fun; assert fun_by_trip == 6500
gap = trip - fun_by_trip; assert gap == 5500
trip_pct = trip * 100 // pay; assert trip_pct == 60
card_first = round(gap * 0.03); assert card_first == 165
late = trip * 125 // 100; assert late == 15000; late_gap = late - fun_by_trip; assert late_gap == 8500
cheap = 6000; spare = fun_by_trip - cheap; assert spare == 500
saved = 3 * save_p; assert saved == 6000
phone = 20000; sale = phone * 70 // 100; assert sale == 14000
c4 = [{'claim': 'Ronnie\'s split', 'computed': f'{g(save_p)} + {g(needs)} + {g(fam)} + {g(fun)} = {g(pay)}'},
      {'claim': 'Trip as % of pay', 'computed': f'{g(trip)} ÷ {g(pay)} = {trip_pct}%'},
      {'claim': 'Fun money by the trip', 'computed': f'({g(fun)} − {g(party)}) + {g(fun)} + {g(fun)} = {g(fun_by_trip)}'},
      {'claim': 'Gap', 'computed': f'{g(trip)} − {g(fun_by_trip)} = {g(gap)}'},
      {'claim': 'Card interest first month at about 3%', 'computed': f'3% × {g(gap)} = {g(card_first)}'},
      {'claim': 'Price after +25%', 'computed': f'{g(trip)} × 1.25 = {g(late)}; gap {g(late_gap)}'},
      {'claim': 'Cheaper plan spare', 'computed': f'{g(fun_by_trip)} − {g(cheap)} = {g(spare)}'},
      {'claim': 'Saved tenth after 3 paydays', 'computed': f'3 × {g(save_p)} = {g(saved)}'},
      {'claim': 'Phone at 30% off', 'computed': f'{g(phone)} × 70% = {g(sale)}'}]
ITEMS.append(dict(
 date='2026-12-20', weekday='Sunday', category=38, kind='quiz',
 title='Quiz: 3 Questions on Affording a Trip With Friends', slug='quiz-3-questions-trip-with-friends',
 excerpt=f'Ronnie\'s friends planned a {g(trip)} trip on his first {g(pay)} pay. Three quick questions, then how he went without borrowing.',
 content_html=f"""<p>All week on Pinterest, Mr. Hoot told the story of <strong>Ronnie's Trip Test</strong>: Ronnie Viel's first pay of {g(pay)} had just landed when his friends planned a trip costing {g(trip)} each. Could he go without breaking his new "save a tenth first" habit, and without borrowing? Here is the whole story as a 3-question quiz. Answer first, then check below.</p>
<p>Ronnie had split his pay like this: {g(save_p)} saved first (a tenth), {g(needs)} for needs, {g(fam)} for the family, and {g(fun)} for fun. The trip was two months away, so two more paydays would come before it. But {g(party)} of this month's fun money was already promised to a friend's party.</p>
<h2>Question 1</h2>
<p>By the trip, how much fun money will Ronnie have, and how much short of {g(trip)} is he?</p>
<p>A. {g(9000)}, short by {g(3000)}<br>B. {g(fun_by_trip)}, short by {g(gap)}<br>C. {g(6000)}, short by {g(6000)}</p>
<h2>Question 2</h2>
<p>His brother Victor offers his credit card for the gap. If the card bill is not paid in full, it can cost about 3% a month, depending on the card. About how much interest is that on {g(gap)} in the first month alone?</p>
<p>A. {g(55)}<br>B. {g(card_first)}<br>C. {g(1650)}</p>
<h2>Question 3</h2>
<p>Ronnie suggests a cheaper plan to the group: 2 nights, shared rooms, {g(cheap)} each. How much of his fun money is left over?</p>
<p>A. {g(spare)}<br>B. {g(1500)}<br>C. Nothing: he is still short</p>
<h2>Answers</h2>
<p><strong>1. B: {g(fun_by_trip)}, short by {g(gap)}.</strong> This month's fun money after the party is {g(fun)} − {g(party)} = {g(fun - party)}. Two more paydays add {g(fun)} each: {g(fun - party)} + {g(fun)} + {g(fun)} = {g(fun_by_trip)}. And {g(trip)} − {g(fun_by_trip)} = {g(gap)}. The trip was {trip_pct}% of a month's pay, which is why it felt so big.</p>
<p><strong>2. B: about {g(card_first)}.</strong> 3% of {g(gap)} is {g(card_first)}, and unpaid card interest keeps compounding: about 3% a month works out to roughly 42.6% a year. Borrowing between brothers also carries a cost that is not on any statement: a favour owed. Ronnie decided on a rule: never borrow for fun.</p>
<p><strong>3. A: {g(spare)}.</strong> {g(fun_by_trip)} − {g(cheap)} = {g(spare)}. No borrowing, and his savings stay untouched.</p>
<h2>How the story ended</h2>
<p>Then the group chat raised the stakes: "Book by Friday or the price goes up 25%." {g(trip)} would become {g(late)}, and Ronnie's gap would grow to {g(late_gap)}. He still would not borrow. Instead he typed the awkward message, deleted it twice, and finally sent it: "What if we do 2 nights and share rooms? {g(cheap)} each."</p>
<p>Three friends said yes. One replied "Cheapskate 🙄". Then, the night before payday, a phone sale flashed up: a {g(phone)} phone at 30% off, {g(sale)}, "pay later". His phone worked fine. He waited.</p>
<p>The trip happened. Five friends on a beach at sunset, the photo taken on Ronnie's old phone, and yes, the "cheapskate" friend came too. The trip was paid from fun money, his saved tenth reached {g(saved)}, and he borrowed nothing.</p>
<p>Mr. Hoot's three lessons:</p>
<ul>
<li><strong>Price a plan in months of fun money</strong>, not just in rupees. {g(trip)} was 4 months of Ronnie's fun money.</li>
<li><strong>Don't borrow for fun.</strong> Interest and favours make a holiday cost more than its price.</li>
<li><strong>Suggest the cheaper plan.</strong> Good friends adjust, and often someone else was hoping you would say it.</li>
</ul>
<h2>What your score means</h2>
<ul>
<li><strong>3 out of 3:</strong> you can say yes to friends without saying no to your future.</li>
<li><strong>2 out of 3:</strong> nearly there. Try pricing your next plan in months of fun money.</li>
<li><strong>0 or 1:</strong> no problem. Read the answer to Question 1 once more; it is the one that matters most.</li>
</ul>
<p>Read how it all began: <a href="https://moneyviel.com/learn/smart-money-habits/story-ronnie-first-paycheck-plan/">Story: Ronnie's First Paycheck Plan</a>.</p>
<h2>Check your full money health</h2>
<p>Want to see your whole money picture in two minutes? Take the free <a href="https://moneyviel.com/money-tools/money-health-report/">Money Health Report</a>.</p>
<p><strong>Quote of the week:</strong> "A good trip ends with photos, not payments."</p>
<p><em>{CUR}</em></p>""",
 small_step='Before saying yes to your next group plan, divide its cost by your monthly fun money. Write down how many months it would take.',
 jetpack_message=f"Friends plan a {g(trip)} trip. YOUR fun money by then: {g(fun_by_trip)}. What now? 🏖️\n\nRonnie's choice: no borrowing, no dipping into savings. He suggested a {g(cheap)} plan instead, and went.\n\n3 quick questions + how the story ended on the blog. Comment your score! 👇\n\n#MoneyViel #PersonalFinance #MoneyQuiz #SavingMoney",
 x_caption=f"Friends plan a {g(trip)} trip; your fun money by then is {g(fun_by_trip)}. Borrow, dip into savings, or suggest a {g(cheap)} plan? Ronnie chose the cheaper plan and went. Your move? #MoneyViel #PersonalFinance",
 linkedin_hook='How do you say yes to friends without saying no to your savings?',
 linkedin_bullets=[f'Price a plan in months of fun money: {g(trip)} was 4 months of Ronnie\'s.', f'Borrowing the {g(gap)} gap on a card could cost about {g(card_first)} in the first month alone.', f'Suggesting a cheaper {g(cheap)} plan kept his savings and his friends.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #FirstSalary',
 yt_title='Trip With Friends on a First Salary: Can YOU Get 2/2? #MoneyViel #shorts',
 yt_desc_hook=f'Trip with friends on a first salary: Ronnie\'s friends plan a {g(trip)} trip. Two quick questions, then one real choice. Keep score!',
 tool_name='Money Health Report', tool_path='moneyviel.com/money-tools/money-health-report',
 yt_hashtags='#FirstSalary #MoneyQuiz',
 yt_tags='trip with friends budget, first salary money tips, how to save money for travel, peer pressure spending, money quiz, budgeting for fun, save money for a trip',
 featured=dict(title="Ronnie's Trip Test Quiz", emoji='🏖️', badge='QUIZ', lines='Afford a Trip With|Friends? 3 Questions'),
 pinned_question='Friends\' plan costs more than your fun money. Change the plan, or change your budget? 👇',
 theme='salary and budgeting',
 short=dict(format='quiz', label='QUIZ', hook=dict(text=f'Friends plan a {g(trip)} trip. Can YOU afford it?', emoji='🏖️'), promise='2 questions + 1 big choice',
  scenes=[dict(type='question', q=f'Fun money by the trip: {g(fun_by_trip)}. Trip: {g(trip)}. Short by?', options=[dict(t=g(3500), e='💸'), dict(t=g(gap), e='💸'), dict(t=g(6500), e='💸')], answer=1,
               why=f'{g(trip)} − {g(fun_by_trip)} = {g(gap)}.'),
          dict(type='question', q=f'Gap on a card at ~3% a month. Month-1 interest?', options=[dict(t=g(55), e='💳'), dict(t=g(card_first), e='💳'), dict(t=g(1650), e='💳')], answer=1,
               why=f'3% of {g(gap)} = {g(card_first)}. Then it compounds.'),
          dict(type='question', open=True, q="Friends' plan costs more than your fun money. You…", options=[dict(t='Suggest a cheaper plan', e='💬'), dict(t='Skip this trip', e='🏠')],
               answer=0, why='Both protect savings. One keeps you on the trip.')],
  end=dict(lines=['2/2? Trip-ready 💪', '1/2? Almost there', '0/2? Save and retry'], cta='Comment your score 👇')),
 mv_tldr=[f'Ronnie\'s fun money by the trip: {g(fun_by_trip)}; trip {g(trip)}; gap {g(gap)}.', f'A card at about 3% a month: {g(card_first)} on {g(gap)} in month 1.', f'A cheaper {g(cheap)} plan fit, with {g(spare)} to spare.', 'Price plans in months of fun money; don\'t borrow for fun.'],
 mv_try='Divide your next group plan\'s cost by your monthly fun money before you say yes.',
 mv_quiz=[{'q': f'Fun money by the trip is {g(fun_by_trip)} and the trip costs {g(trip)}. How short is Ronnie?', 'o': [g(3500), g(gap), g(6500)], 'a': 1, 'why': f'{g(trip)} − {g(fun_by_trip)} = {g(gap)}.'},
          {'q': f'A {g(trip)} trip price rises 25% after Friday. What is the new price?', 'o': [g(late), g(12250), g(13000)], 'a': 0, 'why': f'{g(trip)} × 1.25 = {g(late)}.'}],
 quora_title='How do you afford a trip with friends on your first salary?',
 quora_lines=[f'In this Mr. Hoot story, Ronnie\'s friends plan a {g(trip)} trip: {trip_pct}% of his first {g(pay)} pay.', f'His fun money by the trip: {g(fun_by_trip)}. Gap: {g(gap)}. Borrowing it on a card could cost about {g(card_first)} in month 1 alone.', f'He suggested a {g(cheap)} plan (2 nights, shared rooms) and went, with {g(spare)} to spare and savings untouched.', 'Price plans in months of fun money, and don\'t borrow for fun.'],
 checks=c4))

# ---------------- Mon 21 Dec: Myth or Fact: Renting Is Throwing Money Away ----------------
home = 6000000; rent = 15000; down_pct = 20; down = home * down_pct // 100; loan = home - down
assert down == 1200000 and loan == 4800000
lr = 8; yrs_l = 20; i_m = lr / 100 / 12; n_m = yrs_l * 12
emi = loan * i_m * (1 + i_m) ** n_m / ((1 + i_m) ** n_m - 1); emi_i = round(emi); assert emi_i == 40149
int1 = round(loan * i_m); assert int1 == 32000
prin1 = emi_i - int1; assert prin1 == 8149
maint = 3000; taxins = 1000
gone = int1 + maint + taxins; assert gone == 36000
tot_int = round(emi * n_m - loan); assert 4835000 < tot_int < 4837000
int_share = round(int1 * 100 / emi_i); assert int_share == 80
rent_yr = rent * 12; assert rent_yr == 180000
c5 = [{'claim': 'Down payment and loan', 'computed': f'{down_pct}% of {r(home)} = {r(down)}; loan {r(loan)}'},
      {'claim': f'EMI at assumed {lr}% for {yrs_l} years', 'computed': f'{r(emi_i)} a month'},
      {'claim': 'Month 1 interest', 'computed': f'{r(loan)} × {lr}% ÷ 12 = {r(int1)}'},
      {'claim': 'Month 1 principal', 'computed': f'{r(emi_i)} − {r(int1)} = {r(prin1)}'},
      {'claim': 'Interest share of first EMI', 'computed': f'{r(int1)} ÷ {r(emi_i)} ≈ {int_share}%'},
      {'claim': 'Owner costs that build no ownership, month 1', 'computed': f'{r(int1)} + {r(maint)} + {r(taxins)} = {r(gone)}'},
      {'claim': 'Total interest over 20 years', 'computed': f'{r(emi_i)} × 240 − {r(loan)} ≈ {r(tot_int)}'}]
ITEMS.append(dict(
 date='2026-12-21', weekday='Monday', category=66, kind='myth',
 title='Myth or Fact: Renting Is Throwing Money Away', slug='myth-or-fact-renting-is-throwing-money-away',
 excerpt='Mostly a myth. Rent buys a home to live in and flexibility. In a loan\'s early years, most of each EMI is interest, which builds no ownership either.',
 content_html=f"""<p><strong>Verdict: Mostly a myth.</strong> Rent is not "thrown away": it buys you a safe place to live, and the freedom to move. Owning a home has its own costs that build no ownership at all, especially in the early years of a home loan, when most of each EMI is interest.</p>
<p>Buying a home can be a good goal. But it is a decision about your life and your numbers, not a race to stop "wasting" rent.</p>
<h2>A simple ₹ example</h2>
<p>Kavya rents a flat for {r(rent)} a month. A similar flat nearby costs {r(home)}. Here is what buying might look like, using made-up but realistic numbers. The loan rate is an assumption for learning; real rates differ by lender and change over time.</p>
<ul>
<li>Down payment ({down_pct}%): <strong>{r(down)}</strong> from savings.</li>
<li>Home loan: {r(loan)} for {yrs_l} years at an assumed {lr}% a year. EMI: <strong>{r(emi_i)}</strong> a month.</li>
<li>In month 1, interest is {r(loan)} × {lr}% ÷ 12 = <strong>{r(int1)}</strong>. Only {r(prin1)} of the EMI repays the loan. That is, about {int_share}% of the first EMI is interest.</li>
<li>Add maintenance (say {r(maint)}) and property tax and home insurance (say {r(taxins)} a month).</li>
</ul>
<p>So in the first month, the owner pays {r(int1)} + {r(maint)} + {r(taxins)} = <strong>{r(gone)}</strong> that builds no ownership, more than double Kavya's {r(rent)} rent. Over the full {yrs_l} years, the interest alone adds up to about {r(tot_int)}. And the {r(down)} down payment is no longer available for other goals or emergencies.</p>
<p>None of this means buying is wrong. The interest share falls every year, and at the end the owner has a home and no rent. It just means "rent is wasted, EMI is saving" is too simple.</p>
<h2>Why the myth feels true</h2>
<p>Rent leaves your account and you get nothing you can sell later. That feels like a loss. An EMI feels like "paying for something of mine". But a large part of every early EMI is the price of borrowing, just as rent is the price of living somewhere.</p>
<h2>What to do instead</h2>
<ul>
<li><strong>Compare like with like:</strong> rent versus the owner's costs that build no ownership (interest, maintenance, tax, insurance), not rent versus the whole EMI.</li>
<li><strong>Check the basics before buying:</strong> a down payment that does not empty your emergency fund, a stable income, and an EMI that leaves room to save. Many lenders look at how much of your take-home pay goes to EMIs; keep it comfortable for you, not just "approved".</li>
<li><strong>Think about time:</strong> if you may move city or job in a few years, renting keeps you free. If you plan to stay long, owning can make more sense.</li>
</ul>
<p>See any loan's full cost with the free <a href="https://moneyviel.com/money-tools/emi-calculator/">EMI Calculator</a> and <a href="https://moneyviel.com/money-tools/before-you-borrow/">Before You Borrow</a> check. For a decision this size, talk to a qualified financial adviser who can look at your whole situation.</p>""",
 small_step='Write your rent next to what an owner of your home would pay each month in interest, maintenance and tax. Use the EMI Calculator for the interest part.',
 jetpack_message=f"Is YOUR rent really thrown away? 🏠\n\nOn a {r(loan)} home loan at an assumed {lr}%, about {int_share}% of the first EMI is interest. Add upkeep and tax: {r(gone)} a month that builds no ownership, vs {r(rent)} rent.\n\nBuying can be great. But 'rent is wasted' is a myth.\n\nRent or buy: what's YOUR plan? 👇\n\n#MoneyViel #PersonalFinance #RentVsBuy #HomeLoan",
 x_caption=f"'Rent is money thrown away' is mostly a myth. On a {r(loan)} loan at an assumed {lr}%, ~{int_share}% of the first EMI is interest. Owner costs that build no ownership: {r(gone)}/month vs {r(rent)} rent. Your plan? #MoneyViel #PersonalFinance",
 linkedin_hook='"Rent is dead money" is one of the most repeated money myths.',
 linkedin_bullets=[f'Rent buys a home to live in plus the freedom to move.', f'In a {yrs_l}-year loan\'s first month (assumed {lr}%), about {int_share}% of the EMI is interest.', 'Compare rent with interest + upkeep + tax, not with the whole EMI.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #HomeLoan',
 yt_title='Rent vs Buy a House: Is Rent Wasted Money? #MoneyViel #shorts',
 yt_desc_hook=f'Rent vs buy a house: is rent really thrown away? Spot which owner cost builds ownership on a {r(loan)} loan (assumed {lr}%).',
 tool_name='EMI Calculator', tool_path='moneyviel.com/money-tools/emi-calculator',
 yt_hashtags='#RentVsBuy #HomeLoan',
 yt_tags='rent vs buy house, is rent a waste of money, rent or buy house india, home loan interest explained, home loan emi breakdown, first home buying tips, renting vs owning',
 featured=dict(title='Is Rent Money Thrown Away?', emoji='🏠', badge='MYTH OR FACT', lines='Renting Is Throwing|Money Away?'),
 pinned_question='EMI would be 35% of YOUR pay. Buy now, or rent and save a bigger down payment? 👇',
 theme='everyday money fixes',
 short=dict(format='spot', label='MYTH OR FACT', hook=dict(text='Is YOUR rent really thrown away?', emoji='🏠'), promise='Spot it in 10 seconds',
  scenes=[dict(type='spot', title='Owner, month 1', q='Which line builds ownership?', lines=[dict(t='Loan interest', v=r(int1)), dict(t='Maintenance', v=r(maint)), dict(t='Tax + insurance', v=r(taxins)), dict(t='Loan repaid', v=r(prin1))],
               answer=3, why=f'Only {r(prin1)} builds ownership. Rent here: {r(rent)}.'),
          dict(type='question', open=True, q='EMI = 35% of pay. Buy now, or rent longer?', options=[dict(t='Buy now, own sooner', e='🔑'), dict(t='Rent, save more first', e='🏢')],
               answer=0, why='Both work. A safety fund and stable job decide.')],
  end=dict(lines=['Rent is not wasted. It buys a home.'], cta='Comment A or B 👇')),
 mv_tldr=['Rent buys a place to live and the freedom to move.', f'Assumed {lr}% loan: about {int_share}% of the first EMI is interest.', 'Compare rent with interest + upkeep + tax, not the full EMI.', 'Buy when the down payment, job and EMI all feel safe.'],
 mv_try='List your rent beside an owner\'s monthly interest, upkeep and tax for a home like yours.',
 mv_quiz=[{'q': f'A {r(loan)} loan at an assumed {lr}% a year. What is the interest in month 1?', 'o': [r(8000), r(int1), r(40149)], 'a': 1, 'why': f'{r(loan)} × {lr}% ÷ 12 = {r(int1)}.'},
          {'q': 'Which owner cost actually builds ownership?', 'o': ['Loan interest', 'Loan principal repaid', 'Maintenance'], 'a': 1, 'why': 'Only the principal part reduces what you owe.'}],
 quora_title='Is renting really throwing money away?',
 quora_lines=['Mostly a myth: rent buys you a place to live and the freedom to move.', f'Example: a {r(loan)} home loan at an assumed {lr}% for {yrs_l} years has an EMI of {r(emi_i)}; in month 1, {r(int1)} of it is interest.', f'Add upkeep and tax and the owner pays about {r(gone)} a month that builds no ownership, vs {r(rent)} rent.', 'Buying can still be a great goal; decide on stability, down payment and a comfortable EMI.'],
 checks=c5))

# ---------------- Tue 22 Dec: Story: Grandpa Soren's "account freeze" call (Viel cast) ----------------
savings_s = 480000; mins = 10
c6 = [{'claim': 'Savings at risk (illustrative)', 'computed': g(savings_s)},
      {'claim': 'Deadline the caller set', 'computed': f'{mins} minutes'}]
ITEMS.append(dict(
 date='2026-12-22', weekday='Tuesday', category=66, kind='story',
 title="Story: Grandpa Soren's 'Account Freeze' Call", slug='story-grandpa-soren-account-freeze-call',
 excerpt='A caller said Grandpa Soren\'s account would freeze in 10 minutes unless he read out a code. One rule saved his savings: hang up, call back.',
 content_html=f"""<p><em>From Mr. Hoot's Money Stories.</em></p>
<p>Grandpa Soren was halfway through his morning tea when the phone rang. A calm, polite voice: "Good morning, Mr. Viel. This is your bank's security team. We've seen a suspicious login on your account. To protect it, we must freeze it within the next {mins} minutes."</p>
<p>Soren put down his cup. His account held <strong>{g(savings_s)}</strong>, most of what he and Rosa had saved over a lifetime.</p>
<h2>The pressure</h2>
<p>"Don't worry, sir," the voice went on. "We have just sent a code to your phone. Read it to me and we will secure your account at once." The caller even knew his full name and the last four digits of his card. That made it feel real.</p>
<p>The message arrived. Soren's finger hovered over it. "Only a few minutes left, sir," said the voice, a little faster now.</p>
<p>Mr. Hoot has seen this moment many times. "A real emergency gives you time to think," he says. "A fake one takes it away."</p>
<h2>The turning point</h2>
<p>Then Soren remembered the family group chat. Last week, his grandson Ronnie had warned everyone about a stranger who asked him for money to "unlock" easy tasks: "If anyone asks for money or a code in a hurry, stop and show someone first."</p>
<p>Soren took a breath. "I'll call my bank back myself," he said, and hung up.</p>
<p>He turned his bank card over, dialled the number printed on the back, and waited in the queue. The bank's real team checked: no suspicious login, no freeze. "We never ask customers to read out a code," the bank said. "Please report the call." He also reported it on his country's official cyber-fraud channel (in India, the national helpline 1930).</p>
<p>That evening Rosa made him a second cup of tea, and Soren told the whole family, a little embarrassed. Nia hugged him. "You did the smart thing, Grandpa. You hung up."</p>
<h2>Mr. Hoot's 3 lessons</h2>
<ul>
<li><strong>No real bank asks you to read out a code, PIN or password.</strong> That code is the key to your account; whoever has it can move your money.</li>
<li><strong>Urgency is the red flag.</strong> "Only 10 minutes" is there to stop you thinking. Knowing your name or card digits proves nothing: scammers often have bits of leaked data.</li>
<li><strong>Hang up and call back</strong> on the number on your card, statement or the bank's official website. Never use a number the caller gives you.</li>
</ul>
<h2>Try this today</h2>
<p>Sit with the oldest and youngest people in your family for five minutes. Agree one family rule: "No codes on calls, ever. Hang up, call back, tell someone." Write the bank's official number on a card by the phone.</p>
<p>Check your family's money safety and more with the free <a href="https://moneyviel.com/money-tools/money-health-report/">Money Health Report</a>.</p>
<p><em>{CUR}</em></p>""",
 small_step='Write your bank\'s official phone number (from the back of your card) on a note by the phone, and share the "no codes on calls" rule with an older relative.',
 jetpack_message=f"\"Your account freezes in {mins} minutes. Read us the code.\" Would YOU? ⏰\n\nGrandpa Soren almost did. Then he hung up and called the number on his card. No freeze. It was a scam.\n\nRule: no real bank asks for a code on a call. Share this with your parents 👇\n\n#MoneyViel #PersonalFinance #ScamAlert #FraudAwareness",
 x_caption=f"\"Your account freezes in {mins} minutes. Read us the code.\" Grandpa Soren hung up and called the number on his card: no freeze, just a scam. No real bank asks for a code on a call. Share with your parents. #MoneyViel #PersonalFinance",
 linkedin_hook='"Read us the code to secure your account." That one sentence empties savings every day.',
 linkedin_bullets=['No real bank asks you to read out a code, PIN or password.', 'Urgency and "we know your card digits" are pressure tricks, not proof.', 'Hang up and call back on the number printed on your card.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #ScamAwareness',
 yt_title='Bank Call Scam Story: What Should Grandpa Do? #MoneyViel #shorts',
 yt_desc_hook=f'A bank call scam story: a caller says Grandpa Soren\'s account freezes in {mins} minutes unless he reads out a code. What would YOU do?',
 tool_name='Money Health Report', tool_path='moneyviel.com/money-tools/money-health-report',
 yt_hashtags='#ScamAlert #FraudAwareness',
 yt_tags='bank call scam, fake bank call, otp scam, account freeze scam, scam calls to elderly, how to spot a phone scam, scam awareness',
 featured=dict(title="Grandpa Soren's 'Account Freeze' Call", emoji='📞', badge='STORY', lines="Grandpa Soren's|'Account Freeze' Call"),
 pinned_question='Nearly fooled by a scam: tell the family, or keep it quiet? What would YOU do? 👇',
 theme='scams and safety',
 short=dict(format='chat', label='STORY', hook=dict(text=f'"Your account freezes in {mins} minutes."', emoji='📞'), promise='Make the smart move',
  scenes=[dict(type='chat', bubbles=[dict(**{'from': 'them'}, t='Bank security: suspicious login ⚠️'), dict(**{'from': 'them'}, t='Read us the code we sent 🔢'), dict(**{'from': 'them'}, t='Only 10 minutes left, sir! ⏰')],
               q='What should Soren do?', options=[dict(t='Read the code fast', e='🔢'), dict(t='Ask them to wait', e='⏳'), dict(t='Hang up, call bank', e='📞')], answer=2,
               why='No real bank asks for a code. Call back yourself.'),
          dict(type='question', open=True, q='Nearly fooled. Tell the family, or keep quiet?', options=[dict(t='Tell them, warn others', e='📣'), dict(t='Keep it private', e='🤐')],
               answer=0, why='Both are human. Sharing helps the next person.')],
  end=dict(lines=['Got it? Scam-smart 💪', 'Share with your parents'], cta='Comment A or B 👇')),
 mv_tldr=['No real bank asks you to read out a code, PIN or password.', 'Urgency is the red flag: "only 10 minutes" stops you thinking.', 'Knowing your name or card digits proves nothing.', 'Hang up and call back on the number on your card.'],
 mv_try='Write your bank\'s official number by the phone and tell one older relative: "No codes on calls."',
 mv_quiz=[{'q': 'A caller from "your bank" asks you to read out the code they just sent. What is it?', 'o': ['A normal security step', 'A scam: never share it', 'Fine if they know your name'], 'a': 1, 'why': 'Real banks never ask you to read out a code.'},
          {'q': 'Which number should you call to check?', 'o': ['The one the caller gives', 'The number on your card', 'The number in the text message'], 'a': 1, 'why': 'Only use official numbers you find yourself.'}],
 quora_title='A caller says your bank account will freeze unless you read out a code. What do you do?',
 quora_lines=[f'In this Mr. Hoot story, a caller tells Grandpa Soren his account freezes in {mins} minutes unless he reads out a code.', 'He hangs up and calls the number on his card: no freeze. It was a scam.', 'No real bank asks you to read out a code, PIN or password, and knowing your card digits proves nothing.', 'Hang up, call back on an official number, and report the call.'],
 checks=c6))

# ---------------- Wed 23 Dec: Guide: 50/30/20 rule with an Indian example ----------------
take = 40000
nd, wt, sv = take * 50 // 100, take * 30 // 100, take * 20 // 100
assert (nd, wt, sv) == (20000, 12000, 8000) and nd + wt + sv == take
metro = dict(rent=14000, groceries=6000, transport=2500, bills=2000)
m_needs = sum(metro.values()); assert m_needs == 24500
m_pct = round(m_needs * 100 / take, 1); assert m_pct == 61.2
adj_w = take - m_needs - sv; assert adj_w == 7500
adj_w_pct = round(adj_w * 100 / take, 1); assert adj_w_pct == 18.8
small = 20000; s_save = small * 10 // 100; assert s_save == 2000
year_sv = sv * 12; assert year_sv == 96000
ef6 = nd * 6; assert ef6 == 120000
months_ef = ef6 / sv; assert months_ef == 15
c7 = [{'claim': '50/30/20 on ₹40,000 take-home', 'computed': f'{r(nd)} + {r(wt)} + {r(sv)} = {r(take)}'},
      {'claim': 'Metro needs', 'computed': f'14,000 + 6,000 + 2,500 + 2,000 = {r(m_needs)} = {m_pct}% of {r(take)}'},
      {'claim': 'Keep 20% savings, wants become', 'computed': f'{r(take)} − {r(m_needs)} − {r(sv)} = {r(adj_w)} ({adj_w_pct}%)'},
      {'claim': '10% of ₹20,000', 'computed': r(s_save)},
      {'claim': 'Savings in a year', 'computed': f'{r(sv)} × 12 = {r(year_sv)}'},
      {'claim': '6 months of needs; months to build at ₹8,000', 'computed': f'{r(nd)} × 6 = {r(ef6)}; {r(ef6)} ÷ {r(sv)} = 15'}]
ITEMS.append(dict(
 date='2026-12-23', weekday='Wednesday', category=38, kind='guide',
 title='50/30/20 Rule Explained With an Indian Example', slug='50-30-20-rule-indian-example',
 excerpt=f'Split take-home pay: 50% needs, 30% wants, 20% savings. On {r(take)}: {r(nd)}, {r(wt)} and {r(sv)}. Adjust it when rent is high.',
 content_html=f"""<p>The <strong>50/30/20 rule</strong> is a simple way to budget: put about 50% of your take-home pay towards needs, 30% towards wants, and 20% towards savings and paying off debt. On a take-home pay of {r(take)}, that is {r(nd)} for needs, {r(wt)} for wants and {r(sv)} for savings.</p>
<p>It is a starting point, not a law. In many Indian cities rent alone pushes needs above 50%, so the smart move is to adjust the split while protecting the savings part.</p>
<h2>What counts as needs, wants and savings</h2>
<ul>
<li><strong>Needs (50%):</strong> things you must pay to live and work: rent or home EMI, groceries, electricity, water, gas, phone and internet, school fees, transport to work, insurance premiums, and the minimum payments on any loans.</li>
<li><strong>Wants (30%):</strong> things that make life nicer but can be cut: eating out, food delivery, shopping, subscriptions, trips, gadgets and hobbies.</li>
<li><strong>Savings and debt (20%):</strong> your emergency fund, money for goals, long-term saving such as a monthly SIP, and paying more than the minimum on loans or card balances.</li>
</ul>
<p>Use <strong>take-home pay</strong> (what lands in your account after tax and deductions), not your salary on paper.</p>
<h2>A worked example on {r(take)}</h2>
<p>Rahul takes home {r(take)} a month. The textbook split is:</p>
<ul>
<li>Needs: 50% = <strong>{r(nd)}</strong></li>
<li>Wants: 30% = <strong>{r(wt)}</strong></li>
<li>Savings: 20% = <strong>{r(sv)}</strong></li>
</ul>
<p>But Rahul lives in a big city. His needs are rent {r(metro['rent'])}, groceries {r(metro['groceries'])}, transport {r(metro['transport'])} and bills {r(metro['bills'])}: {r(m_needs)} in all, which is {m_pct}% of his pay.</p>
<p>So he keeps savings at {r(sv)} (20%) and lets wants shrink: {r(take)} − {r(m_needs)} − {r(sv)} = <strong>{r(adj_w)}</strong> for wants, about {adj_w_pct}%. His real split is roughly 61/19/20. That still works. The rule bent where it had to, and the savings did not.</p>
<p>Kept up for a year, {r(sv)} a month is {r(year_sv)}. If his needs settle at {r(nd)} a month, an emergency fund of 6 months of needs ({r(ef6)}) would take about 15 months at that pace.</p>
<h2>When 50/30/20 doesn't fit</h2>
<ul>
<li><strong>Needs above 50%:</strong> common with high rent or a small salary. Try 60/20/20 or 70/20/10, and look for one need you can lower (a cheaper plan, shared rent, a different commute).</li>
<li><strong>Small take-home pay:</strong> on {r(small)}, even 10% ({r(s_save)}) is a real start. The habit matters more than the percentage.</li>
<li><strong>Costly debt:</strong> if you carry credit card balances, put more of the 20% towards clearing them first; card interest usually costs far more than savings earn.</li>
<li><strong>Bonus or raise:</strong> send most of the increase to savings before your lifestyle grows into it.</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li><strong>Calling wants "needs".</strong> A phone plan is a need; the most expensive plan usually is not. Be honest when you mark each line.</li>
<li><strong>Saving what is left at the end of the month.</strong> Usually nothing is left. Move the savings part on salary day, before spending starts.</li>
<li><strong>Forgetting yearly bills.</strong> Insurance renewals, school fees and festival costs belong in the plan too: divide each by 12 and set that amount aside monthly.</li>
<li><strong>Giving up after one bad month.</strong> A wedding, a repair or a hospital visit can break any budget for a month. Restart next month; the rule is a guide for the year, not a test you pass or fail.</li>
</ul>
<h2>Your 50/30/20 checklist</h2>
<ol>
<li>Find your exact take-home pay from your last salary credit.</li>
<li>List last month's spending from your bank statement.</li>
<li>Mark each item N (need), W (want) or S (saving).</li>
<li>Add up each group and work out its percentage.</li>
<li>Decide your target split (50/30/20 or an adjusted one).</li>
<li>On salary day, move the savings amount first, before you spend.</li>
<li>Check again after 3 months and adjust.</li>
</ol>
<h2>Quick answers</h2>
<p><strong>Is the 50/30/20 rule on gross salary or take-home pay?</strong><br>Take-home pay: the amount that actually reaches your account.</p>
<p><strong>Do EMIs count as needs?</strong><br>Minimum payments on loans count as needs. Anything extra you pay to clear debt faster counts in the 20% savings-and-debt part.</p>
<p><strong>What if I can't save 20%?</strong><br>Start with what you can, even 5–10%, and raise it by 1–2% every few months or with each raise.</p>
<p>Test your budget in a game with <a href="https://moneyviel.com/money-tools/budget-boss/">Budget Boss</a>, and work out your safety net with the <a href="https://moneyviel.com/money-tools/emergency-fund-calculator/">Emergency Fund Calculator</a>. More reading: <a href="https://moneyviel.com/learn/articles/monthly-budget-25000-salary/">How to Make a Monthly Budget on a ₹25,000 Salary</a> and <a href="https://moneyviel.com/learn/smart-money-habits/myth-or-fact-you-need-a-big-salary-to-start-saving/">Myth or Fact: You Need a Big Salary to Start Saving</a>. For personal investment decisions, speak to a SEBI-registered investment adviser.</p>""",
 small_step='Open last month\'s bank statement and mark each spend N, W or S. Add up the three groups and see how close you are to 50/30/20.',
 jetpack_message=f"Does YOUR salary follow the 50/30/20 rule? 💰\n\n50% needs, 30% wants, 20% savings. On {r(take)}: {r(nd)} / {r(wt)} / {r(sv)}.\n\nRent too high? Bend the wants, protect the savings. Rahul's real split: 61/19/20.\n\nWhat's YOUR split? 👇\n\n#MoneyViel #PersonalFinance #Budgeting #503020Rule",
 x_caption=f"50/30/20 rule: 50% needs, 30% wants, 20% savings. On {r(take)} take-home: {r(nd)} / {r(wt)} / {r(sv)}. Rent too high? Let wants shrink, keep the 20%. What's your split? #MoneyViel #PersonalFinance",
 linkedin_hook='The 50/30/20 rule is the simplest budget there is, and it bends without breaking.',
 linkedin_bullets=[f'On {r(take)} take-home: {r(nd)} needs, {r(wt)} wants, {r(sv)} savings.', f'City rent can push needs to {m_pct}%: shrink wants, protect savings.', 'Small pay? Start at 10% and raise it with every raise.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Budgeting',
 yt_title='50 30 20 Rule Explained: Guess YOUR Savings Amount #MoneyViel #shorts',
 yt_desc_hook=f'The 50 30 20 rule explained with an Indian example: on {r(take)} take-home, how much goes to savings? Guess, then make one real choice.',
 tool_name='Budget Boss', tool_path='moneyviel.com/money-tools/budget-boss',
 yt_hashtags='#Budgeting #503020Rule',
 yt_tags='50 30 20 rule, 50 30 20 rule explained, 50 30 20 rule india, how to budget salary, budgeting for beginners, needs wants savings, monthly budget plan',
 featured=dict(title='50/30/20 Rule Explained', emoji='💰', badge='GUIDE', lines='The 50/30/20 Rule|With an Indian Example'),
 pinned_question='Needs take 60% of YOUR pay. Cut wants, or save less for now? 👇',
 theme='salary and budgeting',
 short=dict(format='guess', label='GUIDE', hook=dict(text='Does YOUR salary follow 50/30/20?', emoji='💰'), promise='Guess the savings part',
  scenes=[dict(type='guess', q=f'Take-home {r(take)}. 50/30/20 savings part?', options=[r(4000), r(sv), r(wt)], answer=1, value=sv, prefix='₹',
               why=f'20% of {r(take)} = {r(sv)}. Needs {r(nd)}, wants {r(wt)}.'),
          dict(type='question', open=True, q='Rent pushes needs to 61%. What gives?', options=[dict(t='Cut wants, keep 20%', e='✂️'), dict(t='Save 10% for now', e='🐢')],
               answer=0, why='Both can work. Keep saving something every month.')],
  end=dict(lines=['50 needs · 30 wants · 20 savings'], cta='Comment A or B 👇')),
 mv_tldr=['50% needs, 30% wants, 20% savings, on take-home pay.', f'On {r(take)}: {r(nd)} needs, {r(wt)} wants, {r(sv)} savings.', 'High rent? Let wants shrink first and protect savings.', 'Small pay? Start at 10% and raise it with each raise.'],
 mv_try='Mark last month\'s spends N, W or S and add up each group.',
 mv_quiz=[{'q': f'Take-home pay is {r(take)}. Under 50/30/20, how much goes to savings?', 'o': [r(4000), r(sv), r(wt)], 'a': 1, 'why': f'20% of {r(take)} = {r(sv)}.'},
          {'q': 'Minimum EMI payments on a loan count as…', 'o': ['Needs', 'Wants', 'Savings'], 'a': 0, 'why': 'Minimum payments must be paid, so they are needs.'}],
 quora_title='What is the 50/30/20 rule, with an Indian example?',
 quora_lines=['Split take-home pay: about 50% needs, 30% wants, 20% savings and extra debt payments.', f'On {r(take)}: {r(nd)} needs, {r(wt)} wants, {r(sv)} savings.', f'In a big city, rent can push needs to {m_pct}%; keep savings at 20% and let wants shrink to about {adj_w_pct}%.', 'On a small salary, start at 10% and raise it with every raise.'],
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
        if it['kind'] in ('story', 'family') or it['date'] == '2026-12-20':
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
