// Ep 42: Piggu's Year in Coins (generated from episodes_src5.py; maths checks listed in 'checks')
KIT({
"no": 42,
"title": "Piggu's Year in Coins",
"bg": "sun",
"checks": [
[
"4*25",
100
],
[
"100-40",
60
],
[
"20+20",
40
]
],
"beats": [
{
"k": "hook",
"text": "How much did<br>I save this year? ⭐",
"prop": "🪙",
"cover": true,
"dur": 4.5
},
{
"k": "say",
"who": "piggu",
"text": "Let's count my<br>jar for the year! 🫙",
"mp": "wow",
"dur": 4.8
},
{
"k": "guess",
"q": "4 stacks,<br>25 coins each.<br>How many coins?",
"ans": {
"kind": "stacks",
"n": 4,
"step": 25,
"label": "Stack"
},
"answer": "100 coins! 🎉",
"ansSize": 104
},
{
"k": "say",
"who": "piggu",
"text": "But then… a party<br>for all 100? 😆",
"prop": "🎉",
"mp": "wow",
"dur": 4.6
},
{
"k": "choice",
"setup": "Party: 40 coins.<br>100 − 40 = 60.",
"q": "Spend it all,<br>or keep some?",
"answer": "Keep 60 saved! 🫙",
"explain": "Fun now, and<br>coins for later!",
"hold": 5
},
{
"k": "say",
"who": "sikka",
"text": "40 for the party:<br>20 for food, 20 for games! 🎈",
"ms": "wink",
"dur": 5.8
},
{
"k": "win",
"who": "piggu",
"text": "What a year!<br>Thank you, Sikka! ⭐",
"prop": "🪙"
},
{
"k": "lesson",
"text": "Look back,<br>plan ahead! ⭐",
"next": "Piggu's New Year Goal! 🎯"
}
],
"safe": true
});
