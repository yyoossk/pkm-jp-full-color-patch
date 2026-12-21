"""第144弾（報告の 直し、クリスタル版 Ver.1.4.14）を 金へ。setup(E)：gold_p142 の あと。apply(g, log)：組んだ あと。
 金で 同じ ことが 起きた もの：
 ・シルフカンパニー（MOD の マップ、93）：
   - 11F の サカキ（人 4）：右 (7,12) に いる ときは 向き合ってから 話す（戦いの あとも）。戦いの あとは 暗く なって 消え、明るく もどる。
     もとの スクリプト（座標 (6,13)・(7,12) から 同じ 所）の applymovement を farscall NB、戦いの あとを farsjump NB。
   - 隠し アイテム：5F (12,3) ピーピーエイダー、9F (2,15) まんたんのくすり（フラグ c2g.EV_P144）。
   - 社長室の パソコン：(10,12) を 上向きに 調べると パソコン（special PokemonCenterPC）。
   - 曲：赤の Music_SilphCo → 曲 $5B（金の ゲームボーイプリンターの 曲）、Music_Dungeon1 → 曲 $5A（いかりのみずうみの ロケット団の
     電波の ラジオ）。シルフ 1F〜11F・エレベーター（25:10・26:26〜36）と 無人発電所（7:10）。gold_p137 と 同じく 波形 5 → 11。
 ・人の 多い 部屋（と 外も）で 1歩 17コマ：画面の 行ごとの 割り込み（rSTAT=8）が 演出の ない とき（hLCDCPointer=0）も 毎フレーム 144回。
   金では 外も 17コマ（止めると 16コマ）。LCD の 入口（$0048）で 0 なら rSTAT=0 に して もどる（$041B〜）、VBlank の 最後
   （$0168 の call GameTimer → $0043 → $005B）で rSTAT=8 に もどす（つぎの フレームの 1行目で 0 なら また 止まる）。
 ・リュックから ボールを 投げた あと：状態の 欄（まひ・どく など）の 色と 文字が 消えて いた（_ReturnToBattle_UseBall 09:7692）
   → 状態の 色を もう一度 決め（49 の StatusColor_BattleLayout）、色の 並びと タイルを 送る（WaitBGMap2）。
 ・手持ちの 一覧で 状態を 治した とき：2〜3コマ 状態の 欄が くずれた 文字に なった → 色が 変わる 欄だけ 先に VRAM を 空白 $7F に
   してから ApplyAttrmap（02:7BD6 → NB、asm/partycells_gold.asm）。
 ・セキチクの ラプラス（マップの ポケモン $9C、金の ラプラスの アイコンの 絵 23:6EE3）が 横向き・赤 → 連れ歩きの ラプラスの 正面
   （止まり・歩き）、色は 青（マップの 人の 色を PAL_NPC_BLUE に。_GetSpritePalette で ポケモンの 色を かえると
   ちがう 人の 絵に なった）。
 金に 当てはまらない：ものまねむすめの 家（金の 家の まま：ピッピにんぎょうの 話も 金の もの）、トレーナーカードの バッジの 絵
   （金は 第134弾で 絵も 合って いる：キョウの 所に ピンク、ナツメの 所に 金色）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c2g, gold_p135
from gold_p135 import S, fo, w16, r16, chain_bgs
from gold_p141 import asm
from gen1audio import Song

HERE = os.path.dirname(os.path.abspath(__file__))
NB = None
SPC = c2g.G['special']
LOG = []
EV_ELIXER5, EV_MAXPOT9 = c2g.EV_P144
ELIXER, MAX_POTION = 0x41, 0x0F
W_X = 0xD9C9
LEFT, RIGHT = 2, 3
GIO = 4


def bank_tail(g, b):
    e = (b + 1) * 0x4000
    while e > b * 0x4000 and g[e - 1] == 0: e -= 1
    return e


def put_bank(g, b, data, gap=4):
    t = bank_tail(g, b)
    o = t + gap if t > b * 0x4000 else b * 0x4000
    assert o + len(data) <= (b + 1) * 0x4000, ('あきが ない', hex(b), len(data))
    g[o:o + len(data)] = data; return 0x4000 + o % 0x4000


def expect(g, o, hx):
    want = bytes.fromhex(hx.replace(' ', ''))
    assert g[o:o + len(want)] == want, (hex(o), g[o:o + len(want)].hex(), hx)


# ---------------------------------------------------------------- シルフカンパニー（setup：隠し アイテム・パソコン）
def setup(E):
    global NB
    NB = E.next_bank; E.next_bank += 1

    def item(flag, it, x, y, name):
        def f(E_, gb, alloc, grom):
            d = alloc(3, gb); grom[fo(gb, d):fo(gb, d) + 3] = w16(flag) + bytes([it])
            LOG.append('シルフカンパニー %s：(%d,%d) に 隠し アイテム %02X（フラグ %03X）' % (name, x, y, it, flag))
            return [bytes([y, x, 7]) + w16(d)]
        return f
    chain_bgs('G26_029', item(EV_ELIXER5, ELIXER, 12, 3, '5F'))
    chain_bgs('G26_033', item(EV_MAXPOT9, MAX_POTION, 2, 15, '9F'))

    def pc(E_, gb, alloc, grom):
        d = alloc(6, gb); grom[fo(gb, d):fo(gb, d) + 6] = bytes([0x47, 0x0F, SPC['PokemonCenterPC'], 0x00, 0x49, 0x90])
        LOG.append('シルフカンパニー 11F：(10,12) に 社長の パソコン（上向き）')
        return [bytes([12, 10, 1]) + w16(d)]
    chain_bgs('G26_035', pc)
    return NB


# ---------------------------------------------------------------- 11F の サカキ
def giovanni(g, log):
    import re
    sb = 0x93; s0 = sb * 0x4000
    pat = re.compile(rb'\x31\x06\x06\x09..\x47\x4c..\x53\x49\x68\x04..\x63....\x5d\x47\x02\x5e\x5f\x47\x4c..\x53\x49\x6d\x04\x33\x06\x06\x90', re.S)
    m = [x for x in pat.finditer(bytes(g[s0:s0 + 0x4000]))]
    assert len(m) == 1, len(m)
    o = s0 + m[0].start()
    mv = r16(g, o + 14); aft_txt = r16(g, o + 28)
    q = fo(sb, mv); e = g.index(0x47, q); mvd = bytes(g[q:e + 1]); assert len(mvd) < 16

    def build(base):
        s = S(base)
        s.L('mv'); s.op('applymovement', GIO, 'mvd'); s.op('scall', 'face'); s.op('end')
        s.L('aft'); s.op('scall', 'face')
        s.op('opentext'); s.raw(bytes([0x4B, sb]) + w16(aft_txt)); s.op('waitbutton'); s.op('closetext')
        s.op('special', (SPC['FadeOutToBlack'],)); s.op('special', (SPC['ReloadSpritesNoPalettes'],))
        s.op('disappear', GIO); s.op('setevent', (0x0606,)); s.op('pause', 15)
        s.op('special', (SPC['FadeInFromBlack'],)); s.op('end')
        s.L('face'); s.op('readmem', (W_X,)); s.op('ifnotequal', 7, 'fe')
        s.op('turnobject', 0, LEFT); s.op('turnobject', GIO, RIGHT)
        s.L('fe'); s.op('end')
        s.L('mvd'); s.raw(mvd)
        return s
    s = put_s(g, build)
    g[o + 12:o + 16] = bytes([0x01, NB]) + w16(s.lab['mv'])             # applymovement → farscall
    g[o + 26:o + 30] = bytes([0x04, NB]) + w16(s.lab['aft'])            # 戦いの あと → farsjump
    log.append('シルフカンパニー 11F の サカキ：横からは 向き合う、戦いの あと 暗く なって 消える（93:%04X → %02X:%04X/%04X）'
               % (0x4000 + o % 0x4000, NB, s.lab['mv'], s.lab['aft']))


def put_s(g, build):
    t = bank_tail(g, NB)
    base = 0x4000 + (t + 4) % 0x4000 if t > NB * 0x4000 else 0x4000
    s = build(base); d = s.done(); o = fo(NB, base)
    assert base + len(d) <= 0x8000 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    return s


# ---------------------------------------------------------------- 曲
FC = '/home/claude/work/ref/akafc/akafc.gbc'
MUSIC_TABLE = 0x506E
RED3_HEADERS = 0x6EBF
RED_SILPH, RED_DUNGEON1 = 0xF3, 0xE0
MUS_SILPH, MUS_PLANT = 0x5B, 0x5A
MUS_OLD = 0x15
WAVE_RED3 = 11          # gold_p137.WAVE_ID[0x1F]


def music(g, log):
    from redmap import port_maps
    F = open(FC, 'rb').read()
    songs = [(MUS_SILPH, 'Music_SilphCo', Song(F, 0x1F, RED3_HEADERS + 3 * RED_SILPH, {}, 0)),
             (MUS_PLANT, 'Music_Dungeon1', Song(F, 0x1F, RED3_HEADERS + 3 * RED_DUNGEON1,
                                                {9: 2, 10: 3, 11: 4, 12: 5, 13: 6, 14: 7}, 1))]
    for mid, name, sg in songs:
        n = 0
        for k, (ch, raw, kind) in list(sg.ins.items()):
            if ch == 2 and kind == 'notetype' and raw[1] & 15 == 5:
                sg.ins[k] = (ch, bytes([raw[0], raw[1] & 0xF0 | WAVE_RED3]) + raw[2:], kind); n += 1
        t = bank_tail(g, NB); base = 0x4000 + (t + 4) % 0x4000 if t > NB * 0x4000 else 0x4000
        h, d = sg.build(base)
        a = put_bank(g, NB, d); assert a == base
        tt = fo(0x3A, MUSIC_TABLE) + 3 * mid
        g[tt:tt + 3] = bytes([NB]) + w16(h)
        log.append('%s：曲 $%02X（%02X:%04X、%d バイト、波形 5 → %d が %d か所）' % (name, mid, NB, h, len(d), WAVE_RED3, n))
    M = port_maps(bytearray(g))
    keys = [(25, 10)] + [(26, m) for m in range(26, 37)]
    for k in keys:
        h = M[k]['hdr']; assert g[h + 6] == MUS_OLD, (k, g[h + 6]); g[h + 6] = MUS_SILPH
    h = M[(7, 10)]['hdr']; assert g[h + 6] == MUS_OLD; g[h + 6] = MUS_PLANT
    log.append('シルフカンパニー 1F〜11F・エレベーター：曲 $%02X、無人発電所：曲 $%02X' % (MUS_SILPH, MUS_PLANT))


# ---------------------------------------------------------------- 1歩の 重さ（行ごとの 割り込み）
def speed(g, log):
    expect(g, 0x0040, 'c3 50 01 00 00 00 00 00 c3 1b 04 00 00 00 00 00')
    expect(g, 0x0058, 'c3 a9 06 00 00 00 00 00')
    expect(g, 0x0163, '11 68 01 d5 e9 cd a7 1e e1 d1 c1 f1 d9')
    expect(g, 0x041B, 'f5 f0 c8 a7 28 0f e5')
    expect(g, 0x0430, 'f1 d9')
    g[0x0168:0x016B] = bytes([0xCD, 0x43, 0x00])                       # VBlank の 最後：call $0043
    g[0x0043:0x0047] = bytes([0x3E, 0x08, 0x18, 0x14])                  # ld a,8 / jr $005B
    g[0x005B:0x0060] = bytes([0xE0, 0x41, 0xC3, 0xA7, 0x1E])            # ldh [rSTAT],a / jp GameTimer
    g[0x0048:0x004F] = bytes([0xF5, 0xF0, 0xC8, 0xA7, 0xC3, 0x1F, 0x04])  # LCD：push af / ldh a,[hLCDCPointer] / and a / jp $041F
    g[0x041B:0x041F] = bytes([0xE0, 0x41, 0xF1, 0xD9])                  # 0 なら rSTAT=0 / pop af / reti
    g[0x041F:0x0421] = bytes([0x28, 0xFA])                              # jr z, $041B
    log.append('行ごとの 割り込み：演出が ない とき（hLCDCPointer=0）は 1行目で 止め、VBlank の 最後で もどす（$0048・$041B・$0043・$005B）')


# ---------------------------------------------------------------- 状態の 欄
SC_BANK, SC_LAYOUT = 0x49, 0x413E
LOAD_STD_MENU, WAITBGMAP2, SET_DEF_PALS, APPLY_ATTR = 0x1B8D, 0x33B8, 0x34A8, 0x5ACB


def status(g, log):
    # (a) ボールを 投げた あと
    o = fo(0x09, 0x7692); expect(g, o, 'cd 8d 1b cd ae 33 c3 a8 34')
    lay = fo(SC_BANK, SC_LAYOUT); expect(g, lay, 'cd 37 51')                    # StatusColor_BattleLayout（金は 第1xx弾で 作りなおし：頭は call 5137）
    code = bytes([0xCD]) + w16(LOAD_STD_MENU) + bytes([0x3E, SC_BANK, 0x21]) + w16(SC_LAYOUT) + b'\xcf' + \
        bytes([0xCD]) + w16(WAITBGMAP2) + bytes([0xC3]) + w16(SET_DEF_PALS)
    a = put_bank(g, NB, code)
    g[o:o + 9] = bytes([0x3E, NB, 0x21]) + w16(a) + bytes([0xCF, 0xC9, 0x00, 0x00])
    # (b) 手持ちの 一覧
    p = fo(0x02, 0x7BD0); expect(g, p, '3e 49 21 4b 42 cf c3 cb 5a 00 00 00 00 00 00 00 cd')
    t = bank_tail(g, NB); code_at = 0x4000 + (t + 16) % 0x4000
    blob, sym = asm(os.path.join(HERE, 'asm', 'partycells_gold.asm'), {'CODEM': code_at, 'BANKM': NB}, NB, code_at)
    n = 0x100; assert not any(blob[n:n + 0x40])
    q = fo(NB, code_at); assert not any(g[q:q + n]); g[q:q + n] = blob[:n]
    pc = sym['PartyCells']
    g[p + 6:p + 15] = bytes([0x3E, NB, 0x21]) + w16(pc) + bytes([0xCF, 0xC3]) + w16(APPLY_ATTR)
    log.append('状態の 欄：ボールを 投げた あと もう一度 色と タイル（09:7692 → %02X:%04X）、手持ちで 治した とき 先に 空白'
               '（02:7BD6 → %02X:%04X）' % (NB, a, NB, pc))


# ---------------------------------------------------------------- セキチクの ラプラス
LAPRAS = 131
LAPRAS_ICON = (0x23, 0x6EE3)
FUCHSIA, SPRITE_LAPRAS, PAL_NPC_BLUE = (17, 5), 0x9C, 9


def lapras(g, log):
    i = LAPRAS - 1
    src = (0x60 + i // 42) * 0x4000 + (i % 42) * 384
    o = fo(*LAPRAS_ICON)
    ip = fo(0x23, 0x6895)                                   # IconPointers：ラプラスの アイコンを 使うのは 1つ だけ
    ptrs = [r16(g, ip + 2 * k) for k in range(0x28)]
    assert ptrs.count(LAPRAS_ICON[1]) == 1, ptrs
    g[o:o + 64] = g[src:src + 64]                           # 止まり（正面。連れ歩きと アイコンは 同じ ならび）
    g[o + 64:o + 128] = g[src + 3 * 64:src + 4 * 64]        # 歩き（正面）
    # 色：セキチクの ラプラスの 人の 色を PAL_NPC_BLUE（9。スプライトの 色の かわり）に
    import gold_p139
    e = gold_p139.events(g, FUCHSIA)
    obs = [ob for ob in e['objs'] if g[ob] == SPRITE_LAPRAS]; assert len(obs) == 1, len(obs)
    assert g[obs[0] + 7] >> 4 == 0
    g[obs[0] + 7] = (g[obs[0] + 7] & 0x0F) | (PAL_NPC_BLUE << 4)
    log.append('セキチクの ラプラス（$9C）：正面の 絵（23:%04X ＝ 連れ歩きの 正面）、色 PAL_NPC_BLUE' % LAPRAS_ICON[1])


def apply(g, log):
    log += LOG
    giovanni(g, log)
    music(g, log)
    speed(g, log)
    status(g, log)
    lapras(g, log)
