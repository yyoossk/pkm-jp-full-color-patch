"""報告の 直し（第142・143弾。phase_zzzzzzzzzzzzzzz_k141 の あと。クリスタル版の キットから、銀で 起きる ものだけ）
 ※ 22番道路の ゲートの 北の 確かめ（見張りと 同じ 2行目）・人の 番号（表の n番め＋2）は phase_zzzzzzzzzzzzz_k139 の 中、
   アンズの まねの 子の 番号は phase_zzzzzzzzzzzzzz_k140 の 中、景品の わざの 覚えられる ポケモンは phase_zzzz_tutor の 表で 直した。
 1 シルフカンパニー：
   ・階段・エレベーターの マス（タイルセット 34 の ブロック 24・7C・7D、36 の 1D・1E。シルフ 1〜11階 だけ）の 当たり $78 → $7A。
   ・9階（26,31）の 仮眠室：回復の 曲 → 画面が 白く なって もどる → 曲を もどす → 文（$A1）。
   ・7階（26,29）の シゲル：戦いの あと 歩いて 去ってから 消える（(3,2) は 赤と 同じ 道、(3,3) は 下2・右2）。
     連れ歩きが 道の 上なら ボールに（第139弾の 処理）。
   ・5階（26,27）の ポケモンレポート：Lv37 で 進化する ことに 合う 文に（$7A は いっぱい：もとの 文の 頭を farsjump に）。
   ・6階の 研究員（クラス 20 の 11番）の 名前 タケシ → タクヤ（$7E・$E2 の 2か所）。
 2 かくとう道場の 師範の 負けた あとの 文の 最後 →「ふたつとも もって いって くれい！」（$65）。
 3 タマムシの 池の 向こうの おじいさん：わざマシン41（かみなりパンチ）を わたさず、その場で タマゴうみを 教える（もらった 印 $9C4 を 立てる）。
 4 サファリゾーン（26,86・88・90・92）の 夜：ヘッダーの 色を「時間で 変わる」に、第97弾の 朝・夜の 色の 処理（$6A）で この 4つを
   道路と して あつかい、タイルセット 49 の 朝・夜の 色を 足す。
 5 図鑑の 進化の ページ：ジョウトに 着く（$D773 bit4）まで、進化先が 152 以上の 進化を 飛ばす（DI_ReadEvo を 呼ぶ 2か所、$43）。
 6 トレーナーカードの カントーの ページ：バッジの アニメが ジョウトの 並び（5 が 2番目・6 が 1番目）なので、入れかえる 時に
   ビット 4・5 も 入れかえる（第134弾の $49 の 入れかえ）。
 7 ジョウトに 着くまで、進化先が 152 以上の 進化を しない（EvolveAfterBattle の .proceed $10:$646E → $A1、止める ときは
   .dont_evolve_3 $10:$6564）。
 8 ゲームコーナーの 景品（$9A:$73F0）：赤と 同じ りゅうのいかり 3300・わざマシン15 はかいこうせん 5500・みがわり 7700
   （りゅうのいかり・みがわりは その場で 教えて、覚えた ときだけ コインを へらす）。
 10 連れ歩き・手持ちの アイコン：ポリゴン・ラプラスの 正面（と 手持ち・そらをとぶの アイコン）を キットの 正面の 絵に、
   ポリゴンの 後ろ・横の 色1・2 を 入れかえ、イシツブテ・ゴローン・ゴローニャの 横の 白目（岩の 色）を 白に
   （横の 白目を 頭の 前半分 だけに する 直しは phase_zzzzzzzzzzz_k137 の 中）。
 9 なみのりの 絵：サトシの 赤で 描かれて いた。人の 色を 決める 所（$01:$59A7 の 6バイトの nop）で、サトシの 物（$D1F0）で
   なみのり（$D682 ＝ 4）の ときだけ 青（OBJ パレット 1）。"""
import os, sys, importlib, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools')); sys.path.insert(0, os.path.join(H, 'phases'))
from gsc import fo
TU = importlib.import_module('phase_zzzz_tutor')
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')
K9 = importlib.import_module('phase_zzzzzzzzzzzzz_k139')
PAL = importlib.import_module('phase_palettes')
Asm = K9.Asm


def r16(rom, o): return rom[o] | rom[o + 1] << 8
def w16(v): return bytes([v & 0xFF, v >> 8])
def find1(rom, bank, pat):
    s = bytes(rom[bank * 0x4000:(bank + 1) * 0x4000]); i = s.find(pat)
    assert i >= 0 and s.find(pat, i + 1) < 0, (hex(bank), pat.hex())
    return 0x4000 + i
