"""もらえる ポケモンを 手持ちが いっぱいでも ボックスへ（src/giftbox.asm）の 確かめ
   python3 qa/t_giftbox.py <rom> <しるし>   写真は /tmp/gb_<しるし>_*.png"""
from lib import *
import sys
rom, tag = sys.argv[1:3]

def party6(g):
    """手持ちを 6匹に（1匹めの ピカチュウを 4〜6匹めに 写す）"""
    n = g.peek(0xd9e8)[0]
    mon = g.peek(0xd9f0, 48); ot = g.peek(0xdb10, 6); nick = g.peek(0xdb34, 6)
    for i in range(n, 6):
        g.pokes(0xd9e9 + i, [g.peek(0xd9e9)[0]]); g.pokes(0xd9f0 + 48 * i, mon)
        g.pokes(0xdb10 + 6 * i, ot); g.pokes(0xdb34 + 6 * i, nick)
    g.poke(0xd9e8, 6); g.poke(0xd9e9 + 6, 0xff)

def sram(g, addr, n=1, write=None):
    g.poke(0x0000, 0x0a); g.poke(0x4000, 1)
    if write is not None: g.pokes(addr, write); r = None
    else: r = g.peek(addr, n)
    g.poke(0x0000, 0); return r

def box(g):
    c = sram(g, 0xad10)[0]
    return c, sram(g, 0xad11, max(c, 1)), sram(g, 0xad30, 32)

def talk(g, n=24, shot=None):
    g.press('A', 4, 40)
    for i in range(n):
        if shot and i in shot: g.shot(f'/tmp/gb_{tag}_{shot[i]}.png')
        g.press('A', 4, 30)

def case_bill(full6=True, boxfull=False, name='bill'):
    # マサキは まだ 家に いない（コガネで 会う まで）ので、話の「readvar VAR_PARTYCOUNT」の 所（$13:$4969）から 動かす
    g = start(rom); go(g, 11, 6, 1); g.wait(30)
    if full6: party6(g)
    if boxfull: sram(g, 0xad10, write=[30])
    c0 = box(g)[0]
    g.wait(300)
    script(g, [0x47, 0x04, 0x13, 0x69, 0x49]); g.wait(20)
    talk(g, 14, {2: name + '_a', 5: name + '_b'})
    c, sp, m = box(g)
    print(name, 'party', g.peek(0xd9e8)[0], g.peek(0xd9e9, 7), 'box', c0, '->', c, sp[:3], 'mon1 species', m[0], 'lv?', m[0x1f])
    g.shot(f'/tmp/gb_{tag}_{name}_end.png'); g.close()

def case_mania(full6=True, name='mania'):
    g = start(rom); go(g, 22, 4, 1); g.wait(30)
    if full6: party6(g)
    goto(g, 5, 2, order='yx'); g.press('U', 2, 4)
    talk(g, 30, {6: name + '_a', 9: name + '_b'})
    c, sp, m = box(g)
    print(name, 'party', g.peek(0xd9e8)[0], 'box', c, sp[:2], 'species', m[0], 'item', hex(m[1]), 'ID', m[6:8], 'daily', hex(g.peek(0xd92e)[0]))
    print('  ot', sram(g, 0xad10 + 32 + 32 * 30, 6), 'nick', sram(g, 0xad10 + 32 + 32 * 30 + 6 * 30, 6))
    g.shot(f'/tmp/gb_{tag}_{name}_end.png'); g.close()

def case_site(bank, addr, name, boxfull=False):
    """景品・バルキー：スクリプトの その 場所から 動かす（コイン 9999）"""
    g = start(rom); party6(g); g.pokes(0xd56d, [0x27, 0x0f])
    if boxfull: sram(g, 0xad10, write=[30])
    c0 = box(g)[0]
    g.wait(300)                      # 場所の 札が きえて から
    script(g, [0x47, 0x04, bank, addr & 255, addr >> 8]); g.wait(30)   # opentext → その 場所へ
    talk(g, 10, {2: name + '_a', 5: name + '_b'})
    for i in range(30):
        if g.peek(0xd151)[0] == 0: break
        g.press('B', 4, 30)      # 景品の メニューは B で やめる
    c, sp, m = box(g)
    print(name, 'box', c0, '->', c, 'species', m[0], 'coins', g.peek(0xd56d, 2))
    g.close()

case_bill(); case_bill(boxfull=True, name='billfull'); case_bill(full6=False, name='billparty')
case_mania(); case_mania(full6=False, name='maniaparty')
for b, a, n in [(0x13, 0x5dc1, 'g1'), (0x13, 0x5e88, 'g4'), (0x13, 0x5eb1, 'g5'), (0x13, 0x5eda, 'g6'), (0x27, 0x755f, 'c1'), (0x27, 0x7588, 'c2'), (0x27, 0x75b1, 'c3'), (0x22, 0x5864, 'tyrogue')]:
    case_site(b, a, n)
case_site(0x27, 0x7588, 'c2full', boxfull=True)
