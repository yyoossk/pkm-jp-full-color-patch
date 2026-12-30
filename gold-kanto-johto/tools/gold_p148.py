"""第148弾（報告の 直し、クリスタル版 Ver.1.4.18）を 金へ。apply(g, log)：組んだ あと（新しい バンクは 使わない）。
 戦闘中の「はい・いいえ」の「はい」の 文字化け：自分の ポケモンの 状態異常の 字（第128弾、49:5000〜）は 画面の 8行目 x16〜18 の
 VRAM バンク1 の タイル（$7C〜$7E、属性 $0E）。戦闘中は ApplyTilemap（00:33D4）が タイルだけを 送る（00:33E6）ので、
 その上に 重ねた 窓（ニックネームを つけますか？・わすれさせますか？ の はい・いいえ）の 字が バンク1 の 属性の まま 出て いた。
 わざを 忘れさせる 一覧の 窓（01:68D6 Textbox (10,8) 8x8）の 上の 枠も 同じ。金も 同じ（ハーネスで「はい」が「は」だけ）。
 直し：戦闘中（wBattleMode $D108、WRAM バンク 0/1）だけ、8行目 x10〜19 の wAttrmap で バンク1 の ますを 3 に、
 状態の 字（$7C $7D $7E の 並び）を $0E に 戻し、VRAM と ちがう ますだけ 第128弾の CopyEnemy / CopyPlayer で 書き直す
 （その間 hBGMapMode $FFD6 を 0）。ApplyTilemap の タイルだけの 道と、わざを 忘れさせる 一覧の 窓の すぐ あとに 通す。
 コードは バンク 49（第128弾の 状態の 色と 同じ バンク、CopyEnemy・CopyPlayer を ふつうの call で 呼ぶ）の うしろの あき。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gold_p135 import fo, w16

CB = 0x49
SITE = 0x33E6                       # ApplyTilemap の タイルだけの 道（ld a,1 / ldh [hBGMapMode],a / ld c,4 / call DelayFrames / ret）
FORGET = (0x01, 0x68D6)             # ld hl,(10,8) / ld b,8 / ld c,8 / call Textbox
W_BATTLE_MODE, H_BGMAP = 0xD108, 0xD6
TEXTBOX, DELAYFRAMES = 0x0EC1, 0x033C
COPY_PLAYER, COPY_ENEMY = 0x5068, 0x5072
TM, AM = 0xC3A0, 0xCCCD
P_TM, P_AM = TM + 8 * 20 + 10, AM + 8 * 20 + 10
LOG = []


def sync_code():
    c = []; L = {}; J = []
    def jr(op, lab): c.extend([op, 0]); J.append((len(c) - 1, lab))
    c += [0xF0, 0x70, 0xE6, 0x07, 0xFE, 0x02]; jr(0x30, 'ret')              # rSVBK 0/1 だけ
    c += [0xFA, W_BATTLE_MODE & 0xFF, W_BATTLE_MODE >> 8, 0xA7]; jr(0x28, 'ret')
    c += [0xF0, H_BGMAP, 0xF5, 0xAF, 0xE0, H_BGMAP]                         # hBGMapMode を 止める
    c += [0x21, P_AM & 0xFF, P_AM >> 8, 0x06, 10]                           # 8行目 x10〜19：バンク1 → 3
    L['l'] = len(c)
    c += [0x7E, 0xCB, 0x5F]; jr(0x28, 'n')
    c += [0x36, 0x03]
    L['n'] = len(c)
    c += [0x23, 0x05]; jr(0x20, 'l')
    c += [0x21, P_TM & 0xFF, P_TM >> 8, 0x06, 8]                            # 字 7C 7D 7E（x10〜17）
    L['s'] = len(c)
    c += [0x7E, 0xFE, 0x7C]; jr(0x20, 'nx')
    c += [0x23, 0x7E, 0x2B, 0xFE, 0x7D]; jr(0x20, 'nx')
    c += [0x23, 0x23, 0x7E, 0x2B, 0x2B, 0xFE, 0x7E]; jr(0x28, 'f')
    L['nx'] = len(c)
    c += [0x23, 0x05]; jr(0x20, 's'); jr(0x18, 'copy')
    L['f'] = len(c)
    c += [0x11, (AM - TM) & 0xFF, (AM - TM) >> 8, 0x19, 0x3E, 0x0E, 0x22, 0x22, 0x77]
    L['copy'] = len(c)
    c += [0xCD] + list(w16(COPY_ENEMY)) + [0xCD] + list(w16(COPY_PLAYER))
    c += [0xF1, 0xE0, H_BGMAP]
    L['ret'] = len(c)
    c += [0xC9]
    for at, lab in J:
        d = L[lab] - (at + 1); assert -128 <= d < 128; c[at] = d & 0xFF
    return bytes(c)


def expect(g, b, a, hx):
    want = bytes.fromhex(hx.replace(' ', '')); o = a if b == 0 else fo(b, a)
    assert bytes(g[o:o + len(want)]) == want, ('%02X:%04X' % (b, a), g[o:o + len(want)].hex(), hx)


def apply(g, log):
    expect(g, 0, 0x33D4, 'f0 e8 a7 28 0d fa cd c1 fe 00 28 06 3e 01 e0 d6 18 0f')
    expect(g, 0, SITE, '3e 01 e0 d6 0e 04 cd 3c 03 c9')
    expect(g, *FORGET, '21 4a c4 06 08 0e 08 cd c1 0e 21 74 c4')
    expect(g, CB, COPY_PLAYER, '21 4a c4 11 0a 99 06 0a 18 08')
    expect(g, CB, COPY_ENEMY, '21 b4 c3 11 20 98 06 0b')
    e = (CB + 1) * 0x4000
    while g[e - 1] == 0: e -= 1
    a = 0x4000 + (e - CB * 0x4000) + 4
    sync = sync_code()
    a_sync = a
    a_apply = a_sync + len(sync)
    ap = bytes([0xCD]) + w16(a_sync) + bytes([0x3E, 0x01, 0xE0, H_BGMAP, 0x0E, 0x04, 0xC3]) + w16(DELAYFRAMES)
    a_box = a_apply + len(ap)
    box = bytes([0x21, 0x4A, 0xC4, 0x06, 0x08, 0x0E, 0x08, 0xCD]) + w16(TEXTBOX) + bytes([0xC3]) + w16(a_sync)
    code = sync + ap + box
    o = fo(CB, a); assert a + len(code) <= 0x8000 and not any(g[o:o + len(code)]), ('あきが ない', hex(a), len(code))
    g[o:o + len(code)] = code
    g[SITE:SITE + 10] = bytes([0x3E, CB, 0x21]) + w16(a_apply) + bytes([0xC3, 0x08, 0x00, 0x00, 0x00])
    o = fo(*FORGET); g[o:o + 10] = bytes([0x3E, CB, 0x21]) + w16(a_box) + bytes([0xCF, 0, 0, 0, 0])
    log.append('第148弾 戦闘中の 窓の 下の 状態の 字：ApplyTilemap 00:%04X → %02X:%04X、わざを 忘れさせる 一覧 %02X:%04X → %02X:%04X'
               '（Sync %02X:%04X、%d バイト）' % (SITE, CB, a_apply, FORGET[0], FORGET[1], CB, a_box, CB, a_sync, len(code)))
