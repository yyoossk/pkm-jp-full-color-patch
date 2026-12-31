"""第149弾（報告の 直し、クリスタル版 Ver.1.4.19）を 金へ。apply(g, log)：組んだ あと（新しい バンクは 使わない）。
 もらう ポケモン・タマゴを、手持ちが いっぱいなら ボックスへ（金の givepoke も 手持ちが いっぱいなら ボックスへ 送る 作りだが、
 スクリプトが 先に「readvar VAR_PARTYCOUNT / ifequal 6, .NoRoom」で 断って いた）。asm/giftbox_gold.asm（キットの asm を 金の 住所に）。
 コードと スクリプトは 第145弾の バンク（gold_p145.NB）の うしろの あき、第57・58弾の「もらえたか」は 94 の あき。
 1. 手持ちの 数で 断る 所（1C 01 06 06 lo hi）→「scall 入口 / iftrue .NoRoom」（入口は その バンクの あきに farsjump）：
    金の マサキの イーブイ 13:4969、コガネの ゲームコーナーの 景品 13:5DC1・5DEA・5E13・5E88・5EB1・5EDA、
    からておうの バルキー 22:5864、ウツギはかせの 助手の トゲピーの タマゴ 22:6856、タマムシの 景品の 部屋（金）27:755F・7588・75B1、
    MOD の マサキ 87:4190、MOD の カントーの 景品（第59弾）94:4053・408A・40B5・4115・4140・416B。
    変えない：コガネの ゲートの メールを 持った オニスズメ 22:6DEB（31番道路まで 運ぶ）、タンバの ツボツボ（あずかるだけ）。
 2. トゲピーの タマゴ（giveegg 22:685C）：手持ちが いっぱいなら 6匹めを よけて giveegg → タマゴを ボックスへ → 6匹めを 戻す、
    「タマゴを もらった」の あとに「タマゴは マサキの ところへ てんそうされた！」。
 3. 育て屋の タマゴ（05:71D0・05:71EE）：手持ちが いっぱいなら wEggMon を ボックスへ、ジングルの あとに 同じ 文。
 4. グレンの 化石（A5:45EA・4636・4650）・タマムシマンションの イーブイ（第135弾 B4:46DC）：手持ちも ボックスも いっぱいなら
    「てもちも ボックスも いっぱいで うけとれない！」で そのまま（あとで また もらえる）。
    イーブイは「givepoke / iffalse」で 手持ちに 入ると「もらえなかった」の 方へ 行き（ボールが 残って 何回でも）、ボックスへ 送ると
    1匹めで ボールが 消えて いた（金も 同じ）→ wScriptVar 2 だけ「もらえなかった」、もらえたら 第57弾の 3匹の 数え方（94:435E）。
 5. 第57・58弾の「もらえたか」（94:472B・94:4739：ラプラス・コイキング売り・かくとう道場・カントーの 御三家）：
    手持ちも ボックスも いっぱいの とき 何も 出なかった → 同じ 文。
 6. ウツギはかせの 3つの ボール（9C:40BD・42A7・42FF、3匹とも もらえる）：3匹分の 空きが ないときは
    ウツギはかせの「おや もう もてない みたいだね」（9D:4176）で 何も 取らない。新しい フラグは なし。"""
import os, re, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gold_p145
from gold_p135 import fo, w16, enc

HERE = os.path.dirname(os.path.abspath(__file__))
RGBDS = os.environ.get('RGBDS', '/home/claude/rgbds-src')
B94 = 0x94
PRECHECK = [(0x13, a) for a in (0x4969, 0x5DC1, 0x5DEA, 0x5E13, 0x5E88, 0x5EB1, 0x5EDA)] + [(0x22, 0x5864), (0x22, 0x6856)] \
    + [(0x27, a) for a in (0x755F, 0x7588, 0x75B1)] + [(0x87, 0x4190)] \
    + [(0x94, a) for a in (0x4053, 0x408A, 0x40B5, 0x4115, 0x4140, 0x416B)]
NOT_CHANGED = [(0x22, 0x6DEB)]
TOGEPI = (0x22, 0x685C)          # giveegg TOGEPI, 5 / getstring 689E, 1 / scall 68A2 / setevent
TOGEPI_STD = 0x2A                # receivetogepiegg（22:68A2 jumpstd $2A）
FOSSILS = [(0xA5, 0x45EA), (0xA5, 0x4636), (0xA5, 0x4650)]
EEVEE = (0xB4, 0x46DC)           # givepoke EEVEE, 25 / iffalse 46EB / closetext / disappear 3 / setevent 9CC / end
EEVEE_NO = 0x46EB
EEVEE_COUNT = (0x94, 0x435E)
RESULT = [(0x94, 0x472B), (0x94, 0x4739)]
RESULT_BYTES = 'fa65d1fe023e0028013cea65d1c9'
BALLS = [(0x9C, 0x40BD), (0x9C, 0x42A7), (0x9C, 0x42FF)]
BALL_HEAD = '311a0009 8b42 75'
BALL_GOT = 0x428B
ELM_FULL = (0x9D, 0x4176)
DAYCARE_GIVE = (0x05, 0x71D0)
DAYCARE_MSG = (0x05, 0x71EE)
END, ENDALL = 0x90, 0x92


