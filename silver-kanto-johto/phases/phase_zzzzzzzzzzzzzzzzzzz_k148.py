"""報告の 直し 第148弾（クリスタル版 カントー＆ジョウトの キット「報告の直し_第148弾」から。銀の アドレスで）
 戦闘中の「はい・いいえ」の「はい」の 字が 化ける：
  自分の ポケモンの 状態異常の 字（色つき）は、8行目の 名前の うしろに VRAM バンク1 の タイル $7C〜$7E（属性 $0E）として
  置いて いる（src/statuscolor_silver.asm の SC_Player）。戦闘中の ApplyTilemap（$00:$33D4）は スプライトが 止まって いるので
  タイルだけを 送る 道（$00:$33E6）を 通り、属性は 送らない。名前が 長いと 状態の 字は 14〜18列に 来るので、そこに 重なった
  「ニックネームを つけますか？」「わすれさせますか？」などの 窓の 字が バンク1 の 属性の まま 出て いた（銀でも 起きる。
  フシギダネ・まひ で 捕まえて「はい」の「い」が 消えるのを 確かめた）。
 直し：戦闘中（wBattleMode $D108）だけ、$A1 の Sync を
  ・ApplyTilemap の タイルだけを 送る 道（$00:$33E6 → farcall。Sync の あと もとの 3e01 e0d6 0e04 cd3c03 c9）
  ・わざを 忘れさせる 一覧の 窓を 描いた すぐ あと（$01:$689B の Textbox (10,8) 8×8 → farcall Box）
  で 通す。Sync：8行目 10〜19列の wAttrmap で バンク1 の まま 残った ますを HUD の 属性 3 に、状態の 字（タイル 7C 7D 7E が
  並んだ 所）だけ $0E に 戻し、VRAM の 属性が ちがう ますだけ 属性と タイルを その場で 書く（書く 間は hBGMapMode を 0 に）。
  ※ 戦闘の わざの 一覧（$0F:$6337）は クリスタルでも 直して いない（キットで 確かめた 窓と 同じ）。"""
import os, sys, importlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools'))
from gsc import fo
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')
K12 = importlib.import_module('phase_zzzzzzzzzzzzzzzz_k142')
w16 = K12.w16

CODE = 0xA1
AT_START, AT_SITE = 0x33D4, 0x33E6
TILES_ONLY = bytes.fromhex('3e01e0d60e04cd3c03c9')
FM_BANK, FM_SITE = 0x01, 0x689B
FM_OLD = bytes.fromhex('214ac406080e08cdc10e')
W_BATTLE_MODE, H_BGMAPMODE = 0xD108, 0xD6
TM, AM = 0xC3A0, 0xCCCD
ROW, X0 = 8, 10
P_TM, P_AM = TM + ROW * 20 + X0, AM + ROW * 20 + X0
VRAM = 0x9800 + ROW * 32 + X0


