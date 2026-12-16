"""報告の 直し（第137弾。phase_zzzzzzzzzz_k135 の あと。クリスタル版の キットから、銀で 起きる ものだけ）
 1 シオンタウンの 曲・タワーの 曲の 波形 → phase_sound4_red（赤の Music_Lavender を $6E、波形 5 の 写し）。
 2 ポケモンタワー 2F の シゲル：(15,5)・(14,6) に 乗ると 向き合って 戦う（座標イベント 2つ）。戦いの あと 赤と 同じ 道順で 歩いて 去る。
 3 かくとう道場の ボール：からておうに 勝つ 前は 取れない。図鑑の 画面は 出す 間だけ「つかまえた」を 立てて 全部 出す（あとで もどす）。
 4 リュックの SELECT の 並び替え：選んだ 2つが 入れかわる（わざの 並び替え・赤と 同じ）。
 5 連れ歩きの 横・後ろの 絵：横向きの 白目（色1 の 1〜2 ドット）を 透明に して 白い 下じきで 白く。6 ドット 以上の かこまれた
   すき間は 下じきを 外す（71・130・144・151・170・183・196・229）。ギャラドスは 6コマ とも。
 6 回る 処理（$01:$4518）：向きを hVBlankCounter（$FF9D）から 決め、OBJECT_STEP_FRAME を 使わない（60fps の 歩きと ぶつかって ガタついた）。
 （旅館の こどもの 色・アジトの 矢印パネル（turn_in）は phase_zzzzzzzzzz_k135 で）
 銀では 起きない：ボックス整理の 連れ歩き（銀の パソコンに 手持ちへ 入れる 整理が ない）。"""
import os, sys, importlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools')); sys.path.insert(0, os.path.join(H, 'phases'))
from gsc import fo
TU = importlib.import_module('phase_zzzz_tutor')
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')


def r16(rom, o): return rom[o] | rom[o + 1] << 8
def w16(v): return bytes([v & 0xFF, v >> 8])


def put(rom, b, a, old, new):
    o = fo(b, a); assert bytes(rom[o:o + len(old)]) == old, (hex(b), hex(a), rom[o:o + len(old)].hex()); rom[o:o + len(new)] = new


# ---- 2 タワー 2F の シゲル
TOWER2F, RIVAL_OBJ, RIVAL_TALK, AFTER = (26, 13), 2, 0x7377, 0x7E65
W_X = 0xD9C9
DOWN, UP, LEFT, RIGHT = 0, 1, 2, 3
STEP = {DOWN: 0x0C, UP: 0x0D, LEFT: 0x0E, RIGHT: 0x0F}


