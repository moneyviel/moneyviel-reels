// Ep 37: Christmas Star Gifts (generated from episodes_src5.py; maths checks listed in 'checks')
KIT({
"no": 37,
"title": "Christmas Star Gifts",
"bg": "dusk",
"checks": [
[
"6*2",
12
],
[
"12/4",
3
],
[
"3*2",
6
],
[
"6*5",
30
],
[
"30-6",
24
]
],
"beats": [
{
"k": "hook",
"text": "12 stars<br>by tonight? ⭐",
"prop": "🎄",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "Paper stars for<br>my 6 friends! ⭐",
"prop": "⭐",
"mp": "wow"
},
{
"k": "say",
"who": "sikka",
"text": "2 stars each<br>for every friend! ✨",
"ms": "wink"
},
{
"k": "guess",
"q": "6 friends,<br>2 stars each.<br>How many stars?",
"ans": {
"kind": "stacks",
"n": 6,
"step": 2,
"label": "Friend"
},
"answer": "12 stars! ⭐",
"ansSize": 104
},
{
"k": "say",
"who": "piggu",
"text": "But then… shop stars<br>cost 30 coins! 😮",
"prop": "🎁",
"mp": "think",
"dur": 4.8
},
{
"k": "choice",
"setup": "3 sheets of paper:<br>6 coins.",
"q": "Buy shop stars,<br>or make them?",
"answer": "Make them! ✂️",
"explain": "30 − 6 = 24<br>coins saved!",
"hold": 5
},
{
"k": "say",
"who": "sikka",
"text": "Made with love,<br>shared with joy! 💛",
"ms": "wow"
},
{
"k": "win",
"who": "piggu",
"text": "12 happy stars<br>for 6 friends! 🎄",
"prop": "⭐"
},
{
"k": "lesson",
"text": "Homemade gifts<br>are full of love! 🎁",
"next": "The Broken Sled! 🛷"
}
],
"safe": true
});