def sync(base, tail):
    """Sync（早く ぬける ときも tail へ）。base ＝ 置く 番地"""
    c = []; L = {}; J = []
    def jr(op, lab): c.extend([op, 0]); J.append((len(c) - 1, lab))
    def lab(n): L[n] = len(c)
    c += [0xF0, 0x70, 0xE6, 0x07, 0xFE, 0x02]; jr(0x30, 'end')            # WRAM バンク 0/1 だけ
    c += [0xFA, W_BATTLE_MODE & 0xFF, W_BATTLE_MODE >> 8, 0xA7]; jr(0x28, 'end')
    c += [0xF0, H_BGMAPMODE, 0xF5, 0xAF, 0xE0, H_BGMAPMODE]                # hBGMapMode を 止める
    c += [0x21, P_AM & 0xFF, P_AM >> 8, 0x06, 10]                          # バンク1 の まま → 3
    lab('l'); c += [0x7E, 0xCB, 0x5F]; jr(0x28, 'n'); c += [0x36, 0x03]
    lab('n'); c += [0x23, 0x05]; jr(0x20, 'l')
    c += [0x21, P_TM & 0xFF, P_TM >> 8, 0x06, 8]                           # 7C 7D 7E の 並び → $0E
    lab('s'); c += [0x7E, 0xFE, 0x7C]; jr(0x20, 'nx')
    c += [0x23, 0x7E, 0x2B, 0xFE, 0x7D]; jr(0x20, 'nx')
    c += [0x23, 0x23, 0x7E, 0x2B, 0x2B, 0xFE, 0x7E]; jr(0x28, 'f')
    lab('nx'); c += [0x23, 0x05]; jr(0x20, 's'); jr(0x18, 'copy')
    lab('f'); c += [0x11, (AM - TM) & 0xFF, (AM - TM) >> 8, 0x19, 0x3E, 0x0E, 0x22, 0x22, 0x77]
    lab('copy')
    c += [0x21, P_TM & 0xFF, P_TM >> 8, 0x11, VRAM & 0xFF, VRAM >> 8, 0x06, 10]
    lab('c'); c += [0xC5, 0xE5, 0x01, (AM - TM) & 0xFF, (AM - TM) >> 8, 0x09, 0x46, 0xE1]   # b ＝ wAttrmap
    c += [0xF3, 0x3E, 0x01, 0xE0, 0x4F]
    lab('w1'); c += [0xF0, 0x41, 0xE6, 0x02]; jr(0x20, 'w1')
    c += [0x1A, 0xB8]; jr(0x28, 'same')
    c += [0x78, 0x12, 0xAF, 0xE0, 0x4F]                                    # 属性 → タイル
    lab('w2'); c += [0xF0, 0x41, 0xE6, 0x02]; jr(0x20, 'w2')
    c += [0x7E, 0x12]
    lab('same'); c += [0xAF, 0xE0, 0x4F, 0xFB, 0x23, 0x13, 0xC1, 0x05]; jr(0x20, 'c')
    c += [0xF1, 0xE0, H_BGMAPMODE]
    lab('end'); c += list(tail)
    for at, n in J:
        d = L[n] - (at + 1); assert -128 <= d < 128, n; c[at] = d & 0xFF
    return bytes(c)


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    assert rom[AT_START:AT_START + 4] == bytes.fromhex('f0e8a728') and rom[AT_SITE:AT_SITE + 10] == TILES_ONLY
    o = fo(FM_BANK, FM_SITE)
    assert bytes(rom[o:o + 10]) == FM_OLD and rom[o + 10:o + 13] == bytes.fromhex('2174c4')
    bk = K5.Bank(rom, CODE)
    n = len(sync(0, TILES_ONLY)) + len(sync(0, b'\xc9')) + 12
    a = bk.put(b'\xff' * n)
    sa = sync(a, TILES_ONLY); sb = sync(a, b'\xc9'); b_sync = a + len(sa); b_box = b_sync + len(sb)
    box = bytes([0x21, 0x4A, 0xC4, 0x01, 0x08, 0x08, 0xCD, 0xC1, 0x0E, 0xC3]) + w16(b_sync)
    code = sa + sb + box; assert len(code) == n
    p = fo(CODE, a); rom[p:p + n] = code
    rom[AT_SITE:AT_SITE + 10] = bytes([0x3E, CODE, 0x21]) + w16(a) + bytes([0xC3, 0x08, 0x00, 0x00, 0x00])
    rom[o:o + 10] = bytes([0x3E, CODE, 0x21]) + w16(b_box) + bytes([0xCF, 0, 0, 0, 0])
    log.append('第148弾：戦闘の 状態異常の ますに 重なる 窓（ApplyTilemap $00:%04X → $%02X:%04X、わざを 忘れさせる 一覧 '
               '$01:%04X → $%02X:%04X、Sync $%02X:%04X）' % (AT_SITE, CODE, a, FM_SITE, CODE, b_box, CODE, b_sync))
    return rom
