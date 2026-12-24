import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T
t=T('r7'); g=t.g
t.tp(26,31,3,4); g.down('U'); g.wait(20); g.up('U')
for i in range(40):
    g.wait(30)
    if g.peek(0xD116)[0]: break
    g.press('A',4,10)
g.wait(200)
m=bytes(g.peek(0xC000,0x2000))
for i in range(len(m)-8):
    n=m[i]
    if 3<=n<=6 and m[i+1+n]==0xFF and 0x12 in m[i+1:i+1+n] and 0x09 in m[i+1:i+1+n]: print(hex(0xC000+i), m[i:i+9].hex(' '))
g.save_state('/tmp/w142/gary.st'); g.close()
