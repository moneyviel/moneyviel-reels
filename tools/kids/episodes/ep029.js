// Ep 29: The Hole in the Pocket (generated from episodes_src3.py; maths checks listed in 'checks')
KIT({
"no": 29,
"title": "The Hole in the Pocket",
"bg": "sky",
"checks": [
[
"5*3",
15
],
[
"40-5-5-5",
25
],
[
"40-15",
25
]
],
"beats": [
{
"k": "hook",
"text": "Where are the<br>coins going? 😮",
"prop": "👖",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "My 40 coins live<br>in my pocket! 👖",
"prop": "👖",
"mp": "wow",
"dur": 4.6
},
{
"k": "show",
"text": "Every day,<br>5 coins go missing!",
"sub": "Day 1, day 2,<br>day 3…",
"prop": "👖",
"dur": 5
},
{
"k": "guess",
"q": "40 coins. 5 lost<br>a day for 3 days.<br>How many left?",
"ans": {
"kind": "text",
"text": "40 − 5 − 5 − 5 = 25"
},
"answer": "25 coins left! 😮"
},
{
"k": "say",
"who": "piggu",
"text": "But then… where<br>do they go? 😟",
"mp": "think"
},
{
"k": "say",
"who": "sikka",
"text": "Look! A HOLE<br>in your pocket! 🔍",
"prop": "👖",
"ms": "wow"
},
{
"k": "choice",
"setup": "Where should Piggu<br>keep the coins?",
"q": "In a pocket, or<br>safe at home?",
"answer": "Safe at home! 🏠",
"explain": "A jar at home,<br>with a grown-up!",
"hold": 4.8
},
{
"k": "win",
"who": "piggu",
"text": "My coins are<br>safe now! 🏠",
"prop": "🏠"
},
{
"k": "lesson",
"text": "Keep your coins<br>in a safe place! 🏠",
"next": "The Gift Budget! 🎁"
}
],
"safe": true
});
