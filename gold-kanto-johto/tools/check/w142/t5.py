import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); sys.path.insert(0,'/home/claude/repo/gold-kanto-johto/tools'); sys.path.insert(0,'/home/claude/repo/gold-kanto-johto/tools/check')
from talk import T
from redmap import port_maps
rom='/home/claude/work/out/gold_full.gbc'
M=port_maps(bytearray(open(rom,'rb').read()))
for k in [(26,m) for m in range(31,36)]:
    for x,y,dst in M[k]['warps']:
        if y: continue
        t=T('st',rom=rom); g=t.g
        t.tp(k[0],k[1],x,2,wait=150)
        g.down('U'); g.wait(50); g.up('U'); g.wait(120)
        r=g.peek(0xD9C6,4); ok=tuple(r[:2])==dst; print(k,(x,y),'->',dst,'got',r, 'OK' if ok else 'NG')
        if not ok: t.s('/tmp/w142/ng_%d_%d.png'%(k[1],x))
        g.close()
