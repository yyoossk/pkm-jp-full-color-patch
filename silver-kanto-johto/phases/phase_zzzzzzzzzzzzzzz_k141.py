"""報告の 直し（第141弾。phase_zzzzzzzzzzzzzz_k140 の あと。クリスタル版の キットから、銀で 起きる ものだけ）
 1 サイクリングロード：坂の 下り（$04:$4023）で 何も 押して いないとき 下を 押した ことに する 判定が 十字キー だけ（and $F0）
   → $F3（A・B も。赤と 同じ「B で とまる」）。
   16・18番道路の ゲートの 自転車の 確かめ（$DB の 8か所）を 左向き（サイクリングロードへ 行く とき）だけに。
 2 サファリゾーン（クリスタルの $6E を 写した もの）：銀では 歩数を へらす 所（クリスタルの CountStep の 頭）が なく、
   歩いても 歩数が へらなかった（ボールが なくなるまで 終わらない）。
   CountStep（$25:$6AAC）の 電話の 確かめ（farcall $24:$413E）の あとに 歩数を へらす（$A1）。のこり 0 で 歩くと $FFFF の 印 →
   ゾーンの シーン スクリプト（$6E:$507D）が 印を 見て 終わり（赤と 同じ：0 に なった あとの 1歩で 終わる）。
   はじめの 歩数 502 → 500（ゲートの 2歩は 数えない）。ゾーンの マップは 銀の 番号（26,86〜94）で 見る
   （写した InSafari $6E:$7140 は クリスタルの 番号の まま だが、野生の 出かたに 使われて いるので さわらない）。
   ゲートで 下へ 歩かせる 前（時間切れ・とちゅうで やめる・500円で「いいえ」の 3か所）に 連れ歩きを ボールに もどす
   （第138弾の $49 の 処理）。
 ※ 22番道路の ゲート（北の 初回の 文・シーン 2、南で サトシを 見張りへ 向ける）は phase_zzzzzzzzzzzzz_k139 の 中で 直した。
 ※ 起きない もの：トレーナー戦の あとに 固まる（銀の 足した フラグは $D752〜$D756・$D763・$D773・$D782・$D785 で、
   WINLOSS $D768・シーン $D769〜$D772 と かさならない）、地名の 札（銀の 札は 文の 窓が 開くと 消える）、道場の 図鑑の ずれ、
   わざの 倍率の 表示（銀には ない）。"""
import os, sys, importlib, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools')); sys.path.insert(0, os.path.join(H, 'phases'))
from gsc import fo
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')


def w16(v): return bytes([v & 0xFF, v >> 8])


BRAKE = (0x04, 0x4023)
GATE_BANK, BICYCLE, LEFT = 0xDB, 0x07, 2
SAF, SGATE = 0x6E, 0x6C
COUNT_STEP_PHONE = (0x25, 0x6AB2)
W_STATUS2, W_STEPS, W_MAPG, W_MAPN = 0xD565, 0xD98A, 0xD9C6, 0xD9C7
SAFARI_G, SAFARI_M0, SAFARI_N = 0x1A, 0x56, 9


def cycling(rom, log):
    o = fo(*BRAKE); assert rom[o - 1:o + 6] == bytes.fromhex('4fe6f0c079f680'), rom[o - 1:o + 6].hex()
    rom[o + 1] = 0xF3
    s, e = GATE_BANK * 0x4000, (GATE_BANK + 1) * 0x4000
    heads = [m.start() + s for m in re.finditer(rb'\x21\x07\x09..\x47\x4C', bytes(rom[s:e]), re.S)]
    assert len(heads) == 8, len(heads)
    bk = K5.Bank(rom, GATE_BANK)
    for h in heads:
        end = rom[h + 3] | rom[h + 4] << 8; back = 0x4000 + (h + 5 - s)
        w = bk.put(bytes([0x1C, 0x09, 0x07, LEFT]) + w16(end) + bytes([0x21, BICYCLE, 0x09]) + w16(end) + bytes([0x03]) + w16(back))
        rom[h:h + 3] = bytes([0x03]) + w16(w)
    log.append('第141弾 1：サイクリングロードの ブレーキ（$04:$4024 $F0 → $F3）・16／18番道路の ゲートの 自転車の 確かめは 左向きだけ（8か所）')


