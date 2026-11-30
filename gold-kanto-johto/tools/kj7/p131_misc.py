#!/usr/bin/env python3
"""Phase 131 (part): small Kanto fixes (report 2026-11-30)
 (a) Pewter: after walking the player to the museum, the guide spoke with his back to the player.  He now turns to the
     player (right) and the player to him (left).  67:5405 (turnobject PLAYER, UP / playmapmusic) -> bank $8E.
 (b) Cerulean badge house: the badge list's top row (its dakuten) touched the menu frame.  The menu (65:59D1) is one
     row taller and its items start one row lower (menu data flags $C0 -> $80: STATICMENU_NO_TOP_SPACING off).
 (c) Kanto Pokémon that did not turn to the player when talked to (Red's turn): faceplayer added.  Melanie's
     Bulbasaur and Oddish were Crystal's icon sprites (no directions): now the Pikachu full-color hack's sprites (as for
     her Sandshrew in phase 58), new sprite ids $E4 / $E5 through GetMonSprite's hook chain (05:7E6B -> phase 126's
     $E3 hook -> here), standing (Bulbasaur facing down, Oddish turning at random as in the Pikachu version).
usage: p131_misc.py IN.gbc OUT.gbc
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

FREE_BANK = 0x64
PKFC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pkfc', 'pkfc.gbc')
PKFC_ODDISH, PKFC_BULBASAUR = 0xFEA51, 0xFEB11          # Yellow's OddishSprite / BulbasaurSprite (12 tiles, standing)
SPR_BULBASAUR, SPR_ODDISH = 0xE4, 0xE5
STANDING_DOWN, SPINRANDOM_SLOW = 0x06, 0x03

# scripts that start "opentext / writetext" (Pokémon that turn in Red): (bank, addr, what)
FACE = [(0x6C, 0x5D62, 'Vermilion: Machop'), (0x69, 0x646B, 'Celadon: Poliwrath'), (0x6F, 0x777A, 'Saffron: Pidgeot'),
        (0x65, 0x6F2A, 'Copycat 2F: Doduo'), (0x47, 0x765B, 'Melanie: Sandshrew'), (0x47, 0x7645, 'Melanie: Bulbasaur'),
        (0x47, 0x7650, 'Melanie: Oddish'), (0x6C, 0x5DC9, 'Pidgey'), (0x64, 0x72E8, 'Psyduck'), (0x64, 0x72F3, 'Nidorino'),
        (0x64, 0x7312, 'Cubone'), (0x68, 0x6A62, 'Meowth'), (0x68, 0x6A70, 'Clefairy'), (0x68, 0x6A7B, 'Nidoran'),
        (0x6F, 0x790B, 'Pidgey'), (0x59, 0x6A4E, 'Chansey')]


def w16(v): return bytes([v & 0xFF, v >> 8])


def expect(rom, o, hexs):
    b = bytes.fromhex(hexs.replace(' ', ''))
    assert rom[o:o + len(b)] == b, (hex(o), rom[o:o + len(b)].hex(' '), hexs)


class Free:
    def __init__(s, rom, bank, margin=2):
        s.rom, s.bank = rom, bank
        s.o = bank_free_tail(rom, bank)[0] + margin
        s.end = (bank + 1) * 0x4000
    def addr(s): return 0x4000 + s.o - s.bank * 0x4000
    def put(s, data):
        assert s.o + len(data) <= s.end, (hex(s.bank), len(data), s.end - s.o)
        a = s.addr(); s.rom[s.o:s.o + len(data)] = data; s.o += len(data); return a


def apply(rom, log):
    f8 = Free(rom, FREE_BANK)
    # ---- (a) the museum guide
    o = fo(0x67, 0x5405)
    expect(rom, o, '75 00 01 81 03 27 54')
    m = f8.put(bytes([0x75, 0x04, 0x03, 0x75, 0x00, 0x02, 0x81, 0x04, 0x67]) + w16(0x5427))
    rom[o:o + 4] = bytes([0x04, FREE_BANK]) + w16(m)
    log.append('Pewter museum guide: turns to the player (%02X:%04X)' % (FREE_BANK, m))
    # ---- (b) the badge list
    o = fo(0x65, 0x59D1)
    expect(rom, o, '40 00 00 08 13 d9 59 01 c0 42 09 65')
    rom[o + 3] = 0x09; rom[o + 8] = 0x80
    log.append('Cerulean badge house: list one row lower (65:59D1)')
    # ---- (c) faceplayer
    import os as _os
    _sk = _os.environ.get('FACE_SKIP', '')
    for b, a, what in FACE:
        if _sk and any(k in what for k in _sk.split(',')): continue
        p = fo(b, a)
        assert rom[p] == 0x47 and rom[p + 1] == 0x4C, (what, rom[p:p + 6].hex(' '))
        t = rom[p + 2:p + 4]
        n = f8.put(bytes([0x6A, 0x47, 0x4B, b]) + bytes(t) + bytes([0x04, b]) + w16(a + 4))
        rom[p:p + 4] = bytes([0x04, FREE_BANK]) + w16(n)
    log.append('faceplayer: %d Pokémon (%s)' % (len(FACE), ', '.join(w for _, _, w in FACE)))
    # （金：フシギダネ・ナゾノクサの 絵は 金の 側 gold_p131.py。MOD の 絵は そのまま）


if __name__ == '__main__':
    rom = bytearray(open(sys.argv[1], 'rb').read()); log = []
    apply(rom, log); fix_checksum(rom)
    open(sys.argv[2], 'wb').write(rom); print('\n'.join(log))
