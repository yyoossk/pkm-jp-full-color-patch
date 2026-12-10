"""第138弾（報告の 直し、クリスタル版 Ver.1.4.8）を 金へ。setup(E)：マップを 移す 前。apply(g, log)：組んだ あと（第137弾の あと）。
 金で 試して 同じ ことが 起きた もの を 直す：
 ・ポケモンタワー 7F：ムサシと コジロウは (10,8)(11,8) で 話しかけた ときだけ → (10,12)(11,12) に 乗ると 2人が 下りて きて
   ロケット団の 曲の あと 戦い（ピカチュウ版）。フジ老人は 2人に 勝つ 前に 話すと 2人との 戦いに、勝った あとは 新しい フラグを
   立てて 家へ（タワーの フジ老人は その フラグで 消える）。
 ・ポケモンタワー 5F：赤の 隠し アイテム（(4,12) の ピーピーエイダー、新しい フラグ）、結界は 回復の 曲と 白く なる 演出の あと
   いままでの 文と 回復、結界を 出た ことを 調べる マスは 出られる 8マスだけ。
 ・ポケモンセンター：かいふく アニメ「みる」で つれあるきが 出た まま → 回復の 機械の 前に ボールへ もどし（wOptions2 $D1B0 の bit 7 の
   間 Fw_Desired（79:48B7）の Fw_Index を「いない」に）、話が おわる 前に もどす（次の 1歩で ボールから 出る）。「みない」は
   SFX_FULL_HEAL を 鳴らす。
 ・ゲームコーナーの コイン：BGEVENT_READ は 話しかけ 音が 先に 鳴る ので、拾った あとも 音が した → 11か所を BGEVENT_IFNOTSET
   （その コインの フラグ）。(12,15) は スロット台と 同じ ため そのまま。
 ・矢印の パネル：運ばれた あと つれあるきが もう 1マス 回った（ついていく 列 $D1EB に 回る 1歩が 残る）→ 運び 終わったら 列の turn_in を
   同じ 向きの ふつうの 1歩に、つれあるきの 向きも そろえる。
 ・かくとう道場：gold_p137.dojo（まず 図鑑、からておうに 勝つ 前は「しはんの　だいじな…」、図鑑は hSCY -4 で まん中）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c2g
import gold_p135
from gold_p135 import S, fo, w16, r16, chain

NB = None
LOG = []
EV_FUJI_GONE, EV_ELIXER = c2g.EV_P138
ELIXER = 0x41
EV_JJ, EV_ZONE = 0x5E1, 0x5E2
MUS_ROCKET, MUS_HEAL = 0x39, 0x0D
SPC = c2g.G['special']
JESSIE, JAMES = 2, 3
DOWN, UP, LEFT, RIGHT = 0, 1, 2, 3
C_L, C_R, FUJI, ZONE = 0x4000, 0x4040, 0x4080, 0x40C0
HOLD = {}


def stub(gb, alloc, grom, addr):
    st = alloc(4, gb); grom[fo(gb, st):fo(gb, st) + 4] = bytes([0x04, NB]) + w16(addr); return st


def tower_setup():
    def f7(E_, gb, alloc, grom, coords, objs, cbs):
        assert coords == [] and len(objs) == 3, (coords, len(objs))
        assert [(o[2] - 4, o[1] - 4) for o in objs] == [(10, 8), (11, 8), (10, 3)], [(o[2] - 4, o[1] - 4) for o in objs]
        HOLD['bank7'] = gb; HOLD['jj_obj'] = r16(objs[1], 9); HOLD['fuji'] = r16(objs[2], 9)
        assert r16(objs[2], 11) == 0xFFFF
        for (x, adr) in ((10, C_L), (11, C_R)):
            coords.append(bytes([0xFF, 12, x, 0]) + w16(stub(gb, alloc, grom, adr)) + b'\0\0')
        objs[2][9:11] = w16(stub(gb, alloc, grom, FUJI)); objs[2][11:13] = w16(EV_FUJI_GONE)
        LOG.append('ポケモンタワー 7F：(10,12)(11,12) に ムサシと コジロウの 座標イベント、フジ老人は %03X で 消える' % EV_FUJI_GONE)
    chain('G26_020', f7)

    def f5(E_, gb, alloc, grom, coords, objs, cbs):
        assert len(coords) == 16, len(coords)
        z = {r16(c, 4) for c in coords if (c[2], c[1]) in ((10, 8), (11, 8), (10, 9), (11, 9))}
        ring = {r16(c, 4) for c in coords if (c[2], c[1]) not in ((10, 8), (11, 8), (10, 9), (11, 9))}
        assert len(z) == 1 and len(ring) == 1, (z, ring)
        HOLD['bank5'] = gb; HOLD['zone'] = z.pop(); rp = ring.pop()
        zs = stub(gb, alloc, grom, ZONE)
        new = [bytes([0xFF, y, x, 0]) + w16(zs) + b'\0\0' for (x, y) in ((10, 8), (11, 8), (10, 9), (11, 9))]
        new += [bytes([0xFF, y, x, 0]) + w16(rp) + b'\0\0'
                for (x, y) in ((10, 7), (11, 7), (9, 8), (9, 9), (12, 8), (12, 9), (10, 10), (11, 10))]
        coords[:] = new
        LOG.append('ポケモンタワー 5F：結界を 出た ことを 調べる マスを 8つに')
    chain('G26_018', f5)

    def b5(E_, gb, alloc, grom):
        d = alloc(3, gb); grom[fo(gb, d):fo(gb, d) + 3] = w16(EV_ELIXER) + bytes([ELIXER])
        LOG.append('ポケモンタワー 5F：(4,12) に ピーピーエイダー（フラグ %03X）' % EV_ELIXER)
        return [bytes([12, 4, 7]) + w16(d)]
    gold_p135.chain_bgs('G26_018', b5)


def tower_apply(g, log):
    b7 = HOLD['bank7']
    jo = fo(b7, HOLD['jj_obj']); assert g[jo] == 0x03, g[jo:jo + 4].hex()
    JJ = r16(g, jo + 1); assert g[fo(b7, JJ):fo(b7, JJ) + 2] == b'\x47\x4c'
    fu = fo(b7, HOLD['fuji']); assert g[fu] == 0x6A, g[fu:fu + 4].hex()
    for base, lab, jess, jam, jface, mface, pface in ((C_L, 'cL', 'm3', 'm4', DOWN, LEFT, UP),
                                                      (C_R, 'cR', 'm4', 'm3', RIGHT, DOWN, LEFT)):
        s = S(base)
        s.op('checkevent', (EV_JJ,)); s.op('iftrue', 'e')
        s.raw(bytes([0x7E]) + w16(MUS_ROCKET)); s.op('turnobject', 0, UP)
        s.op('applymovement', JESSIE, jess); s.op('applymovement', JAMES, jam)
        s.op('turnobject', JESSIE, jface); s.op('turnobject', JAMES, mface); s.op('turnobject', 0, pface)
        s.raw(bytes([0x04, b7]) + w16(JJ))
        s.L('e'); s.op('end')
        s.L('m4'); s.raw(b'\x0c')
        s.L('m3'); s.raw(b'\x0c\x0c\x0c\x47')
        d = s.done(); o = fo(NB, base); assert len(d) <= 0x40 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    s = S(FUJI)
    s.op('checkevent', (EV_JJ,)); s.op('iffalse', 'jj')
    s.op('setevent', (EV_FUJI_GONE,)); s.raw(bytes([0x04, b7]) + w16(HOLD['fuji']))
    s.L('jj'); s.raw(bytes([0x04, b7]) + w16(JJ))
    d = s.done(); o = fo(NB, FUJI); assert len(d) <= 0x40 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    b5 = HOLD['bank5']; zo = fo(b5, HOLD['zone'])
    assert g[zo:zo + 4] == bytes([0x31, EV_ZONE & 0xFF, EV_ZONE >> 8, 0x09]) and g[zo + 9:zo + 11] == b'\x47\x4c', g[zo:zo + 19].hex()
    assert g[zo + 13:zo + 19] == bytes.fromhex('53490f1b0090'), g[zo:zo + 19].hex()
    text = r16(g, zo + 11)
    s = S(ZONE)
    s.op('checkevent', (EV_ZONE,)); s.op('iftrue', 'e'); s.op('setevent', (EV_ZONE,))
    s.op('special', (SPC['HealParty'],)); s.raw(bytes([0x7E]) + w16(MUS_HEAL))
    s.op('special', (SPC['FadeOutToWhite'],)); s.op('pause', 16); s.op('special', (SPC['FadeInFromWhite'],))
    s.op('pause', 90); s.op('special', (SPC['RestartMapMusic'],))
    s.op('opentext'); s.raw(bytes([0x4B, b5]) + w16(text)); s.op('waitbutton'); s.op('closetext')
    s.L('e'); s.op('end')
    d = s.done(); o = fo(NB, ZONE); assert len(d) <= 0x40 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    log.append('ポケモンタワー 7F：ムサシと コジロウが 下りて くる（%02X:%04X・%04X、戦い %02X:%04X）、フジ老人 %02X:%04X；'
               '5F の 結界は 回復の 曲と 白く なる 演出（%02X:%04X）' % (NB, C_L, C_R, b7, JJ, NB, FUJI, NB, ZONE))


# ---------------------------------------------------------------- ポケモンセンター
STD, FW_BANK = 0x36, 0x79
FW_DESIRED, FW_INDEX, FW_UPDATE = 0x48B7, 0x41AF, 0x49F3
OPTIONS2, HIDE_BIT, W_FW_BALL, SCRIPT_VAR = 0xD1B0, 7, 0xD784, 0xD165
SFX_FULL_HEAL = 0x05
HEAL = 0x4100
HEAL_LAB = {}


def bank_tail(g, b):
    e = (b + 1) * 0x4000
    while e > b * 0x4000 and g[e - 1] == 0: e -= 1
    return e


def heal(g, log):
    j = fo(STD, 0x40BE); assert g[j] == 0x04, g[j:j + 4].hex()
    fb, old = g[j + 1], r16(g, j + 2); s0 = fo(fb, old)
    assert g[s0] == 0x0E and g[s0 + 1] == fb and g[s0 + 4] == 0x09, g[s0:s0 + 8].hex()
    get_var = r16(g, s0 + 2)
    anim = bytes(g[s0 + 7:s0 + 7 + 30])
    assert anim[:3] == bytes([0x75, 0xFE, 0x02]) and anim[-4:] == bytes([0x04, STD, 0xD8, 0x40]), anim.hex()
    body = anim[:-4]; i_turn = body.rfind(bytes([0x75, 0xFE, 0x00])); assert i_turn > 0
    f = fo(FW_BANK, FW_DESIRED)
    assert g[f:f + 9] == bytes([0xCD, 0x00, 0x40, 0xD8, 0xCD, FW_INDEX & 0xFF, FW_INDEX >> 8, 0x38, 0x16]), g[f:f + 9].hex()
    hk = bank_tail(g, FW_BANK) + 2; hook = 0x4000 + hk % 0x4000
    code = bytes([0xFA]) + w16(OPTIONS2) + bytes([0xCB, 0x47 | HIDE_BIT << 3, 0x28, 0x02, 0x37, 0xC9, 0xC3]) + w16(FW_INDEX)
    assert hook + len(code) <= 0x8000 and not any(g[hk:hk + len(code)]); g[hk:hk + len(code)] = code
    g[f + 5:f + 7] = w16(hook)
    s = S(HEAL)
    s.L('upd'); s.raw(bytes([0x3E, FW_BANK, 0x21]) + w16(FW_UPDATE) + bytes([0xCF,
                     0xFA]) + w16(W_FW_BALL) + bytes([0x3D, 0xFE, 0x02, 0x9F, 0xE6, 0x01, 0xEA]) + w16(SCRIPT_VAR) + b'\xC9')
    s.L('on'); s.raw(bytes([0x21]) + w16(OPTIONS2) + bytes([0xCB, 0xC6 | HIDE_BIT << 3, 0xC3])); s.fix.append((len(s.b), 'upd')); s.raw(b'\0\0')
    s.L('off'); s.raw(bytes([0x21]) + w16(OPTIONS2) + bytes([0xCB, 0x86 | HIDE_BIT << 3, 0xC9]))
    s.L('scr'); s.raw(bytes([0x0E, fb]) + w16(get_var)); s.op('iftrue', 'fast')
    s.raw(bytes([0x0E, NB])); s.fix.append((len(s.b), 'on')); s.raw(b'\0\0')
    s.L('loop'); s.op('pause', 1); s.raw(bytes([0x0E, NB])); s.fix.append((len(s.b), 'upd')); s.raw(b'\0\0'); s.op('iftrue', 'loop')
    s.raw(body[:i_turn])
    s.raw(bytes([0x0E, NB])); s.fix.append((len(s.b), 'off')); s.raw(b'\0\0')
    s.raw(body[i_turn:]); s.raw(bytes([0x04, STD, 0xD8, 0x40]))
    s.L('fast'); s.op('special', (SPC['HealParty'],)); s.raw(bytes([0x84]) + w16(SFX_FULL_HEAL) + b'\x85')
    s.raw(bytes([0x04, STD, 0xD8, 0x40]))
    d = s.done(); o = fo(NB, HEAL); assert HEAL + len(d) <= 0x4200 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    g[j + 1] = NB; g[j + 2:j + 4] = w16(s.lab['scr'])
    HEAL_LAB.update(s.lab)
    log.append('ポケモンセンター：回復 アニメの 間 つれあるきは ボールへ（$D1B0 bit 7、Fw_Desired の フック 79:%04X、%02X:%04X）、'
               '「みない」は SFX_FULL_HEAL' % (hook, NB, s.lab['scr']))


# ---------------------------------------------------------------- ゲームコーナーの コイン
GC_COINS = [(0, 8), (1, 16), (3, 11), (3, 14), (4, 12), (9, 12), (9, 15), (16, 14), (10, 16), (11, 7), (15, 8)]


def map_events(g, gm):
    import maps as _maps
    hd = fo(0x25, r16(g, _maps.GMGP + 2 * (gm[0] - 1))) + 9 * (gm[1] - 1)
    at = fo(g[hd], r16(g, hd + 3)); sb = g[at + 6]; o = fo(sb, r16(g, at + 9)) + 2
    o += 1 + 5 * g[o]; o += 1 + 8 * g[o]
    n = g[o]; return sb, [o + 1 + 5 * i for i in range(n)]


def coins(g, log, names):
    sb, bgs = map_events(g, names['CeladonGameCorner'])
    f = bank_tail(g, sb) + 16; d0 = f; n = 0
    for o in bgs:
        y, x, t = g[o], g[o + 1], g[o + 2]
        if (x, y) not in GC_COINS: continue
        assert t == 0, (x, y, t)
        p = r16(g, o + 3); q = fo(sb, p)
        s = fo(g[q + 1], r16(g, q + 2)) if g[q] == 0x04 else q
        assert g[s] == 0x31 and g[s + 3] == 0x09, (x, y, g[s:s + 6].hex())
        flag = r16(g, s + 1)
        assert not any(g[f:f + 4]) and f + 4 <= (sb + 1) * 0x4000
        d = 0x4000 + f % 0x4000
        g[f:f + 4] = w16(flag) + w16(p); f += 4
        g[o + 2] = 6; g[o + 3:o + 5] = w16(d); n += 1
    assert n == 11, n
    log.append('ゲームコーナーの コイン：%d か所を BGEVENT_IFNOTSET（拾った あとは 音も しない、%02X:%04X）' % (n, sb, 0x4000 + d0 % 0x4000))


# ---------------------------------------------------------------- 矢印の パネルの つれあるき
QUEUE, W_FOLLOWER, W_OBJ_DIR = 0xD1EB, 0xD1E8, 0xD1F0 + 8
SPIN = 0x4200


def spinners(g, log):
    b = gold_p135.NB
    s = S(SPIN)
    s.L('r'); s.raw(bytes([0x21, QUEUE & 0xFF, QUEUE >> 8, 0x06, 0x05,
                           0x7E, 0xD6, 0x24, 0xFE, 0x04, 0x30, 0x03, 0xC6, 0x0C, 0x77,
                           0x23, 0x05, 0x20, 0xF2,
                           0xFA, QUEUE & 0xFF, QUEUE >> 8, 0xD6, 0x0C, 0xFE, 0x04, 0xD0,
                           0x87, 0x87, 0x5F,
                           0xFA, W_FOLLOWER & 0xFF, W_FOLLOWER >> 8, 0x21, W_OBJ_DIR & 0xFF, W_OBJ_DIR >> 8, 0x01, 0x28, 0x00,
                           0xA7, 0x28, 0x04, 0x09, 0x3D, 0x18, 0xF9,
                           0x73, 0xC9]))
    hits = []
    base = b * 0x4000
    for i in range(base, base + 0x4000 - 5):
        if g[i] == 0x68 and g[i + 1] == 0 and g[i + 4] == 0x90 and r16(g, i + 2) == 0x4000 + (i + 5) % 0x4000:
            k = i + 5
            while 0x24 <= g[k] <= 0x27: k += 1
            if k > i + 5 and g[k] == 0x47: hits.append((i, bytes(g[i + 5:k + 1])))
    for n_, (i, mv) in enumerate(hits):
        s.L('s%d' % n_); s.raw(bytes([0x68, 0])); s.fix.append((len(s.b), 'm%d' % n_)); s.raw(b'\0\0')
        s.raw(bytes([0x0E, NB])); s.fix.append((len(s.b), 'r')); s.raw(b'\0\0'); s.op('end')
        s.L('m%d' % n_); s.raw(mv)
    d = s.done(); o = fo(NB, SPIN); assert SPIN + len(d) <= 0x8000 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    for n_, (i, mv) in enumerate(hits):
        g[i:i + 5] = bytes([0x04, NB]) + w16(s.lab['s%d' % n_]) + b'\x90'
    assert len(hits) == gold_p135.N_SPIN, (len(hits), gold_p135.N_SPIN)
    log.append('矢印の パネル：運んだ あと つれあるきの 列の 回る 1歩を ふつうの 1歩に（%d こ、%02X:%04X）' % (len(hits), NB, SPIN))


def setup(E):
    global NB
    NB = E.next_bank; E.next_bank += 1
    tower_setup()
    return NB


def apply(g, log):
    import cmaps, maps as _maps
    names = {mm['name']: (mm['group'], mm['num']) for mm in cmaps.maplist(g, _maps.GMGP, 'pokegold')}
    log.extend(LOG)
    tower_apply(g, log)
    heal(g, log)
    coins(g, log, names)
    spinners(g, log)
