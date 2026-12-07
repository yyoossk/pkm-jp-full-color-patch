"""第134弾（報告の 直し、クリスタル版 Ver.1.4.4）を 金へ。
 1 サント・アンヌ号 3F の 階段（x19 y3）：当たりが 右向きの 出口マット（$7E）で、右の 壁に 押した ときだけ 2F へ 降りた。
   船の タイルセット（金 34）の ブロック $1C の 右下を 乗れば 降りる 階段（$73）に（$1C を 使うのは 3F だけ）。
 2 サント・アンヌ号 2F の 客室 一番左の 人（1,2）：セリフだけで カビゴンを 見せなかった。こっちを 向く → セリフ →
   空の 文で 箱を 消す → カビゴンの 絵と 鳴き声 → ボタン → 閉じる（<POKEMON> の 字は 絵の 下に なるので ポケモン と 書く）。
 3 前の 版で 人物の 絵の 番号を かえた 所で レポートを 書いた セーブ：古い 番号の 絵の まま 出る（金では ニドランの 家の
   $82 → 第126弾 $E3 が 人の 姿に、メラニーの 家の $93・$85 → 第131弾 $E4・$E5）。05:4000 の 人物の 絵の フックで、
   その マップに いる ときだけ 古い 番号を 新しい 番号と して 読む。（12・16番道路の カビゴンは 金では 番号を かえていない）
 4 あなをほる などで 相手の 背の 高い ポケモンの 頭の てっぺん（画面の 0行目）が 残る：0行目の SCY は VBlank の hSCY で
   決まり、演出の 表（LYOverrides）で 動かない（行の 割りこみが VBlank の あとに 遅れると 表の 144〜153番 ＝ 0 も 書く）。戦闘アニメの 毎フレーム（33:4160 の _ExecuteBGEffects の あと）、
   SCY の 演出が 0行目から 始まる 間は hSCY と 表の 144〜153番を その フレームの 表の 0番に そろえ、終わったら 0 に 戻す（$FFCB に 印）。
 6 ジョウトに 着く 前（イベントフラグ $34C）の トレーナーカード：1ページ目から ジョウトの バッジの ページへ 進んでいた。
   着く 前は 1ページ目 → カントーの ページ、着いた 後は ジョウト → カントー → 1ページ目（使われて いなかった 3ページ目。
   絵は 赤の gfx/trainer_card/badges.png の 顔・バッジ、開いて いる 間だけ 顔の 色を カントー用に）。
 7 ジョウトに 着く 前の ポケギアの「今日の できごと」（追加機能パッチの 45:6C00）：着く 前は 元の
   「ボタンを おすと ポケギアを しゅうりょうします」。
 5（ジムリーダーの セリフ）は 金では 当てはまらない：金の ジムリーダーは 金の わざマシンを わたし、セリフも その わざ
   （カスミ 11 にほんばれ など）。マチスは 金の マップの まま（わざマシンを わたさない）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check'))
import gold_hfi
from gold_safari import A


def fo(b, a): return b * 0x4000 + a - 0x4000
def w16(v): return bytes([v & 0xFF, v >> 8])
def r16(g, o): return g[o] | g[o + 1] << 8


def tail(g, b, pad=2):
    B = g[b * 0x4000:(b + 1) * 0x4000]; e = len(B)
    while e and B[e - 1] == 0: e -= 1
    return 0x4000 + e + pad


def put_tail(g, b, data, pad=2):
    a = tail(g, b, pad); assert a + len(data) <= 0x8000, ('あきが ない', hex(b), len(data), hex(a))
    g[fo(b, a):fo(b, a) + len(data)] = data; return a


def expect(g, o, h):
    assert bytes(g[o:o + len(bytes.fromhex(h))]) == bytes.fromhex(h), (hex(o), g[o:o + len(bytes.fromhex(h))].hex(' '))


def objects(g, key):
    from redmap import port_maps
    at = port_maps(bytearray(g))[key]['attr']; sb = at['scbank']; ev = fo(sb, at['events'])
    o = ev + 2; o += 1 + 5 * g[o]; o += 1 + 8 * g[o]; o += 1 + 5 * g[o]; n = g[o]; o += 1
    return sb, [o + 13 * i for i in range(n)]


# ---------------------------------------------------------------- 1 サント・アンヌ号 3F の 階段
SSANNE_3F, STAIRS_BLK = (26, 43), 0x1C


def stairs(g, log):
    from redmap import port_maps
    M = port_maps(bytearray(g)); m = M[SSANNE_3F]; ts = m['ts']
    assert m['blk'][1 * m['w'] + m['w'] - 1] == STAIRS_BLK          # (19,3) は 2段目の 右はし の ブロック
    users = [k for k, v in M.items() if v['ts'] == ts and STAIRS_BLK in bytes(v['blk'])]
    assert users == [SSANNE_3F], users
    TS = fo(g[0x2DB8 + 19], r16(g, 0x2DB9)); t = TS + 15 * ts
    co = fo(g[t + 6], r16(g, t + 7)) + 4 * STAIRS_BLK + 3
    assert g[co] == 0x7E, hex(g[co])
    g[co] = 0x73
    log.append('第134弾 1 サント・アンヌ号 3F の 階段：タイルセット %d ブロック $%02X の 右下 $7E → $73（%X）' % (ts, STAIRS_BLK, co))


# ---------------------------------------------------------------- 2 サント・アンヌ号 2F 客室の 人
ROOMS_2F, GENT_XY, SNORLAX = (26, 49), (1, 2), 0x8F
SET_SEEN = 0x3530          # 金（日本版）SetSeenMon
SEEN_ASM = None            # （バンク, 住所）：apply で きめる
# 金の スクリプト命令：faceplayer 6A / opentext 47 / writetext 4C / waitbutton 53 / pokepic 55 / closepokepic 56 / cry 83 /
# closetext 49 / end 90（pokegold macros/scripts/events.asm。金 日本版も 同じ 番号）


def gentleman(g, log):
    import jpchar
    sb, objs = objects(g, ROOMS_2F)
    hit = [p for p in objs if g[p + 2] - 4 == GENT_XY[0] and g[p + 1] - 4 == GENT_XY[1]]; assert len(hit) == 1
    p = hit[0]; sc = r16(g, p + 9); s = fo(sb, sc)
    assert g[s] == 0x51, g[s:s + 3].hex(' ')                                       # jumptextfaceplayer
    tp = fo(sb, r16(g, s + 1)); te = g.index(0x57, tp)
    txt = bytes(g[tp:te + 1]); assert txt.count(0x54) == 1, jpchar.decode(txt)
    txt = txt.replace(b'\x54', jpchar.encode('ポケモン'))
    a = tail(g, sb); ta = a; empty = ta + len(txt)
    # 第135弾：カビゴンを 見せる 前に 図鑑の「見た」（callasm：ld a, カビゴン - 1 / call SetSeenMon）
    seen = SEEN_ASM
    script = (bytes([0x6A, 0x47, 0x4C]) + w16(ta) + bytes([0x53, 0x4C]) + w16(empty) + bytes([0x0E, seen[0]]) + w16(seen[1])
              + bytes([0x55, SNORLAX, 0x83]) + w16(SNORLAX) + bytes([0x53, 0x56, 0x49, 0x90]))
    blob = txt + b'\x00\x57' + script
    a2 = put_tail(g, sb, blob); assert a2 == a
    sa = ta + len(txt) + 2
    g[p + 9:p + 11] = w16(sa)
    log.append('第134弾 2 サント・アンヌ号 2F 客室の 人：カビゴンの 絵と 鳴き声（スクリプト %02X:%04X）' % (sb, sa))


# ---------------------------------------------------------------- 3 古い セーブの 人物の 絵の 番号
OLD_IDS = [((14, 3), 0x82, 0xE3),                    # ニドランの 家（第126弾）
           ((26, 73), 0x93, 0xE4), ((26, 73), 0x85, 0xE5)]   # メラニーの 家（第131弾）
MAPG, MAPN = 0xD9C6, 0xD9C7


def old_sprites(g, log):
    o = fo(5, 0x4000)
    assert g[o] == 0xCD and r16(g, o + 1) == gold_hfi.HFI, g[o:o + 8].hex(' ')
    body = r16(g, o + 3)
    # 新しい 番号の 人が その マップに いる こと（古い セーブ でない ときは 新しい 番号）
    for (key, old, new) in OLD_IDS:
        sb, objs = objects(g, key); assert any(g[p] == new for p in objs), (key, hex(new))
    tbl = b''.join(bytes([k[0], k[1], old, new]) for k, old, new in OLD_IDS) + b'\x00'
    ta = gold_hfi.put(g, tbl)
    a = A(gold_hfi.here())
    a.db(0xE5, 0xD5, 0x5F, 0x21); a.dw(ta)                       # push hl / push de / ld e,a / ld hl,表
    a.L('lp'); a.db(0x2A, 0xA7); a.jr(0x28, 'done')             # ld a,[hli] / and a / jr z
    a.db(0x57, 0xFA); a.dw(MAPG); a.db(0xBA); a.jr(0x20, 'n3')  # ld d,a / ld a,[グループ] / cp d / jr nz
    a.db(0xFA); a.dw(MAPN); a.db(0xBE); a.jr(0x20, 'n3')        # ld a,[番号] / cp [hl] / jr nz
    a.db(0x23, 0x2A, 0xBB); a.jr(0x20, 'n1')                    # inc hl / ld a,[hli] / cp e / jr nz
    a.db(0x5E); a.jr(0x18, 'done')                              # ld e,[hl] / jr done
    a.L('n3'); a.db(0x23, 0x23)
    a.L('n1'); a.db(0x23); a.jr(0x18, 'lp')
    a.L('done'); a.db(0x7B, 0xD1, 0xE1, 0xC3); a.dw(body)       # ld a,e / pop de / pop hl / jp もとの 本体
    code = a.fin(); ca = gold_hfi.put(g, code); assert ca == a.base
    g[o + 3:o + 5] = w16(ca)
    log.append('第134弾 3 古い セーブの 人物の 絵：ニドランの 家 $82→$E3・メラニーの 家 $93→$E4・$85→$E5（7E:%04X）' % ca)


# ---------------------------------------------------------------- 4 あなをほる などの 0行目
ANIM_BANK, EXEC_CALL, EXEC_BG = 0x33, 0x4160, 0x4A6B
H_LCDC, H_LYSTART, H_SCY, H_FLAG = 0xC8, 0xC9, 0xD2, 0xCB      # $FFCB：hram の あき（ds 1）
LY_BACKUP, LY_LIVE = 0xC800, 0xC700


def dig_line0(g, log):
    expect(g, fo(ANIM_BANK, EXEC_CALL - 3), 'cd 2e 42 cd 6b 4a cd ad 48 cd 2e 3c')
    a = A(gold_hfi.here())
    a.db(0xF0, H_LCDC, 0xFE, 0x42); a.jr(0x20, 'off')           # SCY の 演出？
    a.db(0xF0, H_LYSTART, 0xA7); a.jr(0x20, 'off')              # 0行目から？
    a.db(0xFA); a.dw(LY_BACKUP); a.db(0xE0, H_SCY)              # hSCY = 表の 0番
    a.db(0xCD); a.dw('fill')                                    # 表の 144〜153番も（VBlank の あとに 遅れて 来る 行の 割りこみ）
    a.db(0x3E, 0x01, 0xE0, H_FLAG, 0xC9)
    a.L('off'); a.db(0xF0, H_FLAG, 0xA7, 0xC8)                  # 前の フレームで そろえて いなければ そのまま
    a.db(0xAF, 0xE0, H_FLAG, 0xE0, H_SCY, 0xCD); a.dw('fill'); a.db(0xC9)
    a.L('fill'); a.db(0xC5, 0x21); a.dw(LY_LIVE + 144); a.db(0x06, 10)   # push bc / ld hl / ld b,10
    a.L('fl'); a.db(0x22, 0x05); a.jr(0x20, 'fl'); a.db(0xC1, 0xC9)
    code = a.fin(); ca = gold_hfi.put(g, code); assert ca == a.base
    stub = bytes([0xCD]) + w16(EXEC_BG) + bytes([0xCD]) + w16(gold_hfi.HFI) + w16(ca) + bytes([0xC9])
    sa = put_tail(g, ANIM_BANK, stub)
    g[fo(ANIM_BANK, EXEC_CALL) + 1:fo(ANIM_BANK, EXEC_CALL) + 3] = w16(sa)
    log.append('第134弾 4 あなをほる などの 0行目：%02X:%04X → %02X:%04X（本体 7E:%04X）' % (ANIM_BANK, EXEC_CALL, ANIM_BANK, sa, ca))


# ---------------------------------------------------------------- 6・7 ジョウトに 着く 前
EV_ARRIVED = 0x34C
FLAG = 0xD7AA + EV_ARRIVED // 8
MASK = 1 << (EV_ARRIVED % 8)
B = 9
W_JT, W_KANTO = 0xCE57, 0xD570
P1_RIGHT, P2, P3, P3_LOAD, JT = 0x5141, 0x517F, 0x51D7, 0x51AA, 0x50FB
CLEARSPRITES, PRINTTEXT = 0x30BB, 0x0F30
ANIM, OAMUPD, JOHTO_OAM = 0x53A5, 0x53B5, 0x5436
LEADER_GFX, LEADER_GFX2, BADGE_GFX, BADGE_GFX2 = 0x5780, 0x5CE0, 0x6240, 0x6500
BGPALS1, BGPALS2, H_PALUPD, H_JOYLAST = 0xC200, 0xC280, 0xE7, 0xAB
GD_HOOK, GD_BANK, GD_ADDR, PRESS_TEXT = 0x4E5F, 0x45, 0x6C00, 0x5449
H_SWAP = 0xA3                                        # hUnusedByte（金は 書く だけで 読まない）
RED_BADGES = '/home/claude/work/mod/ref/pokered/gfx/trainer_card/badges.png'


def _rgb(*cs): return b"".join(w16(r | g_ << 5 | b << 10) for r, g_, b in cs)


KANTO_PALS = b''.join(_rgb((31, 31, 31), skin, hair, (0, 0, 0)) for skin, hair in [
    ((29, 21, 17), (31, 13, 3)),      # 2 カスミ：オレンジの 髪
    ((27, 19, 13), (31, 27, 6)),      # 3 マチス：金髪
    ((30, 22, 19), (7, 6, 11)),       # 4 エリカ：黒髪
    ((27, 18, 13), (15, 7, 19)),      # 5 キョウ：むらさき
    ((30, 22, 19), (6, 5, 9)),        # 6 ナツメ：黒髪
    ((28, 19, 15), (22, 22, 22)),     # 7 カツラ：白
])
KANTO_NAMES = ['タケシ', 'カスミ', 'マチス', 'エリカ', 'キョウ', 'ナツメ', 'カツラ', 'サカキ']
JOHTO_NAMES = ['ハヤト', 'ツクシ', 'アカネ', 'マツバ', 'シジマ', 'ミカン', 'ヤナギ', 'イブキ']
GLYPHS = {
    'タ': '........ ..#..... ..#####. .#....#. #.##.#.. ....#... ..##.... ........',
    'ケ': '........ .#...... .######. #...#... ....#... ...#.... .##..... ........',
    'ス': '........ .#####.. .....#.. ....#... ...##... ..#..#.. ##....#. ........',
    'チ': '........ ....##.. .###.... ...#.... #######. ...#.... ..#..... ........',
    'エ': '........ ........ .#####.. ...#.... ...#.... ...#.... #######. ........',
    'リ': '........ .#...#.. .#...#.. .#...#.. .....#.. ....#... ..##.... ........',
    'ョ': '........ ........ ..####.. .....#.. ..####.. .....#.. ..####.. ........',
    'ウ': '........ ...#.... .######. .#....#. ......#. .....#.. ..###... ........',
    'メ': '........ .....#.. .....#.. .##.#... ...#.... ..#.##.. ##...... ........',
    'ラ': '........ .#####.. ........ .######. ......#. .....#.. ..###... ........',
    'サ': '........ ..#..#.. #######. ..#..#.. ..#..#.. ....#... ..##.... ........',
}
REMAP = {0: {2: 3}}       # タケシ：パレット 1 は カードの わくと 同じ（ハヤトの 青い 髪）なので 髪を 黒に


def _glyph(s):
    out = b''
    for row in s.split():
        v = sum(1 << (7 - x) for x, c in enumerate(row) if c == '#'); out += bytes([v, v])
    return out


def _tile(px):
    out = b''
    for row in px:
        lo = sum((c & 1) << (7 - x) for x, c in enumerate(row)); hi = sum((c >> 1) << (7 - x) for x, c in enumerate(row))
        out += bytes([lo, hi])
    return out


def _red_gfx():
    from PIL import Image
    im = Image.open(RED_BADGES).convert('L')
    px = [[3 - im.getpixel((x, y)) // 85 for x in range(16)] for y in range(im.size[1])]
    faces, badges = [], []
    for i in range(8):
        f = px[32 * i:32 * i + 16]; b = px[32 * i + 16:32 * i + 32]
        f = [[REMAP.get(i, {}).get(c, c) for c in r] for r in f]
        wide = [[0] * 4 + r + [0] * 4 for r in f]
        faces.append([_tile([r[8 * tx:8 * tx + 8] for r in wide[8 * ty:8 * ty + 8]]) for ty in range(2) for tx in range(3)])
        badges.append(b''.join(_tile([r[8 * tx:8 * tx + 8] for r in b[8 * ty:8 * ty + 8]]) for ty in range(2) for tx in range(2)))
    return faces, badges


def kanto_gfx(g):
    sheet = bytearray(g[fo(B, LEADER_GFX):fo(B, LEADER_GFX) + 86 * 16])
    have = {}
    for i, n in enumerate(JOHTO_NAMES):
        for j, ch in enumerate(n):
            have.setdefault(ch, bytes(sheet[(10 * i + 1 + j) * 16:(10 * i + 2 + j) * 16]))
    faces, badges = _red_gfx()
    for i, n in enumerate(KANTO_NAMES):
        for j, ch in enumerate(n):
            sheet[(10 * i + 1 + j) * 16:(10 * i + 2 + j) * 16] = have.get(ch) or _glyph(GLYPHS[ch])
        for k in range(6):
            sheet[(10 * i + 4 + k) * 16:(10 * i + 5 + k) * 16] = faces[i][k]
    bad = bytearray(g[fo(B, BADGE_GFX):fo(B, BADGE_GFX) + 44 * 16])
    for i in range(8): bad[64 * i:64 * i + 64] = badges[{4: 5, 5: 4}.get(i, i)]   # 4・5 は 入れかえ（上の H_SWAP）
    return bytes(sheet), bytes(bad)


def johto(g, log, nb):
    at = lambda a: fo(B, a)
    def put(a, old, new):
        o = at(a); old = bytes.fromhex(old); assert bytes(g[o:o + len(old)]) == old, (hex(a), g[o:o + len(old)].hex())
        assert len(new) <= len(old); g[o:o + len(new)] = new
    flag = b'\xfa' + w16(FLAG) + bytes([0xE6, MASK])
    jt = b'\xea' + w16(W_JT)
    # 1ページ目：A・右 → ジョウトに 着いた 後は 2ページ目（ジョウト）、前は 3ページ目（カントー）
    put(P1_RIGHT, '3e02ea57cec9 fa70d5a7c83e04ea57cec9', flag + bytes.fromhex('3e02 2002 3e04') + jt + b'\xc9')
    # 2ページ目：左 → 1ページ目（元の まま）、右 → 3ページ目（使われて いなかった KantoBadgeCheck の 所）
    put(P2 + 0x11, '2001c9 3e00ea57cec9 fa70d5a7c83e04ea57cec9',
        bytes.fromhex('2807 00 3e00') + jt + b'\xc9' + bytes.fromhex('7ee610c8 3e04') + jt + b'\xc9')
    # 新しい バンク：3ページ目の 顔の 色（wBGPals2 の パレット 2〜7）と、3ページ目から 出る ときに 色を 戻す
    def copy_pals(src):
        return b'\x21' + w16(src) + b'\x11' + w16(BGPALS2 + 16) + bytes.fromhex('0e30 2a12130d20fa 3e01') + bytes([0xE0, H_PALUPD])
    # カードの バッジの 表は ジョウトの もの：ビット 4 は 6番目、ビット 5 は 5番目の 場所に 出る（ミカン・シジマ）。
    # カントーは ビット 4 が キョウ（5番目）・5 が ナツメ（6番目）なので、開く ときに 4 と 5 を 入れかえた 値を
    # hUnusedByte（$FFA3）に 作り、KAnim は それを 読む（バッジの 絵も 4 と 5 を 入れかえる）
    swap = (b'\xfa' + w16(W_KANTO) + bytes.fromhex('4f e6cf 47 79 e610 87 b0 47 79 e620 0f b0') + bytes([0xE0, H_SWAP]))
    restore_at = 0x4000 + 16
    restore = (copy_pals(BGPALS1 + 16) + bytes([0xF0, H_JOYLAST]) + bytes.fromhex('e610 3e00 200a') + flag
               + bytes.fromhex('3e02 2001 af') + jt + b'\xc9')
    pals_at = restore_at + len(restore)
    kp_at = pals_at + len(KANTO_PALS)
    kp = swap + copy_pals(pals_at) + b'\xc3' + w16(CLEARSPRITES)
    blob = restore + KANTO_PALS + kp
    end_at = kp_at + len(kp)
    o = fo(nb, restore_at); assert not any(g[o:o + len(blob)]); g[o:o + len(blob)] = blob
    # バンク 9：KAnim（カントーの バッジの 数で 光らせる。+5 ＝ すぐ 描く）
    expect(g, at(ANIM), 'f09de607c0fa58ce3ce607ea58ce'); expect(g, at(OAMUPD), '2a5f2a571a4f')
    kanim = bytes(g[at(ANIM):at(ANIM) + 14]) + bytes([0xF0, H_SWAP, 0x00]) + b'\x4f\x21' + w16(JOHTO_OAM + 2) + b'\xc3' + w16(OAMUPD + 6)
    ka = put_tail(g, B, kanim)
    # 3ページ目：カントーの バッジ。左・右 → 色を 戻して 1ページ目 か 2ページ目（着いた 後の 左）
    p3 = (b'\xcd' + w16(ka) + bytes([0x21, H_JOYLAST, 0xFF]) + bytes.fromhex('7ee630c8') + bytes([0x3E, nb, 0x21])
          + w16(restore_at) + b'\xcf\xc9')
    wrap_at = P3 + len(p3)
    wrap = b'\xcd' + w16(P3_LOAD) + bytes([0x3E, nb, 0x21]) + w16(kp_at) + b'\xcf\xc3' + w16(ka + 5)
    old3 = '21 36 54 cd a5 53 21 ab ff 7e e6 20 20 06 7e e6 10 20 07 c9 3e 02 ea 57 ce c9 3e 00 ea 57 ce c9'
    new3 = p3 + wrap; assert len(new3) <= 32, len(new3)
    put(P3, old3.replace(' ', ''), new3 + bytes(32 - len(new3)))
    o = fo(B, JT + 8); assert r16(g, o) == P3_LOAD; g[o:o + 2] = w16(wrap_at)
    # 3ページ目の 絵（金でも 2ページ目と 同じ 絵の 写しで、3ページ目しか 使わない）
    sheet, bad = kanto_gfx(g)
    g[at(LEADER_GFX2):at(LEADER_GFX2) + len(sheet)] = sheet; g[at(BADGE_GFX2):at(BADGE_GFX2) + len(bad)] = bad
    log.append('第134弾 6 トレーナーカード：着く 前は カントーの ページ（9:%04X・%02X:%04X）' % (ka, nb, kp_at))

    # 7 ポケギアの 時計の カード：今日の できごとは ジョウトに 着いた 後だけ
    h = fo(0x24, GD_HOOK); expect(g, h, '3e 45 21 00 6c cf')
    t0 = fo(0x24, PRESS_TEXT); assert g[t0] == 0x00; te = g.index(0x57, t0) + 1; text = bytes(g[t0:te])
    code_at = end_at + 16
    code = flag + b'\x28\x07' + bytes([0x3E, GD_BANK, 0x21]) + w16(GD_ADDR) + b'\xcf\xc9'
    code += b'\x21' + w16(code_at + len(code) + 6) + b'\xc3' + w16(PRINTTEXT)
    blob = code + text
    o = fo(nb, code_at); assert not any(g[o:o + len(blob)]); g[o:o + len(blob)] = blob
    g[h + 1] = nb; g[h + 3:h + 5] = w16(code_at)
    log.append('第134弾 7 ポケギア：今日の できごとは ジョウトに 着いた 後だけ（%02X:%04X）' % (nb, code_at))


def apply(g, log, nb):
    global SEEN_ASM
    assert bytes(g[SET_SEEN:SET_SEEN + 6]) == bytes.fromhex('4f2198db0601')
    o = fo(nb, 0x7F00); code = bytes([0x3E, SNORLAX - 1, 0xCD]) + w16(SET_SEEN) + b'\xc9'
    assert not any(g[o:o + len(code)]); g[o:o + len(code)] = code; SEEN_ASM = (nb, 0x7F00)
    stairs(g, log)
    gentleman(g, log)
    old_sprites(g, log)
    dig_line0(g, log)
    johto(g, log, nb)
