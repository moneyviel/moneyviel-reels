// Ep 41: The Dripping Tap (generated from episodes_src5.py; maths checks listed in 'checks')
KIT({
"no": 41,
"title": "The Dripping Tap",
"bg": "sky",
"checks": [
[
"2*7",
14
]
],
"beats": [
{
"k": "hook",
"text": "Drip, drip…<br>what a waste! 💧",
"prop": "💧",
"cover": true
},
{
"k": "say",
"who": "sikka",
"text": "The tap drips<br>all day long! 💧",
"prop": "💧",
"ms": "think"
},
{
"k": "show",
"text": "2 buckets wasted<br>every day",
"sub": "Drip, drip, drip!",
"prop": "🪣",
"dur": 4.8
},
{
"k": "guess",
"q": "2 buckets a day<br>for 7 days.<br>How many buckets?",
"ans": {
"kind": "stacks",
"n": 7,
"step": 2,
"label": "Day"
},
"answer": "14 buckets! 😮",
"ansSize": 104
},
{
"k": "say",
"who": "piggu",
"text": "But then… I leave<br>it on to brush! 🪥",
"prop": "🪥",
"mp": "think",
"dur": 5.0
},
{
"k": "choice",
"setup": "Water costs coins<br>for the family.",
"q": "Leave it running,<br>or turn it off?",
"answer": "Turn it off! 💧",
"explain": "And tell a grown-up<br>about the drip!",
"hold": 5
},
{
"k": "win",
"who": "piggu",
"text": "Tap fixed! Water<br>and coins saved! 🎉",
"prop": "💧"
},
{
"k": "lesson",
"text": "Don't waste<br>what we use! 💧",
"next": "Piggu's Year in Coins! ⭐"
}
],
"safe": true
});
