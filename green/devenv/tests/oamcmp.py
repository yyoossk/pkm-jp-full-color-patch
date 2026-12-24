from lib import *
k=sys.argv[1]
out=[]
for m in (0x02,0x03,0x06,0x07,0x05,0x95,0x5a,0x29):
    g=start(k)
    g.poke(0xff8b,m); g.poke(0xd3ae,0); g.poke(0xd2e4,2); g.poke(0xd6ac,g.peek(0xd6ac)[0]|8)
    g.wait(200)
    pal={}
    for i in range(1,16):
        p=g.peek(0xc100+16*i)[0]
        if p: pal.setdefault(p,set())
    o=g.oam()
    attrs=sorted({(o[i+2]>>2, o[i+3]&7) for i in range(0,160,4) if o[i]!=0 and o[i]<160})
    out.append((hex(m),attrs)); g.close()
print(tag(),out)
