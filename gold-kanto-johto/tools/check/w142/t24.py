import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
which=sys.argv[1]
rom=__import__('os').environ.get('ROM','/home/claude/work/out/gold_full.gbc')
t=T('r'+which,rom=rom); g=t.g; ps=[]
def sh(): ps.append(t.s())
# 強く：手持ち 1 の Lv・HP
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
P=0xD9F0; g.poke(P+0x1F,100); g.poke(P+8,0x10); g.poke(P+9,0x2C); g.poke(P+10,0x14)
if which=='r': t.tp(26,35,8,12); g.down('L'); g.wait(20); g.up('L')
else: t.tp(26,35,6,14); g.down('U'); g.wait(20); g.up('U')
shots=[]
for i in range(40):
    g.wait(30); sh() if i<8 else None
    if g.peek(0xD108)[0]: break
    g.press('A',4,10)
sh(); g.wait(60); print('battle', g.peek(0xD108), g.peek(0xDCC6,8)); g.poke(0xDCC6,1); g.poke(0xDCC8,0xFF)
n=0
bt=0
while n<400:
    if not g.peek(0xD108)[0]:
        bt+=1
        if bt>3: break
    else: bt=0
    g.poke(0xD0F1,0); g.poke(0xD0F2,1); g.poke(0xCB12,3); g.poke(0xCB13,0xE7); g.poke(0xCB0A,30); g.poke(0xCB0B,30); g.poke(0xCB0F,100)
    g.press('A',3,8); n+=1
    if n%5==4: g.press('B',4,20)
print('after', n)
for i in range(16):
    g.wait(20); g.press('A',4,10)
for i in range(48):
    g.wait(8); sh()
    if i%3==0: g.press('A',3,2)
print(g.peek(0xD9C6,4))
sheet(ps,'/tmp/w142/gio%s.png'%which); t.done()