def safari(rom, log, ctx):
    # 歩数を へらす
    o = fo(*COUNT_STEP_PHONE); assert rom[o:o + 6] == bytes.fromhex('3e24213e41cf'), rom[o:o + 6].hex()
    cb = K5.Bank(rom, K5.CODE)
    L = []                                                     # (bytes, jr の 行き先 ラベル)
    def op(bs, to=None): L.append((bytes(bs), to))
    op([0x3E, 0x24, 0x21, 0x3E, 0x41, 0xCF, 0xD8])             # farcall CheckSpecialPhoneCall / ret c
    op([0xFA, *w16(W_STATUS2), 0xCB, 0x4F]); op([0x28, 0], 'no')   # サファリの ゲーム中（bit 1）
    op([0xFA, *w16(W_MAPG), 0xFE, SAFARI_G]); op([0x20, 0], 'no')
    op([0xFA, *w16(W_MAPN), 0xD6, SAFARI_M0, 0xFE, SAFARI_N]); op([0x30, 0], 'no')
    op([0x21, *w16(W_STEPS), 0x7E, 0x3C]); op([0x28, 0], 'no')     # 印 $FF なら なにも しない
    op([0x2A, 0xB6]); op([0x28, 0], 'zero')
    op([0x7E, 0xD6, 0x01, 0x32, 0x7E, 0xDE, 0x00, 0x77]); op([0x18, 0], 'no')   # 1 へらす（上・下の 順）
    L.append((b'', 'L:zero')); op([0x3E, 0xFF, 0x32, 0x77])        # $FFFF
    L.append((b'', 'L:no')); op([0xA7, 0xC9])                      # キャリー なし
    pos = {}; o_ = 0
    for bs, t in L:
        if t and t.startswith('L:'): pos[t[2:]] = o_
        o_ += len(bs)
    code = bytearray(); o_ = 0
    for bs, t in L:
        bs = bytearray(bs)
        if t and not t.startswith('L:'):
            d = pos[t] - (o_ + 2); assert -128 <= d < 128; bs[1] = d & 0xFF
        code += bs; o_ += len(bs)
    code = bytes(code)
    a = cb.put(code)
    rom[o:o + 6] = bytes([0x3E, K5.CODE, 0x21]) + w16(a) + b'\xCF'
    # ゾーンの 終わりの 確かめ：歩数 0 → 印 $FF
    b = SAF * 0x4000; s = bytes(rom[b:b + 0x4000])
    i = s.find(bytes.fromhex('fa89d9a72806218ad92ab6c0')); assert i >= 0 and s.find(bytes.fromhex('fa89d9a72806218ad92ab6c0'), i + 1) < 0
    rom[b + i + 6:b + i + 12] = bytes([0xFA]) + w16(W_STEPS) + bytes([0xFE, 0xFF, 0xC0])
    # 502 → 500
    i = s.find(bytes.fromhex('3e01ea8ad93ef6ea8bd9')); assert i >= 0
    rom[b + i + 6] = 0xF4
    # 連れ歩きを ボールに（ゲートで 下へ 歩く 前）
    hk = ctx['k138_heal']; FB = hk['bank']
    g = SGATE * 0x4000; gs = bytes(rom[g:g + 0x4000])
    mv = gs.find(bytes([0x0F, 0x47, 0x0C, 0x47, 0x0D, 0x0D, 0x47, 0x0C, 0x0C, 0x0C, 0x47])); assert mv >= 0
    ddd = 0x4000 + mv + 7; d1 = ddd - 5
    gbk = K5.Bank(rom, SGATE); n = 0
    for m, tail in ((ddd, bytes([0x14, 0x00, 0x90])), (d1, bytes([0x90]))):
        pat = bytes([0x68, 0x00]) + w16(m) + tail
        hits = [x.start() for x in re.finditer(re.escape(pat), gs)]
        for i in hits:
            base = gbk.put(bytes(4 + 2 + 4 + 3 + 4) + pat)       # 場所を とって から 書く
            lp = base + 4
            sc = (bytes([0x0E, FB]) + w16(hk['on']) + bytes([0x8A, 0x01, 0x0E, FB]) + w16(hk['upd']) + bytes([0x09]) + w16(lp) +
                  bytes([0x0E, FB]) + w16(hk['off']) + pat)
            rom[fo(SGATE, base):fo(SGATE, base) + len(sc)] = sc
            rom[g + i:g + i + 4] = bytes([0x03]) + w16(base) + b'\x90'
            n += 1
    assert n == 3, n
    log.append('第141弾 2：サファリゾーンの 歩数（CountStep → $%02X:%04X、500歩、0 の あとの 1歩で 終わり）・'
               'ゲートで 連れ歩きを ボールに（3か所）' % (K5.CODE, a))


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    cycling(rom, log)
    safari(rom, log, ctx)
    return rom
