import sys,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
rom=sys.argv[1]; seq=sys.argv[2]; tag=sys.argv[3]
t=T('bt'+tag,rom=rom); g=t.g; ps=[]
def sh(): ps.append(t.s())
o=g.peek(0xD1AB)[0]; g.poke(0xD1AB,(o&~7)|1)
g.pokes(0xD5EF,[1,1,10,0xFF]); g.poke(0xDA10,0x40)
X=int(os.environ.get('X','40')); Y=int(os.environ.get('Y','8')); t.tp(24,3,X,Y); sh()
n=0
while not g.peek(0xD108)[0] and n<60:
    d='L' if n%2 else 'R'; g.down(d); g.wait(16); g.up(d); g.wait(4); n+=1
print('battle',g.peek(0xD108), n)
g.wait(200)
for i in range(6): g.press('A',4,20)
g.wait(60)
g.poke(0xD0EF,int(os.environ.get('ES','8'))); g.poke(0xCB10,int(os.environ.get('PS','64'))); g.poke(0xDA10,int(os.environ.get('PS','64')))   # どく・まひ
sh()
for k in seq:
    if k=='w': g.wait(40); sh(); continue
    if k=='x': sh(); continue
    g.press(k,4,20)
for i in range(8): g.wait(6); sh()
sheet(ps,os.environ.get('OUT','/tmp/w142')+'/ball_%s.png'%tag); t.done()
