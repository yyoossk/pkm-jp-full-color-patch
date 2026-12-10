"""第140弾（報告の 直し、クリスタル版 Ver.1.4.10）を 金へ。apply(g, log)：組んだ あと（第139弾の あと）。
 金で 同じ ことが 起きた もの：
 ・19番道路の 家：地形は ピカチュウ版（うみの いえ が ある）なのに ワープが なかった → (5,9) を ドア付きの ブロック $82、ワープ。
   中は どこからも 行けない クチバの つり人の 家（12:04）を 使い回し、ピカチュウ版の なみのりオヤジ「ラーメン　やきソバ　いかがですかー？」と
   ポスター「うみの　いえ　ポケモン　だいかんげい！」。地名・曲は 19番道路。(13,0) の 古い ゲートの カーペットを 柵（$A4→$1B）に もどす。
 ・セキチクの ポケモンセンター：アンズの まねの 子は ジョウトの 四天王に 勝つ（$44）まで かくす（新しい フラグ、マップの OBJECTS コールバック）。
   回るのは その子（人物 3番。もとの スクリプトの 5番は ちがう 人だった）。
 ・セキチクジムの 像：ジョウトの リーグ前は キョウ、後は アンズ。
 ・19番道路の 人と 看板を ピカチュウ版の 位置に（クールトレーナー (8,7)→(9,7) 右向き・(13,7)→(12,9)、海パンやろう (9,11)→(9,13)、
   看板 (11,9)→(11,11)）。
 金に 当てはまらない もの：サファリゾーンの 入口（金の ゲートの scene は 足した フラグの バイトと 重ならず、フラグを 立てても 呼び止められた）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c2g, maps
from gold_p135 import fo, w16, r16

NB = None
ROUTE19, HOUSE, FPC, FGYM = (6, 5), (12, 4), (17, 10), (17, 8)
EV_BEAT_E4 = 0x44
EV_IMP_HIDE = c2g.EV_P140[0]
SPR_GURU, SPR_IMP = 0x3B, 0xFC
KOGA_CLS, JANINE_CLS = 0x0F, 0x1A
T_DUDE = bytes.fromhex('00a5e3a0ab7fd4b78e194fb2b62633bdb6e3e657')
T_POSTER = bytes.fromhex('00b3d0c97fb2b44f547f30b2b6de29b2e757')


def hdr(g, gm): return fo(0x25, r16(g, maps.GMGP + 2 * (gm[0] - 1))) + 9 * (gm[1] - 1)


def attr(g, gm):
    h = hdr(g, gm); return h, fo(g[h], r16(g, h + 3))


def events(g, sb, ev):
    o = fo(sb, ev); s = o; o += 2
    e = {'start': s}
    e['warps'] = [o + 1 + 5 * i for i in range(g[o])]; o += 1 + 5 * g[o]
    e['coords'] = [o + 1 + 8 * i for i in range(g[o])]; o += 1 + 8 * g[o]
    e['bgs'] = [o + 1 + 5 * i for i in range(g[o])]; o += 1 + 5 * g[o]
    e['objs'] = [o + 1 + 13 * i for i in range(g[o])]; o += 1 + 13 * g[o]
    e['end'] = o
    return e


def bank_tail(g, b):
    e = (b + 1) * 0x4000
    while e > b * 0x4000 and g[e - 1] == 0: e -= 1
    return e


def put_bank(g, b, data, gap=2):
    o = bank_tail(g, b) + gap; assert o + len(data) <= (b + 1) * 0x4000, (hex(b), len(data))
    g[o:o + len(data)] = data; return 0x4000 + o % 0x4000


def house(g, log):
    h19, a19 = attr(g, ROUTE19); hh, ah = attr(g, HOUSE)
    w, hgt = g[a19 + 2], g[a19 + 1]; assert (w, hgt) == (10, 27)
    blk = fo(g[a19 + 3], r16(g, a19 + 4))
    def setb(x, y, old, new):
        o = blk + y * w + x; assert g[o] == old, (x, y, hex(g[o])); g[o] = new
    setb(2, 4, 0x02, 0x82); setb(6, 0, 0xA4, 0x1B)
    sb = g[a19 + 6]; e = events(g, sb, r16(g, a19 + 9))
    assert [bytes(g[p:p + 5]) for p in e['warps']] == [bytes([0, 13, 3, 6, 3])]
    s0 = e['start']
    body = bytes(g[s0:s0 + 2]) + bytes([1, 9, 5, 1, *HOUSE]) + bytes(g[e['warps'][0] + 5:e['end']])
    ea = put_bank(g, sb, body)
    g[a19 + 9:a19 + 11] = w16(ea)
    sbh = g[ah + 6]; eh = events(g, sbh, r16(g, ah + 9))
    assert [bytes(g[p:p + 5]) for p in eh['warps']] == [bytes([7, 2, 1, 12, 3]), bytes([7, 3, 1, 12, 3])]
    base = bank_tail(g, NB) + 16; a = 0x4000 + base % 0x4000
    ms = a; evp = a + 2
    ev = bytearray(b'\0\0' + b'\0\0')
    ev += bytes([2, 7, 2, 1, *ROUTE19, 7, 3, 1, *ROUTE19])
    ev += b'\0'
    ev += bytes([1, 0, 3, 0, 0, 0])                         # 看板 (3,0)：あとで ポインタ
    ev += bytes([1, SPR_GURU, 4 + 4, 2 + 4, 0x06, 0x00, 0xFF, 0xFF, 0xA0, 0x00, 0, 0, 0xFF, 0xFF])
    blob = ms_ev = bytes(ev)
    dude = a + len(blob); poster = dude + 3; td = poster + 3; tp = td + len(T_DUDE)
    blob = bytearray(blob)
    bgp = 2 + 2 + 11 + 1 + 1 + 3; blob[bgp:bgp + 2] = w16(poster)
    objp = 2 + 2 + 11 + 1 + 6 + 1 + 9; blob[objp:objp + 2] = w16(dude)
    blob += bytes([0x51]) + w16(td) + bytes([0x52]) + w16(tp) + T_DUDE + T_POSTER
    assert not any(g[base:base + len(blob)]) and base + len(blob) <= (NB + 1) * 0x4000
    g[base:base + len(blob)] = blob
    g[ah + 6] = NB; g[ah + 7:ah + 9] = w16(ms); g[ah + 9:ah + 11] = w16(evp)
    g[hh + 5] = g[h19 + 5]; g[hh + 6] = g[h19 + 6]
    log.append('19番道路の うみの いえ：(5,9) に ドア（$82）・ワープ → 12:04（なみのりオヤジ と ポスター、%02X:%04X）、(13,0) の カーペットを 柵に、'
               '19番道路の イベント %02X:%04X' % (NB, evp, sb, ea))


def fuchsia(g, log):
    # 像
    hg, ag = attr(g, FGYM); sb = g[ag + 6]; e = events(g, sb, r16(g, ag + 9))
    st = [p for p in e['bgs'] if g[p + 2] == 0]; ptrs = {r16(g, p + 3) for p in st}; assert len(ptrs) == 1, ptrs
    p1 = fo(sb, ptrs.pop()); assert g[p1] == 0x04
    p2 = fo(g[p1 + 1], r16(g, p1 + 2)); assert g[p2] == 0x04, g[p2:p2 + 4].hex()
    tb, ta = g[p2 + 1], r16(g, p2 + 2); t = fo(tb, ta)
    assert g[t:t + 5] == bytes([0x43, JANINE_CLS, 0x01, 0x01, 0x34]), g[t:t + 8].hex()
    sc = bytes([0x31]) + w16(EV_BEAT_E4) + bytes([0x09, 0, 0]) + bytes([0x43, KOGA_CLS, 1, 1, 0x04, tb]) + w16(ta + 4)
    j = len(sc); sc += bytes([0x43, JANINE_CLS, 1, 1, 0x04, tb]) + w16(ta + 4)
    sa = put_bank(g, NB, sc, 16); sc = bytearray(sc); sc[4:6] = w16(sa + j)
    g[fo(NB, sa):fo(NB, sa) + len(sc)] = sc
    g[p2 + 1] = NB; g[p2 + 2:p2 + 4] = w16(sa)
    log.append('セキチクジムの 像：ジョウトの リーグ前は キョウ（%02X:%04X）' % (NB, sa))
    # ポケモンセンター
    hp, ap = attr(g, FPC); sb = g[ap + 6]; e = events(g, sb, r16(g, ap + 9))
    ii = [k for k, p in enumerate(e['objs']) if g[p] == SPR_IMP]; assert len(ii) == 1
    p = e['objs'][ii[0]]; imp_id = ii[0] + 2
    g[p + 11:p + 13] = w16(EV_IMP_HIDE)
    q = fo(sb, r16(g, p + 9)); assert g[q] == 0x04
    o = fo(g[q + 1], r16(g, q + 2)); n = 0
    for k in range(60):
        if g[o + k] == 0x68 and g[o + k + 1] == 0x05 and g[o + k + 4] == 0x6A: g[o + k + 1] = imp_id; n += 1
    assert n == 2, n
    # マップの スクリプト：OBJECTS コールバックを 足す
    m = fo(sb, r16(g, ap + 7)); ns = g[m]; m2 = m + 1 + 4 * ns; nc = g[m2]
    old = bytes(g[m:m2 + 1 + 3 * nc])
    cb = bytes([0x31]) + w16(EV_BEAT_E4) + bytes([0x09, 0, 0, 0x33]) + w16(EV_IMP_HIDE) + b'\x8f' + \
        bytes([0x32]) + w16(EV_IMP_HIDE) + b'\x8f'
    cba = put_bank(g, sb, cb); cb = bytearray(cb); cb[4:6] = w16(cba + 10); g[fo(sb, cba):fo(sb, cba) + len(cb)] = cb
    new = old[:1 + 4 * ns] + bytes([nc + 1]) + old[2 + 4 * ns:] + bytes([2]) + w16(cba)
    ma = put_bank(g, sb, new); g[ap + 7:ap + 9] = w16(ma)
    log.append('セキチクの ポケモンセンター：アンズの まねの 子は $44 まで かくす（フラグ %03X、コールバック %02X:%04X）、回るのは 人物 %d'
               % (EV_IMP_HIDE, sb, cba, imp_id))
    # 19番道路の 人と 看板
    h19, a19 = attr(g, ROUTE19); sb = g[a19 + 6]; e = events(g, sb, r16(g, a19 + 9))
    MOVES = [((0x23, 8, 7), (9, 7, 0x09)), ((0x23, 13, 7), (12, 9, 0x08)), ((0x31, 9, 11), (9, 13, None))]
    done = []
    for p in e['objs']:
        for (spr, x, y), (nx, ny, mv) in MOVES:
            if g[p] == spr and g[p + 2] - 4 == x and g[p + 1] - 4 == y:
                g[p + 1] = ny + 4; g[p + 2] = nx + 4
                if mv is not None: g[p + 3] = mv
                done.append((x, y))
    assert len(done) == 3, done
    sg = [p for p in e['bgs'] if g[p] == 9 and g[p + 1] == 11]; assert len(sg) == 1; g[sg[0]] = 11
    log.append('19番道路：人と 看板を ピカチュウ版の 位置に')


def setup(E):
    global NB
    NB = E.next_bank; E.next_bank += 1
    return NB


def apply(g, log):
    house(g, log)
    fuchsia(g, log)
