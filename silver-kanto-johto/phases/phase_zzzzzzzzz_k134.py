"""報告の 直し（第134弾。phase_zzzzzzzz_k131 の あと。クリスタル版 カントー＆ジョウトの キットから。銀で 起きる ものだけ）
 1 サント・アンヌ号 3F（26,41）の 下り 階段（x19 y3）：当たりが 右向きの 出口マット（$7E）で、右の 壁に 向かって 押した ときだけ
   2F へ 降りた。→ タイルセット 38 の ブロック $1C（使うのは 3F だけ）の 右下を 乗れば 降りる 階段（$73）に。
 2 サント・アンヌ号 2F 客室（26,47）の いちばん 左の 部屋の 紳士：セリフだけで 終わり、赤の ように カビゴンを 見せて いなかった。
   → こっちを 向く → セリフ → 空の 文で 箱を 消す → カビゴンの 絵 と 鳴き声 → ボタン → 閉じる（$61 の 空き）。
   文の <POKEMON>（1文字）は 絵の 下に なるので「ポケモン」の 4文字に。
 3 わざマシンの 中身の 説明が 銀の わざマシンと ちがう 文（赤の まま 残って いた もの）：
   マチス（24 りゅうのいぶき）、タマムシの おじいさん（41 かみなりパンチ）、デパート 3F の 店員（18 あまごい）、
   屋上の 女の子（13 いびき・48 ほのおのパンチ・49 れんぞくぎり）。写しの バンクの 同じ 文も。
 （あなをほるで 相手の 絵の いちばん 上の 1行が 残る のは src/tackle_tiles_silver.asm の DZ_Line0。
   12・16番道路の カビゴン：銀では 前の 版から 人の 絵の 番号を 変えて いないので 起きない。
   ）
 4 ジョウトに 着く 前（$D773 ビット4、phase_dex と 同じ）の トレーナーカード：1ページ目から いつも ジョウトの ページへ 進み、
   カントーの バッジを 見る ページ（3ページ目）へは 行けなかった（絵も ジョウトの 写し）。→ 着く 前は 1 → カントー、
   着いた あとは 1 → ジョウト → カントー → 1。カントーの ページは カントーの ジムリーダーの 名前・顔・バッジ（赤の
   gfx/trainer_card/badges.png ＝ data/red_trainer_card_badges.png）を 描き、顔の 色（BG パレット 2〜7）を カントー用に。
   バッジの 絵（OAM）は ジョウトの バッジの フラグ（$D56F）を 読むので、その 間だけ カントー（$D570）と 入れかえる。
 5 ジョウトに 着く 前の ポケギアの 時計：「今日の できごと」（$48:$6200）が ジョウトの 話を 出して いた。
   → 着く 前は もとの「ボタンを おすと ポケギアを しゅうりょうします」。"""
import os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools'))
from gsc import fo
from jptext import enc


def w16(v): return bytes([v & 0xFF, v >> 8])
def r16(rom, o): return rom[o] | rom[o + 1] << 8


def header(rom, g, m):
    gt = fo(0x25, 0x40ED)
    hp = fo(0x25, r16(rom, gt + 2 * (g - 1))) + 9 * (m - 1)
    h = rom[hp:hp + 9]
    return h, fo(h[0], r16(h, 3))


def objects(rom, g, m):
    h, ao = header(rom, g, m); sb = rom[ao + 6]
    o = fo(sb, r16(rom, ao + 9)) + 2
    o += 1 + 5 * rom[o]; o += 1 + 8 * rom[o]; o += 1 + 5 * rom[o]
    return sb, [o + 1 + 13 * i for i in range(rom[o])]


def free_tail(rom, bank):
    b = rom[fo(bank, 0x4000):fo(bank, 0x8000)]; i = 0x3FFF
    while i >= 0 and b[i] == 0: i -= 1
    return 0x4000 + i + 3


# ---------------------------------------------------------------- 1 3F の 階段
SSANNE_3F = (26, 41); STAIRS_TS, STAIRS_BLK = 38, 0x1C
TS_BANK = 0xE1
COLL_CARPET_RIGHT, COLL_STAIRCASE = 0x7E, 0x73


