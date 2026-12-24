import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import *
rom=sys.argv[1]; tag=sys.argv[2]; gp,mp,x,y=map(int,sys.argv[3:7]); keys=sys.argv[7] if len(sys.argv)>7 else 'B'*8
g=setup(rom,'pc'+tag,warp(gp,mp,x,y))
for d in 'LR': walk(g,d,1)
print('objs',objs(g)); a=shot(g)
v0=bytes(g.vpeek(1,0x8000,0x1000)); u0=bytes(g.peek(0xd185,32))
g.save_state(T+'pcpre%s.st'%tag); g.close()
g=go(rom,[0x04,0x2f,0x92,0x41],'pcb'+tag,state=T+'pcpre%s.st'%tag)
ims=[a]
for k in keys: g.press(k,4,40); ims.append(shot(g))
g.wait(60); ims.append(shot(g))
v1=bytes(g.vpeek(1,0x8000,0x1000)); u1=bytes(g.peek(0xd185,32))
print(tag,'list same',u0==u1, u0.hex(), u1.hex())
m0={u0[i]:u0[i+1] for i in range(0,32,2) if u0[i]}; m1={u1[i]:u1[i+1] for i in range(0,32,2) if u1[i]}
# 同じ 絵の 中身が 新しい 場所に あるか
for sp,t in m1.items():
    if sp in m0 and t<0x80 and m0[sp]<0x80:
        same=v1[t*16:t*16+64]==v0[m0[sp]*16:m0[sp]*16+64]
        if not same: print(' gfx differs', hex(sp), hex(m0[sp]),'->',hex(t))
print(tag,'tilecheck',tilecheck(g),objs(g))
sheet(ims,T+'pc_%s.png'%tag,cols=6)