def R(s, end=0x57):
    from jptext import enc
    out = bytearray([0])
    for p in re.split(r'(<P>|<L>|<PARA>|<CONT>|<……>)', s):
        if p: out += {'<P>': b'\x52', '<L>': b'\x4f', '<PARA>': b'\x51', '<CONT>': b'\x55', '<……>': b'\x56'}.get(p) or enc(p)
    return bytes(out + bytes([end]))
def hdr_off(rom, G, M):
    gt = fo(0x25, 0x40ED); return fo(0x25, r16(rom, gt + 2 * (G - 1))) + 9 * (M - 1)


CODE = K5.CODE
SP_HEAL, SP_FADE_OUT_WHITE, SP_FADE_IN_WHITE, SP_RESTART_MUSIC, SP_COINS = 0x1B, 46, 48, 60, 0x4E
MUS_HEAL = 0x0D
W_Y, W_X, W_MAPG, W_MAPN, W_ENV, W_TILESET = 0xD9C8, 0xD9C9, 0xD9C6, 0xD9C7, 0xD075, 0xD074
ARRIVED, ARRIVED_MASK = 0xD773, 0x10
U, D, L, Rt = 0x0D, 0x0C, 0x0E, 0x0F


# ---------------------------------------------------------------- 1 シルフカンパニー
F9, F7, F5 = (26, 31), (26, 29), (26, 27)
SB_SILPH, SB_MUSIC = 0x7A, 0x7B
RIVAL, RIVAL_FLAG = 0x0A, 0x0C8B


def coll_off(rom, ts):
    te = fo(0xE1, 0x4000) + 15 * ts; return fo(rom[te + 6], r16(rom, te + 7))


