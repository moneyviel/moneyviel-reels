// Ep 18: The Picnic Basket (generated from episodes_src2.py; maths checks listed in 'checks')
KIT({
"no": 18,
"title": "The Picnic Basket",
"bg": "sky",
"checks": [
[
"10+5+10",
25
],
[
"30-25",
5
],
[
"20>5",
true
]
],
"beats": [
{
"k": "hook",
"text": "What goes in<br>the basket? 🧺",
"prop": {
"svg": "<path d=\"M14 44 H86 L76 86 H24 Z\" fill=\"#f2b06b\" stroke=\"#b86b2a\" stroke-width=\"3\"/><path d=\"M30 44 Q50 6 70 44\" fill=\"none\" stroke=\"#b86b2a\" stroke-width=\"5\"/><path d=\"M22 58 H78 M26 72 H74\" stroke=\"#b86b2a\" stroke-width=\"2.5\"/>"
},
"cover": true,
"dur": 3.5
},
{
"k": "say",
"who": "sikka",
"text": "Picnic day!<br>We have 30 coins. 🧺",
"prop": {
"svg": "<path d=\"M14 44 H86 L76 86 H24 Z\" fill=\"#f2b06b\" stroke=\"#b86b2a\" stroke-width=\"3\"/><path d=\"M30 44 Q50 6 70 44\" fill=\"none\" stroke=\"#b86b2a\" stroke-width=\"5\"/><path d=\"M22 58 H78 M26 72 H74\" stroke=\"#b86b2a\" stroke-width=\"2.5\"/>"
},
"ms": "wow"
},
{
"k": "say",
"who": "piggu",
"text": "I want a kite<br>AND sweets! 😆",
"mp": "wow",
"dur": 4
},
{
"k": "sort",
"q": "Picnic: need or want?",
"items": [
[
"🍞",
"Bread",
"NEED"
],
[
"🪁",
"Kite",
"WANT"
],
[
"💧",
"Water",
"NEED"
],
[
"🍬",
"Sweets",
"WANT"
]
],
"think": 5
},
{
"k": "guess",
"q": "Bread 10, water 5,<br>fruit 10. From 30 coins,<br>how many left?",
"ans": {
"kind": "text",
"text": "10 + 5 + 10 = 25<br>30 − 25 = 5"
},
"answer": "5 coins left! 🍎"
},
{
"k": "choice",
"setup": "But then… a kite<br>for 20 coins! 🪁",
"q": "Can Piggu<br>buy it today?",
"answer": "No, not today! 🙂",
"explain": "Only 5 coins left.<br>Save up for it!",
"good": false
},
{
"k": "win",
"who": "sikka",
"text": "Needs in the basket,<br>kite on the list! 🧺",
"prop": {
"svg": "<path d=\"M14 44 H86 L76 86 H24 Z\" fill=\"#f2b06b\" stroke=\"#b86b2a\" stroke-width=\"3\"/><path d=\"M30 44 Q50 6 70 44\" fill=\"none\" stroke=\"#b86b2a\" stroke-width=\"5\"/><path d=\"M22 58 H78 M26 72 H74\" stroke=\"#b86b2a\" stroke-width=\"2.5\"/>"
}
},
{
"k": "lesson",
"text": "Needs first,<br>wants later! 🧺",
"next": "Sweets to Share! 🍬"
}
]
});