def T(s, end=0x57): return bytes([0]) + enc(s) + bytes([end])


def expect(g, b, a, hx):
    want = bytes.fromhex(hx.replace(' ', '')); o = fo(b, a)
    assert bytes(g[o:o + len(want)]) == want, ('%02X:%04X' % (b, a), g[o:o + len(want)].hex(), hx)


def tail(g, b):
    e = (b + 1) * 0x4000
    while g[e - 1] == 0: e -= 1
    return e


class Sc:
    """スクリプトの バイト（ラベルは 2バイトの 住所）"""
    def __init__(s, base): s.base = base; s.b = bytearray(); s.lab = {}; s.fix = []
    def L(s, n): s.lab[n] = s.base + len(s.b)
    def db(s, *v): s.b += bytes(v)
    def raw(s, d): s.b += d
    def ref(s, n): s.fix.append((len(s.b), n)); s.b += b'\0\0'
    def callasm(s, bank, a): s.db(0x0E, bank); s.b += w16(a)
    def farsjump(s, bank, a): s.db(0x04, bank); s.b += w16(a)
    def iftrue(s, n): s.db(0x09); s.ref(n)
    def iffalse(s, n): s.db(0x08); s.ref(n)
    def ifequal(s, v, n): s.db(0x06, v); s.ref(n)
    def writetext(s, n): s.db(0x4C); s.ref(n)
    def done(s):
        for at, n in s.fix: s.b[at:at + 2] = w16(s.lab[n])
        return bytes(s.b)


def assemble(g, defs):
    with tempfile.TemporaryDirectory() as d:
        open(d + '/in.gbc', 'wb').write(g)
        args = [RGBDS + '/rgbasm']
        for k, v in defs.items(): args += ['-D', '%s=$%X' % (k, v)]
        subprocess.run(args + ['-o', d + '/a.o', os.path.join(HERE, 'asm', 'giftbox_gold.asm')], check=True)
        subprocess.run([RGBDS + '/rgblink', '-O', d + '/in.gbc', '-o', d + '/out.gbc', '-n', d + '/out.sym', d + '/a.o'], check=True)
        new = open(d + '/out.gbc', 'rb').read()
        sym = {l.split()[1]: int(l.split()[0].split(':')[1], 16) for l in open(d + '/out.sym') if re.match(r'[0-9a-f]+:[0-9a-f]+ ', l)}
    return new, sym