def rival(rom, log, ctx=None):
    h, ao = TU.header(rom, *TOWER2F); sb = rom[ao + 6]; assert sb == 0x7B
    ev = TU.read_events(rom, sb, r16(rom, ao + 9))
    assert ev['coords'] == [] and len(ev['objects']) == 2
    ob = ev['objects'][0]; flag = ob[11] | ob[12] << 8
    assert ob[1] == 5 + 4 and ob[2] == 14 + 4 and (ob[9] | ob[10] << 8) == RIVAL_TALK
    o = fo(sb, AFTER)
    tail = bytes([0x6D, RIVAL_OBJ, 0x33]) + w16(flag) + bytes([0x81, 0x90])
    assert rom[o:o + 6] == bytes([0x7E, 0x60, 0x00, 0x47, 0x4B, sb]) and rom[o + 8:o + 10] == b'\x53\x49' and rom[o + 10:o + 17] == tail, rom[o:o + 17].hex()
    bk = K5.Bank(rom, sb)
    # 座標イベントの スクリプト
    S = {}
    ce = bk.put(b'\x90')
    for lab, pdir, rdir in (('c1', LEFT, RIGHT), ('c2', UP, DOWN)):
        S[lab] = bk.put(bytes([0x31]) + w16(flag) + bytes([0x09]) + w16(ce) +
                        bytes([0x75, 0, pdir, 0x75, RIVAL_OBJ, rdir, 0x67, RIVAL_OBJ, 0x03]) + w16(RIVAL_TALK))
    ml = bk.put(bytes([STEP[d] for d in (DOWN, DOWN, RIGHT, RIGHT, RIGHT, RIGHT, DOWN, DOWN)]) + b'\x47')
    mr = bk.put(bytes([STEP[d] for d in (RIGHT, DOWN, DOWN, RIGHT, DOWN, DOWN, RIGHT, RIGHT)]) + b'\x47')
    # 戦いの あと：主人公が 右（x=15）なら 下・右…（ml）、それ以外は 右・下…（mr）。そのあと もとの 終わり（消える）
    ad_tail = bk.put(tail)
    al = bk.put(bytes([0x68, RIVAL_OBJ]) + w16(ml) + bytes([0x03]) + w16(ad_tail))
    aft = bk.put(bytes([0x19]) + w16(W_X) + bytes([0x06, 15]) + w16(al) +
                 bytes([0x68, RIVAL_OBJ]) + w16(mr) + bytes([0x03]) + w16(ad_tail))
    for (x, y, lab) in ((15, 5, 'c1'), (14, 6, 'c2')):
        ev['coords'].append(bytes([0xFF, y, x, 0]) + w16(S[lab]) + b'\0\0')
    data = TU.build_events(ev); ea = bk.put(data); rom[ao + 9:ao + 11] = w16(ea)
    rom[o + 10:o + 13] = bytes([0x03]) + w16(aft)
    if ctx is not None: ctx['k137_rival'] = {'jmp': AFTER + 10, 'aft': aft}
    log.append('第137弾 2：タワー 2F の シゲル：(15,5)・(14,6) の 座標イベント、戦いの あと 歩いて 去る（$7B:$%04X）' % aft)


# ---- 3 かくとう道場
DOJO, DOJO_BANK, BEAT_MASTER, GOT_HITMON, DEX = (25, 3), 0x65, 0x9D2, 0x9D3, 0x6A1C
W_SCRIPT_VAR, W_DEX_CAUGHT = 0xD165, 0xDB78


def dojo(rom, log):
    from jptext import enc
    bk = K5.Bank(rom, DOJO_BANK)
    t = bk.put(b'\x00' + enc('からておうに　かたないと') + b'\x4f' + enc('もらえない　みたいだ！') + b'\x57')
    nt = bk.put(bytes([0x52]) + w16(t))                  # jumptext
    d2 = bk.put(bytes([0xFA]) + w16(W_SCRIPT_VAR) + bytes([0x3D, 0x4F, 0xCB, 0x3F, 0xCB, 0x3F, 0xCB, 0x3F,
                0x5F, 0x16, 0x00, 0x21]) + w16(W_DEX_CAUGHT) + bytes([0x19, 0x7E, 0xF5, 0xE5,
                0x79, 0xE6, 0x07, 0x47, 0x3E, 0x01, 0x04, 0x18, 0x01, 0x87, 0x05, 0x20, 0xFC, 0xB6, 0x77,
                0xCD]) + w16(DEX) + bytes([0xE1, 0xF1, 0x77, 0xC9]))
    h, ao = TU.header(rom, *DOJO); sb = rom[ao + 6]; assert sb == DOJO_BANK
    ev = TU.read_events(rom, sb, r16(rom, ao + 9)); n = 0
    for ob in ev['objects']:
        if ob[0] != 0x79: continue
        a = ob[9] | ob[10] << 8; q = fo(sb, a)
        assert rom[q] == 0x31 and r16(rom, q + 1) == GOT_HITMON and rom[q + 3] == 0x09 and r16(rom, q + 4) == a + 6, rom[q:q + 8].hex()
        rom[q:q + 6] = bytes([0x31]) + w16(BEAT_MASTER) + bytes([0x08]) + w16(nt)
        assert rom[q + 10:q + 14] == bytes([0x0E, DOJO_BANK]) + w16(DEX), rom[q + 6:q + 14].hex()
        rom[q + 12:q + 14] = w16(d2); n += 1
    assert n == 2
    log.append('第137弾 3：かくとう道場の ボール：からておうに 勝つ まで 取れない・図鑑を 全部 出す（$65:$%04X）' % d2)


