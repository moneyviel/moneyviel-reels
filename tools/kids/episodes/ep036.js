// Ep 36: The Strong Pencil (generated from episodes_src4.py; maths checks listed in 'checks')
KIT({
"no": 36,
"title": "The Strong Pencil",
"bg": "mint",
"checks": [
[
"3*5",
15
],
[
"15-10",
5
],
[
"10<15",
true
]
],
"beats": [
{
"k": "hook",
"text": "Cheap… or<br>strong? ✏️",
"prop": "✏️",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "Oh no! My cheap<br>pencil broke! 😮",
"prop": "✏️",
"mp": "think"
},
{
"k": "show",
"text": "Cheap pencil: 5",
"sub": "It breaks<br>every week!",
"prop": "✏️",
"dur": 4.6
},
{
"k": "guess",
"q": "3 cheap pencils,<br>5 coins each.<br>How much?",
"ans": {
"kind": "stacks",
"n": 3,
"step": 5,
"label": "Pencil"
},
"answer": "15 coins! 😮",
"ansSize": 104
},
{
"k": "say",
"who": "sikka",
"text": "But then… a strong<br>pencil costs 10! 💡",
"prop": "✏️",
"ms": "wink",
"dur": 4.6
},
{
"k": "choice",
"setup": "1 strong pencil: 10.<br>It lasts all 3 weeks.",
"q": "Strong pencil,<br>or cheap again?",
"answer": "The strong one! ✏️",
"explain": "15 − 10 = 5 coins<br>saved!",
"hold": 5
},
{
"k": "win",
"who": "piggu",
"text": "One good pencil,<br>5 coins saved! ✏️",
"prop": "✏️"
},
{
"k": "lesson",
"text": "Cheap can<br>cost more! ✏️",
"next": "A festive winter special! ✨"
}
],
"safe": true
});
