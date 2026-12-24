import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import *
g=GR(sys.argv[1]); ims=[]
for i in range(140):
    g.press('A' if i%3 else 'S',4,26)
    if i%4==0: ims.append(shot(g))
sheet(ims,T+'intro.png',cols=10)
g.save_state(T+(sys.argv[2] if len(sys.argv)>2 else 'intro')+'.st')
