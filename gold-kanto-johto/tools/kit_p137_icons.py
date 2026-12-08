"""Phase 137 part (Pokémon icons / followers), Tyo's report on Ver.1.4.6:
 The follower's back / side frames are the follow kit's walking graphics (gfxdata/follow/), drawn for Crystal Crunch's
 palettes (color 1 = white, color 2 = the body).  Since the kit took the party icons' colors (minipals) for them,
 color 1 is the icon's other color, so
 (a) the white of the eyes in the side frames was drawn in that color (Charmeleon: red).  Small color-1 spots in the head
     touching black and color 2 (1-2 pixels, in rows 0-9 of the side frames) are now see-through with the white
     underlay behind them (the same way the party icons draw white).  138 kinds have such an eye.
 (b) the white underlay was put in every see-through hole of the back / side frames, also in the big gaps between a
     tail and the body (Gyarados, Mew, Espeon, Houndoom ...): holes of 6 pixels or more are see-through again
     (8 kinds: 71, 130, 144, 151, 170, 183, 196, 229).
 (c) Gyarados (all six frames are the kit's since phase 135, its front frames' underlay filled every hole): the gap
     rule of (b) for all six frames; its party icon (the mini icon also used by the Fly map) was the sea serpents'
     head icon -> the follower's own front frames (standing, walking), so both match.
"""
def fo(b, a): return b * 0x4000 + a - 0x4000

FW_GFX, FW_MASK = 0x80, 0x87
T = 64
BIG = 6
GYARADOS = 129
MINI_GYARADOS = (0x92, 0x4100)          # Gyarados's party mini icon, 2 frames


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
    """color-0 pixels reached from the border"""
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
        if len(c) > 2 or max(y for x, y in c) >= 10: continue
        nb = set()
        for x, y in c:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                a, b = x + dx, y + dy
                if 0 <= a < 16 and 0 <= b < 16: nb.add(px[b][a])
        if 3 in nb and 2 in nb: res += c
    return res


def apply(rom, log):
    n_eye = []; n_big = []
    for idx in range(251):
        o = (FW_GFX + idx // 42) * 0x4000 + (idx % 42) * 384
        m = (FW_MASK + idx // 42) * 0x4000 + (idx % 42) * 384
        gy = idx == GYARADOS
        frames = range(6) if gy else (1, 2, 4, 5)
        for f in frames:
            px = unpack(rom[o + f * T:o + (f + 1) * T]); mk = unpack(rom[m + f * T:m + (f + 1) * T])
            ch = False
            if True:
                e = []
                if f in (2, 5):
                    e = eyes(px)
                    for x, y in e: px[y][x] = 0; mk[y][x] = 1; ch = True
                    if e and idx + 1 not in n_eye: n_eye.append(idx + 1)
                q = [row[:] for row in px]
                for x, y in e: q[y][x] = 1          # an eye is not part of a gap
                out = outside(q)
                for c in comps(q, 0, out):
                    if len(c) >= BIG and (gy or any(mk[y][x] for x, y in c)):
                        for x, y in c: mk[y][x] = 0
                        ch = True
                        if idx + 1 not in n_big: n_big.append(idx + 1)
            if ch:
                rom[o + f * T:o + (f + 1) * T] = pack(px)
                rom[m + f * T:m + (f + 1) * T] = pack([[c & 1 for c in row] for row in mk])
    # Gyarados's party mini icon = the follower's front frames (standing, walking)
    o = (FW_GFX + GYARADOS // 42) * 0x4000 + (GYARADOS % 42) * 384
    mi = fo(*MINI_GYARADOS)
    assert rom[mi] == 0x00 and len(rom[mi:mi + 128]) == 128
    rom[mi:mi + T] = rom[o:o + T]
    rom[mi + T:mi + 2 * T] = rom[o + 3 * T:o + 4 * T]
    log.append('follower side frames: eye whites see-through over the white underlay (%d kinds)' % len(n_eye))
    log.append('follower back / side frames: gaps of %d pixels or more see-through (%s)' % (BIG, ', '.join(map(str, n_big))))
    log.append('Gyarados: party icon (%02X:%04X) = the follower\'s front frames'
               % MINI_GYARADOS)


if __name__ == '__main__':
    import sys
    r = bytearray(open(sys.argv[1], 'rb').read()); lg = []
    apply(r, lg); fix_checksum(r); open(sys.argv[2], 'wb').write(r); print('\n'.join(lg))
