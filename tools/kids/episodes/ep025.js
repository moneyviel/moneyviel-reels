// Ep 25: The Winter Jars (generated from episodes_src3.py; maths checks listed in 'checks')
KIT({
"no": 25,
"title": "The Winter Jars",
"bg": "sky",
"checks": [
[
"45/3",
15
],
[
"15*3",
45
],
[
"15+15+15",
45
]
],
"beats": [
{
"k": "hook",
"text": "Three jars<br>in the snow? ❄️",
"prop": "❄️",
"cover": true
},
{
"k": "say",
"who": "sikka",
"text": "Our snow-day jobs<br>earned 45 coins! ❄️",
"prop": "❄️",
"ms": "wow"
},
{
"k": "say",
"who": "piggu",
"text": "Can I spend it ALL<br>on cocoa? ☕",
"prop": "☕",
"mp": "wow",
"dur": 4.6
},
{
"k": "say",
"who": "sikka",
"text": "Let's use 3 jars:<br>save, spend, share! 🫙",
"ms": "wink",
"dur": 5
},
{
"k": "guess",
"q": "45 coins in<br>3 equal jars.<br>How many in each?",
"ans": {
"kind": "stacks",
"n": 3,
"step": 15,
"label": "Jar"
},
"answer": "15 in each jar! ⭐",
"ansSize": 104
},
{
"k": "say",
"who": "piggu",
"text": "But then… why a<br>SHARE jar? 🤔",
"mp": "think",
"dur": 4.6
},
{
"k": "choice",
"setup": "Share jar: 15 coins.<br>The winter giving box<br>needs warm socks. 🧦",
"q": "Cocoa for Piggu,<br>or socks to give?",
"answer": "Socks to give! 🧦",
"explain": "Cocoa comes from<br>the spend jar! ☕",
"hold": 4.5
},
{
"k": "win",
"who": "piggu",
"text": "Socks for others,<br>cocoa for me! ☕",
"prop": "🧦"
},
{
"k": "lesson",
"text": "Save, spend<br>and share! ❄️",
"next": "Two Wishes, 20 Coins! 🤔"
}
],
"safe": true
});
