// Ep 27: Sikka's Coin Puzzle (generated from episodes_src3.py; maths checks listed in 'checks')
KIT({
"no": 27,
"title": "Sikka's Coin Puzzle",
"bg": "sun",
"checks": [
[
"10+10+5",
25
],
[
"5*5",
25
],
[
"5+5+5+5+5",
25
]
],
"beats": [
{
"k": "hook",
"text": "How do you<br>make 25? 🧩",
"prop": "🚂",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "This toy train<br>costs 25 coins! 🚂",
"prop": "🚂",
"mp": "wow"
},
{
"k": "show",
"text": "Big coin = 10",
"sub": "Small coin = 5",
"prop": {
"svg": "<circle cx=\"50\" cy=\"50\" r=\"36\" fill=\"#e39b00\"/><circle cx=\"50\" cy=\"47\" r=\"36\" fill=\"#ffc533\"/><circle cx=\"50\" cy=\"47\" r=\"27\" fill=\"none\" stroke=\"#e39b00\" stroke-width=\"4\"/><path d=\"M50 30 L55 42 L68 43 L58 51 L61 64 L50 57 L39 64 L42 51 L32 43 L45 42 Z\" fill=\"#fff3c4\"/>"
}
},
{
"k": "say",
"who": "sikka",
"text": "Let's make 25<br>two ways! 🧩",
"ms": "wink"
},
{
"k": "guess",
"q": "2 big coins and<br>1 small coin.<br>How much?",
"ans": {
"kind": "text",
"text": "10 + 10 + 5 = 25"
},
"answer": "25! The train! 🚂"
},
{
"k": "say",
"who": "piggu",
"text": "But then… I have<br>NO big coins! 😮",
"mp": "think",
"dur": 4.6
},
{
"k": "choice",
"setup": "Piggu has only<br>small coins (5 each).",
"q": "How many<br>make 25?",
"answer": "5 small coins! ⭐",
"explain": "5 + 5 + 5 + 5 + 5 = 25.<br>Same amount!",
"hold": 5.2
},
{
"k": "win",
"who": "sikka",
"text": "Different coins,<br>same 25! 🚂",
"prop": "🚂"
},
{
"k": "lesson",
"text": "Different coins,<br>same amount! ⭐",
"next": "The Wait-and-See List! 📝"
}
],
"safe": true
});
