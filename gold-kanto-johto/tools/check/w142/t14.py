import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
ps=[]
for rom,tag in (('/home/claude/work/out/g135.gbc','old'),('/home/claude/work/out/gold_full.gbc','new')):
    t=T('sv'+tag, rom=rom); g=t.g
    g.poke(0xD675,4); t.tp(22,1,6,24); g.wait(30); ps.append(t.s()); print(tag, g.peek(0xD675), g.pals()[-140:])
    g.down('L'); g.wait(16); g.up('L'); g.wait(20); ps.append(t.s())
    g.close()
sheet(ps,'/tmp/w142/surf.png')
