import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
which=sys.argv[1]
t=T(which); g=t.g; ps=[]
def sh(): ps.append(t.s())
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
if which=='oldman':
    for rnd in range(2):
        t.tp(21,4,22,17); t.face('U'); sh()
        g.press('A',4,40)
        for i in range(30):
            sh() if i%2==0 else None; g.press('A',4,25)
        for i in range(6): g.press('B',4,25)
        sh()
if which=='prize':
    g.poke(0xD9EF,0) # dummy
    # コインケース・コイン
    t.tp(21,20,2,2); t.face('U'); sh()
    g.press('A',4,40)
    for i in range(12): sh(); g.press('A',4,25)
sheet(ps,'/tmp/w142/%s.png'%which); t.done()
