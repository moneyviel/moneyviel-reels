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
def pause(card=None, sub=None): return dict(type='pause', dur=2.7, tick=True, count=True, card=card or ['Pause and guess!'], card_sub=sub)
BD = R + 'tools/kids/story2027/w2/boards/'
def bd(name, who=()):    # exact-match counting scene (founder rule 30 Dec): shows exactly what the line says
    return {'path': BD + name + '.png', 'chars': {w: BD + f'mask_{name}_{w}.png' for w in who}, 'still': True}
BASE = dict(gap=0.12, hold=0.7, endcard=2.2, vox=R + 'upload/kids/voices/w2/en_wav/', vox_hi=R + 'upload/kids/voices/w2/hi_wav/')
NONE4 = [None] * 4
specs = {}
B63 = sc('B6-03', ['chia', 'duggu', 'hoot', 'pip']); B68 = sc('B6-08', ['duggu', 'chia', 'pip'])
specs['ep2'] = dict(BASE, end_text="Next: Shoes or football?", end_sub='Find the next number!', end_door=[2, None, None, None], beats=[
    ln('A01', scene=B63, card=["Chia's big idea!"], card_sub='Can it earn coins?'),
    ln('A02'),
    ln('A03', scene=bd('b2_supplies')),
    ln('A04', scene=bd('b2_cups_said', ['duggu'])),
    ln('A05', scene=bd('b2_cups_q')),
    pause(),
    ln('A06', sfx='sparkle', scene=bd('b2_cups_a')),
    ln('A07', scene=bd('b2_cups_a_duggu', ['duggu'])),
    ln('A08', scene=bd('b2_take', ['chia'])),
    ln('A09', scene=bd('b2_split', ['pip'])),
    ln('A10', scene=B68, card=['Earned - Spent', '= what you really made!'], card_at=0.4),
    ln('A11', door=NONE4, door_at=1.4),
    ln('A12', door=[2, None, None, None], door_new=0, door_at=1.3),
])
B26 = sc('B2-06', ['duggu', 'chia', 'pip', 'hoot']); B24 = sc('B2-04', ['duggu', 'chia', 'pip', 'hoot'])
B26['depth'] = {'chia': 0, 'hoot': 0, 'pip': 1, 'duggu': 2}   # expert check 30 Dec: Pip stands in front of Chia and Hoot (feet hidden by the counter)
B32 = sc('B3-02', ['duggu', 'chia', 'pip', 'hoot'])
specs['ep3'] = dict(BASE, end_text='Next: The Giant Coin Jar!', end_sub='Find the next number!', end_door=[2, 4, None, None], beats=[
    ln('B01', scene=B26, card=['Shoes or a football?'], card_sub='Duggu must choose!'),
    ln('B02'),
    ln('B03', scene=bd('b3_price')),
    ln('B04', scene=B32),   # their room: Duggu's own football is on the floor and the shelf ('a football at home')
    ln('B05', scene=bd('b3_need_q')),
    pause(),
    ln('B06', sfx='sparkle', scene=bd('b3_need_a', ['pip'])),
    ln('B07', scene=B24, card=['Needs first!', 'Wants can wait.'], card_at=0.3),
    ln('B08', scene=B26),
    ln('B09', card=['Needs first... then wants!']),
    ln('B10', door=[2, 4, None, None], door_new=1, door_at=3.6),
    ln('B11', door=[2, 4, None, None]),
])
B42 = sc('B4-02', ['duggu', 'chia', 'hoot', 'pip']); B44 = sc('B4-04', ['duggu', 'chia', 'pip']); B47 = sc('B4-07', ['duggu', 'chia', 'pip', 'hoot'])
specs['ep4'] = dict(BASE, end_text="Next: Pip's Big Story!", end_sub='Find the last number on Sunday!', end_door=[2, 4, 1, None], beats=[
    ln('C01', scene=B42, card=['A GIANT jar of coins!'], card_sub='How many are inside?'),
    ln('C02'),
    ln('C03', scene=bd('b4_build', ['duggu'])),
    ln('C04', scene=bd('b4_q')),
    pause(),
    ln('C05', sfx='sparkle', scene=bd('b4_a')),
    ln('C06', scene=bd('b4_a_chia', ['chia'])),
    ln('C07', scene=bd('b4_a')),
    ln('C08', scene=B42, door=[2, 4, 1, None], door_new=2, door_at=1.7),
    ln('C09', door=[2, 4, 1, None]),
    ln('C10', scene=B32, door=[2, 4, 1, None]),
])
B32c = sc('B3-02', ['duggu', 'chia'], crop=[0, 200, 700]); B34 = sc('B3-04', ['duggu', 'chia', 'pip']); B35 = sc('B3-05', ['chia', 'duggu', 'pip', 'hoot'])
B72 = sc('B7-02', ['duggu', 'chia', 'pip']); B16 = sc('B1-06', ['pip']); B210 = sc('B2-10', ['chia', 'duggu', 'pip'])
SPLIT = 5.0  # "Green, blue..." starts at 5.16 s in anthem.mp3 (transcript word timing)
J = ['SAVE', 'SPEND', 'SHARE', 'GROW']
specs['big'] = dict(BASE, end_text='Next: The Hidden Market!', end_sub='Subscribe to MoneyViel Kids', beats=[
    ln('D01', scene=B32, door=[2, 4, 1, None]),
    ln('D02', scene=bd('big_wish', ['chia'])),
    ln('D03', scene=B32c),
    ln('D04', scene=B32, card=['Every coin gets a job!'], card_at=2.4),
    ln('D05', card=['Green = SAVE', 'for later', 'Blue = SPEND', 'for now'], card_at=0.3),
    ln('D06', card=['Orange = SHARE', 'to help others', 'Purple = GROW', 'to make more'], card_at=0.3),
    ln('D07', scene=bd('big_jars_q')),
    pause(),
    ln('D08', sfx='sparkle', scene=bd('big_jars_a')),
    ln('D09', scene=bd('big_jars_a_duggu', ['duggu'])),
    ln('D10', scene=B34, card=['Every coin has a job!']),
    ln('D11', scene=B35),
    ln('D12', card=['Blue racing car = 2 coins'], card_at=0.6),
    ln('D13', card=['Use only SPEND coins!']),
    ln('D14', scene=bd('big_car_q')),
    pause(),
    ln('D15', sfx='sparkle', scene=bd('big_car_a', ['pip'])),
    ln('D16', scene=bd('big_share', ['chia'])),
    ln('D17', scene=B72),
    ln('D18', scene=B32),
    ln('D19', scene=bd('big_seed')),
    ln('D20', scene=bd('big_seed_chia', ['chia'])),
    ln('D21', scene=B32, card=['Save · Spend · Share · Grow', 'Every coin has a job!'], card_at=0.3),
    dict(type='song', file='anthem.mp3', who='pip', scene=B34, card=['Save a little, spend a little,', 'share with friends,', 'and watch it grow!'], card_sub='Sing along!', card2=['Green, blue,', 'orange, purple,', "Pip's four jars,", 'here we go!'], card2_sub='Sing along!', card2_at=SPLIT),
    ln('D22', scene=bd('big_jars_a_pip', ['pip']), door=[2, 4, 1, 5], door_new=3, door_at=2.2),
    ln('D23', scene=B34, door=[2, 4, 1, 5]),
    ln('D24', scene=B16, sfx='sparkle', door=[2, 4, 1, 5], door_open=True, door_at=1.6),
    ln('D25', scene=bd('big_map', ['pip'])),
    ln('D26', scene=bd('big_map_chia', ['pip', 'chia'])),
    ln('D27', scene=B210, card=['Coming next:', 'The Hidden Market!']),
])
specs['song'] = dict(gap=0.0, hold=0.0, endcard=0.0, lead=0.0, vox=BASE['vox'], beats=[
    dict(type='song', file='anthem.mp3', who='pip', scene=B32, card_below=True, card=['Save a little, spend a little,', 'share with friends,', 'and watch it grow!'], card_top=["Pip's Four Jars Song"], card_top_sub='Sing along!', card_sub=None, card2=['Green, blue, orange, purple,', "Pip's four jars, here we go!"], card2_sub=None, card2_at=SPLIT),
    dict(type='song', file='anthem.mp3', who='pip', scene=B34, card_below=True, card=['Save a little, spend a little,', 'share with friends,', 'and watch it grow!'], card_top=["Pip's Four Jars Song"], card_top_sub='Sing it again!', card_sub=None, card2=['Green, blue, orange, purple,', "Pip's four jars, here we go!"], card2_sub=None, card2_at=SPLIT),
])
for k, v in specs.items(): json.dump(v, open(R + f'tools/kids/story2027/w2/specs/{k}.json', 'w'), ensure_ascii=False, indent=1)
print('specs', list(specs))
