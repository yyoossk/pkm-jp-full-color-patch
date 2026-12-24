import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import *
g=GR(sys.argv[1],state=T+(sys.argv[2] if len(sys.argv)>2 else 'intro')+'.st'); ims=[]
for i in range(30):
    g.press('A',4,40)
    if i%3==0: ims.append(shot(g))
g.wait(120); ims.append(shot(g))
print(bytes(g.peek(0xdc7b,4)).hex())
sheet(ims,T+'room.png',cols=6)
g.save_state(T+(sys.argv[3] if len(sys.argv)>3 else 'room')+'.st')
