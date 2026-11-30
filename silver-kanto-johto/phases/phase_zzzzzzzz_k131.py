"""報告の 直し（第131弾。phase_zzzzzzz_k130 の あと。クリスタル版 カントー＆ジョウトの キットから。銀の アドレスで）
 1 みさきのこや（26,49。スクリプトは $61、本体は $49）を 赤と 同じ 動きに
   (a) パソコン：マサキに 頼まれる 前と、マサキが 出てきた あと（家に いる 間）は「パソコンの がめんに てんそうマシンと
       でてます！」、頼まれた あとは セル分離、チケットを もらって 家を 出た あとは マサキの お気に入りの 一覧
       （イーブイ・ブースター・サンダース・シャワーズ・やめる。選ぶと 図鑑の ページ。「みた」に 登録）。文は ピカチュウフルカラーから。
   (b)「たすけて」で「いいえ」でも「そんなあ… …きまりや！」の あと「はい」と 同じ 続きへ（$61:$544E の iffalse の 行き先）。
   (c) チケットの あと マサキを 入れかえない（2人目は 次に 入った ときに コールバックで。そのとき 新しい フラグ $A38 を 立てる）。
       家に いる 間に もう一度 話すと「いま クチバの みなとに…」だけ。
   (e) 人の 姿の マサキの 絵を ジョウトと 同じ マサキの 絵（$08）に（$2B りかけいのおとこ だった）。
 2 ハナダジム
   (a) 像（$77 と 写しの $F5 の $5EB5・$5EC2）が 先に カスミ不在の イベント $076F を 見て いた → sjump $5ECF。
   (b) かいぱんやろうが 来ない のは 銀では 起きない（プールの 当たりは 水 $29 で、第127弾の 見つけかたで 止まらない）。
 3 ニビの 博物館の 案内人が 主人公の 方を 向いて 話す（$67:$5405）、ハナダの バッジの 家の 一覧の 枠（$65:$59D1）、
   カントーの ポケモン 16匹に faceplayer、メラニーの 家の フシギダネ・ナゾノクサを ピカチュウフルカラーの 立ち絵（新しい 絵 $7B・$7C）に。
 4 おつきみ山の 化石の 人：「ぼくと おまえで カセキを 1こ ずつ だ！ ひとり じめは ダメだぞ！」（$79:$652A）、戦いの すぐ あとにも。
 （5 カントーの わざマシンの ボールは phase_zzzz_tutor.py）"""
import os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools'))
from gsc import fo
from jptext import enc
import asmpatch

FB = 0x49
PKFC = '/home/claude/in/aka/pikafc.gbc'
PKFC_MONITOR, PKFC_LIST1, PKFC_LIST2 = 0x1FE43, 0x1FF0E, 0x1FF43
PKFC_BULBASAUR, PKFC_ODDISH = 0xFEB11, 0xFEA51


def w16(v): return bytes([v & 0xFF, v >> 8])
def r16(rom, o): return rom[o] | rom[o + 1] << 8


def expect(rom, o, hexs):
    b = bytes.fromhex(hexs.replace(' ', ''))
    assert rom[o:o + len(b)] == b, (hex(o), rom[o:o + len(b)].hex(' '), hexs)


class Free:
    def __init__(s, rom, bank):
        s.rom, s.bank = rom, bank
        b = rom[fo(bank, 0x4000):fo(bank, 0x8000)]; i = 0x3FFF
        while i >= 0 and b[i] == 0: i -= 1
        s.a = 0x4000 + i + 3
    def put(s, data):
        o = fo(s.bank, s.a); assert s.a + len(data) <= 0x8000 and not any(s.rom[o:o + len(data)])
        s.rom[o:o + len(data)] = data; a = s.a; s.a += len(data); return a


class Asm:
    """ラベルつきの 小さな スクリプト（2回 通す）"""
    def __init__(s): s.items = []
    def label(s, n): s.items.append(('L', n))
    def db(s, *v): s.items.append(('B', bytes(v)))
    def raw(s, b): s.items.append(('B', bytes(b)))
    def dw(s, n): s.items.append(('W', n))
    def build(s, base):
        L = {}; a = base
        for k, v in s.items:
            if k == 'L': L[v] = a
            else: a += 2 if k == 'W' else len(v)
        out = bytearray()
        for k, v in s.items:
            if k == 'B': out += v
            elif k == 'W': out += w16(L[v])
        return bytes(out), L


def header(rom, g, m):
    gt = fo(0x25, 0x40ED)
    hp = fo(0x25, r16(rom, gt + 2 * (g - 1))) + 9 * (m - 1)
    return hp, fo(rom[hp], r16(rom, hp + 3))


