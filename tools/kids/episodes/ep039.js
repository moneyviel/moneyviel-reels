// Ep 39: The Leftover Coins (generated from episodes_src5.py; maths checks listed in 'checks')
KIT({
"no": 39,
"title": "The Leftover Coins",
"bg": "sun",
"checks": [
[
"50-35",
15
],
[
"15+10",
25
],
[
"10+15",
25
]
],
"beats": [
{
"k": "hook",
"text": "What about<br>the extra coins? 🪙",
"prop": "🪙",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I had 50 coins<br>for the holidays! 😆",
"mp": "wow",
"dur": 4.8
},
{
"k": "show",
"text": "Spent: 35 coins",
"sub": "Gifts and treats",
"prop": "🎁",
"dur": 4.4
},
{
"k": "guess",
"q": "50 coins,<br>35 spent.<br>How many left?",
"ans": {
"kind": "text",
"text": "50 − 35 = 15"
},
"answer": "15 coins left! ⭐"
},
{
"k": "say",
"who": "piggu",
"text": "But then… a big<br>candy bag! 🍬",
"prop": "🍬",
"mp": "think",
"dur": 4.6
},
{
"k": "choice",
"setup": "My jar has 10.<br>10 + 15 = 25!",
"q": "Candy now, or<br>the saving jar?",
"answer": "The saving jar! 🫙",
"explain": "Now the jar has<br>25 coins!",
"hold": 5
},
{
"k": "say",
"who": "sikka",
"text": "Leftovers help<br>your jar grow! 🌱",
"ms": "wink"
},
{
"k": "win",
"who": "piggu",
"text": "My jar is<br>bigger now! 🎉",
"prop": "🪙"
},
{
"k": "lesson",
"text": "Save what<br>is left over! 🪙",
"next": "Snowflake Cards! ❄️"
}
],
"safe": true
});
