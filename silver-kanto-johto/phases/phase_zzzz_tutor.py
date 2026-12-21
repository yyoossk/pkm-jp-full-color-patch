"""赤の わざマシンの わざを 教える（クリスタル版 第122弾の キット「赤のわざマシンのわざを教える_キット」を 銀へ）。

   カントーで もらう わざマシンは そのまま（金銀の わざマシン）。赤の わざマシンの わざで 金銀の わざマシンに ない ものを、
   人が 何度でも 教える。覚えられる ポケモンは 赤の わざマシンの 表（data/red_tm_learners.txt）と 同じ。

   ・ジム（ニビ がまん・ハナダ バブルこうせん・クチバ 10まんボルト・タマムシ メガドレイン・ヤマブキ サイコウェーブ・トキワ じわれ）：
     バッジの あと 入口の 扉の 1つ上の マス（coord_event シーン $FF）で 1回だけ「<PLAYER>！ ちょっと まって！」→
     案内の 人が 歩いて きて 向き合い、教えて、もとの 場所へ もどる。そのあとも 話しかければ 教える（バッジ前は 元の ことば）。
     「！」（showemote）は 連れ歩きの 絵を こわすので 使わない。しるし $D782 ビット0〜5（フラグ $BA8〜$BAD）。
     タマムシジムは 案内の 人を (15,7) に 足し、エリカに 勝つまで かくす（$BAE。MAPCALLBACK_OBJECTS）。
     ジムの スクリプトの バンクを $F4〜$F9 に 写し、見出し・イベントの 表を 作りなおして 写しの 空きに 置く。
   ・ジム以外（わざマシンを もらった あと その人が 教える）：タマムシの おじいさん タマゴうみ・シルフ2F じばく・
     グレンの 研究所 ゆびをふる・デパート3F カウンター・ものまねむすめ ものまね・屋上の 女の子 れいとうビーム／いわなだれ／
     トライアタック（もらった 分だけ）。もとの スクリプトの はじめ 4バイトを farsjump に。
   ・おつきみやま 1F (5,32) の ボール（第128弾。赤の わざマシン12）：拾うと みずでっぽうを 教える（KT_WaterGunBall）。
   ・カントーの わざマシンの ボール 20こ（第131弾）：銀と 赤で 中身が ちがう ものは 赤の わざを 教える（KT_TMBall。
     FindItemInBallScript の はじめ 4バイトを farsjump に。マップと 道具で 表を 引く。いいえ・やめたら ボールは のこる）。
   ・わざ教えの 本体：クリスタルの MoveTutor・CheckCanLearnMoveTutorMove を 移した もの（callasm。wScriptVar ＝ わざ番号、
     教えたら 0・やめたら $FF）。predef CanLearnTMHMMove（表 $02:$4B85）を 包んで、wScriptVar と わざが 同じ ときだけ
     赤の 表で 答える（わざマシンを 使う ときは もとのまま）。本体 $FC:$4000〜。"""
import os, sys, re, collections
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools'))
import asmpatch, cscript
from gsc import fo, r16

CODE_BANK = 0xFC
CALLED = 0xBA8            # $D782 ビット0〜5（ジムごとの 呼び止めた しるし）
CELADON_HIDE = 0xBAE      # タマムシの 案内の 人を かくす
PREDEF_CANLEARN = 0x8B85  # predef の 表の CanLearnTMHMMove（$04:$59BF）
GUIDE_SPRITE = 72
TM12_BALL_FLAG = 0x805    # おつきみやま 1F (5,32) の ボール（第128弾）
# 第131弾：カントーの わざマシンの ボール（銀と 赤で 同じ 番号の 中身が ちがう 20こ）：(マップ, 銀の 道具, 赤の わざ)
TM_BALLS = [((7, 12), 0xC2, 'WHIRLWIND'), ((7, 13), 0xDE, 'TELEPORT'), ((7, 15), 0xED, 'THUNDER_WAVE'),
            ((7, 16), 0xD2, 'SEISMIC_TOSS'), ((17, 3), 0xD3, 'RAGE'), ((18, 2), 0xCF, 'PAY_DAY'),
            ((26, 20), 0xC6, 'HORN_DRILL'), ((26, 21), 0xC9, 'DOUBLE_EDGE'), ((26, 22), 0xC0, 'RAZOR_WIND'),
            ((26, 27), 0xC8, 'TAKE_DOWN'), ((26, 29), 0xC1, 'SWORDS_DANCE'), ((26, 37), 0xBF, 'MEGA_PUNCH'),
            ((26, 46), 0xC7, 'BODY_SLAM'), ((26, 60), 0xE1, 'REFLECT'), ((26, 66), 0xEB, 'SKY_ATTACK'),
            ((26, 67), 0xD0, 'SUBMISSION'), ((26, 67), 0xC4, 'MEGA_KICK'), ((26, 68), 0xEF, 'EXPLOSION'),
            ((26, 88), 0xE5, 'EGG_BOMB'), ((26, 90), 0xE8, 'SKULL_BASH')]
