// Ep 28: The Wait-and-See List (generated from episodes_src3.py; maths checks listed in 'checks')
KIT({
"no": 28,
"title": "The Wait-and-See List",
"bg": "mint",
"checks": [
[
"15+25+10",
50
],
[
"50>30",
true
],
[
"30>=25",
true
],
[
"30-25",
5
]
],
"beats": [
{
"k": "hook",
"text": "Want it ALL…<br>right now? 📝",
"prop": "📝",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I want a car, a kite<br>AND stickers! 😆",
"mp": "wow",
"dur": 5
},
{
"k": "show",
"text": "Car 15, kite 25,<br>stickers 10",
"sub": "Piggu has<br>30 coins",
"prop": "🪁",
"dur": 5
},
{
"k": "guess",
"q": "Car 15 + kite 25<br>+ stickers 10.<br>How much for all?",
"ans": {
"kind": "text",
"text": "15 + 25 + 10 = 50"
},
"answer": "50 coins! 😮"
},
{
"k": "say",
"who": "sikka",
"text": "Over 30! Let's write<br>a list and wait. 📝",
"ms": "think",
"dur": 5.5
},
{
"k": "say",
"who": "piggu",
"text": "But then… a whole<br>week of waiting? 😮",
"mp": "think",
"dur": 4.6
},
{
"k": "choice",
"setup": "One week later, Piggu<br>still wants only the kite.",
"q": "Can Piggu buy it<br>with 30 coins?",
"answer": "Yes! 5 coins left! 🪁",
"explain": "30 − 25 = 5.<br>Waiting helped!",
"good": true
},
{
"k": "win",
"who": "piggu",
"text": "I waited and<br>got my kite! 🪁",
"prop": "🪁"
},
{
"k": "lesson",
"text": "Write it down,<br>wait, then choose! 📝",
"next": "The Hole in the Pocket! 👖"
}
],
"safe": true
});
