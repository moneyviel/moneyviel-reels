// Ep 23: The Library Treasure (generated from episodes_src3.py; maths checks listed in 'checks')
KIT({
"no": 23,
"title": "The Library Treasure",
"bg": "sun",
"checks": [
[
"3*10",
30
],
[
"30>10",
true
],
[
"3*2",
6
],
[
"6<=7",
true
],
[
"7-6",
1
]
],
"beats": [
{
"k": "hook",
"text": "A treasure for<br>0 coins? 📚",
"prop": "📚",
"cover": true
},
{
"k": "say",
"who": "piggu",
"text": "I want 3<br>new books! 📚",
"prop": "📚",
"mp": "wow"
},
{
"k": "guess",
"q": "3 new books.<br>10 coins each.<br>How many coins?",
"ans": {
"kind": "stacks",
"n": 3,
"step": 10,
"label": "Book"
},
"answer": "30 coins! 😮"
},
{
"k": "say",
"who": "piggu",
"text": "But then… I only<br>have 10! 😮",
"mp": "think"
},
{
"k": "say",
"who": "sikka",
"text": "I know a FREE<br>treasure! 💡",
"ms": "wink"
},
{
"k": "show",
"text": "The library! 📚",
"sub": "Borrow books<br>for 0 coins!",
"prop": "📚",
"dur": 4.2
},
{
"k": "choice",
"setup": "Return in 7 days.<br>Piggu reads 1 book<br>every 2 days.",
"q": "Done in time?",
"answer": "Yes! 6 days! 📚",
"explain": "3 × 2 = 6 days.<br>1 day to spare!",
"hold": 5.2
},
{
"k": "win",
"who": "piggu",
"text": "3 books, 0 coins.<br>What a treasure! 📚",
"prop": "📚"
},
{
"k": "lesson",
"text": "Some of the best<br>fun is free! 📚",
"next": "Piggu Checks the Change! 🔍"
}
],
"safe": true
});
