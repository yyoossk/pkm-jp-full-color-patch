def strong(g, sp=150, moves=(0x5E,0x39,0x13,0x0F), lv=100, n=1, species_list=None):
    sl = species_list or [sp]*n
    g.poke(0xD9E8,len(sl))
    for i,s in enumerate(sl): g.poke(0xD9E9+i,s)
    g.poke(0xD9E9+len(sl),0xFF)
    for i,s in enumerate(sl):
        b=0xD9F0+48*i
        g.poke(b,s); g.poke(b+1,0)
        for k,m in enumerate(moves): g.poke(b+2+k,m); g.poke(b+23+k,30)
        g.poke(b+8,0x13); g.poke(b+9,0x12); g.poke(b+10,0xD0)
        g.poke(b+21,0xFF); g.poke(b+22,0xFF); g.poke(b+27,200); g.poke(b+31,lv); g.poke(b+32,0)
        for off in range(34,48,2): g.poke(b+off,0x03); g.poke(b+off+1,0xE7)