def apply(g, log):
    CODE = gold_p145.NB
    # ---- 確かめ
    for b, a in PRECHECK + NOT_CHANGED:
        o = fo(b, a); assert g[o:o + 4] == bytes([0x1C, 0x01, 0x06, 0x06]), ('%02X:%04X' % (b, a), g[o:o + 6].hex())
    expect(g, *TOGEPI, '2eaf05 449e6801 00a268 33')
    expect(g, 0x22, 0x689E, '8f9d0950'); expect(g, 0x22, 0x68A2, '0c%02x0090' % TOGEPI_STD)
    fossil_sp = []
    for b, a in FOSSILS:
        o = fo(b, a); assert g[o] == 0x2D and g[o + 2:o + 5] == bytes([30, 0, 0]) and g[o + 5] == 0x32, g[o:o + 8].hex()
        fossil_sp.append(g[o + 1])
    expect(g, *EEVEE, '2d851900 00 08eb46 49 6d03 33cc09 90'); expect(g, EEVEE[0], EEVEE_NO, '4990')
    expect(g, *EEVEE_COUNT, '31000a09 6843 33000a90 31010a09 7243 33010a90 6d03 33cc0990')
    for b, a in RESULT: expect(g, b, a, RESULT_BYTES)
    for b, a in BALLS: expect(g, b, a, BALL_HEAD)
    expect(g, *ELM_FULL, '00'); assert g[fo(*ELM_FULL) - 1] == 0x90
    expect(g, *DAYCARE_GIVE, 'fae8d9fe06302ccdca72 21d4db')
    expect(g, *DAYCARE_MSG, '0e78cd3c03218b721803')

    # ---- コード（第145弾の バンクの あき）：文 → asm → スクリプト
    s = tail(g, CODE) + 16; base = 0x4000 + s % 0x4000
    t_sent = T('タマゴは　マサキの　ところへ<LINE>てんそうされた！', 0x58)
    t_full = T('てもちも　ボックスも<LINE>いっぱいで　うけとれない！')
    a_sent = base; g[s:s + len(t_sent)] = t_sent
    code_base = base + len(t_sent)
    s94 = tail(g, B94) + 2; b94 = 0x4000 + s94 % 0x4000
    t94 = T('てもちも　ボックスも<LINE>いっぱいで　うけとれない！', 0x58)
    g[s94:s94 + len(t94)] = t94
    new, sym = assemble(bytes(g), {'GB_BANK': CODE, 'GB_BASE': code_base, 'GB47_BANK': B94, 'GB47_BASE': b94 + len(t94),
                                   'GB_EggSentText': a_sent, 'GB47_FullText': b94})
    g[:] = new
    a = Sc(sym['GB_End'])
    a.L('fc'); a.callasm(CODE, sym['GB_Full']); a.db(END)
    tb, ta = TOGEPI
    a.L('egg'); a.callasm(CODE, sym['GB_EggPrep']); a.db(0x2E, 0xAF, 0x05); a.callasm(CODE, sym['GB_EggPost'])
    a.iftrue('egg_b'); a.farsjump(tb, ta + 3)
    a.L('egg_b'); a.db(0x44); a.ref('tama'); a.db(0x01)                  # getstring STRING_BUFFER_4, タマゴ
    a.db(0x0D, TOGEPI_STD, 0x00)                                         # callstd receivetogepiegg
    a.callasm(CODE, sym['GB_PrintEggSent']); a.farsjump(tb, ta + 10)
    a.L('tama'); a.raw(bytes.fromhex('8f9d0950'))
    for k, sp in enumerate(fossil_sp):
        a.L('fo%d' % k); a.db(0x2D, sp, 30, 0, 0); a.ifequal(2, 'fof'); a.db(END)
    a.L('fof'); a.writetext('full'); a.db(0x53, 0x49, ENDALL)
    eb, ea = EEVEE
    a.L('eev'); a.db(0x2D, 0x85, 25, 0, 0); a.ifequal(2, 'eevf'); a.db(0x49); a.farsjump(*EEVEE_COUNT)
    a.L('eevf'); a.writetext('full'); a.db(0x53); a.farsjump(eb, EEVEE_NO)
    for k, (bb, ba) in enumerate(BALLS):
        a.L('ball%d' % k); a.db(0x31, 0x1A, 0x00); a.iftrue('ballg')
        a.callasm(CODE, sym['GB_Room3']); a.iffalse('ballf'); a.farsjump(bb, ba + 6)
    a.L('ballg'); a.farsjump(BALLS[0][0], BALL_GOT)
    a.L('ballf'); a.db(0x47, 0x4B, ELM_FULL[0]); a.raw(w16(ELM_FULL[1])); a.db(0x53, 0x49, END)
    a.L('full'); a.raw(t_full)
    blob = a.done(); o = fo(CODE, a.base)
    assert a.base + len(blob) <= 0x8000 and not any(g[o:o + len(blob)])
    g[o:o + len(blob)] = blob
    L = a.lab

    # ---- 呼ぶ 所
    stubs = {}
    for b in sorted({b for b, _ in PRECHECK}):
        st = bytes([0x04, CODE]) + w16(L['fc'])
        if b == TOGEPI[0]: st += bytes([0x04, CODE]) + w16(L['egg'])
        f = tail(g, b) + 1
        if f + len(st) + 1 <= (b + 1) * 0x4000: f += 1
        assert f + len(st) <= (b + 1) * 0x4000, ('あきが ない', hex(b))
        g[f:f + len(st)] = st; stubs[b] = 0x4000 + f % 0x4000
    for b, ad in PRECHECK:
        o = fo(b, ad); g[o:o + 4] = bytes([0x00]) + w16(stubs[b]) + bytes([0x09])     # scall 入口 / iftrue .NoRoom
    o = fo(*TOGEPI); g[o:o + 3] = bytes([0x03]) + w16(stubs[TOGEPI[0]] + 4)           # sjump 入口2
    for k, (b, ad) in enumerate(FOSSILS):
        o = fo(b, ad); g[o:o + 5] = bytes([0x01, CODE]) + w16(L['fo%d' % k]) + bytes([0x85])
    o = fo(*EEVEE); g[o:o + 8] = bytes([0x04, CODE]) + w16(L['eev']) + bytes([0x85] * 4)
    for b, ad in RESULT:
        o = fo(b, ad); g[o:o + 3] = bytes([0xC3]) + w16(sym['GB47_Given'])
    for k, (b, ad) in enumerate(BALLS):
        o = fo(b, ad); g[o:o + 4] = bytes([0x04, CODE]) + w16(L['ball%d' % k])
    o = fo(*DAYCARE_GIVE)
    g[o:o + 10] = bytes([0x3E, CODE, 0x21]) + w16(sym['GB_DayCareGive']) + bytes([0xCF, 0x38, 0x2B, 0x00, 0x00])
    o = fo(*DAYCARE_MSG)
    g[o:o + 8] = bytes([0x3E, CODE, 0x21]) + w16(sym['GB_DayCareMsg']) + bytes([0xCF, 0x00, 0x00])
    log.append('第149弾 もらう ポケモン・タマゴを ボックスへ：手持ちの 数の 所 %d、トゲピー・育て屋の タマゴ、化石 3、イーブイ、'
               'もらえたか 2、ウツギはかせの ボール 3（コード %02X:%04X〜%04X、%02X:%04X、入口 %s）'
               % (len(PRECHECK), CODE, base, a.base + len(blob), B94, b94,
                  '・'.join('%02X:%04X' % (b, v) for b, v in sorted(stubs.items()))))
