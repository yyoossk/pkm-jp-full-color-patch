"""報告の 直し 第149弾（クリスタル版 カントー＆ジョウトの キット「報告の直し_第149弾」から。銀の アドレスで）
 もらう ポケモン・タマゴを、手持ちが いっぱいなら ボックスへ（givepoke は もともと ボックスへ 送る 作りなのに、
 スクリプトが 先に「readvar VAR_PARTYCOUNT / ifequal 6, .NoRoom」で 断って いた）。コードは src/giftbox_silver.asm（$A1）。
  1 手持ちの 数を 調べて 断る 所（1C 01 06 06 lo hi）→「scall 入口 / iftrue .NoRoom」（入口は 各バンクの 空きに farsjump）
    → GB_Full：手持ちも ボックスも いっぱいの ときだけ 断る。
    銀の 所：マサキの おくりもの $13:$4969、コガネの ゲームコーナーの 景品 $13:$5DC1 ほか 5つ、カポエラーの もとの バルキー $22:$5864、
    トゲピーの タマゴ $22:$6856、銀の タマムシの 景品の 部屋 $27:$755F/$7588/$75B1（写し $EB も）、MOD の カントーの 景品（第59弾）
    $C7:$7C91 ほか 5つ。変えない 所：コガネの ゲートの メールの ポケモン $22:$6DEB（31番道路まで 運ぶ）。
  2 トゲピーの タマゴ（giveegg $22:$685C）：手持ちが いっぱいなら 6匹めを 一時 置き場（wOTPartyMon1・2 $DCCE〜）に よけて
    giveegg → タマゴを ボックスの 最後へ → 6匹めを 戻す。「タマゴを もらった！」の あとに「タマゴは マサキの ところへ てんそうされた！」。
  3 育て屋の タマゴ（$05:$71D0「手持ちが いっぱい？ / call DayCare_GiveEgg $72CA」、$05:$71EE ジングルの あとの 待ち）：
    手持ちが いっぱいなら wEggMon（$DC3C）を そのまま ボックスへ。手持ちも ボックスも いっぱいなら もとどおり。
  4 グレンの 化石（第19弾 $63:$44AA/$44C4/$44DE、写し $F6・$F9 も）：手持ちも ボックスも いっぱいなら
    「てもちも ボックスも いっぱいで うけとれない！」で 化石は そのまま。
    ※ タマムシマンションの イーブイは 銀では 第57弾の 道（$C7:$738E → $C7:$736C → 数え方 $C7:$733C）を 通って いるので 変えない。
  5 第57・58弾の「もらえたか」（$C7:$736C・$C7:$75FC）：いっぱいの ときに「てもちも ボックスも いっぱいで うけとれない！」。
  6 ウツギはかせの 3つの ボール（$13:$658C/$65CE/$660A）：3匹分の 空きが ない ときは ウツギはかせの
    「おや もう もてない みたいだね」（$6E:$6F2E）で 何も 取らない。
  新しい イベントフラグは 使って いない。"""
import os, sys, re, subprocess, tempfile, importlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools'))
from gsc import fo
import asmpatch
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')
K9 = importlib.import_module('phase_zzzzzzzzzzzzz_k139')
K12 = importlib.import_module('phase_zzzzzzzzzzzzzzzz_k142')
Asm, R, w16, r16 = K9.Asm, K12.R, K12.w16, K12.r16

CODE, B47 = 0xA1, 0xC7
PRECHECK = ([(0x13, 0x4969)] + [(0x13, a) for a in (0x5DC1, 0x5DEA, 0x5E13, 0x5E88, 0x5EB1, 0x5EDA)] + [(0x22, 0x5864), (0x22, 0x6856)]
            + [(b, a) for b in (0x27, 0xEB) for a in (0x755F, 0x7588, 0x75B1)]
            + [(B47, a) for a in (0x7C91, 0x7CBC, 0x7CE7, 0x7D2E, 0x7D59, 0x7D84)])
KEEP = (0x22, 0x6DEB)                         # メールの ポケモン
TOGEPI = (0x22, 0x685C)                       # giveegg TOGEPI,5 / getstring 689E,1 / scall 68A2 / setevent
FOSSILS = [(b, a) for b in (0x63, 0xF6, 0xF9) for a in (0x44AA, 0x44C4, 0x44DE)]
RESULT = [(B47, 0x736C), (B47, 0x75FC)]
RESULT_BYTES = bytes.fromhex('fa65d1fe023e0028013cea65d1c9')
BALLS = [(0x13, 0x658C), (0x13, 0x65CE), (0x13, 0x660A)]
BALL_GOT = 0x6685
ELM_FULL = (0x6E, 0x6F2E)
DAYCARE_GIVE, DAYCARE_MSG = (0x05, 0x71D0), (0x05, 0x71EE)
T_SENT = 'タマゴは　マサキの　ところへ<L>てんそうされた！'
T_FULL = 'てもちも　ボックスも<L>いっぱいで　うけとれない！'


