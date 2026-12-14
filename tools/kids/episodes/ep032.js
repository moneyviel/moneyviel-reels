// Ep 32: The Warm Scarf (generated from episodes_src4.py; maths checks listed in 'checks')
KIT({
"no": 32,
"title": "The Warm Scarf",
"bg": "mint",
"checks": [
[
"20+25",
45
],
[
"45>30",
true
],
[
"30-20",
10
]
],
"beats": [
{
"k": "hook",
"text": "Scarf or<br>robot? 🧣",
"prop": "🧣",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "Brrr! My neck<br>is so cold! 🥶",
"mp": "think"
},
{
"k": "show",
"text": "Warm scarf: 20",
"sub": "Toy robot: 25",
"prop": "🤖"
},
{
"k": "guess",
"q": "Scarf 20 + robot 25.<br>How much<br>for both?",
"ans": {
"kind": "text",
"text": "20 + 25 = 45"
},
"answer": "45 coins! 😮"
},
{
"k": "say",
"who": "sikka",
"text": "But then… you only<br>have 30 coins! 🤔",
"ms": "think",
"dur": 4.6
},
{
"k": "choice",
"setup": "Cold neck today.<br>The robot is fun.",
"q": "Need or want<br>first?",
"answer": "The scarf first! 🧣",
"explain": "30 − 20 = 10 left.<br>Nice and warm!",
"hold": 5
},
{
"k": "say",
"who": "sikka",
"text": "Save the 10<br>for the robot? 💡",
"ms": "wink"
},
{
"k": "win",
"who": "piggu",
"text": "Warm and cozy,<br>10 coins saved! 🧣",
"prop": "🧣"
},
{
"k": "lesson",
"text": "Needs first,<br>then wants! 🧣",
"next": "Piggu's Coin Diary! 📒"
}
],
"safe": true
});
