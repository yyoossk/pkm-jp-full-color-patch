#!/usr/bin/env python3
#!/usr/bin/env python3
# マップに いる ポケモン（src/npcmon_data.inc の NpcMonSlots の 順）の 絵 gfxdata/npcmon_silver.bin を 作る（銀 Ver.1.8.1）
#   python3 tools/npcmon_icons_silver.py
# 絵は 手持ちの アイコン（gfxdata/minis.2bpp。連れ歩きの 正面と 同じ。2コマ）。手持ちの 画面・連れ歩きでは 白く 見える 所
# （連れ歩きの 白い したじき gfxdata/follow_icon/mask.bin の 正面で 白の 所の 色0）は、マップでは 背景が 透けて 見えるので、
# 人の 色の 色1（うすい はだ色）で うめる。
# 1匹 256バイト（8タイルを 2回。GetUsedSprites は 歩きの 所（タイル＋$80）に つぎの 8タイルを 写すので、同じ 絵を おく）。
import re
inc = open('src/npcmon_data.inc', encoding='utf-8').read()
slots = [int(m.group(1)) for m in re.finditer(r'^\s*db +(\d+), *\d+ ;', inc.split('NpcMonSlots:')[1], re.M)]
n = int(re.search(r'DEF NPCMON_COUNT EQU (\d+)', inc).group(1))
assert len(slots) == n
MINIS = open('gfxdata/minis.2bpp', 'rb').read()
MASK = open('gfxdata/follow_icon/mask.bin', 'rb').read()

def frame_px(t):      # 4タイル（左上・右上・左下・右下）→ 16×16
    px = [[0] * 16 for _ in range(16)]
    for k in range(4):
        ox, oy = (k & 1) * 8, (k >> 1) * 8
        for y in range(8):
            lo, hi = t[k * 16 + y * 2], t[k * 16 + y * 2 + 1]
            for x in range(8):
                px[oy + y][ox + x] = ((lo >> (7 - x)) & 1) | (((hi >> (7 - x)) & 1) << 1)
    return px

def frame_tiles(px):
    out = bytearray()
    for k in range(4):
        ox, oy = (k & 1) * 8, (k >> 1) * 8
        for y in range(8):
            lo = hi = 0
            for x in range(8):
                c = px[oy + y][ox + x]; lo |= (c & 1) << (7 - x); hi |= (c >> 1) << (7 - x)
            out += bytes([lo, hi])
    return bytes(out)

def fill(px, mask):
    out = [r[:] for r in px]; holes = 0
    for y in range(16):
        for x in range(16):
            if px[y][x] == 0 and mask[y][x]: out[y][x] = 1; holes += 1
    return out, holes

data = bytearray(); total = 0
for sp in slots:
    raw = MINIS[sp * 128:sp * 128 + 128]
    m = MASK[(sp - 1) * 384:(sp - 1) * 384 + 384]
    gfx = b''
    for f, mo in ((0, 0), (1, 12 * 16)):          # 1コマめ ＝ 止まりの 下、2コマめ ＝ 歩きの 下
        px, h = fill(frame_px(raw[f * 64:f * 64 + 64]), frame_px(m[mo:mo + 64])); total += h
        gfx += frame_tiles(px)
    data += gfx + gfx
open('gfxdata/npcmon_silver.bin', 'wb').write(data)
print('ok', n, '匹', len(data), 'バイト、うめた ドット', total)

# 251匹そろう版の ミュウツー・ミュウ（src/edition251_silver.asm。連れ歩きの 絵 24タイル ＝ 止まり 12・歩き 12 を そのまま
# 人の 絵に して いる）も、白い したじきの 所の 色0 を 色1 で うめた 絵に（gfxdata/npcmon251_silver.bin。1匹 384バイト）
def fill_tiles(t, m):
    out = bytearray()
    for k in range(0, len(t), 64):
        px, h = fill(frame_px(t[k:k + 64]), frame_px(m[k:k + 64]))
        out += frame_tiles(px)
    return bytes(out)
ed = b''
for sp in (150, 151):
    t = open('gfxdata/follow_icon/%03d.2bpp' % (sp - 1), 'rb').read()
    ed += fill_tiles(t, MASK[(sp - 1) * 384:(sp - 1) * 384 + 384])
open('gfxdata/npcmon251_silver.bin', 'wb').write(ed)
print('ok 251', len(ed))
