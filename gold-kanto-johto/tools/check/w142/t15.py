import sys,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
seq=sys.argv[1]; rom=os.environ.get('ROM','/home/claude/work/out/gold_full.gbc')
t=T('fly',rom=rom); g=t.g; ps=[]
def sh(): ps.append(t.s())
P=0xD9F0; SP=int(os.environ.get('SP','6'))
g.poke(0xD9E9,SP); g.poke(P,SP); g.poke(P+2,0x13)
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
if os.environ.get('SHINY'): g.pokes(P+0x15,[0xAA,0xAA])
if os.environ.get('LEAD'):
    m=g.peek(P,48); L=int(os.environ['LEAD']); g.pokes(P+48,m); g.poke(P,L); g.poke(P+2,0x21)
    g.poke(0xD9E8,2); g.pokes(0xD9E9,[L,SP,0xFF]); g.pokes(0xDB10+6,g.peek(0xDB10,6)); g.pokes(0xDB34+6,g.peek(0xDB34,6))
# 飛べる 場所
for a in range(0xD7A0,0xD7A0): pass
t.tp(24,4,10,10); g.wait(30)
for k in seq:
    if k=='w': g.wait(60); sh(); continue
    if k=='x': sh(); continue
    if k=='y': g.wait(6); sh(); continue
    g.press(k,4,20)
sh()
sheet(ps,os.environ.get('OUT','/tmp/w142/fly_%s.png'%os.path.basename(rom))); t.g.cmd('minsp'); print('MINSP', t.g.line()); t.done()
