// Ep 40: Snowflake Cards (generated from episodes_src5.py; maths checks listed in 'checks')
KIT({
"no": 40,
"title": "Snowflake Cards",
"bg": "mint",
"checks": [
[
"6*5",
30
],
[
"30-5",
25
]
],
"beats": [
{
"k": "hook",
"text": "Can paper<br>earn coins? ❄️",
"prop": "❄️",
"cover": true
},
{
"k": "say",
"who": "sikka",
"text": "Let's make cards<br>for the fair! ❄️",
"ms": "wow"
},
{
"k": "show",
"text": "6 cards,<br>5 coins each",
"sub": "Paper cost: 5",
"prop": "✂️",
"dur": 4.6
},
{
"k": "guess",
"q": "6 cards,<br>5 coins each.<br>How many coins?",
"ans": {
"kind": "stacks",
"n": 6,
"step": 5,
"label": "Card"
},
"answer": "30 coins! ⭐",
"ansSize": 104
},
{
"k": "say",
"who": "piggu",
"text": "Paper cost 5, so<br>we'd earn 25! 😆",
"mp": "wow",
"dur": 4.8
},
{
"k": "choice",
"setup": "2 cards got<br>smudged ink. 😮",
"q": "Sell them anyway,<br>or make them again?",
"answer": "Redo them! ✂️",
"explain": "Spare paper, so<br>still 25 earned!",
"hold": 5.5
},
{
"k": "win",
"who": "piggu",
"text": "Happy buyers,<br>happy us! 🎉",
"prop": "❄️"
},
{
"k": "lesson",
"text": "Make it well,<br>earn it well! ❄️",
"next": "The Dripping Tap! 💧"
}
],
"safe": true
});