def silph(rom, log, ctx):
    n = 0
    for ts, blocks, q in ((34, (0x24, 0x7C, 0x7D), 0), (36, (0x1D, 0x1E), 1)):
        co = coll_off(rom, ts)
        for b in blocks:
            assert rom[co + 4 * b + q] == 0x78, (ts, hex(b), hex(rom[co + 4 * b + q])); rom[co + 4 * b + q] = 0x7A; n += 1
    for G, M in [(25, 10)] + [(26, m) for m in range(24, 34)]:      # どの 階も 上の 行の ワープは 階段に
        h, ao = TU.header(rom, G, M); ev = TU.read_events(rom, rom[ao + 6], r16(rom, ao + 9))
        co = coll_off(rom, h[1]); bo = fo(rom[ao + 3], r16(rom, ao + 4)); w = rom[ao + 2]
        for wp in ev['warps']:
            y, x = wp[0], wp[1]
            if y: continue
            blk = rom[bo + (y // 2) * w + x // 2]
            assert rom[co + 4 * blk + (y % 2) * 2 + x % 2] == 0x7A, ((G, M), x, y, hex(blk))
    cb = K5.Bank(rom, CODE)
    # 9階の 仮眠室
    h, ao = TU.header(rom, *F9); assert rom[ao + 6] == SB_SILPH
    ev = TU.read_events(rom, SB_SILPH, r16(rom, ao + 9))
    ns = [o for o in ev['objects'] if o[0] == 0x37]; assert len(ns) == 1
    o = fo(SB_SILPH, r16(ns[0], 9))
    assert rom[o:o + 3] == bytes([0x6A, 0x47, 0x4C]) and rom[o + 5:o + 10] == bytes([0x53, 0x49, 0x0F, SP_HEAL, 0]) \
        and rom[o + 10:o + 12] == bytes([0x47, 0x4C]) and rom[o + 14:o + 17] == bytes([0x53, 0x49, 0x90]), rom[o:o + 17].hex()
    t2 = r16(rom, o + 12)
    nurse = cb.put(bytes([0x0F, SP_HEAL, 0, 0x7E, MUS_HEAL, 0, 0x0F, SP_FADE_OUT_WHITE, 0, 0x8A, 16, 0x0F, SP_FADE_IN_WHITE, 0,
                          0x8A, 90, 0x0F, SP_RESTART_MUSIC, 0, 0x47, 0x4B, SB_SILPH]) + w16(t2) + bytes([0x53, 0x49, 0x90]))
    rom[o + 7:o + 11] = bytes([0x04, CODE]) + w16(nurse)
    # 7階の シゲル
    tail = bytes([0x6D, RIVAL, 0x33]) + w16(RIVAL_FLAG) + bytes([0x81, 0x90])
    i = find1(rom, SB_MUSIC, bytes([0x53, 0x49]) + tail); after = fo(SB_MUSIC, i + 2)
    hk = ctx['k138_heal']; FB = hk['bank']; chk = ctx['k139_chk']
    def stub(tiles):
        l = cb.put(b''.join(bytes([x + 4, y + 4]) for x, y in tiles) + b'\xff')
        return cb.put(bytes([0x21]) + w16(l) + bytes([0xC3]) + w16(chk))
    WALK, RIGHT2 = [L, U, U, Rt, Rt, Rt, D], [D, D, Rt, Rt]
    sW = stub(K9.path(3, 3, ['LUURRRD'[k] if False else 'LUURRRD'[k] for k in range(7)]))
    sR = stub(K9.path(3, 4, 'DDRR'))
    a = Asm(); nn = [0]
    def ball(go):
        nn[0] += 1; lp = 'lp%d' % nn[0]
        a.db(0x0E, FB, w16(hk['on'])); a.label(lp)
        a.db(0x8A, 1, 0x0E, FB, w16(hk['upd']), 0x09, lp, 0x0E, FB, w16(hk['off']), 0x03, go)
    a.label('rival'); a.db(0x19, w16(W_Y), 0x06, 3, 'r3')
    a.db(0x0E, CODE, w16(sW), 0x08, 'w2'); ball('w2')
    a.label('w2'); a.db(0x68, RIVAL, 'mw', 0x03, 'gone')
    a.label('r3'); a.db(0x0E, CODE, w16(sR), 0x08, 'r4'); ball('r4')
    a.label('r4'); a.db(0x68, RIVAL, 'mr')
    a.label('gone'); a.db(tail)
    a.label('mw'); a.db(*WALK, 0x47)
    a.label('mr'); a.db(*RIGHT2, 0x47)
    Lb = a.place(cb)
    rom[after:after + 4] = bytes([0x04, CODE]) + w16(Lb['rival'])
    # 5階の レポート
    h, ao = TU.header(rom, *F5); assert rom[ao + 6] == SB_SILPH
    ev = TU.read_events(rom, SB_SILPH, r16(rom, ao + 9)); eo = fo(SB_SILPH, r16(rom, ao + 9))
    old = bytes.fromhex('0056 7f54 7fa7 43e3 9330 e751 ba b3 b6 de 7f 88 e3 1b a6 dd 7f c4 b5 bd c4 4f bc de b6 bd d9 7f 54 26 55'.replace(' ', ''))
    hit = []
    for ob in ev['objects']:
        p = fo(SB_SILPH, r16(ob, 9))
        if rom[p] != 0x51: continue
        t = r16(rom, p + 1)
        if rom[fo(SB_SILPH, t):fo(SB_SILPH, t) + len(old)] == old: hit.append((ob, t))
    assert len(hit) == 1, len(hit)
    ob, t = hit[0]
    assert rom.count(bytes([0x51]) + w16(t), SB_SILPH * 0x4000, (SB_SILPH + 1) * 0x4000) == 1
    nt = cb.put(R('<……>　ポケモン　レポートだ！<PARA>こうかん　ケーブルを　とおすと<L>しんかする　といわれた<CONT>ポケモン　4しゅるいが'
                  '<CONT>レベル37で　しんか　する<CONT>ことが　わかった！'))
    sc = cb.put(bytes([0x47, 0x4C]) + w16(nt) + bytes([0x53, 0x49, 0x90]))
    rom[fo(SB_SILPH, t):fo(SB_SILPH, t) + 4] = bytes([0x04, CODE]) + w16(sc)
    k = rom.find(ob, eo, eo + 0x200); assert k > 0
    rom[k + 9:k + 11] = w16(t)
    # 6階の 研究員
    import jptext
    pat = jptext.enc('タケシ') + bytes.fromhex('50001964196d19521951196dff')
    hits = [m.start() for m in re.finditer(re.escape(pat), bytes(rom))]
    assert len(hits) == 2, [hex(x) for x in hits]
    for x in hits: rom[x:x + 3] = jptext.enc('タクヤ')
    log.append('第142弾 1：シルフ 階段（%d）・9階の 仮眠室（$%02X:%04X）・7階の シゲル（$%02X:%04X）・5階の レポート・6階の 研究員'
               % (n, CODE, nurse, CODE, Lb['rival']))


# ---------------------------------------------------------------- 2・3 道場・おじいさん
DOJO = (0x65, 0x6BC4)
OLDMAN = (0xFC, None)                 # KT_Npc_0 の .orig（faceplayer / opentext / checkevent 9C4 / farsjump 69:644D）
SOFTBOILED, FL_TM41 = 0x87, 0x09C4


def misc(rom, log, ctx):
    import jptext
    o = fo(*DOJO)
    old = jptext.enc('どうか！') + b'\x4f' + jptext.enc('すきな　ほうを　えらんで　くれい！') + b'\x57'
    i = rom.find(old, o - 0x40, o + 0x40); assert i > 0, 'dojo'
    new = jptext.enc('ふたつとも') + b'\x4f' + jptext.enc('もって　いって　くれい！') + b'\x57'
    assert len(new) <= len(old); rom[i:i + len(old)] = new + b'\x50' * (len(old) - len(new))
    # おじいさん
    q = fo(OLDMAN[0], find1(rom, OLDMAN[0], bytes.fromhex('6a4731c40904694d64')))
    mt = ctx['kt_movetutor']; TB = TU.CODE_BANK
    a = Asm()
    a.label('om'); a.db(0x6A, 0x47, 0x4C, 'om_a', 0x33, w16(FL_TM41), 0x4C, 'om_q', 0x4E, 0x08, 'om_no')
    a.db(0x15, SOFTBOILED, 0x0E, TB, w16(mt), 0x07, 0, 'om_no')
    a.db(0x4C, 'om_ok', 0x53, 0x49, 0x90)
    a.label('om_no'); a.db(0x4C, 'om_later', 0x53, 0x49, 0x90)
    for k, s in (('om_a', 'やあ　やあ！<PARA>わたしは　いつも　きみが<L>そこを　とおるのを　みてたが<CONT>やっと　あう　ことが　できた！'
                  '<PARA>それでは　とっておきの<L>わざを　きみに　おしえよう！<PARA>その　わざは<L>タマゴうみ　である！'
                  '<PARA>これを　つかえる　ポケモンは<L>1しゅるい　だけ　である！<PARA>そういう　ポケモンは<L>ラッキー　である！'),
                 ('om_q', 'タマゴうみを<L>おぼえさせるかね？'), ('om_ok', 'うむ！<L>たいせつに　つかうのだぞ！'),
                 ('om_later', 'そうか<……><PARA>おぼえさせたく　なったら<L>いつでも　はなしかけてね！')):
        a.label(k); a.db(R(s))
    Lb = a.place(K5.Bank(rom, CODE))
    rom[q:q + 4] = bytes([0x04, CODE]) + w16(Lb['om'])
    log.append('第142弾 2・3：道場の 師範の 文・タマムシの おじいさん（その場で タマゴうみ、$%02X:%04X）' % (CODE, Lb['om']))


# ---------------------------------------------------------------- 4 サファリの 夜
SAFARI = [(26, 86), (26, 88), (26, 90), (26, 92)]
TS_SAFARI = 49


def safari_night(rom, log):
    for G, M in SAFARI:
        h = hdr_off(rom, G, M)
        assert rom[h + 1] == TS_SAFARI and rom[h + 2] == 0x06 and rom[h + 7] & 0x0F == 0x01, (G, M, rom[h:h + 9].hex())
        rom[h + 7] &= 0xF0
    PB = 0x6A; seg = bytes(rom[PB * 0x4000:(PB + 1) * 0x4000])
    i = seg.find(bytes([0xFA]) + w16(W_ENV) + bytes([0x3D, 0xFE, 0x02, 0x30]))
    assert i >= 0 and seg.find(bytes([0xFA]) + w16(W_ENV) + bytes([0x3D, 0xFE, 0x02]), i + 1) < 0
    j = seg.find(bytes([0xFA]) + w16(W_TILESET) + bytes([0x47, 0x21]), i); assert 0 < j - i < 40
    taba = r16(seg, j + 5)
    t = fo(PB, taba); ents = b''
    while rom[t] != 0xFF: ents += bytes(rom[t:t + 5]); t += 5
    assert not any(ents[k] == TS_SAFARI for k in range(0, len(ents), 5))
    t = fo(PB, 0x6F2B); day = None
    while rom[t] != 0xFF:
        if rom[t] == TS_SAFARI: day = r16(rom, t + 1)
        t += 3
    assert day
    q = fo(PB, day)
    unpack = lambda c: (c & 31, (c >> 5) & 31, c >> 10); pack = lambda t_: t_[0] | t_[1] << 5 | t_[2] << 10
    cols = [unpack(r16(rom, q + 2 * k)) for k in range(28)]
    sets = [b''.join(pack(fn(k // 4, k % 4, c)).to_bytes(2, 'little') for k, c in enumerate(cols))
            for fn in (PAL._morning, PAL._night)]
    helper = (bytes([0xFA]) + w16(W_MAPG) + bytes([0xFE, 0x1A, 0x20, 0x0F, 0xFA]) + w16(W_MAPN) +
              bytes([0xD6, 0x56, 0x38, 0x08, 0xFE, 0x07, 0x30, 0x04, 0xE6, 0x01, 0x28, 0x04, 0xFA]) + w16(W_ENV) +
              bytes([0xC9, 0x3E, 0x02, 0xC9]))
    bk = K5.Bank(rom, PB)
    base = bk.put(bytes(len(helper) + 112 + len(ents) + 6))
    am = base + len(helper); an = am + 56; nt = an + 56
    blob = helper + sets[0] + sets[1] + ents + bytes([TS_SAFARI]) + w16(am) + w16(an) + b'\xff'
    rom[fo(PB, base):fo(PB, base) + len(blob)] = blob
    o = PB * 0x4000 + i; rom[o:o + 3] = b'\xcd' + w16(base)
    o = PB * 0x4000 + j + 5; rom[o:o + 2] = w16(nt)
    log.append('第142弾 4：サファリゾーンの 朝・夜の 色（$6A:%04X）' % base)


# ---------------------------------------------------------------- 5・6 図鑑・トレーナーカード
DIB, READ_EVO, DI_TMP5 = 0x43, 0x5D8F, 0xCFA3


def dex_card(rom, log):
    s = bytes(rom[DIB * 0x4000:(DIB + 1) * 0x4000])
    calls = [m.start() for m in re.finditer(re.escape(b'\xcd' + w16(READ_EVO)), s)]
    assert len(calls) == 2, calls
    bk = K5.Bank(rom, DIB)
    st = bk.put(bytes(26))
    code = bytearray(b'\xcd' + w16(READ_EVO) + b'\xa7\xc8\xf5'                   # .again: call DI_ReadEvo / and a / ret z / push af
                     + b'\xfa' + w16(DI_TMP5) + b'\xfe\x98\x38\x00'                 # ld a,[種類] / cp 152 / jr c,.keep
                     + b'\xfa' + w16(ARRIVED) + bytes([0xE6, ARRIVED_MASK]) + b'\x28\x00'   # 着く 前 → .skip
                     + b'\xf1\xa7\xc9'                                            # .keep: pop af / and a / ret
                     + b'\xf1\x18\x00')                                           # .skip: pop af / jr .again
    assert len(code) == 26 and code[11] == 0x38 and code[18] == 0x28 and code[24] == 0x18
    code[12] = 20 - 13; code[19] = 23 - 20; code[25] = (0 - 26) & 0xFF
    rom[fo(DIB, st):fo(DIB, st) + 26] = bytes(code)
    for c in calls: rom[DIB * 0x4000 + c + 1:DIB * 0x4000 + c + 3] = w16(st)
    # トレーナーカード
    FB = 0x49
    sw = find1(rom, FB, bytes([0x21, 0x6F, 0xD5, 0x2A, 0x46, 0x32, 0x70, 0xC9]))
    bb = K5.Bank(rom, FB)
    bs = bb.put(bytes([0x4F, 0xE6, 0xCF, 0x5F, 0x79, 0xE6, 0x10, 0x87, 0xB3, 0x5F, 0x79, 0xE6, 0x20, 0x0F, 0xB3, 0xC9]))
    nsw = bb.put(bytes([0xD5, 0xC5, 0x21, 0x6F, 0xD5, 0x2A, 0xCD]) + w16(bs) + bytes([0x57, 0x7E, 0xCD]) + w16(bs) +
                 bytes([0x72, 0x2B, 0x77, 0xC1, 0xD1, 0xC9]))
    rom[fo(FB, sw):fo(FB, sw) + 8] = bytes([0xC3]) + w16(nsw) + bytes(5)
    log.append('第142弾 5・6：図鑑の 進化の ページ（$43:%04X）・トレーナーカードの カントーの バッジ 5・6（$49:%04X）' % (st, nsw))


# ---------------------------------------------------------------- 7 進化
PROCEED, DONT3, TEMPLV = 0x646E, 0x6564, 0xD024


def evo(rom, log):
    o = fo(0x10, PROCEED)
    assert rom[o:o + 13] == bytes.fromhex('fa24d0ea3ad03e01ea46d1e57e'), rom[o:o + 13].hex()
    assert rom[fo(0x10, DONT3):fo(0x10, DONT3) + 2] == b'\x23\xc3'
    # hl（進化先の 種類の 場所、$10）を de で わたす（farcall は hl を 使う）。止める ときは z
    code = (b'\x62\x6b\x3e\x10\xcd\xe4\x30'                                  # ld h,d / ld l,e / ld a,$10 / call GetFarByte
            + b'\xfe\x98\x38\x0c'                                           # cp 152 / jr c,.ok
            + b'\xfa' + w16(ARRIVED) + bytes([0xE6, ARRIVED_MASK]) + b'\x20\x04'   # 着いた → .ok
            + b'\x62\x6b\xaf\xc9'                                           # ld h,d / ld l,e / xor a / ret（z）
            + b'\xfa\x24\xd0\xea\x3a\xd0\x3e\x01\xea\x46\xd1'                  # .ok: もとの 処理
            + b'\x62\x6b\xf6\x01\xc9')                                       # ld h,d / ld l,e / or 1 / ret（nz）
    a = K5.Bank(rom, CODE).put(code)
    rom[o:o + 11] = b'\x54\x5d' + bytes([0x3E, CODE, 0x21]) + w16(a) + b'\xcf' + b'\xca' + w16(DONT3)
    log.append('第143弾 7：ジョウトに 着くまで 152 以上へ 進化しない（$10:%04X → $%02X:%04X）' % (PROCEED, CODE, a))


# ---------------------------------------------------------------- 8 景品
PB_, VENDOR = 0x9A, 0x73F0
T_INTRO, T_ASK, T_HERE, T_ASKBUY = 0x75FC, 0x762F, 0x7649, 0x763A
J_POOR, J_NOROOM, J_CANCEL, J_NOCASE = 0x7479, 0x747F, 0x7485, 0x748B
COIN_CASE, TM15 = 0x36, 0xCE
DRAGON_RAGE, SUBSTITUTE = 0x52, 0xA4


def prize(rom, log, ctx):
    import jptext
    v = fo(PB_, VENDOR)
    assert rom[v:v + 16] == bytes.fromhex('6a474cfc75532136088b744c2f760f4e'), rom[v:v + 16].hex()
    mt = ctx['kt_movetutor']; TB = TU.CODE_BANK
    a = Asm()
    fw = lambda t: (0x4B, PB_, w16(t))
    fj = lambda t: (0x04, PB_, w16(t))
    a.label('v'); a.db(0x6A, 0x47, *fw(T_INTRO), 0x53, 0x21, COIN_CASE, 0x08, 'nocase')
    a.label('loop'); a.db(*fw(T_ASK), 0x0F, SP_COINS, 0, 0x4F, 'menu', 0x58, 0x50,
                          0x06, 1, 'p1', 0x06, 2, 'p2', 0x06, 3, 'p3', 0x03, 'cancel')
    for lab, mv, nm, c in (('p1', DRAGON_RAGE, 'りゅうのいかり', 3300), ('p3', SUBSTITUTE, 'みがわり', 7700)):
        a.label(lab); a.db(0x27, w16(c), 0x06, 2, 'poor', 0x4C, lab + 't', 0x4E, 0x08, 'cancel',
                           0x15, mv, 0x0E, TB, w16(mt), 0x07, 0, 'cancel', 0x26, w16(c), 0x03, 'done')
    a.label('p2'); a.db(0x27, w16(5500), 0x06, 2, 'poor', 0x41, TM15, 0, 0, *fw(T_ASKBUY), 0x4E, 0x08, 'cancel',
                        0x1F, TM15, 1, 0x08, 'noroom', 0x26, w16(5500), 0x03, 'done')
    a.label('done'); a.db(0x84, 0x22, 0, *fw(T_HERE), 0x53, 0x03, 'loop')
    a.label('poor'); a.db(*fj(J_POOR))
    a.label('noroom'); a.db(*fj(J_NOROOM))
    a.label('cancel'); a.db(*fj(J_CANCEL))
    a.label('nocase'); a.db(*fj(J_NOCASE))
    a.label('p1t'); a.db(R('りゅうのいかりを<L>おしえて　もらいますか？'))
    a.label('p3t'); a.db(R('みがわりを<L>おしえて　もらいますか？'))
    items = ['23 りゅうのいかり 3300', '15 はかいこうせん 5500', '50 みがわり   7700', 'やめる']
    a.label('menu'); a.db(0x40, 0x02, 0x00, 0x0B, 0x11, 'menud', 0x01)
    a.label('menud'); a.db(0x80, len(items))
    for it in items:
        b = b''
        for ch in it: b += jptext.enc('　') if ch == ' ' else jptext.enc(ch)
        a.db(b + b'\x50')
    Lb = a.place(K5.Bank(rom, CODE))
    rom[v:v + 4] = bytes([0x04, CODE]) + w16(Lb['v'])
    log.append('第143弾 8：ゲームコーナーの 景品（赤と 同じ。$%02X:%04X）' % (CODE, Lb['v']))


# ---------------------------------------------------------------- 9 なみのり
SURF_SITE = (0x01, 0x598C)


def surf(rom, log):
    s = fo(*SURF_SITE)
    want = bytes.fromhex('2106000957 7ee60fb257 cdc37f 000000000000'.replace(' ', ''))
    assert rom[s:s + len(want)] == want, rom[s:s + len(want)].hex()
    a = K5.Bank(rom, CODE).put(bytes([0x78, 0xFE, 0xD1, 0xC0, 0x79, 0xFE, 0xF0, 0xC0, 0xFA, 0x82, 0xD6, 0xFE, 0x04, 0xC0,
                                      0x7A, 0xE6, 0xF8, 0xF6, 0x01, 0x57, 0xC9]))
    rom[s + 13:s + 19] = bytes([0x3E, CODE, 0x21]) + w16(a) + b'\xcf'
    log.append('第143弾 9：なみのりの 絵は 青（$01:%04X → $%02X:%04X）' % (SURF_SITE[1] + 13, CODE, a))


# ---------------------------------------------------------------- 10 アイコン
K7 = importlib.import_module('phase_zzzzzzzzzzz_k137')


def icons(rom, log):
    T = 64
    mini = open(os.path.join(H, '..', 'silver', 'gfxdata', 'minis.2bpp'), 'rb').read()
    for sp, fn in ((137, 'follow_137_porygon.2bpp'), (131, 'follow_131_lapras.2bpp')):
        A = open(os.path.join(H, 'data', fn), 'rb').read(); assert len(A) == 384
        idx = sp - 1
        o = (0x50 + idx // 42) * 0x4000 + (idx % 42) * 384; mk = (0x57 + idx // 42) * 0x4000 + (idx % 42) * 384
        assert rom[o + T:o + 2 * T] == A[T:2 * T], sp            # 後ろは キットの 絵の まま
        for f in (0, 3):
            rom[o + T * f:o + T * (f + 1)] = A[T * f:T * (f + 1)]
            rom[mk + T * f:mk + T * (f + 1)] = K5.mask(A[T * f:T * (f + 1)])
        old = mini[128 * sp:128 * (sp + 1)]
        hits = [m.start() for m in re.finditer(re.escape(old), bytes(rom))]
        assert len(hits) == 1, (sp, [hex(x) for x in hits])
        rom[hits[0]:hits[0] + 128] = A[0:T] + A[3 * T:4 * T]
    # ポリゴンの 後ろ・横：色 1 と 2 を 入れかえ
    idx = 136; o = (0x50 + idx // 42) * 0x4000 + (idx % 42) * 384
    for f in (1, 2, 4, 5):
        px = K7.unpack(rom[o + f * T:o + (f + 1) * T])
        px = [[{1: 2, 2: 1}.get(c, c) for c in row] for row in px]
        rom[o + f * T:o + (f + 1) * T] = K7.pack(px)
    # イシツブテ・ゴローン・ゴローニャ：横の 白目（色2 の 1〜2 ドット、まわりが 色1 と 黒 だけ、頭の 前）→ 白（透明 ＋ 下じき）
    n = 0
    for idx in (73, 74, 75):
        o = (0x50 + idx // 42) * 0x4000 + (idx % 42) * 384; m = (0x57 + idx // 42) * 0x4000 + (idx % 42) * 384
        for f in (2, 5):
            px = K7.unpack(rom[o + f * T:o + (f + 1) * T]); mk = K7.unpack(rom[m + f * T:m + (f + 1) * T])
            ch = False
            for c in K7.comps(px, 2):
                if len(c) > 2 or max(y for x, y in c) >= 12 or max(x for x, y in c) >= 9: continue
                nb = set()
                for x, y in c:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        a_, b_ = x + dx, y + dy
                        if 0 <= a_ < 16 and 0 <= b_ < 16 and (a_, b_) not in c: nb.add(px[b_][a_])
                if nb == {1, 3}:
                    for x, y in c: px[y][x] = 0; mk[y][x] = 1
                    ch = True
            if ch:
                n += 1
                rom[o + f * T:o + (f + 1) * T] = K7.pack(px)
                rom[m + f * T:m + (f + 1) * T] = K7.pack([[c & 1 for c in row] for row in mk])
    assert n, 'geodude eyes'
    log.append('第142弾 10：ポリゴン・ラプラスの 正面と 手持ちの アイコン・ポリゴンの 色・イシツブテ系の 白目（%d コマ）' % n)


# ---------------------------------------------------------------- 11 そらをとぶの アイコンの したじき（src/flyunder_silver.asm）
FLY_INIT = (0x23, 0x4C5A)                       # FlyFunction_InitGFX の farcall（第135弾：アイコンと 色）
MAP_INIT = (0x24, 0x5BB7)                       # _FlyMap の farcall（第135弾：K_FlyMapPals）
FLY_LOOPS = ((0x23, 0x4BBD), (0x23, 0x4C09))    # FlyFromAnim / FlyToAnim：callfar DoNextFrameForAllSprites
MAP_LOOP = (0x24, 0x5BD5)                       # _FlyMap：farcall PlaySpriteAnimations
PLAY_ANIMS, NEXT_FRAME = 0x4FAF, 0x4FC0


def fly_underlay(rom, log):
    import asmpatch
    o1, o2 = fo(*FLY_INIT), fo(*MAP_INIT)
    assert rom[o1] == 0x3E and rom[o1 + 1] == CODE and rom[o1 + 2] == 0x21 and rom[o1 + 5] == 0xCF, rom[o1:o1 + 6].hex()
    assert rom[o2] == 0x3E and rom[o2 + 1] == CODE and rom[o2 + 2] == 0x21 and rom[o2 + 5] == 0xCF, rom[o2:o2 + 6].hex()
    for b, a in FLY_LOOPS:
        o = fo(b, a); assert rom[o:o + 6] == bytes([0x21, 0xC0, 0x4F, 0x3E, 0x23, 0xCF]), rom[o:o + 6].hex()
    om = fo(*MAP_LOOP); assert rom[om:om + 6] == bytes([0x3E, 0x23, 0x21, 0xAF, 0x4F, 0xCF]), rom[om:om + 6].hex()
    for bk in range(0x57, 0x5D):                  # したじきの バンクの 後ろ：hl = bc、b = この バンク、4 タイル 頼んで 送り終わるまで 待つ
        o = fo(bk, 0x7FE0); assert not any(rom[fo(bk, 0x7F00):fo(bk, 0x8000)]), hex(bk)
        c = bytes([0x60, 0x69, 0x06, bk, 0x0E, 0x04, 0xCD, 0xE7, 0x0D, 0xFA, 0x5B, 0xCE, 0xA7, 0xC8, 0xCD, 0x2E, 0x03, 0x18])
        rom[o:o + len(c) + 1] = c + bytes([(9 - (len(c) + 1)) & 0xFF])
    SIZE = 280
    code = K5.Bank(rom, CODE).put(b'\xff' * SIZE)
    src = open(os.path.join(H, 'src', 'flyunder_silver.asm'), encoding='utf-8').read()
    d = dict(CODEM=code, BANKM=CODE, BANK_P135=CODE, P135_FLY=r16(rom, o1 + 3), P135_MAP=r16(rom, o2 + 3),
             PLAY_ANIMS=PLAY_ANIMS, NEXT_FRAME=NEXT_FRAME, SIZE=SIZE)
    src = ''.join('DEF %s EQU $%X\n' % kv for kv in d.items()) + src
    asmpatch.overlay(rom, src)
    rom[o1 + 3:o1 + 5] = w16(code)
    rom[o2 + 3:o2 + 5] = w16(code + 3)
    for b, a in FLY_LOOPS:
        rom[fo(b, a):fo(b, a) + 6] = bytes([0x21]) + w16(code + 9) + bytes([0x3E, CODE, 0xCF])
    rom[om:om + 6] = bytes([0x3E, CODE, 0x21]) + w16(code + 6) + b'\xcf'
    log.append('第142弾 11：そらをとぶの 地図・飛ぶ 場面の アイコンに 白い したじき（$%02X:%04X、OBJ パレット 5）' % (CODE, code))


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    silph(rom, log, ctx)
    misc(rom, log, ctx)
    safari_night(rom, log)
    dex_card(rom, log)
    evo(rom, log)
    prize(rom, log, ctx)
    surf(rom, log)
    icons(rom, log)
    fly_underlay(rom, log)
    return rom