# ---- 4 リュック
def bag(rom, log):
    BELOW, ABOVE, W_SWITCH, W_CURSOR, GET_NTH = 0x4880, 0x48B0, 0xCFCD, 0xCEE2, 0x4992
    ob, oa = fo(9, BELOW), fo(9, ABOVE)
    assert rom[ob:ob + 4] == bytes([0xFA, 0xCD, 0xCF, 0xCD]) and rom[oa:oa + 4] == bytes([0xFA, 0xCD, 0xCF, 0xCD])
    lo, hi = W_SWITCH & 0xFF, W_SWITCH >> 8
    code = bytes([0xFA, lo, hi, 0xCD]) + w16(GET_NTH) + bytes([0xE5, 0xFA]) + w16(W_CURSOR) + bytes([0xCD]) + w16(GET_NTH) + \
        bytes([0x54, 0x5D, 0xE1, 0x1A, 0xF5, 0x7E, 0x12, 0xF1, 0x22, 0x13, 0x0D, 0x20, 0xF6, 0xAF, 0xEA, lo, hi, 0xC9])
    assert len(code) <= ABOVE - BELOW
    rom[ob:ob + len(code)] = code
    rom[oa:oa + 3] = bytes([0xC3]) + w16(BELOW)
    log.append('第137弾 4：リュックの 並び替えは 入れかえ（$09:$%04X）' % BELOW)


# ---- 5 連れ歩きの 絵
FW_GFX, FW_MASK, T, BIG, GYARADOS = 0x50, 0x57, 64, 6, 129


def unpack(d):
    px = [[0] * 16 for _ in range(16)]
    for k, (ox, oy) in enumerate(((0, 0), (8, 0), (0, 8), (8, 8))):
        t = d[k * 16:k * 16 + 16]
        for y in range(8):
            for x in range(8): px[oy + y][ox + x] = ((t[y * 2] >> (7 - x)) & 1) | (((t[y * 2 + 1] >> (7 - x)) & 1) << 1)
    return px


def pack(px):
    out = bytearray()
    for ox, oy in ((0, 0), (8, 0), (0, 8), (8, 8)):
        for y in range(8):
            lo = hi = 0
            for x in range(8):
                c = px[oy + y][ox + x]; lo |= (c & 1) << (7 - x); hi |= (c >> 1) << (7 - x)
            out += bytes([lo, hi])
    return bytes(out)


def comps(px, val, skip=()):
    done = set(skip); out = []
    for y in range(16):
        for x in range(16):
            if px[y][x] == val and (x, y) not in done:
                c = []; s = [(x, y)]
                while s:
                    p = s.pop()
                    if p in done: continue
                    done.add(p); c.append(p)
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        a, b = p[0] + dx, p[1] + dy
                        if 0 <= a < 16 and 0 <= b < 16 and px[b][a] == val and (a, b) not in done: s.append((a, b))
                out.append(c)
    return out


def outside(px):
    seen = set(); st = [(x, y) for x in range(16) for y in (0, 15)] + [(x, y) for y in range(16) for x in (0, 15)]
    st = [q for q in st if px[q[1]][q[0]] == 0]
    while st:
        x, y = st.pop()
        if (x, y) in seen: continue
        seen.add((x, y))
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if 0 <= a < 16 and 0 <= b < 16 and px[b][a] == 0 and (a, b) not in seen: st.append((a, b))
    return seen


def eyes(px):
    res = []
    for c in comps(px, 1):
        if len(c) > 2 or max(y for x, y in c) >= 10 or max(x for x, y in c) >= 9: continue   # 第142弾：頭の 前（左）半分 だけ
        nb = set()
        for x, y in c:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                a, b = x + dx, y + dy
                if 0 <= a < 16 and 0 <= b < 16: nb.add(px[b][a])
        if 3 in nb and 2 in nb: res += c
    return res


