import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
rom=sys.argv[1]
for (a,b,x,y,d) in [(25,3,1,11,'R'),(25,3,5,11,'U'),(12,7,4,7,'U'),(12,7,1,4,'R'),(24,4,8,10,'R'),(22,1,10,10,'D')]:
    t=T('sp',rom=rom); g=t.g
    t.tp(a,b,x,y,wait=150)
    if len(sys.argv)>2: g.poke(0xFF41,0)
    key=0xD9C9 if d in 'LR' else 0xD9C8
    last=g.peek(key)[0]; ts=[]
    g.down(d)
    for f in range(200):
        g.wait(1); v=g.peek(key)[0]
        if v!=last: ts.append(f); last=v
    g.up(d)
    print((a,b), [ts[i+1]-ts[i] for i in range(len(ts)-1)])
    g.close()
