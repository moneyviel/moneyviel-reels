# MoneyViel Kids: "Piggu & Sikka" series bible (owner-approved 2026-11-18)

Channel: **@moneyvielkids** (UCZmZj7a0pktCih6UgiNkJqA), Made for Kids. Audience: ages 5–12, worldwide. No voice: everything is told through pictures, speech bubbles, big text and sound effects.

## Characters (only these two; draw anything else as objects: shops, kites, jars, toys, fruit)
- **Piggu**: a pink piggy bank (`MVK.piggu(mood)`). Dreamy, excited, sometimes impulsive. Learns the lesson. Name tag pink.
- **Sikka**: a little gold coin (`MVK.sikka(mood)`). Clever, kind, has the ideas. Name tag gold.
- Moods: happy, wow, think, wink.

## Every episode (Shorts: 45–58 s, never over 59 s)
1. Hook (0–4 s): a big question on screen ("Can tiny coins buy a BIG dream?").
2. Problem: Piggu wants or meets something.
3. Idea: Sikka suggests a plan.
4. **PAUSE & GUESS**: question shown for 1.5 s, then `timer(ts,a,6,y)` (6 s think timer), then the answer built up visually and **held on screen at least 4 s**.
5. A twist or second choice (need or want, wait or buy, share or keep): 3 s timer, answer held at least 3.5 s.
6. Happy ending, then the lesson card ("Small coins + patience = BIG dreams! ⭐").
7. Cliffhanger: "Next time: …" (must match the next episode's story).

## Screen rules (owner's feedback, 18 Nov 2026)
- Every spoken line is a `say('piggu'|'sikka', text, ts, start, {x, baseY, w, tx, ty})` bubble: name tag on top, border and pointer in the speaker's colour, pointer on the speaker's head. Only ONE bubble at a time.
- Characters stand in fixed spots at the bottom (Piggu bottom-left, Sikka bottom-right). Bubbles and text go ABOVE their heads. Nothing ever covers a character's face.
- Max ~12 words per bubble. Big text is dark purple with a white outline (`big()`).
- Money is always **"coins"** (never ₹, $, or any real currency). Small, round numbers (5, 10, 20, 50, 60, 100).
- Every number checked in code before rendering (write the check as a comment at the top of the episode file).
- The logo corner and "Ep N" chip are automatic; the end card shows the big logo.
- Sound effects via `EP.sfx` on every reveal; music via `make_audio.py` (original).
- Emojis that render: 🪁 💡 🤔 ✋ 🎉 ⭐ 💪 🍬 🔍 🍋 🎁 🌱 🎈 🧸 🍎 🌍. Check every frame sheet for boxes (missing glyphs).

## Story arc (go in order; add new ones at the end, never repeat a lesson within 10 episodes)
| Ep | Title | Lesson | Pause & guess (maths) | Twist |
|---|---|---|---|---|
| 1 | Piggu's Kite Dream (LIVE: youtube.com/shorts/q6YibigUdIY) | Save a little every day | 10 a day for 60 → 6 days | Candy: want → skip |
| 2 | Sikka's Mystery Coin | Different countries use different money (never say "every country has its own": the euro is shared) | The coin says 5. Piggu has 20. 20 + 5 = 25 | Keep it or show it to a grown-up? → show a grown-up |
| 3 | The Lemonade Stand 🍋 | Earning by working | 6 cups × 5 coins = 30 | Lemons cost 10 → 30 − 10 = 20 left |
| 4 | Need or Want Market | Needs first | Sort 4 items: apple, water, toy car, sticker | Only 20 coins: what first? |
| 5 | Three Jars | Save, spend, share | 30 coins in 3 equal jars → 10 each | Share jar: who to help? |
| 6 | The Price Tag Puzzle | Compare prices | Ball 25 vs ball 40 → 15 saved | Same ball, different shop |
| 7 | A Gift for Grandma 🎁 | Saving for others | 5 a day for 30 → 6 days | Big gift or homemade card + small gift? |
| 8 | The Wait-a-Day Rule | Don't buy in a rush | Toy 25, has 30 → 5 left if bought | Next day Piggu doesn't want it any more |
| 9 | Coin Count Race | Counting by 5s | 5, 10, 15 … 50 → 10 coins | Race against the timer |
| 10 | The Broken Toy 🧸 | Take care of things | Fix 10 vs new 50 → 40 saved | Glue and fix together |
| 11 | Fair Day 🎈 | Make a budget | 50 coins, 3 rides × 15 → 5 left | Popcorn costs 10: enough? (no) |
| 12 | Sikka's Coin Garden 🌱 | Savings grow when you keep adding (no interest talk: global audience) | 10 a week for 10 weeks → 100 | Taking coins out every day → grows less |
| 13 | Trade Day | Fair swaps | 2 stickers = 1 pencil; 6 stickers → 3 pencils | Unfair swap offer: say no kindly |
| 14 | Too Many Snacks | Small spends add up | 5 a day for 7 days → 35 | Choose 2 snack days instead |
| 15 | Coins Around the World 🌍 | Money looks different around the world | 3 plain + 2 with holes + 2 seven-sided = 7 | Travel coins can't pay at home shops |
| 16 | Piggu Plans a Party 🎉 | Make a party budget | 60 coins: balloons 20 + snacks 30 = 50 → 10 left | Big cake 30 or small cake 10? (small cake fits) |
| 17 | The School Fair Stall 🎪 | Earning by making | 8 bookmarks × 5 = 40 | Paper cost 10 → 30 earned |
| 18 | The Picnic Basket 🧺 | Needs first | 10 + 5 + 10 = 25 of 30 → 5 left | Kite 20: not today |
| 19 | Sweets to Share 🍬 | Sharing | 12 sweets, 4 friends → 3 each | Share or keep? Share |
| 20 | The Two Shops 🏷️ | Compare prices | 3 × 6 = 18 vs pack 15 → save 3 | A pack is a deal only if you need them all |
| 21 | Piggu's Goal Chart ⭐ | Saving for a goal | 40 ÷ 5 = 8 days | Spent 5 on day 4 → 9 days |
| 22 | Lights Off, Coins Saved 💡 | Taking care of what we use | 2 × 7 = 14 | Switch off empty rooms |
| 23 | The Library Treasure 📚 | Some fun is free | 3 books × 10 = 30 (has only 10) | Library: 3 books × 2 days = 6 ≤ 7 → in time |
| 24 | Piggu Checks the Change 🔍 | Count your change, be honest | 20 − 15 = 5 | Shop gives 10 → give 5 back |
| 25 | The Winter Jars ❄️ | Save, spend, share | 45 ÷ 3 = 15 each | Share jar: socks for the giving box |
| 26 | Two Wishes, 20 Coins 🤔 | Choosing what matters | 20 + 20 = 40 > 20 | Already has a yo-yo → puzzle |
| 27 | Sikka's Coin Puzzle 🧩 | Different coins, same amount | 10 + 10 + 5 = 25 | Only 5s: 5 × 5 = 25 |
| 28 | The Wait-and-See List 📝 | Wait before you buy | 15 + 25 + 10 = 50 > 30 | A week later only the kite: 30 − 25 = 5 |
| 29 | The Hole in the Pocket 👖 | Keep coins in a safe place | 40 − 5 − 5 − 5 = 25 | Pocket or safe at home → home |
| 30 | The Gift Budget 🎁 | Budget for gifts | 40 ÷ 4 = 10 each | Toy 15 → 40 − 15 = 25 < 30 → keep it at 10 + a drawn card |
| 31 | Helping Hands ⛄ | Earning by helping (do it well) | 3 jobs × 5 = 15 a day | Rushed, water spilled → do it well; 15 + 15 = 30 |
| 32 | The Warm Scarf 🧣 | Needs first, then wants | 20 + 25 = 45 > 30 | Scarf first → 30 − 20 = 10 left |
| 33 | Piggu's Coin Diary 📒 | Write down what you spend | 5 + 10 + 5 = 20 (30 − 20 = 10) | Snacks 5 + 5 = 10 → write it down |
| 34 | The Team Jar 🤝 | Saving together, sharing fairly | 20 + 20 = 40 | 60 ÷ 10 = 6 turns → 3 each |
| 35 | Piggu Adds It Up ✅ | Add it up before you pay | 12 + 8 = 20 ≤ 25 | Stickers 10: 30 > 25 → put one back |
| 36 | The Strong Pencil ✏️ | Cheap can cost more | 3 × 5 = 15 | Strong pencil 10 lasts 3 weeks → 5 saved; next: festive winter special (Thu 24 Dec) |
(Ep 16–22 specs: tools/kids/episodes_src2.py, scheduled 3–9 Dec 2026. Ep 23–29: tools/kids/episodes_src3.py, 10–16 Dec 2026; payloads `python3 tools/kids/build_kids_payloads.py episodes_src3`. Ep 30–36: tools/kids/episodes_src4.py, 17–23 Dec 2026.)
After Ep 16: continue with new stories on the same lesson list (saving goal, earning, needs vs wants, sharing, comparing, budgeting, waiting, taking care), with fresh situations (school fair, rainy-day jar, birthday party, garden, picnic, festival lights, snow day, beach trip).

## Global and festivals
Rotate everyday settings from many cultures. Festival specials on the day before: Diwali, Christmas, Eid, Lunar New Year, Holi, back to school. No religious teaching; just the celebration and a money lesson (budget for gifts, sharing sweets).

## Big Adventures (16:9, Wed + Sat 17:00 IST from 5 Dec 2026)
Characters: Piggu, Sikka, **Granny Owl** (kind grandmother, gives wise advice; `MVK2.owl`), **Mr Hop** (bunny shopkeeper with a blue apron; `MVK2.bunny`). Every episode keeps the same show pattern (see RUNBOOK 2c) and 10–12 stars.
| BA | Title | World | Lesson | Shop / quiz maths idea |
|---|---|---|---|---|
| 1 | Piggu's Festival Fair 🎡 | fair | Make a plan, then spend | 50 coins: 20+15+10+5 = 50 |
| 2 | Granny's Rainy Day Jar ☔ | home | Keep some savings for surprises | Save 5 a week for 6 weeks = 30; umbrella 25 → 5 left |
| 3 | Mr Hop's Busy Shop 🥕 | shop (new world) | Earning by helping | 4 jobs × 10 = 40 coins |
| 4 | The Birthday Party Plan 🎂 | home + shop | Make a list, keep a little spare (Sikka's surprise party; done 16 Dec, https://youtu.be/dCgm69-SArk) | 60 coins: 25+15+10+5 = 55 → 5 spare → one more pack of hats |
| 5 | Treasure Map of Saving 🗺️ | park (new world) | Goals and steps | 5 steps of 10 = 50 |
| 6 | The Big Swap Market 🔄 | fair | Fair trades (done 16 Dec for Wed 23 Dec, https://youtu.be/omJt0rQyGfY, post 2808) | 2 stickers = 1 pencil |
| 7 | Snow Day Lemonade… Hot Cocoa! ☕ | home | Earning + costs | 8 cups × 5 = 40, costs 15 → 25 |
| 8 | Granny's Garden Coins 🌱 | park | Keep adding, watch it grow | 10 a week × 8 = 80 |
Festival specials (Diwali, Christmas, Eid, Lunar New Year) replace the normal episode on the nearest Wed/Sat.
