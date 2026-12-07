// Ep 24: Piggu Checks the Change (generated from episodes_src3.py; maths checks listed in 'checks')
KIT({
"no": 24,
"title": "Piggu Checks the Change",
"bg": "mint",
"checks": [
[
"20-15",
5
],
[
"10-5",
5
],
[
"15+5",
20
]
],
"beats": [
{
"k": "hook",
"text": "Is the change<br>right? 🔍",
"prop": {
"svg": "<circle cx=\"50\" cy=\"50\" r=\"36\" fill=\"#e39b00\"/><circle cx=\"50\" cy=\"47\" r=\"36\" fill=\"#ffc533\"/><circle cx=\"50\" cy=\"47\" r=\"27\" fill=\"none\" stroke=\"#e39b00\" stroke-width=\"4\"/><path d=\"M50 30 L55 42 L68 43 L58 51 L61 64 L50 57 L39 64 L42 51 L32 43 L45 42 Z\" fill=\"#fff3c4\"/>"
},
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I need a notebook<br>for school! 📒",
"prop": {
"svg": "<rect x=\"24\" y=\"12\" width=\"54\" height=\"76\" rx=\"6\" fill=\"#5bc0ff\" stroke=\"#2f80ed\" stroke-width=\"3\"/><rect x=\"24\" y=\"12\" width=\"12\" height=\"76\" rx=\"4\" fill=\"#2f80ed\"/><path d=\"M44 32 H70 M44 44 H70 M44 56 H64\" stroke=\"#fff\" stroke-width=\"4\" stroke-linecap=\"round\"/>"
},
"mp": "wow"
},
{
"k": "show",
"text": "Notebook:<br>15 coins",
"sub": "Piggu pays<br>with 20 coins",
"prop": {
"svg": "<rect x=\"24\" y=\"12\" width=\"54\" height=\"76\" rx=\"6\" fill=\"#5bc0ff\" stroke=\"#2f80ed\" stroke-width=\"3\"/><rect x=\"24\" y=\"12\" width=\"12\" height=\"76\" rx=\"4\" fill=\"#2f80ed\"/><path d=\"M44 32 H70 M44 44 H70 M44 56 H64\" stroke=\"#fff\" stroke-width=\"4\" stroke-linecap=\"round\"/>"
},
"dur": 4.2
},
{
"k": "guess",
"q": "Piggu pays 20.<br>The notebook is 15.<br>How much change?",
"ans": {
"kind": "text",
"text": "20 − 15 = 5"
},
"answer": "5 coins change! ⭐"
},
{
"k": "say",
"who": "sikka",
"text": "Always count<br>your change! 🔍",
"ms": "think"
},
{
"k": "say",
"who": "piggu",
"text": "But then… the shop<br>gave me 10! 😮",
"prop": {
"svg": "<circle cx=\"50\" cy=\"50\" r=\"36\" fill=\"#e39b00\"/><circle cx=\"50\" cy=\"47\" r=\"36\" fill=\"#ffc533\"/><circle cx=\"50\" cy=\"47\" r=\"27\" fill=\"none\" stroke=\"#e39b00\" stroke-width=\"4\"/><path d=\"M50 30 L55 42 L68 43 L58 51 L61 64 L50 57 L39 64 L42 51 L32 43 L45 42 Z\" fill=\"#fff3c4\"/>"
},
"mp": "wow",
"dur": 4.6
},
{
"k": "choice",
"setup": "Piggu got 10 coins.<br>The right change is 5.",
"q": "Keep the extra<br>or give it back?",
"answer": "Give it back! 💛",
"explain": "10 − 5 = 5 extra.<br>Honest is best!",
"hold": 4.8
},
{
"k": "win",
"who": "piggu",
"text": "I counted, and<br>I was honest! 💛",
"prop": {
"svg": "<rect x=\"24\" y=\"12\" width=\"54\" height=\"76\" rx=\"6\" fill=\"#5bc0ff\" stroke=\"#2f80ed\" stroke-width=\"3\"/><rect x=\"24\" y=\"12\" width=\"12\" height=\"76\" rx=\"4\" fill=\"#2f80ed\"/><path d=\"M44 32 H70 M44 44 H70 M44 56 H64\" stroke=\"#fff\" stroke-width=\"4\" stroke-linecap=\"round\"/>"
}
},
{
"k": "lesson",
"text": "Count your change,<br>be honest! 💛",
"next": "The Winter Jars! ❄️"
}
],
"safe": true
});
