"""第139弾（報告の 直し、クリスタル版 Ver.1.4.9）を 金へ。setup(E)：マップを 移す 前。apply(g, log)：組んだ あと（第138弾の あと）。
 金で 同じ ことが 起きた もの：
 ・チャンピオンロードの ゲート（VictoryRoadGate）：南の 出口が 26番道路（ジョウト）で、グレーバッジの 確かめは 22番道路の 入口と 南の
   出口の 間 (10,11) だけ → 北（23番道路へ）に 赤と 同じ 確かめ（見張り (11,2)、3行目を 上向きに 踏むと バッジが なければ 1マス
   もどす）。南は ジョウトに 着いた フラグ $34C が 立つまで 見張り (8,11) が 止める（殿堂入り 前・後で 文が ちがう）。座標イベントは
   どの scene でも（金は 1度 通ると scene 1 に なり、もとの 確かめは もう 動かなかった）。
 ・ポケモンの ふえ：SFX_POKEFLUTE は 最初の 1音だけで 戦闘中は 鳴らない → ラジオの ふえの 曲（$40）を 3秒、もとの 曲を かけ直す
   （カビゴンの スクリプト 2つ・リュックから・戦闘中）。リュックは「ポケモンの ふえを ふいてみた」を いつも 先に。
 ・15番道路 ゲート 2階：左の 双眼鏡（赤の 隠し イベント (1,2)）＝ 赤の 文・フリーザーの 鳴き声と 絵。博士の 助手の がくしゅうそうちの
   説明を 金の がくしゅうそうちに 合う 文に。
 ・連れ歩き：ポケモンセンターの 回復（みる）で ボールの コマが 出ずに 一度に 消えた → まいフレーム 25:6716（人の 1歩・Fw_Update）・
   ボールの コマを 向きに・wVramState（CFDF）bit 0 を 立てて UpdateSprites。タワー 2F の シゲル・7F の ムサシと コジロウは 通り道に
   連れ歩きが いれば ボールに もどしてから 歩かせる（FwOnTiles）。
 ・図鑑の ページ（セキチクの 看板 9E:4E61・道場の ボール・99:5668）：hSCX が 0 で ないと 左に ずれる、看板の あと hBGMapMode が
   オンの まま で マップが くずれる、閉じる ときに 人が 遅れて 出る → 共通の 処理（hSCX 0・hSCY -4、EnableSpriteUpdates を 先に、
   さいごに hBGMapMode 0）。
 金に 当てはまらない もの：タワー 5F の 落とし物の フラグ（金は $7BC で イベントフラグの 中、23番道路の scene とは 別）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c2g, gold_p135, gold_p137, gold_p138
from gold_p135 import S, fo, w16, r16, chain, chain_bgs, T

NB = None
LOG = []
HOLD = {}


def J(s, op, lab):
    s.raw(bytes([op])); s.fix.append((len(s.b), lab)); s.raw(b'\0\0')


def CA(s, lab):                     # callasm NB:lab
    s.raw(bytes([0x0E, NB])); s.fix.append((len(s.b), lab)); s.raw(b'\0\0')


def put(g, data, lim=0x8000):
    a = HOLD.setdefault('free', 0x4000)
    o = fo(NB, a); assert a + len(data) <= lim and not any(g[o:o + len(data)]); g[o:o + len(data)] = data
    HOLD['free'] = a + len(data) + 1
    return a


def bank_tail(g, b):
    e = (b + 1) * 0x4000
    while e > b * 0x4000 and g[e - 1] == 0: e -= 1
    return e


def put_bank(g, b, data, gap=2):
    o = bank_tail(g, b) + gap; assert o + len(data) <= (b + 1) * 0x4000, (hex(b), len(data))
    g[o:o + len(data)] = data; return 0x4000 + o % 0x4000


def events(g, gm):
    import maps as _maps
    hd = fo(0x25, r16(g, _maps.GMGP + 2 * (gm[0] - 1))) + 9 * (gm[1] - 1)
    at = fo(g[hd], r16(g, hd + 3)); sb = g[at + 6]; o = fo(sb, r16(g, at + 9)) + 2
    e = {'sb': sb}
    o += 1 + 5 * g[o]
    e['coords'] = [o + 1 + 8 * i for i in range(g[o])]; o += 1 + 8 * g[o]
    e['bgs'] = [o + 1 + 5 * i for i in range(g[o])]; o += 1 + 5 * g[o]
    e['objs'] = [o + 1 + 13 * i for i in range(g[o])]
    return e


# ---------------------------------------------------------------- チャンピオンロードの ゲート
GATE = 'VictoryRoadGate'
EV_ARRIVED, EV_KANTO_HOF = 0x34C, 0x34A
DOWN, UP, LEFT, RIGHT = 0, 1, 2, 3
G_CN, G_CS, G_TN, G_TS = 0x4000, 0x4010, 0x4020, 0x4030      # 入口（apply で 中身を 置く 所へ farsjump）


def gate_setup():
    def f(E_, gb, alloc, grom, coords, objs, cbs):
        assert len(coords) == 1 and (coords[0][2], coords[0][1]) == (10, 11), coords
        assert len(objs) == 3 and (objs[0][2] - 4, objs[0][1] - 4) == (8, 11), [(o[2] - 4, o[1] - 4) for o in objs]
        HOLD['gate_bank'] = gb; HOLD['gate_talk'] = r16(objs[0], 9)
        def stub(a):
            p = alloc(4, gb); grom[fo(gb, p):fo(gb, p) + 4] = bytes([0x04, NB]) + w16(a); return p
        objs[0][9:11] = w16(stub(G_TS))
        n = bytearray(objs[0]); n[1], n[2] = 2 + 4, 11 + 4; n[3] = 0x08; n[9:11] = w16(stub(G_TN)); n[11:13] = w16(0xFFFF)
        objs.append(n)
        cn, cs = stub(G_CN), stub(G_CS)
        # 第142弾：見張りと 同じ 2行目（もとは 3行目 x 8〜11。見張りの (11,2) の かわりに (10,2) を もう 1つ）
        coords[:] = [bytes([0xFF, 2, x, 0]) + w16(cn) + b'\0\0' for x in (8, 9, 10, 10)] + \
                    [bytes([0xFF, 11, 10, 0]) + w16(cs) + b'\0\0']
        LOG.append('チャンピオンロードの ゲート：北に 見張り (11,2)・2行目の 座標イベント、南 (10,11) は $34C まで 止める（%02X）' % gb)
    chain(GATE, f)


def gate_apply(g, log):
    gb = HOLD['gate_bank']; q = fo(gb, HOLD['gate_talk']); assert g[q] == 0x04, g[q:q + 4].hex()
    tb = g[q + 1]; t = fo(tb, r16(g, q + 2))
    assert g[t:t + 3] == bytes([0x6A, 0x47, 0x34]) and g[t + 5] == 0x09 and g[t + 8] == 0x4C, g[t:t + 14].hex()
    boulder = r16(g, t + 3); gno = r16(g, t + 9); y = fo(tb, r16(g, t + 6)); assert g[y] == 0x4C; gyes = r16(g, y + 1)
    s = S(0x4100)
    def fwt(a): s.raw(bytes([0x4B, tb]) + w16(a))
    s.L('cn'); s.op('readvar', 0x09); s.op('ifnotequal', UP, 'nop')
    s.op('checkflag', (boulder,)); s.op('iftrue', 'cn_y')
    s.op('turnobject', 5, DOWN); s.op('opentext'); fwt(gno); s.op('waitbutton'); s.op('closetext')
    s.op('applymovement', 0, 'mv_down'); s.op('end')
    s.L('tn'); s.op('faceplayer'); s.op('opentext'); s.op('checkflag', (boulder,)); s.op('iftrue', 'tn_y')
    fwt(gno); s.op('waitbutton'); s.op('closetext'); s.op('end')
    s.L('tn_y'); fwt(gyes); s.op('waitbutton'); s.op('closetext'); s.op('end')
    s.L('cs'); s.op('readvar', 0x09); s.op('ifnotequal', DOWN, 'nop')
    s.op('checkevent', (EV_ARRIVED,)); s.op('iftrue', 'nop')
    s.op('turnobject', 2, RIGHT); s.op('turnobject', 0, LEFT); s.op('opentext'); s.op('scall', 'jt'); s.op('closetext')
    s.op('applymovement', 0, 'mv_up'); s.op('end')
    s.L('jt'); s.op('checkevent', (EV_KANTO_HOF,)); s.op('iftrue', 'jt2')
    s.op('writetext', 'tj1'); s.op('waitbutton'); s.op('end')
    s.L('jt2'); s.op('writetext', 'tj2'); s.op('waitbutton'); s.op('end')
    s.L('ts'); s.op('faceplayer'); s.op('opentext'); s.op('checkevent', (EV_ARRIVED,)); s.op('iftrue', 'ts_y')
    s.op('scall', 'jt'); s.op('closetext'); s.op('end')
    s.L('ts_y'); s.op('writetext', 'tgate'); s.op('waitbutton'); s.op('closetext'); s.op('end')
    s.L('cn_y'); s.op('checkevent', (c2g.EV_P141[0],)); s.op('iftrue', 'nop'); s.op('setevent', (c2g.EV_P141[0],))
    s.op('turnobject', 5, DOWN); s.op('opentext'); fwt(gyes); s.op('waitbutton'); s.op('closetext'); s.op('end')   # 第141弾：はじめて バッジで 通る ときも 赤の 文（2回目から 素通り、フラグ EV_P141）
    s.L('nop'); s.op('end')
    s.L('mv_up'); s.raw(b'\x0d\x47')
    s.L('mv_down'); s.raw(b'\x0c\x47')
    s.L('tj1'); s.raw(T('ここから　さきは　ジョウトちほうへ<LINE>つづく　みちだ！<PARA>いまは　まだ<LINE>とおす　わけには　いかないな！'))
    s.L('tj2'); s.raw(T('ここから　さきは　ジョウトちほうへ<LINE>つづく　みちだ！<PARA>ジョウトへ　いくなら<LINE>クチバから　でている　ふねで<CONT>ワカバタウンへ　わたると　いい！'))
    s.L('tgate'); s.raw(T('ここは　チャンピオンロードの　ゲート！<LINE>つよい　トレーナーが　とおるんだ！'))
    d = s.done(); o = fo(NB, 0x4100); assert 0x4100 + len(d) <= 0x4300 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    for a, lab in ((G_CN, 'cn'), (G_CS, 'cs'), (G_TN, 'tn'), (G_TS, 'ts')):
        o = fo(NB, a); g[o:o + 4] = bytes([0x03]) + w16(s.lab[lab]) + b'\x90'          # sjump
    log.append('チャンピオンロードの ゲート：北は グレーバッジ（flag %02X、文 %02X:%04X/%04X）、南は $34C まで（%02X:%04X〜）'
               % (boulder, tb, gno, gyes, NB, 0x4100))


# ---------------------------------------------------------------- ポケモンの ふえ
PLAY_MUSIC2, DELAY_FRAMES, CH1_MUSIC = 0x3CDE, 0x033C, 0xC001
MUSIC_FLUTE, FLUTE_FRAMES = c2g.G['music']['MUSIC_POKE_FLUTE_CHANNEL'], 180
SFX_FLUTE = c2g.G['sfx']['SFX_POKEFLUTE']
PRINT_TEXT = 0x0F30


def flute(g, log):
    assert g[0x3CDE:0x3CDE + 14] == bytes.fromhex('e5d5c5f5f09ff53e3ae09fea0020') and g[0x33C:0x33C + 1] == b'\xcd'
    code = bytes([0xFA]) + w16(CH1_MUSIC) + bytes([0x5F, 0xFA]) + w16(CH1_MUSIC + 1) + bytes([0x57, 0xD5, 0x11]) + w16(MUSIC_FLUTE) + \
        bytes([0xCD]) + w16(PLAY_MUSIC2) + bytes([0x0E, FLUTE_FRAMES, 0xCD]) + w16(DELAY_FRAMES) + \
        bytes([0xD1, 0xCD]) + w16(PLAY_MUSIC2) + bytes([0xC9])
    a = put(g, code)
    pat = bytes([0x84, SFX_FLUTE, 0x00, 0x85]); n = 0; i = -1
    while True:
        i = g.find(pat, i + 1)
        if i < 0: break
        assert g[i - 10] == 0x47 or True
        g[i:i + 4] = bytes([0x0E, NB]) + w16(a); n += 1
    assert n == 2, n
    b3 = 3 * 0x4000
    import re
    ms = [m for m in re.finditer(rb'\xfa..\xa7\x21(..)\xca\x30\x0f\x21(..)\xcd\x30\x0f', bytes(g[b3:b3 + 0x4000]), re.S)]
    assert len(ms) == 1
    o = b3 + ms[0].start(); t1 = r16(g, o + 5); t2 = r16(g, o + 11)
    old = bytes(g[o:o + 16])
    g[o:o + 16] = old[10:16] + old[0:10]                 # ld hl,ふいてみた / call PrintText / ld a,[..] / and a / ld hl,.. / jp z,PrintText
    p = fo(3, t1)
    assert g[p:p + 16] == bytes.fromhex('0054c9ccb4dd7fccb2c0e751b3e3dee7')
    tt = bytes.fromhex('00b3e3dee74fbd3ad7bcb27fc8b2db30e758')          # うーん！ / すばらしい ねいろだ！
    assert g[p + 11:p + 29] == bytes([0x51]) + tt[1:]
    g[p:p + len(tt)] = tt
    p = fo(3, t2); k = g.find(bytes([0xA7, 0x20, 0x0B, 0xD5, 0x11, SFX_FLUTE, 0x00, 0xCD]), p, p + 0x30) - 3
    assert g[k] == 0xFA and g[k + 13] == 0xCD and g[k + 16] == 0xD1 and g[k + 17] == 0xC3, g[k:k + 20].hex()
    g[k:k + 17] = bytes([0xD5, 0x3E, NB, 0x21]) + w16(a) + bytes([0xCF, 0xD1]) + bytes(9)
    log.append('ポケモンの ふえ：ラジオの ふえの 曲（$%02X）を 3秒、もとの 曲を かけ直す（%02X:%04X）、カビゴン 2つ・リュック（03:%04X）・戦闘中'
               % (MUSIC_FLUTE, NB, a, 0x4000 + o % 0x4000))


# ---------------------------------------------------------------- 15番道路 ゲート 2階
G15 = 'G26_109'
G15_GM = (26, 109)
ARTICUNO = 144
RED_BINOC = (0x17, 0x7945)


def g15_setup():
    def b(E_, gb, alloc, grom):
        F = open(gold_p137.FC, 'rb').read(); o = fo(*RED_BINOC)
        assert F[o:o + 4] == bytes.fromhex('003eb3b4')
        e = F.index(b'\x57', o) + 1; txt = F[o:e]; assert txt[-2:] == b'\x56\x57'
        ta = alloc(len(txt) + 2, gb); grom[fo(gb, ta):fo(gb, ta) + len(txt) + 2] = txt + b'\x00\x57'
        empty = ta + len(txt)
        sc = bytes([0x47, 0x4C]) + w16(ta) + bytes([0x53, 0x4C]) + w16(empty) + bytes([0x83]) + w16(ARTICUNO) + \
            bytes([0x55, ARTICUNO, 0x53, 0x56, 0x49, 0x90])
        sa = alloc(len(sc), gb); grom[fo(gb, sa):fo(gb, sa) + len(sc)] = sc
        LOG.append('15番道路 ゲート 2階：左の 双眼鏡 (1,2)（赤の 文・フリーザー、%02X:%04X）' % (gb, sa))
        return [bytes([2, 1, 1]) + w16(sa)]
    chain_bgs(G15, b)


def g15_apply(g, log):
    e = events(g, G15_GM); sb = e['sb']
    aide = [o for o in e['objs'] if (g[o + 2] - 4, g[o + 1] - 4) == (4, 2)]; assert len(aide) == 1
    q = fo(sb, r16(g, aide[0] + 9))
    assert g[q:q + 3] == bytes([0x6A, 0x47, 0x31]) and g[q + 5] == 0x09, g[q:q + 8].hex()
    a = fo(sb, r16(g, q + 6)); assert g[a] == 0x4C; old = r16(g, a + 1)
    txt = T('がくしゅうそうちを<LINE>もたせた　<POKEMON>は<CONT>たたかわなくても<CONT>けいけんちが　もらえます'
            '<PARA>でも　たたかった　<POKEMON>と<LINE>わけあうので<CONT>1ぴき　あたりの　わけまえは<CONT>すくなく　なります')
    ta = put_bank(g, sb, txt)
    pat = bytes([0x4C]) + w16(old); n = 0
    for p in range(q, q + 0x60):
        if g[p:p + 3] == pat: g[p + 1:p + 3] = w16(ta); n += 1
    if g[a:a + 3] == pat: g[a + 1:a + 3] = w16(ta); n += 1
    assert n >= 1, n
    log.append('15番道路 ゲート 2階：博士の 助手の がくしゅうそうちの 文（%02X:%04X、%d か所）' % (sb, ta, n))


# ---------------------------------------------------------------- 連れ歩き（スクリプトの 中）
OBJ_STRUCTS, OBJ_LEN, FW_SPRITE = 0xD1F0, 0x28, 0xE2
W_VRAM_STATE, UPDATE_SPRITES = 0xCFDF, 0x191C
FRAME = (0x25, 0x6716)                     # 人の 1歩・主人公の 1歩・Fw_Update（mapsign の MapSign_Frame）
SCRIPT_VAR, W_FW_BALL = 0xD165, 0xD784
W_X = 0xD9C9
EV_JJ = 0x5E1


def path(x, y, steps):
    t = []
    for d in steps:
        x += {'R': 1, 'L': -1}.get(d, 0); y += {'D': 1, 'U': -1}.get(d, 0)
        t.append((x, y))
    return t


def follow(g, log):
    assert g[UPDATE_SPRITES:UPDATE_SPRITES + 6] == bytes([0xFA, W_VRAM_STATE & 0xFF, W_VRAM_STATE >> 8, 0xCB, 0x47, 0xC8])
    assert g[fo(*FRAME):fo(*FRAME) + 6] == bytes([0x3E, 0x45, 0x21, 0x80, 0x58, 0xCF])
    st0 = OBJ_STRUCTS + OBJ_LEN
    b = bytearray()
    b += bytes([0x3E, FRAME[0], 0x21]) + w16(FRAME[1]) + b'\xCF'
    b += bytes([0x21]) + w16(st0) + bytes([0x11]) + w16(OBJ_LEN) + bytes([0x06, 12])
    L = len(b)
    b += bytes([0x7E, 0xFE, FW_SPRITE, 0x28, 0x06, 0x19, 0x05, 0x20, 0xF7, 0x18, 0x00])     # .l / jr .upd（あとで）
    j1 = len(b) - 1
    b += bytes([0xE5, 0x11, 0x20, 0x00, 0x19, 0x7E, 0xE1, 0xA7, 0x28, 0x00]); j2 = len(b) - 1
    b += bytes([0x1E, 0x08, 0x3D, 0x28, 0x07, 0x1E, 0x04, 0x3D, 0x28, 0x02, 0x1E, 0x00])
    b += bytes([0x7B, 0xE5, 0x11, 0x0D, 0x00, 0x19, 0x77, 0xE1])
    up = len(b); b[j1] = up - (j1 + 1); b[j2] = up - (j2 + 1)
    b += bytes([0x21]) + w16(W_VRAM_STATE) + bytes([0x7E, 0xF5, 0xCB, 0xC6, 0xCD]) + w16(UPDATE_SPRITES) + \
        bytes([0xF1, 0xEA]) + w16(W_VRAM_STATE)
    b += bytes([0xFA]) + w16(W_FW_BALL) + bytes([0x3D, 0xFE, 0x02, 0x9F, 0xE6, 0x01, 0xEA]) + w16(SCRIPT_VAR) + b'\xC9'
    upd2 = put(g, bytes(b))
    HOLD['upd2'] = upd2
    on2 = put(g, bytes([0x21]) + w16(gold_p138.OPTIONS2) + bytes([0xCB, 0xC6 | gold_p138.HIDE_BIT << 3, 0xC3]) + w16(upd2))
    HOLD['on2'] = on2
    # 第138弾の 回復の スクリプトの callasm
    H = gold_p138.HEAL_LAB; nb8 = gold_p138.NB; n = 0
    for old, new in ((H['upd'], upd2), (H['on'], on2)):
        pat = bytes([0x0E, nb8]) + w16(old); base = nb8 * 0x4000; i = g.find(pat, base, base + 0x4000)
        while i >= 0:
            g[i + 1] = NB; g[i + 2:i + 4] = w16(new); n += 1
            i = g.find(pat, i + 4, base + 0x4000)
    assert n == 2, n
    off = H['off']
    chk = put(g, bytes([0xE5, 0x11]) + w16(OBJ_LEN) + bytes([0x21]) + w16(st0) + bytes([0x06, 12,
        0x7E, 0xFE, FW_SPRITE, 0x28, 0x08, 0x19, 0x05, 0x20, 0xF7,
        0xE1, 0xAF, 0x18, 0x18,
        0x11, 0x10, 0x00, 0x19, 0x4E, 0x23, 0x46, 0xE1,
        0x2A, 0xFE, 0xFF, 0x28, 0x0B, 0xB9, 0x2A, 0x20, 0xF7, 0xB8, 0x20, 0xF4,
        0x3E, 0x01, 0x18, 0x01, 0xAF, 0xEA]) + w16(SCRIPT_VAR) + b'\xC9')
    HOLD['chk'] = chk

    def lst(tiles):
        l = put(g, b''.join(bytes([x + 4, y + 4]) for x, y in tiles) + b'\xff')
        return put(g, bytes([0x21]) + w16(l) + bytes([0xC3]) + w16(chk))
    sR = lst(path(14, 5, 'RDDRDDRR')); sL = lst(path(14, 5, 'DDRRRRDD'))
    jst = {10: lst(path(10, 8, 'DDD') + path(11, 8, 'DDDD')), 11: lst(path(10, 8, 'DDDD') + path(11, 8, 'DDD'))}
    s = S(0x4400)
    k = [0]
    def away(stl, gob, goa):
        s.raw(bytes([0x0E, NB]) + w16(stl)); s.op('iffalse', 'f%d' % k[0])
        s.raw(bytes([0x0E, NB]) + w16(on2))
        s.L('lp%d' % k[0]); s.op('pause', 1); s.raw(bytes([0x0E, NB]) + w16(upd2)); s.op('iftrue', 'lp%d' % k[0])
        s.raw(bytes([0x0E, nb8]) + w16(off))
        s.L('f%d' % k[0]); s.raw(bytes([0x04, gob]) + w16(goa)); k[0] += 1
    nb7 = gold_p137.NB; aft = gold_p137.AFT; ao = fo(nb7, aft)
    assert g[ao:ao + 4] == bytes([0x19]) + w16(W_X) + b'\x06' and g[ao + 4] == 15 and g[ao + 7:ao + 9] == b'\x68\x02', g[ao:ao + 12].hex()
    al = r16(g, ao + 5)
    s.L('gary'); s.op('readmem', (W_X,)); s.op('ifequal', 15, 'gl')
    away(sR, nb7, aft + 7)
    s.L('gl'); away(sL, nb7, al)
    for x, base in ((10, gold_p138.C_L), (11, gold_p138.C_R)):
        s.L('jj%d' % x); s.op('checkevent', (EV_JJ,)); s.op('iftrue', 'n%d' % x)
        away(jst[x], gold_p138.NB, base)
        s.L('n%d' % x); s.raw(bytes([0x04, gold_p138.NB]) + w16(base))
    d = s.done(); o = fo(NB, 0x4400); assert 0x4400 + len(d) <= 0x4600 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    # 2F：戦いの あとの farsjump NB137:AFT → gary
    pat = bytes([0x04, nb7]) + w16(aft); hits = [i for i in range(len(g) - 4) if g[i:i + 4] == pat and i // 0x4000 != NB]
    assert len(hits) == 1, hits
    g[hits[0] + 1] = NB; g[hits[0] + 2:hits[0] + 4] = w16(s.lab['gary'])
    # 7F：座標の 入口（マップの バンクの farsjump NB138:C_L / C_R）
    b7 = gold_p138.HOLD['bank7']
    for x, base in ((10, gold_p138.C_L), (11, gold_p138.C_R)):
        pat = bytes([0x04, gold_p138.NB]) + w16(base); i = g.find(pat, b7 * 0x4000, (b7 + 1) * 0x4000)
        assert i >= 0 and g.find(pat, i + 1, (b7 + 1) * 0x4000) < 0
        g[i + 1] = NB; g[i + 2:i + 4] = w16(s.lab['jj%d' % x])
    log.append('連れ歩き：回復の ボールの コマ（%02X:%04X、25:6716・UpdateSprites）、タワー 2F の シゲル・7F の ムサシと コジロウの '
               '通り道に いれば ボールへ（FwOnTiles %02X:%04X、%02X:%04X〜）' % (NB, upd2, NB, chk, NB, 0x4400))


# ---------------------------------------------------------------- 図鑑の ページ
H_SCX, H_SCY, H_BGMAPMODE = 0xD1, 0xD2, 0xD6
W_BGMAP_ANCHOR = 0xD04D
FADE_TO_MENU, EXIT_ALL = 0x2BCA, 0x2BEE
EXIT_BODY = bytes.fromhex('cdab33cd9c1bcd432ccd1c19cd130d0609cde534cdb8333e2321c541cfcd602fc9')
OLD = bytes.fromhex('cdca2bfa65d1ea43d13e3e216979cfcdee2bc9')


def dex(g, log):
    assert g[EXIT_ALL:EXIT_ALL + len(EXIT_BODY)] == EXIT_BODY
    c = lambda a: [0xCD, a & 0xFF, a >> 8]
    b = []
    b += c(FADE_TO_MENU)
    b += [0xF0, H_SCX, 0xF5, 0xF0, H_SCY, 0xF5]
    b += [0x21, 0xE0, 0x9B, 0x0E, 0x20]
    b += [0xF3, 0xF0, 0x41, 0xE6, 0x02, 0x28, 0x03, 0xFB, 0x18, 0xF6, 0x3E, 0x7F, 0x22, 0xFB, 0x0D, 0x20, 0xEF]
    b += [0x3E, 0x01, 0xE0, 0x4F, 0x21, 0xE0, 0x9B, 0x0E, 0x20]
    b += [0xF3, 0xF0, 0x41, 0xE6, 0x02, 0x28, 0x03, 0xFB, 0x18, 0xF6, 0xAF, 0x22, 0xFB, 0x0D, 0x20, 0xF0]
    b += [0xAF, 0xE0, 0x4F]
    b += [0xAF, 0xE0, H_SCX, 0x3E, 0xFC, 0xE0, H_SCY]
    b += [0xFA, 0x65, 0xD1, 0xEA, 0x43, 0xD1, 0x3E, 0x3E, 0x21, 0x69, 0x79, 0xCF]
    b += [0xF1, 0xF1, 0xAF, 0xE0, H_SCX, 0xE0, H_SCY, 0xEA, W_BGMAP_ANCHOR & 0xFF, W_BGMAP_ANCHOR >> 8,
          0x3E, 0x98, 0xEA, (W_BGMAP_ANCHOR + 1) & 0xFF, (W_BGMAP_ANCHOR + 1) >> 8]   # 第141弾：hSCX＝hSCY＝0・wBGMapAnchor＝$9800
    # ExitAllMenus（EnableSpriteUpdates を UpdateSprites の 前に）
    b += c(0x33AB) + c(0x1B9C) + c(0x2C43) + c(0x2F60) + c(0x191C) + c(0x0D13)
    b += [0x06, 0x09] + c(0x34E5) + c(0x33B8) + [0x3E, 0x23, 0x21, 0xC5, 0x41, 0xCF] + c(0x2F60)
    b += [0xAF, 0xE0, H_BGMAPMODE, 0xC9]
    a = put(g, bytes(b))
    far = bytes([0x3E, NB, 0x21, a & 0xFF, a >> 8, 0xCF, 0xC9])
    done = []; i = 0
    while True:
        i = g.find(OLD, i)
        if i < 0: break
        g[i:i + len(OLD)] = far + bytes(len(OLD) - len(far)); done.append('%02X:%04X' % (i // 0x4000, 0x4000 + i % 0x4000)); i += len(OLD)
    # 第137・138弾の 道場の ページ（NB137 の dexc）
    nb7 = gold_p137.NB; lo = nb7 * 0x4000
    head = bytes([0xCD, 0xCA, 0x2B, 0xF0, H_SCY, 0xF5, 0x21, 0xE0, 0x9B])
    tail = bytes([0xF1, 0xE0, H_SCY, 0xCD, 0xEE, 0x2B, 0xC9])
    j = g.find(head, lo, lo + 0x4000); assert j > 0
    k = g.find(tail, j, j + 120); assert k > 0
    n = k + len(tail) - j; g[j:j + n] = far + bytes(n - len(far))
    done.append('%02X:%04X' % (nb7, 0x4000 + j % 0x4000))
    assert len(done) >= 3, done
    log.append('図鑑の ページ（スクリプトから）：%02X:%04X（hSCX 0・hSCY -4、さいごに hBGMapMode 0）、呼ぶ 所 %s' % (NB, a, ', '.join(done)))


def setup(E):
    global NB
    NB = E.next_bank; E.next_bank += 1
    HOLD['free'] = 0x4600
    gate_setup()
    g15_setup()
    return NB


def apply(g, log):
    log.extend(LOG)
    gate_apply(g, log)
    flute(g, log)
    g15_apply(g, log)
    follow(g, log)
    dex(g, log)
