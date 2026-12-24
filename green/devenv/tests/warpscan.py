from lib import *
k=sys.argv[1]
maps=[(int(x.split(':')[0],16),int(x.split(':')[1]) if ':' in x else 0) for x in sys.argv[2].split(',')]
ims=[]
for m,w in maps:
    g=start(k)
    g.poke(0xff8b,m); g.poke(0xd3ae,w); g.poke(0xd2e4,2); g.poke(0xd6ac,g.peek(0xd6ac)[0]|8)
    g.wait(200)
    cur=g.peek(0xd2dd)[0]
    pics=[g.peek(0xc100+16*i)[0] for i in range(16)]
    slots=[g.peek(0xc20e+16*i)[0] for i in range(16)]
    ss=g.peek(0xd4b0,11) if False else []
    print(f'map {m:02x} cur {cur:02x} pics',' '.join(f'{p:02x}/{s:02x}' for p,s in zip(pics,slots) if p))
    ims.append(shotim(g)); g.close()
sheet(ims,f'st/warp_{k}.png')
