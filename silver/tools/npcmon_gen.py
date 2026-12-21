# 人の ポケモン（マップの ポケモンの 絵の 人）の 表 src/npcmon_data.inc を 作る（銀。クリスタルの tools/npcmon_gen.py を もとに した もの）
#   python3 tools/npcmon_gen.py <pokegold の フォルダ>
# pokegold の maps/*.asm の object_event から、ポケモンの 絵（SPRITE_UNOWN〜SPRITE_HO_OH）の 人を さがし、
# スクリプトの cry などで 本当の ポケモンを 決める。色は src/follow_data.inc の FollowerPals の 上4ビット。
# 銀では ふつうの 歩く 絵（SPRITE_DRAGON の カイリュー・SPRITE_SURF の ラプラス）は そのまま（もう その ポケモンの 絵で、向きも ある）。
import re, glob, sys, os
pc = sys.argv[1]
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mons = []; on = False
for l in open(f'{pc}/constants/sprite_constants.asm'):
    if 'SPRITE_POKEMON EQU' in l: on = True; continue
    if 'NUM_POKEMON_SPRITES' in l: on = False
    if on and l.strip().startswith('const SPRITE_'): mons.append(l.split()[1])
spr = {}
for l in open(f'{pc}/constants/sprite_constants.asm'):
    m = re.match(r'\s*const (SPRITE_\w+)\s*;\s*([0-9a-f]+)', l)
    if m: spr[m.group(1)] = int(m.group(2), 16)
sp = {}; n = 0
for l in open(f'{pc}/constants/pokemon_constants.asm'):
    w = l.split(';')[0].split()
    if len(w) >= 2 and w[0] == 'const': n += 1; sp[w[1]] = n
    if w and w[0] == 'const_def': n = 0
d = open(f'{here}/src/follow_data.inc').read(); i = d.index('FollowerPals:'); pals = []
for l in d[i:].splitlines()[1:]:
    if not l.strip().startswith('db'): break
    pals += [int(x.strip()[1:], 16) for x in l.strip()[2:].split(',')]
over = {'Rattey': 'RATTATA', 'AbraScript': 'ABRA', 'CelebritysFearow': 'FEAROW', 'MoomooScript': 'MILTANK', 'RocketBaseMurkrow': 'MURKROW', 'CopycatsHouse1FBlisseyScript': 'BLISSEY',
        'CeruleanTradeSpeechHouseRhydonScript': 'KANGASKHAN', 'CeladonMansion1FMeowth': 'MEOWTH', 'MrFujisPsyduck': 'PSYDUCK',
        'Speary': 'SPEAROW', 'VermilionMachop': 'MACHOP'}
beasts = {('10', '3'): 'RAIKOU', ('8', '4'): 'ENTEI', ('7', '2'): 'SUICUNE'}  # BURNEDTOWERB1F_RAIKOU1・ENTEI1・SUICUNE1 の 順（2 も 同じ 場所）
rows = []
for f in sorted(glob.glob(f'{pc}/maps/*.asm')):
    src = open(f).read(); mp = os.path.basename(f)[:-4]
    for l in src.splitlines():
        l = l.split(';')[0].strip()
        if not l.startswith('object_event'): continue
        a = [x.strip() for x in l[len('object_event'):].split(',')]
        if a[2] not in mons: continue
        lab = a[11]; j = src.find('\n' + lab + ':'); body = src[j:j + 700] if j >= 0 else ''
        cr = re.findall(r'(?:cry|loadwildmon|pokepic)\s+(\w+)', body)
        if mp == 'BurnedTowerB1F': name = beasts[(a[0], a[1])]
        elif lab in over: name = over[lab]
        elif cr: name = cr[0]
        elif a[2] == 'SPRITE_VOLTORB': name = 'ELECTRODE'
        else: raise SystemExit(f'わからない: {mp} {lab}')
        s = sp[name]; c = pals[s - 1]
        col = (c & 15) if mp == 'LakeOfRage' else (c >> 4)
        if col == 7: col = 3  # 7本目（いわ）は 連れ歩き 専用 → ちゃ
        k3 = (spr[a[2]], int(a[0]) + 4, int(a[1]) + 4)
        same = [r for r in rows if r[:3] == k3]
        if same and all(r[3] == s for r in same): continue  # 同じ 場所・同じ ポケモンの 2つめ（やけたとうの 3びき）
        if same: raise SystemExit(f'ほかの マップと 同じ スプライト・場所で ちがう ポケモン: {mp} {name} {same}')
        rows.append((spr[a[2]], int(a[0]) + 4, int(a[1]) + 4, s, col, mp, name))
slots = []
out = ['; 人の ポケモン（マップの ポケモンの 絵の 人）を 連れ歩きの アイコンに する 表（tools/npcmon_gen.py が pokegold の maps の object_event から 作る）',
       '; NpcMonTable：スプライト, x＋4, y＋4, 絵の 番号（NpcMonSlots の 何番め。NPCMON_SPRITE＋番号 が 新しい スプライト）', 'NpcMonTable:']
for r in rows:
    k = (r[3], r[4])
    if k not in slots: slots.append(k)
    out.append('\tdb $%02x, %2d, %2d, %2d ; %s %s' % (r[0], r[1], r[2], slots.index(k), r[5], r[6]))
out += ['\tdb 0', '; NpcMonSlots：種類, 色（PAL_OW_*。FollowerPals の 上4ビット、赤い ギャラドスは 色ちがいの 色）', 'NpcMonSlots:']
names = {(r[3], r[4]): r[6] for r in rows}
for k in slots: out.append('\tdb %3d, %d ; %s' % (k[0], k[1], names[k]))
out.append('DEF NPCMON_COUNT EQU %d' % len(slots))
open(sys.argv[2] if len(sys.argv)>2 else f'{here}/src/npcmon_data.inc', 'w').write('\n'.join(out) + '\n')
print(len(rows), 'objects', len(slots), 'slots')
