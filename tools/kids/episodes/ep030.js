// Ep 30: The Gift Budget (generated from episodes_src4.py; maths checks listed in 'checks')
KIT({
"no": 30,
"title": "The Gift Budget",
"bg": "dusk",
"checks": [
[
"40/4",
10
],
[
"10*4",
40
],
[
"40-15",
25
],
[
"25<30",
true
],
[
"15-10",
5
]
],
"beats": [
{
"k": "hook",
"text": "4 gifts,<br>40 coins? 🎁",
"prop": "🎁",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "Gifts for my<br>4 best friends! 🎁",
"prop": "🎁",
"mp": "wow"
},
{
"k": "say",
"who": "sikka",
"text": "Let's make a<br>gift budget! 📝",
"ms": "wink"
},
{
"k": "guess",
"q": "40 coins for<br>4 gifts, the same each.<br>How many per gift?",
"ans": {
"kind": "stacks",
"n": 4,
"step": 10,
"label": "Gift"
},
"answer": "10 coins each! ⭐",
"ansSize": 104
},
{
"k": "say",
"who": "piggu",
"text": "But then… this toy<br>costs 15! 😮",
"prop": "🧸",
"mp": "think",
"dur": 4.6
},
{
"k": "choice",
"setup": "15 for one gift?<br>Then only 25 left<br>for 3 more gifts.",
"q": "Spend 15, or<br>keep it at 10?",
"answer": "Keep it at 10! 🎁",
"explain": "3 gifts of 10<br>need 30!",
"hold": 5
},
{
"k": "say",
"who": "sikka",
"text": "Add a card you<br>draw yourself! 💛",
"ms": "wink"
},
{
"k": "win",
"who": "piggu",
"text": "4 happy friends,<br>right on budget! 🎉",
"prop": "🎁"
},
{
"k": "lesson",
"text": "Plan your gift<br>budget first! 🎁",
"next": "Helping Hands! ⛄"
}
],
"safe": true
});