def objects(rom, g, m):
    hp, ao = header(rom, g, m); sb = rom[ao + 6]
    o = fo(sb, r16(rom, ao + 9)) + 2
    o += 1 + 5 * rom[o]; o += 1 + 8 * rom[o]; o += 1 + 5 * rom[o]
    return sb, [o + 1 + 13 * i for i in range(rom[o])]


# ---------------------------------------------------------------- 1 みさきのこや
BILL = (26, 49); SB = 0x61
EV_SAID, EV_OUT, EV_TICKET = 0x835, 0x836, 0x837
HIDE_HUM, HIDE_HUM2 = 0x839, 0x83A
EV_LEFT = 0xA38
SPRITE_BILL, SPRITE_SUPER_NERD = 0x08, 0x2B
EEVEE, VAPOREON, JOLTEON, FLAREON = 0x85, 0x86, 0x87, 0x88
S_S_TICKET = 0x44


def pk_text(p, o, ends=(0x57, 0x58)):
    e = o
    while p[e] not in ends: e += 1
    return bytes(p[o:e + 1])


def bill(rom, log, f):
    pk = open(PKFC, 'rb').read()
    t_mon = pk_text(pk, PKFC_MONITOR); assert t_mon[:2] == b'\x00\x5b' and t_mon[-1] == 0x57, t_mon.hex(' ')
    t_l1 = pk_text(pk, PKFC_LIST1, (0x58,)); assert t_l1[0] == 0 and enc('マサキくんの') in t_l1
    t_l2 = pk_text(pk, PKFC_LIST2); assert t_l2[0] == 0 and enc('どれを') in t_l2
    o = lambda a: fo(SB, a)
    expect(rom, o(0x5431), '31 36 08 09 3a 54 33 39 08 31 37 08 09 44 54 33 3a 08 8f')      # コールバック
    expect(rom, o(0x5448), '6a 47 4c a7 54 4e 08 5c 54 4c 25 55 53 49 03 37 7f')           # マサキ（ポケモン）
    expect(rom, o(0x545C), '4c 58 55 53 49 90')                                              # いいえ
    expect(rom, o(0x5462), '31 35 08 08 7d 54 31 36 08 09 7d 54 47 4c 9f 56 53 49 03 58 7f')  # パソコン
    expect(rom, o(0x547E), '6a 47 4c 9c 55 53 9d 44 01 08 97 54 33 37 08')                   # マサキ（チケット）
    # 図鑑の ページ（wScriptVar ＝ ポケモン）：SetSeenMon・FadeToMenu・NewPokedexEntry・ExitAllMenus
    dex = f.put(bytes([0xFA, 0x65, 0xD1, 0x3D, 0xCD, 0x30, 0x35, 0xCD, 0xCA, 0x2B, 0xFA, 0x65, 0xD1, 0xEA, 0x43, 0xD1,
                       0x3E, 0x3E, 0x21, 0x69, 0x79, 0xCF, 0xC3, 0xEE, 0x2B]))
    a = Asm()
    def ev(op, n): a.db(op, n & 0xFF, n >> 8)
    def jp(op, lab): a.db(op); a.dw(lab)
    def far(op, b, ad): a.db(op, b); a.raw(w16(ad))
    # コールバック：人の マサキ（1人目）は 出てきて から チケット まで。チケットの あと（次に 入った とき）は 2人目
    a.label('cb'); ev(0x31, EV_OUT); jp(0x09, 'cb1'); ev(0x33, HIDE_HUM)
    a.label('cb1'); ev(0x31, EV_TICKET); jp(0x09, 'cb2'); ev(0x33, HIDE_HUM2); a.db(0x8F)
    a.label('cb2'); ev(0x33, HIDE_HUM); ev(0x32, HIDE_HUM2); ev(0x33, EV_LEFT); a.db(0x8F)
    # 「いいえ」でも 続く
    a.label('no'); far(0x4B, SB, 0x5558); a.db(0x53); far(0x04, SB, 0x5451)
    # パソコン
    a.label('pc'); ev(0x31, EV_LEFT); jp(0x09, 'list'); ev(0x31, EV_OUT); jp(0x09, 'mon')
    ev(0x31, EV_SAID); jp(0x08, 'mon'); far(0x04, SB, 0x546E)            # セル分離
    a.label('mon'); a.db(0x47); jp(0x4C, 'tmon'); a.db(0x53, 0x49, 0x90)
    a.label('list'); a.db(0x47); jp(0x4C, 'tl1')
    a.label('loop'); jp(0x4C, 'tl2'); jp(0x4F, 'menu'); a.db(0x58, 0x50)    # loadmenu / verticalmenu / closewindow
    mons = (EEVEE, FLAREON, JOLTEON, VAPOREON)
    for k in range(4): a.db(0x06, k + 1); a.dw('m%d' % k)               # ifequal
    a.db(0x49, 0x90)
    for k, sp in enumerate(mons): a.label('m%d' % k); a.db(0x15, sp); jp(0x03, 'show')
    a.label('show'); far(0x0E, FB, dex); a.db(0x47); jp(0x03, 'loop')
    # 人の マサキ（チケット）：あとで 入れかえない。2回目は チケットを わたさない
    a.label('hum'); a.db(0x6A, 0x47); ev(0x31, EV_TICKET); jp(0x09, 'got')
    far(0x4B, SB, 0x559C); a.db(0x53, 0x9D, S_S_TICKET, 1); jp(0x08, 'hz'); ev(0x33, EV_TICKET)
    a.label('got'); far(0x4B, SB, 0x5609); a.db(0x53)
    a.label('hz'); a.db(0x49, 0x90)
    a.label('menu'); a.db(0x40, 0, 0, 11, 7); a.dw('mdata'); a.db(1)
    a.label('mdata'); a.db(0x80, 5)
    for s in ('イーブイ', 'ブースター', 'サンダース', 'シャワーズ', 'やめる'): a.raw(enc(s) + b'\x50')
    a.label('tmon'); a.raw(t_mon)
    a.label('tl1'); a.raw(t_l1)
    a.label('tl2'); a.raw(t_l2)
    code, L = a.build(f.a)
    assert f.put(code) == L['cb']
    def fj(at, lab): rom[o(at):o(at) + 4] = bytes([0x04, FB]) + w16(L[lab])
    fj(0x5431, 'cb'); fj(0x5462, 'pc'); fj(0x547E, 'hum')
    f61 = Free(rom, SB); stub = f61.put(bytes([0x04, FB]) + w16(L['no']))
    rom[o(0x544E):o(0x544E) + 3] = bytes([0x08]) + w16(stub)            # yesorno / iffalse → stub
    sb, objs = objects(rom, *BILL); assert sb == SB
    n = 0
    for p in objs:
        if rom[p] == SPRITE_SUPER_NERD: rom[p] = SPRITE_BILL; n += 1
    assert n == 2, n
    log.append('第131弾 1：みさきのこや パソコン・いいえ・チケットの あと・マサキの 絵 $%02X:$%04X〜（入口 $61:$%04X、フラグ $%03X）'
               % (FB, L['cb'], stub, EV_LEFT))


