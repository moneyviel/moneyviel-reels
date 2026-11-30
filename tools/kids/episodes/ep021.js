// Ep 21: Piggu's Goal Chart (generated from episodes_src2.py; maths checks listed in 'checks')
KIT({
"no": 21,
"title": "Piggu's Goal Chart",
"bg": "sky",
"checks": [
[
"40/5",
8
],
[
"8+1",
9
]
],
"beats": [
{
"k": "hook",
"text": "Can a chart<br>help Piggu? ⭐",
"prop": "⚽",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I want a new ball!<br>It costs 40 coins. ⚽",
"prop": "⚽",
"mp": "wow"
},
{
"k": "say",
"who": "sikka",
"text": "Let's make a<br>goal chart! ⭐",
"ms": "wink"
},
{
"k": "show",
"text": "Save 5 coins<br>every day ⭐",
"sub": "Colour one star<br>each day!",
"prop": "⭐"
},
{
"k": "guess",
"q": "5 coins a day.<br>Ball costs 40 coins.<br>How many days?",
"ans": {
"kind": "stacks",
"n": 8,
"step": 5,
"label": "Day"
},
"answer": "8 days! ⭐"
},
{
"k": "choice",
"setup": "But then… day 4: Piggu<br>spends 5 coins on a sticker!",
"q": "Will it take<br>longer now?",
"answer": "Yes, 1 more day! 🐢",
"explain": "8 + 1 = 9 days.<br>The chart helps!"
},
{
"k": "win",
"who": "piggu",
"text": "All the stars!<br>My new ball! ⚽",
"prop": "⚽"
},
{
"k": "lesson",
"text": "A goal chart keeps<br>you on track! ⭐",
"next": "Lights Off, Coins Saved! 💡"
}
]
});
