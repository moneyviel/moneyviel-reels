# Main batch 10-16 Dec 2026 (RUNBOOK sections 1, 2, 0m, 0q, 0r, 0u, 0v). Every number is computed here.
# python3 content.py -> items.json (+ short_<date>.json specs for make_short2.js)
import json, os
H = os.path.dirname(os.path.abspath(__file__))
def r(n):  # Indian grouping for guides / Indian posts
    s = str(int(n)); neg = s.startswith('-'); s = s.lstrip('-')
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ','.join(parts) + ',' + tail
    return ('−' if neg else '') + '₹' + s
def g(n):  # international grouping (cast stories, CAST.md currency rule 5)
    return '₹' + f"{int(n):,}"
DISC = ''
ITEMS = []

# ---------------- Thu 10 Dec: Money Word: Credit Score ----------------
# Facts (verified 7 Dec 2026): scores in India usually run 300-900; checking your own score is a soft enquiry and does
# not lower it; RBI Master Direction (26 Oct 2023, s.2.8) - credit bureaus must give one Free Full Credit Report incl.
# score once a calendar year; s.2.1 - SMS/email alert when your report is accessed.
limit = 100000; spent = 90000; use_pct = spent * 100 // limit; rule = 30; rule_amt = limit * rule // 100
assert use_pct == 90 and rule_amt == 30000
paydown = spent - rule_amt; assert paydown == 60000
c1 = [{'claim': 'Card use as share of limit', 'computed': f'{r(spent)} ÷ {r(limit)} = {use_pct}%'},
      {'claim': '30% rule-of-thumb amount', 'computed': f'{rule}% of {r(limit)} = {r(rule_amt)}'},
      {'claim': 'Gap to the rule of thumb', 'computed': f'{r(spent)} − {r(rule_amt)} = {r(paydown)}'}]
