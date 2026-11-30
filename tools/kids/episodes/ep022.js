// Ep 22: Lights Off, Coins Saved (generated from episodes_src2.py; maths checks listed in 'checks')
KIT({
"no": 22,
"title": "Lights Off, Coins Saved",
"bg": "dusk",
"checks": [
[
"2*7",
14
]
],
"beats": [
{
"k": "hook",
"text": "Who left the<br>light on? 💡",
"prop": "💡",
"cover": true
},
{
"k": "say",
"who": "sikka",
"text": "Piggu! The lamp is on<br>in the empty room! 💡",
"prop": "💡",
"ms": "wow"
},
{
"k": "say",
"who": "piggu",
"text": "It's just one lamp.<br>Does it matter? 🤔",
"mp": "think"
},
{
"k": "show",
"text": "Using a lamp<br>costs coins 💡",
"sub": "Say 2 coins a day<br>when left on",
"prop": "💡"
},
{
"k": "guess",
"q": "2 coins a day<br>for 7 days.<br>How many coins?",
"ans": {
"kind": "stacks",
"n": 7,
"step": 2,
"label": "Day"
},
"answer": "14 coins! 😮"
},
{
"k": "choice",
"setup": "Piggu leaves the room.<br>What should Piggu do?",
"q": "Switch off or<br>leave it on?",
"answer": "Switch it off! 💡",
"explain": "Switching off empty rooms<br>saves coins for the family."
},
{
"k": "win",
"who": "piggu",
"text": "Lights off! I can<br>help my family! 💡",
"prop": "💡"
},
{
"k": "lesson",
"text": "Switch off,<br>save more! 💡",
"next": "The Library Treasure! 📚"
}
]
});