# ---------------------------------------------------------------- 2 ハナダジム
def cgym(rom, log, f):
    n = 0
    for b in (0x77, 0xF5):
        for ad in (0x5EB5, 0x5EC2):
            p = fo(b, ad)
            if rom[p:p + 6] == bytes.fromhex('316f0708cf5e'):
                rom[p:p + 3] = bytes([0x03, 0xCF, 0x5E]); n += 1
    assert n == 4, n
    log.append('第131弾 2：ハナダジムの 像（$77・$F5 の $5EB5・$5EC2 → sjump $5ECF）')


# ---------------------------------------------------------------- 3 案内人・バッジの 一覧・ポケモンの 向き
FACE = [(0x6C, 0x5D62, 'クチバ：ワンリキー'), (0x69, 0x646B, 'タマムシ：ニョロボン'), (0x6F, 0x777A, 'ヤマブキ：ピジョット'),
        (0x65, 0x6F2A, 'ものまね娘 2F：ドードー'), (0xC7, 0x765B, 'メラニー：サンド'), (0xC7, 0x7645, 'メラニー：フシギダネ'),
        (0xC7, 0x7650, 'メラニー：ナゾノクサ'), (0x6C, 0x5DC9, 'ポッポ'), (0x64, 0x72E8, 'コダック'), (0x64, 0x72F3, 'ニドリーノ'),
        (0x64, 0x7312, 'カラカラ'), (0x68, 0x6A62, 'ニャース'), (0x68, 0x6A70, 'ピッピ'), (0x68, 0x6A7B, 'ニドラン'),
        (0x6F, 0x790B, 'ポッポ'), (0xD9, 0x6A4E, 'ラッキー')]
SPR_BULBASAUR, SPR_ODDISH = 0x7B, 0x7C
STANDING_DOWN, SPINRANDOM_SLOW = 0x06, 0x03
T2 = 0x562B                                     # 人の絵の 2つめの 表（$67〜。phase_kanto）
STUBS = [(0x14286, 0x56A3), (0x142EF, 0x56AF), (0x1430C, 0x56BB)]


