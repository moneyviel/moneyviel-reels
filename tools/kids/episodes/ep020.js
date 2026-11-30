// Ep 20: The Two Shops (generated from episodes_src2.py; maths checks listed in 'checks')
KIT({
"no": 20,
"title": "The Two Shops",
"bg": "mint",
"checks": [
[
"3*6",
18
],
[
"18-15",
3
]
],
"beats": [
{
"k": "hook",
"text": "Which shop<br>is cheaper? 🏷️",
"prop": {
"svg": "<g transform=\"rotate(-35 50 50)\"><rect x=\"20\" y=\"42\" width=\"54\" height=\"16\" fill=\"#ffc533\" stroke=\"#c99a2e\" stroke-width=\"2\"/><path d=\"M74 42 L90 50 L74 58 Z\" fill=\"#f6d7a7\"/><path d=\"M85 47.5 L90 50 L85 52.5Z\" fill=\"#3b1f8f\"/><rect x=\"12\" y=\"42\" width=\"8\" height=\"16\" fill=\"#ff5c8a\"/></g>"
},
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I need 3 pencils<br>for school! ✏️",
"prop": {
"svg": "<g transform=\"rotate(-35 50 50)\"><rect x=\"20\" y=\"42\" width=\"54\" height=\"16\" fill=\"#ffc533\" stroke=\"#c99a2e\" stroke-width=\"2\"/><path d=\"M74 42 L90 50 L74 58 Z\" fill=\"#f6d7a7\"/><path d=\"M85 47.5 L90 50 L85 52.5Z\" fill=\"#3b1f8f\"/><rect x=\"12\" y=\"42\" width=\"8\" height=\"16\" fill=\"#ff5c8a\"/></g>"
},
"mp": "wow"
},
{
"k": "show",
"text": "Shop A: pack of 3<br>for 15 coins",
"sub": "Shop B: 1 pencil<br>for 6 coins",
"prop": {
"svg": "<g transform=\"rotate(-35 50 50)\"><rect x=\"20\" y=\"42\" width=\"54\" height=\"16\" fill=\"#ffc533\" stroke=\"#c99a2e\" stroke-width=\"2\"/><path d=\"M74 42 L90 50 L74 58 Z\" fill=\"#f6d7a7\"/><path d=\"M85 47.5 L90 50 L85 52.5Z\" fill=\"#3b1f8f\"/><rect x=\"12\" y=\"42\" width=\"8\" height=\"16\" fill=\"#ff5c8a\"/></g>"
}
},
{
"k": "say",
"who": "sikka",
"text": "Let's compare<br>before we buy! 🔍",
"ms": "think"
},
{
"k": "guess",
"q": "3 pencils at Shop B,<br>6 coins each.<br>How many coins?",
"ans": {
"kind": "stacks",
"n": 3,
"step": 6,
"label": "Pencil"
},
"answer": "18 coins! 😮"
},
{
"k": "choice",
"setup": "Shop A: 15 coins<br>Shop B: 18 coins",
"q": "Which is cheaper<br>for 3 pencils?",
"answer": "Shop A! 🏷️",
"explain": "18 − 15 = 3.<br>Piggu saves 3 coins!"
},
{
"k": "say",
"who": "sikka",
"text": "A pack is only a deal<br>if you NEED them all! 🙂",
"ms": "wink"
},
{
"k": "win",
"who": "piggu",
"text": "I compared and<br>saved 3 coins! 🔍",
"prop": {
"svg": "<g transform=\"rotate(-35 50 50)\"><rect x=\"20\" y=\"42\" width=\"54\" height=\"16\" fill=\"#ffc533\" stroke=\"#c99a2e\" stroke-width=\"2\"/><path d=\"M74 42 L90 50 L74 58 Z\" fill=\"#f6d7a7\"/><path d=\"M85 47.5 L90 50 L85 52.5Z\" fill=\"#3b1f8f\"/><rect x=\"12\" y=\"42\" width=\"8\" height=\"16\" fill=\"#ff5c8a\"/></g>"
}
},
{
"k": "lesson",
"text": "Compare before<br>you buy! 🔍",
"next": "Piggu's Goal Chart! ⭐"
}
]
});
