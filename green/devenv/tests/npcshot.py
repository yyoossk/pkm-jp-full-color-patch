from lib import *
k=sys.argv[1]
ims=[]
for m,steps in [(0x80,'UUU'),(0x95,''),(0x5a,''),(0xb0,'')]:
    g=start(k)
    g.poke(0xff8b,m); g.poke(0xd3ae,0); g.poke(0xd2e4,2); g.poke(0xd6ac,g.peek(0xd6ac)[0]|8)
    g.wait(200)
    for d in steps: g.down(d); g.wait(17); g.up(d); g.wait(10)
    g.wait(60); ims.append(shotim(g)); g.close()
sheet(ims,f'st/npcshot_{k}.png',4)
