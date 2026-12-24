import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
t=T('sf'); g=t.g; ps=[]
print('tod', g.peek(0xD55B,1))
for tod in (0,1,2):
    for (a,b,x,y) in [(26,88,20,20),(26,90,20,10),(26,89,4,4),(26,84,10,10)]:
        t.tp(a,b,x,y,wait=10); g.poke(0xD55B,tod); g.wait(100); g.poke(0xD55B,tod); ps.append(t.s()); print(tod,(a,b),g.peek(0xD55B,1), g.pals()[:40])
sheet(ps,'/tmp/w142/safari.png'); t.done()
