# Main batch 3-9 Dec 2026 (RUNBOOK sections 1, 2, 0m, 0q, 0r). Every number is computed here.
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

# ---------------- Thu 3 Dec: Money Word: Sinking Fund ----------------
fest, ins, books = 12000, 6000, 6000
yearly = fest + ins + books; monthly = yearly // 12
assert yearly == 24000 and monthly == 2000
q2_total, q2_months = 9000, 6; q2 = q2_total // q2_months; assert q2 == 1500
c1 = [{'claim': 'Yearly known costs', 'computed': f'{r(fest)} + {r(ins)} + {r(books)} = {r(yearly)}'},
      {'claim': 'Monthly sinking fund', 'computed': f'{r(yearly)} ÷ 12 = {r(monthly)}'},
      {'claim': 'Short Q2', 'computed': f'{r(q2_total)} ÷ {q2_months} = {r(q2)}'}]
ITEMS.append(dict(
 date='2026-12-03', weekday='Thursday', category=38, kind='word',
 title='Money Word: Sinking Fund explained', slug='money-word-sinking-fund',
 excerpt='A sinking fund is money you set aside each month for a cost you know is coming, so a big yearly bill never becomes a shock.',
 content_html=f"""<p>A <strong>sinking fund</strong> is money you put aside a little at a time for a cost you already know is coming. Instead of paying a big bill out of one month's pay, you spread it over many months.</p>
<p>Think of yearly bills like festival gifts, a vehicle insurance renewal or school books. They are not surprises. We know they will come. A sinking fund simply gets ready for them early, so the month they arrive feels like any other month.</p>
<h2>A simple ₹ example</h2>
<p>Asha writes down three costs her family pays once a year:</p>
<ul>
<li>Festival gifts and sweets: {r(fest)}</li>
<li>Scooter insurance renewal: {r(ins)}</li>
<li>School books and uniforms: {r(books)}</li>
</ul>
<p>Together that is <strong>{r(yearly)} a year</strong>. If she waits, one month will suddenly need {r(fest)} for gifts alone. But {r(yearly)} ÷ 12 = <strong>{r(monthly)} a month</strong>. So every salary day she moves {r(monthly)} into a separate "yearly bills" pot. When a bill arrives, the money is already there.</p>
<p>Same total, very different feeling. One way brings a stressful month and maybe a loan. The other way brings a calm month and no borrowing.</p>
<p>The name comes from an old business idea: a company would "sink" a little money every year into a fund to repay a big debt later. For a family, it works the same way, just smaller and simpler. A few separate pots, each with a name, each filling up slowly.</p>
<h2>A common mix-up</h2>
<p>Many people mix up a sinking fund with an <strong>emergency fund</strong>. They are cousins, but not twins.</p>
<ul>
<li><strong>Emergency fund:</strong> for things you cannot predict, like a job loss or a hospital visit.</li>
<li><strong>Sinking fund:</strong> for things you <em>can</em> predict, like a renewal date, a festival or a school term.</li>
</ul>
<p>If you pay planned bills from your emergency fund, it slowly empties, and then it is not there when a real emergency comes. Keeping the two separate protects both.</p>
<h2>Where you'll see it</h2>
<ul>
<li>In family budgets, as a line called "yearly bills" or "planned costs".</li>
<li>In business accounts, where companies set money aside to repay a big loan or replace old machines.</li>
<li>In festival and wedding planning, where people save month by month for one big date.</li>
</ul>
<h2>How to start one this week</h2>
<ol>
<li>List every cost you pay once or twice a year.</li>
<li>Add them up and divide by 12.</li>
<li>Move that amount on salary day into a separate account or a jar you do not touch for daily spending.</li>
</ol>
<p>Learn more simple money words with <a href="https://moneyviel.com/money-words/">MoneyViel Money Words</a>, and plan your next big celebration with the <a href="https://moneyviel.com/money-tools/festival-budget-planner/">Festival Budget Planner</a>.</p>""",
 small_step='Write down every bill you pay once or twice a year. Add them up, divide by 12, and on your next salary day move that amount into a separate "yearly bills" pot.',
 jetpack_message=f"Does a big yearly bill catch YOU off guard? 😱\n\nA sinking fund fixes that. Asha's yearly bills add up to {r(yearly)}. Divided by 12, that's just {r(monthly)} a month, saved in advance.\n\nWhich yearly bill will you plan for first? 👇\n\n#MoneyViel #PersonalFinance #SinkingFund #MoneyWords",
 x_caption=f"Does a yearly bill catch YOU off guard? A sinking fund saves for it in advance. {r(yearly)} of yearly bills = just {r(monthly)} a month. Same total, no shock month. Which bill will you plan for first? #MoneyViel #PersonalFinance",
 linkedin_hook='Most "surprise" expenses are not surprises at all. They come every year.',
 linkedin_bullets=['A sinking fund saves a little each month for a cost you know is coming.', f'{r(yearly)} of yearly bills becomes {r(monthly)} a month.', 'Keep it separate from your emergency fund, which is for the unexpected.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Budgeting',
 yt_title='Sinking Fund Explained: Can YOU Guess the Monthly Amount? #MoneyViel #shorts',
 yt_desc_hook='A sinking fund turns a big yearly bill into a small monthly one. Guess the numbers before the timer ends!',
 tool_name='Festival Budget Planner', tool_path='moneyviel.com/money-tools/festival-budget-planner',
 yt_hashtags='#SinkingFund #MoneyWords #Budgeting',
 yt_tags='sinking fund, what is a sinking fund, sinking fund explained, yearly expenses, annual bills, budgeting, money words, emergency fund vs sinking fund',
 featured=dict(title='What Is a Sinking Fund?', emoji='🪣', badge='MONEY WORD', lines='What Is a|Sinking Fund?'),
 pinned_question='Which yearly bill surprises you most: insurance, festivals or school fees? 👇',
 theme='salary and budgeting',
 short=dict(format='guess', label='MONEY WORD', hook=dict(text='Does a yearly bill shock YOU?', emoji='😱'),
  promise='Learn the trick in 40 seconds',
  scenes=[dict(type='guess', q=f'Yearly bills: {r(yearly)}. Save how much a month?', options=[r(1000), r(monthly), r(4000)], answer=1, value=monthly, prefix='₹', why=f'{r(yearly)} ÷ 12 = {r(monthly)}. That is a sinking fund.'),
          dict(type='guess', q=f'Festival in 6 months costs {r(q2_total)}. Save per month?', options=[r(900), r(q2), r(3000)], answer=1, value=q2, prefix='₹', why=f'{r(q2_total)} ÷ 6 = {r(q2)}. No shock month.')],
  end=dict(lines=["2/2? You're ready 💪", '1/2? Almost there', '0/2? Save this and try again'], cta='Comment your score 👇')),
 mv_tldr=['A sinking fund saves monthly for a cost you know is coming.', f'{r(yearly)} of yearly bills = {r(monthly)} a month.', 'Emergency fund = unexpected. Sinking fund = expected.', 'Keep it in a separate pot you do not spend from.'],
 mv_try='List your once-a-year bills, add them up and divide by 12. Move that amount into a separate pot on your next salary day.',
 mv_quiz=[{'q': f'Yearly bills add up to {r(yearly)}. How much should go into the sinking fund each month?', 'o': [r(1000), r(monthly), r(4000)], 'a': 1, 'why': f'{r(yearly)} ÷ 12 = {r(monthly)}.'},
          {'q': 'Which cost is a sinking fund best for?', 'o': ['A sudden job loss', 'A yearly insurance renewal', 'A surprise hospital visit'], 'a': 1, 'why': 'Sinking funds are for costs you know are coming; emergencies are for the unexpected.'}],
 quora_title='Does a big yearly bill always catch YOU off guard?',
 quora_lines=['Most "surprise" bills are not surprises. Festival gifts, insurance renewals and school books come every year.', f'A sinking fund spreads them out. Example: {r(yearly)} of yearly bills ÷ 12 = {r(monthly)} a month, saved in advance.', 'Keep it separate from your emergency fund. Emergency = unexpected. Sinking fund = expected.', 'Start today: list your yearly bills, add them up, divide by 12.'],
 checks=c1))

# ---------------- Fri 4 Dec: Weekend Challenge: 10-minute statement check ----------------
a1, a2, a3 = 199, 149, 299
m = a1 + a2 + a3; y = m * 12; one = a3 * 12
assert m == 647 and y == 7764 and one == 3588
rent, groc, elec = 8000, 4500, 1200
c2 = [{'claim': 'Three forgotten plans per month', 'computed': f'{r(a1)} + {r(a2)} + {r(a3)} = {r(m)}'},
      {'claim': 'Per year', 'computed': f'{r(m)} × 12 = {r(y)}'},
      {'claim': 'One unused ₹299 plan per year', 'computed': f'{r(a3)} × 12 = {r(one)}'}]
ITEMS.append(dict(
 date='2026-12-04', weekday='Friday', category=66, kind='challenge',
 title='Weekend Challenge: The 10-Minute Bank Statement Check', slug='weekend-challenge-10-minute-bank-statement-check',
 excerpt=f'This weekend, spend 10 minutes reading last month\'s bank statement. Small forgotten charges can quietly cost {r(y)} a year.',
 content_html=f"""<p>This weekend's challenge takes just 10 minutes: <strong>open last month's bank statement and read every line.</strong> Not a quick glance, every line.</p>
<p>Most of us never do this. We check the balance and move on. But small, repeating charges hide in statements, and they quietly take money every month until someone notices. This weekend, that someone is you.</p>
<h2>Why it matters</h2>
<p>Say you find three small charges you had forgotten: {r(a1)}, {r(a2)} and {r(a3)} a month. Together that is {r(m)} a month. It does not sound like much. But {r(m)} × 12 = <strong>{r(y)} a year</strong>, for things you may not even use.</p>
<p>Even one unused {r(a3)} plan costs {r(one)} a year. That could be a month's groceries for some families, or a good start to an emergency fund.</p>
<h2>How to do it, step by step</h2>
<ol>
<li><strong>Get the statement.</strong> Download last month's statement from your bank or open the passbook. Take a pen and paper, or a notes app.</li>
<li><strong>Mark the big ones.</strong> Rent, groceries, electricity, school fees. You know these. Tick them and move on.</li>
<li><strong>Circle the small repeating ones.</strong> Look for the same amount appearing every month: app plans, memberships, auto-debits, small "service" charges.</li>
<li><strong>Ask one question per circle.</strong> "Did I use this last month?" If the answer is no, write it on a "cancel or lower" list.</li>
<li><strong>Check for anything you don't recognise.</strong> If a charge looks strange, call your bank using the number printed on your card or passbook, never a number from a message.</li>
</ol>
<h2>How to note the result</h2>
<p>At the end, write two numbers: how many charges you circled, and how much they add up to in a month. Multiply that by 12. That is the yearly amount you can now decide about, calmly.</p>
<p>Then cancel just one thing you do not use. One is enough for this weekend. Next month, do the 10-minute check again. It gets faster every time.</p>
<h2>Make it a habit</h2>
<p>Put a monthly reminder on your phone: "10-minute statement check". Pair it with salary day so it feels like part of the routine. Last month, we listed every subscription in <a href="https://moneyviel.com/learn/smart-money-habits/weekend-challenge-list-every-subscription/">our subscription challenge</a>; this check catches the rest. If you want to turn what you save into a goal, try the <a href="https://moneyviel.com/money-tools/52-week-challenge/">52-Week Challenge</a>.</p>""",
 small_step=f'Open last month\'s bank statement, circle every small repeating charge, and cancel one you did not use. Write down what it would have cost you in a year.',
 jetpack_message=f"When did YOU last read your bank statement line by line? 🔍\n\nThree forgotten charges of {r(a1)}, {r(a2)} and {r(a3)} = {r(y)} a year.\n\nThis weekend: 10 minutes, one pen, every line. Cancel one thing you don't use.\n\nWho's in? 👇\n\n#MoneyViel #PersonalFinance #WeekendChallenge #Budgeting",
 x_caption=f"When did YOU last read your bank statement line by line? Three forgotten charges ({r(a1)}, {r(a2)}, {r(a3)}) = {r(y)} a year. This weekend: 10 minutes, every line. Who's in? #MoneyViel #PersonalFinance",
 linkedin_hook='Ten minutes with last month\'s bank statement can find money you forgot you were spending.',
 linkedin_bullets=['Read every line, not just the balance.', f'Three small charges ({r(m)} a month) = {r(y)} a year.', 'Cancel one unused charge this weekend and repeat monthly.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Budgeting',
 yt_title='Bank Statement Check: Spot the Charge Costing YOU Money #MoneyViel #shorts',
 yt_desc_hook=f'One line on this statement is quietly costing you {r(one)} a year. Can you spot it before the timer ends?',
 tool_name='52-Week Challenge', tool_path='moneyviel.com/money-tools/52-week-challenge',
 yt_hashtags='#BankStatement #WeekendChallenge #SavingMoney',
 yt_tags='bank statement check, how to read bank statement, hidden charges, forgotten subscriptions, auto debit, saving money, weekend money challenge, budgeting tips',
 featured=dict(title='10-Minute Statement Check', emoji='🔍', badge='WEEKEND CHALLENGE', lines='The 10-Minute|Statement Check'),
 pinned_question='How many forgotten charges did you find: 0, 1, 2 or 3+? 👇',
 theme='everyday money fixes',
 short=dict(format='spot', label='WEEKEND CHALLENGE', hook=dict(text='Is YOUR bank statement hiding a leak?', emoji='🔍'),
  promise='Find it in 10 seconds',
  scenes=[dict(type='spot', title='Last month', q='Which line is money wasted?', lines=[{'t': 'Rent', 'v': r(rent)}, {'t': 'Groceries', 'v': r(groc)}, {'t': 'Unused app plan', 'v': r(a3)}, {'t': 'Electricity', 'v': r(elec)}], answer=2, why=f'Not used, still paid: {r(one)} a year.'),
          dict(type='question', q=f'3 forgotten plans: {r(a1)}, {r(a2)}, {r(a3)}. Yearly cost?', options=[{'t': r(m), 'e': '🙂'}, {'t': r(3882), 'e': '😬'}, {'t': r(y), 'e': '😱'}], answer=2, why=f'{r(m)} a month × 12 = {r(y)} a year.')],
  end=dict(lines=["2/2? You're ready 💪", '1/2? Almost there', '0/2? Save this and try again'], cta='Do the 10-minute check 👇')),
 mv_tldr=['Read every line of last month\'s statement, not just the balance.', f'Three small charges of {r(m)} a month = {r(y)} a year.', 'Circle repeating charges and ask: did I use this?', 'Cancel one unused charge this weekend.'],
 mv_try='Open last month\'s statement, circle every small repeating charge, and cancel one you did not use.',
 mv_quiz=[{'q': f'Three charges of {r(a1)}, {r(a2)} and {r(a3)} a month. What do they cost in a year?', 'o': [r(m), r(3882), r(y)], 'a': 2, 'why': f'{r(m)} × 12 = {r(y)}.'},
          {'q': 'You see a charge you don\'t recognise. What is the safe first step?', 'o': ['Call the number in a text message', 'Call your bank on the number on your card or passbook', 'Ignore it'], 'a': 1, 'why': 'Always use the bank\'s official number, never one from a message.'}],
 quora_title='When did YOU last read your bank statement line by line?',
 quora_lines=['Most of us only check the balance. Small repeating charges hide in the lines we skip.', f'Example: three forgotten charges of {r(a1)}, {r(a2)} and {r(a3)} a month = {r(y)} a year.', 'Try the 10-minute check: tick the big bills, circle the small repeating ones, and ask "did I use this?"', 'Cancel just one this weekend. Repeat every salary day.'],
 checks=c2))

# ---------------- Sat 5 Dec: Family Money (cast): Grandma Rosa's wish list ----------------
paint, wk = 1200, 100; weeks = paint // wk; assert weeks == 12
c3 = [{'claim': 'Paint set at saving per week', 'computed': f'{g(paint)} ÷ {g(wk)} = {weeks} weeks'}]
ITEMS.append(dict(
 date='2026-12-05', weekday='Saturday', category=66, kind='family',
 title="Family Money: Grandma Rosa's Wish List Talk", slug='family-money-grandma-rosa-wish-list-talk',
 excerpt='A 15-minute family game: each child writes 3 wishes with price tags, picks one, and plans how to save for it. Calm, fun and real.',
 content_html=f"""<p>Here is a 15-minute money talk you can have with your children this weekend: <strong>the wish list with price tags.</strong> Each child writes three things they wish for, finds out roughly what each costs, picks ONE, and makes a small saving plan for it.</p>
<p>It turns "Can I have it?" into "How can I get it?" Children learn that things have prices, that choosing is part of life, and that waiting and saving work.</p>
<h2>How Grandma Rosa did it</h2>
<p>Mr. Hoot likes to tell this one. When the children were growing up, Grandma Rosa Viel kept a notebook on the kitchen shelf. Every month, each child could write three wishes in it. Rosa never said "no" straight away. She said, "Let's put a price tag on it."</p>
<p>One month, little Nia wished for a paint set. They found it cost about {g(paint)}. Rosa asked, "If you save {g(wk)} a week from your pocket money and small jobs, how many weeks is that?" Nia worked it out: {g(paint)} ÷ {g(wk)} = <strong>{weeks} weeks</strong>. She drew 12 boxes on a page and coloured one every Sunday.</p>
<p>By week 6 she had changed her mind about one of her other wishes. By week 12, she bought the paints herself, and took better care of them than any gift she had ever been given.</p>
<h2>The 15-minute game, step by step</h2>
<ol>
<li><strong>Write three wishes.</strong> Each child writes or draws three things they want.</li>
<li><strong>Add price tags.</strong> Look up or guess the price together. Round it to an easy number.</li>
<li><strong>Pick one.</strong> Only one wish goes forward this month. Talk about why.</li>
<li><strong>Make the plan.</strong> How much can they save each week? Divide the price by that number to get the weeks.</li>
<li><strong>Draw the boxes.</strong> One box per week. Colour one each time they save.</li>
</ol>
<h2>Tips by age</h2>
<ul>
<li><strong>Ages 5–8:</strong> use pictures and small, round prices. Count coins into a jar together. Keep the goal short, 2–4 weeks.</li>
<li><strong>Ages 9–12:</strong> let them do the division. Talk about "wants that change": is it still a wish after two weeks?</li>
<li><strong>Ages 13+:</strong> let them compare prices in two places, and add a small earning idea, like a household job, to reach the goal faster.</li>
</ul>
<h2>What to avoid</h2>
<p>Never laugh at a wish, and never compare one child's wish with another's. If a wish is too big for now, keep it on the list for later. The point is not to say no. The point is to show how a yes is built.</p>
<p>Play more money games with your children on <a href="https://moneyviel.com/kids/">Pip's Money Club</a>, and set a family goal with the <a href="https://moneyviel.com/money-tools/goal-planner/">Goal Planner</a>.</p>
<p><em>Amounts in ₹. The same maths works in any currency.</em></p>""",
 small_step='Tonight, ask each child for three wishes with price tags. Pick one together, divide the price by what they can save each week, and draw that many boxes to colour in.',
 jetpack_message=f"Does YOUR child ask \"Can I have it?\" every week? 🎨\n\nTry Grandma Rosa's wish list: 3 wishes, real price tags, pick ONE, make a plan.\n\nNia's {g(paint)} paint set ÷ {g(wk)} a week = {weeks} weeks. She bought it herself!\n\nSave this for the weekend 💾\n\n#MoneyViel #PersonalFinance #KidsAndMoney #FamilyMoney",
 x_caption=f"Does YOUR child ask \"Can I have it?\" every week? Try a wish list: 3 wishes, real price tags, pick one, plan it. {g(paint)} ÷ {g(wk)} a week = {weeks} weeks. Save this for the weekend. #MoneyViel #PersonalFinance",
 linkedin_hook='"Can I have it?" can become "How can I get it?" with one notebook.',
 linkedin_bullets=['Each child writes 3 wishes and adds real price tags.', 'Pick ONE wish and divide its price by weekly savings.', 'Colour a box each week; the child learns that waiting works.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Parenting',
 yt_title='Teach Kids About Money: Rate YOUR Family Money Habits #MoneyViel #shorts',
 yt_desc_hook='Is money a calm topic at home? Count your yeses, then try Grandma Rosa\'s wish list game.',
 tool_name='Goal Planner', tool_path='moneyviel.com/money-tools/goal-planner',
 yt_hashtags='#KidsAndMoney #FamilyMoney #Parenting',
 yt_tags='teach kids about money, money for kids, pocket money, saving for kids, family money talk, wish list game, parenting money tips, financial literacy for kids',
 featured=dict(title="Grandma Rosa's Wish List", emoji='🎨', badge='FAMILY MONEY', lines="Grandma Rosa's|Wish List Talk"),
 pinned_question='What is on your child\'s wish list right now? 👇',
 theme='family money tools',
 short=dict(format='rate', label='FAMILY MONEY', hook=dict(text='Is money a calm talk in YOUR home?', emoji='🎨'),
  promise='Rate your family in 20 seconds',
  scenes=[dict(type='rate', items=['My kids know what things cost', 'We talk about money calmly', 'Kids save for their own wishes', "We explain 'not now', not just 'no'"], meaning=['4 yeses? Great family habit 💪', '2–3? Almost there', '0–1? Try the wish list game'])],
  end=dict(lines=['3 wishes. Price tags. Pick one. Plan it. 🎨'], cta='Comment your yeses 👇')),
 mv_tldr=['Each child writes 3 wishes and adds real price tags.', 'Pick ONE wish and talk about why.', f'Price ÷ weekly saving = weeks: {g(paint)} ÷ {g(wk)} = {weeks}.', 'Colour one box per week until the goal is reached.'],
 mv_try='Ask each child for three wishes with price tags tonight, pick one together and draw a box for every week of saving.',
 mv_quiz=[{'q': f'A wish costs {g(paint)} and your child saves {g(wk)} a week. How many weeks?', 'o': ['6', str(weeks), '24'], 'a': 1, 'why': f'{g(paint)} ÷ {g(wk)} = {weeks} weeks.'},
          {'q': 'A wish is too big for now. What is the best reply?', 'o': ['Laugh it off', 'Keep it on the list for later', 'Compare it with a sibling\'s wish'], 'a': 1, 'why': 'Keeping it on the list shows how a yes is built, without shame.'}],
 quora_title='How do YOU answer when your child asks "Can I have it?"',
 quora_lines=['Try a wish list with price tags. Each child writes three wishes and finds out roughly what each costs.', f'Pick ONE and make a plan: price ÷ weekly saving = weeks. Example: {g(paint)} ÷ {g(wk)} = {weeks} weeks.', 'Draw one box per week and colour it each time they save.', 'Children learn that choosing, waiting and saving work, and they value what they buy themselves.'],
 checks=c3))

# ---------------- Sun 6 Dec: Quiz: Saving for a goal ----------------
goal, months = 12000, 6; per = goal // months; assert per == 2000
saved = per * 3; left = goal - saved; per2 = left // 2; assert saved == 6000 and left == 6000 and per2 == 3000
c4 = [{'claim': 'Q1 monthly', 'computed': f'{r(goal)} ÷ {months} = {r(per)}'},
      {'claim': 'Q3 saved after 3 months', 'computed': f'{r(per)} × 3 = {r(saved)}'},
      {'claim': 'Q3 remaining', 'computed': f'{r(goal)} − {r(saved)} = {r(left)}; ÷ 2 months = {r(per2)}'}]
ITEMS.append(dict(
 date='2026-12-06', weekday='Sunday', category=38, kind='quiz',
 title='Quiz: 3 Questions on Saving for a Goal', slug='quiz-3-questions-saving-for-a-goal',
 excerpt='Three quick questions on saving for a goal: the monthly amount, where to keep it, and what to do if you miss a month.',
 content_html=f"""<p>Saving for a goal, like a phone, a trip or a course fee, is easier with a number, a date and a plan. Try these three questions and see how ready you are. The answers are below.</p>
<h2>Question 1</h2>
<p>Your goal is {r(goal)} in {months} months. How much should you save each month?</p>
<p>A. {r(1200)}<br>B. {r(per)}<br>C. {r(6000)}</p>
<h2>Question 2</h2>
<p>You need this money in 6 months. Where is the best place to keep it while you save?</p>
<p>A. In the same account you spend from every day<br>B. In a separate savings account or jar kept only for this goal<br>C. As cash in your wallet</p>
<h2>Question 3</h2>
<p>You saved {r(per)} a month for 3 months. In month 4 you could not save at all. There are 2 months left. How much do you need each month now?</p>
<p>A. {r(2000)}<br>B. {r(per2)}<br>C. {r(6000)}</p>
<h2>Answers</h2>
<p><strong>1. B, {r(per)}.</strong> {r(goal)} ÷ {months} = {r(per)}. Dividing the goal by the months turns a big number into a small monthly step.</p>
<p><strong>2. B, a separate place.</strong> Money for a goal mixes too easily with daily spending. Keeping it apart means you can see it grow, and you are less likely to spend it by mistake. Cash in a wallet is the easiest to spend.</p>
<p><strong>3. B, {r(per2)}.</strong> After 3 months you have {r(per)} × 3 = {r(saved)}. You still need {r(goal)} − {r(saved)} = {r(left)}. Over 2 months, that is {r(per2)} a month. A missed month is normal. Just re-plan: either save a bit more, or move the date a little.</p>
<h2>What your score means</h2>
<ul>
<li><strong>3 out of 3:</strong> you plan like a pro. Pick your next goal.</li>
<li><strong>2 out of 3:</strong> nearly there. Write your goal, amount and date on paper today.</li>
<li><strong>0 or 1:</strong> no problem. Start with one small goal and a monthly number.</li>
</ul>
<p>Plan any goal in a minute with the <a href="https://moneyviel.com/money-tools/goal-planner/">Goal Planner</a>.</p>
<h2>Check your full money health</h2>
<p>Want to know how your whole money picture looks? Take the free <a href="https://moneyviel.com/money-tools/money-health-report/">Money Health Report</a>.</p>
<p><strong>Quote of the week:</strong> "Small steps with a date beat big plans without one."</p>""",
 small_step='Pick one goal. Write its amount and date, divide the amount by the months left, and set up that saving on your next salary day in a separate place.',
 jetpack_message=f"Can YOU get 3 out of 3 on saving for a goal? 🎯\n\nQ1: {r(goal)} in {months} months. How much a month?\n\nAnswers + 2 more questions on the blog. Comment your score! 👇\n\n#MoneyViel #PersonalFinance #SavingMoney #MoneyQuiz",
 x_caption=f"Can YOU get 3/3? Q1: your goal is {r(goal)} in {months} months. How much a month? Q2: where should goal money live? Q3: you missed a month, now what? Comment your score. #MoneyViel #PersonalFinance",
 linkedin_hook='A goal with a number and a date is a plan. Here is a 60-second check.',
 linkedin_bullets=[f'Goal ÷ months = monthly saving ({r(goal)} ÷ {months} = {r(per)}).', 'Keep goal money in a separate place from daily spending.', 'Missed a month? Re-plan the amount or the date. Do not give up.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #SavingMoney',
 yt_title='Saving for a Goal Quiz: Can YOU Get 3/3? #MoneyViel #shorts',
 yt_desc_hook='Three quick questions on saving for a goal. Keep score and comment your result!',
 tool_name='Goal Planner', tool_path='moneyviel.com/money-tools/goal-planner',
 yt_hashtags='#SavingMoney #MoneyQuiz #GoalSetting',
 yt_tags='saving for a goal, how to save for a goal, savings plan, money quiz, goal planner, monthly savings, saving tips, financial literacy',
 featured=dict(title='Saving for a Goal Quiz', emoji='🎯', badge='QUIZ', lines='Saving for a Goal:|3 Quick Questions'),
 pinned_question='What did you score: 3/3, 2/3 or 0–1? 👇',
 theme='salary and budgeting',
 short=dict(format='quiz', label='QUIZ', hook=dict(text='Can YOU get 3 out of 3?', emoji='🎯'),
  promise='Saving for a goal, made simple',
  scenes=[dict(type='question', q=f'Goal: {r(goal)} in {months} months. Save how much a month?', options=[{'t': r(1200), 'e': '💰'}, {'t': r(per), 'e': '💰'}, {'t': r(6000), 'e': '💰'}], answer=1, why=f'{r(goal)} ÷ {months} = {r(per)} a month.'),
          dict(type='question', q='Where should goal money live?', options=[{'t': 'Your spending account', 'e': '💳'}, {'t': 'A separate goal pot', 'e': '🫙'}, {'t': 'Cash in your wallet', 'e': '👛'}], answer=1, why='Kept apart, it grows. Mixed in, it gets spent.'),
          dict(type='question', q=f'Missed a month. {r(left)} left, 2 months. Save how much?', options=[{'t': r(2000), 'e': '💰'}, {'t': r(per2), 'e': '💰'}, {'t': r(6000), 'e': '💰'}], answer=1, why=f'{r(left)} ÷ 2 = {r(per2)}. Missed months happen. Re-plan.')],
  end=dict(lines=["3/3? You're ready 💪", '2/3? Almost there', '0–1? Save this and try again'], cta='Comment your score 👇')),
 mv_tldr=[f'Goal ÷ months = monthly saving: {r(goal)} ÷ {months} = {r(per)}.', 'Keep goal money in a separate pot, not your spending account.', 'Missed a month? Re-plan the amount or the date.', 'Write the goal, amount and date on paper.'],
 mv_try='Pick one goal, write its amount and date, divide by the months left, and start that saving on your next salary day.',
 mv_quiz=[{'q': f'Your goal is {r(goal)} in {months} months. How much a month?', 'o': [r(1200), r(per), r(6000)], 'a': 1, 'why': f'{r(goal)} ÷ {months} = {r(per)}.'},
          {'q': f'You have {r(left)} left to save in 2 months. How much a month?', 'o': [r(2000), r(per2), r(6000)], 'a': 1, 'why': f'{r(left)} ÷ 2 = {r(per2)}.'}],
 quora_title='Can YOU answer these 3 questions about saving for a goal?',
 quora_lines=[f'1. Your goal is {r(goal)} in {months} months. How much a month? ({r(goal)} ÷ {months} = {r(per)}.)', '2. Where should goal money live? In a separate pot, not your everyday spending account.', f'3. You missed a month and {r(left)} is left for 2 months? Re-plan: {r(per2)} a month, or move the date a little.', 'A goal with a number and a date is a plan. Without them, it stays a wish.'],
 checks=c4))

# ---------------- Mon 7 Dec: Myth or Fact: bigger discount ----------------
jacket = 4000; jd = 50; spendA = jacket * (100 - jd) // 100
shoes = 1500; sd = 20; spendB = shoes * (100 - sd) // 100; saveB = shoes - spendB
assert spendA == 2000 and spendB == 1200 and saveB == 300
c5 = [{'claim': 'Jacket at 50% off', 'computed': f'{r(jacket)} × 50% = {r(spendA)} spent'},
      {'claim': 'Shoes at 20% off', 'computed': f'{r(shoes)} × 80% = {r(spendB)}; saving {r(shoes)} − {r(spendB)} = {r(saveB)}'}]
ITEMS.append(dict(
 date='2026-12-07', weekday='Monday', category=66, kind='myth',
 title='Myth or Fact: A Bigger Discount Means a Bigger Saving', slug='myth-or-fact-bigger-discount-bigger-saving',
 excerpt='Myth. A discount only saves money on something you were going to buy anyway. On an unplanned buy, even 50% off is spending.',
 content_html=f"""<p><strong>Verdict: Myth.</strong> A discount only saves you money on something you were already going to buy. If you did not plan to buy it, even "50% off" is not a saving. It is spending.</p>
<p>Shops know that a big red number makes our brain feel like we are winning. But your bank balance does not care about the percentage. It only cares about how much money left your account.</p>
<h2>A simple ₹ example</h2>
<p>Sunita sees two offers on the same day.</p>
<ul>
<li><strong>Offer A:</strong> a {r(jacket)} jacket at 50% off. She does not need a jacket. If she buys it, she spends <strong>{r(spendA)}</strong>. Compared to not buying, she saves {r(0)}.</li>
<li><strong>Offer B:</strong> {r(shoes)} school shoes for her son at 20% off. He really needs new shoes this month. She pays {r(spendB)} and saves <strong>{r(saveB)}</strong> on something she had to buy anyway.</li>
</ul>
<p>The smaller discount gave the real saving. The bigger discount would have cost her {r(spendA)}.</p>
<h2>Why the myth feels true</h2>
<p>"You saved {r(spendA)}!" is printed on the bill, so it feels like money came to us. And sales often come with timers, "only 2 left" and "today only", which push us to decide fast. When we decide fast, we think about the discount, not about the need.</p>
<h2>What to do instead</h2>
<ul>
<li><strong>Need first, discount second.</strong> Ask "Would I buy this at full price?" If the answer is no, the discount does not matter.</li>
<li><strong>Keep a "need soon" list.</strong> When a sale comes, buy only from the list. That is where real savings are.</li>
<li><strong>Count money spent, not money "saved".</strong> Look at what leaves your account. That is the honest number.</li>
</ul>
<h2>A quick test before you pay</h2>
<p>Before you tap "buy" in any sale, run these three questions in your head:</p>
<ol>
<li>Was this on my list before I saw the sale?</li>
<li>Would I still buy it at full price next month?</li>
<li>Is the money for it already in this month's budget?</li>
</ol>
<p>Three yeses? Enjoy the discount. Even one no? Close the tab, wait a day and see if you still want it. Most of the time, the urge fades by morning, and so does the "saving".</p>
<h2>When a big discount IS good</h2>
<p>If something is on your list, you have compared prices, and the money is in your budget, a big discount is great. The problem is never the discount. It is buying things we didn't need because of it.</p>
<p>Practise telling needs from wants with the <a href="https://moneyviel.com/money-tools/needs-vs-wants/">Needs vs Wants</a> tool, and read <a href="https://moneyviel.com/learn/articles/the-24-hour-rule-a-simple-way-to-stop-impulse-buys/">the 24-hour rule</a> before your next sale.</p>""",
 small_step='Write a "need soon" list of 3 things your home needs in the next month. The next time you see a sale, buy only from that list.',
 jetpack_message=f"Does a big discount always save YOU more? Myth! 🏷️\n\n50% off a {r(jacket)} jacket you didn't need = {r(spendA)} spent.\n20% off {r(shoes)} shoes you needed = {r(saveB)} saved.\n\nNeed first, discount second. Which sale tempts you most? 👇\n\n#MoneyViel #PersonalFinance #MythOrFact #SmartShopping",
 x_caption=f"Does a bigger discount mean a bigger saving? Myth. 50% off a {r(jacket)} jacket you didn't need = {r(spendA)} spent. 20% off shoes you needed = {r(saveB)} saved. Need first, discount second. #MoneyViel #PersonalFinance",
 linkedin_hook='The biggest discount in the shop can be the most expensive choice you make.',
 linkedin_bullets=['A discount only saves money on something you were going to buy anyway.', f'50% off an unplanned {r(jacket)} buy = {r(spendA)} spent, not saved.', 'Shop from a "need soon" list when sales come.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #SmartShopping',
 yt_title='Discount Myth: Which Deal Really Saves YOU Money? #MoneyViel #shorts',
 yt_desc_hook='50% off or 20% off: which one saves more? Can you pick the real saving?',
 tool_name='Needs vs Wants', tool_path='moneyviel.com/money-tools/needs-vs-wants',
 yt_hashtags='#MythOrFact #SmartShopping #SavingMoney',
 yt_tags='discount myth, sale shopping tips, does discount save money, impulse buying, smart shopping, needs vs wants, saving money, myth or fact',
 featured=dict(title='Bigger Discount, Bigger Saving?', emoji='🏷️', badge='MYTH OR FACT', lines='Bigger Discount =|Bigger Saving?'),
 pinned_question='Which sale tempts you most: clothes, gadgets or home items? 👇',
 theme='everyday money fixes',
 short=dict(format='thisorthat', label='MYTH OR FACT', hook=dict(text='Does 50% off save YOU more?', emoji='🏷️'),
  promise='Pick the real saving',
  scenes=[dict(type='thisorthat', q='Which deal saves YOU more money?',
   a=dict(e='🛍️', title='Jacket: 50% off', lines=[f"{r(jacket)} · you didn't need it"], result=f'{r(spendA)} spent'),
   b=dict(e='👟', title='Shoes: 20% off', lines=[f'{r(shoes)} · child needs them'], result=f'{r(saveB)} saved'),
   answer='b', why='A discount saves only on what you needed anyway.'),
          dict(type='question', q='Sale timer: 10 minutes left! Best move?', options=[{'t': 'Buy fast', 'e': '⏰'}, {'t': 'Check your list first', 'e': '📝'}, {'t': 'Add more to cart', 'e': '🛒'}], answer=1, why='Timers rush you. Your list protects your money.')],
  end=dict(lines=["2/2? You shop smart 💪", '1/2? Almost there', '0/2? Save this for the next sale'], cta='Comment your score 👇')),
 mv_tldr=['A discount only saves money on things you were going to buy anyway.', f'50% off an unplanned {r(jacket)} jacket = {r(spendA)} spent.', f'20% off needed {r(shoes)} shoes = {r(saveB)} really saved.', 'Shop sales from a "need soon" list.'],
 mv_try='Write a "need soon" list of three things your home needs this month, and buy only from it during the next sale.',
 mv_quiz=[{'q': f'You buy a {r(jacket)} jacket you didn\'t need at 50% off. Compared to not buying, what did you save?', 'o': [r(2000), r(0), r(4000)], 'a': 1, 'why': f'You spent {r(spendA)}; not buying would have saved it all.'},
          {'q': f'Shoes you need cost {r(shoes)}, now 20% off. How much do you save?', 'o': [r(200), r(saveB), r(1200)], 'a': 1, 'why': f'{r(shoes)} × 20% = {r(saveB)}.'}],
 quora_title='Does a bigger discount always mean a bigger saving?',
 quora_lines=['Myth. A discount only saves money on something you were already going to buy.', f'50% off a {r(jacket)} jacket you did not need means {r(spendA)} spent, not saved.', f'20% off {r(shoes)} shoes your child needs means {r(saveB)} really saved.', 'Before any sale, ask: "Would I buy this at full price?" If not, the discount does not matter.'],
 checks=c5))

# ---------------- Tue 8 Dec: Story (cast): Ronnie's first paycheck ----------------
pay = 20000; save = pay // 10; needs = 12000; family = 3000; fun = pay - save - needs - family; party = 2500
assert save == 2000 and fun == 3000 and save + needs + family + fun == pay and fun - party == 500
c6 = [{'claim': 'Save a tenth first', 'computed': f'{g(pay)} ÷ 10 = {g(save)}'},
      {'claim': 'Plan adds up', 'computed': f'{g(save)} + {g(needs)} + {g(family)} + {g(fun)} = {g(pay)}'},
      {'claim': 'Party within fun money', 'computed': f'{g(fun)} − {g(party)} = {g(fun - party)} left'}]
ITEMS.append(dict(
 date='2026-12-08', weekday='Tuesday', category=66, kind='story',
 title="Story: Ronnie's First Paycheck Plan", slug='story-ronnie-first-paycheck-plan',
 excerpt=f'Ronnie\'s first pay arrived and his phone lit up with plans. The trick that saved him: save first, then plan the rest.',
 content_html=f"""<p><em>From Mr. Hoot's Money Stories.</em></p>
<p>Ronnie Viel got his first paycheck on a Friday: {g(pay)}. By Friday evening, his phone had already decided how to spend it.</p>
<p>The lesson Mr. Hoot loves in this story is simple: <strong>on payday, pay yourself first.</strong> Put a small part aside before anything else, then plan the rest. Fun is welcome, as long as it is planned.</p>
<h2>The messages</h2>
<p>"Party at the new place Saturday! 🎉 {g(party)} each," said the group chat. "Phone sale ends tonight!" said another message. "Bro, you're earning now. Treat us!" said a friend.</p>
<p>Ronnie smiled. It felt good to finally have money of his own. His thumb hovered over the sale link. A new phone, a party, a dinner for friends. Each one alone looked small. Together, Mr. Hoot noted, they could eat a whole month's pay before Monday.</p>
<h2>The turning point</h2>
<p>Then he remembered what his brother Victor had said at the wedding last month: "The first paycheck sets the habit for all the others."</p>
<p>So Ronnie put the phone down and took a page. Before spending anything, he wrote his plan:</p>
<ul>
<li><strong>Save first:</strong> a tenth of his pay, {g(save)}, moved to savings the same day.</li>
<li><strong>Needs:</strong> {g(needs)} for his share of rent, travel, food and phone.</li>
<li><strong>Family:</strong> {g(family)} to help at home.</li>
<li><strong>Fun:</strong> the rest, {g(fun)}.</li>
</ul>
<p>{g(save)} + {g(needs)} + {g(family)} + {g(fun)} = {g(pay)}. Every part of the pay had a job.</p>
<h2>What happened next</h2>
<p>Ronnie went to the party. It cost {g(party)}, which fit inside his fun money with {g(fun - party)} to spare. He skipped the phone sale; his phone still worked fine. And on Monday, for the first time in his life, he had savings that were not a birthday gift.</p>
<p>"Saving first felt strange for about a day," Ronnie told Grandma Rosa. "Then it felt like freedom."</p>
<h2>Mr. Hoot's 3 lessons</h2>
<ol>
<li><strong>Pay yourself first.</strong> Move savings on payday, before the money gets busy.</li>
<li><strong>Give every part of your pay a job.</strong> Needs, family, savings and fun.</li>
<li><strong>Fun is fine when it is planned.</strong> A plan is not a "no". It is a "yes, within this amount".</li>
</ol>
<h2>Try this today</h2>
<p>On your next payday, move one tenth of your pay to savings before you spend anything. Then write your own four lines: save, needs, family, fun. Check it with the <a href="https://moneyviel.com/learn/articles/monthly-budget-25000-salary/">simple monthly budget guide</a>, and see how your money looks overall with the <a href="https://moneyviel.com/money-tools/money-health-report/">Money Health Report</a>.</p>
<p><em>Amounts in ₹. The same maths works in any currency.</em></p>""",
 small_step='On your next payday, move one tenth of your pay to savings first. Then write four lines: save, needs, family, fun, and give every part of your pay a job.',
 jetpack_message=f"First paycheck: where should YOUR money go first? 💸\n\nRonnie's phone said: party, sale, treat us! He saved a tenth ({g(save)}) first, then planned needs, family and fun. He still went to the party.\n\nWhat did you do with your first pay? 👇\n\n#MoneyViel #PersonalFinance #FirstSalary #SaveFirst",
 x_caption=f"First paycheck: where should YOUR money go first? Ronnie saved a tenth ({g(save)}) on payday, planned needs, family and fun, and still went to the party. Pay yourself first. What did you do with your first pay? #MoneyViel #PersonalFinance",
 linkedin_hook='The first paycheck sets the habit for every paycheck after it.',
 linkedin_bullets=['Pay yourself first: move savings on payday.', 'Give every part of your pay a job: save, needs, family, fun.', 'Fun is fine when it is planned.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #FirstJob',
 yt_title="First Salary Plan: What Should Ronnie Do First? #MoneyViel #shorts",
 yt_desc_hook=f'Ronnie\'s first {g(pay)} paycheck just landed, and his phone is full of plans. What should he do first?',
 tool_name='Money Health Report', tool_path='moneyviel.com/money-tools/money-health-report',
 yt_hashtags='#FirstSalary #SaveFirst #MoneyStory',
 yt_tags='first salary, first paycheck, what to do with first salary, pay yourself first, save first, salary plan, budgeting for beginners, money story',
 featured=dict(title="Ronnie's First Paycheck", emoji='💸', badge='STORY', lines="Ronnie's First|Paycheck Plan"),
 pinned_question='What did you do with your first pay? 👇',
 theme='salary and budgeting',
 short=dict(format='chat', label='STORY', hook=dict(text='First paycheck! Where does YOUR money go?', emoji='💸'),
  promise='Make the smart first move',
  scenes=[dict(type='chat', bubbles=[{'from': 'them', 't': f'Payday! {g(pay)} arrived ✅'}, {'from': 'them', 't': f'Party Saturday! {g(party)} each 🎉'}, {'from': 'them', 't': 'Phone sale ends tonight! ⏰'}],
   q='What should Ronnie do first?', options=[{'t': 'Spend, save what is left', 'e': '🛍️'}, {'t': f'Save {g(save)} first', 'e': '🐷'}, {'t': 'Skip all fun', 'e': '🙅'}], answer=1, why='Pay yourself first. Fun is fine when it is planned.')],
  end=dict(lines=['Got it right? You\'re ready 💪', 'Missed it? Save this for payday'], cta='Comment A, B or C 👇')),
 mv_tldr=['Pay yourself first: move savings on payday.', f'Ronnie saved a tenth: {g(save)} of {g(pay)}.', 'Give every part of your pay a job: save, needs, family, fun.', 'Fun is fine when it fits the plan.'],
 mv_try='On your next payday, move one tenth of your pay to savings before spending anything, then write your four lines: save, needs, family, fun.',
 mv_quiz=[{'q': f'Ronnie earns {g(pay)} and saves a tenth first. How much?', 'o': [g(200), g(save), g(5000)], 'a': 1, 'why': f'{g(pay)} ÷ 10 = {g(save)}.'},
          {'q': f'His fun money is {g(fun)}. The party costs {g(party)}. What is left?', 'o': [g(500), g(1000), g(0)], 'a': 0, 'why': f'{g(fun)} − {g(party)} = {g(fun - party)}.'}],
 quora_title='First paycheck: where should YOUR money go first?',
 quora_lines=[f'In this Mr. Hoot story, Ronnie\'s first pay ({g(pay)}) lands, and his phone fills with parties and sales.', f'He pays himself first: a tenth ({g(save)}) to savings the same day.', 'Then every part of his pay gets a job: needs, family, fun. He still goes to the party, within his fun money.', 'The first paycheck sets the habit for all the others.'],
 checks=c6))

# ---------------- Wed 9 Dec: Guide: save for festivals without debt ----------------
gifts, clothes, food, travel = 8000, 5000, 3000, 2000
fest_total = gifts + clothes + food + travel; m12 = fest_total // 12; m6 = fest_total // 6
assert fest_total == 18000 and m12 == 1500 and m6 == 3000
c7 = [{'claim': 'Last year festival spend', 'computed': f'{r(gifts)} + {r(clothes)} + {r(food)} + {r(travel)} = {r(fest_total)}'},
      {'claim': 'Saving from 12 months ahead', 'computed': f'{r(fest_total)} ÷ 12 = {r(m12)}'},
      {'claim': 'Saving from 6 months ahead', 'computed': f'{r(fest_total)} ÷ 6 = {r(m6)}'}]
ITEMS.append(dict(
 date='2026-12-09', weekday='Wednesday', category=38, kind='guide',
 title='How to Save for Festivals Without Debt', slug='save-for-festivals-without-debt',
 excerpt=f'Add up last year\'s festival spend, divide it by the months left, and save that amount each month in a separate festival pot.',
 content_html=f"""<p>To save for festivals without debt, <strong>add up what you spent last festival season, divide it by the months left until the next one, and save that amount every month in a separate "festival pot".</strong> When the festival comes, you spend from the pot, not from a loan or a card you cannot clear.</p>
<p>Festivals are joyful, and they are also predictable. Whether your family celebrates Diwali, Eid, Christmas, Onam, Pongal or another festival, the date is known months ahead. That makes festival spending one of the easiest big costs to plan for.</p>
<h2>Step 1: Find last year's number</h2>
<p>Look back at last festival season and add up what you spent. Check your bank statement, card bills and any notes. Include everything: gifts, clothes, sweets and food, travel to family, decorations and pooja or prayer items.</p>
<p>Here is an example family:</p>
<ul>
<li>Gifts: {r(gifts)}</li>
<li>New clothes: {r(clothes)}</li>
<li>Sweets and food: {r(food)}</li>
<li>Travel to family: {r(travel)}</li>
</ul>
<p>Total: <strong>{r(fest_total)}</strong>. That is your starting number. If prices have gone up, round it up a little.</p>
<h2>Step 2: Divide by the months left</h2>
<p>The earlier you start, the smaller the monthly amount:</p>
<ul>
<li>Starting <strong>12 months</strong> before: {r(fest_total)} ÷ 12 = <strong>{r(m12)} a month</strong>.</li>
<li>Starting <strong>6 months</strong> before: {r(fest_total)} ÷ 6 = <strong>{r(m6)} a month</strong>.</li>
</ul>
<p>Same festival, same joy. Starting six months earlier halves the monthly amount. If the monthly number feels too big, trim the plan now, while you still have time, not in the shop.</p>
<h2>Step 3: Keep a separate festival pot</h2>
<p>Move the monthly amount on salary day into a separate savings account, a recurring deposit or even a labelled envelope at home. The key is that it is <em>not</em> your everyday spending money. Money you cannot see is money you do not accidentally spend.</p>
<p>This is a kind of sinking fund: money saved for a cost you know is coming. It is different from your emergency fund, which is for surprises, so do not dip into that for festivals.</p>
<h2>Step 4: Spend from a list, not from the mood</h2>
<p>A few weeks before the festival, make a list with a price next to each item. Festival sales are loud, and it is easy to buy more than you planned. Shop from the list, and pause before any extra buy. Our <a href="https://moneyviel.com/learn/articles/the-24-hour-rule-a-simple-way-to-stop-impulse-buys/">24-hour rule</a> helps here.</p>
<h2>Ideas to trim the festival bill without losing the joy</h2>
<ul>
<li><strong>Set a gift budget per person</strong> and agree on it with family. Many relatives are relieved when someone suggests it.</li>
<li><strong>Make some gifts at home:</strong> sweets, cards or a family photo print often mean more than shop gifts.</li>
<li><strong>Book travel early.</strong> Tickets close to festival dates usually cost more.</li>
<li><strong>Reuse decorations</strong> and store them carefully for next year.</li>
<li><strong>Buy clothes when you need them</strong>, not only because a festival sale says so.</li>
</ul>
<h2>Step 5: Why debt makes festivals cost more</h2>
<p>Paying for celebrations with a loan or a card bill you cannot clear in full means you pay for the festival twice: once in joy, and again in interest over the next months. Planned saving costs nothing extra. If you already have festival debt, focus on clearing it before the next season starts.</p>
<h2>Your festival savings checklist</h2>
<ol>
<li>Add up last festival season's spend.</li>
<li>Count the months until the next festival.</li>
<li>Divide to get your monthly amount.</li>
<li>Set up the monthly transfer on salary day into a separate pot.</li>
<li>Make a priced shopping list a few weeks before.</li>
<li>Spend only from the pot.</li>
</ol>
<p>Want to see where festival spending fits in your monthly money? Read <a href="https://moneyviel.com/learn/articles/monthly-budget-25000-salary/">How to Make a Monthly Budget on a ₹25,000 Salary</a>, and plan your festival in minutes with the <a href="https://moneyviel.com/money-tools/festival-budget-planner/">Festival Budget Planner</a>.</p>
<h2>Quick answers</h2>
<p><strong>How much should I save each month for festivals?</strong><br>Take last season's total and divide by the months left. For {r(fest_total)} over 12 months, that is {r(m12)} a month.</p>
<p><strong>Where should I keep festival savings?</strong><br>Somewhere separate from daily spending, like a separate savings account, a recurring deposit or a labelled envelope.</p>
<p><strong>Is it OK to use my emergency fund for festivals?</strong><br>Better not. Emergency money is for surprises. Festivals are planned, so they get their own pot.</p>
<p><strong>What if I am starting late, just two or three months before?</strong><br>Do the same sum with the months you have, and trim the list to fit. A smaller festival paid in full feels better than a bigger one that is still being paid for months later.</p>""",
 small_step='Find last festival season\'s total spend tonight. Divide it by the months until your next festival, and set up that monthly transfer to a separate festival pot on your next salary day.',
 jetpack_message=f"Do festivals leave YOUR wallet empty for months? 🪔\n\nLast season's spend: {r(fest_total)}. Start 12 months early = {r(m12)} a month. Start 6 months early = {r(m6)}.\n\nSame joy, no debt. Which festival are you saving for? 👇\n\n#MoneyViel #PersonalFinance #FestivalBudget #SavingMoney",
 x_caption=f"Do festivals leave YOUR wallet empty? Last season: {r(fest_total)}. Save from 12 months ahead = {r(m12)} a month. From 6 months = {r(m6)}. Same joy, no debt. Which festival are you saving for? #MoneyViel #PersonalFinance",
 linkedin_hook='Festivals are joyful and predictable. That makes them one of the easiest big costs to plan.',
 linkedin_bullets=['Add up last festival season\'s spend.', f'Divide by months left: {r(fest_total)} ÷ 12 = {r(m12)} a month.', 'Keep a separate festival pot and shop from a priced list.'],
 linkedin_tags='#MoneyViel #PersonalFinance #MoneyTips #FinancialLiteracy #Budgeting',
 yt_title='How to Save for Festivals Without Debt: Guess the Monthly Amount #MoneyViel #shorts',
 yt_desc_hook=f'Festival spend of {r(fest_total)}: how much a month if you start early? Guess before the timer ends!',
 tool_name='Festival Budget Planner', tool_path='moneyviel.com/money-tools/festival-budget-planner',
 yt_hashtags='#FestivalBudget #SavingMoney #NoDebt',
 yt_tags='how to save for festivals, festival budget, festival savings plan, save money for diwali, festival without debt, sinking fund, budgeting tips india, saving money',
 featured=dict(title='Save for Festivals, No Debt', emoji='🪔', badge='GUIDE', lines='Save for Festivals|Without Debt'),
 pinned_question='Which festival are you saving for next? 👇',
 theme='salary and budgeting',
 short=dict(format='guess', label='GUIDE', hook=dict(text='Do festivals empty YOUR wallet?', emoji='🪔'),
  promise='Plan it with one simple sum',
  scenes=[dict(type='guess', q=f'Festival costs {r(fest_total)}. Start 12 months ahead. Per month?', options=[r(1000), r(m12), r(3000)], answer=1, value=m12, prefix='₹', why=f'{r(fest_total)} ÷ 12 = {r(m12)} a month.'),
          dict(type='guess', q='Start only 6 months before. Per month?', options=[r(1500), r(m6), r(6000)], answer=1, value=m6, prefix='₹', why=f'{r(fest_total)} ÷ 6 = {r(m6)}. Start early, save less.')],
  end=dict(lines=["2/2? You're ready 💪", '1/2? Almost there', '0/2? Save this and try again'], cta='Comment your festival 👇')),
 mv_tldr=['Add up last festival season\'s spend.', f'Divide by the months left: {r(fest_total)} ÷ 12 = {r(m12)} a month.', 'Keep a separate festival pot, not your emergency fund.', 'Shop from a priced list to avoid debt.'],
 mv_try='Add up last festival season\'s spending tonight, divide it by the months to your next festival, and set up that monthly transfer.',
 mv_quiz=[{'q': f'Festival spend is {r(fest_total)}. You start saving 12 months ahead. How much a month?', 'o': [r(1000), r(m12), r(3000)], 'a': 1, 'why': f'{r(fest_total)} ÷ 12 = {r(m12)}.'},
          {'q': 'Where should festival savings be kept?', 'o': ['In your emergency fund', 'In a separate festival pot', 'In your daily spending account'], 'a': 1, 'why': 'Festivals are planned costs, so they get their own pot.'}],
 quora_title='Do festivals leave YOUR wallet empty for months?',
 quora_lines=['Festivals are joyful and predictable. That makes them easy to plan for.', f'Add up last season\'s spend. Example: {r(fest_total)}. Divide by the months left: 12 months = {r(m12)} a month, 6 months = {r(m6)}.', 'Keep it in a separate festival pot, not your emergency fund, and shop from a priced list.', 'Same joy, no debt.'],
 checks=c7))

if __name__ == '__main__':
    for it in ITEMS:
        assert len(it['excerpt']) <= 155, (it['date'], len(it['excerpt']))
        assert len(it['yt_title']) <= 100, it['yt_title']
        assert len(it['x_caption']) <= 270, (it['date'], len(it['x_caption']))
        for q in it['mv_quiz']: assert len(q['o']) == 3 and 0 <= q['a'] < 3
        for t in it['mv_tldr']: assert len(t) < 90, t
        json.dump(it['short'], open(os.path.join(H, f"short_{it['date']}.json"), 'w'), ensure_ascii=False, indent=1)
    json.dump(ITEMS, open(os.path.join(H, 'items.json'), 'w'), ensure_ascii=False, indent=1)
    import re
    for it in ITEMS:
        w = len(re.sub('<[^>]+>', ' ', it['content_html']).split())
        print(it['date'], it['kind'], it['short']['format'], w, 'words', len(it['x_caption']), 'x chars')
