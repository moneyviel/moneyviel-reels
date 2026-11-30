// Ep 19: Sweets to Share (generated from episodes_src2.py; maths checks listed in 'checks')
KIT({
"no": 19,
"title": "Sweets to Share",
"bg": "dusk",
"checks": [
[
"12/4",
3
],
[
"3*4",
12
]
],
"beats": [
{
"k": "hook",
"text": "Keep them all…<br>or share? 🍬",
"prop": "🍬",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "Grandma gave me<br>12 sweets! 🍬",
"prop": "🍬",
"mp": "wow"
},
{
"k": "say",
"who": "sikka",
"text": "Three friends are<br>coming to play! 🎈",
"ms": "wink"
},
{
"k": "say",
"who": "piggu",
"text": "Should I keep them<br>all for me? 🤔",
"mp": "think"
},
{
"k": "guess",
"q": "12 sweets for Piggu<br>and 3 friends.<br>How many each?",
"ans": {
"kind": "text",
"text": "3 + 3 + 3 + 3 = 12"
},
"answer": "3 sweets each! 🍬"
},
{
"k": "choice",
"setup": "But then… the friends<br>arrive with no sweets.",
"q": "Share or<br>keep?",
"answer": "Share! 💝",
"explain": "Everyone gets 3.<br>Everyone smiles!"
},
{
"k": "win",
"who": "piggu",
"text": "Sharing made<br>everyone happy! 💝",
"prop": "🍬"
},
{
"k": "lesson",
"text": "Sharing feels<br>good! 💝",
"next": "The Two Shops! 🏷️"
}
]
});
