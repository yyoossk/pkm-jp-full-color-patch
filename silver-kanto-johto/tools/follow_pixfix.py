"""連れ歩きの 絵の 色を 手で なおす（金銀用キット Ver.1.8.1 の 直し 4：tools/follow_gen.py の PIXFIX と make_mask）。
build.py の stage1 が build/kit に 写した あとに よぶ（../silver の ファイルは 変えない）。
  番号 ＝ 種類 − 1。コマ：0 止まり下（正面）・1 止まり上・2 止まり横・3 歩き下（正面）・4 歩き上・5 歩き横。(コマ, x, y, 色)
  82 カモネギ：横の くちばし（色1 ＝ ねぎの みどり）→ 白（色0。まわりが 線なので 白い したじきに なる）、後ろの あし → ちゃいろ（色2）。
  白い したじき（mask.bin、1匹 384バイト）も その 絵から 作りなおす（もとの mask.bin と 同じ 作り方で あることを 先に 確かめる）。"""
import os
PIXFIX = {
    82: [(2, x, y, 0) for x, y in ((2, 8), (3, 8), (1, 9), (2, 9), (3, 9), (4, 9), (3, 10), (4, 10), (5, 10))]
        + [(5, x, y, 0) for x, y in ((2, 9), (3, 9), (1, 10), (2, 10), (3, 10), (4, 10), (3, 11), (4, 11), (5, 11))]
        + [(1, 4, 14, 2), (1, 10, 14, 2), (4, 5, 14, 2), (4, 6, 14, 2)],
}


def tiles(m):
    out = bytearray()
    for oy, ox in ((0, 0), (0, 8), (8, 0), (8, 8)):
        for y in range(8):
            lo = hi = 0
            for x in range(8):
                v = m[oy + y][ox + x]; lo |= (v & 1) << (7 - x); hi |= ((v >> 1) & 1) << (7 - x)
            out += bytes([lo, hi])
    return out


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


def apply(kit):
    g = os.path.join(kit, 'gfxdata', 'follow_icon')
    mp = os.path.join(g, 'mask.bin'); masks = bytearray(open(mp, 'rb').read())
    for i in PIXFIX:
        p = os.path.join(g, '%03d.2bpp' % i); d = open(p, 'rb').read()
        assert bytes(masks[i * 384:(i + 1) * 384]) == make_mask(d), '%03d の したじきの 作り方が ちがう' % i
        d = pix_fix(i, d)
        open(p, 'wb').write(d)
        masks[i * 384:(i + 1) * 384] = make_mask(d)
    open(mp, 'wb').write(masks)
