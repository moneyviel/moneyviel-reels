// Ep 34: The Team Jar (generated from episodes_src4.py; maths checks listed in 'checks')
KIT({
"no": 34,
"title": "The Team Jar",
"bg": "sky",
"checks": [
[
"20+20",
40
],
[
"60/10",
6
],
[
"6/2",
3
]
],
"beats": [
{
"k": "hook",
"text": "One sled,<br>two friends? 🤝",
"prop": "🛷",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "A sled costs 40!<br>I have 20. 😮",
"prop": "🛷",
"mp": "think",
"dur": 4.8
},
{
"k": "say",
"who": "sikka",
"text": "I have 20 too!<br>A team jar? 🤝",
"ms": "wink",
"dur": 4.8
},
{
"k": "guess",
"q": "Piggu 20 +<br>Sikka 20.<br>Enough for 40?",
"ans": {
"kind": "text",
"text": "20 + 20 = 40"
},
"answer": "Yes! 40 coins! 🛷"
},
{
"k": "say",
"who": "piggu",
"text": "But then… who<br>rides first? 🤔",
"prop": "🛷",
"mp": "think"
},
{
"k": "choice",
"setup": "60 minutes of snow.<br>Turns of 10 minutes.",
"q": "How many turns<br>for each friend?",
"answer": "3 turns each! 🛷",
"explain": "60 ÷ 10 = 6 turns.<br>Take turns: fair!",
"hold": 5.2
},
{
"k": "win",
"who": "sikka",
"text": "Saved together,<br>shared together! 🤝",
"prop": "🛷"
},
{
"k": "lesson",
"text": "Save together,<br>share fairly! 🤝",
"next": "Piggu Adds It Up! ✅"
}
],
"safe": true
});