FIND_BALL = (0x04, 0x64F5)    # FindItemInBallScript：callasm .TryReceiveItem（$04:$6541）/ iffalse …
PASS = {0x00, 0x01, 0x03, 0x04, 0x10, 0x12, 0x14, 0x18, 0x1c, 0x48, 0x49, 0x4a, 0x4b, 0x4c}
KIT = os.path.join(H, 'build', 'kit')
# (グループ, マップ, リーダー, バッジの エンジンフラグ, わざ, わざの 名前, 写しの バンク, 足す 案内の 人)
GYMS = [
    (14, 4, 'タケシ', 0x22, 'BIDE', 'がまん', 0xF4, None),
    (7, 6, 'カスミ', 0x23, 'BUBBLEBEAM', 'バブルこうせん', 0xF5, None),
    (12, 11, 'マチス', 0x24, 'THUNDERBOLT', '10まんボルト', 0xF6, None),
    (21, 21, 'エリカ', 0x25, 'MEGA_DRAIN', 'メガドレイン', 0xF7, (15, 7)),
    (25, 4, 'ナツメ', 0x27, 'PSYWAVE', 'サイコウェーブ', 0xF8, None),
    (23, 4, 'サカキ', 0x29, 'FISSURE', 'じわれ', 0xF9, None),
]
# ジム以外：(もとの スクリプトの バンク, 場所), [(わざマシンを もらった フラグ, わざ, 名前)]
NPCS = [
    ((0x69, 0x6448), [(0x9C4, 'SOFTBOILED', 'タマゴうみ')]),             # タマムシシティの おじいさん
    ((0x7A, 0x570C), [(0xC66, 'SELFDESTRUCT', 'じばく')]),               # シルフカンパニー 2F
    ((0x63, 0x41EF), [(0x849, 'METRONOME', 'ゆびをふる')]),              # グレンの 研究所
    ((0x68, 0x6812), [(0x9C8, 'COUNTER', 'カウンター')]),                # デパート 3F
    ((0x65, 0x6EF9), [(0x9D6, 'MIMIC', 'ものまね')]),                    # ものまねむすめ（25,12。第144弾：$D9:$6A59・$9DA は 使われて いない 写し だった）
    ((0x68, 0x6890), [(0x9C9, 'ICE_BEAM', 'れいとうビーム'), (0x9CA, 'ROCK_SLIDE', 'いわなだれ'),
                      (0x9CB, 'TRI_ATTACK', 'トライアタック')]),             # デパート 屋上の 女の子
]
DV = {'D': (1, 0), 'U': (-1, 0), 'L': (0, -1), 'R': (0, 1)}
OPP = {'D': 'U', 'U': 'D', 'L': 'R', 'R': 'L'}
DIRN = {'D': 'DOWN', 'U': 'UP', 'L': 'LEFT', 'R': 'RIGHT'}


def red_learners():
    out = {}
    lines = open(os.path.join(H, 'data', 'red_tm_learners.txt'), encoding='utf-8').read().split('\n')
    for i, l in enumerate(lines):
        m = re.search(r'（([A-Z_]+)、', l)
        if m: out[m.group(1)] = [int(x) for x in lines[i + 1].split()]
    return out


# ---------------- マップ
def header(rom, G, M):
    gt = fo(0x25, 0x40ED); hp = fo(0x25, r16(rom, gt + 2 * (G - 1))) + 9 * (M - 1)
    h = rom[hp:hp + 9]; ao = fo(h[0], r16(h, 3))
    return h, ao


def grid(rom, G, M):
    h, ao = header(rom, G, M); ts = h[1]
    Hh, W = rom[ao + 1], rom[ao + 2]; bb, bp = rom[ao + 3], r16(rom, ao + 4)
    blocks = rom[fo(bb, bp):fo(bb, bp) + W * Hh]
    te = fo(0xE1, 0x4000) + 15 * ts; coll = rom[fo(rom[te + 6], r16(rom, te + 7)):]
    out = [[0x07] * (2 * W) for _ in range(2 * Hh)]
    for y in range(Hh):
        for x in range(W):
            c = coll[4 * blocks[y * W + x]:4 * blocks[y * W + x] + 4]
            out[2 * y][2 * x], out[2 * y][2 * x + 1], out[2 * y + 1][2 * x], out[2 * y + 1][2 * x + 1] = c
    return out


def read_events(rom, b, ep):
    o = fo(b, ep); s = o; ev = {'pre': bytes(rom[o:o + 2])}; o += 2
    n = rom[o]; o += 1; ev['warps'] = [bytes(rom[o + 5 * i:o + 5 * i + 5]) for i in range(n)]; o += 5 * n
    n = rom[o]; o += 1; ev['coords'] = [bytes(rom[o + 8 * i:o + 8 * i + 8]) for i in range(n)]; o += 8 * n
    n = rom[o]; o += 1; ev['bgs'] = [bytes(rom[o + 5 * i:o + 5 * i + 5]) for i in range(n)]; o += 5 * n
    n = rom[o]; o += 1; ev['objects'] = [bytes(rom[o + 13 * i:o + 13 * i + 13]) for i in range(n)]; o += 13 * n
    ev['range'] = (s, o)
    return ev


def build_events(ev):
    d = bytearray(ev['pre'])
    for k in ('warps', 'coords', 'bgs', 'objects'):
        d.append(len(ev[k]))
        for e in ev[k]: d += e
    return bytes(d)


def read_mapscripts(rom, b, sp):
    o = fo(b, sp); s = o; n = rom[o]; o += 1; scenes = []
    for i in range(n): scenes.append(bytes(rom[o:o + 4])); o += 4
    n = rom[o]; o += 1; cbs = []
    for i in range(n): cbs.append(bytes(rom[o:o + 3])); o += 3
    return scenes, cbs, (s, o)


# ---------------- 写しの バンクの 中で 使って いる 所（空きを さがす ため）
def text_extent(rom, b, a):
    o = fo(b, a); end = fo(b, 0x8000)
    while o < end:
        c = rom[o]; o += 1
        if c == 0x00:
            while o < end:
                ch = rom[o]; o += 1
                if ch == 0x50: break
                if ch in (0x57, 0x58): return o
        elif c == 0x01 or c == 0x03: o += 2
        elif c == 0x02: o += 3
        elif c == 0x04: o += 4
        elif c == 0x09: o += 3
        elif c == 0x0c or c == 0x14: o += 1
        elif c == 0x16: o += 3
        elif c == 0x50: return o
        elif c in (0x05, 0x06, 0x07, 0x0a, 0x0b, 0x0d, 0x0e, 0x0f, 0x10, 0x11, 0x12, 0x13, 0x15): pass
        else: return o + 0x40
    return end


