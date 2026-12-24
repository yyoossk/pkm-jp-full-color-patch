import sys,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); sys.path.insert(0,'/home/claude/sameboy-harness/python'); from talk import T
from gbtools import frames
from PIL import Image
rom=os.environ.get('ROM','/home/claude/work/out/gold_full.gbc'); which=sys.argv[1]
t=T('g25'+which,rom=rom); g=t.g
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
P=0xD9F0; g.poke(P+0x1F,100); g.poke(P+8,0x10); g.poke(P+9,0x2C); g.poke(P+10,0x14)
if which=='r': t.tp(26,35,8,12); g.down('L'); g.wait(20); g.up('L')
else: t.tp(26,35,5,13); g.down('R'); g.wait(20); g.up('R')
g.rec('/tmp/w142/pre'+which)
for i in range(30):
    g.wait(16)
    if g.peek(0xD108)[0]: break
    g.press('A',3,4)
g.stop()
g.wait(60); g.poke(0xDCC6,1); g.poke(0xDCC8,0xFF)
n=0;bt=0
while n<1500:
    if not g.peek(0xD108)[0]:
        bt+=1
        if bt>3: break
    else: bt=0
    g.poke(0xDCC6,1); g.poke(0xDCC8,0xFF); g.poke(0xD0F1,0); g.poke(0xD0F2,1); g.poke(0xCB12,0); g.poke(0xCB13,19)
    g.poke(0xCB12,0); g.poke(0xCB13,0xE7); g.poke(0xCB0A,30); g.poke(0xCB0B,30); g.poke(0xCB0F,100)
    g.press('A',3,8); n+=1
    if n%5==4: g.press('B',4,20)
g.rec('/tmp/w142/post'+which)
for i in range(90):
    g.wait(8)
    if i%3==0: g.press('A',3,2)
g.stop(); print(which, 'pos', g.peek(0xD9C6,4)); g.close()
def strip(name, step, out):
    fr=frames(name+'.rgb'); sel=fr[::step][-64:]
    im=Image.new('RGB',(160*8,144*((len(sel)+7)//8)))
    for k,f in enumerate(sel): im.paste(Image.fromarray(f),((k%8)*160,(k//8)*144))
    im.save(out)
strip('/tmp/w142/pre'+which, 14, '/tmp/w142/pre_%s.png'%which)
strip('/tmp/w142/post'+which, 5, '/tmp/w142/post_%s.png'%which)
