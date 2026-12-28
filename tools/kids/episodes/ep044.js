// Ep 44: Goodbye for now, Piggu & Sikka! (generated from episodes_src6.py; maths checks listed in 'checks')
KIT({
"no": 44,
"title": "Goodbye for now, Piggu & Sikka!",
"bg": "dusk",
"checks": [
[
"4*5",
20
],
[
"30-20",
10
]
],
"beats": [
{
"k": "hook",
"text": "Why is Piggu<br>packing a bag? 🤔",
"prop": "🧳",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "We're off round the world! 🌍<br>I'll send postcards home.",
"prop": "🌍",
"mp": "wow",
"dur": 5.4
},
{
"k": "say",
"who": "sikka",
"text": "We have 30 coins for postcards.<br>Each one costs 5! 📮",
"ms": "wink",
"dur": 5.9
},
{
"k": "guess",
"q": "4 postcards.<br>5 coins each.<br>How many coins?",
"ans": {
"kind": "stacks",
"n": 4,
"step": 5,
"label": "Card"
},
"answer": "20 coins! 📮",
"ansSize": 104
},
{
"k": "choice",
"setup": "30 − 20 = 10<br>coins left.",
"q": "Buy sweets, or leave<br>10 in the Club jar?",
"answer": "Club jar! 💛",
"explain": "Share what<br>you can!",
"hold": 5
},
{
"k": "win",
"who": "piggu",
"text": "See you on<br>a postcard! 🎉",
"prop": "🌍"
},
{
"k": "lesson",
"text": "Plan your money,<br>share what you can! ⭐",
"next": "Meet the NEW Money Club! 🎉"
}
],
"safe": true
});
