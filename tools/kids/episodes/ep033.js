// Ep 33: Piggu's Coin Diary (generated from episodes_src4.py; maths checks listed in 'checks')
KIT({
"no": 33,
"title": "Piggu's Coin Diary",
"bg": "sun",
"checks": [
[
"5+10+5",
20
],
[
"30-20",
10
],
[
"5+5",
10
]
],
"beats": [
{
"k": "hook",
"text": "Where did<br>my coins go? 📒",
"prop": "📒",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I had 30 coins.<br>Now only 10! 😮",
"mp": "wow",
"dur": 4.8
},
{
"k": "say",
"who": "sikka",
"text": "Let's look in your<br>coin diary! 📒",
"prop": "📒",
"ms": "wink"
},
{
"k": "show",
"text": "Snack 5, comic 10,<br>snack 5",
"sub": "Piggu wrote<br>every spend!",
"prop": "📒",
"dur": 4.6
},
{
"k": "guess",
"q": "5 + 10 + 5.<br>How much did<br>Piggu spend?",
"ans": {
"kind": "text",
"text": "5 + 10 + 5 = 20"
},
"answer": "20 coins! ⭐"
},
{
"k": "say",
"who": "piggu",
"text": "But then… snacks<br>cost me 10! 🍬",
"prop": "🍬",
"mp": "think",
"dur": 4.6
},
{
"k": "choice",
"setup": "Snacks: 5 + 5 = 10.<br>The diary shows it!",
"q": "Write it down,<br>or just remember?",
"answer": "Write it down! 📒",
"explain": "Now Piggu knows<br>where coins go.",
"hold": 5
},
{
"k": "win",
"who": "piggu",
"text": "My diary solved<br>the mystery! 📒",
"prop": "📒"
},
{
"k": "lesson",
"text": "Write down<br>what you spend! 📒",
"next": "The Team Jar! 🤝"
}
],
"safe": true
});
