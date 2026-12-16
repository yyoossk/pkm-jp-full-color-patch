"""報告の 直し（第140弾。phase_zzzzzzzzzzzzz_k139 の あと。クリスタル版の キットから、銀で 起きる ものだけ）
 1 19番道路（6,5）の 家：地形は ピカチュウ版（海の家が ある）なのに、イベントは 赤の もの（ワープ なし）で 入れなかった。
   (5,9) の ブロック 0x02 → 0x82（同じ 絵で 右下が ドア）、ワープ → (12,4)（クチバの つり人の 家。どこからも 入れない）。
   中は ピカチュウ版の なみのりオヤジ（「ラーメン　やきソバ／いかがですかー？」）と ポスター。地名・曲は 19番道路の もの。
   (13,0) の 古い ゲートの カーペット（0xA4、ワープ (6,3)）は 赤の 柵（0x1B）に もどし、ワープも 消す。
 2 セキチクの ポケモンセンター（17,10）：アンズの まねの 子は ジョウトの 四天王（$44）の あとだけ（フラグ $BAF ＝ $D782 bit7、
   マップの コールバック）。くるくる 回るのは この子（人 2。クリスタルの スクリプトの 5 は ちがう 人）。
 3 セキチクジムの 像：ジョウトの 四天王の 前は「キョウ にんてい トレーナー」、後は アンズ。
 4 19番道路の 人と 看板を ピカチュウ版の 位置に（クールトレーナー (8,7)→(9,7) 右向き・(13,7)→(12,9)、海パンやろう (9,11)→(9,13)、
   看板 (11,9)→(11,11)）。
 ※ サファリゾーンの 入口（26,85）の シーンは $D76A（フラグ $AE8〜$AEF）で、足した フラグ（$D752〜$D756・$D763・$D773・$D782・$D785）と
   かさならない → クリスタルの 問題は 起きない。"""
import os, sys, importlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools')); sys.path.insert(0, os.path.join(H, 'phases'))
from gsc import fo
TU = importlib.import_module('phase_zzzz_tutor')
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')


def r16(rom, o): return rom[o] | rom[o + 1] << 8
def w16(v): return bytes([v & 0xFF, v >> 8])


def hdr_off(rom, G, M):
    gt = fo(0x25, 0x40ED); return fo(0x25, r16(rom, gt + 2 * (G - 1))) + 9 * (M - 1)


ROUTE19, HOUSE, FPC = (6, 5), (12, 4), (17, 10)
T_DUDE = bytes.fromhex('00a5e3a0ab7fd4b78e194fb2b62633bdb6e3e657')     # ラーメン　やきソバ／いかがですかー？
T_POSTER = bytes.fromhex('00b3d0c97fb2b44f547f30b2b6de29b2e757')        # うみの　いえ／ポケモン　だいかんげい！
SPRITE_FISHING_GURU = 0x3B
EV_BEAT_E4 = 0x44
FLAG_IMP_HIDE = 0xBAF
JANINE_CLS, KOGA_CLS = 0x1A, 0x0F
STATUE = (0x77, 0x5A13)


def house(rom, log):
    h19, hh = hdr_off(rom, *ROUTE19), hdr_off(rom, *HOUSE)
    _, a19 = TU.header(rom, *ROUTE19); _, ah = TU.header(rom, *HOUSE)
    assert rom[h19 + 1] == 40 and (rom[a19 + 1], rom[a19 + 2]) == (27, 10)
    sb = rom[a19 + 6]
    ev = TU.read_events(rom, sb, r16(rom, a19 + 9))
    assert [w.hex() for w in ev['warps']] == ['000d030603'], [w.hex() for w in ev['warps']]
    evh = TU.read_events(rom, rom[ah + 6], r16(rom, ah + 9))
    assert [w.hex() for w in evh['warps']] == ['0702010c03', '0703010c03']
    blk = fo(rom[a19 + 3], r16(rom, a19 + 4))
    for (x, y), old, new in (((2, 4), 0x02, 0x82), ((6, 0), 0xA4, 0x1B)):
        o = blk + y * 10 + x; assert rom[o] == old, ((x, y), hex(rom[o])); rom[o] = new
    ev['warps'] = [bytes([9, 5, 1, *HOUSE])]
    # 4 人と 看板（ピカチュウ版の 位置）
    MOVES = [((0x23, 8, 7), (9, 7, 0x09)), ((0x23, 13, 7), (12, 9, 0x08)), ((0x31, 9, 11), (9, 13, None))]
    done = []
    for i, ob in enumerate(ev['objects']):
        for (spr, x, y), (nx, ny, mv) in MOVES:
            if ob[0] == spr and ob[2] - 4 == x and ob[1] - 4 == y:
                o = bytearray(ob); o[1] = ny + 4; o[2] = nx + 4
                if mv is not None: o[3] = mv
                ev['objects'][i] = bytes(o); done.append((x, y))
    assert len(done) == 3, done
    sg = [i for i, b in enumerate(ev['bgs']) if b[0] == 9 and b[1] == 11]
    assert len(sg) == 1; b = bytearray(ev['bgs'][sg[0]]); b[0] = 11; ev['bgs'][sg[0]] = bytes(b)
    rom[a19 + 9:a19 + 11] = w16(K5.Bank(rom, sb).put(TU.build_events(ev)))
    # 家：スクリプト・イベント・文
    hb = K5.CODE; bk = K5.Bank(rom, hb)
    td = bk.put(T_DUDE); tp = bk.put(T_POSTER)
    dude = bk.put(bytes([0x6A, 0x47, 0x4C]) + w16(td) + bytes([0x53, 0x49, 0x90]))    # faceplayer opentext writetext waitbutton closetext end
    poster = bk.put(bytes([0x47, 0x4C]) + w16(tp) + bytes([0x53, 0x49, 0x90]))
    ms = bk.put(b'\x00\x00')
    nev = {'pre': b'\x00\x00', 'warps': [bytes([7, 2, 1, *ROUTE19]), bytes([7, 3, 1, *ROUTE19])], 'coords': [],
           'bgs': [bytes([0, 3, 0]) + w16(poster)],
           'objects': [bytes([SPRITE_FISHING_GURU, 4 + 4, 2 + 4, 0x06, 0x00, 0xFF, 0xFF, 0xA0, 0x00]) + w16(dude) + b'\xff\xff']}
    for k in ev:
        if k not in nev: nev[k] = evh[k] if k in evh else ev[k]
    e = bk.put(TU.build_events(nev))
    rom[ah + 6] = hb; rom[ah + 7:ah + 9] = w16(ms); rom[ah + 9:ah + 11] = w16(e)
    rom[hh + 5] = rom[h19 + 5]; rom[hh + 6] = rom[h19 + 6]
    log.append('第140弾 1・4：19番道路の 海の家（ドア (5,9) → (12,4)、$%02X:%04X）・古い ゲートの カーペットを 柵に・人と 看板を ピカチュウ版の 位置に' % (hb, e))


