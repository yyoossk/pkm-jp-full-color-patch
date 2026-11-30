"""Phase 131 part: Mt. Moon B2F, the fossil Super Nerd (phase 15).
After the battle, talking to him before taking a fossil said 「カセキは ふたつとも おまえに やるよ！」, which clashes with
choosing one fossil.  As in Red: 「ぼくと おまえで カセキを 1こ ずつ だ！ ひとり じめは ダメだぞ！」 (79:652A, same
length), and, as in Red, he says it right after the battle too (79:6432 setevent / end -> bank $8E)."""
from lib import *
from jpchar import encode

FREE_BANK = 0x79


def w16(v): return bytes([v & 0xFF, v >> 8])


def apply(rom, log):
    b = 0x79
    o = fo(b, 0x652A)
    old = encode('{00}カセキは　ふたつとも<LINE>おまえに　やるよ！<DONE>').rstrip(b'\x50')
    assert rom[o:o + len(old)] == old, rom[o:o + 30].hex(' ')
    new = encode('{00}ぼくと　おまえで<LINE>カセキを　1こ　ずつ　だ！<CONT>ひとり　じめは　ダメだぞ！<DONE>').rstrip(b'\x50')
    room = rom.index(0x00, o + len(old)) - o
    while rom[o + room] == 0 and o + room < fo(b, 0x6550): room += 1
    assert len(new) <= room, (len(new), room)
    rom[o:o + len(new)] = new
    # after the battle: setevent 0812 / end  ->  setevent, the text, end
    p = fo(b, 0x6432)
    assert rom[p:p + 4] == bytes([0x33, 0x12, 0x08, 0x90]), rom[p:p + 4].hex(' ')
    fs = bank_free_tail(rom, FREE_BANK)[0] + 2
    code = bytes([0x33, 0x12, 0x08, 0x47, 0x4B, b]) + w16(0x652A) + bytes([0x53, 0x49, 0x90])
    rom[fs:fs + len(code)] = code
    a = 0x4000 + fs % 0x4000
    rom[p:p + 4] = bytes([0x04, FREE_BANK]) + w16(a)
    log.append('Mt. Moon fossil nerd: Red\'s 「1こ ずつ」 text (79:652A), also after the battle (%02X:%04X)' % (FREE_BANK, a))
