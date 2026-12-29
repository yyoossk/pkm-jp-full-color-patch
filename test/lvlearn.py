# トレーナー戦でレベルアップ（わざを覚えるところも通る）したあと、相手が次に出すポケモンがおかしくならないか（ピカチュウ Ver.4.01 の直しの確かめ）
#   python3 lvlearn.py 版 わざの数   （OPP=0xDD ジャグラー / 0xC9 たんパンこぞう など、NO=トレーナーの番号）
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
rk=sys.argv[1]; nm=int(sys.argv[2]) if len(sys.argv)>2 else 1; sys.argv=[sys.argv[0],rk,'none']
exec(open('k4.py').read().split("if test=='icefire':")[0])
opp=int(os.environ.get('OPP','0xC9'),0); no=int(os.environ.get('NO','1')); O=f'out/lvl_{rk}_{nm}_{opp:x}'
mv=[MV['TACKLE'],0x27,0x62,MV['GROWL']][:nm]   # たいあたり・しっぽをふる・でんこうせっか・なきごえ
set_party(g,[mon(PK['RATTATA'],13,60,60,mv,[30]*nm,stats=(80,40,60,30),exp=14**3-1)])
trainer_battle(g,opp,no)
sp0=g.peek(0xD81C,6); n=g.peek(W['wEnemyPartyCount'])[0]
g.pokes(W['wEnemyMonHP'],[0,1])
g.press('A',4,30); g.press('A',4,60); box=False
for i in range(60):
    if mu(g) and i>5: break
    if not g.peek(W['wIsInBattle'])[0]: break
    if has(g,'とく'): box=True
    g.press('A',4,40); sh()
pos=g.peek(W['wEnemyMonPartyPos'])[0]; sp=g.peek(0xCFCC)[0]
ok=(not g.peek(W['wIsInBattle'])[0] and n==1) or (pos<n and sp==sp0[pos])
print(rk,'相手',hex(opp),'わざ',nm,'レベル',g.peek(W['wPartyMon1']+33)[0],'箱',box,'相手の並び',sp0[:n],'次',pos,hex(sp),'ok' if ok else 'BAD',
      'SVBK',g.peek(0xFF70)[0]&7)
g.close(); sheet(ims,O+'.png')
