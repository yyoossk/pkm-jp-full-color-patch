"""手持ちが いっぱいで ボックスへ おくった ポケモンの もちもの（Ver.1.8.1）。python3 qa/t_giftitem.py <rom> dcce（wOTPartyMon1）"""
import sys; sys.path.insert(0,'qa')
src=open('qa/t_giftbox.py').read().split("case_bill(); ")[0].replace("rom, tag = sys.argv[1:3]","rom, tag = sys.argv[1],'it'")
exec(src)
OT=int(sys.argv[2],16)
for bank,addr,name in [(0x27,0x7588,'eevee-prize'),(0x22,0x5864,'tyrogue')]:
    g = start(rom); party6(g)
    for i in range(6): g.poke(OT+48*i+1, 0xc8)
    g.wait(300); script(g, [0x47, 0x04, bank, addr & 255, addr >> 8]); g.wait(30)
    for i in range(10): g.press('A',4,30)
    for i in range(20):
        if g.peek(0xd151)[0]==0: break
        g.press('B',4,30)
    c,sp,m=box(g); print(name,'box',c,'species',m[0],'item',hex(m[1])); g.close()
