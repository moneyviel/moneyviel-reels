# Reviewer brief (GATE 1) for main batch b1217
## 2b. GATE 1: independent compliance review of every script (BEFORE rendering)
Spawn a separate reviewer agent (Agent tool, fresh context, give it only the specs + this checklist, NOT your reasoning). It must return PASS / FIX (with exact edits) / HOLD for each item. Apply fixes, then re-review until PASS. Any HOLD → drop that item, write it to `state/held.json` with the reason, replace it with a new item and review that too. Never publish an item that did not PASS.

**Compliance checklist (all must be true):**
1. **Education yes, advice no (SEBI-safe; owner-approved 2026-11-04):** investor EDUCATION is allowed and encouraged: how SIPs, mutual funds (NAV, expense ratio, direct vs regular), compounding, rupee-cost averaging, asset classes, risk vs return, diversification, asset allocation as a concept, term vs health insurance, claim settlement ratio, reading a policy, checking an adviser's SEBI registration, scam red flags. NOT allowed: naming or ranking any specific stock, mutual fund/scheme, AMC, bank, insurer, broker, app, fintech or crypto; "best fund/policy" lists; buy/sell/hold calls or telling a reader what to invest in; return promises or past-performance claims for any product; market predictions or timing; ANY market, sector, company or economy commentary (owner works in equity research: conflict of interest); live or recent (last 3 months) market prices or index levels. Investment/insurance pieces end with a line suggesting a SEBI-registered investment adviser (or licensed insurance adviser) for personal decisions.
2. **No guarantees or misleading claims (ASCI-style honesty):** no "guaranteed", "risk-free", "double your money fast", "get rich"; any growth number says "assumed X% return, not guaranteed"; maths verified by actually computing it in code; claims are general and true.
3. **Facts that change over time** (tax slabs, limits like DICGC ₹5 lakh, interest rates, laws): avoid them; if essential, verify with a web search on the day and write "as of <month year>".
4. **No conflict of interest / no third parties:** no brand names, logos, products, people, companies, competitors, politicians, celebrities or employers; no affiliate links, sponsorships or endorsements; no disparagement of anyone; links only to moneyviel.com and the Moneyviel YouTube channel.
5. **Copyright / IP:** original wording only (no song lyrics, book passages or copied quotes; well-known proverbs only if public domain and unattributed paraphrase); only the built-in original music; no third-party images, characters or logos.
6. **No harm:** nothing that encourages debt, gambling, betting, crypto speculation, loan apps, skipping insurance or EMIs, or risky behaviour; no shaming of poverty, debt, gender, caste, religion, region, age or body; no fear-mongering; nothing about self-harm; suitable for all ages and families; respectful of all communities and festivals.
7. **Privacy:** characters are clearly illustrative everyday people with common first names only; no real people, no personal data, no real-looking documents/screens of real apps.
8. **Platform rules:** YouTube "Not made for kids"; titles/descriptions/hashtags honestly match the video (no clickbait that misleads); no misleading thumbnails; hashtags relevant and ≤ 8.
9. **Disclaimer:** every website post ends with the paragraph `This content is for general education only and is not financial, investment, tax or legal advice. Please consult a qualified professional before making financial decisions.` and every YouTube description contains `Education only, not financial advice.`
10. **Language & accuracy:** correct spelling/grammar, ₹ amounts formatted Indian-style, numbers consistent between video, post and caption.

## Short design rules (0m)
**A. The "Can YOU?" pattern (every Short is a little game the viewer plays)**
1. **0–2 s — personal hook, one line, big:** talk to ONE person. "Your salary came today. Where does ₹1 go first?" / "Can YOU get 3 out of 3?" / "Be honest: do YOU do this?" Never invent statistics ("90% fail") — only real, sourced numbers.
2. **The promise (1 line, ≤ 2 s):** what they'll be able to do after 40 seconds.
3. **One question per screen.** Question at top (≤ 12 words). Options BELOW, **each on its own line, one big tappable-looking card per option: "A", "B", "C"** with an emoji (max 3 options, ≤ 5 words each). Never options inside a sentence.
4. **Thinking time:** a visible 5-second countdown ring + "Pause and decide 🤔" / "Type A, B or C in the comments". Soft tick sound. The answer is NEVER on screen before the countdown ends.
5. **Reveal:** the right card turns green with ✅ and grows; wrong cards fade to grey. Then ONE "why" line (≤ 12 words, plain words). Ding sound.
6. **Score tracker** always visible in a corner: "YOUR SCORE: 1/3" — the viewer keeps score in their head and feels it's about them.
7. **Ending (last 4–5 s):** "3/3? You're ready 💪 · 2/3? Almost · 0–1? Save this and try again" + "Comment your score 👇". The last frame should flow back into the first (loop = rewatches).
8. Length: 35–58 s. Longer is fine if every second is readable — clarity beats speed.