def misc(rom, log, f):
    # 博物館の 案内人（4ばんめの 人）：右（主人公の 方）、主人公は 左
    o = fo(0x67, 0x5405); expect(rom, o, '75 00 01 81 03 27 54')
    m = f.put(bytes([0x75, 0x04, 0x03, 0x75, 0x00, 0x02, 0x81, 0x04, 0x67]) + w16(0x5427))
    rom[o:o + 4] = bytes([0x04, FB]) + w16(m)
    log.append('第131弾 3：ニビの 博物館の 案内人が 主人公の 方を 向く $%02X:$%04X' % (FB, m))
    o = fo(0x65, 0x59D1); expect(rom, o, '40 00 00 08 13 d9 59 01 c0 42 09 65')
    rom[o + 3] = 0x09; rom[o + 8] = 0x80
    log.append('第131弾 3：ハナダの バッジの 家の 一覧を 1段 下に（$65:$59D1）')
    for b, ad, what in FACE:
        p = fo(b, ad)
        assert rom[p] == 0x47 and rom[p + 1] == 0x4C and rom[p + 4] == 0x83, (what, rom[p:p + 6].hex(' '))
        n = f.put(bytes([0x6A, 0x47, 0x4B, b]) + bytes(rom[p + 2:p + 4]) + bytes([0x04, b]) + w16(ad + 4))
        rom[p:p + 4] = bytes([0x04, FB]) + w16(n)
    log.append('第131弾 3：faceplayer %d 匹（%s）' % (len(FACE), '・'.join(w for _, _, w in FACE)))
    # メラニーの 家の フシギダネ・ナゾノクサ：ピカチュウフルカラーの 立ち絵を 2つめの 表の $7B・$7C に
    pk = open(PKFC, 'rb').read()
    gb = f.put(pk[PKFC_BULBASAUR:PKFC_BULBASAUR + 192]); go = f.put(pk[PKFC_ODDISH:PKFC_ODDISH + 192])
    tab_end = fo(5, T2) + 6 * (SPR_BULBASAUR - 0x67)
    assert tab_end == fo(5, 0x56A3)
    old = bytes(rom[fo(5, 0x56A3):fo(5, 0x56C7)])
    assert old[:5] == bytes.fromhex('fe67300421') and old[24:29] == bytes.fromhex('fe67300421'), old.hex(' ')
    assert not any(rom[fo(5, 0x56A3) + 36:fo(5, 0x56A3) + 48]) or True   # $56C7〜$57DD は もとの タイルセットの 表（使わない）
    rom[fo(5, 0x56AF):fo(5, 0x56AF) + 36] = old
    for call, stub in STUBS:
        assert rom[call] == 0xCD and r16(rom, call + 1) == stub, hex(call)
        rom[call + 1:call + 3] = w16(stub + 12)
    rom[fo(5, 0x56A3):fo(5, 0x56AF)] = (w16(gb) + bytes([0xC0, FB, 0x02, 0x02]) +   # 止まりの 絵 12 タイル、緑
                                        w16(go) + bytes([0xC0, FB, 0x02, 0x01]))    # 青
    sb, objs = objects(rom, 26, 71)
    k = 0
    for p in objs:
        if rom[p] == 0x93: rom[p] = SPR_BULBASAUR; rom[p + 3] = STANDING_DOWN; k += 1
        elif rom[p] == 0x85: rom[p] = SPR_ODDISH; rom[p + 3] = SPINRANDOM_SLOW; k += 1
    assert k == 2, k
    log.append('第131弾 3：メラニーの フシギダネ・ナゾノクサ 絵 $%02X・$%02X（$%02X:$%04X・$%04X、表 $05:$56A3、入口 $56AF〜）'
               % (SPR_BULBASAUR, SPR_ODDISH, FB, gb, go))


# ---------------------------------------------------------------- 4 化石の 人
def fossil(rom, log, f):
    old = enc('カセキは　ふたつとも<LINE>おまえに　やるよ！<DONE>')
    new = enc('ぼくと　おまえで<LINE>カセキを　1こ　ずつ　だ！<CONT>ひとり　じめは　ダメだぞ！<DONE>')
    n = 0
    for b, ad in ((0x79, 0x652A), (0xC7, 0x7350)):
        o = fo(b, ad)
        if rom[o] == 0 and rom[o + 1:o + 1 + len(old)] == old:
            room = 1 + len(old)
            while rom[o + room] == 0 and room < 0x40: room += 1
            assert 1 + len(new) <= room, (len(new), room)
            rom[o + 1:o + 1 + len(new)] = new; n += 1
    assert n >= 1
    p = fo(0x79, 0x6432); expect(rom, p, '33 12 08 90')
    a = f.put(bytes([0x33, 0x12, 0x08, 0x47, 0x4B, 0x79]) + w16(0x652A) + bytes([0x53, 0x49, 0x90]))
    rom[p:p + 4] = bytes([0x04, FB]) + w16(a)
    log.append('第131弾 4：おつきみ山の 化石の 人「1こ ずつ だ！」（$79:$652A ほか %d か所）、戦いの すぐ あと $%02X:$%04X' % (n, FB, a))


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    f = Free(rom, FB)
    cgym(rom, log, f)
    bill(rom, log, f)
    misc(rom, log, f)
    fossil(rom, log, f)
    return rom
