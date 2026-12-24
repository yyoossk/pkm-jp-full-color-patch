import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); sys.path.insert(0,'/home/claude/repo/gold-kanto-johto/tools'); sys.path.insert(0,'/home/claude/repo/gold-kanto-johto/tools/check')
from talk import T
from redmap import port_maps
rom=sys.argv[1] if len(sys.argv)>1 else '/home/claude/work/out/gold_full.gbc'
M=port_maps(bytearray(open(rom,'rb').read()))
t=T('st',rom=rom); g=t.g
for k in [(25,10)]+[(26,m) for m in range(26,36)]:
    for x,y,dst in M[k]['warps']:
        if y: continue
        t.tp(k[0],k[1],x,2,wait=150)
        g.down('U'); g.wait(50); g.up('U'); g.wait(120)
        r=g.peek(0xD9C6,4); print(k,(x,y),'->',dst,'got',r[:2], 'OK' if tuple(r[:2])==dst else 'NG')
t.g.close()