ITEMS.append(dict(
 date='2026-12-10', weekday='Thursday', category=38, kind='word',
 title='Money Word: Credit Score explained', slug='money-word-credit-score',
 excerpt='A credit score is a 3-digit number that shows lenders how reliably you repay. Paying on time and using little of your limit help most.',
 content_html=f"""<p>A <strong>credit score</strong> is a 3-digit number that tells a lender how reliably you have repaid loans and card bills in the past. A higher score says "this person usually pays on time", so loans and cards become easier, and sometimes cheaper, to get.</p>
<p>In India, scores usually run from 300 to 900 (as of December 2026). The number is worked out by credit bureaus (called credit information companies) from your repayment record: every EMI, every card bill, every loan you have taken.</p>
<h2>A simple ₹ example</h2>
<p>Deepa has a credit card with a limit of {r(limit)}. In one busy month she spends {r(spent)} on it. She pays the full bill on time, so she pays no interest. Good.</p>
<p>But her card statement showed {r(spent)} ÷ {r(limit)} = <strong>{use_pct}% of her limit used</strong>. When most of the limit is in use, it can look like a person is stretched, and that can pull a score down for a while. A common rule of thumb is to keep card use well under {rule}% of the limit. For Deepa, {rule}% of {r(limit)} is <strong>{r(rule_amt)}</strong>.</p>
<p>So the fix is not "never use the card". It is: spend less on it in a month, or pay part of the bill before the statement date, so less of the limit shows as used.</p>
<h2>What moves the number most</h2>
<ul>
<li><strong>Paying on time, every time.</strong> One missed EMI or card due date hurts more than almost anything else.</li>
<li><strong>How much of your limit you use.</strong> Lower is better.</li>
<li><strong>How long your record is.</strong> An older, clean history helps.</li>
<li><strong>Many new loan or card applications close together.</strong> Each one a lender checks can dent the score a little.</li>
</ul>
<h2>A common mix-up</h2>
<p>Many people think <strong>checking your own score lowers it</strong>. It does not. When you check your own score, it is a "soft" check. The checks that can dent it are the "hard" ones a lender makes when you apply for a loan or card.</p>
<p>Another mix-up: the <strong>credit score</strong> and the <strong>credit report</strong> are not the same. The report is the full list of your loans, cards and payments. The score is the one number made from it. If your score looks wrong, read the report: a loan you never took or a payment marked late by mistake can be corrected by raising a dispute with the bureau.</p>
<h2>Where you'll see it</h2>
<ul>
<li>When you apply for a home, vehicle or personal loan, or a credit card.</li>
<li>In the free full credit report, with your score, that each credit bureau must give you once a calendar year on request (RBI rule, as of December 2026).</li>
<li>In SMS or email alerts that bureaus send when your report is accessed. If you did not apply for anything, take a closer look.</li>
</ul>
<p>Learn more plain-English money terms on <a href="https://moneyviel.com/money-words/">MoneyViel Money Words</a>, and see how your whole money picture looks with the free <a href="https://moneyviel.com/money-tools/financial-health-score/">Financial Health Score</a>.</p>""",
 small_step='Set a phone reminder 3 days before every card and EMI due date this month, and check how much of your card limit you are using today.',
 jetpack_message=f"Does checking YOUR credit score lower it? Nope. 🙅\n\nA credit score shows lenders how reliably you repay. What really moves it: paying on time and using little of your limit.\n\n{r(spent)} spent on a {r(limit)} limit = {use_pct}% used. The rule of thumb: under {rule}%.\n\nWhat's your card-use %? 👇\n\n#MoneyViel #PersonalFinance #CreditScore #MoneyWords",
 x_caption=f"Credit score in one line: a 3-digit number that shows lenders how reliably you repay. Pay on time, keep card use well under {rule}% of the limit. {r(spent)} on a {r(limit)} limit = {use_pct}% used. Checking your own score does not lower it. #MoneyViel #PersonalFinance",
 linkedin_hook='Your credit score is your repayment history turned into one number.',
 linkedin_bullets=['Paying every EMI and card bill on time matters most.', f'Keep card use well under {rule}% of the limit ({r(rule_amt)} on {r(limit)}).', 'Checking your own score is a soft check and does not lower it.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #CreditScore',
 yt_title='Credit Score Explained: Spot What Hurts YOUR Score #MoneyViel #shorts',
 yt_desc_hook=f'Credit score explained in 50 seconds: one line on this list quietly pulls the score down. Can you spot it before the timer ends?',
 tool_name='Financial Health Score', tool_path='moneyviel.com/money-tools/financial-health-score',
 yt_hashtags='#CreditScore #MoneyWords',
 yt_tags='credit score, what is credit score, credit score explained, how credit score works, how to improve credit score, credit utilisation, credit report, money words',
 featured=dict(title='What Is a Credit Score?', emoji='📊', badge='MONEY WORD', lines='What Is a|Credit Score?'),
 pinned_question='Old unused card with no fee: would YOU close it or keep it open? 👇',
 theme='debt and credit',
 short=dict(format='spot', label='MONEY WORD', hook=dict(text='Is YOUR card hurting your score?', emoji='📊'),
  promise='Spot it in 10 seconds',
  scenes=[dict(type='spot', title='Your month', q='What hurts YOUR score?', lines=[{'t': 'EMI paid on time', 'v': r(5000)}, {'t': f'Card: {use_pct}% of limit', 'v': r(spent)}, {'t': 'Checked own score', 'v': r(0)}, {'t': 'Phone bill paid', 'v': r(499)}], answer=1, why=f'{use_pct}% of the limit used looks stretched. Aim under {rule}%.'),
          dict(type='question', open=True, q='Old unused card, no fee. Close or keep?', options=[{'t': 'Close it: less temptation', 'e': '✂️'}, {'t': 'Keep it: longer history', 'e': '🕰️'}], answer=0, why='Both can be right. Keep it if it never tempts you.')],
  end=dict(lines=['Spotted it? Nice 💪', 'Missed it? Save this'], cta='Comment A or B 👇')),
 mv_tldr=['A credit score shows lenders how reliably you repay.', 'In India it usually runs from 300 to 900 (as of December 2026).', f'Pay on time and keep card use well under {rule}% of the limit.', 'Checking your own score does not lower it.'],
 mv_try='Set a reminder 3 days before every card and EMI due date this month, and check what share of your card limit you are using.',
 mv_quiz=[{'q': f'Card limit {r(limit)}, spend {r(spent)}. What share of the limit is used?', 'o': ['9%', f'{use_pct}%', '30%'], 'a': 1, 'why': f'{r(spent)} ÷ {r(limit)} = {use_pct}%.'},
          {'q': 'You check your own credit score. What happens to it?', 'o': ['It drops a little', 'Nothing, it is a soft check', 'It goes up'], 'a': 1, 'why': 'Checking your own score is a soft check; only hard checks by lenders can dent it.'}],
 quora_title='Does checking YOUR credit score lower it?',
 quora_lines=['No. Checking your own score is a "soft" check. Only "hard" checks by lenders, when you apply, can dent it.', 'What moves the score most: paying every EMI and card bill on time, and using only a small part of your card limit.', f'Example: {r(spent)} spent on a {r(limit)} limit = {use_pct}% used. A common rule of thumb is under {rule}%.', 'In India each credit bureau must give you one free full credit report with your score every calendar year (RBI rule, as of December 2026).'],
 checks=c1))

# ---------------- Fri 11 Dec: Weekend Challenge: map next year's big bills ----------------
ins_y, fees_y, fest_y, repair_y = 12000, 15000, 6000, 3000
big_y = ins_y + fees_y + fest_y + repair_y; big_m = big_y // 12
assert big_y == 36000 and big_m == 3000
c2 = [{'claim': 'Yearly big bills found', 'computed': f'{r(ins_y)} + {r(fees_y)} + {r(fest_y)} + {r(repair_y)} = {r(big_y)}'},
      {'claim': 'Monthly amount to set aside', 'computed': f'{r(big_y)} ÷ 12 = {r(big_m)}'}]
ITEMS.append(dict(
 date='2026-12-11', weekday='Friday', category=66, kind='challenge',
 title="Weekend Challenge: Map Next Year's Big Bills on One Page", slug='weekend-challenge-map-next-years-big-bills',
 excerpt=f'This weekend, list every big bill coming in 2027 on one page with its month. Add them up and divide by 12, so none of them becomes a shock.',
 content_html=f"""<p>This weekend's challenge: <strong>take one sheet of paper and write down every big bill that will come in 2027, with the month it is due.</strong> Insurance renewals, school or course fees, festivals, birthdays, vehicle service, yearly memberships. One page, twelve months.</p>
<p>It takes about 30 minutes, and it turns next year's "surprises" into a plan. Most big bills are not surprises at all. We just forget them until the month they arrive.</p>
<h2>Why it helps</h2>
<p>Say you find four big yearly costs: insurance renewal {r(ins_y)}, school fees {r(fees_y)}, festivals {r(fest_y)} and a vehicle service {r(repair_y)}. Together that is <strong>{r(big_y)}</strong> in a year. Paid in the month they come, some months will feel impossible.</p>
<p>But {r(big_y)} ÷ 12 = <strong>{r(big_m)} a month</strong>. Set that aside on every salary day and each bill finds its money already waiting. This is the idea of a sinking fund, made real for your own year.</p>
<h2>How to do it, step by step</h2>
<ol>
<li><strong>Draw 12 boxes,</strong> one for each month of 2027.</li>
<li><strong>Look back at this year.</strong> Scroll your bank statement and card bills for anything that came once or twice: renewals, fees, repairs, gifts.</li>
<li><strong>Write each bill in its month,</strong> with a rough amount. Round up a little.</li>
<li><strong>Circle your most expensive month.</strong> That is the month to prepare for first.</li>
<li><strong>Add everything up and divide by 12.</strong> That is your monthly "big bills" amount.</li>
</ol>
<h2>How to note the result</h2>
<p>At the bottom of the page write three things: the yearly total, the monthly amount, and your most expensive month. Stick the page inside a cupboard door or keep a photo on your phone.</p>
<p>If the monthly number feels too big, that is useful too. You have found it now, with a whole year to adjust, instead of in the shop or at the counter.</p>
<h2>Your call: monthly or in one go?</h2>
<p>Some families set aside the monthly amount from salary. Others plan to pay big bills from a yearly bonus. Both can work: monthly saving is steady and does not depend on anything, while a bonus works only if it surely comes, and it means the bonus is spent before it arrives. Which suits your home better?</p>
<p>Track your progress through the year with the <a href="https://moneyviel.com/money-tools/52-week-challenge/">52-Week Challenge</a>, and plan festival costs in detail with the <a href="https://moneyviel.com/money-tools/festival-budget-planner/">Festival Budget Planner</a>.</p>""",
 small_step=f'Draw 12 boxes for 2027, write every big bill in its month, add them up and divide by 12. That is your monthly "big bills" amount.',
 jetpack_message=f"Which month of 2027 will be YOUR most expensive? 🗓️\n\nThis weekend: one page, 12 boxes, every big bill in its month.\n\nInsurance + fees + festivals + a service = {r(big_y)} a year = just {r(big_m)} a month if you start now.\n\nWho's in? 👇\n\n#MoneyViel #PersonalFinance #WeekendChallenge #Budgeting",
 x_caption=f"Which month of 2027 will be YOUR most expensive? This weekend: 12 boxes, every big bill in its month. {r(big_y)} of yearly bills = {r(big_m)} a month if you start now. Who's in? #MoneyViel #PersonalFinance",
 linkedin_hook='Most big bills are not surprises. We just forget them until the month they arrive.',
 linkedin_bullets=['List every big 2027 bill on one page, by month.', f'{r(big_y)} of yearly bills = {r(big_m)} a month.', 'Circle your most expensive month and prepare for it first.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Budgeting',
 yt_title="Plan Next Year's Big Bills: Rate YOUR Money Habits #MoneyViel #shorts",
 yt_desc_hook=f"Plan next year's big bills on one page. Count your yeses, then try this weekend's 30-minute challenge.",
 tool_name='52-Week Challenge', tool_path='moneyviel.com/money-tools/52-week-challenge',
 yt_hashtags='#WeekendChallenge #Budgeting',
 yt_tags="plan yearly expenses, annual bills, yearly budget planner, sinking fund, budget for next year, new year money plan, weekend money challenge, budgeting tips",
 featured=dict(title="Map Next Year's Big Bills", emoji='🗓️', badge='WEEKEND CHALLENGE', lines="Map Next Year's|Big Bills on One Page"),
 pinned_question='Which month is your most expensive: April, October, December or another? 👇',
 theme='salary and budgeting',
 short=dict(format='rate', label='WEEKEND CHALLENGE', hook=dict(text="Will 2027's bills surprise YOU?", emoji='🗓️'),
  promise='Rate yourself in 20 seconds',
  scenes=[dict(type='rate', items=['I know my renewals', "I know 2027's fees", 'I save for big bills', 'I know my peak month'], meaning=['4? You plan ahead 💪', '2–3? Almost there', '0–1? Start the map']),
          dict(type='question', open=True, q=f'Yearly bills: {r(big_y)}. How will YOU pay?', options=[{'t': f'{r(big_m)} a month', 'e': '🔁'}, {'t': 'All from a bonus', 'e': '🎁'}], answer=0, why='Monthly is steady. A bonus plan needs a sure bonus.')],
  end=dict(emoji='🗓️', lines=['12 boxes. Every big bill. One page.'], cta='Comment A or B 👇')),
 mv_tldr=['List every big 2027 bill on one page, with its month.', f'Add them up and divide by 12: {r(big_y)} ÷ 12 = {r(big_m)}.', 'Circle your most expensive month and prepare for it first.', 'Keep the page where you will see it.'],
 mv_try='Draw 12 boxes for 2027, write each big bill in its month, add them up and divide by 12.',
 mv_quiz=[{'q': f'Your big yearly bills add up to {r(big_y)}. How much a month covers them?', 'o': [r(1200), r(big_m), r(6000)], 'a': 1, 'why': f'{r(big_y)} ÷ 12 = {r(big_m)}.'},
          {'q': 'Where is the best place to find last year\'s big bills?', 'o': ['Your memory', 'Bank statements and card bills', 'A friend\'s budget'], 'a': 1, 'why': 'Statements show every renewal, fee and repair you actually paid.'}],
 quora_title="Which month of next year will be YOUR most expensive?",
 quora_lines=['Most big bills are not surprises: renewals, fees, festivals and repairs come every year.', 'Draw 12 boxes and write each 2027 bill in its month. Your bank statement shows what came this year.', f'Add them up and divide by 12. Example: {r(big_y)} ÷ 12 = {r(big_m)} a month.', 'Set that aside on salary day and each bill finds its money waiting.'],
 checks=c2))

# ---------------- Sat 12 Dec: Family Money (cast): Grandpa Soren's gift envelope ----------------
env, people = 500, 5; per_gift = env // people; first = 400; left = env - first; rest = people - 1; each_rest = left // rest
assert per_gift == 100 and left == 100 and each_rest == 25
c3 = [{'claim': 'Even split', 'computed': f'{g(env)} ÷ {people} = {g(per_gift)} a gift'},
      {'claim': "Ronnie's first gift", 'computed': f'{g(env)} − {g(first)} = {g(left)} left'},
      {'claim': 'Left for the other four', 'computed': f'{g(left)} ÷ {rest} = {g(each_rest)} each'}]
ITEMS.append(dict(
 date='2026-12-12', weekday='Saturday', category=66, kind='family',
 title="Family Money: Grandpa Soren's Gift Envelope Game", slug='family-money-grandpa-soren-gift-envelope',
 excerpt='Give each child one envelope with a fixed gift budget for the whole family. They plan, choose and learn that one big buy shrinks the rest.',
 content_html=f"""<p>Here is a 15-minute money activity for the gift season: <strong>the gift envelope.</strong> Give each child one envelope with a fixed amount for ALL the gifts they want to give. They write the list, split the money, and choose. When the envelope is empty, it is empty.</p>
<p>Children learn three big ideas in one evening: money is limited, every choice changes the next one, and a thoughtful gift does not need to be expensive.</p>
<h2>How Grandpa Soren did it</h2>
<p>Mr. Hoot remembers this one fondly. Every December, when the Viel children were small, Grandpa Soren handed each of them a paper envelope. Inside was {g(env)}, and on the front he wrote: "Gifts for 5 people. Plan first."</p>
<p>The year Ronnie was about nine, he skipped the planning. On the first shopping trip he saw a remote-control car for his big brother Victor and spent {g(first)} on it, all in one go. On the way home he counted: {g(env)} − {g(first)} = <strong>{g(left)} left</strong> for four more people. That is {g(each_rest)} each.</p>
<p>Soren did not rescue him, and did not scold him either. He just asked, "So what can you make for {g(each_rest)}?" Ronnie spent that weekend baking biscuits with Grandma Rosa and drawing cards. Nia still has hers. "Best card I ever got," she says. Victor laughs: "And the car broke in a week." Mr. Hoot adds: "The cheapest gift in the house lasted the longest."</p>
<h2>The 15-minute game, step by step</h2>
<ol>
<li><strong>Pick the amount.</strong> Something your family is comfortable with. Put it in an envelope (or write it on one, for older children who pay online with you).</li>
<li><strong>Write the list.</strong> Who gets a gift? Write each name.</li>
<li><strong>Split it first.</strong> Even split: {g(env)} ÷ {people} people = {g(per_gift)} each. Or a planned split, if one gift matters more.</li>
<li><strong>Shop with the list.</strong> The envelope comes along; the list decides.</li>
<li><strong>Talk after.</strong> What went well? What would they change next year?</li>
</ol>
<h2>Tips by age</h2>
<ul>
<li><strong>Ages 5–8:</strong> use real notes and coins and only 2–3 names. Let them hold the envelope.</li>
<li><strong>Ages 9–12:</strong> let them do the split and compare two shops. Suggest one handmade gift.</li>
<li><strong>Ages 13+:</strong> let them add their own savings if they want a bigger gift, and keep a small written record of what they spent.</li>
</ul>
<h2>Your call: step in, or let them learn?</h2>
<p>If your child is about to spend most of the envelope on the first gift, do you stop them, or let it happen, as Soren did? Both are fair. Stepping in protects the plan and avoids tears. Letting it happen teaches the lesson for life while the amounts are small. Many parents choose a middle way: one gentle question ("How much will be left for the others?") and then let the child decide.</p>
<p>Never laugh at a choice or compare children. The point is practice, not perfection.</p>
<p>Find more money games for children on <a href="https://moneyviel.com/kids/">Pip's Money Club</a>, and plan the whole season's costs with the <a href="https://moneyviel.com/money-tools/festival-budget-planner/">Festival Budget Planner</a>.</p>
<p><em>Amounts in ₹. The same maths works in any currency.</em></p>""",
 small_step='Tonight, give each child an envelope with a fixed gift budget and a list of names. Ask them to split it before they shop.',
 jetpack_message=f"Your child spends most of the gift money on gift #1. Do YOU step in, or let them learn? 🎁\n\nGrandpa Soren's envelope: {g(env)} for 5 gifts. Ronnie spent {g(first)} on one, leaving {g(each_rest)} each for the rest. Cue homemade biscuits and the best cards ever.\n\nWhat would you do? 👇\n\n#MoneyViel #PersonalFinance #KidsAndMoney #FamilyMoney",
 x_caption=f"Your child spends {g(first)} of a {g(env)} gift envelope on gift #1. Step in, or let them learn? Grandpa Soren let Ronnie learn. The homemade cards won. What would you do? #MoneyViel #PersonalFinance",
 linkedin_hook='One envelope can teach a child more about budgets than a lecture.',
 linkedin_bullets=['Give a fixed gift budget for the whole list.', 'Split it before shopping: one big buy shrinks the rest.', 'Small amounts make mistakes cheap and lessons lasting.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Parenting',
 yt_title='Teach Kids Budgeting: Step In or Let Them Learn? #MoneyViel #shorts',
 yt_desc_hook=f"Teach kids budgeting with one gift envelope. Your child just spent {g(first)} of {g(env)} on the first gift: would you step in?",
 tool_name='Festival Budget Planner', tool_path='moneyviel.com/money-tools/festival-budget-planner',
 yt_hashtags='#KidsAndMoney #Parenting',
 yt_tags='teach kids budgeting, money for kids, gift budget for kids, teach kids about money, family money talk, parenting money tips, holiday gift budget, financial literacy for kids',
 featured=dict(title="Grandpa Soren's Gift Envelope", emoji='🎁', badge='FAMILY MONEY', lines="Grandpa Soren's|Gift Envelope Game"),
 pinned_question='Would you step in or let them learn? Comment A or B 👇',
 theme='family money tools',
 short=dict(format='thisorthat', label='FAMILY MONEY', hook=dict(text='Gift money gone on gift 1. Now what?', emoji='🎁'),
  promise='Two real parent choices', promise_sub='No wrong answers. Just YOU ✋',
  scenes=[dict(type='thisorthat', open=True, q=f'{g(first)} of {g(env)} spent on gift 1. 4 gifts to go.',
   a=dict(e='✋', title='Step in now', lines=['Rescue the plan'], result='Plan saved'), b=dict(e='🌱', title='Let them learn', lines=[f'{g(each_rest)} each for the rest'], result='Cheap lesson'),
   answer='a', why='Both are fair. Small sums, cheap lessons.'),
          dict(type='thisorthat', open=True, q='Who pays for a bigger gift?',
   a=dict(e='✉️', title='Only the envelope', lines=['Same limit for all'], result='Learns to plan'), b=dict(e='🐷', title='Their own savings', lines=['They choose the trade-off'], result='Learns trade-offs'),
   answer='a', why='Fixed limits teach planning. Own savings teach choice.')],
  end=dict(emoji='🎁', lines=['One envelope. One list. Plan first.'], cta='Comment A or B 👇')),
 mv_tldr=['Give each child one envelope with a fixed budget for all gifts.', f'Split it first: {g(env)} ÷ {people} people = {g(per_gift)} each.', 'One big buy shrinks the rest; small amounts make lessons cheap.', 'Ask one gentle question, then let the child decide.'],
 mv_try='Give each child an envelope with a fixed gift budget and a list of names, and ask them to split it before shopping.',
 mv_quiz=[{'q': f'The envelope has {g(env)}. {g(first)} goes on the first gift. How much is left for each of the other 4?', 'o': [g(100), g(each_rest), g(80)], 'a': 1, 'why': f'{g(env)} − {g(first)} = {g(left)}; {g(left)} ÷ 4 = {g(each_rest)}.'},
          {'q': 'What is the main idea of the gift envelope?', 'o': ['Gifts must be expensive', 'Money is limited, so plan the split first', 'Children should never choose'], 'a': 1, 'why': 'A fixed amount teaches planning and choosing.'}],
 quora_title='Your child spends most of the gift money on one gift. Do YOU step in?',
 quora_lines=['Try the gift envelope: one fixed amount for all the gifts a child wants to give.', f"In this Mr. Hoot story, Ronnie spent {g(first)} of {g(env)} on one gift and had {g(each_rest)} each for four more.", 'His grandfather did not rescue or scold him. He asked what Ronnie could make. The homemade cards were the hit.', 'Both stepping in and letting them learn are fair. Small amounts make the lesson cheap.'],
 checks=c3))

# ---------------- Sun 13 Dec: Quiz: Inflation ----------------
infl = 6; basket = 1000; next_yr = basket * (100 + infl) // 100; assert next_yr == 1060
dbl = 72 // infl; assert dbl == 12
sav = 4; real = (1 + sav / 100) / (1 + infl / 100) - 1; assert -0.02 < real < -0.018   # about −1.9% a year
trip = 50000; trip2 = round(trip * (1 + infl / 100) ** 2); assert trip2 == 56180; trip_gap = trip2 - trip; assert trip_gap == 6180
c4 = [{'claim': 'Q1 basket next year at assumed 6%', 'computed': f'{r(basket)} × 1.06 = {r(next_yr)}'},
      {'claim': 'Q2 rule of 72', 'computed': f'72 ÷ {infl} = {dbl} years'},
      {'claim': 'Q3 real change', 'computed': f'1.04 ÷ 1.06 − 1 = {real*100:.2f}% a year (about 2% less buying power)'},
      {'claim': 'Short open beat: trip in 2 years', 'computed': f'{r(trip)} × 1.06² = {r(trip2)} ({r(trip_gap)} more)'}]
ITEMS.append(dict(
 date='2026-12-13', weekday='Sunday', category=38, kind='quiz',
 title='Quiz: 3 Questions on Inflation and Your Money', slug='quiz-3-questions-inflation',
 excerpt='Three quick questions on inflation: what prices do in a year, how fast they can double, and why savings must beat rising prices.',
 content_html=f"""<p>Inflation means prices rise over time, so the same money buys a little less each year. It is one of the most searched money words, and one of the most useful to understand. Try these three questions, then check the answers below. All rates here are assumed for learning, not predictions.</p>
<h2>Question 1</h2>
<p>A basket of groceries costs {r(basket)} today. If prices rise by an assumed {infl}% in a year, what will the same basket cost next year?</p>
<p>A. {r(1006)}<br>B. {r(next_yr)}<br>C. {r(1600)}</p>
<h2>Question 2</h2>
<p>At an assumed {infl}% a year, roughly how long until prices double?</p>
<p>A. About 6 years<br>B. About {dbl} years<br>C. About 30 years</p>
<h2>Question 3</h2>
<p>Your savings earn an assumed {sav}% a year. Prices rise by an assumed {infl}% a year. What happens to what your savings can buy?</p>
<p>A. It grows by {sav}% a year<br>B. It stays the same<br>C. It shrinks by about 2% a year</p>
<h2>Answers</h2>
<p><strong>1. B, {r(next_yr)}.</strong> {r(basket)} × {infl}% = {r(next_yr - basket)} more, so {r(next_yr)}. The basket did not change; the price did.</p>
<p><strong>2. B, about {dbl} years.</strong> A quick shortcut called the "rule of 72": divide 72 by the yearly rate. 72 ÷ {infl} = {dbl}. It is an estimate, not an exact answer, but it is a handy way to feel how fast prices can grow.</p>
<p><strong>3. C, it shrinks by about 2% a year.</strong> Your money grows by {sav}%, but prices grow by {infl}%. Worked out exactly, 1.04 ÷ 1.06 is about 0.981, so your savings buy about 1.9% less each year. The number in your account goes up, but what it buys goes down. That is why long-term money needs a plan that aims to beat inflation, while money for the next year or two is usually kept safe and easy to reach.</p>
<h2>What your score means</h2>
<ul>
<li><strong>3 out of 3:</strong> you understand the quiet force behind every price tag.</li>
<li><strong>2 out of 3:</strong> nearly there. Try the rule of 72 on one of your own goals.</li>
<li><strong>0 or 1:</strong> no problem. Read Question 3's answer once more; it is the big one.</li>
</ul>
<p>See what today's money will be worth later with the <a href="https://moneyviel.com/money-tools/inflation-calculator/">Inflation Calculator</a>.</p>
<h2>Check your full money health</h2>
<p>Want to see your whole money picture in two minutes? Take the free <a href="https://moneyviel.com/money-tools/money-health-report/">Money Health Report</a>.</p>
<p><strong>Quote of the week:</strong> "Prices rise quietly. Plans have to rise on purpose."</p>""",
 small_step='Pick one goal that is 5+ years away. Use the rule of 72 with an assumed rate to see how much its price might grow, and note it next to the goal.',
 jetpack_message=f"Can YOU get 3 out of 3 on inflation? 📈\n\nQ1: Groceries cost {r(basket)} today. Prices rise an assumed {infl}%. Next year's bill?\n\nAnswers + 2 more questions on the blog. Comment your score! 👇\n\n#MoneyViel #PersonalFinance #Inflation #MoneyQuiz",
 x_caption=f"Can YOU get 3/3? Q1: {r(basket)} of groceries, prices up an assumed {infl}%: next year's bill? Q2: how fast do prices double at {infl}%? Q3: savings at {sav}%, prices at {infl}%: richer or poorer? #MoneyViel #PersonalFinance",
 linkedin_hook='Your account balance can go up while your buying power goes down.',
 linkedin_bullets=[f'At an assumed {infl}%, a {r(basket)} basket costs {r(next_yr)} next year.', f'Rule of 72: 72 ÷ {infl} = about {dbl} years for prices to double.', f'Savings at {sav}% with prices at {infl}% buy about 2% less each year.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Inflation',
 yt_title='Inflation Quiz: Can YOU Get 2/2, Plus One Big Choice? #MoneyViel #shorts',
 yt_desc_hook=f'Inflation quiz: what rising prices do to your savings, plus one real choice with no wrong answer. Keep score and comment!',
 tool_name='Inflation Calculator', tool_path='moneyviel.com/money-tools/inflation-calculator',
 yt_hashtags='#Inflation #MoneyQuiz',
 yt_tags='inflation quiz, what is inflation, inflation explained, rule of 72, inflation and savings, real return, money quiz, financial literacy',
 featured=dict(title='Inflation Quiz', emoji='📈', badge='QUIZ', lines='Inflation and Your|Money: 3 Questions'),
 pinned_question='A ₹50,000 trip: go this year, or wait 2 years and save more? 👇',
 theme='saving and investing basics',
 short=dict(format='quiz', label='QUIZ', hook=dict(text='Are YOUR savings quietly shrinking?', emoji='📈'),
  promise='2 questions + 1 big choice',
  scenes=[dict(type='question', q=f'At an assumed {infl}%, prices double in…?', options=[{'t': '6 years', 'e': '⏱️'}, {'t': f'{dbl} years', 'e': '⏱️'}, {'t': '30 years', 'e': '⏱️'}], answer=1, why=f'Rule of 72: 72 ÷ {infl} = about {dbl} years.'),
          dict(type='question', q=f'Savings {sav}%, prices {infl}%. Buying power?', options=[{'t': f'Grows {sav}% a year', 'e': '📈'}, {'t': 'Stays the same', 'e': '➖'}, {'t': 'Falls ~2% a year', 'e': '📉'}], answer=2, why='The balance grows, but prices grow faster.'),
          dict(type='question', open=True, q=f'{r(trip)} trip. Go now, or wait 2 years?', options=[{'t': 'Go this year', 'e': '✈️'}, {'t': 'Wait, save more', 'e': '⏳'}], answer=0, why=f'Trip may cost {r(trip_gap)} more later (assumed {infl}%). Waiting avoids debt.')],
  end=dict(lines=["2/2? You're ready 💪", '1/2? Almost there', '0/2? Save and retry'], cta='Comment your score 👇')),
 mv_tldr=['Inflation means the same money buys a little less each year.', f'At an assumed {infl}%, a {r(basket)} basket costs {r(next_yr)} next year.', f'Rule of 72: 72 ÷ {infl} = about {dbl} years for prices to double.', f'Savings at {sav}% with prices at {infl}% lose about 2% buying power a year.'],
 mv_try='Pick one goal 5+ years away and use the rule of 72 with an assumed rate to see how much its price might grow.',
 mv_quiz=[{'q': f'Groceries cost {r(basket)}. Prices rise an assumed {infl}%. Next year?', 'o': [r(1006), r(next_yr), r(1600)], 'a': 1, 'why': f'{r(basket)} × 1.06 = {r(next_yr)}.'},
          {'q': f'At an assumed {infl}% a year, prices double in about…', 'o': ['6 years', f'{dbl} years', '30 years'], 'a': 1, 'why': f'Rule of 72: 72 ÷ {infl} = {dbl}.'}],
 quora_title='Can YOU answer these 3 questions about inflation?',
 quora_lines=[f'1. Groceries cost {r(basket)}; prices rise an assumed {infl}%. Next year: {r(next_yr)}.', f'2. At an assumed {infl}%, prices double in about {dbl} years (rule of 72: 72 ÷ {infl}).', f'3. Savings earning {sav}% while prices rise {infl}% buy about 2% less each year.', 'The number in your account can go up while what it buys goes down.'],
 checks=c4))

# ---------------- Mon 14 Dec: Myth or Fact: small EMIs never hurt ----------------
e1, e2, e3 = 1500, 2000, 2500; emi_m = e1 + e2 + e3; emi_y = emi_m * 12
assert emi_m == 6000 and emi_y == 72000
pay_m = 40000; pct_now = emi_m * 100 // pay_m; new_emi = 2000; pct_new = (emi_m + new_emi) * 100 // pay_m
assert pct_now == 15 and pct_new == 20
c5 = [{'claim': 'Three EMIs a month', 'computed': f'{r(e1)} + {r(e2)} + {r(e3)} = {r(emi_m)}'},
      {'claim': 'Per year', 'computed': f'{r(emi_m)} × 12 = {r(emi_y)}'},
      {'claim': 'Share of take-home now', 'computed': f'{r(emi_m)} ÷ {r(pay_m)} = {pct_now}%'},
      {'claim': 'With one more EMI', 'computed': f'({r(emi_m)} + {r(new_emi)}) ÷ {r(pay_m)} = {pct_new}%'}]
ITEMS.append(dict(
 date='2026-12-14', weekday='Monday', category=66, kind='myth',
 title='Myth or Fact: Small EMIs Never Hurt Your Budget', slug='myth-or-fact-small-emis-never-hurt-budget',
 excerpt=f'Myth. Small EMIs add up and lock away future pay. Three of {r(e1)}, {r(e2)} and {r(e3)} take {r(emi_y)} of your income in a year.',
 content_html=f"""<p><strong>Verdict: Myth.</strong> One small EMI may be easy to carry, but EMIs rarely stay alone. Each one quietly books a piece of your future salary before it arrives, and together they can squeeze the money you need for savings and surprises.</p>
<p>The trouble is that we judge each EMI by itself: "It's only {r(e1)} a month." We almost never add them up.</p>
<h2>A simple ₹ example</h2>
<p>Sameer takes home {r(pay_m)} a month. Over a year, he picked up three "small" EMIs:</p>
<ul>
<li>A phone: {r(e1)} a month</li>
<li>A sofa: {r(e2)} a month</li>
<li>A laptop: {r(e3)} a month</li>
</ul>
<p>Together that is {r(emi_m)} a month, or {r(emi_m)} × 12 = <strong>{r(emi_y)} a year</strong> that is already spoken for. That is {pct_now}% of his take-home pay, gone before the month starts. Add one more {r(new_emi)} EMI and it becomes {pct_new}%.</p>
<p>None of these EMIs felt big. But {r(emi_y)} a year could have been a full emergency fund, a festival paid in cash, or a strong start on a long-term goal.</p>
<h2>Why the myth feels true</h2>
<p>Shops show the monthly number in big letters and the total in small ones. "Only {r(e2)} a month" sounds lighter than "{r(e2 * 12)} over a year". And "no-cost" offers can still carry processing fees or a higher price than paying at once, so read the full cost before you sign.</p>
<h2>What to do instead</h2>
<ul>
<li><strong>Add up every EMI</strong> you pay today, and divide by your take-home pay. Know your percentage.</li>
<li><strong>Use a "one EMI at a time" rule</strong> for wants like gadgets and furniture: finish one before starting another.</li>
<li><strong>Save first, buy later</strong> where you can. Saving the same monthly amount for a few months often means you pay once, with no fees.</li>
</ul>
<p>Before you say yes to the next "easy monthly payment", ask three quick questions: What is the total I will pay? What else is already booked from my salary? And if my income stopped for two months, could I still pay this?</p>
<h2>Your call</h2>
<p>Sameer's EMIs take {pct_now}% of his pay. A new phone offer would add {r(new_emi)} a month and take it to {pct_new}%. A common rule of thumb is to keep all EMIs well under a third of take-home pay, so on paper it fits. Would you take it, or wait until one EMI ends? Both can be reasonable: it fits the rule, but his emergency fund is still thin. What matters is choosing with the total in front of you, not just the monthly number.</p>
<p>Before any new EMI, check the full cost with <a href="https://moneyviel.com/money-tools/before-you-borrow/">Before You Borrow</a>, and sort needs from wants with the <a href="https://moneyviel.com/money-tools/needs-vs-wants/">Needs vs Wants</a> tool.</p>""",
 small_step="Write down every EMI you pay today, add them up, and divide by your monthly take-home pay. Note your percentage where you'll see it before your next purchase.",
 jetpack_message=f"\"It's only {r(e1)} a month\"... sound familiar? 📱\n\nMyth: small EMIs never hurt. Three of {r(e1)}, {r(e2)} and {r(e3)} = {r(emi_y)} a year, booked before your salary arrives.\n\nDo YOU know your total EMI %? 👇\n\n#MoneyViel #PersonalFinance #MythOrFact #EMI",
 x_caption=f"Myth: small EMIs never hurt. {r(e1)} + {r(e2)} + {r(e3)} a month = {r(emi_y)} a year, booked before your salary arrives. Add up every EMI and know your %. Do YOU know yours? #MoneyViel #PersonalFinance",
 linkedin_hook='No single EMI looks big. Together they can book a big slice of next year\'s salary.',
 linkedin_bullets=['We judge each EMI alone and almost never add them up.', f'{r(e1)} + {r(e2)} + {r(e3)} a month = {r(emi_y)} a year.', 'Know your total EMI share of take-home pay before adding one more.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #DebtFree',
 yt_title='Small EMIs Myth: Guess What 3 EMIs Cost YOU a Year #MoneyViel #shorts',
 yt_desc_hook=f'Small EMIs never hurt your budget? Guess what three small EMIs really cost in a year, then make one real choice.',
 tool_name='Before You Borrow tool', tool_path='moneyviel.com/money-tools/before-you-borrow',
 yt_hashtags='#EMI #MythOrFact',
 yt_tags='small emis, emi budget, too many emis, no cost emi, emi to income ratio, buy now pay later, debt free tips, myth or fact',
 featured=dict(title='Small EMIs Never Hurt?', emoji='📱', badge='MYTH OR FACT', lines='Small EMIs Never|Hurt Your Budget?'),
 pinned_question=f'EMIs at {pct_now}% of pay. Add a {r(new_emi)} phone EMI, or wait for one to end? 👇',
 theme='debt and credit',
 short=dict(format='guess', label='MYTH OR FACT', hook=dict(text='Are YOUR "small" EMIs really small?', emoji='📱'),
  promise='Guess the yearly total',
  scenes=[dict(type='guess', q=f'3 small EMIs = {r(emi_m)} a month. A year?', options=[r(6000), r(54000), r(emi_y)], answer=2, value=emi_y, prefix='₹', why=f'{r(emi_m)} a month × 12 = {r(emi_y)} a year.'),
          dict(type='question', open=True, q=f'EMIs take {pct_now}% of pay. New phone EMI?', options=[{'t': f'Take it (EMIs hit {pct_new}%)', 'e': '📱'}, {'t': 'Wait for now', 'e': '⏳'}], answer=0, why='It fits a common rule, but the safety fund is thin.')],
  end=dict(lines=['Small EMIs add up. Know your total %.'], cta='Comment A or B 👇')),
 mv_tldr=['Small EMIs add up and book future salary in advance.', f'{r(e1)} + {r(e2)} + {r(e3)} a month = {r(emi_y)} a year.', 'Add up every EMI and know your share of take-home pay.', 'Check the full cost, not only the monthly number.'],
 mv_try='Add up every EMI you pay today and divide by your take-home pay. Keep that percentage in mind before your next purchase.',
 mv_quiz=[{'q': f'Three EMIs of {r(e1)}, {r(e2)} and {r(e3)}. What do they cost in a year?', 'o': [r(6000), r(54000), r(emi_y)], 'a': 2, 'why': f'{r(emi_m)} × 12 = {r(emi_y)}.'},
          {'q': f'Take-home pay {r(pay_m)}, EMIs {r(emi_m)}. What share of pay goes to EMIs?', 'o': ['6%', f'{pct_now}%', '40%'], 'a': 1, 'why': f'{r(emi_m)} ÷ {r(pay_m)} = {pct_now}%.'}],
 quora_title='Do small EMIs really not matter?',
 quora_lines=['Myth. Each EMI looks small alone, but they add up and book your future salary.', f'Example: {r(e1)} + {r(e2)} + {r(e3)} = {r(emi_m)} a month = {r(emi_y)} a year.', f'On {r(pay_m)} take-home, that is {pct_now}% gone before the month starts.', 'Add up every EMI, know your percentage, and check the full cost of any new one.'],
 checks=c5))

# ---------------- Tue 15 Dec: Story (cast): Ronnie's "easy task" message ----------------
# Ties into the Ronnie saga (Pinterest 14-20 Dec, his first paycheck): set in the week BEFORE his first pay, so it
# reveals nothing about what he does with the pay (saga finale). Facts (verified 7 Dec 2026, FTC consumer alert Aug 2025):
# task scams pay small amounts first, then ask for deposits to "unlock" tasks; real employers never ask you to pay to get paid.
t1, t2 = 150, 300; paid = t1 + t2; dep = 5000; promised = 7500
assert paid == 450 and promised - dep == 2500 and dep - paid == 4550
c6 = [{'claim': 'Small payouts first', 'computed': f'{g(t1)} + {g(t2)} = {g(paid)}'},
      {'claim': 'Net loss if he had paid the deposit and got nothing back', 'computed': f'{g(dep)} − {g(paid)} = {g(dep - paid)}'},
      {'claim': 'Promised profit (bait)', 'computed': f'{g(promised)} − {g(dep)} = {g(promised - dep)}'}]
ITEMS.append(dict(
 date='2026-12-15', weekday='Tuesday', category=66, kind='story',
 title="Story: Ronnie's ₹5,000 'Easy Task' Message", slug='story-ronnie-easy-task-message',
 excerpt=f'A stranger paid Ronnie {g(paid)} for easy tasks, then asked for {g(dep)} to unlock more. The rule that saved him: never pay to get paid.',
 content_html=f"""<p><em>From Mr. Hoot's Money Stories.</em></p>
<p>It was the week before Ronnie Viel's first paycheck. He had started his first job, his wallet was nearly empty, and payday felt very far away. Then a message arrived from a number he did not know: "Part-time work from your phone! Like videos, earn daily. No experience needed."</p>
<p>Mr. Hoot's lesson in this story fits in one line: <strong>a real job never asks you to pay to get paid.</strong> The moment "work" needs your money first, it is not work. It is a trap.</p>
<h2>The easy money</h2>
<p>Ronnie was curious. The tasks really were easy: like three videos, send screenshots. Within an hour, {g(t1)} arrived in his account. The next day, a few more tasks, and {g(t2)} more. {g(t1)} + {g(t2)} = {g(paid)}, for twenty minutes of tapping.</p>
<p>"Bro," he told Nia, "this is better than my actual job." Nia raised an eyebrow. "Your actual job hasn't paid you yet." Mr. Hoot, from his branch, said nothing. He had seen this film before and knew the ending.</p>
<h2>The turning point</h2>
<p>On day three the message changed. "Congratulations! You are now a VIP member. Deposit {g(dep)} to unlock a premium task and receive {g(promised)} today."</p>
<p>{g(promised)} back for {g(dep)}, in one day. Ronnie's thumb hovered. It was nearly all the money he had until payday. And he thought: they already paid me twice. Why would they stop now?</p>
<p>That evening at dinner, he showed the chat to the family. Grandma Rosa read it twice and put the phone face down. "Ronnie, the {g(paid)} was not your pay. It was the bait."</p>
<p>Mira explained how these "task" offers usually work. Small payments come first to build trust. Then come deposits to "unlock" bigger tasks or to "withdraw" your earnings, and each deposit leads to another one. The bigger "earnings" on the screen are just numbers. Consumer-protection agencies in many countries warn about exactly this pattern.</p>
<h2>What happened next</h2>
<p>Ronnie did not pay. He stopped replying, blocked the number, reported the chat in the app, and reported it to the cybercrime helpline where he lives. Had he paid, he would have been {g(dep)} − {g(paid)} = <strong>{g(dep - paid)} down</strong>, the week before his first salary.</p>
<p>A friend from his course was not so lucky: he had paid a {g(dep)} "deposit" the week before, and the group went silent. Ronnie wondered whether to warn the family group chat about it, or keep quiet to spare his friend's pride. In the end he shared the warning without his friend's name. Would you have done the same?</p>
<h2>Mr. Hoot's 3 lessons</h2>
<ol>
<li><strong>Never pay to get paid.</strong> A real employer does not ask for deposits, fees or "unlock" payments.</li>
<li><strong>Small early money is bait, not proof.</strong> Scammers pay a little to take a lot.</li>
<li><strong>Talk before you tap.</strong> Show any "too easy" offer to one person you trust before you send a single rupee.</li>
</ol>
<h2>Try this today</h2>
<p>Tell one person in your family, especially anyone starting their first job, this one rule: "If work asks for your money first, it is not work." Then see how ready your own money is for surprises with the free <a href="https://moneyviel.com/money-tools/money-health-report/">Money Health Report</a>.</p>
<p><em>Amounts in ₹. The same maths works in any currency.</em></p>""",
 small_step='Agree one family rule today: anyone who gets a "pay to earn" or "unlock your earnings" offer shows it to someone else before sending any money.',
 jetpack_message=f"A stranger pays YOU {g(paid)} for liking videos. Then asks for {g(dep)} to \"unlock\" more. 🚩\n\nRonnie almost tapped pay. Grandma Rosa: \"The {g(paid)} was not your pay. It was the bait.\"\n\nRule: never pay to get paid. Share this with someone starting a job 👇\n\n#MoneyViel #PersonalFinance #ScamAlert #TaskScam",
 x_caption=f"A stranger pays you {g(paid)} for liking videos, then asks for {g(dep)} to unlock a 'VIP task'. That {g(paid)} was bait. Rule: a real job never asks you to pay to get paid. Share with someone starting a job. #MoneyViel #PersonalFinance",
 linkedin_hook='"Earn daily from your phone" messages follow one script: pay a little, then take a lot.',
 linkedin_bullets=['Task scams pay small amounts first to build trust.', 'Then they ask for deposits to "unlock" tasks or withdraw.', 'A real employer never asks you to pay to get paid.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #ScamAwareness',
 yt_title="Task Scam Story: What Should Ronnie Do? #MoneyViel #shorts",
 yt_desc_hook=f'A task scam story: a stranger paid Ronnie {g(paid)} for easy tasks, then asked for {g(dep)}. What would YOU do?',
 tool_name='Money Health Report', tool_path='moneyviel.com/money-tools/money-health-report',
 yt_hashtags='#TaskScam #ScamAlert',
 yt_tags='task scam, online job scam, part time job scam, like videos earn money scam, pay to get paid scam, how to spot a job scam, money story, scam awareness',
 featured=dict(title="Ronnie's 'Easy Task' Message", emoji='🚩', badge='STORY', lines="Ronnie's ₹5,000|'Easy Task' Message"),
 pinned_question='Warn the family group, or keep quiet to spare a friend? What would YOU do? 👇',
 theme='scams and safety',
 short=dict(format='chat', label='STORY', hook=dict(text=f'They paid YOU {g(paid)}. Now they want {g(dep)}.', emoji='🚩'),
  promise='Make the smart move',
  scenes=[dict(type='chat', bubbles=[{'from': 'them', 't': 'Like 3 videos, earn daily! 👍'}, {'from': 'them', 't': f'{g(t1)} + {g(t2)} paid to you ✅'}, {'from': 'them', 't': f'VIP task: deposit {g(dep)}, get {g(promised)}! ⏰'}],
   q='What should he do?', options=[{'t': f'Pay {g(dep)} fast', 'e': '💸'}, {'t': 'Test with ₹1,000', 'e': '🤔'}, {'t': 'Block and report', 'e': '🚫'}], answer=2, why=f'Never pay to get paid. The {g(paid)} was bait.'),
          dict(type='question', open=True, q='A friend lost ₹5,000. Warn the family chat?', options=[{'t': 'Yes, no names', 'e': '📣'}, {'t': 'No, keep quiet', 'e': '🤐'}], answer=0, why='Both care: one warns others, one protects him.')],
  end=dict(lines=['Got it? Scam-smart 💪', 'Missed it? Save and share'], cta='Comment A or B 👇')),
 mv_tldr=['A real job never asks you to pay to get paid.', f'Small early payouts ({g(paid)} here) are bait, not proof.', 'Deposits to "unlock" tasks or withdrawals are the trap.', 'Stop, block, report, and talk to someone you trust.'],
 mv_try='Tell one person starting a job: "If work asks for your money first, it is not work."',
 mv_quiz=[{'q': f'A stranger paid you {g(paid)} for tasks and now wants {g(dep)} to unlock more. What is it?', 'o': ['A bonus for good work', 'The bait in a task scam', 'A normal job step'], 'a': 1, 'why': 'Small payouts build trust; the deposit is the trap.'},
          {'q': f'If Ronnie had paid {g(dep)} and got nothing back, how much would he be down overall?', 'o': [g(5000), g(dep - paid), g(450)], 'a': 1, 'why': f'{g(dep)} − {g(paid)} = {g(dep - paid)}.'}],
 quora_title='A stranger paid YOU for easy tasks. Now they want a deposit. What do you do?',
 quora_lines=[f'In this Mr. Hoot story, Ronnie gets {g(paid)} for liking videos, then a "VIP task" asks for {g(dep)}.', 'This is the task-scam script: small payouts first, then deposits to unlock or withdraw.', 'A real employer never asks you to pay to get paid.', 'Stop, block, report, and show any "too easy" offer to someone you trust first.'],
 checks=c6))

# ---------------- Wed 16 Dec: Guide: SIP vs lump sum ----------------
# Trend pick (state/trends.json 2026-12-07): "sip vs lumpsum", "how does sip work". Not answered on moneyviel.com
# (REST search "lump sum" -> no post). Made-up unit prices for learning only; costs and interest on waiting cash ignored.
total = 60000; mth = 6; inst = total // mth; assert inst == 10000
P1 = [100, 90, 80, 80, 90, 100]   # falls, then recovers
P2 = [100, 104, 108, 112, 116, 120]   # steady rise
def sip(P):
    u = sum(inst / p for p in P); return u, round(u * P[-1]), round(total / u, 2)
u1, s1, avg1 = sip(P1); u2, s2, avg2 = sip(P2)
l1 = total // P1[0] * P1[-1]; l2 = total // P2[0] * P2[-1]
assert round(u1, 2) == 672.22 and s1 == 67222 and l1 == 60000 and avg1 == 89.26
assert round(u2, 2) == 547.57 and s2 == 65709 and l2 == 72000
assert s1 > l1 and l2 > s2
c7 = [{'claim': 'SIP instalment', 'computed': f'{r(total)} ÷ {mth} = {r(inst)}'},
      {'claim': 'Path 1 SIP units', 'computed': ' + '.join(f'{inst}/{p}' for p in P1) + f' = {u1:.2f} units; × ₹100 = {r(s1)}'},
      {'claim': 'Path 1 lump sum', 'computed': f'{r(total)} ÷ ₹100 = 600 units; × ₹100 = {r(l1)}'},
      {'claim': 'Path 1 SIP average cost', 'computed': f'{r(total)} ÷ {u1:.2f} = ₹{avg1}'},
      {'claim': 'Path 2 SIP units', 'computed': ' + '.join(f'{inst}/{p}' for p in P2) + f' = {u2:.2f} units; × ₹120 = {r(s2)}'},
      {'claim': 'Path 2 lump sum', 'computed': f'600 units × ₹120 = {r(l2)}'}]
p1s = ', '.join(f'₹{p}' for p in P1); p2s = ', '.join(f'₹{p}' for p in P2)
ITEMS.append(dict(
 date='2026-12-16', weekday='Wednesday', category=38, kind='guide',
 title='SIP vs Lump Sum Explained With a Simple Example', slug='sip-vs-lump-sum-explained',
 excerpt='A lump sum invests all at once; a SIP invests a fixed amount every month. Neither always wins: it depends on the price path and on you.',
 content_html=f"""<p><strong>A lump sum puts all your money into a mutual fund at once. A SIP (Systematic Investment Plan) puts in a fixed amount every month.</strong> Neither one always wins. When prices fall and recover, a SIP often ends ahead because it buys more units when they are cheap; when prices rise steadily, money invested early usually ends ahead. The right choice depends on when your money arrives and how calmly you can handle ups and downs.</p>
<p>This guide explains both with one simple ₹ example. The unit prices below are made up for learning. They are not a prediction of any market, and real returns are never guaranteed.</p>
<h2>How a SIP and a lump sum work</h2>
<p>When you invest in a mutual fund, you buy <strong>units</strong>. The price of one unit is called the NAV (net asset value), and it changes every working day.</p>
<ul>
<li><strong>Lump sum:</strong> you invest {r(total)} today and get as many units as today's price allows.</li>
<li><strong>SIP:</strong> you invest {r(inst)} a month for {mth} months. Each month you buy units at that month's price: more units when the price is low, fewer when it is high. This is called <em>rupee cost averaging</em>.</li>
</ul>
<h2>Example 1: prices fall, then recover</h2>
<p>Say the unit price over six months goes {p1s}.</p>
<ul>
<li><strong>Lump sum:</strong> {r(total)} ÷ ₹100 = 600 units. At the end price of ₹100, that is worth <strong>{r(l1)}</strong>.</li>
<li><strong>SIP:</strong> {r(inst)} a month buys 100, 111.11, 125, 125, 111.11 and 100 units = {u1:.2f} units. At ₹100, that is worth <strong>{r(s1)}</strong>.</li>
</ul>
<p>The SIP bought extra units in the cheap months. Its average cost per unit was {r(total)} ÷ {u1:.2f} = about ₹{avg1}, below the ₹90 average of the six prices.</p>
<h2>Example 2: prices rise steadily</h2>
<p>Now say the price goes {p2s}.</p>
<ul>
<li><strong>Lump sum:</strong> 600 units at ₹120 = <strong>{r(l2)}</strong>.</li>
<li><strong>SIP:</strong> each month buys fewer units as the price climbs: {u2:.2f} units in total, worth <strong>{r(s2)}</strong> at ₹120.</li>
</ul>
<p>This time the lump sum ended ahead, because all the money was invested from the first day. (To keep it simple, we ignore any interest the waiting money could earn, and all costs.)</p>
<h2>So which suits you?</h2>
<p>Nobody knows in advance which path prices will take, so it helps to think about your situation rather than trying to guess:</p>
<ul>
<li><strong>Money arrives monthly (salary)?</strong> A SIP fits naturally. You invest as you earn, and it builds a habit.</li>
<li><strong>Money arrives at once (bonus, maturity, gift)?</strong> Investing it all at once gives it more time invested; spreading it over a few months can feel calmer and reduces the regret of investing everything just before a fall.</li>
<li><strong>Is it long-term money?</strong> Money you may need within a year or two is usually kept safe and easy to reach, not in market-linked funds.</li>
<li><strong>Can you stay invested through falls?</strong> The best plan is the one you will not abandon when prices drop.</li>
</ul>
<h2>Your SIP vs lump sum checklist</h2>
<ol>
<li>Write down the goal and how many years away it is.</li>
<li>Keep an emergency fund first, so you never have to sell in a hurry.</li>
<li>Note how your money arrives: monthly, or in one go.</li>
<li>Check the fund's costs (the expense ratio) and choose direct or regular plans knowingly.</li>
<li>Decide what you will do if prices fall 20%, before it happens.</li>
<li>For personal decisions, speak to a SEBI-registered investment adviser. You can check an adviser's registration on SEBI's official website.</li>
</ol>
<p>See how a monthly amount could grow at an assumed rate with the <a href="https://moneyviel.com/money-tools/sip-calculator/">SIP Calculator</a>. If you are just starting, read <a href="https://moneyviel.com/learn/articles/start-here-your-money-journey-in-6-simple-steps/">Start Here: Your Money Journey in 6 Simple Steps</a> and <a href="https://moneyviel.com/learn/articles/monthly-budget-25000-salary/">How to Make a Monthly Budget on a ₹25,000 Salary</a>, so your investing sits on a steady budget.</p>
<p><em>Mutual fund investments are subject to market risks. The prices in this article are made up for learning; past or example returns do not guarantee future results.</em></p>
<h2>Quick answers</h2>
<p><strong>Is SIP better than lump sum?</strong><br>Not always. In our falling-then-recovering example the SIP ended at {r(s1)} vs {r(l1)}; in the steady-rise example the lump sum ended at {r(l2)} vs {r(s2)}.</p>
<p><strong>What is rupee cost averaging?</strong><br>Investing a fixed amount regularly, so you buy more units when prices are low and fewer when they are high.</p>
<p><strong>I got a bonus. Should I invest it all at once?</strong><br>It depends on your goal, timeline and comfort with ups and downs. Some people invest at once; others spread it over a few months. A SEBI-registered investment adviser can help you decide for your situation.</p>""",
 small_step='Write one long-term goal, its number of years, and how your money for it arrives (monthly or in one go). That tells you which way of investing fits your life best.',
 jetpack_message=f"SIP or lump sum: which wins? Trick question. ⚖️\n\nMade-up prices fall then recover: SIP {r(s1)} vs lump sum {r(l1)}.\nPrices rise steadily: lump sum {r(l2)} vs SIP {r(s2)}.\n\nNeither always wins. Which suits YOUR money? 👇\n\n#MoneyViel #PersonalFinance #SIP #InvestingBasics",
 x_caption=f"SIP vs lump sum, made-up prices: fall-then-recover → SIP {r(s1)} vs lump {r(l1)}. Steady rise → lump {r(l2)} vs SIP {r(s2)}. Neither always wins. Education only, not advice. #MoneyViel #PersonalFinance",
 linkedin_hook='"SIP or lump sum?" has no universal answer. A simple example shows why.',
 linkedin_bullets=[f'Prices fall then recover: SIP {r(s1)} vs lump sum {r(l1)} (made-up prices).', f'Prices rise steadily: lump sum {r(l2)} vs SIP {r(s2)}.', 'Match the method to how your money arrives and how you handle falls.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #InvestingBasics',
 yt_title='SIP vs Lump Sum: Which Ends Higher? #MoneyViel #shorts',
 yt_desc_hook=f'SIP vs lump sum explained with made-up prices: guess which ends higher in two price paths. Then tell us: a bonus, all in or spread out?',
 tool_name='SIP Calculator', tool_path='moneyviel.com/money-tools/sip-calculator',
 yt_hashtags='#SIP #InvestingBasics',
 yt_tags='sip vs lump sum, sip vs lumpsum, how does sip work, rupee cost averaging, sip explained, lump sum investment, mutual fund basics, investing for beginners',
 featured=dict(title='SIP vs Lump Sum', emoji='⚖️', badge='GUIDE', lines='SIP vs Lump Sum|Explained Simply'),
 pinned_question='A ₹60,000 bonus: all in at once, or spread over 6 months? What would YOU do? 👇',
 theme='saving and investing basics',
 short=dict(format='thisorthat', label='GUIDE', hook=dict(text='SIP or lump sum: which wins?', emoji='⚖️'),
  promise='Made-up prices, real lesson',
  scenes=[dict(type='thisorthat', q='Prices dip, then recover. Which wins?',
   a=dict(e='💼', title='Lump sum', lines=[f'{r(total)} all in at ₹100'], result=r(l1)), b=dict(e='🔁', title=f'SIP {r(inst)} × {mth}', lines=['Buys more when cheap'], result=r(s1)),
   answer='b', why='Cheap months bought extra units.'),
          dict(type='thisorthat', q='Prices rise steadily. Which wins?',
   a=dict(e='💼', title='Lump sum', lines=[f'{r(total)} all in at ₹100'], result=r(l2)), b=dict(e='🔁', title=f'SIP {r(inst)} × {mth}', lines=['Buys less as it climbs'], result=r(s2)),
   answer='a', why='Money in early had more time. Neither always wins.')],
  end=dict(lines=["2/2? You get it 💪", '1/2? Almost there', 'All in, or spread out?'], cta='Comment your pick 👇')),
 mv_tldr=['A lump sum invests all at once; a SIP invests a fixed amount monthly.', f'Made-up fall-then-recover prices: SIP {r(s1)} vs lump sum {r(l1)}.', f'Made-up steady rise: lump sum {r(l2)} vs SIP {r(s2)}.', 'Neither always wins; match it to how your money arrives.'],
 mv_try='Write one long-term goal, how many years away it is, and whether your money for it arrives monthly or in one go.',
 mv_quiz=[{'q': 'Prices fall and then recover. Which usually buys more units?', 'o': ['Lump sum on day one', 'A monthly SIP', 'Both buy the same'], 'a': 1, 'why': 'A SIP buys more units in the cheaper months.'},
          {'q': 'Prices rise steadily for six months. Which ended higher in our example?', 'o': ['The lump sum', 'The SIP', 'They were equal'], 'a': 0, 'why': f'All money invested early: {r(l2)} vs {r(s2)}.'}],
 quora_title='SIP or lump sum: which is better?',
 quora_lines=['Neither always wins. It depends on the price path and on you.', f'Made-up prices that fall then recover: SIP {r(s1)} vs lump sum {r(l1)}.', f'Made-up steady rise: lump sum {r(l2)} vs SIP {r(s2)}.', 'Match the method to how your money arrives, and speak to a SEBI-registered investment adviser for personal decisions.'],
 checks=c7))

if __name__ == '__main__':
    import re
    for it in ITEMS:
        assert len(it['excerpt']) <= 155, (it['date'], len(it['excerpt']))
        assert len(it['yt_title']) <= 100, it['yt_title']
        assert len(it['yt_title'].split(' #')[0]) <= 60, it['yt_title']          # RUNBOOK 0u item 3
        assert len(it['title']) <= 60 or it['kind'] != 'guide', it['title']
        assert len(it['x_caption']) <= 270, (it['date'], len(it['x_caption']))
        assert len(it['yt_hashtags'].split()) == 2                                 # 0u: #MoneyViel + 2 topic
        assert 5 <= len(it['yt_tags'].split(', ')) <= 8, it['yt_tags']
        for q in it['mv_quiz']: assert len(q['o']) == 3 and 0 <= q['a'] < 3
        assert len(it['mv_quiz']) == 2 and 3 <= len(it['mv_tldr']) <= 4
        for t in it['mv_tldr']: assert len(t) < 90, t
        assert any(sc.get('open') for sc in it['short']['scenes']) or it['kind'] == 'guide', it['date']   # 0v adult beat
        txt = re.sub('<[^>]+>', ' ', it['content_html'])
        assert 'guaranteed' not in txt.lower().replace('never guaranteed', '').replace('not guaranteed', '').replace('do not guarantee', ''), it['date']
        if it['kind'] in ('story', 'family'):
            assert 'Amounts in ₹. The same maths works in any currency.' in it['content_html']
            assert 'lakh' not in txt and 'crore' not in txt
        if it['kind'] == 'story': assert it['content_html'].startswith("<p><em>From Mr. Hoot's Money Stories.</em></p>")
        sp = it['short']
        for w in [sp['hook']['text']] + [sc.get('q', '') for sc in sp['scenes']] + [sc.get('why', '') for sc in sp['scenes']]:
            if len(w.split()) > 12: print('WARN >12 words:', it['date'], w)
        json.dump(it['short'], open(os.path.join(H, f"short_{it['date']}.json"), 'w'), ensure_ascii=False, indent=1)
    json.dump(ITEMS, open(os.path.join(H, 'items.json'), 'w'), ensure_ascii=False, indent=1)
    for it in ITEMS:
        w = len(re.sub('<[^>]+>', ' ', it['content_html']).split())
        print(it['date'], it['kind'], it['short']['format'], w, 'words', len(it['x_caption']), 'x chars', it['title'])
