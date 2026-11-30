"""第131弾（報告の 直し）の 金版で、金の 側で する もの。apply(g, log)
 MOD 側（スクリプト）は kj7/kj7_mod.py（化石の 人・みさきのこや・ハナダジムの 像・博物館の 案内人・バッジの 一覧・ポケモン 16匹の faceplayer）。
 わざマシンの ボール 20こは gold_tutor.py（TM_BALLS）、かいぱんやろうの 見つけかたは asm127/trainer_sight_gold.asm
 （金の ハナダジムの プールは 水 $29 なので もとから 来る。壁の 上の トレーナーの 分を キットと 同じに 入れた）。
 ここ：メラニーの 家（G26_073）の フシギダネ・ナゾノクサを 新しい 絵 $E4・$E5（gold_p126 の 絵の フック）に、
   フシギダネは 下向きに 立つ、ナゾノクサは ゆっくり ぐるぐる（キットと 同じ）。"""
import sys
def fo(b, a): return b * 0x4000 + a - 0x4000
STANDING_DOWN, SPINRANDOM_SLOW = 0x06, 0x03


def melanie(g, log):
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check'))
    from redmap import port_maps
    at = port_maps(bytearray(g))[(26, 73)]['attr']; sb = at['scbank']; ev = fo(sb, at['events'])
    o = ev + 2; o += 1 + 5 * g[o]; o += 1 + 8 * g[o]; o += 1 + 5 * g[o]; n = g[o]; o += 1
    k = 0
    for i in range(n):
        p = o + 13 * i
        if g[p] == 0x93: g[p] = 0xE4; g[p + 3] = STANDING_DOWN; k += 1
        elif g[p] == 0x85: g[p] = 0xE5; g[p + 3] = SPINRANDOM_SLOW; k += 1
    assert k == 2, k
    log.append('第131弾 メラニーの 家：フシギダネ $E4（下向き）・ナゾノクサ $E5（ぐるぐる）')


def apply(g, log):
    melanie(g, log)
