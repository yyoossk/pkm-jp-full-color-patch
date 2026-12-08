"""第137弾（報告の 直し、クリスタル版 Ver.1.4.6 の 2）を 金へ。
 setup(E)：マップを 移す 前（ポケモンタワー 2F の 座標イベント）。apply(g, log)：組んだ あと。
 金に 当てはまった もの（金で 試して 同じ ことが 起きた もの）：
 ・シオンタウンと ポケモンタワーの 曲：金は 町も 塔も 金銀の シオンの 曲（$0E）→ 赤の Music_Lavender（$0E を 置きかえ）と
   Music_PokemonTower（新しい 曲 $5D、塔の 7つの 階）。キットの gen1audio.py で 金の 音の しくみに なおす。赤の 波形 5 は
   3A:4275 の 波形の 読み出しを MusicEE（使われない 命令 $EE の 所）の WaveSel に かえて 10・11 に 置く。曲の 表に あきが
   ないので PlayMusic の 表引き（3A:4B39）を 3A:7FF1 の 小さな 所に かえ、$5D は MusicEE の のこりの 3バイトを 引く。
 ・ポケモンタワー 2F の ライバル：話しかけた ときだけ → (15,5)・(14,6) に 来ると 向き合って 戦う、戦いの あと 赤のように 歩いて 去る。
 ・かくとう道場の ボール：からておうに 勝つ 前でも もらえた → 勝つ まで「からておうに　かたないと／もらえない　みたいだ！」。
   図鑑の ページが 上だけ（見ただけの ページ）→ 見せる 間だけ「つかまえた」を 立てて 全部 見せる（あとで もとに もどす）。
 ・マサキの パソコンの「ポケモンを つれていく」：手持ち→手持ち・あずけた→手持ち で つれあるきの ポケモンが ずれた → 動かす 前の
   番号から 直す（キットの p137_party と 同じ）。
 ・リュックの SELECT の 並べかえ：あいだを ずらす 入れかえ → 2つを 取りかえる（キットの p137_bag と 同じ）。
 ・つれあるきの 横向きの 目の 白・しっぽと 体の あいだの すきま、ギャラドスの 手持ちの アイコン（キットの p137_icons と 同じ）。
 ・矢印の パネル（ロケット団の アジト B2F/B3F・トキワジム）：1マスごとの turn_head で とまって がたつく → turn_in で 回りながら
   すべる（gold_p135.spinners）、回る 動きの 向きは hVBlankCounter から（01:4518）。
 金に 当てはまらない もの：旅館の ベンチの こども（金は 第135弾で タイルセットの 色の 表で パレット 4、朝・昼・夜とも 色が つく）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c2g
from gold_p135 import S, fo, w16, r16, T, chain
from gen1audio import Song

NB = None
LOG = []
FC = '/home/claude/work/ref/akafc/akafc.gbc'

# ---------------------------------------------------------------- 曲
MUSIC_TABLE = 0x506E
MUS_LAVENDER, MUS_TOWER = 0x0E, 0x5D
RED1_HEADERS, RED3_HEADERS = 0x6F2E, 0x6EBF
RED_LAVENDER, RED_TOWER = 0xD4, 0xF0
WAVE_LD, WAVES = 0x4275, 0x4DB2
MUSIC_EE, MUSIC_EE_LEN = 0x483E, 0x35
RED_WAVE0 = {0x02: 0x72A1, 0x1F: 0x7232}
WAVE_ID = {0x02: 10, 0x1F: 11}
PLAY_LOOKUP, STUB = 0x4B39, 0x7FF1
GMGP = 0x94000 + 0x40ED - 0x4000


def music(g, log):
    F = open(FC, 'rb').read()
    o = fo(0x3A, WAVE_LD); assert g[o:o + 4] == bytes([0x11, WAVES & 0xFF, WAVES >> 8, 0x19]), g[o:o + 4].hex()
    e = fo(0x3A, MUSIC_EE); assert g[e:e + 6] == bytes.fromhex('fa99c1e6035f'), g[e:e + 6].hex()
    cw = MUSIC_EE + 15
    code = bytes([0x7D, 0xFE, 0xA0, 0x30, 0x05, 0x11, WAVES & 0xFF, WAVES >> 8, 0x19, 0xC9,
                  0x11, (cw - 0xA0) & 0xFF, (cw - 0xA0) >> 8, 0x19, 0xC9])
    data = b''
    for b in (0x02, 0x1F):
        w = b * 0x4000 + RED_WAVE0[b] - 0x4000
        assert F[w:w + 8] == bytes([0x02, 0x46, 0x8A, 0xCE, 0xFF, 0xFE, 0xED, 0xDC])
        data += F[w + 80:w + 96]
    blob = code + data; entry = MUSIC_EE + len(blob)
    assert len(blob) + 3 <= MUSIC_EE_LEN
    g[e:e + MUSIC_EE_LEN] = blob + bytes(MUSIC_EE_LEN - len(blob))
    g[o:o + 4] = bytes([0xCD, MUSIC_EE & 0xFF, MUSIC_EE >> 8, 0x00])
    # 曲の 表引き：$5D は entry（MusicEE の のこり）
    p = fo(0x3A, PLAY_LOOKUP); assert g[p:p + 7] == bytes.fromhex('216e501919192a'), g[p:p + 7].hex()
    s = fo(0x3A, STUB); assert not any(g[s:s + 14]) and g[s - 1] == 0xC9
    g[s:s + 14] = bytes([0x21, 0x6E, 0x50, 0x19, 0x19, 0x19, 0x7B, 0xFE, MUS_TOWER, 0xD8, 0x21, entry & 0xFF, entry >> 8, 0xC9])
    g[p:p + 6] = bytes([0xCD, STUB & 0xFF, STUB >> 8, 0, 0, 0])
    songs = [(MUS_LAVENDER, 'Music_Lavender', Song(F, 0x02, RED1_HEADERS + 3 * RED_LAVENDER, {7: 7}, 0), 0x02),
             (MUS_TOWER, 'Music_PokemonTower', Song(F, 0x1F, RED3_HEADERS + 3 * RED_TOWER, {}, 0), 0x1F)]
    a = 0x4400
    for mid, name, sg, b in songs:
        n = 0
        for k, (ch, raw, kind) in list(sg.ins.items()):
            if ch == 2 and kind == 'notetype' and raw[1] & 15 == 5:
                sg.ins[k] = (ch, bytes([raw[0], raw[1] & 0xF0 | WAVE_ID[b]]) + raw[2:], kind); n += 1
        h, d = sg.build(a)
        q = fo(NB, a); assert a + len(d) <= 0x8000 and not any(g[q:q + len(d)])
        g[q:q + len(d)] = d
        if mid == MUS_TOWER: t = fo(0x3A, entry)
        else: t = fo(0x3A, MUSIC_TABLE) + 3 * mid
        g[t:t + 3] = bytes([NB]) + w16(h)
        log.append('%s：曲 $%02X（%02X:%04X、%d バイト、波形 5 → %d が %d か所）' % (name, mid, NB, h, len(d), WAVE_ID[b], n))
        a += len(d) + 1
    p = r16(g, GMGP + 2 * 25); hd = fo(0x25, p)
    for m in range(14, 21):
        o = hd + 9 * (m - 1); assert g[o + 6] == MUS_LAVENDER, (m, g[o:o + 9].hex()); g[o + 6] = MUS_TOWER
    log.append("波形 10・11 = 赤の バンク 2・1F の 波形 5（3A:%04X）、曲 $5D は 3A:%04X → 3A:%04X、ポケモンタワー 1F〜7F（26:14〜20）は 曲 $5D"
               % (MUSIC_EE, STUB, entry))


# ---------------------------------------------------------------- ポケモンタワー 2F
RIVAL_OBJ, RIVAL_FLAG = 2, 0x05CC
W_X = 0xD9C9
C1, C2, AFT = 0x4000, 0x4020, 0x4040
STEP = {'D': 0x0C, 'U': 0x0D, 'L': 0x0E, 'R': 0x0F}


def tower_setup():
    def f(E_, gb, alloc, grom, coords, objs, cbs):
        for (x, y, adr) in ((15, 5, C1), (14, 6, C2)):
            sc = alloc(4, gb); grom[fo(gb, sc):fo(gb, sc) + 4] = bytes([0x04, NB]) + w16(adr)
            coords.append(bytes([0xFF, y, x, 0]) + w16(sc) + b'\0\0')
        LOG.append('ポケモンタワー 2F：(15,5)・(14,6) に ライバルの 座標イベント（%02X）' % gb)
    chain('G26_015', f)


def tower_apply(g, log):
    tail = bytes([0x6D, RIVAL_OBJ, 0x33, RIVAL_FLAG & 0xFF, RIVAL_FLAG >> 8, 0x81, 0x90])
    hits = []; i = -1
    while True:
        i = g.find(tail, i + 1)
        if i < 0: break
        hits.append(i)
    assert len(hits) == 1, hits
    t = hits[0]; sb = t // 0x4000
    assert g[t - 2:t] == b'\x53\x49', g[t - 8:t + 7].hex()
    # 話しかけた ときの スクリプト：マップの 人の 表から（(14,5) の ライバル）
    hd = fo(0x25, r16(g, GMGP + 2 * 25)) + 9 * 14
    ab = g[hd]; at = fo(ab, r16(g, hd + 3)); scb = g[at + 6]; ev = fo(scb, r16(g, at + 9)) + 2
    o = ev; o += 1 + 5 * g[o]; nc = g[o]; o += 1 + 8 * g[o]; o += 1 + 5 * g[o]; n = g[o]
    assert nc == 2, nc
    obs = [g[o + 1 + 13 * k:o + 14 + 13 * k] for k in range(n)]
    rv = [ob for ob in obs if (ob[2] - 4, ob[1] - 4) == (14, 5)]; assert len(rv) == 1
    talk = r16(rv[0], 9); assert scb == sb and r16(rv[0], 11) == RIVAL_FLAG, (hex(scb), hex(sb), rv[0].hex())
    for lab, base, pdir, rdir in (('c1', C1, 2, 3), ('c2', C2, 1, 0)):
        s = S(base); s.L('s')
        s.op('checkevent', (RIVAL_FLAG,)); s.op('iftrue', 'e')
        s.op('turnobject', 0, pdir); s.op('turnobject', RIVAL_OBJ, rdir)
        s.raw(bytes([0x67, RIVAL_OBJ]))                     # setlasttalked
        s.raw(bytes([0x04, sb]) + w16(talk))                # farsjump 話しかけた ときの スクリプト
        s.L('e'); s.op('end')
        d = s.done(); q = fo(NB, base); assert len(d) <= 0x20 and not any(g[q:q + len(d)]); g[q:q + len(d)] = d
    s = S(AFT)
    s.op('readmem', (W_X,)); s.op('ifequal', 15, 'al')
    s.op('applymovement', RIVAL_OBJ, 'mr'); s.L('back'); s.raw(tail)
    s.L('al'); s.op('applymovement', RIVAL_OBJ, 'ml'); s.raw(tail)
    s.L('ml'); s.raw(bytes(STEP[c] for c in 'DDRRRRDD') + b'\x47')
    s.L('mr'); s.raw(bytes(STEP[c] for c in 'RDDRDDRR') + b'\x47')
    d = s.done(); q = fo(NB, AFT); assert AFT + len(d) <= 0x4400 and not any(g[q:q + len(d)]); g[q:q + len(d)] = d
    g[t:t + 4] = bytes([0x04, NB]) + w16(AFT)
    log.append('ポケモンタワー 2F：ライバルが (15,5)・(14,6) で 来る（%02X:%04X・%04X、話す %02X:%04X）、戦いの あと 歩いて 去る（%02X:%04X）'
               % (NB, C1, C2, sb, talk, NB, AFT))


# ---------------------------------------------------------------- かくとう道場
BEAT_MASTER, GOT_HITMON = 0x9D2, 0x9D3
DEX = (0x99, 0x5661)
W_SCRIPT_VAR, W_DEX_CAUGHT = 0xD165, 0xDB78
H_SCY = 0xD2
DOJO = 0x4100


def dojo(g, log):
    """第138弾：赤の ように まず 図鑑の ページ、からておうに 勝つ 前は「しはんの　だいじな／かくとう　ポケモン　みたいだ」で おわり
     （「とるか？」は 出さない）。ページは 0〜16行目に 描かれ 17行目が 空くので 4ドット 上に よっていた → 出す 間だけ hSCY を -4、
     上に 見える BG の 31行目を 空白に。"""
    s = S(DOJO)
    s.L('notyet'); s.op('jumptext', 't')
    s.L('t'); s.raw(T('しはんの　だいじな<LINE>かくとう　ポケモン　みたいだ'))
    s.L('dex2'); s.raw(bytes([0xFA, W_SCRIPT_VAR & 0xFF, W_SCRIPT_VAR >> 8, 0x3D, 0x4F,
                              0xCB, 0x3F, 0xCB, 0x3F, 0xCB, 0x3F,
                              0x5F, 0x16, 0x00, 0x21, W_DEX_CAUGHT & 0xFF, W_DEX_CAUGHT >> 8, 0x19,
                              0x7E, 0xF5, 0xE5,
                              0x79, 0xE6, 0x07, 0x47, 0x3E, 0x01, 0x04, 0x18, 0x01, 0x87, 0x05, 0x20, 0xFC,
                              0xB6, 0x77, 0xCD]))
    s.fix.append((len(s.b), 'dexc')); s.raw(b'\0\0')
    s.raw(bytes([0xE1, 0xF1, 0x77, 0xC9]))
    # 99:5661 と 同じ こと（SetSeenMon・FadeToMenu・図鑑の ページ 3E:7969・ExitAllMenus）を hSCY -4 で
    o = fo(*DEX); assert g[o:o + 26] == bytes.fromhex('fa65d13dcd3035cdca2bfa65d1ea43d13e3e216979cfcdee2bc9'), g[o:o + 26].hex()
    s.L('dexc'); s.raw(bytes([0xFA, 0x65, 0xD1, 0x3D, 0xCD, 0x30, 0x35, 0xCD, 0xCA, 0x2B,
                              0xF0, H_SCY, 0xF5,
                              0x21, 0xE0, 0x9B, 0x0E, 0x20,
                              0xF0, 0x41, 0xE6, 0x02, 0x20, 0xFA, 0x3E, 0x7F, 0x22, 0x0D, 0x20, 0xF4,
                              0x3E, 0x01, 0xE0, 0x4F, 0x21, 0xE0, 0x9B, 0x0E, 0x20,
                              0xF0, 0x41, 0xE6, 0x02, 0x20, 0xFA, 0xAF, 0x22, 0x0D, 0x20, 0xF5,
                              0xAF, 0xE0, 0x4F,
                              0x3E, 0xFC, 0xE0, H_SCY,
                              0xFA, 0x65, 0xD1, 0xEA, 0x43, 0xD1, 0x3E, 0x3E, 0x21, 0x69, 0x79, 0xCF,
                              0xF1, 0xE0, H_SCY, 0xCD, 0xEE, 0x2B, 0xC9]))
    balls = []; i = -1
    pat = bytes([0x31, GOT_HITMON & 0xFF, GOT_HITMON >> 8, 0x09])
    while True:
        i = g.find(pat, i + 1)
        if i < 0: break
        if g[i + 6:i + 8] == b'\x1b\x65' and g[i + 10:i + 14] == bytes([0x0E, DEX[0]]) + w16(DEX[1]): balls.append(i)
    assert len(balls) == 2, balls
    for k, q in enumerate(balls):
        b = q // 0x4000; a = 0x4000 + q % 0x4000
        greedy = r16(g, q + 4)
        s.L('b%d' % k)
        s.raw(bytes(g[q + 6:q + 10]))                                 # loadmem wScriptVar, ポケモン
        s.raw(bytes([0x0E, NB])); s.fix.append((len(s.b), 'dex2')); s.raw(b'\0\0')   # callasm ページ
        s.op('checkevent', (BEAT_MASTER,)); s.op('iffalse', 'notyet')
        s.op('checkevent', (GOT_HITMON,)); s.op('iffalse', 'c%d' % k)
        s.raw(bytes([0x04, b]) + w16(greedy))
        s.L('c%d' % k); s.raw(bytes([0x04, b]) + w16(a + 14))
    d = s.done(); o = fo(NB, DOJO); assert DOJO + len(d) <= 0x4200 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    for k, q in enumerate(balls):
        g[q:q + 6] = bytes([0x04, NB]) + w16(s.lab['b%d' % k]) + b'\0\0'
    log.append('かくとう道場の ボール：まず 図鑑（「つかまえた」を 立てて 全部、hSCY -4 で まん中 %02X:%04X）、からておうに 勝つ まで %02X:%04X'
               % (NB, s.lab['dexc'], NB, s.lab['notyet']))


# ---------------------------------------------------------------- マサキの パソコン（つれあるきの 番号）
PC_B = 0x38
BOX_TO_PARTY, PARTY_TO_PARTY = 0x7A2E, 0x7A35
COPY_FROM_BOX, COPY_FROM_PARTY, CHECK_TRIVIAL, COPY_TO_PARTY = 0x7A61, 0x7AC7, 0x7A3F, 0x7AF7
W_FW_SLOT = 0xD780
W_CUR, W_SCR, W_BCUR, W_BSCR = 0xCA2B, 0xCA2A, 0xCA30, 0xCA2F
PC_CODE = 0x4200


def party(g, log):
    def far(b, a): return bytes([0x3E, b, 0x21, a & 0xFF, a >> 8, 0xCF])
    def lda(a): return bytes([0xFA, a & 0xFF, a >> 8])
    def sta(a): return bytes([0xEA, a & 0xFF, a >> 8])
    def ldhl(a): return bytes([0x21, a & 0xFF, a >> 8])
    tail = bytes([0xF1, 0xFE, 0xFF, 0xC8, 0xA7, 0x28, 0x01, 0x3D, 0x4F])
    o1, o2 = fo(PC_B, BOX_TO_PARTY), fo(PC_B, PARTY_TO_PARTY)
    assert g[o1:o1 + 7] == bytes([0xCD, 0x61, 0x7A, 0xCD, 0xF7, 0x7A, 0xC9]), g[o1:o1 + 7].hex()
    assert g[o2:o2 + 10] == bytes([0xCD, 0xC7, 0x7A, 0xCD, 0x3F, 0x7A, 0xCD, 0xF7, 0x7A, 0xC9]), g[o2:o2 + 10].hex()
    # 金の つれあるきの 番号（Fw_Index：0 = 先頭、1〜6、$FF = いない）
    assert g[fo(0x79, 0x41AF):fo(0x79, 0x41AF) + 11] == bytes.fromhex('fae8d9a737c8fa80d7feff'), 'Fw_Index'
    p = bytearray()
    p += lda(W_FW_SLOT) + b'\xF5'
    p += far(PC_B, COPY_FROM_PARTY) + far(PC_B, CHECK_TRIVIAL) + far(PC_B, COPY_TO_PARTY)
    p += tail
    p += lda(W_BCUR) + ldhl(W_BSCR) + bytes([0x86, 0x47])
    p += lda(W_CUR) + ldhl(W_SCR) + bytes([0x86, 0x5F])
    p += bytes([0x79, 0xB8, 0x20, 0x03, 0x7B, 0x18, 0x09])
    p += bytes([0x38, 0x01, 0x3D])
    p += bytes([0xBB, 0x38, 0x01, 0x3C])
    p += bytes([0x3C]) + sta(W_FW_SLOT) + b'\xC9'
    i_jr = p.index(bytes([0x7B, 0x18, 0x09])) + 2
    p[i_jr] = (len(p) - 5) - (i_jr + 1)
    q = bytearray()
    q += lda(W_FW_SLOT) + b'\xF5'
    q += far(PC_B, COPY_FROM_BOX) + far(PC_B, COPY_TO_PARTY)
    q += tail
    q += lda(W_CUR) + ldhl(W_SCR) + bytes([0x86, 0x5F])
    q += bytes([0x79, 0xBB, 0x38, 0x01, 0x3C])
    q += bytes([0x3C]) + sta(W_FW_SLOT) + b'\xC9'
    p2p, b2p = PC_CODE, PC_CODE + len(p)
    code = bytes(p) + bytes(q); o = fo(NB, PC_CODE); assert not any(g[o:o + len(code)]) and len(code) < 0x100
    g[o:o + len(code)] = code
    g[o1:o1 + 7] = far(NB, b2p) + b'\xC9'
    g[o2:o2 + 10] = far(NB, p2p) + bytes([0xC9, 0, 0, 0])
    log.append('マサキの パソコンの「つれていく」：つれあるきの 番号を 直す（手持ち→手持ち %02X:%04X、あずけた→手持ち %02X:%04X）' % (NB, p2p, NB, b2p))


# ---------------------------------------------------------------- リュックの 並べかえ
BAG_B, SWITCH = 0x09, 0x4842
W_SWITCH, W_CURSOR, GET_NTH = 0xCFCD, 0xCEE2, 0x4992


def bag(g, log):
    s = fo(BAG_B, SWITCH)
    assert g[s:s + 6] == bytes([0xFA, 0xCD, 0xCF, 0xA7, 0x28, 0x2B])
    k = g.index(bytes([0xB9, 0x38]), s, s + 0x40)            # cp c / jr c, .above / jr .below
    assert g[k + 3] == 0x18
    above = k + 3 + g[k + 2]; below = k + 5 + g[k + 4]
    lo, hi = W_SWITCH & 0xFF, W_SWITCH >> 8
    for x in (above, below): assert g[x:x + 4] == bytes([0xFA, lo, hi, 0xCD]), g[x:x + 4].hex()
    code = bytes([0xFA, lo, hi, 0xCD, GET_NTH & 0xFF, GET_NTH >> 8, 0xE5,
                  0xFA, W_CURSOR & 0xFF, W_CURSOR >> 8, 0xCD, GET_NTH & 0xFF, GET_NTH >> 8,
                  0x54, 0x5D, 0xE1,
                  0x1A, 0xF5, 0x7E, 0x12, 0xF1, 0x22, 0x13, 0x0D, 0x20, 0xF6,
                  0xAF, 0xEA, lo, hi, 0xC9])
    assert below < above and len(code) <= above - below
    g[below:below + len(code)] = code
    ba = 0x4000 + below % 0x4000
    g[above:above + 3] = bytes([0xC3, ba & 0xFF, ba >> 8])
    assert g[fo(BAG_B, GET_NTH):fo(BAG_B, GET_NTH) + 1] == b'\xF5'       # push af（ItemSwitch_GetNthItem）
    log.append('リュックの SELECT の 並べかえ：2つを 取りかえる（09:%04X、.above → .below）' % ba)


# ---------------------------------------------------------------- つれあるきの 絵・ギャラドスの アイコン
FW_GFX, FW_MASK = 0x60, 0x67
GYARADOS = 129
MINI_GYARADOS = (0x41, 0x4100)


def icons(g, log):
    import kit_p137_icons as P
    n_eye = []; n_big = []; Tt = 64
    for idx in range(251):
        o = (FW_GFX + idx // 42) * 0x4000 + (idx % 42) * 384
        m = (FW_MASK + idx // 42) * 0x4000 + (idx % 42) * 384
        gy = idx == GYARADOS
        for f in (range(6) if gy else (1, 2, 4, 5)):
            px = P.unpack(g[o + f * Tt:o + (f + 1) * Tt]); mk = P.unpack(g[m + f * Tt:m + (f + 1) * Tt]); ch = False
            e = []
            if f in (2, 5):
                e = P.eyes(px)
                for x, y in e: px[y][x] = 0; mk[y][x] = 1; ch = True
                if e and idx + 1 not in n_eye: n_eye.append(idx + 1)
            q = [row[:] for row in px]
            for x, y in e: q[y][x] = 1
            out = P.outside(q)
            for c in P.comps(q, 0, out):
                if len(c) >= P.BIG and (gy or any(mk[y][x] for x, y in c)):
                    for x, y in c: mk[y][x] = 0
                    ch = True
                    if idx + 1 not in n_big: n_big.append(idx + 1)
            if ch:
                g[o + f * Tt:o + (f + 1) * Tt] = P.pack(px)
                g[m + f * Tt:m + (f + 1) * Tt] = P.pack([[c & 1 for c in row] for row in mk])
    o = (FW_GFX + GYARADOS // 42) * 0x4000 + (GYARADOS % 42) * 384
    mi = fo(*MINI_GYARADOS); assert g[mi] == 0
    g[mi:mi + Tt] = g[o:o + Tt]; g[mi + Tt:mi + 2 * Tt] = g[o + 3 * Tt:o + 4 * Tt]
    log.append('つれあるきの 横向き：目の 白を すかす（%d しゅるい）、すきま %d 点 以上を すかす（%s）、ギャラドスの アイコン（%02X:%04X）= つれあるきの 正面'
               % (len(n_eye), P.BIG, ', '.join(map(str, n_big)), *MINI_GYARADOS))


# ---------------------------------------------------------------- 回る 動き
SPIN_ACTION = 0x4518
SPIN_OLD = bytes.fromhex('210c00097ee6f05f7e3ce60f57fe04380816007bc610e6305f7ab377cb331600214345197e2108000977c9')
SPIN_NEW = bytes.fromhex('f09d1f1fe6035f1600214345197e2108000977c9')


def spin_action(g, log):
    o = SPIN_ACTION
    assert bytes(g[o:o + len(SPIN_OLD)]) == SPIN_OLD, g[o:o + 43].hex()
    g[o:o + len(SPIN_OLD)] = SPIN_NEW + bytes(len(SPIN_OLD) - len(SPIN_NEW))
    log.append('回る 動き（01:%04X）：向きは hVBlankCounter から' % o)


def setup(E):
    global NB
    NB = E.next_bank; E.next_bank += 1
    tower_setup()
    return NB


def apply(g, log):
    log.extend(LOG)
    music(g, log)
    tower_apply(g, log)
    dojo(g, log)
    party(g, log)
    bag(g, log)
    icons(g, log)
    spin_action(g, log)
