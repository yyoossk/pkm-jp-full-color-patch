"""第141弾（報告の 直し、クリスタル版 Ver.1.4.11）を 金へ。apply(g, log)：組んだ あと（第140弾の あと）。
 金で 同じ ことが 起きた もの：
 ・サイクリングロードの ブレーキ：坂で 何も 押して いない とき 下を 押した ことに する 所（04:4024・60fps の コピー CE:4024）が 十字キーしか 見て いなかった
   （and $F0）→ $F3（A・B も、赤と 同じ）。
 ・16・18番道路の ゲート（21:24・21:26）の 自転車の 確かめ：左向き（サイクリングロードへ 向かう）とき だけ。
 ・22番道路の ゲート（第139弾 gold_p139）：南の 見張りが 止める とき 主人公を 左（見張り）に 向ける。北は バッジを 持って
   はじめて 通る ときも 赤の「それは たしかに グレーバッジ！」を 出し、scene 2（2回目から 素通り）。
 ・かくとう道場の 図鑑（gold_p139 の dex）：金では ずれは 見えなかったが、クリスタルと 同じく あとは hSCX＝hSCY＝0、
   wBGMapAnchor（$D04D）＝$9800 に（文の 窓と 同じ）。
 ・わざの わく（src/movepower.asm、45:6400）：威力が 戦闘中に きまる わざにも 倍率（めざめるパワーは 個体値の タイプ）、
   固定ダメージ・一撃必殺は 効かない ときだけ「×0」、カウンター・ミラーコート・がまんは 出さない、
   ソニックブーム・りゅうのいかりの いりょくは「ー」（asm/movefx_gold.asm）。
 22番道路の ゲートの 北の 2回目からの 素通りは scene では なく フラグ（c2g.EV_P141 = 7BA）。
 ・サファリゾーン（バンク B1 の 処理、A6 の ゲート）：はじめの 歩数 502 → 500、のこり 0 で 歩いた とき 終わる（$FFFF の 印）、
   ゲートで 下へ 歩く 前に 連れ歩きを ボールへ（第139弾の 処理）。
 金に 当てはまらない もの：トレーナー戦の あとに 固まる（金の 足した フラグ 7BB〜7CB は イベントフラグの 中で、ほかの 用途と
   重ならない）、スタートメニューの サファリの わく（金の スタートメニューは サファリの わくを 出さない）、地名の 窓（金は 別の
   作りの 地名の 窓で、23番道路の 見張りの あとも 窓は 残らなかった）。"""
import os, sys, re, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gold_p138, gold_p139
from gold_p135 import fo, w16, r16

HERE = os.path.dirname(os.path.abspath(__file__))
RGBDS = '/home/claude/rgbds-src'
NB = None


def bank_tail(g, b):
    e = (b + 1) * 0x4000
    while e > b * 0x4000 and g[e - 1] == 0: e -= 1
    return e


def put_bank(g, b, data, gap=4):
    o = bank_tail(g, b) + gap; assert o + len(data) <= (b + 1) * 0x4000, (hex(b), len(data))
    g[o:o + len(data)] = data; return 0x4000 + o % 0x4000


def find1(g, b, pat):
    s = b * 0x4000; i = g.find(pat, s, s + 0x4000); assert i >= 0 and g.find(pat, i + 1, s + 0x4000) < 0, pat.hex()
    return i


# ---------------------------------------------------------------- サイクリングロード
BRAKE_BANKS = (0x04,)
GATES, BICYCLE, LEFT = ((21, 24), (21, 26)), 0x07, 2


def cycling(g, log):
    for b in BRAKE_BANKS:                     # 04 と、60fps の 動きの コピー（CE）
        o = fo(b, 0x4022); assert g[o:o + 7] == bytes.fromhex('4fe6f0c079f680'), (hex(b), g[o:o + 7].hex())
        g[o + 2] = 0xF3
    import gold_p139
    n = 0
    for gm in GATES:
        e = gold_p139.events(g, gm); sb = e['sb']
        for p in {r16(g, c + 4) for c in e['coords']}:
            h = fo(sb, p)
            assert g[h:h + 3] == bytes([0x21, BICYCLE, 0x08]) and g[h + 5] == 0x90, g[h:h + 8].hex()
            stop = r16(g, h + 3)
            code = bytes([0x1C, 0x09, 0x07, LEFT, 0, 0, 0x21, BICYCLE, 0x09, 0, 0, 0x04, sb]) + w16(stop) + b'\x90'
            w = put_bank(g, NB, code); code = bytearray(code); code[4:6] = w16(w + 15); code[9:11] = w16(w + 15)
            g[fo(NB, w):fo(NB, w) + len(code)] = code
            g[h:h + 6] = bytes([0x04, NB]) + w16(w) + b'\0\0'
            n += 1
    assert n == 2, n
    log.append('サイクリングロード：B（A）で とまる（04:4024・CE:4024 $F0→$F3）、16・18番道路の ゲートは 左向きの とき だけ 自転車を 確かめる')


# ---------------------------------------------------------------- わざの わく
MP = 0x45


def asm(src, defs, bank, code):
    d = tempfile.mkdtemp()
    o, gb = os.path.join(d, 'a.o'), os.path.join(d, 'a.gb')
    cmd = [os.path.join(RGBDS, 'rgbasm'), '-o', o] + ['-D%s=%d' % kv for kv in defs.items()] + [src]
    subprocess.run(cmd, check=True)
    subprocess.run([os.path.join(RGBDS, 'rgblink'), '-o', gb, '-n', os.path.join(d, 'a.sym'), o], check=True)
    img = open(gb, 'rb').read()
    sym = {}
    for l in open(os.path.join(d, 'a.sym')):
        m = re.match(r'([0-9a-fA-F]+):([0-9a-fA-F]+) (\S+)', l)
        if m: sym[m.group(3)] = int(m.group(2), 16)
    return img[fo(bank, code):], sym


