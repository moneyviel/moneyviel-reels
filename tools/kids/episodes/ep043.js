// Ep 43: Piggu's New Year Goal (generated from episodes_src5.py; maths checks listed in 'checks')
KIT({
"no": 43,
"title": "Piggu's New Year Goal",
"bg": "dusk",
"checks": [
[
"120-60",
60
],
[
"60/10",
6
],
[
"60/5",
12
],
[
"60+10*6",
120
]
],
"beats": [
{
"k": "hook",
"text": "A goal for<br>the New Year? 🎯",
"prop": "🎯",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "A big art box:<br>120 coins! 🎨",
"prop": "🎨",
"mp": "wow",
"dur": 5.0
},
{
"k": "say",
"who": "sikka",
"text": "You saved 60.<br>60 more to go! 📝",
"ms": "wink",
"dur": 5.0
},
{
"k": "guess",
"q": "60 more to go.<br>Save 10 a week.<br>How many weeks?",
"ans": {
"kind": "stacks",
"n": 6,
"step": 10,
"label": "Week"
},
"answer": "6 weeks! ⭐",
"ansSize": 104
},
{
"k": "say",
"who": "piggu",
"text": "But then… only 5<br>a week? Hmm. 🤔",
"mp": "think",
"dur": 4.6
},
{
"k": "choice",
"setup": "5 a week means<br>12 weeks.",
"q": "Give up, or keep<br>going slowly?",
"answer": "Keep going! 💪",
"explain": "Slow is still<br>getting there!",
"hold": 5
},
{
"k": "say",
"who": "sikka",
"text": "Draw your goal<br>on the jar! 🎨",
"ms": "wow"
},
{
"k": "win",
"who": "piggu",
"text": "My New Year goal<br>is ready! 🎯",
"prop": "🎨"
},
{
"k": "lesson",
"text": "Make a goal,<br>make a plan! 🎯",
"next": "Goodbye for now! 👋"
}
],
"safe": true
});