**B. Formats to rotate (never the same format two days running)** — all built on A:
- **Quiz** (3 questions, as above).
- **Spot the mistake:** a simple 4-line budget or bill on screen; "One line will cost YOU money. Which?" → countdown → circle it.
- **This or That:** split screen, two choices (e.g. "₹2,000 EMI for 12 months" vs "save ₹2,000 for 12 months, then buy") → countdown → the total-cost reveal.
- **Guess the number:** "How much does a ₹500 daily habit cost in a year?" → three number cards → countdown → counter animation to the answer (computed in code).
- **Rate yourself:** 4 quick yes/no habits; "Count YOUR yeses" → what your score means + one next step.
- **Your day (POV chat):** phone-chat bubbles ("Salary credited ✅", "Sale ends tonight!") — viewer decides the reply → reveal the smart move.

**C. Readability (hard rules, GATE 2 checks them)**
- **Safe zone:** keep ALL important text inside x 80–900 px and y 380–1500 px (1080×1920). YouTube covers the top ~350 px (chips/menu), the right ~180 px (like/comment buttons) and the bottom ~420 px (title, related-video bar). Logo goes small inside the safe zone, not at the very top/bottom.
- **Contrast:** dark solid background (brand navy `#1b1340` or deep purple) with white text and ONE accent (gold or green/red for answers). No light text on bright pink/orange, no busy gradients behind words. Text has no transparency.
- **Size:** questions ≥ 72 px, options ≥ 64 px, small lines ≥ 48 px, bold font, max 2 lines per text block, left-aligned option cards.
- **Words:** Class-6 English, ≤ 12 words per screen, no jargon (or explain it in 4 words), ₹ amounts with commas.
- **Time on screen:** each text stays at least (words ÷ 2.5) + 1.5 seconds; nothing flashes. Only ONE new thing appears at a time.

## Adult interactive beat (0v item 4)
   - Every episode carries one interactive beat written for ADULTS (founder rule 3 Dec 2026; applies to ALL grown-up content: pins, Shorts, Reels, Stories, YouTube Posts): a real, thought-provoking choice a grown-up would actually weigh and respect, e.g. "Pay off the 18% card first, or build a 3-month emergency fund first?", "Mira's parents offer ₹5 lakh for the wedding with strings attached. Accept or decline?", "Would you take the higher-paying job with no savings plan, or the lower one with a pension?". Never childish quizzes (no "guess the coins", "which is bigger", simple sums or obvious answers). Each option must be defensible; the next episode shows what the character chose and why, with the numbers, without calling the other choice stupid. Kids content keeps its own kids-level questions.

