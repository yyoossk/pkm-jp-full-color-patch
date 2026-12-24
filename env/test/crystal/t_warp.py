import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import *
rom=sys.argv[1]; gp,mp,x,y=map(int,sys.argv[2:6])
g=setup(rom,'p%d_%d_%d_%d'%(gp,mp,x,y),warp(gp,mp,x,y))
print(gp,mp,objs(g)); big(shot(g)).save(T+'p%d_%d_%d_%d.png'%(gp,mp,x,y))
