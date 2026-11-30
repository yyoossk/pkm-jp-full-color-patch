#!/usr/bin/env python3
"""Phase 131 part: Bill's house (Sea Cottage, map 26:51) as in Red / the Pikachu version.
 (a) the PC (read facing up): before Bill asks for help, and after Bill came out of the machine while the player is
     still in the house: 「パソコンの がめんに てんそうマシンと でてます！」 (Red's monitor text);
     after Bill asked: the Cell Separator (phase 104's sequence); after the player left the house with the ticket:
     Bill's favorite Pokémon list (イーブイ / ブースター / サンダース / シャワーズ, as in Red) -> the Pokédex page
     (the Pokémon is registered as seen, as Red's ShowPokedexData does).
 (b) Bill (Pokémon) answered 「いいえ」: after 「そんなあ… …きまりや！」 the talk goes on as with 「はい」 (as in Red).
 (c) after the S.S. Ticket Bill stays where he is (he was hidden and the second Bill shown at (6,5): a jump).  The
     second Bill (「わての パソコン みてみ」) is shown from the next visit on (map callback), as in Red.
     Talking to Bill again in the house: 「いま クチバの みなとに …」 (no second ticket).
 (d) see (a): the PC after leaving.
 (e) Bill (human) uses Crystal's own Bill sprite (SPRITE_BILL, as in Johto) instead of the super nerd.
Extended event flag 0xA38: left the house after getting the ticket.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import evedit
from jpchar import encode

BILL_MAP = (26, 51)
SB = 0x61
EV_SAID, EV_OUT, EV_TICKET = 0x835, 0x836, 0x837        # phase 16's s1 / s2 / s3
HIDE_HUM, HIDE_HUM2 = 0x839, 0x83A
EV_LEFT = 0xA38
FREE_BANK = 0x74
PKFC = '/home/claude/work/ref/akafc/pkfc.gbc'
SPRITE_BILL, SPRITE_SUPER_NERD = 0x08, 0x2B
DEX_PAGE = (0x65, 0x6A1C)          # wScriptVar = species: SetSeenMon, FadeToMenu, NewPokedexEntry, ExitAllMenus
EEVEE, VAPOREON, JOLTEON, FLAREON = 0x85, 0x86, 0x87, 0x88
PKFC_MONITOR = 0x1FE43             # Pikachu full-color hack: Red's PC texts
PKFC_LIST = 0x1FF0E   # （手元の ピカチュウフルカラーは キットの 版より 8バイト うしろ）


def w16(v): return bytes([v & 0xFF, v >> 8])


def expect(rom, o, hexs):
    b = bytes.fromhex(hexs.replace(' ', ''))
    assert rom[o:o + len(b)] == b, (hex(o), rom[o:o + len(b)].hex(' '), hexs)


def pk_text(p, o, ends=(0x57, 0x58)):
    e = o
    while p[e] not in ends: e += 1
    return bytes(p[o:e + 1])


def apply(rom, log):
    here = os.path.dirname(os.path.abspath(__file__))
    pk = open(PKFC, 'rb').read()
    t_mon = pk_text(pk, PKFC_MONITOR)
    assert t_mon[:2] == b'\x00\x5b' and t_mon[-1] == 0x57, t_mon.hex(' ')
    t_list1 = pk_text(pk, PKFC_LIST, (0x58,))
    assert t_list1[0] == 0 and encode('マサキくんの').rstrip(b'\x50') in t_list1
    i2 = pk.index(b'\x50', PKFC_LIST + len(t_list1)) + 1           # after the menu strings
    t_list2 = pk_text(pk, i2)
    assert t_list2[0] == 0 and encode('どれを').rstrip(b'\x50') in t_list2

    G = US.get().groups(); h = G[25] + 9 * (BILL_MAP[1] - 1)
    save = evedit.hdr_index; evedit.hdr_index = lambda n: h
    try: me = evedit.MapEvents(rom, 'BillsHouseKanto')
    finally: evedit.hdr_index = save
    assert me.sb == SB
    o = lambda a: fo(SB, a)
    # the scripts this part changes (phases 16 / 104)
    expect(rom, o(0x5431), '31 36 08 09 3a 54 33 39 08 31 37 08 09 44 54 33 3a 08 8f')      # callback
    expect(rom, o(0x5448), '6a 47 4c a7 54 4e 08 5c 54 4c 25 55 53 49 03 37 7f')           # Bill (Pokémon)
    expect(rom, o(0x545C), '4c 58 55 53 49 90')                                              # .no
    expect(rom, o(0x5462), '31 35 08 08 7d 54 31 36 08 09 7d 54 47 4c 9f 56 53 49 03 58 7f')  # PC
    expect(rom, o(0x547E), '6a 47 4c 9c 55 53')                                              # Bill (ticket)

    FB = FREE_BANK
    f, nfree = bank_free_tail(rom, FB); f += 2
    base = 0x4000 + f % 0x4000
    a = Asm(base)
    # callback: Bill (human, the first) shown after he came out, until the ticket; then the second one
    a.label('cb')
    a.checkevent(EV_OUT); a.iftrue('cb1'); a.setevent(HIDE_HUM)
    a.label('cb1'); a.checkevent(EV_TICKET); a.iftrue('cb2'); a.setevent(HIDE_HUM2); a.endcallback()
    a.label('cb2'); a.setevent(HIDE_HUM); a.clearevent(HIDE_HUM2); a.setevent(EV_LEFT); a.endcallback()
    # Bill (Pokémon): 「いいえ」 goes on
    a.label('no'); a.farwritetext(SB, 0x5558); a.waitbutton(); a.farsjump(SB, 0x5451)
    # the PC
    a.label('pc')
    a.checkevent(EV_LEFT); a.iftrue('list')
    a.checkevent(EV_OUT); a.iftrue('mon')
    a.checkevent(EV_SAID); a.iffalse('mon'); a.farsjump(SB, 0x546E)   # the Cell Separator (phase 104)
    a.label('mon'); a.opentext(); a.writetext('tmon'); a.waitbutton(); a.closetext(); a.end()
    a.label('list'); a.opentext(); a.writetext('tl1')
    a.label('loop'); a.writetext('tl2')
    a.db(0x4F); a.dw('menu'); a.db(0x58, 0x50)              # loadmenu / verticalmenu / closewindow
    for k, sp in enumerate((EEVEE, FLAREON, JOLTEON, VAPOREON)):
        a.ifequal(k + 1, 'm%d' % k)
    a.closetext(); a.end()
    for k, sp in enumerate((EEVEE, FLAREON, JOLTEON, VAPOREON)):
        a.label('m%d' % k); a.db(0x15, sp); a.sjump('show')     # setval
    a.label('show'); a.callasm(*DEX_PAGE); a.opentext(); a.sjump('loop')
    # Bill (human, with the ticket): no swap of the two Bills afterwards; a second talk does not give it again
    a.label('hum')
    a.faceplayer(); a.opentext(); a.checkevent(EV_TICKET); a.iftrue('got')
    a.farwritetext(SB, 0x559C); a.waitbutton(); a.verbosegiveitem(0x44, 1); a.iffalse('hz'); a.setevent(EV_TICKET)
    a.label('got'); a.farwritetext(SB, 0x5609); a.waitbutton()
    a.label('hz'); a.closetext(); a.end()
    a.label('menu'); a.db(0x40, 0, 0, 11, 7); a.dw('mdata'); a.db(1)
    a.label('mdata'); a.db(0x80, 5)
    for s_ in ('イーブイ', 'ブースター', 'サンダース', 'シャワーズ', 'やめる'): a.raw(encode(s_).rstrip(b'\x50') + b'\x50')
    a.label('tmon'); a.raw(t_mon)
    a.label('tl1'); a.raw(t_list1)
    a.label('tl2'); a.raw(t_list2)
    code = a.done(); L = a.labels
    assert len(code) + 4 <= nfree, (len(code), nfree)
    rom[f:f + len(code)] = code
    def fj(at, lab):
        rom[o(at):o(at) + 4] = bytes([0x04, FB]) + w16(L[lab])
    fj(0x5431, 'cb'); fj(0x5462, 'pc'); fj(0x547E, 'hum')
    f1, n1 = bank_free_tail(rom, SB); f1 += 2; assert n1 > 8
    stub = 0x4000 + f1 % 0x4000
    rom[f1:f1 + 4] = bytes([0x04, FB]) + w16(L['no'])
    rom[o(0x544E):o(0x544E) + 3] = bytes([0x08]) + w16(stub)                 # yesorno / iffalse .no
    # (e) the Bill sprite (both human Bills)
    ev = parse_events(rom, SB, attrs(rom, h)['events'])
    n = 0
    for p, ob in ev['objs']:
        if rom[p] == SPRITE_SUPER_NERD: rom[p] = SPRITE_BILL; n += 1
    assert n == 2, n
    log.append("Bill's house: PC / いいえ / no jump after the ticket / Bill's sprite, %02X:%04X-%04X (stub %02X:%04X); flag %03X"
               % (FB, base, base + len(code), SB, stub, EV_LEFT))


if __name__ == '__main__':
    src, out = sys.argv[1:3]
    rom = bytearray(open(src, 'rb').read()); log = []
    apply(rom, log); fix_checksum(rom); open(out, 'wb').write(rom); print('\n'.join(log))
