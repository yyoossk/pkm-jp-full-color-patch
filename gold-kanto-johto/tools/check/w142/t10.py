import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
t=T('pz'); g=t.g; ps=[]
def sh(): ps.append(t.s())
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
print(g.peek(0xD5D4,4), g.peek(0xD56D,2))
g.poke(0xD5D4,1); g.poke(0xD5D5,0x36); g.poke(0xD5D6,0xFF); g.poke(0xD56D,0x27); g.poke(0xD56E,0x0F)
t.tp(21,20,2,2); t.face('U'); sh()
seq=sys.argv[1]
for k in seq:
    if k=='w': g.wait(40); sh(); continue
    g.press(k,4,40); sh()
print('coins', g.peek(0xD56D,2), 'tm15?', g.peek(0xD5AA,4))
sheet(ps,'/tmp/w142/pz_%s.png'%seq); t.done()
