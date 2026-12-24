import sys,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
t=T('pcx'); g=t.g
g.poke(0xDA10,0x40)
for k in 'SwAww':
    if k=='w': g.wait(40); continue
    g.press(k,4,20)
m=g.peek(0xC3A0,360)
for r in range(18): print(r, ' '.join('%02x'%x for x in m[r*20:r*20+20]))
a=g.peek(0xCCCD,360)
for r in range(4): print('A',r, ' '.join('%02x'%x for x in a[r*20:r*20+20]))
t.done()
