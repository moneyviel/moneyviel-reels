// Ep 31: Helping Hands (generated from episodes_src4.py; maths checks listed in 'checks')
KIT({
"no": 31,
"title": "Helping Hands",
"bg": "sky",
"checks": [
[
"3*5",
15
],
[
"15*2",
30
],
[
"15+15",
30
]
],
"beats": [
{
"k": "hook",
"text": "Can helping<br>earn coins? ⛄",
"prop": "⛄",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I want to earn<br>some coins! 💪",
"mp": "wow"
},
{
"k": "show",
"text": "Home jobs:<br>5 coins each",
"sub": "Sweep, fold,<br>water the plants",
"prop": "🌱",
"dur": 4.6
},
{
"k": "guess",
"q": "3 jobs a day.<br>5 coins each.<br>How many a day?",
"ans": {
"kind": "stacks",
"n": 3,
"step": 5,
"label": "Job"
},
"answer": "15 coins a day! ⭐",
"ansSize": 104
},
{
"k": "say",
"who": "piggu",
"text": "But then… oops!<br>Water spilled! 😮",
"prop": "🌱",
"mp": "think",
"dur": 5
},
{
"k": "choice",
"setup": "The plants still<br>need water.",
"q": "Rush to the next job,<br>or do it well?",
"answer": "Do it well! 💪",
"explain": "Wipe up, then water<br>slowly and carefully.",
"hold": 5
},
{
"k": "say",
"who": "sikka",
"text": "2 days of good jobs:<br>15 + 15 = 30! ⭐",
"ms": "wow",
"dur": 5.5
},
{
"k": "win",
"who": "piggu",
"text": "I helped well and<br>earned 30 coins! 💪",
"prop": "⛄"
},
{
"k": "lesson",
"text": "Help well,<br>earn well! 💪",
"next": "The Warm Scarf! 🧣"
}
],
"safe": true
});
