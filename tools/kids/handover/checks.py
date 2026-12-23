# Maths checks for the handover scripts (run: python3 checks.py). All must print True.
c = {
 # BA7 The Money Club Passes On
 'BA7 trip bag 20+15+10+15 = 60': 20+15+10+15 == 60,
 'BA7 club jar 3 jars x 10 = 30': 3*10 == 30,
 'BA7 spot: map 20 vs 25 -> 5 less': 25-20 == 5,
 'BA7 quiz little: 2 + 2 postcards = 4': 2+2 == 4,
 'BA7 quiz big: 60 - 20 = 40': 60-20 == 40,
 'BA7 quiz big: 5 stamps x 2 coins = 10': 5*2 == 10,
 'BA7 float does not fit: any 4 with float > 60': 40+10+15+15 > 60,
 'BA7 spot 20 < 25': 20 < 25,
 'BA7 stars 4+2+1+1+3 = 11': 4+2+1+1+3 == 11,
 'BA7 trip 60 all planned': 60-(20+15+10+15) == 0,
 # Ep 44 Goodbye for now
 'Ep44 4 postcards x 5 = 20': 4*5 == 20,
 'Ep44 30 - 20 = 10 left': 30-20 == 10,
 # Ep 1 (2027) New Year, New Money Club
 'Ep1 football 50 / 5 a day = 10 days': 50/5 == 10,
 'Ep1 spend 5 on day 3 -> 11 days': (50+5)/5 == 11,
 'Ep1 skip sweet -> still 10 days': 50//5 == 10,
}
for k, v in c.items(): print(v, k)
assert all(c.values())