def icons(rom, log):
    n_eye = set(); n_big = set()
    for idx in range(251):
        o = (FW_GFX + idx // 42) * 0x4000 + (idx % 42) * 384
        m = (FW_MASK + idx // 42) * 0x4000 + (idx % 42) * 384
        gy = idx == GYARADOS
        for f in (range(6) if gy else (1, 2, 4, 5)):
            px = unpack(rom[o + f * T:o + (f + 1) * T]); mk = unpack(rom[m + f * T:m + (f + 1) * T])
            ch = False; e = []
            if f in (2, 5):
                e = eyes(px)
                for x, y in e: px[y][x] = 0; mk[y][x] = 1; ch = True
                if e: n_eye.add(idx + 1)
            q = [row[:] for row in px]
            for x, y in e: q[y][x] = 1
            out = outside(q)
            for c in comps(q, 0, out):
                if len(c) >= BIG and (gy or any(mk[y][x] for x, y in c)):
                    for x, y in c: mk[y][x] = 0
                    ch = True; n_big.add(idx + 1)
            if ch:
                rom[o + f * T:o + (f + 1) * T] = pack(px)
                rom[m + f * T:m + (f + 1) * T] = pack([[c & 1 for c in row] for row in mk])
    log.append('第137弾 5：連れ歩きの 横の 白目 %d 種類・すき間 %s' % (len(n_eye), sorted(n_big)))


# ---- 6 回る 処理
def spin(rom, log):
    o = 0x4518
    old = bytes.fromhex('210c00097ee6f05f7e3ce60f57fe04380816007bc610e6305f7ab377cb33160021434519 7e2108000977c9'.replace(' ', ''))
    new = bytes.fromhex('f09d1f1fe6035f160021434519 7e2108000977c9'.replace(' ', ''))
    assert bytes(rom[o:o + len(old)]) == old, rom[o:o + len(old)].hex()
    rom[o:o + len(old)] = new + bytes(len(old) - len(new))
    log.append('第137弾 6：回る 処理（$01:$4518）の 向きを hVBlankCounter から')


# ---- 7 旅館の こども（第135弾の 続き）：パレット 3 は 水の 色の 動き（AnimateWaterPalette $3F:$44F2）が 色0 を
#      まわして いて、こどもの 顔が 色0・1・2 と ちらついた。タイルセット 41 の 動きの 表を 写して その 1つを 何もしない（$452D）に。
def hotel_anim(rom, log):
    AB, OLD, LEN, NEW, AWP, NOP = 0x3F, 0x41DA, 76, 0x7F40, 0x44F2, 0x452D
    e = fo(0xE1, 0x4000) + 15 * 41
    assert r16(rom, e + 9) == OLD
    lst = bytearray(rom[fo(AB, OLD):fo(AB, OLD) + LEN]); n = 0
    for i in range(0, LEN, 4):
        if r16(lst, i + 2) == AWP: lst[i + 2:i + 4] = w16(NOP); n += 1
    assert n == 1 and not any(rom[fo(AB, NEW):fo(AB, NEW) + LEN])
    rom[fo(AB, NEW):fo(AB, NEW) + LEN] = lst
    rom[e + 9:e + 11] = w16(NEW)
    log.append('第137弾 7：タイルセット 41 の 動きの 表 → $3F:$%04X（水の 色の 動き なし）' % NEW)


# ---- 1 シオンタウンの マップ：曲 $0E（金銀の アレンジ）→ $6E（赤の Music_Lavender、phase_sound4_red）
def lavender(rom, log):
    gt = fo(0x25, 0x40ED); starts = sorted(fo(0x25, r16(rom, gt + 2 * g)) for g in range(26)); n = []
    for g in range(1, 27):
        p_ = fo(0x25, r16(rom, gt + 2 * (g - 1))); later = [q for q in starts if q > p_]
        for hp in range(p_, min(later) if later else p_ + 9 * 200, 9):
            if rom[hp + 6] == 0x0E: rom[hp + 6] = 0x6E; n.append((g, (hp - p_) // 9 + 1))
    assert (18, 4) in n, n
    log.append('第137弾 1：シオンタウンの 曲 $0E → $6E：%s' % n)


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    lavender(rom, log)
    hotel_anim(rom, log)
    rival(rom, log, ctx)
    dojo(rom, log)
    bag(rom, log)
    icons(rom, log)
    spin(rom, log)
    return rom