def text(s, end):
    t = R(s); assert t[-1] == 0x57
    return t[:-1] + bytes([end])


def expect(rom, b, a, hexs):
    o = fo(b, a); want = bytes.fromhex(hexs)
    assert bytes(rom[o:o + len(want)]) == want, ('%02X:%04X' % (b, a), rom[o:o + len(want)].hex())


def assemble(rom, src, defs):
    src = ''.join('DEF %s EQU $%X\n' % kv for kv in defs.items()) + src
    with tempfile.TemporaryDirectory() as d:
        open(d + '/a.asm', 'w', encoding='utf-8').write(src)
        open(d + '/in.gbc', 'wb').write(rom)
        subprocess.run([asmpatch.tool('rgbasm'), '-o', d + '/a.o', d + '/a.asm'], check=True)
        subprocess.run([asmpatch.tool('rgblink'), '-O', d + '/in.gbc', '-o', d + '/out.gbc', '-n', d + '/out.sym', d + '/a.o'],
                       check=True)
        new = open(d + '/out.gbc', 'rb').read()
        sym = {l.split()[1]: int(l.split()[0].split(':')[1], 16) for l in open(d + '/out.sym')
               if re.match(r'[0-9a-f]+:[0-9a-f]+ ', l)}
    assert len(new) == len(rom)
    rom[:] = new
    return sym


def tail_put(rom, b, data, gap=1):
    """バンクの 最後の 空き（0 の 並び）に 置く（前に gap バイト 空ける）"""
    s = rom[b * 0x4000:(b + 1) * 0x4000]
    free = len(s) - len(s.rstrip(b'\x00'))
    assert free >= gap + len(data), (hex(b), free)
    o = b * 0x4000 + 0x4000 - free + gap
    rom[o:o + len(data)] = data
    return 0x4000 + (o - b * 0x4000)


