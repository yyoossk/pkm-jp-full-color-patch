# 人の ポケモン（マップの ポケモンの 絵の 人）の 表 src/npcmon_data.inc を 作る
#   python3 tools/npcmon_gen.py <pokegold の フォルダ>
# pokegold の maps/*.asm の object_event から、ポケモンの 絵（SPRITE_UNOWN〜SPRITE_HO_OH・SPRITE_DRAGON・SPRITE_SURF の ラプラス）の
# 人を さがし、スクリプトの cry などで 本当の ポケモンを 決める。色は src/follow_data.inc の FollowerPals の 上4ビット。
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
over = {'MoomooScript': 'MILTANK', 'RocketBaseMurkrow': 'MURKROW', 'CopycatsHouse1FBlisseyScript': 'BLISSEY',
        'CeruleanTradeSpeechHouseRhydonScript': 'KANGASKHAN', 'CeladonMansion1FMeowth': 'MEOWTH', 'MrFujisPsyduck': 'PSYDUCK',
        'Speary': 'SPEAROW', 'VermilionMachop': 'MACHOP'}
# 金：やけたとう 地下1階の 3匹は ガーディの 絵（オブジェクトの 順番で 決める）。
#   PAL_NPC_EMOTE の 3匹（はじめに 見える 影）は 色を かえない（Fw_NpcMons が マップの 人の 色で 見る）
mapidx = {'BurnedTowerB1F': {1: 'RAIKOU', 2: 'ENTEI', 3: 'SUICUNE', 4: 'RAIKOU', 5: 'ENTEI', 6: 'SUICUNE'}}
rows = []
for f in sorted(glob.glob(f'{pc}/maps/*.asm')):
    src = open(f).read(); mp = os.path.basename(f)[:-4]; oi = -1
    for l in src.splitlines():
        l = l.split(';')[0].strip()
        if not l.startswith('object_event'): continue
        oi += 1
        a = [x.strip() for x in l[len('object_event'):].split(',')]
        if not (a[2] in mons or a[2] == 'SPRITE_DRAGON' or 'LAPRAS' in l): continue
        lab = a[11]; j = src.find('\n' + lab + ':'); body = src[j:j + 700] if j >= 0 else ''
        cr = re.findall(r'(?:cry|loadwildmon|pokepic)\s+(\w+)', body)
        if mp in mapidx and oi in mapidx[mp]: name = mapidx[mp][oi]
        elif a[2] == 'SPRITE_DRAGON': name = 'DRAGONITE'
        elif lab in over: name = over[lab]
        elif cr: name = cr[0]
        elif a[2] == 'SPRITE_VOLTORB': name = 'ELECTRODE'
        else: raise SystemExit(f'わからない: {mp} {lab}')
        s = sp[name]; c = pals[s - 1]
        col = (c & 15) if mp == 'LakeOfRage' else (c >> 4)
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
for k in slots: out.append('\tdb %3d, $%02x ; %s' % (k[0], k[1], names[k]))
out.append('DEF NPCMON_COUNT EQU %d' % len(slots))
# ほかの マップに 同じ スプライト・場所の 人が いれば まちがえて かえて しまう ので 止める
allobj = {}
for f in sorted(glob.glob(f'{pc}/maps/*.asm')):
    mp = os.path.basename(f)[:-4]
    for l in open(f):
        l = l.split(';')[0].strip()
        if l.startswith('object_event'):
            a = [x.strip() for x in l[len('object_event'):].split(',')]
            if a[2] in spr: allobj.setdefault((spr[a[2]], int(a[0]) + 4, int(a[1]) + 4), set()).add(mp)
for r in rows:
    if allobj[(r[0], r[1], r[2])] != {r[5]}: raise SystemExit(f'ほかの マップにも いる: {r} {allobj[(r[0], r[1], r[2])]}')
open(f'{here}/src/npcmon_data.inc', 'w').write('\n'.join(out) + '\n')
print(len(rows), 'objects', len(slots), 'slots')
