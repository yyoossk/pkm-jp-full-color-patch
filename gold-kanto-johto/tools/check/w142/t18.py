import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
from t1h import sheet
import os
t=T('lp',rom=os.environ.get('ROM','/home/claude/work/out/gold_full.gbc')); g=t.g; ps=[]
t.tp(17,5,9,19); 
for i in range(12): g.wait(7); ps.append(t.s())
sheet(ps,'/tmp/w142/lapras.png'); t.done()
