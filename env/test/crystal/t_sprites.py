import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import *
rom=sys.argv[1]; tag=sys.argv[2]; gp,mp,x,y=map(int,sys.argv[3:7])
g=setup(rom,'s2'+tag,warp(gp,mp,x,y)); g.wait(60)
u=bytes(g.peek(0xd185,64)); lst={u[i]:u[i+1] for i in range(0,64,2) if u[i]}
ob=objs(g); miss=[o for o in ob if o[1]>=0xa3 and o[1]<0xe0 and o[1] not in lst]
print(tag,'npcmons',[o for o in ob if 0xa3<=o[1]<0xe0],'missing',miss,'tilecheck',tilecheck(g),'entries',len(lst))
big(shot(g)).save(T+'s2_%s.png'%tag)
