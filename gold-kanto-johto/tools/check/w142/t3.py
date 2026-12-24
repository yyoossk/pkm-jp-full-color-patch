import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
ps=[]
for m in (0xF1,0xF4,0xF2):
    t=T('s3'); g=t.g
    g.poke(0xD9C6,26); g.poke(0xD9C7,26); g.poke(0xD9C8,3); g.poke(0xD9C9,26); g.poke(0xFFA1,m); g.poke(0xD14B,1); g.wait(200)
    ps.append(t.s()); g.down('U'); g.wait(60); g.up('U'); g.wait(120); ps.append(t.s()); print(hex(m), g.peek(0xD9C6,4)); t.g.close()
sheet(ps,'/tmp/w142/s3.png')