def used_ranges(rom, b, sp, ev):
    used = []
    def mark(o, e): used.append((o, e))
    scenes, cbs, rng = read_mapscripts(rom, b, sp)
    mark(*rng); mark(*ev['range'])
    starts = [r16(s, 0) for s in scenes] + [r16(c, 1) for c in cbs]
    for c in ev['coords']: starts.append(c[4] | c[5] << 8)
    for g in ev['bgs']:
        p = g[3] | g[4] << 8; f = g[2]
        if f <= 4: starts.append(p)
        elif f in (5, 6): mark(fo(b, p), fo(b, p) + 4); starts.append(r16(rom, fo(b, p) + 2))
        else: mark(fo(b, p), fo(b, p) + 8)
    texts = []
    for obj in ev['objects']:
        typ = obj[7] & 0x0f; p = obj[9] | obj[10] << 8
        if not p or not (0x4000 <= p < 0x8000): continue
        if typ == 0: starts.append(p)
        elif typ == 2:
            o = fo(b, p); mark(o, o + 12)
            texts += [r16(rom, o + 4), r16(rom, o + 6), r16(rom, o + 8)]; starts.append(r16(rom, o + 10))
        else: mark(fo(b, p), fo(b, p) + 16)
    seen, refs = set(), {}
    for a in starts:
        if 0x4000 <= a < 0x8000: cscript.walk(rom, b, a, seen, refs)
    assert not refs.get('bad'), refs.get('bad')
    for (bb, a) in seen:
        if bb != b: continue
        op, name, args, ln, end = cscript.decode(rom, bb, a); mark(fo(bb, a), fo(bb, a) + ln)
    for f, items in refs.items():
        for (v, p, bb) in items:
            if bb != b or not isinstance(v, int): continue
            if f == 't': texts.append(v)
            elif f == 'm':
                o = fo(b, v); e = o
                while rom[e] != 0x47 and e < o + 64: e += 1
                mark(o, e + 1)
            elif f in ('R', 'U', 'N'): mark(fo(b, v), fo(b, v) + 48)
    for t in texts:
        if 0x4000 <= t < 0x8000: mark(fo(b, t), text_extent(rom, b, t))
    return used


def find_gap(used, b, need):
    lo, hi = fo(b, 0x4000), fo(b, 0x8000)
    occ = bytearray(hi - lo)
    for s, e in used:
        for i in range(max(s - 8, lo), min(e + 8, hi)): occ[i - lo] = 1
    run = 0
    for i in range(len(occ)):
        run = run + 1 if not occ[i] else 0
        if run >= need: return lo + i - need + 1
    raise Exception('空きが ない %02X' % b)


def bfs(cg, block, start, goals):
    Hh, W = len(cg), len(cg[0])
    q = collections.deque([start]); prev = {start: None}
    while q:
        p = q.popleft()
        if p in goals:
            goal = p; out = []
            while prev[p]: d, p = prev[p]; out.append(d)
            return out[::-1], goal
        for d, (dy, dx) in DV.items():
            n = (p[0] + dy, p[1] + dx)
            if n in prev or not (0 <= n[0] < Hh and 0 <= n[1] < W): continue
            if cg[n[0]][n[1]] not in PASS or n in block: continue
            prev[n] = (d, p); q.append(n)
    return None, None


def _end(start, path):
    y, x = start
    for d in path: y += DV[d][0]; x += DV[d][1]
    return (y, x)


def txt(s):
    """文を rgbasm の db に（<P>＝名前 $52・<L>＝$4F・<PARA>＝$51・<CONT>＝$55、さいごに $57）"""
    out = []
    for p in re.split(r'(<P>|<L>|<PARA>|<CONT>)', s):
        if not p: continue
        out.append({'<P>': '$52', '<L>': '$4f', '<PARA>': '$51', '<CONT>': '$55'}.get(p, '"%s"' % p))
    return '\tdb $00, ' + ', '.join(out) + ', $57'


# 第135弾：タマムシデパート（フック：$68 の 場所, 確かめる 長さ, 元の バイト）
DEPT_HOOKS = [(0x6803, 4, bytes([0x93, 0x00, 0x18, 0x00])),               # 2F：pokemart MART_CELADON_2F_2
              (0x681A, 5, bytes([0x4C, 0x14, 0x6C, 0x54, 0x9D])),         # 3F：writetext → わざマシン18
              (0x69FB, 6, bytes([0x4C, 0x58, 0x70, 0x53, 0x20, 0x2E])),   # 屋上：おいしいみず
              (0x6A1C, 6, bytes([0x4C, 0xC0, 0x70, 0x53, 0x20, 0x2F])),   # サイコソーダ
              (0x6A3D, 6, bytes([0x4C, 0x27, 0x71, 0x53, 0x20, 0x30]))]   # ミックスオレ
DEPT_TEACH = (('MEGA_PUNCH', 'メガトンパンチ', 3000), ('RAZOR_WIND', 'かまいたち', 2000), ('MEGA_KICK', 'メガトンキック', 3000),
              ('HORN_DRILL', 'つのドリル', 2000), ('TAKE_DOWN', 'とっしん', 3000), ('SUBMISSION', 'じごくぐるま', 3000),
              ('REFLECT', 'リフレクター', 1000), ('EGG_BOMB', 'タマゴばくだん', 2000))
DEPT_DRINKS = ((0x2E, 0x9C9, 'おいしいみず', 'ごちそう　さま！', 'ICE_BEAM', 'れいとうビーム', 'こおらせる'),
               (0x2F, 0x9CA, 'サイコソーダ', 'ごちそうさま！', 'ROCK_SLIDE', 'いわなだれ', 'ひるませる'),
               (0x30, 0x9CB, 'ミックスオレ', 'ごちそうさま！', 'TRI_ATTACK', 'トライアタック', 'まひ　させる'))