def zero_run_put(rom, b, data, gap=2):
    """バンクの 中の いちばん 長い 0 の 並び（最後の 空きを ふくむ）に 置く"""
    s = bytes(rom[b * 0x4000:(b + 1) * 0x4000])
    best = max(((m.start(), m.end() - m.start()) for m in re.finditer(rb'\x00{8,}', s)), key=lambda t: t[1])
    st, n = best; assert n >= gap * 2 + len(data), (hex(b), n)
    o = b * 0x4000 + st + gap
    rom[o:o + len(data)] = data
    return 0x4000 + st + gap


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    # ---- いま ある ものの 確かめ
    for b, a in PRECHECK:
        o = fo(b, a); assert rom[o:o + 4] == bytes([0x1C, 0x01, 0x06, 0x06]), ('%02X:%04X' % (b, a), rom[o:o + 6].hex())
    expect(rom, *KEEP, '1c010606')
    expect(rom, *TOGEPI, '2eaf05449e680100a26833')
    expect(rom, 0x22, 0x689E, '8f9d0950'); expect(rom, 0x22, 0x68A2, '0c2a0090')
    fossil_sp = []
    for b, a in FOSSILS:
        o = fo(b, a); assert rom[o] == 0x2D and rom[o + 2:o + 5] == bytes([30, 0, 0]) and rom[o + 5] == 0x32, rom[o:o + 8].hex()
        fossil_sp.append(rom[o + 1])
    for b, a in RESULT: expect(rom, b, a, RESULT_BYTES.hex())
    for b, a in BALLS: expect(rom, b, a, '311a0009%02x%02x75' % (BALL_GOT & 0xFF, BALL_GOT >> 8))
    expect(rom, *ELM_FULL, '0082'); assert rom[fo(*ELM_FULL) - 1] == 0x57
    expect(rom, *DAYCARE_GIVE, 'fae8d9fe06302ccdca7221d4db')
    expect(rom, *DAYCARE_MSG, '0e78cd3c03218b721803')

    # ---- $A1：文と コード（src/giftbox_silver.asm）
    t_sent, t_full = text(T_SENT, 0x58), text(T_FULL, 0x57)
    SIZE = 600
    gb = K5.Bank(rom, CODE).put(b'\xff' * SIZE)
    a_sent = gb; a_full = gb + len(t_sent); code_base = a_full + len(t_full)
    o = fo(CODE, gb); rom[o:o + len(t_sent) + len(t_full)] = t_sent + t_full
    t47 = text(T_FULL, 0x58)
    g47 = K5.Bank(rom, B47).put(b'\xff' * (len(t47) + 24))
    o = fo(B47, g47); rom[o:o + len(t47)] = t47
    src = open(os.path.join(H, 'src', 'giftbox_silver.asm'), encoding='utf-8').read()
    sym = assemble(rom, src, {'GB_BANK': CODE, 'GB_BASE': code_base, 'GB47_BASE': g47 + len(t47),
                              'GB_EggSentText': a_sent, 'GB47_FullText': g47})
    assert sym['GB47_End'] <= g47 + len(t47) + 24

    def callasm(lab): return bytes([0x0E, CODE]) + w16(sym[lab])
    a = Asm()
    a.label('fc'); a.db(callasm('GB_Full'), 0x90)
    tb, ta = TOGEPI
    a.label('egg'); a.db(callasm('GB_EggPrep'), 0x2E, 0xAF, 0x05, callasm('GB_EggPost'), 0x09, 'egg_b', 0x04, tb, w16(ta + 3))
    a.label('egg_b'); a.db(0x44, 'tama', 0x01, 0x0D, 0x2A, 0x00, callasm('GB_PrintEggSent'), 0x04, tb, w16(ta + 10))
    a.label('tama'); a.db(bytes.fromhex('8f9d0950'))
    sps = sorted(set(fossil_sp))
    for sp in sps:
        a.label('fo%02x' % sp); a.db(0x2D, sp, 30, 0, 0, 0x06, 2, 'fof', 0x90)
    a.label('fof'); a.db(0x4C, 'full', 0x53, 0x49, 0x92)
    for k, (bb, ba) in enumerate(BALLS):
        a.label('ball%d' % k); a.db(0x31, w16(0x1A), 0x09, 'ballg', callasm('GB_Room3'), 0x08, 'ballf', 0x04, bb, w16(ba + 6))
    a.label('ballg'); a.db(0x04, 0x13, w16(BALL_GOT))
    a.label('ballf'); a.db(0x47, 0x4B, ELM_FULL[0], w16(ELM_FULL[1]), 0x53, 0x49, 0x90)
    a.label('full'); a.db(t_full)
    L = a.place(K5.Bank(rom, CODE))
    assert sym['GB_End'] <= gb + SIZE, (hex(sym['GB_End']), hex(gb + SIZE))

    # ---- 場所
    stubs = {}
    for b in sorted({b for b, _ in PRECHECK}):
        st = bytes([0x04, CODE]) + w16(L['fc'])
        if b == TOGEPI[0]: st += bytes([0x04, CODE]) + w16(L['egg'])
        if b in (0x27, 0xEB): stubs[b] = tail_put(rom, b, st, 1)
        elif b == B47: stubs[b] = K5.Bank(rom, b).put(st)
        else: stubs[b] = zero_run_put(rom, b, st)
    for b, ad in PRECHECK:
        o = fo(b, ad); rom[o:o + 3] = bytes([0x00]) + w16(stubs[b]); rom[o + 3] = 0x09        # scall 入口 / iftrue .NoRoom
    o = fo(*TOGEPI); rom[o:o + 3] = bytes([0x03]) + w16(stubs[TOGEPI[0]] + 4)                  # sjump 入口2
    for (b, ad), sp in zip(FOSSILS, fossil_sp):
        o = fo(b, ad); rom[o:o + 5] = bytes([0x01, CODE]) + w16(L['fo%02x' % sp]) + bytes([0x85])   # farscall / waitsfx
    for b, ad in RESULT:
        o = fo(b, ad); rom[o:o + 3] = bytes([0xC3]) + w16(sym['GB47_Given'])
    for k, (b, ad) in enumerate(BALLS):
        o = fo(b, ad); rom[o:o + 4] = bytes([0x04, CODE]) + w16(L['ball%d' % k])
    o = fo(*DAYCARE_GIVE)
    rom[o:o + 10] = bytes([0x3E, CODE, 0x21]) + w16(sym['GB_DayCareGive']) + bytes([0xCF, 0x38, 0x2B, 0x00, 0x00])
    o = fo(*DAYCARE_MSG)
    rom[o:o + 8] = bytes([0x3E, CODE, 0x21]) + w16(sym['GB_DayCareMsg']) + bytes([0xCF, 0x00, 0x00])
    log.append('第149弾：もらう ポケモン・タマゴを ボックスへ（手持ちの 確かめ %d か所・トゲピーと 育て屋の タマゴ・化石 %d・'
               '「もらえたか」2・ウツギはかせの ボール 3。コード $%02X:%04X、入口 %s）' % (
                   len(PRECHECK), len(FOSSILS), CODE, gb, ' '.join('$%02X:%04X' % kv for kv in sorted(stubs.items()))))
    return rom