def stairs(rom, log):
    h, ao = header(rom, *SSANNE_3F)
    assert h[1] == STAIRS_TS, h[1]
    H_, W = rom[ao + 1], rom[ao + 2]; bo = fo(rom[ao + 3], r16(rom, ao + 4))
    assert rom[bo + W + W - 1] == STAIRS_BLK
    e = rom[fo(TS_BANK, 0x4000) + 15 * STAIRS_TS:fo(TS_BANK, 0x4000) + 15 * STAIRS_TS + 15]
    co = fo(e[6], r16(e, 7)) + 4 * STAIRS_BLK + 3
    assert rom[co] == COLL_CARPET_RIGHT, hex(rom[co])
    rom[co] = COLL_STAIRCASE
    log.append('第134弾 1：サント・アンヌ号 3F の 階段（タイルセット %d ブロック $%02X → $73）' % (STAIRS_TS, STAIRS_BLK))


# ---------------------------------------------------------------- 2 客室の 紳士
ROOMS_2F = (26, 47); GENT = (1, 2, 0x4D67); SNORLAX = 0x8F


def gentleman(rom, log):
    bank, objs = objects(rom, *ROOMS_2F)
    x, y, sc = GENT
    hit = [o for o in objs if rom[o + 1] == y + 4 and rom[o + 2] == x + 4]
    assert len(hit) == 1
    off = hit[0]; assert r16(rom, off + 9) == sc
    p = fo(bank, sc); assert rom[p] == 0x51, rom[p:p + 3].hex(' ')       # jumptextfaceplayer
    tp = fo(bank, r16(rom, p + 1)); te = rom.index(0x57, tp)
    txt = bytes(rom[tp:te + 1]); assert txt.count(0x54) == 1
    txt = txt.replace(b'\x54', enc('ポケモン'))
    ta = free_tail(rom, bank)
    empty = ta + len(txt)
    # faceplayer / opentext / writetext / waitbutton / writetext（空）/ pokepic / cry / waitbutton / closepokepic / closetext / end
    script = (bytes([0x6A, 0x47, 0x4C]) + w16(ta) + bytes([0x53, 0x4C]) + w16(empty) + bytes([0x55, SNORLAX, 0x83])
              + w16(SNORLAX) + bytes([0x53, 0x56, 0x49, 0x90]))
    blob = txt + b'\x00\x57' + script
    s = fo(bank, ta); assert ta + len(blob) <= 0x8000 and not any(rom[s:s + len(blob)])
    rom[s:s + len(blob)] = blob
    a = ta + len(txt) + 2
    rom[off + 9:off + 11] = w16(a)
    log.append('第134弾 2：サント・アンヌ号 2F 客室の 紳士が カビゴンを 見せる $%02X:$%04X' % (bank, a))


# ---------------------------------------------------------------- 3 わざマシンの 説明
# (もとの 文の 一部（見つける 印）, 終わりの 文字, 新しい 文：印の 所から 終わりの 文字の 前まで)
TEXTS = [
    ('マチス 24', 'わざマシン２４は<LINE>でんき　ビりビり', 0x57,
     'わざマシン２４は<LINE>りゅうのいぶき　デース！<PARA>あいてを　まひ　させる<LINE>ことも　ありマース！'),
    ('おじいさん 41', 'わざマシン４１の　なかは<LINE>タマゴうみ', 0x57,
     'わざマシン４１の　なかは<LINE>かみなりパンチ　である！<PARA>でんきを　おびた　パンチで<LINE>あいてを　まひ　させる<CONT>'
     'ことも　ある　わざ　である！'),
    ('店員 18', 'わざマシン１８の　わざは<CONT><……>　カウンター！', 0x57,
     'わざマシン１８の　わざは<CONT><……>　あまごい！　だよ！<CONT>それじゃ　がんばってね！'),
    ('屋上 13', 'の　なかは<LINE>れいとうビーム　なの！', 0x50,
     'の　なかは<LINE>いびき　なの！<PARA>ねむって　いる　ときだけ<LINE>つかえる　わざ　なのよ'),
    ('屋上 48', 'の　なかは<LINE>いわなだれ　なの！', 0x50,
     'の　なかは<LINE>ほのおのパンチ　なの！<PARA>たまに　あいてを<LINE>やけど　させるの'),
    ('屋上 49', 'わざマシン４９の　なかは<LINE>トライアタック　なの！', 0x50,
     'わざマシン４９の　なかは<LINE>れんぞくぎり　なの！<PARA>あてる　たびに<LINE>いりょくが　あがって　いくわ'),
]


