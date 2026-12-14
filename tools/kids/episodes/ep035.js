// Ep 35: Piggu Adds It Up (generated from episodes_src4.py; maths checks listed in 'checks')
KIT({
"no": 35,
"title": "Piggu Adds It Up",
"bg": "dusk",
"checks": [
[
"12+8",
20
],
[
"20<=25",
true
],
[
"25-20",
5
],
[
"20+10",
30
],
[
"30>25",
true
]
],
"beats": [
{
"k": "hook",
"text": "Enough coins…<br>or not? ✅",
"prop": "✅",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I have 25 coins<br>for the shop! 😆",
"mp": "wow",
"dur": 4.8
},
{
"k": "show",
"text": "Book 12,<br>crayons 8",
"sub": "Add it up<br>before you pay!",
"prop": "📚",
"dur": 4.6
},
{
"k": "guess",
"q": "Book 12 + crayons 8.<br>Is 25 enough?",
"ans": {
"kind": "text",
"text": "12 + 8 = 20"
},
"answer": "Yes! 5 left! ✅"
},
{
"k": "say",
"who": "piggu",
"text": "But then… stickers<br>for 10 too! 😆",
"mp": "wow",
"dur": 4.6
},
{
"k": "choice",
"setup": "20 + 10 = 30.<br>Piggu has 25.",
"q": "Pay now, or<br>put one back?",
"answer": "Put one back! ✅",
"explain": "30 is more than 25.<br>Stickers can wait.",
"hold": 5.2
},
{
"k": "win",
"who": "piggu",
"text": "I added it up,<br>no surprise! ✅",
"prop": "📚"
},
{
"k": "lesson",
"text": "Add it up<br>before you pay! ✅",
"next": "The Strong Pencil! ✏️"
}
],
"safe": true
});
