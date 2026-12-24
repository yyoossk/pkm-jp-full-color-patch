from lib import *
import sys
rom,tag=sys.argv[1:3]
# 写す 場所：マップ, warp, ワープ後に 主人公を おく 場所（y,x）
L=[('r39',1,13,1,(8,5)),('barn',1,10,1,None),('lake',9,6,2,(25,20)),('rkt',3,42,1,(9,6)),('gate',11,21,1,None),('verm',12,3,2,(9,24)),('park',3,15,1,(38,24)),('celadon',21,4,1,(13,26))]
for name,gp,mp,w,at in L:
    g=start(rom); go(g,gp,mp,w); g.wait(60)
    if at:
        # その 場で 主人公の 座標を 書きかえて 画面を 作りなおす（ワープ先を その 場所に）
        script(g,[0x3c,gp,mp,at[1],at[0],0x90])
        g.wait(150)
    g.shot(f'/tmp/f2_{tag}_{name}.png'); g.close()