def moves(g, log):
    o1, o2 = fo(MP, 0x642A), fo(MP, 0x648A)
    assert g[o1:o1 + 6] == bytes.fromhex('faf1cafe0230'), g[o1:o1 + 6].hex()
    assert g[o2:o2 + 10] == bytes.fromhex('faf1cafe02d8faf2ca57'), g[o2:o2 + 10].hex()
    p = put_bank(g, MP, bytes.fromhex('faf0cafe292806faf1cafe02c937c9'))
    code = 0x4000 + (bank_tail(g, NB) + 16) % 0x4000
    blob, sym = asm(os.path.join(HERE, 'asm', 'movefx_gold.asm'), {'CODE': code, 'BANKM': NB}, NB, code)
    end = max(v for k, v in sym.items()) + 8
    n = 0x140; data = blob[:n]; assert not any(blob[n:n + 0x100])
    s = fo(NB, code); assert not any(g[s:s + n]); g[s:s + n] = data
    q = sym['MV_Eff']
    g[o1:o1 + 5] = bytes([0xCD]) + w16(p) + b'\0\0'
    g[o2:o2 + 7] = bytes([0x3E, NB, 0x21]) + w16(q) + bytes([0xCF, 0xC9])
    log.append('わざの わく：りゅうのいかり など「ー」、マグニチュード・めざめるパワー（個体値の タイプ）など 倍率、固定ダメージ・一撃必殺は「×0」だけ'
               '（45:%04X、%02X:%04X）' % (p, NB, q))


# ---------------------------------------------------------------- サファリゾーン
SAF, GATE_BANK = 0xB1, 0xA6
W_STEPS = 0xD98A


def safari(g, log):
    a = find1(g, SAF, bytes.fromhex('3e01ea8ad93ef6ea8bd9')); g[a + 6] = 0xF4
    st = find1(g, SAF, bytes.fromhex('218ad92ab6c87ed601327ede0077c9'))
    ns = put_bank(g, NB, bytes([0x21]) + w16(W_STEPS) + bytes([
        0x7E, 0x3C, 0xC8, 0x2A, 0xB6, 0x28, 0x09,
        0x7E, 0xD6, 0x01, 0x32, 0x7E, 0xDE, 0x00, 0x77, 0xC9,
        0x3E, 0xFF, 0x32, 0x77, 0xC9]))
    g[st:st + 15] = bytes([0x3E, NB, 0x21]) + w16(ns) + bytes([0xCF, 0xC9]) + bytes(8)       # farcall（フラグは そのまま 返る）
    ov = find1(g, SAF, bytes.fromhex('218ad92ab6c0'))
    g[ov:ov + 6] = bytes([0xFA]) + w16(W_STEPS) + bytes([0xFE, 0xFF, 0xC0])
    # ゲートで 下へ 歩く 前に 連れ歩きを ボールへ
    nb9, nb8 = gold_p139.NB, gold_p138.NB
    upd2, on2 = gold_p139.HOLD['upd2'], gold_p139.HOLD['on2']; off = gold_p138.HEAL_LAB['off']
    gb = GATE_BANK * 0x4000; n = 0; hits = []
    for i in range(gb, bank_tail(g, GATE_BANK) - 6):
        if g[i] == 0x68 and g[i + 1] == 0x00:
            t = r16(g, i + 2)
            if not 0x4000 <= t < 0x8000: continue
            mv = bytes(g[gb + t - 0x4000:gb + t - 0x4000 + 4])
            if mv[:2] == b'\x0c\x47' or mv == b'\x0c\x0c\x0c\x47': hits.append((i, t))
    for i, t in hits:
            if True:
                tail = bytes(g[i + 4:i + 7]) if g[i + 4] == 0x14 else bytes([0x90])
                assert tail in (bytes([0x14, 0x00, 0x90]), bytes([0x90])), g[i:i + 8].hex()
                sc = bytearray(bytes([0x0E, nb9]) + w16(on2) + bytes([0x8A, 0x01, 0x0E, nb9]) + w16(upd2) + bytes([0x09, 0, 0]) +
                               bytes([0x0E, nb8]) + w16(off) + bytes([0x68, 0x00, 0, 0]) + tail)
                mvd = bytes(g[gb + t - 0x4000:gb + t - 0x4000 + 5]); mvd = mvd[:mvd.index(0x47) + 1]
                base = 0x4000 + (bank_tail(g, NB) + 4) % 0x4000
                sc[11:13] = w16(base + 4); sc[19:21] = w16(base + len(sc))
                assert put_bank(g, NB, bytes(sc) + mvd) == base
                g[i:i + 4] = bytes([0x04, NB]) + w16(base)
                n += 1
    assert n == 4, n
    log.append('サファリゾーン：はじめ 500歩、のこり 0 で 歩くと 終わる（%02X:%04X）、ゲートで 下へ 歩く 前に 連れ歩きを ボールへ（%d か所）'
               % (NB, ns, n))


def setup(E):
    global NB
    NB = E.next_bank; E.next_bank += 1
    return NB


def apply(g, log):
    cycling(g, log)
    moves(g, log)
    safari(g, log)
