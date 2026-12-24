import sys, os; rk=sys.argv[1]; sys.argv=[sys.argv[0],rk,'none']
exec(open('k4.py').read().split("if test=='icefire':")[0])
set_party(g,[mon(PK['PIKACHU'],20,30,50,[MV['TACKLE']],[30],stats=(80,30,60,40),status=0x40,exp=9200)])
trainer_battle(g,0xCA,1); g.pokes(W['wEnemyMonHP'],[0,1]); g.pokes(W['wEnemyMonMoves'],[MV['SPLASH'],0,0,0]); g.poke(W['wEnemySelectedMove'],MV['SPLASH'])
g.poke(W['wBattleMonStatus'],0x08)
g.press('A',4,30); g.press('A',4,60)
for i in range(30):
    if has(g,'とく'): print(rk,'箱の字がある',i); g.wait(30); g.shot('out/box_%s.png'%rk); t=g.peek(0xC3A0+2*20,20); a=g.vpeek(0,0x9800+2*32,20); b=g.vpeek(0,0x9C00+2*32,20); print('属性',g.vpeek(1,0x9C00+2*32,20), g.vpeek(1,0x9C00+4*32,20)); print('9800',a); print('9C00',b); print('STAT',hex(g.peek(0xFF41,1)[0]),'LYC',g.peek(0xFF45,1),'IE',hex(g.peek(0xFFFF,1)[0]),'SCX',g.peek(0xFF42,2)); print('FFBA',g.peek(0xFFBA,1),'FFBB',g.peek(0xFFBB,1),'LCDC',hex(g.peek(0xFF40,1)[0]),'WY',g.peek(0xFF4A,2),'hWY',g.peek(0xFFB0,1),g.pc()); break
    g.press('A',4,40)
else: print(rk,'箱の字なし')
g.close()
