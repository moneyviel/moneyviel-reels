# builds the week-2 specs (4-10 Jan 2027) from lines.json so on-screen words always equal the spoken English script
import json, re, glob, os
R = '/home/claude/moneyviel-reels/'; U = "/mnt/user-data/uploads/01-Ages 4-7 - Pip's Money Adventures/"
M = R + 'tools/kids/story2027/w2/masks/'
L = {l[0]: l for ls in json.load(open(R + 'tools/kids/story2027/w2/lines.json')).values() for l in ls}
def sc(img, chars, crop=None):
    d = {'path': glob.glob(U + f'*/Images/MVK-{img}*')[0], 'chars': {c: M + f'mask_{img}_{c}.png' for c in chars}}
    if crop: d['crop'] = crop
    return d
def ln(i, **k):
    _, who, en, hi = L[i]; txt = re.sub(r'\[[^\]]*\]\s*', '', en).strip()
    return dict(type='line', id=i, who=who, text=txt, **k)
def pause(card, sub='Pause and guess!'): return dict(type='pause', dur=2.7, tick=True, count=True, card=card, card_sub=sub)
BASE = dict(gap=0.12, hold=0.7, endcard=2.2, vox=R + 'upload/kids/voices/w2/en_wav/', vox_hi=R + 'upload/kids/voices/w2/hi_wav/')
NONE4 = [None] * 4
specs = {}
B63 = sc('B6-03', ['chia', 'duggu', 'hoot', 'pip']); B68 = sc('B6-08', ['duggu', 'chia', 'pip'])
specs['ep2'] = dict(BASE, end_text="Next: Shoes or football?", end_sub='Find the next number!', end_door=[2, None, None, None], beats=[
    ln('A01', scene=B63, card=["Chia's big idea!"], card_sub='Can it earn coins?'),
    ln('A02'),
    ln('A03', card=['Lemons + sugar', '= 10 coins'], card_at=0.8),
    ln('A04', scene=B68, card=['6 cups sold', '5 coins each'], card_at=0.6),
    ln('A05'),
    pause(['6 cups x 5 coins', '= ? coins']),
    ln('A06', sfx='sparkle', coins=[6, 5, '6 x 5 = 30 coins!', '{total} coins']),
    ln('A07'),
    ln('A08', card=['30 coins - 10 coins', '= 20 coins earned!'], card_at=2.2),
    ln('A09', card=['20 coins shared', 'Chia 10 · Duggu 10'], card_at=0.5),
    ln('A10', card=['Earned - Spent', '= what you really made!'], card_at=0.4),
    ln('A11', door=NONE4, door_at=1.4),
    ln('A12', door=[2, None, None, None], door_new=0, door_at=1.3),
])
B26 = sc('B2-06', ['duggu', 'chia', 'pip', 'hoot']); B24 = sc('B2-04', ['duggu', 'chia', 'pip', 'hoot'])
specs['ep3'] = dict(BASE, end_text='Next: The Giant Coin Jar!', end_sub='Find the next number!', end_door=[2, 4, None, None], beats=[
    ln('B01', scene=B26, card=['Shoes or a football?'], card_sub='Duggu must choose!'),
    ln('B02'),
    ln('B03', card=['Duggu has 40 coins', 'Shoes 40 · Football 40'], card_at=0.6),
    ln('B04'),
    ln('B05', scene=B24),
    pause(['Shoes or football?', 'Which one is a NEED?']),
    ln('B06', sfx='sparkle', card=['Shoes = NEED', 'Football = WANT'], card_at=0.9),
    ln('B07', card=['Needs first!', 'Wants can wait.'], card_at=0.3),
    ln('B08', scene=B26),
    ln('B09', card=['Needs first... then wants!']),
    ln('B10', door=[2, 4, None, None], door_new=1, door_at=3.6),
    ln('B11', door=[2, 4, None, None]),
])
B42 = sc('B4-02', ['duggu', 'chia', 'hoot', 'pip']); B44 = sc('B4-04', ['duggu', 'chia', 'pip']); B47 = sc('B4-07', ['duggu', 'chia', 'pip', 'hoot'])
B32 = sc('B3-02', ['duggu', 'chia', 'pip', 'hoot'])
specs['ep4'] = dict(BASE, end_text="Next: Pip's Big Story!", end_sub='Find the last number on Sunday!', end_door=[2, 4, 1, None], beats=[
    ln('C01', scene=B42, card=['A GIANT jar of coins!'], card_sub='How many are inside?'),
    ln('C02'),
    ln('C03', scene=B44, card=['Make towers of 10!'], card_at=1.2),
    ln('C04', scene=B42),   # jar picture: no visible tower count that could contradict '10 towers'
    pause(['10 towers x 10 coins', '= ? coins']),
    ln('C05', sfx='sparkle', coins=[10, 10, '10 x 10 = 100 coins!', '{total} coins'], coin_step=0.22),
    ln('C06', scene=B47),
    ln('C07', card=['Big counts are easy...', '...in tens!'], card_at=0.2),
    ln('C08', door=[2, 4, 1, None], door_new=2, door_at=1.7),
    ln('C09', door=[2, 4, 1, None]),
    ln('C10', scene=B32, door=[2, 4, 1, None]),
])
B32c = sc('B3-02', ['duggu', 'chia'], crop=[0, 200, 700]); B34 = sc('B3-04', ['duggu', 'chia', 'pip']); B35 = sc('B3-05', ['chia', 'duggu', 'pip', 'hoot'])
B72 = sc('B7-02', ['duggu', 'chia', 'pip']); B16 = sc('B1-06', ['pip']); B210 = sc('B2-10', ['chia', 'duggu', 'pip'])
SPLIT = 5.0  # "Green, blue..." starts at 5.16 s in anthem.mp3 (transcript word timing)
J = ['SAVE', 'SPEND', 'SHARE', 'GROW']
specs['big'] = dict(BASE, end_text='Next: The Hidden Market!', end_sub='Subscribe to MoneyViel Kids', beats=[
    ln('D01', scene=B32, door=[2, 4, 1, None]),
    ln('D02', scene=B32c, card=['Chia has 20 coins'], card_sub='Stickers? A balloon? Sweets?', card_at=0.8),
    ln('D03'),
    ln('D04', scene=B32, card=['Every coin gets a job!'], card_at=2.4),
    ln('D05', card=['Green = SAVE', 'for later', 'Blue = SPEND', 'for now'], card_at=0.3),
    ln('D06', card=['Orange = SHARE', 'to help others', 'Purple = GROW', 'to make more'], card_at=0.3),
    ln('D07'),
    pause(['20 coins, 4 jars', 'How many in each jar?']),
    ln('D08', scene=B34, sfx='sparkle', coins=[4, 5, '20 coins, 4 jars = 5 each!', '{total} coins', J], coin_step=0.35),
    ln('D09', card=['5 + 5 + 5 + 5 = 20'], card_at=0.6),
    ln('D10', card=['Every coin has a job!']),
    ln('D11', scene=B35),
    ln('D12', card=['Blue racing car = 2 coins'], card_at=0.6),
    ln('D13', card=['Use only SPEND coins!']),
    ln('D14'),
    pause(['5 SPEND coins - 2 coins', '= ? coins left']),
    ln('D15', sfx='sparkle', card=['5 - 2 = 3 coins left!'], card_sub='The other jars are still full'),
    ln('D16', scene=B72, card=['SHARE coins help others'], card_at=0.6),
    ln('D17'),
    ln('D18', scene=B32),
    ln('D19', seed=True, seed_at=0.3, seed_step=0.9),
    ln('D20', seed=True, seed_step=0.0),
    ln('D21', card=['Save · Spend · Share · Grow', 'Every coin has a job!'], card_at=0.3),
    dict(type='song', file='anthem.mp3', who='pip', scene=B34, card=['Save a little, spend a little,', 'share with friends,', 'and watch it grow!'], card_sub='Sing along!', card2=['Green, blue,', 'orange, purple,', "Pip's four jars,", 'here we go!'], card2_sub='Sing along!', card2_at=SPLIT),
    ln('D22', door=[2, 4, 1, 5], door_new=3, door_at=2.2),
    ln('D23', door=[2, 4, 1, 5]),
    ln('D24', scene=B16, sfx='sparkle', door=[2, 4, 1, 5], door_open=True, door_at=1.6),
    ln('D25', map=True, map_at=0.6),
    ln('D26', scene=B210),
    ln('D27', map=True),
])
specs['song'] = dict(gap=0.0, hold=0.0, endcard=0.0, lead=0.0, vox=BASE['vox'], beats=[
    dict(type='song', file='anthem.mp3', who='pip', scene=B32, card_below=True, card=['Save a little, spend a little,', 'share with friends,', 'and watch it grow!'], card_top=["Pip's Four Jars Song"], card_top_sub='Sing along!', card_sub=None, card2=['Green, blue, orange, purple,', "Pip's four jars, here we go!"], card2_sub=None, card2_at=SPLIT),
    dict(type='song', file='anthem.mp3', who='pip', scene=B34, card_below=True, card=['Save a little, spend a little,', 'share with friends,', 'and watch it grow!'], card_top=["Pip's Four Jars Song"], card_top_sub='Sing it again!', card_sub=None, card2=['Green, blue, orange, purple,', "Pip's four jars, here we go!"], card2_sub=None, card2_at=SPLIT),
])
for k, v in specs.items(): json.dump(v, open(R + f'tools/kids/story2027/w2/specs/{k}.json', 'w'), ensure_ascii=False, indent=1)
print('specs', list(specs))
