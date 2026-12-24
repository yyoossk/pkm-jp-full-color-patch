import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T, flag
from t1h import sheet
arr=sys.argv[1]=='1'; seq=sys.argv[2]
t=T('ev'); g=t.g; ps=[]
def sh(): ps.append(t.s())
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
P=0xD9F0
SP=int(__import__("os").environ.get("SP","123")); LV=int(__import__("os").environ.get("LV","36")); g.poke(0xD9E9,SP); g.poke(P,SP); g.poke(P+0x1F,LV); g.poke(P+8,0); g.poke(P+9,0); g.poke(P+10,0)
g.pokes(0xD5AA,[1,0x20,5,0xFF])
if arr: t.ev(0x34C)
else: t.ev(0x34C,False)
t.tp(26,1,5,5) if False else None
g.wait(30); sh()
for k in seq:
    if k=='w': g.wait(60); sh(); continue
    g.press(k,4,30); sh()
print(g.peek(P,1), g.peek(0xD9E9,2), g.peek(P+0x1F,1))
sheet(ps,'/tmp/w142/ev%d.png'%arr); t.done()
