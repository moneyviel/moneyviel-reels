// Ep 16: Piggu Plans a Party (generated from episodes_src2.py; maths checks listed in 'checks')
KIT({
"no": 16,
"title": "Piggu Plans a Party",
"bg": "sun",
"checks": [
[
"20+30",
50
],
[
"60-50",
10
],
[
"10<=10",
true
],
[
"30>10",
true
]
],
"beats": [
{
"k": "hook",
"text": "Party on<br>60 coins? 🎉",
"prop": "🎉",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "It's my birthday!<br>I want a BIG party! 🎈",
"prop": "🎈",
"mp": "wow"
},
{
"k": "say",
"who": "sikka",
"text": "Let's make a<br>party plan first! 📝",
"ms": "wink"
},
{
"k": "show",
"text": "Piggu has<br>60 coins 🎉",
"sub": "Balloons: 20<br>Snacks: 30",
"prop": "🎈"
},
{
"k": "guess",
"q": "60 coins.<br>Balloons 20 + snacks 30.<br>How many left?",
"ans": {
"kind": "text",
"text": "60 − 20 − 30 = 10"
},
"answer": "10 coins left! 🎉"
},
{
"k": "say",
"who": "piggu",
"text": "But then…<br>what about the CAKE?! 😮",
"prop": {
"svg": "<rect x=\"18\" y=\"48\" width=\"64\" height=\"34\" rx=\"6\" fill=\"#ffb3d1\" stroke=\"#e0408f\" stroke-width=\"3\"/><rect x=\"18\" y=\"44\" width=\"64\" height=\"12\" rx=\"6\" fill=\"#fff\"/><rect x=\"47\" y=\"26\" width=\"6\" height=\"18\" fill=\"#5bc0ff\"/><ellipse cx=\"50\" cy=\"22\" rx=\"5\" ry=\"7\" fill=\"#ffc533\"/>"
},
"mp": "wow"
},
{
"k": "choice",
"setup": "Big cake: 30 coins<br>Small cake: 10 coins",
"q": "Which one fits<br>the plan?",
"answer": "The small cake! 🍰",
"explain": "10 left = 10 for cake.<br>The plan works!"
},
{
"k": "win",
"who": "piggu",
"text": "Best party ever,<br>and on budget! 🎉",
"prop": {
"svg": "<rect x=\"18\" y=\"48\" width=\"64\" height=\"34\" rx=\"6\" fill=\"#ffb3d1\" stroke=\"#e0408f\" stroke-width=\"3\"/><rect x=\"18\" y=\"44\" width=\"64\" height=\"12\" rx=\"6\" fill=\"#fff\"/><rect x=\"47\" y=\"26\" width=\"6\" height=\"18\" fill=\"#5bc0ff\"/><ellipse cx=\"50\" cy=\"22\" rx=\"5\" ry=\"7\" fill=\"#ffc533\"/>"
}
},
{
"k": "lesson",
"text": "Plan first,<br>then party! 🎉",
"next": "The School Fair Stall! 🎪"
}
]
});