def fuchsia(rom, log):
    bk = K5.Bank(rom, K5.CODE)
    # 3 像
    so = fo(*STATUE); assert rom[so] == 0x04
    sb, sa = rom[so + 1], r16(rom, so + 2); st = fo(sb, sa)
    assert rom[st:st + 4] == bytes([0x43, JANINE_CLS, 0x01, 0x01]), rom[st:st + 8].hex()
    j = bk.put(bytes([0x43, JANINE_CLS, 0x01, 0x01, 0x04, sb]) + w16(sa + 4))
    k = bk.put(bytes([0x31]) + w16(EV_BEAT_E4) + bytes([0x09]) + w16(j) + bytes([0x43, KOGA_CLS, 0x01, 0x01, 0x04, sb]) + w16(sa + 4))
    rom[so + 1] = K5.CODE; rom[so + 2:so + 4] = w16(k)
    # 2 ポケモンセンター
    _, ao = TU.header(rom, *FPC); msb = rom[ao + 6]
    ev = TU.read_events(rom, msb, r16(rom, ao + 9))
    ii = [i for i, o in enumerate(ev['objects']) if o[0] == 0xFC]; assert len(ii) == 1
    o = bytearray(ev['objects'][ii[0]]); o[11:13] = w16(FLAG_IMP_HIDE); ev['objects'][ii[0]] = bytes(o)
    imp_id = ii[0] + 2                                   # 第142弾：銀の マップの 人の 番号は 表の n番め＋2
    # $78 は いっぱい：イベントは その場で（フラグだけ）、マップの スクリプトも その場で
    #   [シーン 1（$7FF0 → $9E:$5D86 ＝ end）, コールバック 0] → [シーン 0, コールバック 1（OBJECTS、$7FF0 → $A1 へ farsjump）]
    eo = fo(msb, r16(rom, ao + 9)); i = rom.find(ev['objects'][ii[0]][:11], eo); assert 0 < i - eo < 0x60
    rom[i + 11:i + 13] = w16(FLAG_IMP_HIDE)
    mo = fo(msb, r16(rom, ao + 7))
    assert rom[mo:mo + 6] == bytes.fromhex('01 f0 7f 00 00 00'), rom[mo:mo + 6].hex()
    sc = fo(msb, 0x7FF0); assert rom[sc] == 0x04 and rom[fo(rom[sc + 1], r16(rom, sc + 2))] == 0x90
    cbj = bk.put(bytes([0x32]) + w16(FLAG_IMP_HIDE) + b'\x8f')
    cb = bk.put(bytes([0x31]) + w16(EV_BEAT_E4) + bytes([0x09]) + w16(cbj) + bytes([0x33]) + w16(FLAG_IMP_HIDE) + b'\x8f')
    rom[sc:sc + 4] = bytes([0x04, K5.CODE]) + w16(cb)
    rom[mo:mo + 6] = bytes([0, 1, 2, 0xF0, 0x7F, 0])
    # くるくる：スクリプト（$78:$7FF8 → farsjump）の applymovement 5 → この子
    s0 = fo(msb, r16(ev['objects'][ii[0]], 9)); assert rom[s0] == 0x04
    s = fo(rom[s0 + 1], r16(rom, s0 + 2)); n = 0
    for i in range(60):
        if rom[s + i] == 0x68 and rom[s + i + 1] == 0x05: rom[s + i + 1] = imp_id; n += 1
    assert n == 2, n
    log.append('第140弾 2・3：セキチクの ポケモンセンターの アンズの まねの 子（四天王の あと、人 %d を 回す）・ジムの 像（前は キョウ）' % imp_id)


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    house(rom, log)
    fuchsia(rom, log)
    return rom