def tmtexts(rom, log):
    for who, mark, term, new in TEXTS:
        mb = mark_bytes(mark); nb = mark_bytes(new)
        hits = []; i = rom.find(mb)
        while i >= 0: hits.append(i); i = rom.find(mb, i + 1)
        assert hits, who
        for i in hits:
            e = rom.index(term, i)
            assert len(nb) <= e - i, (who, len(nb), e - i)
            if term == 0x50:
                # @ の あとは 次の 文の 命令に 続く（写しも 同じ 並び）：@ の 位置は 変えず、足りない 分は 行末の 空白で うめる
                nb = nb + b'\x7f' * (e - i - len(nb))
            rom[i:i + len(nb)] = nb; rom[i + len(nb)] = term
        log.append('第134弾 3：%s の わざマシンの 説明（%d か所）' % (who, len(hits)))


def mark_bytes(s):
    parts = s.split('わざマシン')
    out = b''
    for k, p in enumerate(parts):
        if k: out += b'\x5c'
        if p: out += enc(p)
    return out


# ---------------------------------------------------------------- 4・5 ジョウトに 着く 前
ARRIVED, ARRIVED_MASK = 0xD773, 0x10
B9 = 9
W_JT, W_JOHTO, W_KANTO = 0xCE57, 0xD56F, 0xD570
P1_RIGHT, P2, P3, P3_LOAD, JT = 0x5141, 0x517F, 0x51D7, 0x51AA, 0x50FB
ANIM, JOHTO_OAM, HJOYLAST = 0x53A5, 0x5436, 0xFFAB
LEADER_GFX, LEADER_GFX2, BADGE_GFX, BADGE_GFX2 = 0x5780, 0x5CE0, 0x6240, 0x6500
REQUEST2BPP, PRINTTEXT = 0x0DE7, 0x0F30
WBGPALS1, WBGPALS2, HCGBPALUPDATE = 0xC200, 0xC280, 0xFFE7
GD_HOOK, GD_BANK, GD_ADDR = (0x24, 0x4E5F), 0x48, 0x6200
PRESS_TEXT = (0x24, 0x5449)
FB = 0x49
KANTO_NAMES = ['タケシ', 'カスミ', 'マチス', 'エリカ', 'キョウ', 'ナツメ', 'カツラ', 'サカキ']
JOHTO_NAMES = ['ハヤト', 'ツクシ', 'アカネ', 'マツバ', 'シジマ', 'ミカン', 'ヤナギ', 'イブキ']
GLYPHS = {   # 8x8（ジョウトの 名前に ない 字。表の 字と 同じ 形の 決まり）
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
REMAP = {0: {2: 3}}       # タケシ：パレット1 は カードの わくと 同じ（ハヤトの 青い 髪）→ 髪は 黒


def _rgb(*cs): return b"".join(w16(r | g << 5 | b << 10) for r, g, b in cs)


KANTO_PALS = b''.join(_rgb((31, 31, 31), skin, hair, (0, 0, 0)) for skin, hair in [
    ((29, 21, 17), (31, 13, 3)),      # 2 カスミ：オレンジの 髪
    ((27, 19, 13), (31, 27, 6)),      # 3 マチス：金髪
    ((30, 22, 19), (7, 6, 11)),       # 4 エリカ：黒髪
    ((27, 18, 13), (15, 7, 19)),      # 5 キョウ：むらさき
    ((30, 22, 19), (6, 5, 9)),        # 6 ナツメ：黒髪
    ((28, 19, 15), (22, 22, 22)),     # 7 カツラ：白
])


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


def kanto_gfx(rom):
    from PIL import Image
    im = Image.open(os.path.join(H, 'data', 'red_trainer_card_badges.png')).convert('L')
    px = [[3 - im.getpixel((x, y)) // 85 for x in range(16)] for y in range(im.size[1])]
    faces, badges = [], []
    for i in range(8):
        f = [[REMAP.get(i, {}).get(c, c) for c in r] for r in px[32 * i:32 * i + 16]]
        b = px[32 * i + 16:32 * i + 32]
        wide = [[0] * 4 + r + [0] * 4 for r in f]
        faces.append([_tile([r[8 * tx:8 * tx + 8] for r in wide[8 * ty:8 * ty + 8]]) for ty in range(2) for tx in range(3)])
        badges.append(b''.join(_tile([r[8 * tx:8 * tx + 8] for r in b[8 * ty:8 * ty + 8]]) for ty in range(2) for tx in range(2)))
    sheet = bytearray(rom[fo(B9, LEADER_GFX):fo(B9, LEADER_GFX) + 86 * 16])
    have = {}
    for i, n in enumerate(JOHTO_NAMES):
        for j, ch in enumerate(n): have.setdefault(ch, bytes(sheet[(10 * i + 1 + j) * 16:(10 * i + 2 + j) * 16]))
    for i, n in enumerate(KANTO_NAMES):
        for j, ch in enumerate(n): sheet[(10 * i + 1 + j) * 16:(10 * i + 2 + j) * 16] = have.get(ch) or _glyph(GLYPHS[ch])
        for k in range(6): sheet[(10 * i + 4 + k) * 16:(10 * i + 5 + k) * 16] = faces[i][k]
    bad = bytearray(rom[fo(B9, BADGE_GFX):fo(B9, BADGE_GFX) + 44 * 16])
    # 第144弾：第142弾で キョウ（bit4）・ナツメ（bit5）の 印を 入れかえたので、絵も 入れかえる
    # （ジョウトの OAM の 並びでは 5番めの 場所が 絵 5、6番めが 絵 4 を 描く）
    badges[4], badges[5] = badges[5], badges[4]
    for i in range(8): bad[64 * i:64 * i + 64] = badges[i]
    return bytes(sheet), bytes(bad)


def johto_hidden(rom, log):
    def put(a, old, new):
        o = fo(B9, a); old = bytes.fromhex(old.replace(' ', ''))
        assert rom[o:o + len(old)] == old, (hex(a), rom[o:o + len(old)].hex(' '))
        assert len(new) <= len(old); rom[o:o + len(old)] = new + bytes(len(old) - len(new))
    flag = b'\xfa' + w16(ARRIVED) + bytes([0xE6, ARRIVED_MASK])
    f = free_tail(rom, FB)
    # FB：K_SWAP（ジョウト・カントーの バッジの フラグを 入れかえる）
    k_swap = f
    swap = bytes([0x21]) + w16(W_JOHTO) + bytes([0x2A, 0x46, 0x32, 0x70, 0xC9])
    # K_ENTER：カントーの 名前・顔（$5CE0）と バッジ（$6500）を 送る、顔の 色、バッジの フラグを 入れかえる
    k_enter = k_swap + len(swap)
    pal_src = None
    def copy_pals(src):
        return (bytes([0x21]) + w16(src) + bytes([0x11]) + w16(WBGPALS2 + 16) + bytes([0x0E, 0x30, 0x2A, 0x12, 0x13, 0x0D,
                0x20, 0xFA, 0x3E, 0x01, 0xE0, HCGBPALUPDATE & 0xFF]))
    enter_len = 12 + 12 + len(copy_pals(0)) + 3
    k_restore = k_enter + enter_len
    restore = (copy_pals(WBGPALS1 + 16) + bytes([0xF0, HJOYLAST & 0xFF, 0xE6, 0x10, 0x3E, 0x00, 0x20, 0x0A]) + flag
               + bytes([0x3E, 0x02, 0x20, 0x01, 0xAF, 0xEA]) + w16(W_JT) + b'\xc9')
    pals_at = k_restore + len(restore)
    enter = (bytes([0x11]) + w16(LEADER_GFX2) + bytes([0x21, 0x90, 0x92, 0x01, 0x56, B9, 0xCD]) + w16(REQUEST2BPP)
             + bytes([0x11]) + w16(BADGE_GFX2) + bytes([0x21, 0x00, 0x80, 0x01, 0x2C, B9, 0xCD]) + w16(REQUEST2BPP)
             + copy_pals(pals_at) + b'\xc3' + w16(k_swap))
    assert len(enter) == enter_len
    # ポケギア：着く 前は もとの 文
    t0 = fo(*PRESS_TEXT); assert rom[t0 - 1] == 0x57 and rom[t0] == 0x00
    text = bytes(rom[t0:rom.index(0x57, t0) + 1]); assert enc('ボタンを') in text
    gd = pals_at + len(KANTO_PALS)
    gdc = flag + b'\x28\x07' + bytes([0x3E, GD_BANK, 0x21]) + w16(GD_ADDR) + b'\xcf\xc9'
    gdc += b'\x21' + w16(gd + len(gdc) + 6) + b'\xc3' + w16(PRINTTEXT)
    blob = swap + enter + restore + KANTO_PALS + gdc + text
    o = fo(FB, f); assert f + len(blob) <= 0x8000 and not any(rom[o:o + len(blob)])
    rom[o:o + len(blob)] = blob
    far = lambda a: bytes([0x3E, FB, 0x21]) + w16(a) + b'\xcf'
    # 1ページ目：A・右 → 着いた あと ジョウト（2）、着く 前 カントー（4）
    put(P1_RIGHT, '3e02ea57cec9 fa70d5a7c83e04ea57cec9',
        flag + bytes([0x3E, 0x02, 0x20, 0x02, 0x3E, 0x04, 0xEA]) + w16(W_JT) + b'\xc9')
    # 2ページ目：左 → 1（もとのまま）、右 → カントー（使われて いない KantoBadgeCheck の 所）
    put(P2 + 0x11, '2001c9 3e00ea57cec9 fa70d5a7c83e04ea57cec9',
        bytes.fromhex('2807 00 3e00ea57cec9 7ee610c83e04ea57cec9'))
    # 3ページ目の 読みこみ：ジョウトの 絵の かわりに K_ENTER、バッジを 描いたら フラグを もどす
    o = fo(B9, P3_LOAD); old = bytes(rom[o:o + 45])
    assert old[:3] == bytes.fromhex('cdbb30') and old[14:17] == bytes.fromhex('11e05c') and old[38:45] == bytes.fromhex('cdd952cd0951c9')
    new = old[:14] + far(k_enter) + bytes.fromhex('cdd952') + far(k_swap) + bytes.fromhex('cd0951c9')
    rom[o:o + 45] = new + bytes(45 - len(new))
    # 3ページ目：バッジの 絵は フラグを 入れかえて 描く。左・右 → K_RESTORE（ジョウトの 色、次の ページ）
    p3 = (far(k_swap) + b'\x21' + w16(JOHTO_OAM) + b'\xcd' + w16(ANIM) + far(k_swap)
          + bytes([0x21, HJOYLAST & 0xFF, 0xFF, 0x7E, 0xE6, 0x30, 0xC8]) + far(k_restore) + b'\xc9')
    put(P3, '213654cda553 21abff 7ee6202006 7ee6102007 c9 3e02ea57cec9 3e00ea57cec9', p3)
    # 3ページ目の 絵（ジョウトの 写し）を カントーに
    l2, b2 = fo(B9, LEADER_GFX2), fo(B9, BADGE_GFX2)
    assert rom[l2:l2 + 86 * 16] == rom[fo(B9, LEADER_GFX):fo(B9, LEADER_GFX) + 86 * 16]
    assert rom[b2:b2 + 44 * 16] == rom[fo(B9, BADGE_GFX):fo(B9, BADGE_GFX) + 44 * 16]
    sheet, bad = kanto_gfx(rom)
    rom[l2:l2 + len(sheet)] = sheet; rom[b2:b2 + len(bad)] = bad
    log.append('第134弾 4：ジョウトに 着く 前の トレーナーカード → カントーの ページ（$%02X:$%04X〜）' % (FB, f))
    # ポケギアの 時計
    h = fo(*GD_HOOK); assert rom[h:h + 6] == bytes([0x3E, GD_BANK, 0x21]) + w16(GD_ADDR) + b'\xcf'
    rom[h + 1] = FB; rom[h + 3:h + 5] = w16(gd)
    log.append('第134弾 5：ジョウトに 着く 前の ポケギアの 時計は もとの 文（$%02X:$%04X）' % (FB, gd))


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    stairs(rom, log)
    gentleman(rom, log)
    tmtexts(rom, log)
    johto_hidden(rom, log)
    return rom
