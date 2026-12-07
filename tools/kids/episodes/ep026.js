// Ep 26: Two Wishes, 20 Coins (generated from episodes_src3.py; maths checks listed in 'checks')
KIT({
"no": 26,
"title": "Two Wishes, 20 Coins",
"bg": "dusk",
"checks": [
[
"20+20",
40
],
[
"40>20",
true
],
[
"20-20",
0
]
],
"beats": [
{
"k": "hook",
"text": "Two wishes,<br>one choice? 🤔",
"prop": "🪀",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "20 coins! I want<br>it ALL! 😆",
"mp": "wow"
},
{
"k": "show",
"text": "Yo-yo: 20 coins",
"sub": "Puzzle: 20 coins",
"prop": "🧩"
},
{
"k": "guess",
"q": "Yo-yo 20.<br>Puzzle 20.<br>How much for both?",
"ans": {
"kind": "text",
"text": "20 + 20 = 40"
},
"answer": "40 coins! 😮"
},
{
"k": "say",
"who": "sikka",
"text": "But then… you only<br>have 20 coins! 🤔",
"ms": "think",
"dur": 4.6
},
{
"k": "say",
"who": "sikka",
"text": "Pick the one you'll<br>use the most! 💡",
"ms": "wink",
"dur": 4.6
},
{
"k": "choice",
"setup": "Piggu already has<br>a yo-yo at home! 🪀",
"q": "Yo-yo or<br>puzzle?",
"answer": "The puzzle! 🧩",
"explain": "New to play with,<br>not two yo-yos!",
"hold": 4.8
},
{
"k": "win",
"who": "piggu",
"text": "I chose what<br>I love most! 🧩",
"prop": "🧩"
},
{
"k": "lesson",
"text": "Can't have it all?<br>Pick what matters! 💡",
"next": "Sikka's Coin Puzzle! 🧩"
}
],
"safe": true
});
