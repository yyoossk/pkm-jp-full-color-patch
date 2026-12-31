"""金銀用キット「クリスタル 追加機能パッチ Ver.1.8.1 の 直し」を 金 カントー＆ジョウトへ。apply(g, log)：組んだ あと（新しい バンクは 使わない）。
 金で 確かめて 起きた もの だけ 直す（check/w142/t15.py・t31.py・t32〜35.py、/tmp/w181）：
 3. そらをとぶ の アイコン：オレンジ色で 白い 所から 背景が 透けた（ストライク）→ asm/flyicon_gold.asm（バンク $23 の 3か所 → $79 の あき）。
 4. カモネギの 連れ歩き：横の くちばし・後ろの あしが ねぎと 同じ 緑 → 連れ歩きの 絵（バンク $60〜、1匹 384バイト、番号 ＝ 種類 − 1）の
    82番を キットの PIXFIX の とおりに 直し、白い 下じき（バンク $67〜、同じ 並び）も 作りなおす。
 起きなかった もの：
 1. ボックスに おくった ポケモンの もちもの：03:6591 は もう 直って いる（D6:40FA で SRAM を 開いて wCurItem を いつも 書く）。
 2. テッポウオ：金は もともと 44ばんどうろが テッポウオの 釣りの グループ（251匹そろう版は ない）。
 5. マップの ポケモンの アイコン：金には 連れ歩きの 絵を 使う マップの ポケモン（npcmon）が ない（金の 元の 絵。元の ゲームと 同じ）。
 6. ミュウツー・ミュウの 上下：251匹そろう版の 絵 だけ（ない）。
 7. つながりで 歩く 人の 絵：143 組 全部で、歩く 人の 絵が 止まりの 絵の 組（$78・$7C）に 入る ことは ない。"""
import os, re, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
RGBDS = os.environ.get('RGBDS', '/home/claude/rgbds-src')
FW_GFX_BANK, FW_MASK_BANK, PER = 0x60, 0x67, 42