def rtxt(s, end=0x57):
    """文を そのままの バイトに（<P> $52・<L> $4F・<PARA> $51・<CONT> $55・<……> $56）"""
    from jptext import enc
    out = bytearray([0])
    for p in re.split(r'(<P>|<L>|<PARA>|<CONT>|<……>)', s):
        if p: out += {'<P>': b'\x52', '<L>': b'\x4f', '<PARA>': b'\x51', '<CONT>': b'\x55', '<……>': b'\x56'}.get(p) or enc(p)
    out.append(end)
    return '\tdb ' + ', '.join('$%02x' % x for x in out)


def menu(lab, items):
    from jptext import enc
    w = max(len(enc(x)) for x in items) + 2
    out = ['%s:' % lab, '\tdb $40, 0, 0, %d, %d' % (2 * len(items) + 1, w), '\tdw %s_d' % lab, '\tdb 1', '%s_d:' % lab,
           '\tdb $80, %d' % len(items)]
    for x in items: out.append('\tdb ' + ', '.join('$%02x' % c for c in enc(x) + b'\x50'))
    return '\n'.join(out)


def dept_asm():
    S = ['KT_Dept2F:', '\twritetext KD_hi', 'KD_top:', '\tloadmenu KD_m_top\n\tverticalmenu\n\tclosewindow',
         '\tifequal 1, KD_buy\n\tifequal 2, KD_teach\n\tsjump KD_bye',
         'KD_buy:\n\tpokemart 0, 24\n\tclosetext\n\tend',
         'KD_teach:\n\twritetext KD_which',
         'KD_p1:\n\tloadmenu KD_m_p1\n\tverticalmenu\n\tclosewindow']
    for k in range(4): S.append('\tifequal %d, KD_mv%d' % (k + 1, k))
    S.append('\tifequal 5, KD_p2\n\tsjump KD_bye')
    S.append('KD_p2:\n\tloadmenu KD_m_p2\n\tverticalmenu\n\tclosewindow')
    for k in range(4): S.append('\tifequal %d, KD_mv%d' % (k + 1, k + 4))
    S.append('\tifequal 5, KD_p1\n\tsjump KD_bye')
    T = []
    for k, (mv, nm, pr) in enumerate(DEPT_TEACH):
        S.append('KD_mv%d:\n\twritetext KD_pr%d\n\tyesorno\n\tiffalse KD_bye' % (k, k))
        S.append('\tcheckmoney YOUR_MONEY, %d\n\tifequal HAVE_LESS, KD_poor' % pr)
        S.append('\tsetval %s\n\tcallasm KT_MoveTutor\n\tifnotequal 0, KD_bye' % mv)
        S.append('\ttakemoney YOUR_MONEY, %d\n\tsjump KD_thx' % pr)
        T.append('KD_pr%d:\n%s' % (k, rtxt('%sは　%d円です<L>おしえて　もらいますか？' % (nm, pr))))
    S.append('KD_poor:\n\twritetext KD_poor_t\n\twaitbutton\n\tclosetext\n\tend')
    S.append('KD_thx:\n\twritetext KD_thx_t\n\twaitbutton\n\tclosetext\n\tend')
    S.append('KD_bye:\n\twritetext KD_bye_t\n\twaitbutton\n\tclosetext\n\tend')
    T.append('KD_hi:\n' + rtxt('いらっしゃいませ！<L>わざマシン　うりば　です<PARA>わざマシンに　ない　わざは<L>この　ばで　おしえて<CONT>さしあげます！'))
    T.append('KD_which:\n' + rtxt('どの　わざを　おしえて<L>もらいますか？'))
    T.append('KD_poor_t:\n' + rtxt('おかねが　たりない<L>ようですね<……>'))
    T.append('KD_thx_t:\n' + rtxt('まいど　ありがとう<L>ございます！'))
    T.append('KD_bye_t:\n' + rtxt('また　どうぞ！'))
    T.append(menu('KD_m_top', ['わざマシンを　かう', 'わざを　おしえてもらう', 'やめる']))
    T.append(menu('KD_m_p1', [t[1] for t in DEPT_TEACH[:4]] + ['つぎへ']))
    T.append(menu('KD_m_p2', [t[1] for t in DEPT_TEACH[4:]] + ['もどる']))
    # 3F
    S.append('KT_Dept3F:\n\twritetext KD3_a\n\tsetevent $%04X\n\twritetext KD3_q\n\tyesorno\n\tiffalse KD_later' % 0x9C8)
    S.append('\tsetval COUNTER\n\tcallasm KT_MoveTutor\n\tifnotequal 0, KD_later')
    S.append('\twritetext KD3_ok\n\twaitbutton\n\tclosetext\n\tend')
    S.append('KD_later:\n\twritetext KD_later_t\n\twaitbutton\n\tclosetext\n\tend')
    T.append('KD3_a:\n' + rtxt('いらっしゃい！<L>いやあー！<CONT>ポケモン　やっと　おわったよ！<PARA>きみは　まだ　なの？<L>それじゃあ'
                               '<CONT>いい　わざを　おしえて　あげよう<PARA>てんいんの　プレゼント　だけに<L>その　わざは<……><CONT>カウンター！　だよ！'))
    T.append('KD3_q:\n' + rtxt('カウンターを<L>おぼえさせる？'))
    T.append('KD3_ok:\n' + rtxt('それじゃ　がんばってね！'))
    T.append('KD_later_t:\n' + rtxt('そうか<……><PARA>おぼえさせたく　なったら<L>いつでも　はなしかけてね！'))
    # 屋上
    for k, (it, fl, dn, gs, mv, nm, eff) in enumerate(DEPT_DRINKS):
        S.append('KT_Girl_%d:\n\twritetext KG%d_y\n\ttakeitem $%02X, 1\n\tsetevent $%04X' % (k, k, it, fl))
        S.append('\twritetext KG%d_q\n\tyesorno\n\tiffalse KG_no' % k)
        S.append('\tsetval %s\n\tcallasm KT_MoveTutor\n\tifnotequal 0, KG_no' % mv)
        S.append('\twritetext KG_ok\n\twaitbutton\n\tclosetext\n\tend')
        T.append('KG%d_y:\n%s' % (k, rtxt('わーい！<PARA>%s　くれるの？<PARA>%s<PARA>おれいに　わたしの　とっておきの<L>わざを　おしえて　あげるね！'
                                          '<PARA>%sは　たまに　あいてを<L>%s　ことが　あるの！' % (dn, gs, nm, eff))))
        T.append('KG%d_q:\n%s' % (k, rtxt('%sを<L>おぼえさせる？' % nm)))
    S.append('KG_no:\n\twritetext KG_no_t\n\twaitbutton\n\tclosetext\n\tend')
    T.append('KG_ok:\n' + rtxt('よかった！<L>たいせつに　してね！'))
    T.append('KG_no_t:\n' + rtxt('えー<……><PARA>おぼえさせたく　なったら<L>また　はなしかけてね！'))
    return '\n'.join(S + T)


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    assert not any(rom[fo(CODE_BANK, 0x4000):fo(CODE_BANK, 0x8000)])
    assert rom[PREDEF_CANLEARN:PREDEF_CANLEARN + 3] == bytes([0xBF, 0x59, 0x04])
    learners = red_learners()
    gyms = []
    for gi, (G, M, leader, badge, mv, mname, nb, addpos) in enumerate(GYMS):
        assert not any(rom[fo(nb, 0x4000):fo(nb, 0x8000)])
        h, ao = header(rom, G, M); b = rom[ao + 6]; sp = r16(rom, ao + 7); ep = r16(rom, ao + 9)
        ev = read_events(rom, b, ep); cg = grid(rom, G, M)
        scenes, cbs, _ = read_mapscripts(rom, b, sp)
        gidx = [i for i, o in enumerate(ev['objects']) if o[0] == GUIDE_SPRITE]
        orig = None
        if addpos:
            assert not gidx
            _, va = header(rom, 12, 11)
            tmpl = [o for o in read_events(rom, rom[va + 6], r16(rom, va + 9))['objects'] if o[0] == GUIDE_SPRITE][0]
            new = bytearray(tmpl); new[1] = addpos[0] + 4; new[2] = addpos[1] + 4; new[9] = new[10] = 0
            new[11] = CELADON_HIDE & 0xFF; new[12] = CELADON_HIDE >> 8
            ev['objects'].append(bytes(new)); gidx = [len(ev['objects']) - 1]
        else:
            assert len(gidx) == 1
            o = ev['objects'][gidx[0]]; p = o[9] | o[10] << 8; q = fo(b, p)
            orig = (rom[q + 1], r16(rom, q + 2)) if rom[q] == 0x04 else (b, p)
        gpos = (ev['objects'][gidx[0]][1] - 4, ev['objects'][gidx[0]][2] - 4)
        gid = gidx[0] + 2                                   # wMapObjects の 1番は 連れ歩き
        block = {(o[1] - 4, o[2] - 4) for o in ev['objects']} - {gpos}
        doors = [(w[0], w[1]) for w in ev['warps']][:2]
        if addpos: doors = []        # 第135弾：タマムシジムの 案内の 人は 出さない（ゲームコーナーの 人が 教える）
        legs = []
        for (dy, dx) in doors:
            t = (dy - 1, dx); assert cg[t[0]][t[1]] in PASS, (G, M, t)
            goals = {}
            for d, (ddy, ddx) in DV.items():
                if d == 'D': continue                          # 扉の 上は さける
                g = (t[0] + ddy, t[1] + ddx)
                if 0 <= g[0] < len(cg) and 0 <= g[1] < len(cg[0]) and cg[g[0]][g[1]] in PASS and g not in block:
                    goals[g] = OPP[d]                          # 案内の 人の 向き（プレイヤーの ほう）
            pth, end = bfs(cg, block | {t}, gpos, set(goals))
            assert pth is not None, (G, M, gpos, t)
            legs.append((t, pth, goals[end]))
        gyms.append(dict(G=G, M=M, leader=leader, badge=badge, mv=mv, mname=mname, nb=nb, b=b, sp=sp, ev=ev,
                         ao=ao, gid=gid, gidx=gidx[0], orig=orig, legs=legs, gpos=gpos, scenes=scenes, cbs=cbs,
                         addpos=addpos))

    # ---- 本体（アセンブリ）
    S = ['INCLUDE "includes.asm"', 'INCLUDE "src/jp_all_silver.inc"', 'INCLUDE "src/charmap_jp.inc"',
         'SECTION "kt table", ROMX[$4000], BANK[$%02X]' % CODE_BANK, '\tdw KT_Wrap']
    for gi, gy in enumerate(gyms):
        S.append('\tdw KT_Guide_%d' % gi)
        for k in range(len(gy['legs'])): S.append('\tdw KT_Leave_%d_%d' % (gi, k))
        if gy['addpos']: S.append('\tdw KT_CeladonCallback')
    for ni in range(len(NPCS)): S.append('\tdw KT_Npc_%d' % ni)
    S.append('\tdw KT_WaterGunBall')                                   # 第128弾：おつきみやま 1F の ボール
    S.append('\tdw KT_TMBall')                                         # 第131弾：カントーの わざマシンの ボール
    S.append('\tdw KT_Dept2F, KT_Dept3F, KT_Girl_0, KT_Girl_1, KT_Girl_2')   # 第135弾：タマムシデパート
    S.append('\tdw KT_G3_teach, KT_MoveTutor')                               # 第135弾：ゲームコーナーの 案内の 人
    S.append('SECTION "kt", ROMX[$4100], BANK[$%02X]' % CODE_BANK)
    S.append(open(os.path.join(H, 'src', 'kantotutor.inc'), encoding='utf-8').read())
    allmv = [g[4] for g in GYMS] + [m for _, t in NPCS for _, m, _ in t] + ['WATER_GUN']
    allmv += [m for _, _, m in TM_BALLS if m not in allmv]
    allmv += [m for m in ('DRAGON_RAGE', 'SUBSTITUTE') if m not in allmv]      # 第143弾：ゲームコーナーの 景品
    S.append('KT_RedTable:')
    for k, m in enumerate(allmv): S.append('\tdb %s\n\tdw KT_RedList_%d' % (m, k))
    S.append('\tdb 0')
    for k, m in enumerate(allmv):
        S.append('KT_RedList_%d:\n\tdb %s, $ff' % (k, ', '.join(str(x) for x in learners[m])))
    # ジム
    for gi, gy in enumerate(gyms):
        fl = CALLED + gi; G = 'KT_G%d_' % gi
        S.append('%steach:' % G)
        S.append('\tyesorno\n\tiffalse .no\n\tsetval %s\n\tcallasm KT_MoveTutor\n\tifequal 0, .ok' % gy['mv'])
        S.append('.no\n\twritetext %sno\n\twaitbutton\n\tclosetext\n\tend' % G)
        S.append('.ok\n\twritetext %sok\n\twaitbutton\n\tclosetext\n\tend' % G)
        S.append('KT_Guide_%d:' % gi)
        S.append('\tdb checkflag_command\n\tdw $%04X\n\tiffalse .orig' % gy['badge'])
        S.append('\tfaceplayer\n\topentext\n\tdb setevent_command\n\tdw $%04X\n\twritetext %sask2\n\tscall %steach\n\tend' % (fl, G, G))
        if gy['orig']: S.append('.orig\n\tdb farsjump_command\n\tdb $%02X\n\tdw $%04X' % gy['orig'])
        else: S.append('.orig\n\tend')
        for k, (t, pth, gface) in enumerate(gy['legs']):
            S.append('KT_Leave_%d_%d:' % (gi, k))
            S.append('\tdb checkflag_command\n\tdw $%04X\n\tiffalse .x' % gy['badge'])
            S.append('\tdb checkevent_command\n\tdw $%04X\n\tiftrue .x' % fl)
            S.append('\topentext\n\twritetext %scall\n\twaitbutton\n\tclosetext' % G)
            if pth: S.append('\tapplymovement %d, .m' % gy['gid'])
            S.append('\tturnobject %d, %s\n\tturnobject PLAYER, %s' % (gy['gid'], DIRN[gface], DIRN[OPP[gface]]))
            S.append('\tdb setevent_command\n\tdw $%04X' % fl)
            S.append('\topentext\n\twritetext %sask1\n\tscall %steach' % (G, G))
            if pth: S.append('\tapplymovement %d, .b' % gy['gid'])
            S.append('.x\n\tend')
            if pth:
                S.append('.m\n' + '\n'.join('\tstep %s' % DIRN[d] for d in pth) + '\n\tstep_end')
                S.append('.b\n' + '\n'.join('\tstep %s' % DIRN[OPP[d]] for d in reversed(pth)) + '\n\tstep_end')
        if gy['addpos']:
            S.append('KT_CeladonCallback:')
            S.append('\tdb setevent_command\n\tdw $%04X\n\tendcallback' % CELADON_HIDE)
        S.append('%scall:\n%s' % (G, txt('<P>！　ちょっと　まって！')))
        S.append('%sask1:\n%s' % (G, txt(gy['leader'] + 'に　かった　おいわいに<L>わざを　ひとつ　おしえて　あげよう！<PARA>'
                                         + gy['mname'] + 'を<L>おぼえさせるかい？')))
        S.append('%sask2:\n%s' % (G, txt('みらいの　チャンピオン！<L>' + gy['mname'] + 'を　おぼえさせるかい？')))
        S.append('%sok:\n%s' % (G, txt('これで　' + gy['mname'] + 'も<L>ばっちりだ！<PARA>また　いつでも<L>おしえて　あげるからな！')))
        S.append('%sno:\n%s' % (G, txt('そうか……<PARA>おぼえさせたく　なったら<L>いつでも　はなしかけてくれ！')))
    # ジム以外
    npc_heads = []
    for ni, ((ob, oa), teach) in enumerate(NPCS):
        q = fo(ob, oa)
        assert rom[q:q + 2] == bytes([0x6A, 0x47]), (hex(ob), hex(oa), rom[q:q + 6].hex())
        n = {0x31: 5, 0x21: 4}[rom[q + 2]]; head = bytes(rom[q + 2:q + n])
        if rom[q + 2] == 0x31: assert r16(rom, q + 3) == teach[0][0], (hex(oa), hex(r16(rom, q + 3)))
        npc_heads.append((q, n))
        N = 'KT_N%d_' % ni; L = 'KT_Npc_%d' % ni
        S.append(L + ':')
        if len(teach) == 1:
            fl, mv, nm = teach[0]
            S.append('\tdb checkevent_command\n\tdw $%04X\n\tiffalse .orig' % fl)
            S.append('\tfaceplayer\n\topentext\n\twritetext %sask\n\tyesorno\n\tiffalse .no' % N)
            S.append('\tsetval %s\n\tcallasm KT_MoveTutor\n\tifequal 0, .ok' % mv)
            S.append('.no\n\twritetext %sno\n\twaitbutton\n\tclosetext\n\tend' % N)
            S.append('.ok\n\twritetext %sok\n\twaitbutton\n\tclosetext\n\tend' % N)
            S.append('.orig\n\tfaceplayer\n\topentext\n\tdb ' + ', '.join('$%02X' % x for x in head))
            S.append('\tdb farsjump_command\n\tdb $%02X\n\tdw $%04X' % (ob, oa + n))
            S.append('%sask:\n%s' % (N, txt(nm + 'を<L>おしえて　あげようか？')))
            S.append('%sok:\n%s' % (N, txt('これで　' + nm + 'も<L>ばっちりだね！<PARA>また　いつでも<L>おしえて　あげるよ！')))
            S.append('%sno:\n%s' % (N, txt('そうか……<PARA>おぼえさせたく　なったら<L>いつでも　はなしかけてね！')))
        else:
            for fl, mv, nm in teach: S.append('\tdb checkevent_command\n\tdw $%04X\n\tiftrue .any' % fl)
            S.append('\tsjump .orig')
            S.append('.any\n\tfaceplayer\n\topentext\n\twritetext %sask\n\tyesorno\n\tiffalse .orig2' % N)
            for k, (fl, mv, nm) in enumerate(teach):
                S.append('\tdb checkevent_command\n\tdw $%04X\n\tiffalse .n%d' % (fl, k))
                S.append('\twritetext %sq%d\n\tyesorno\n\tiffalse .n%d' % (N, k, k))
                S.append('\tsetval %s\n\tcallasm KT_MoveTutor' % mv)
                S.append('.n%d' % k)
            S.append('\twritetext %sbye\n\twaitbutton\n\tclosetext\n\tend' % N)
            S.append('.orig\n\tfaceplayer\n\topentext\n.orig2\n\tdb ' + ', '.join('$%02X' % x for x in head))
            S.append('\tdb farsjump_command\n\tdb $%02X\n\tdw $%04X' % (ob, oa + n))
            S.append('%sask:\n%s' % (N, txt('わざマシンの　わざを<L>おしえて　あげようか？')))
            S.append('%sbye:\n%s' % (N, txt('また　いつでも<L>おしえて　あげるね！')))
            for k, (fl, mv, nm) in enumerate(teach): S.append('%sq%d:\n%s' % (N, k, txt(nm + 'を<L>おぼえさせる？')))
    # 第128弾：おつきみやま 1F (5,32) の ボール（赤の わざマシン12）。拾うと みずでっぽうを 教える。教えたら ボールは 消え、
    # いいえ・やめたら のこる（phase_zzzzzz_k128 が ボールを この スクリプトに つなぐ）
    S.append('KT_WaterGunBall:')
    S.append('\topentext\n\twritetext KT_WG_find\n\tyesorno\n\tiffalse .no')
    S.append('\tsetval WATER_GUN\n\tcallasm KT_MoveTutor\n\tifequal 0, .ok')
    S.append('.no\n\twritetext KT_WG_keep\n\twaitbutton\n\tclosetext\n\tend')
    S.append('.ok\n\tclosetext\n\tdb setevent_command\n\tdw $%04X\n\tdisappear LAST_TALKED\n\tend' % TM12_BALL_FLAG)
    S.append('KT_WG_find:\n%s' % txt('<P>は　わざマシンを　みつけた！<PARA>なかには　みずでっぽうが<L>はいっている！<PARA>'
                                       'みずでっぽうを<L>おぼえさせますか？'))
    S.append('KT_WG_keep:\n%s' % txt('<P>は　わざマシンを<L>そのまま　のこしておいた'))
    # 第131弾：カントーの わざマシンの ボール（FindItemInBallScript の はじめ 4バイトから くる）。
    # マップと ボールの 道具が 表に あれば 赤の わざを 教える（いいえ・やめたら ボールは のこる）。なければ 元の 処理へ。
    S.append('KT_TMBall:')
    S.append('\tcallasm KT_TMLookup\n\tiftrue .tm')
    S.append('\tdb callasm_command, $%02X\n\tdw $%04X' % (FIND_BALL[0], 0x6541))
    S.append('\tdb farsjump_command, $%02X\n\tdw $%04X' % (FIND_BALL[0], FIND_BALL[1] + 4))
    S.append('.tm\n\topentext\n\twritetext KT_TM_find\n\tyesorno\n\tiffalse .no')
    S.append('\tcallasm KT_TMLookup\n\tcallasm KT_MoveTutor\n\tifequal 0, .ok')
    S.append('.no\n\twritetext KT_WG_keep\n\twaitbutton\n\tclosetext\n\tend')
    S.append('.ok\n\tclosetext\n\tdisappear LAST_TALKED\n\tend')
    S.append('''KT_TMLookup:
	ld a, [wMapGroup]
	ld b, a
	ld a, [wMapNumber]
	ld c, a
	ld a, [wItemBallItemID]
	ld d, a
	ld hl, KT_TMTable
.lp
	ld a, [hli]
	and a
	jr z, .none
	cp b
	jr nz, .s3
	ld a, [hli]
	cp c
	jr nz, .s2
	ld a, [hli]
	cp d
	jr nz, .s1
	ld a, [hl]
	ld [wScriptVar], a
	ld [wNamedObjectIndex], a
	jp J_GetMoveName
.s3
	inc hl
.s2
	inc hl
.s1
	inc hl
	jr .lp
.none
	xor a
	ld [wScriptVar], a
	ret''')
    S.append('KT_TMTable:')
    for (gm, it, mv) in TM_BALLS: S.append('\tdb %d, %d, $%02X, %s' % (gm[0], gm[1], it, mv))
    S.append('\tdb 0')
    S.append('KT_TM_find:\n\tdb $00, $52, "は　わざマシンを　みつけた！", $51, "なかには　", $50, $01\n\tdw wStringBuffer1\n'
             '\tdb $00, "が", $4f, "はいっている！", $51, $50, $01\n\tdw wStringBuffer1\n\tdb $00, "を", $4f, "おぼえさせますか？", $57')
    # 第135弾：タマムシデパート。2F の 店員は わざマシン32 だけ 売り、残りの 赤の わざは その場で 教える（覚えた ときだけ 払う）。
    # 3F の 店員は わざマシン18 を 渡さず カウンターを 教える。屋上の 女の子は 飲み物の おれいに 赤の わざを 教える。
    S.append(dept_asm())
    asmpatch.overlay(rom, '\n'.join(S) + '\n', inc=[os.path.join(KIT, 'pokegold'), KIT], cwd=KIT)

    # ---- 表を 読む
    t = [fo(CODE_BANK, 0x4000)]
    def nxt():
        v = r16(rom, t[0]); t[0] += 2; return v
    wrap = nxt()
    rom[PREDEF_CANLEARN:PREDEF_CANLEARN + 3] = bytes([wrap & 0xFF, wrap >> 8, CODE_BANK])
    for gi, gy in enumerate(gyms):
        b, nb, ev = gy['b'], gy['nb'], gy['ev']
        guide_a = nxt(); leave_a = [nxt() for _ in gy['legs']]; cb_a = nxt() if gy['addpos'] else None
        rom[fo(nb, 0x4000):fo(nb, 0x8000)] = rom[fo(b, 0x4000):fo(b, 0x8000)]
        used = [(s0 + (nb - b) * 0x4000, e0 + (nb - b) * 0x4000) for s0, e0 in used_ranges(rom, b, gy['sp'], ev)]
        stubs = 4 * (1 + len(leave_a) + (1 if cb_a else 0))
        hdr_size = 2 + 4 * len(gy['scenes']) + 3 * (len(gy['cbs']) + (1 if cb_a else 0))
        size = stubs + hdr_size + len(build_events(ev)) + 8 * len(leave_a)
        o = find_gap(used, nb, size + 16) + 8
        st = 0x4000 + o - fo(nb, 0x4000)
        code = bytearray(bytes([0x04, CODE_BANK, guide_a & 0xFF, guide_a >> 8]))
        for la in leave_a: code += bytes([0x04, CODE_BANK, la & 0xFF, la >> 8])
        cbs = list(gy['cbs'])
        if cb_a:
            ca = st + len(code); code += bytes([0x04, CODE_BANK, cb_a & 0xFF, cb_a >> 8])
            cbs.append(bytes([2, ca & 0xFF, ca >> 8]))           # MAPCALLBACK_OBJECTS
        obj = bytearray(ev['objects'][gy['gidx']]); obj[9] = st & 0xFF; obj[10] = st >> 8
        ev['objects'][gy['gidx']] = bytes(obj)
        for k, (tt, pth, gface) in enumerate(gy['legs']):
            sa = st + 4 * (k + 1)
            ev['coords'].append(bytes([0xFF, tt[0], tt[1], 0, sa & 0xFF, sa >> 8, 0, 0]))
        hdr = bytes([len(gy['scenes'])]) + b''.join(gy['scenes']) + bytes([len(cbs)]) + b''.join(cbs)
        ha = st + len(code); code += hdr
        evd = build_events(ev); ea = st + len(code); code += evd
        assert len(code) <= size
        rom[o:o + len(code)] = code
        rom[gy['ao'] + 6] = nb
        rom[gy['ao'] + 7] = ha & 0xFF; rom[gy['ao'] + 8] = ha >> 8
        rom[gy['ao'] + 9] = ea & 0xFF; rom[gy['ao'] + 10] = ea >> 8
        log.append('%d:%d %s %s → 写し $%02X（見出し $%04X・イベント $%04X）案内 %d番 %s 扉の 前 %s' % (
            gy['G'], gy['M'], gy['leader'], gy['mname'], nb, ha, ea, gy['gid'], gy['gpos'],
            ['%s %s' % (tt, ''.join(p) or '-') for tt, p, f in gy['legs']]))
    for ni, ((ob, oa), teach) in enumerate(NPCS):
        na = nxt(); q, n = npc_heads[ni]
        rom[q:q + 4] = bytes([0x04, CODE_BANK, na & 0xFF, na >> 8])
        log.append('$%02X:$%04X %s → $%02X:$%04X' % (ob, oa, '・'.join(x[2] for x in teach), CODE_BANK, na))
    ctx['kt_watergun'] = nxt()
    tmb = nxt(); fb, fa = FIND_BALL
    assert rom[fo(fb, fa):fo(fb, fa) + 7] == bytes([0x0E, 0x04, 0x41, 0x65, 0x08, 0x0A, 0x65])
    rom[fo(fb, fa):fo(fb, fa) + 4] = bytes([0x04, CODE_BANK, tmb & 0xFF, tmb >> 8])
    dept = [nxt() for _ in range(5)]
    for (o, n, chk), a in zip(DEPT_HOOKS, dept):
        q = fo(0x68, o); assert rom[q:q + n] == chk, (hex(o), rom[q:q + n].hex())
        rom[q:q + 4] = bytes([0x04, CODE_BANK, a & 0xFF, a >> 8])
    log.append('タマムシデパート 2F・3F・屋上 → $%02X:$%04X〜' % (CODE_BANK, dept[0]))
    ctx['kt_celadon_teach'] = nxt(); ctx['kt_movetutor'] = nxt()
    log.append('カントーの わざマシンの ボール %d こ → $%02X:$%04X（FindItemInBallScript $%02X:$%04X）' % (len(TM_BALLS), CODE_BANK, tmb, fb, fa))
    log.append('おつきみやま 1F の みずでっぽうの ボール → $%02X:$%04X' % (CODE_BANK, ctx['kt_watergun']))
    log.append('CanLearnTMHMMove の predef → $%02X:$%04X（赤の 表 %s）' % (CODE_BANK, wrap,
               {m: len(learners[m]) for m in allmv}))
    return rom
