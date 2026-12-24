# START メニューを 開いて 閉じた あと（人の 絵を 読みなおす）も ポケモンの 絵の ままか
from lib import *
k=sys.argv[1]
F=os.path.join(GREEN,'patches','follow')+'/'
G=b''.join(open(F+f'gfx{i}.bin','rb').read() for i in range(4))
res=[]
for m,pic,dex in [(0x95,0x05,54),(0x5a,0x3c,86),(0x07,0x22,79)]:
    g=start(k)
    g.poke(0xff8b,m); g.poke(0xd3ae,0); g.poke(0xd2e4,2); g.poke(0xd6ac,g.peek(0xd6ac)[0]|8)
    g.wait(200)
    g.press('S',4,60); g.press('B',4,60); g.wait(30)
    s=None
    for i in range(1,16):
        if g.peek(0xc100+16*i)[0]==pic: s=g.peek(0xc20e+16*i)[0]; break
    a=0x8000+(s-1)*0xc0
    d=dex-1
    res.append(bytes(g.vpeek(0,a,192))==G[d*384:d*384+192] and bytes(g.vpeek(0,a+0x800,192))==G[d*384+192:d*384+384])
    g.close()
print(k,'menu-reload ok',res)