## Search rules (0u)
2. **Script:** the main search phrase is spoken (or shown, kids) in the first 5 seconds and once more mid-video. Suspense rules of 0r still apply.
3. **Title:** main search phrase first, then the curiosity hook; ≤ 60 characters; no clickbait the video does not pay off. Kids: the series name + episode + the question (e.g. "Pip's Money Club Ep 3: Where Did the Coins Go?").
4. **Description and tags:** first 2 lines = the main phrase in a natural sentence + the matching moneyviel.com link (main channel only; kids: no links that lead to purchases); then a 2–3 line summary with 2–3 related phrases; chapters for long videos (0:00 first, ≥ 3 chapters, each ≥ 10 s); 5–8 exact-match tags; at most 3 hashtags (#MoneyViel + 2 topic). Never repeat words to stuff keywords.
5. **Thumbnail (with 0r):** its words never repeat the title; they add the missing half of the question.

## Article format (section 1 + 2 + 0q)
Card rules for EVERY post (Knowtopia shows the title, the excerpt and the first ~1,400 characters of text; CA Foundation students, some under 18, read it inside the app without a link):
- Excerpt (≤ 155 chars) = the one-line takeaway / direct answer. Never empty.
- First 2–3 paragraphs must stand alone as the full tip (no "see the video above", no "click here").
- Suitable for every age and family; ₹ examples small and everyday.
- Indian context (₹, Indian names, UPI, SIP, EMI, festivals), warm and relatable, short sentences.
- Myth or Fact (400–700 words): the belief in the title; first paragraph gives the verdict (Myth / Fact / Partly true) and why in 2 sentences; then a ₹ example (maths computed in code), "What to do instead" (3 bullets), and a link to a fitting MoneyViel tool.
- Story (400–700 words): hook ("Mira earned ₹45,000 but…"), a tiny real-life story with a turning point, one lesson, one "Try this today" action. Names are illustrative; never present as a real person.
- **One story world (owner decision 24 Nov 2026): read `tools/CAST.md` before writing.** Story and Family Money posts, their Shorts, and the example character in long videos use ONLY Mr. Hoot and the Viel Family (Grandpa Soren, Grandma Rosa, Victor, Mira, Ronnie, Nia), narrated by Mr. Hoot; the audience is global, so follow CAST.md's global rules and its CURRENCY rules (₹ symbol, no "bucks", proportions, no lakh/crore in cast stories, end line "Amounts in ₹. The same maths works in any currency."); Story posts start with "From Mr. Hoot's Money Stories." No new one-off names. Keep continuity with the cast timeline and append one line after each cast story. Already-scheduled items stay untouched. The kids' world (Duggu, Chia, Pip, Piggu, Sikka, Granny Owl, Mr Hop) never appears in grown-up content.
- Money Word (400–700 words): plain-English meaning in 1–2 sentences first; then a ₹ example, a common mix-up, and "where you'll see it". Concepts only (e.g. compounding, inflation, emergency fund, EMI, NAV, expense ratio, credit score, net worth) — no product or market talk. Link https://moneyviel.com/money-tools/money-words/.
- Weekend Challenge (300–600 words): one small, safe, free action for Sat–Sun (e.g. no-spend day, unsubscribe from 3 shopping apps' alerts, list every subscription), why it helps, how to do it step by step, how to note the result. Link the 52-Week Challenge tool where it fits.
- Family Money (400–700 words): a 10–15 minute activity or conversation with children (pocket money jar, price-guessing at the market, needs vs wants game), with age tips (5–8, 9–12, 13+). Never shames children or parents. Link https://moneyviel.com/money-tools/kids/.
- Quiz (300–600 words): 3 multiple-choice questions on one theme; answers with one-line explanations come after the questions under the heading "Answers"; end with "Check your full money health" → the Money Health Report tool. Close with an original one-line "Quote of the week".
- guide (search post, owner-approved 2026-11-04 to grow Google traffic): pick ONE exact question everyday Indians type into Google, not already answered on moneyviel.com (check `/wp-json/wp/v2/search?search=...`) or in `used`. Evergreen money-habit questions only, e.g. "how to make a monthly budget on a ₹25,000 salary", "how much emergency fund do I need", "how to save money from a small salary", "50/30/20 rule explained with Indian example", "how to plan a wedding budget", "how to split rent with flatmates fairly", "how to stop impulse buying", "how to teach kids about money", "how to save for a festival without debt". Investing and insurance EDUCATION questions are welcome too (e.g. "how does a SIP work", "SIP vs lump sum explained", "what is NAV", "what is an expense ratio", "direct vs regular mutual fund plans", "term vs health insurance", "how much term cover do I need (rule of thumb, check with an adviser)", "how to check if an adviser is SEBI registered"). Never questions about which specific fund/stock/policy/card/loan/app to choose, market outlook, tax slabs, or anything ruled out in checklist items 1, 3 or 6.
  - Website article 700–1,100 words: title = the question in plain words (≤ 60 chars); slug = 3–6 keyword words; first paragraph answers the question in 2–3 sentences; 3–5 `<h2>` sections with short paragraphs, one worked ₹ example (maths computed in code), one numbered checklist; a short "Quick answers" section with 3 question/answer pairs; link to the matching MoneyViel calculator/game and to 2 older moneyviel.com posts (real URLs found via REST). Excerpt (≤ 155 chars) = the direct answer. If Rank Math meta is writable via REST (`meta.rank_math_focus_keyword`, `meta.rank_math_description`), set them; otherwise skip silently.
  - The video for a guide is a 30–45 s tip-style summary of the article; the post embeds it at the TOP of the article (same embed block as other posts), then the article, then the disclaimer.
  - The reviewer agent (GATE 1) reviews the full article text too.
- From now on, EVERY new post in 38/66 must be created with these REST meta fields (POST /wp/v2/posts with "meta": {...}):
  - mv_tldr: 3–4 short points, one per line (each under 90 characters, plain words, the real takeaways).
  - mv_try: one concrete action for today, 1–2 sentences, free and safe.
  - mv_quiz: JSON string of exactly 2 questions: [{"q":"...","o":["...","...","..."],"a":<index of correct option>,"why":"one-line explanation"}]. Facts must match the post; maths checked in code; one clearly correct option; education only.
  GATE 1 reviewer checks these three fields too.

## Cast rules (CAST.md) for Story/Family/saga quiz
Kids content is a separate world for younger viewers (Duggu, Chia, Pip; Mr. Hoot may appear there too). Never put Duggu or Chia in grown-up content.

## Rules

- **Story** (Tue) and **Family Money** (Sat) posts, their Shorts, and the example character in long videos (`say` scenes) always use this cast.
- Every Story post starts with the line: *From Mr. Hoot's Money Stories.*
- **Global audience:** choose situations that happen everywhere (fake job fees, task scams, fake bank calls, parcel scams, loan apps, impulse buys, weddings, first jobs, retirement). Avoid India-only terms in cast stories (UPI, KYC, mehendi, shagun) unless the owner asks. Use round, easy numbers.
- **Currency (owner decision 25 Nov 2026): rupees, written so the world can follow.**
  1. Show the ₹ symbol on amounts (on screen, in posts, in emails). Never write "bucks" (it means US dollars) and don't keep repeating the word "rupees".
  2. In narration (Mr. Hoot voice-overs), say the number alone: "She saved forty-five thousand." Say "rupees" only when it is needed to avoid confusion.
  3. Prefer plain money words: "her savings", "the budget", "a month's pay", "the bill", "the loan".
  4. Teach in proportions: "a tenth of her pay", "half the budget", "three months of expenses". The lesson must work in any currency.
  5. No lakh or crore in cast stories: write ₹1.6 million or ₹160,000 (international grouping, e.g. ₹45,000, ₹160,000, ₹1,600,000). India-only guides may still use lakh/crore.
  6. End every cast story (post, video description, email) with: "Amounts in ₹. The same maths works in any currency."
  Older content stays as it is (incl. the wedding story pins and the wedding planner sample data).
- Keep continuity: check "Timeline so far" so nothing contradicts an earlier story. After publishing a cast story, append one line to the timeline.
- All compliance rules (RUNBOOK section 2b) still apply: education only; no real brands, apps or people named as scammers.

## Timeline so far

- Nov 2026: **Victor and Mira's wedding** (7 episodes on Pinterest; website post 2593). The two families agree ONE budget, keep a 10% surprise fund, split shared costs 60:40 (Viels : Mira's family), log every payment, and finish under budget.
- Dec 2026: **Grandma Rosa's wish list notebook** (Family Money, post 2649, 5 Dec): when the children were growing up, each wrote 3 wishes with price tags; Nia saved ₹100 a week for 12 weeks for a ₹1,200 paint set.
- Dec 2026: **Ronnie's first paycheck** (Story, post 2663, 8 Dec): ₹20,000 first pay; saved a tenth (₹2,000) first, needs ₹12,000, family ₹3,000, fun ₹3,000; went to a ₹2,500 party; skipped a phone sale. Remembered Victor's line at the wedding: "The first paycheck sets the habit for all the others."
- Dec 2026: **Grandpa Soren's gift envelope** (Family Money, batch b1210, 12 Dec; flashback): every December when the children were small, Soren gave each child ₹500 in an envelope for 5 people's gifts. Ronnie (about nine) spent ₹400 on one remote-control car for Victor, had ₹25 each for the other four, and made biscuits with Rosa and hand-drawn cards (Nia still has hers; the car broke in a week).
- Dec 2026: **Ronnie's "easy task" message** (Story, batch b1210, 15 Dec): the week BEFORE his first paycheck, a stranger paid him ₹150 + ₹300 for liking videos, then asked for a ₹5,000 "VIP task" deposit promising ₹7,500. Rosa: "The ₹450 was not your pay. It was the bait." He did not pay; he blocked and reported it. A friend from his course had lost ₹5,000; Ronnie warned the family group chat without the friend's name. (Prequel to the first-paycheck story; says nothing about what he did with the pay.)
