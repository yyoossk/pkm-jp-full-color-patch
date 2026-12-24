from lib import *
import sys
g=start(sys.argv[1]); go(g,26,3,2); g.wait(30); out=[]
for k in 'DDDLLLLUURRRDDLL':
    step(g,k); out.append((pos(g),fwpos(g)))
print(out); g.close()
