import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from h import *
rom,name=sys.argv[1],sys.argv[2]
os.makedirs('st',exist_ok=True)
g=GR(rom); g.wait(400)
for i in range(6): g.press('S',4,60)
for i in range(200): g.press('A',4,25)
for i in range(6): g.press('B',4,30)
g.wait(30); g.save_state(f'st/{name}.st'); print(name,hex(mapid(g)),pos(g)); g.close()
