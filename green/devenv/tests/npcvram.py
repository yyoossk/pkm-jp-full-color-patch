from lib import *
k=sys.argv[1]
F=os.path.join(GREEN,'patches','follow')+'/'
G=b''.join(open(F+f'gfx{i}.bin','rb').read() for i in range(4))
cases=[(0x06,0,[(0x05,62)]),(0x80,0,[(0x05,52),(0x38,35),(0x3c,29)]),(0x95,0,[(0x05,54),(0x3c,33)]),
 (0x07,0,[(0x05,115),(0x22,79),(0x3c,131),(0x38,113)]),(0x05,0,[(0x05,66)]),(0x0a,0,[(0x09,18)]),
 (0x5a,0,[(0x3c,86),(0x38,35)]),(0xb0,0,[(0x3c,84)]),(0x37,0,[(0x05,32)]),(0x97,0,[(0x05,104)]),
 (0x5d,0,[(0x09,16)]),(0xb3,0,[(0x09,16)]),(0x2c,0,[(0x09,21)]),(0xbc,0,[(0x09,22)]),
 (0x66,0,[(0x38,40)]),(0x68,0,[(0x05,67)]),(0x53,0,[(0x09,145)]),(0xa2,0,[(0x09,144)]),(0xc2,0,[(0x09,146)]),(0xe3,0,[(0x05,150)])]
only=os.environ.get('ONLY')
ok=0; bad=[]; ims=[]
for m,w,exp in cases:
    if only and int(only,16)!=m: continue
    g=start(k)
    g.poke(0xff8b,m); g.poke(0xd3ae,w); g.poke(0xd2e4,2); g.poke(0xd6ac,g.peek(0xd6ac)[0]|8)
    g.wait(200)
    pics={}
    for i in range(1,16):
        p=g.peek(0xc100+16*i)[0]; s=g.peek(0xc20e+16*i)[0]
        if p: pics.setdefault(p,s)
    for pic,dex in exp:
        if pic not in pics: bad.append((hex(m),hex(pic),'no sprite',pics)); continue
        s=pics[pic]; a=0x8000+(s-1)*0xc0
        still=bytes(g.vpeek(0,a,192)); walk=bytes(g.vpeek(0,a+0x800,192))
        d=dex-1
        good= still==G[d*384:d*384+192] and walk==G[d*384+192:d*384+384]
        if good: ok+=1
        else: bad.append((hex(m),hex(pic),dex,'vram differs',still==G[d*384:d*384+192],walk==G[d*384+192:d*384+384]))
    ims.append(shotim(g)); g.close()
print(k,tag(),'ok',ok,'bad',bad)
sheet(ims,f'st/npc_{k}_{tag()}.png',5)