def bank_off(b, idx): return b * 0x4000 + (idx % PER) * 384 + (idx // PER) * 0x4000


# キットの follow_gen.py と 同じ（コマ 0 止まり下・1 止まり上・2 止まり横・3 歩き下・4 歩き上・5 歩き横、(コマ, x, y, 色)）
PIXFIX = {
    82: [(2, x, y, 0) for x, y in ((2, 8), (3, 8), (1, 9), (2, 9), (3, 9), (4, 9), (3, 10), (4, 10), (5, 10))]
      + [(5, x, y, 0) for x, y in ((2, 9), (3, 9), (1, 10), (2, 10), (3, 10), (4, 10), (3, 11), (4, 11), (5, 11))]
      + [(1, 4, 14, 2), (1, 10, 14, 2), (4, 5, 14, 2), (4, 6, 14, 2)],
}


def tiles(fr):
    out = bytearray()
    for (ox, oy) in ((0, 0), (8, 0), (0, 8), (8, 8)):
        for y in range(8):
            lo = hi = 0
            for x in range(8):
                c = fr[oy + y][ox + x]; lo |= (c & 1) << (7 - x); hi |= (c >> 1) << (7 - x)
            out += bytes([lo, hi])
    return bytes(out)


def make_mask(d, nf=6):
    out = bytearray()
    for f in range(nf):
        px = [[0] * 16 for _ in range(16)]
        for k, (ox, oy) in enumerate(((0, 0), (8, 0), (0, 8), (8, 8))):
            t = d[f * 64 + k * 16:f * 64 + k * 16 + 16]
            for y in range(8):
                for x in range(8): px[oy + y][ox + x] = ((t[y * 2] >> (7 - x)) & 1) | (((t[y * 2 + 1] >> (7 - x)) & 1) << 1)
        seen = set(); st = [(x, y) for x in range(16) for y in (0, 15)] + [(x, y) for y in range(16) for x in (0, 15)]
        st = [q for q in st if px[q[1]][q[0]] == 0]
        while st:
            x, y = st.pop()
            if (x, y) in seen: continue
            seen.add((x, y))
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                a, b = x + dx, y + dy
                if 0 <= a < 16 and 0 <= b < 16 and px[b][a] == 0 and (a, b) not in seen: st.append((a, b))
        m = [[1 if (px[y][x] == 0 and (x, y) not in seen) else 0 for x in range(16)] for y in range(16)]
        out += tiles(m)
    return bytes(out)


def pix_fix(i, data):
    d = bytearray(data)
    for f, x, y, c in PIXFIX[i]:
        t = f * 4 + (1 if x >= 8 else 0) + (2 if y >= 8 else 0); o = t * 16 + (y % 8) * 2; bit = 7 - (x % 8)
        old = ((d[o] >> bit) & 1) | (((d[o + 1] >> bit) & 1) << 1)
        assert old == 1, (i, f, x, y, old)
        d[o] = (d[o] & ~(1 << bit)) | ((c & 1) << bit); d[o + 1] = (d[o + 1] & ~(1 << bit)) | ((c >> 1) << bit)
    return bytes(d)


def tail(g, b):
    e = (b + 1) * 0x4000
    while g[e - 1] == 0: e -= 1
    return e


def apply(g, log):
    # ---- 1：もう 直って いる ことを 確かめる
    o = 0x03 * 0x4000 + (0x6591 - 0x4000)
    assert g[o:o + 6] == bytes.fromhex('3ed621fa40cf'), g[o:o + 14].hex()
    p = 0xD6 * 0x4000 + (0x40FA - 0x4000)
    assert g[p:p + 14] == bytes.fromhex('3e01cd9d30fafccfea31adc3ad30'), g[p:p + 14].hex()
    # ---- 4：カモネギ
    for i in PIXFIX:
        a = bank_off(FW_GFX_BANK, i); old = bytes(g[a:a + 384])
        new = pix_fix(i, old); g[a:a + 384] = new
        m = bank_off(FW_MASK_BANK, i); om = bytes(g[m:m + 384])
        assert om == make_mask(old), '下じきの 並びが ちがう'
        g[m:m + 384] = make_mask(new)
        log.append('連れ歩きの 絵 %d 番（%02X:%04X）を 直し、下じき（%02X:%04X）を 作りなおした' % (
            i, a // 0x4000, 0x4000 + a % 0x4000, m // 0x4000, 0x4000 + m % 0x4000))
    # ---- 3：そらをとぶ
    for b, a, hx in ((0x23, 0x4BC3, 'cd654c'), (0x23, 0x4C0F, 'cd654c'), (0x23, 0x4C1B, 'cd1f4c')):
        o = b * 0x4000 + a - 0x4000; assert g[o:o + 3] == bytes.fromhex(hx), ('%02X:%04X' % (b, a), g[o:o + 3].hex())
    assert tail(g, 0x23) <= 0x23 * 0x4000 + 0x3F90
    base = 0x4000 + (tail(g, 0x79) - 0x79 * 0x4000) + 4
    with tempfile.TemporaryDirectory() as d:
        open(d + '/in.gbc', 'wb').write(g)
        subprocess.run([RGBDS + '/rgbasm', '-D', 'FLY_BASE=$%X' % base, '-o', d + '/a.o',
                        os.path.join(HERE, 'asm', 'flyicon_gold.asm')], check=True)
        subprocess.run([RGBDS + '/rgblink', '-O', d + '/in.gbc', '-o', d + '/out.gbc', '-n', d + '/out.sym', d + '/a.o'], check=True)
        g[:] = open(d + '/out.gbc', 'rb').read()
        sym = {l.split()[1]: int(l.split()[0].split(':')[1], 16) for l in open(d + '/out.sym') if re.match(r'[0-9a-f]+:[0-9a-f]+ ', l)}
    assert sym['FlyEnd'] <= 0x8000
    log.append('そらをとぶ の アイコン：23:4BC3・4C0F・4C1B → 23:7F90 → 79:%04X〜%04X（色・白い 下じき）' % (base, sym['FlyEnd']))
