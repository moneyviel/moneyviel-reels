// Ep 38: The Broken Sled (generated from episodes_src5.py; maths checks listed in 'checks')
KIT({
"no": 38,
"title": "The Broken Sled",
"bg": "sky",
"checks": [
[
"40-15",
25
],
[
"15<40",
true
],
[
"25>0",
true
]
],
"beats": [
{
"k": "hook",
"text": "Oh no!<br>The sled! 🛷",
"prop": "🛷",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "Our team sled<br>has a crack! 😢",
"prop": "🛷",
"mp": "think"
},
{
"k": "show",
"text": "New sled: 40 coins",
"sub": "Fix it: 15 coins",
"prop": "🔧",
"dur": 4.6
},
{
"k": "guess",
"q": "New 40, fix 15.<br>How many coins saved<br>if we fix it?",
"ans": {
"kind": "text",
"text": "40 − 15 = 25"
},
"answer": "25 coins! ⭐"
},
{
"k": "say",
"who": "sikka",
"text": "But then… a shiny<br>red sled! 😆",
"prop": "🛷",
"ms": "wow",
"dur": 4.6
},
{
"k": "choice",
"setup": "Our old sled<br>still works well.",
"q": "Buy new, or<br>fix our sled?",
"answer": "Fix it! 🔧",
"explain": "Same fun, and<br>25 coins saved!",
"hold": 5
},
{
"k": "say",
"who": "piggu",
"text": "We'll be gentle<br>with it now! 💪",
"mp": "happy"
},
{
"k": "win",
"who": "sikka",
"text": "Fixed and fast<br>down the hill! 🛷",
"prop": "🛷"
},
{
"k": "lesson",
"text": "Fix it before<br>you buy new! 🔧",
"next": "The Leftover Coins! 🪙"
}
],
"safe": true
});
