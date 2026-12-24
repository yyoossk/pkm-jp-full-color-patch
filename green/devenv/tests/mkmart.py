# ニビシティの フレンドリィショップの 入口に ワープして、1歩 左に 進んだ 所（st/mart.st）を 作る（qty.py 用）
from lib import *
g=start('s')
g.pokes(wPlayerMoney,[0x99,0x99,0x99])
g.poke(0xff8b,0x38); g.poke(0xd3ae,0); g.poke(0xd2e4,2); g.poke(0xd6ac,g.peek(0xd6ac)[0]|8)
g.wait(150)
for d in 'UUUL':
    g.down(d); g.wait(17); g.up(d); g.wait(10)
g.save_state(os.path.join(HERE,'st','mart.st')); g.close()
print('st/mart.st')
