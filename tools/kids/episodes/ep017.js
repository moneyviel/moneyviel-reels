// Ep 17: The School Fair Stall (generated from episodes_src2.py; maths checks listed in 'checks')
KIT({
"no": 17,
"title": "The School Fair Stall",
"bg": "mint",
"checks": [
[
"8*5",
40
],
[
"40-10",
30
]
],
"beats": [
{
"k": "hook",
"text": "Can Piggu<br>sell them all? 🎪",
"prop": {
"svg": "<path d=\"M34 10 H66 V88 L50 74 L34 88 Z\" fill=\"#5bc0ff\" stroke=\"#2f80ed\" stroke-width=\"3\"/><circle cx=\"50\" cy=\"36\" r=\"9\" fill=\"#ffc533\"/>"
},
"cover": true
},
{
"k": "say",
"who": "sikka",
"text": "The school fair<br>is tomorrow! 🎪",
"ms": "wow"
},
{
"k": "say",
"who": "piggu",
"text": "I'll make bookmarks<br>and sell them! 🔖",
"prop": {
"svg": "<path d=\"M34 10 H66 V88 L50 74 L34 88 Z\" fill=\"#5bc0ff\" stroke=\"#2f80ed\" stroke-width=\"3\"/><circle cx=\"50\" cy=\"36\" r=\"9\" fill=\"#ffc533\"/>"
},
"mp": "wow"
},
{
"k": "show",
"text": "Each bookmark<br>sells for 5 coins",
"sub": "Piggu makes 8<br>with paper and crayons",
"prop": {
"svg": "<path d=\"M34 10 H66 V88 L50 74 L34 88 Z\" fill=\"#5bc0ff\" stroke=\"#2f80ed\" stroke-width=\"3\"/><circle cx=\"50\" cy=\"36\" r=\"9\" fill=\"#ffc533\"/>"
}
},
{
"k": "guess",
"q": "Piggu sells 8 bookmarks.<br>5 coins each.<br>How many coins?",
"ans": {
"kind": "stacks",
"n": 8,
"step": 5,
"label": "Mark"
},
"answer": "40 coins! 🎉"
},
{
"k": "say",
"who": "sikka",
"text": "But wait… the paper<br>cost 10 coins! 🤔",
"ms": "think"
},
{
"k": "choice",
"setup": "Piggu got 40 coins.<br>Paper cost 10 coins.",
"q": "What did Piggu<br>really earn?",
"answer": "30 coins! 💪",
"explain": "40 − 10 = 30.<br>Count what you spend too!"
},
{
"k": "win",
"who": "piggu",
"text": "I made things<br>and earned coins! 🔖",
"prop": {
"svg": "<path d=\"M34 10 H66 V88 L50 74 L34 88 Z\" fill=\"#5bc0ff\" stroke=\"#2f80ed\" stroke-width=\"3\"/><circle cx=\"50\" cy=\"36\" r=\"9\" fill=\"#ffc533\"/>"
}
},
{
"k": "lesson",
"text": "Make, sell,<br>then count! 💪",
"next": "The Picnic Basket! 🧺"
}
]
});
