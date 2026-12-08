"""第135・136弾（報告の 直し、クリスタル版 Ver.1.4.5・1.4.6）を 金へ。
 setup(E, g, MOD, VAN)：マップを 移す 前（c2g の フック）。apply(g, log)：組んだ あと。
 金に 当てはまった もの（金で 試して 同じ ことが 起きた もの）：
 ・屋根の 色：金も 屋根の 色（BG パレット 6）は マップの グループごと（2:7630 LoadMapPals）。5〜8番道路は ゲートの どちら側かで
   その側の 町の 色、10番道路は y=36 から 南を シオンの 色（金では 10番道路の 南の はしで シオンの 塔が 青→紫に かわった）、
   11番道路は x=30 から 東を シオンの 色（金には 第132弾の 11番道路の 分け方も なかった）。10・11番道路は 分かれ目の 2列に
   色を 読み直す 座標イベント。表と 読み直しは 新しい バンク（屋根の グループは HFI の 本体、7E）。
 ・デパートの 屋上の 机：天板の 真ん中が 床の 色（青）→ 金でも 同じ（タイルセットの 色の 表で 机の 中の タイルを 茶に）。
 ・旅館の ベンチの こども（タイル $25/$35）：金では はじめから 文章の 窓の 色（パレット 7、白と 青）→ 黄色の パレット 4。
 ・つれあるきの ギャラドス：正面の 絵が アイコン（金でも 同じ）→ キットの follow の 正面の 絵、下の 白を 作りなおし。
 ・かくとう道場の 5人：SPRITE_POKEFAN_M → SPRITE_BLACK_BELT。
 ・サント・アンヌ号 2F の 客室の カビゴン：図鑑の「見た」を つける（gold_p134 の スクリプトに callasm SetSeenMon）。
 ・タマムシ：マンション 屋上の 部屋の 黒板（赤の「ポケモン こうざ」と メニュー）と 机の ノート（ひでんマシンは 7しゅるい）、
   イーブイ「<PLAYER>は イーブイを てにいれた！」、ニックネームの 問いの「もらった」（31:7D2F、もらう ポケモン 全部）、
   旅館の パソコン（13,3）を 消す、ゲームコーナーの 赤の 隠しコイン 12か所（9か所 足す）・台は 横から だけ・(12,15) は 下から コイン、
   ゲームコーナーの 案内の 人：エリカに 勝った あとは 赤の 文の あと メガドレインを 教える（タマムシジムの 案内の 人は 出さない：
   gold_tutor.SKIP_GYMS）、ジムの 案内の 人の「みらいの チャンピオン！」（gold_tutor）。
 ・デパート：5F に マックスアップ、2F の わざマシンは 32 だけ（ほかの 8つは 店員が その場で 教える、赤の 値段、おぼえた ときだけ 払う）、
   3F は わざマシン18を わたさず カウンターを 教える、屋上の 女の子は わざマシンを わたさず 赤の わざを 教える
   （わざマシンの 説明の 文が 終わって おらず 次の 文まで 読んで いたのも なくなる）。
 ・ロケット団の アジト：隠し アイテム 3つ（B1F ポイントアップ・B3F きんのたま・B4F いいキズぐすり）、矢印の パネルは 1マスごとに
   向きを かえて 運ぶ（トキワジムも）、サカキ 戦の あと 暗転して 消える。サカキの 手持ち（アジト）を イワーク・サイホーン・ペルシアンに。
 ・トキワの 森：ピカチュウ版の ミニスカート (2,41)・むしとりしょうねん (13,17)（手持ちは gold_p10.EXTRA）。
 金に 当てはまらない もの：マンション 屋上の 茶色の 点（金の タイルセットでは 出ない）、そらをとぶ の 色（金は はじめから
 ポケモンの 色）、こちらの あなをほる（金は 縦に ずらす 処理が なく 頭は 切れない）、カスミの セリフ（金は わざマシンを わたす）、
 12・16番道路の カビゴンの 古い セーブ（金は 番号を かえていない）、エリカの 断った ときの 文（金に ない）。"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check'))
import c2g, gold_hfi, gold_tutor
from gold_tutor import enc as _enc
def enc(s):
    parts = s.split('<POKEMON>'); return b'\x54'.join(_enc(x) for x in parts)

def fo(b, a): return b * 0x4000 + a - 0x4000
def w16(v): return bytes([v & 0xFF, v >> 8])
def r16(g, o): return g[o] | g[o + 1] << 8
def T(s): return b'\x00' + enc(s + '<DONE>')

NB = None            # この 弾の バンク（setup で きめる）
NBF = [0x4100]       # バンクの つぎの あき（0x4000〜 は 屋根の 色の 読み直し）
P135 = list(c2g.EV_P135)       # 14こ：コイン 9・隠し アイテム 3・トキワの森 2
def flag(): return P135.pop(0)

OP = dict(gold_tutor.OP, farsjump=0x04, ifnotequal=0x07, special=0x0F, readmem=0x19, checkitem=0x21, takemoney=0x23,
          checkmoney=0x24, givecoins=0x25, takeitem=0x20, givepoke=0x2D, loadmenu=0x4F, closewindow=0x50, jumptext=0x52,
          promptbutton=0x54, verticalmenu=0x58, playsound=0x84, waitsfx=0x85, pause=0x8A, pokemart=0x93, endifjustbattled=0x65)


class S(gold_tutor.S):
    def op(s, n, *args):
        s.b.append(OP[n])
        for a in args:
            if isinstance(a, str): s.fix.append((len(s.b), a)); s.b += b'\0\0'
            elif isinstance(a, tuple): s.b += bytes([a[0] & 0xFF, a[0] >> 8])
            else: s.b.append(a)
    def far(s, bank, addr): s.b += bytes([0x04, bank]) + w16(addr)
    def tutor(s, mv, ok):
        nb, sym = gold_tutor.TUTOR
        s.op('setval', mv); s.op('callasm', nb, (sym['Tutor'],)); s.op('ifequal', 0, ok)


def put_nb(g, build):
    """build(base) → S。この 弾の バンクに 置いて S を かえす"""
    a = NBF[0]; sc = build(a); data = sc.done(); assert a + len(data) <= 0x8000, 'バンクが あふれた'
    o = fo(NB, a); assert not any(g[o:o + len(data)]); g[o:o + len(data)] = data; NBF[0] = a + len(data); return sc


def stub(gb, alloc, grom, addr):
    """マップの バンクに farsjump（4バイト）"""
    st = alloc(4, gb); grom[fo(gb, st):fo(gb, st) + 4] = bytes([0x04, NB]) + w16(addr); return st


def chain(cname, f):
    prev = c2g.EXTRA_TUTOR.get(cname)
    def g_(E_, gb, alloc, grom, coords, objs, cbs):
        if prev: prev(E_, gb, alloc, grom, coords, objs, cbs)
        f(E_, gb, alloc, grom, coords, objs, cbs)
    c2g.EXTRA_TUTOR[cname] = g_


def chain_bgs(cname, f):
    prev = c2g.EXTRA_BGS.get(cname)
    def g_(E_, gb, alloc, grom):
        return (prev(E_, gb, alloc, grom) if prev else []) + f(E_, gb, alloc, grom)
    c2g.EXTRA_BGS[cname] = g_


def obj_at(objs, x, y):
    i = [k for k, ob in enumerate(objs) if (ob[2] - 4, ob[1] - 4) == (x, y)]
    assert len(i) == 1, (x, y, i); return i[0]


LOG = []
MV = gold_tutor.consts(gold_tutor.PG + '/constants/move_constants.asm')
ITEM = gold_tutor.consts(gold_tutor.PG + '/constants/item_constants.asm')
ENGINE = c2g.G['engine']
SPECIAL = c2g.G['special']

# ---------------------------------------------------------------- 屋根の 色
W_GROUP, W_NUM, W_Y, W_X = 0xD9C6, 0xD9C7, 0xD9C8, 0xD9C9
CERULEAN, VERMILION, LAVENDER, CELADON, SAFFRON = 7, 12, 18, 21, 25
XS, YS = 0, 0x80
SPLITS = [('Route11', XS | 30, VERMILION, LAVENDER),       # 金の (12,2)
          ('Route5', YS | 31, CERULEAN, SAFFRON),          # ゲートの 扉 y 29 / 33
          ('Route6', YS | 4, SAFFRON, VERMILION),          # y 1 / 7
          ('Route7', XS | 15, CELADON, SAFFRON),           # x 11 / 18
          ('Route8', XS | 4, SAFFRON, LAVENDER),           # x 1 / 8
          ('Route10North', YS | 36, CERULEAN, LAVENDER)]   # 座標イベント
RELOAD = 0x4000                                            # NB:4000 読み直し（座標イベントの callasm）
LOADMAPPALS = (0x02, 0x75CF)
ROOF_CALL = (0x02, 0x7630)                                 # ld a, [wMapGroup]（屋根の 色の 表を 引く 所）
BGPALS1, BGPALS2, H_PALUPD = 0xC200, 0xC280, 0xE7


R10_COLS = (14, 15, 16, 17)      # 10番道路 y 35/36 で 歩ける・なみのり の 列（金の 当たり）


def roof_setup():
    for name, (lo_y, hi_y) in (('Route10North', (35, 36)),):
        def f(E_, gb, alloc, grom, coords, objs, cbs, lo_y=lo_y, hi_y=hi_y):
            sc = alloc(5, gb); grom[fo(gb, sc):fo(gb, sc) + 5] = bytes([0x0E, NB]) + w16(RELOAD) + b'\x90'
            for x in R10_COLS:
                for y in (lo_y, hi_y): coords.append(bytes([0xFF, y, x, 0]) + w16(sc) + b'\0\0')
            LOG.append('屋根の 色：%s の y %d/%d に 読み直しの 座標イベント（%02X:%04X）' % (name, lo_y, hi_y, gb, sc))
        chain(name, f)
    def f11(E_, gb, alloc, grom, coords, objs, cbs):
        sc = alloc(5, gb); grom[fo(gb, sc):fo(gb, sc) + 5] = bytes([0x0E, NB]) + w16(RELOAD) + b'\x90'
        for y in range(18):
            for x in (29, 30): coords.append(bytes([0xFF, y, x, 0]) + w16(sc) + b'\0\0')
        LOG.append('屋根の 色：Route11 の x 29/30 に 読み直しの 座標イベント（%02X:%04X）' % (gb, sc))
    chain('Route11', f11)


def roof_apply(g, log, names):
    # NB:4000 読み直し：LoadMapPals → wBGPals1 の パレット 6 を wBGPals2 へ、hCGBPalUpdate
    assert bytes(g[fo(*LOADMAPPALS):fo(*LOADMAPPALS) + 3]) == bytes.fromhex('fa75d0')     # ld a, [wEnvironment]
    code = bytes([0x3E, LOADMAPPALS[0], 0x21]) + w16(LOADMAPPALS[1]) + bytes([0xCF]) + \
        b'\x21' + w16(BGPALS1 + 48) + b'\x11' + w16(BGPALS2 + 48) + bytes.fromhex('0e08 2a 12 13 0d 20fa') + \
        bytes([0x3E, 0x01, 0xE0, H_PALUPD, 0xC9])
    o = fo(NB, RELOAD); assert not any(g[o:o + len(code)]); g[o:o + len(code)] = code
    # 屋根の グループ（HFI の 本体）：a ＝ 表に あれば 側の グループ、なければ wMapGroup
    tab = bytearray()
    for name, sp, lo, hi in SPLITS:
        gm, nm = names[name]; tab += bytes([gm, nm, sp, lo, hi])
    tab += b'\xff'
    ta = gold_hfi.put(g, bytes(tab))
    c = bytearray()
    c += bytes([0xC5, 0xFA]) + w16(W_GROUP) + bytes([0x47, 0xFA]) + w16(W_NUM) + bytes([0x4F, 0x21]) + w16(ta)
    loop = len(c)
    c += bytes([0x2A, 0xFE, 0xFF, 0x28, 0])            # ld a,[hl+] / cp $FF / jr z,.none
    j_none = len(c) - 1
    c += bytes([0xB8, 0x2A, 0x20, 0, 0xB9, 0x20, 0])   # cp b / ld a,[hl+] / jr nz,.skip / cp c / jr nz,.skip
    j_s1, j_s2 = len(c) - 4, len(c) - 1
    c += bytes([0x2A, 0x57, 0xFA]) + w16(W_X) + bytes([0xCB, 0x7A, 0x28, 0x03, 0xFA]) + w16(W_Y) + \
        bytes([0xCB, 0xBA, 0xBA, 0x38, 0x01, 0x23, 0x7E, 0xC1, 0xC9])   # 分かれ目 d と x か y / cp d / c → 低い 側 / ld a,[hl] / pop bc
    skip = len(c)
    c += bytes([0x23, 0x23, 0x23, 0x18, 0]); c[-1] = (loop - len(c)) & 0xFF
    none = len(c)
    c += bytes([0x78, 0xC1, 0xC9])                     # ld a,b（wMapGroup）/ pop bc
    c[j_none] = none - (j_none + 1); c[j_s1] = skip - (j_s1 + 1); c[j_s2] = skip - (j_s2 + 1)
    body = gold_hfi.put(g, bytes(c))
    # バンク 2：ld a,[wMapGroup] → call スタブ（call HFI / dw 本体 / ret）
    p = fo(*ROOF_CALL); assert bytes(g[p:p + 3]) == bytes([0xFA]) + w16(W_GROUP), g[p:p + 3].hex()
    s2 = bytes([0xCD]) + w16(gold_hfi.HFI) + w16(body) + b'\xc9'
    B = g[2 * 0x4000:3 * 0x4000]; e = len(B)
    while e and B[e - 1] == 0: e -= 1
    sa = 0x4000 + e + 2; assert sa + len(s2) <= 0x8000
    g[fo(2, sa):fo(2, sa) + len(s2)] = s2
    g[p:p + 3] = bytes([0xCD]) + w16(sa)
    log.append('屋根の 色：道路の どちら側かで 町の 色（2:%04X → 2:%04X → 7E:%04X、表 7E:%04X、読み直し %02X:%04X）'
               % (ROOF_CALL[1], sa, body, ta, NB, RELOAD))


# ---------------------------------------------------------------- タマムシ
ROOF_HOUSE, HOTEL, GAME_CORNER = 'G26_137', 'G26_125', 'CeladonGameCorner'
EEVEE, COIN_CASE = 0x85, ITEM['COIN_CASE']
RED_COINS = [(0, 8, 10), (1, 16, 10), (3, 11, 20), (3, 14, 10), (4, 12, 10), (9, 12, 20), (9, 15, 10), (16, 14, 10),
             (10, 16, 10), (11, 7, 40), (15, 8, 100), (12, 15, 10)]
OLD_COINS = {(0, 8), (1, 16), (3, 11)}
W_PLAYER_DIR = 0xD1F8          # 主人公の 向き（0 下・4 上・8 左・12 右）


def celadon_setup(MOD):
    # ---- マンション 屋上の 部屋：黒板・ノート・イーブイ（赤の 文：赤 17:7A6E・7A94・7AD0・7B12・7B34、14:7D84 を
    #      クリスタル版の 文に した もの（MOD の redmap.crystal_text））
    texts = {
    'bb_intro': bytes.fromhex('00567f547fbab32be751c2b3bcde7f88e31ba6dd7fc2b6dfc04fb1bf3bb6c07fc67fc2b2c358'),
    'bb_which': bytes.fromhex('0034c97fbab3d3b8dd7fd6d0cfbdb6e657'),
    'bb_1': bytes.fromhex('00c4d330c1c97f08e39f1ce381c44f88e31ba6337fc2c5b230d755547f8dab8fe37fd02726dcc9558582ab8fe3c97fb5c8b4bbde2655b1dec5b27fbcc3b8dacfbd58'),
    'bb_2': bytes.fromhex('0089a88b809fca4fc4d330c1c47fc0b2bede7fbdd9c4b755cab2d97fcdd47f33bd58'),
    'bb_3': bytes.fromhex('0093a7e3138dab8fe3ca7fc4d330c1c44f54dd7fbab3b6de7fbdd97fc4b755cab2d97fcdd47f33bd58'),
    'tm_note': bytes.fromhex('005cc97f40ab9ba7ac9330e74f567f56515cca4f2ede3c337ffbf6bce1d9b2e751cb33de9d8babca4fc2b6dfc3d37fc5b8c5d7c5b27f8f8142552ede3c337ffbbce1d9b27fb1d8cfbd51567f8ba69b7f85ab4095e3500d50'),
    }
    o5, o7 = enc('ぜんぶで　5しゅるい'), enc('ぜんぶで　7しゅるい')
    assert o5 in texts['tm_note']; texts['tm_note'] = texts['tm_note'].replace(o5, o7)
    items = ('ケーブルで　あそぶには', 'コロシアム', 'トレード　センター', 'よむ　の　やめる')
    def bb(base):
        s = S(base)
        s.L('bb'); s.op('opentext'); s.op('writetext', 'bb_intro')
        s.L('bb_l'); s.op('writetext', 'bb_which')
        s.op('loadmenu', 'bb_h'); s.op('verticalmenu'); s.op('closewindow')
        for j in range(3): s.op('ifequal', j + 1, 'bb_s%d' % j)
        s.op('closetext'); s.op('end')
        for j in range(3):
            s.L('bb_s%d' % j); s.op('writetext', 'bb_%d' % (j + 1)); s.op('sjump', 'bb_l')
        s.L('bb_h'); s.raw(bytes([0x40, 0, 0, 9, 14])); s.fix.append((len(s.b), 'bb_d')); s.raw(b'\0\0'); s.raw(b'\x01')
        s.L('bb_d'); s.raw(bytes([0x80, 4]) + b''.join(enc(t) + b'\x50' for t in items))
        s.L('note'); s.op('jumptext', 'tm_note')
        for k, v in texts.items(): s.L(k); s.raw(v)
        return s
    st = {}
    def bgs(E_, gb, alloc, grom):
        g = grom
        sc = put_nb(g, bb); st['bb'] = sc
        a1 = stub(gb, alloc, grom, sc.lab['bb']); a2 = stub(gb, alloc, grom, sc.lab['note'])
        LOG.append('マンション 屋上の 部屋：黒板（赤の ポケモン こうざ）と ノート（%02X:%04X）' % (NB, sc.lab['bb']))
        return [bytes([0, 3, 1]) + w16(a1), bytes([0, 4, 1]) + w16(a1), bytes([4, 3, 0]) + w16(a2)]
    chain_bgs(ROOF_HOUSE, bgs)
    def eevee(E_, gb, alloc, grom, coords, objs, cbs):
        ei = [k for k, ob in enumerate(objs) if ob[0] == 0x72 or (ob[11] | ob[12] << 8) != 0xFFFF]
        assert len(ei) == 1, ei; ei = ei[0]; eflag = objs[ei][11] | objs[ei][12] << 8; eid = ei + 2
        def b(base):
            s = S(base)
            s.L('eevee'); s.op('opentext'); s.op('writetext', 'got'); s.op('playsound', 0x02); s.op('waitsfx'); s.op('promptbutton')
            s.op('givepoke', EEVEE, 25, 0, 0); s.op('iffalse', 'f'); s.op('closetext'); s.op('disappear', eid)
            s.op('setevent', (eflag,)); s.op('end')
            s.L('f'); s.op('closetext'); s.op('end')
            s.L('got'); s.raw(T('<PLAYER>は　イーブイを<LINE>てにいれた！')[:-1] + b'\x50\x50')
            return s
        sc = put_nb(grom, b)
        objs[ei][9:11] = w16(stub(gb, alloc, grom, sc.lab['eevee']))
        LOG.append('マンション 屋上の 部屋：イーブイ「てにいれた！」（%d番 フラグ %03X、%02X:%04X）' % (eid, eflag, NB, sc.lab['eevee']))
    chain(ROOF_HOUSE, eevee)
    # ---- 旅館：パソコン
    def hotel(bgl, E_, gb, alloc, grom):
        n = len(bgl); bgl = [b for b in bgl if (b[1], b[0]) != (13, 3)]; assert len(bgl) == n - 1
        LOG.append('旅館：パソコンの イベント (13,3) を 消した'); return bgl
    c2g.BG_EDIT[HOTEL] = hotel
    # ---- ゲームコーナー：隠し コイン・台・案内の 人
    coin_flags = [flag() for _ in range(9)]
    gc = {}
    def coins(base, slot):
        s = S(base); k = 0
        for x, y, c in RED_COINS:
            if (x, y) in OLD_COINS: continue
            L = 'hc%d_%d' % (x, y); fl = coin_flags[k]; k += 1
            s.L(L); s.op('checkevent', (fl,)); s.op('iftrue', L + 'e'); s.op('opentext'); s.op('checkitem', COIN_CASE); s.op('iffalse', 'hcn')
            s.op('givecoins', (c,)); s.op('setevent', (fl,)); s.op('writetext', L + 't'); s.op('waitbutton'); s.op('closetext')
            s.L(L + 'e'); s.op('end')
            s.L(L + 't'); s.raw(T('<PLAYER>は　コインを<LINE>%dまい　みつけた！' % c))
        s.L('hcn'); s.op('writetext', 'hcnt'); s.op('waitbutton'); s.op('closetext'); s.op('end')
        s.L('hcnt'); s.raw(T('しまった！<LINE>コインケースを　もっていない！'))
        # (12,15)：横から 台、下から 赤の 10まい
        s.L('m1215'); s.op('readmem', (W_PLAYER_DIR,)); s.op('ifequal', 4, 'hc12_15'); s.op('ifequal', 12, 'm1215s'); s.op('end')
        s.L('m1215s'); s.far(*slot)
        return s
    def gc_bgs(bgl, E_, gb, alloc, grom):
        from collections import Counter
        slot_ptr = Counter(r16(b, 3) for b in bgl).most_common(1)[0][0]
        old = {(b[1], b[0]) for b in bgl if r16(b, 3) != slot_ptr}
        assert OLD_COINS <= old, old
        sc = put_nb(grom, lambda base: coins(base, (gb, slot_ptr))); gc['sc'] = sc
        out = []
        for b in bgl:
            y, x, t = b[0], b[1], b[2]
            if r16(b, 3) != slot_ptr: out.append(b); continue
            assert t == 0 and x in (1, 6, 7, 12, 13, 18) and 10 <= y <= 15, (x, y, t)
            if (x, y) == (12, 15): out.append(bytes([y, x, 0]) + w16(stub(gb, alloc, grom, sc.lab['m1215']))); continue
            out.append(bytes([y, x, 4 if x in (1, 7, 13) else 3]) + b[3:5])
        for x, y, c in RED_COINS:
            if (x, y) in OLD_COINS or (x, y) == (12, 15): continue
            out.append(bytes([y, x, 0]) + w16(stub(gb, alloc, grom, sc.lab['hc%d_%d' % (x, y)])))
        LOG.append('ゲームコーナー：赤の 隠しコイン（9か所 足した、フラグ %s）、台は 横から、(12,15) は 下から コイン（%02X:%04X）'
                   % (' '.join('%03X' % f for f in coin_flags), NB, sc.base))
        return out
    c2g.BG_EDIT[GAME_CORNER] = gc_bgs
    def guide(E_, gb, alloc, grom, coords, objs, cbs):
        gi = obj_at(objs, 8, 14); assert objs[gi][0] == 0x48
        pre = r16(objs[gi], 9)
        def b(base):
            s = S(base)
            s.L('gg'); s.op('checkflag', (ENGINE['ENGINE_RAINBOWBADGE'],)); s.op('iffalse', 'pre')
            s.op('faceplayer'); s.op('opentext'); s.op('writetext', 'post'); s.op('promptbutton')
            s.op('writetext', 'ask'); s.op('yesorno'); s.op('iffalse', 'no'); s.tutor(MV['MEGA_DRAIN'], 'ok')
            s.L('no'); s.op('writetext', 'not'); s.op('waitbutton'); s.op('closetext'); s.op('end')
            s.L('ok'); s.op('writetext', 'okt'); s.op('waitbutton'); s.op('closetext'); s.op('end')
            s.L('pre'); s.far(gb, pre)
            s.L('post'); s.raw(T('いい　<POKEMON>が　けいひんに<LINE>あったからよー<PARA>がんばってるんだが<LINE>ぜんぜん　だめだ！'))
            s.L('ask'); s.raw(T('みらいの　チャンピオン！<LINE>メガドレインを　おぼえさせるかい？'))
            s.L('okt'); s.raw(T('これで　メガドレインも<LINE>ばっちりだ！<PARA>また　いつでも<LINE>おしえて　あげるからな！'))
            s.L('not'); s.raw(T('そうか<……><PARA>おぼえさせたく　なったら<LINE>いつでも　はなしかけてくれ！'))
            return s
        sc = put_nb(grom, b)
        objs[gi][9:11] = w16(stub(gb, alloc, grom, sc.lab['gg']))
        LOG.append('ゲームコーナーの 案内の 人：エリカに 勝った あとは 赤の 文と メガドレイン（%02X:%04X）' % (NB, sc.lab['gg']))
    chain(GAME_CORNER, guide)


# ---------------------------------------------------------------- デパート
DEPT2, DEPT3, DEPT_ROOF = 'G26_127', 'G26_128', 'G26_131'
MART_TABLE = (0x05, 0x65EA)
TM_DOUBLE_TEAM = 0xBE + 32 + 2
DRINKS = ((ITEM['FRESH_WATER'], 'おいしいみず', 'ごちそう　さま！', 'ICE_BEAM', 'れいとうビーム', 'こおらせる'),
          (ITEM['SODA_POP'], 'サイコソーダ', 'ごちそうさま！', 'ROCK_SLIDE', 'いわなだれ', 'ひるませる'),
          (ITEM['LEMONADE'], 'ミックスオレ', 'ごちそうさま！', 'TRI_ATTACK', 'トライアタック', 'まひ　させる'))
TEACH = (('MEGA_PUNCH', 'メガトンパンチ', 3000), ('RAZOR_WIND', 'かまいたち', 2000), ('MEGA_KICK', 'メガトンキック', 3000),
         ('HORN_DRILL', 'つのドリル', 2000), ('TAKE_DOWN', 'とっしん', 3000), ('SUBMISSION', 'じごくぐるま', 3000),
         ('REFLECT', 'リフレクター', 1000), ('EGG_BOMB', 'タマゴばくだん', 2000))


def menu(s, lab, items):
    s.op('loadmenu', lab + 'h'); s.op('verticalmenu'); s.op('closewindow')
    s.menus.append((lab, items))


def put_menus(s):
    for lab, items in s.menus:
        w = max(len(enc(t)) for t in items) + 2
        s.L(lab + 'h'); s.raw(bytes([0x40, 0, 0, 2 * len(items) + 1, w])); s.fix.append((len(s.b), lab + 'd')); s.raw(b'\0\0'); s.raw(b'\x01')
        s.L(lab + 'd'); s.raw(bytes([0x80, len(items)]) + b''.join(enc(t) + b'\x50' for t in items))


TM2_CHECK = []


def dept_setup():
    def tm2(E_, gb, alloc, grom, coords, objs, cbs):
        gi = obj_at(objs, 6, 3); sc0 = r16(objs[gi], 9)
        TM2_CHECK.append((gb, sc0))        # 組んだ あとで 確かめる（pokemart 0x18）
        def b(base):
            s = S(base); s.menus = []; tx = {}
            s.L('tm2'); s.op('faceplayer'); s.op('opentext'); s.op('writetext', 'tm_hi')
            s.L('tm_top'); menu(s, 'm_top', ['わざマシンを　かう', 'わざを　おしえてもらう', 'やめる'])
            s.op('ifequal', 1, 'tm_buy'); s.op('ifequal', 2, 'tm_teach'); s.op('sjump', 'tm_bye')
            s.L('tm_buy'); s.op('pokemart', 0, (0x18,)); s.op('closetext'); s.op('end')
            s.L('tm_teach'); s.op('writetext', 'tm_which')
            s.L('tm_p1'); menu(s, 'm_p1', [t[1] for t in TEACH[:4]] + ['つぎへ'])
            for k in range(4): s.op('ifequal', k + 1, 'mv%d' % k)
            s.op('ifequal', 5, 'tm_p2'); s.op('sjump', 'tm_bye')
            s.L('tm_p2'); menu(s, 'm_p2', [t[1] for t in TEACH[4:]] + ['もどる'])
            for k in range(4): s.op('ifequal', k + 1, 'mv%d' % (k + 4))
            s.op('ifequal', 5, 'tm_p1'); s.op('sjump', 'tm_bye')
            for k, (mv, nm, pr) in enumerate(TEACH):
                s.L('mv%d' % k); s.op('writetext', 'pr%d' % k); s.op('yesorno'); s.op('iffalse', 'tm_bye')
                s.op('checkmoney', 0); s.raw(pr.to_bytes(3, 'big')); s.op('ifequal', 2, 'tm_poor')
                s.op('setval', MV[mv]); s.op('callasm', gold_tutor.TUTOR[0], (gold_tutor.TUTOR[1]['Tutor'],))
                s.op('ifnotequal', 0, 'tm_bye')
                s.op('takemoney', 0); s.raw(pr.to_bytes(3, 'big')); s.op('sjump', 'tm_thx')
                tx['pr%d' % k] = T('%sは　%d円です<LINE>おしえて　もらいますか？' % (nm, pr))
            s.L('tm_poor'); s.op('writetext', 'tm_poor_t'); s.op('waitbutton'); s.op('closetext'); s.op('end')
            s.L('tm_thx'); s.op('writetext', 'tm_thx_t'); s.op('waitbutton'); s.op('closetext'); s.op('end')
            s.L('tm_bye'); s.op('writetext', 'tm_bye_t'); s.op('waitbutton'); s.op('closetext'); s.op('end')
            tx['tm_hi'] = T('いらっしゃいませ！<LINE>わざマシン　うりば　です<PARA>わざマシンに　ない　わざは<LINE>この　ばで　おしえて<CONT>さしあげます！')
            tx['tm_which'] = T('どの　わざを　おしえて<LINE>もらいますか？')
            tx['tm_poor_t'] = T('おかねが　たりない<LINE>ようですね<……>')
            tx['tm_thx_t'] = T('まいど　ありがとう<LINE>ございます！')
            tx['tm_bye_t'] = T('また　どうぞ！')
            put_menus(s)
            for k, v in tx.items(): s.L(k); s.raw(v)
            return s
        sc = put_nb(grom, b)
        objs[gi][9:11] = w16(stub(gb, alloc, grom, sc.lab['tm2']))
        LOG.append('デパート 2F：わざマシン うりば（かう／おしえてもらう）%02X:%04X' % (NB, sc.lab['tm2']))
    chain(DEPT2, tm2)


def dept_hooks(g, log):
    """3F の 店員・屋上の 女の子：わたす ところ（writetext / … / verbosegiveitem）を 新しい スクリプトへ"""
    for gb, sc0 in TM2_CHECK:
        assert bytes(g[fo(gb, sc0):fo(gb, sc0) + 8]) == bytes([0x6A, 0x47, 0x93, 0x00, 0x18, 0x00, 0x49, 0x90]), g[fo(gb, sc0):fo(gb, sc0) + 8].hex()
    def find_all(pat):
        return [m.start() for m in re.finditer(re.escape(pat), bytes(g))]
    # 3F：writetext X / promptbutton / verbosegiveitem TM18 1 / iffalse … / setevent F
    hits = [o for o in find_all(bytes([0x54, 0x9D, 0xD1, 0x01, 0x08])) if g[o - 3] == 0x4C]
    assert len(hits) == 1, hits
    o3 = hits[0] - 3; sb = o3 // 0x4000
    q = o3 + 3 + 5 + 2; assert g[q] == 0x33, g[o3:o3 + 16].hex(' ')       # setevent
    fl = r16(g, q + 1)
    def b3(base):
        s = S(base)
        s.L('c3'); s.op('writetext', 'c3_a'); s.op('setevent', (fl,))
        s.op('writetext', 'c3_q'); s.op('yesorno'); s.op('iffalse', 'c3_no'); s.tutor(MV['COUNTER'], 'c3_ok')
        s.L('c3_no'); s.op('writetext', 'later'); s.op('waitbutton'); s.op('closetext'); s.op('end')
        s.L('c3_ok'); s.op('writetext', 'c3_okt'); s.op('waitbutton'); s.op('closetext'); s.op('end')
        s.L('c3_a'); s.raw(T('いらっしゃい！<LINE>いやあー！<CONT>ポケモン　やっと　おわったよ！<PARA>きみは　まだ　なの？<LINE>それじゃあ<CONT>いい　わざを　おしえて　あげよう<PARA>てんいんの　プレゼント　だけに<LINE>その　わざは<……><CONT>カウンター！　だよ！'))
        s.L('c3_q'); s.raw(T('カウンターを<LINE>おぼえさせる？'))
        s.L('c3_okt'); s.raw(T('それじゃ　がんばってね！'))
        s.L('later'); s.raw(T('そうか<……><PARA>おぼえさせたく　なったら<LINE>いつでも　はなしかけてね！'))
        return s
    sc = put_nb(g, b3)
    g[o3:o3 + 4] = bytes([0x04, NB]) + w16(sc.lab['c3'])
    log.append('デパート 3F：わざマシン18を わたさず カウンターを 教える（%02X:%04X → %02X:%04X、フラグ %03X）'
               % (sb, 0x4000 + o3 % 0x4000, NB, sc.lab['c3'], fl))
    # 屋上：writetext X / waitbutton / takeitem のみもの 1 / verbosegiveitem TM / iffalse … / setevent F
    hooks = []
    for k, (it, dn, gs, mv, nm, eff) in enumerate(DRINKS):
        hits = [o for o in find_all(bytes([0x53, 0x20, it, 0x01, 0x9D])) if g[o - 3] == 0x4C]
        assert len(hits) == 1, (dn, hits)
        o_ = hits[0] - 3; q = o_ + 4 + 3 + 3 + 3; assert g[q] == 0x33, g[o_:o_ + 18].hex(' ')
        hooks.append((o_, it, r16(g, q + 1), k))
    def bd(base):
        s = S(base)
        for o_, it, fl, k in hooks:
            _, dn, gs, mv, nm, eff = DRINKS[k]
            s.L('g%d' % k); s.op('writetext', 'g%dy' % k); s.op('takeitem', it, 1); s.op('setevent', (fl,))
            s.op('writetext', 'g%dq' % k); s.op('yesorno'); s.op('iffalse', 'g_no'); s.tutor(MV[mv], 'g_ok')
            s.op('sjump', 'g_no')
            s.L('g%dy' % k); s.raw(T('わーい！<PARA>%s　くれるの？<PARA>%s<PARA>おれいに　わたしの　とっておきの<LINE>わざを　おしえて　あげるね！<PARA>%sは　たまに　あいてを<LINE>%s　ことが　あるの！' % (dn, gs, nm, eff)))
            s.L('g%dq' % k); s.raw(T('%sを<LINE>おぼえさせる？' % nm))
        s.L('g_no'); s.op('writetext', 'g_not'); s.op('waitbutton'); s.op('closetext'); s.op('end')
        s.L('g_ok'); s.op('writetext', 'g_okt'); s.op('waitbutton'); s.op('closetext'); s.op('end')
        s.L('g_okt'); s.raw(T('よかった！<LINE>たいせつに　してね！'))
        s.L('g_not'); s.raw(T('えー<……><PARA>おぼえさせたく　なったら<LINE>また　はなしかけてね！'))
        return s
    sc = put_nb(g, bd)
    for o_, it, fl, k in hooks: g[o_:o_ + 4] = bytes([0x04, NB]) + w16(sc.lab['g%d' % k])
    log.append('デパート 屋上の 女の子：のみものの お礼に れいとうビーム・いわなだれ・トライアタックを 教える（%02X:%04X）' % (NB, sc.base))
    # 店：2F わざマシンは 32 だけ、5F に マックスアップ（2F の もとの 表の 所に 2つ）
    t = fo(*MART_TABLE); m24, m28 = r16(g, t + 48), r16(g, t + 56)
    o24 = fo(5, m24); assert g[o24] == 9 and g[o24 + 1] == TM_DOUBLE_TEAM and g[o24 + 10] == 0xFF, g[o24:o24 + 11].hex()
    assert g[fo(5, m28)] == 4
    new = bytes([1, TM_DOUBLE_TEAM, 0xFF]) + bytes([5, ITEM['HP_UP'], ITEM['PROTEIN'], ITEM['IRON'], ITEM['CARBOS'], ITEM['CALCIUM'], 0xFF])
    g[o24:o24 + 11] = new + b'\0'
    g[t + 56:t + 58] = w16(m24 + 3)
    log.append('デパート：2F の わざマシンは 32 だけ、5F に マックスアップ（5:%04X）' % m24)


# ---------------------------------------------------------------- アジト・サカキ
HIDDEN = {'G26_021': (21, 15, 'PP_UP'), 'G26_023': (27, 17, 'NUGGET'), 'G26_024': (25, 1, 'SUPER_POTION')}


def hideout_setup():
    for cname, (x, y, it) in HIDDEN.items():
        fl = flag()
        def f(E_, gb, alloc, grom, x=x, y=y, it=it, fl=fl, cname=cname):
            a = alloc(3, gb); grom[fo(gb, a):fo(gb, a) + 3] = w16(fl) + bytes([ITEM[it]])
            LOG.append('アジト %s：隠し アイテム %s (%d,%d) フラグ %03X' % (cname, it, x, y, fl))
            return [bytes([y, x, 7]) + w16(a)]
        chain_bgs(cname, f)


def spinners(g, log, M, keys):
    n = 0
    for key in keys:
        at = M[key]['attr']; sb = at['scbank']; o = fo(sb, at['events']) + 2
        o += 1 + 5 * g[o]; nc = g[o]
        done = set()
        for i in range(nc):
            c = o + 1 + 8 * i; p = fo(sb, r16(g, c + 4))
            if g[p] == 0x04: p = fo(g[p + 1], r16(g, p + 2))
            if not (g[p] == 0x68 and g[p + 1] == 0 and g[p + 4] == 0x90): continue
            m = fo(p // 0x4000, r16(g, p + 2))
            if m in done: continue
            e = g.index(0x47, m); mv = bytes(g[m:e])
            if not mv or not all(0x18 <= v <= 0x1B for v in mv): continue
            new = bytearray()
            for k, v in enumerate(mv): new += bytes([0x24 + v - 0x18])     # 第137弾：turn_in（回りながら すべる、止まらない）
            new += b'\x47'
            if len(new) <= e + 1 - m and False: pass
            # 新しい 動きは 同じ バンクの あきが ないので スクリプトごと NB に：applymovement / end
            def b(base, new=new):
                s = S(base); s.L('s'); s.raw(bytes([0x68, 0])); s.fix.append((len(s.b), 'm')); s.raw(b'\0\0'); s.raw(b'\x90')
                s.L('m'); s.raw(bytes(new)); return s
            sc = put_nb(g, b)
            g[p:p + 4] = bytes([0x04, NB]) + w16(sc.lab['s']); g[p + 4] = 0x90
            done.add(m); n += 1
    global N_SPIN; N_SPIN = n
    log.append('矢印の パネル：回りながら 運ぶ（turn_in）（%d こ、%s）' % (n, ' '.join('%d:%d' % k for k in keys)))
    return n


def giovanni(g, log, M, key):
    at = M[key]['attr']; sb = at['scbank']; o = fo(sb, at['events']) + 2
    o += 1 + 5 * g[o]; o += 1 + 8 * g[o]; o += 1 + 5 * g[o]; n = g[o]
    hits = []
    for i in range(n):
        ob = g[o + 1 + 13 * i:o + 14 + 13 * i]; p = fo(sb, r16(ob, 9))
        for q in range(p, p + 120):
            if g[q] == 0x49 and g[q + 1] == 0x6D and g[q + 3] == 0x33 and g[q + 6] == 0x6E and g[q + 8] == 0x90: hits.append(q)
    hits = sorted(set(hits)); assert len(hits) == 1, [hex(h) for h in hits]
    t = hits[0]; dis, fl, app = g[t + 2], r16(g, t + 4), g[t + 7]
    def b(base):
        s = S(base)
        s.L('s'); s.op('closetext'); s.op('special', (SPECIAL['FadeOutToBlack'],)); s.op('special', (SPECIAL['ReloadSpritesNoPalettes'],))
        s.op('disappear', dis); s.op('setevent', (fl,)); s.op('appear', app); s.op('pause', 15)
        s.op('special', (SPECIAL['FadeInFromBlack'],)); s.op('end')
        return s
    sc = put_nb(g, b)
    g[t:t + 9] = bytes([0x04, NB]) + w16(sc.lab['s']) + bytes(5)
    log.append('アジト B4F：サカキ 戦の あと 暗転して 消える（%02X:%04X）' % (NB, sc.lab['s']))
    # 手持ち：イワーク 25・サイホーン 24・ガルーラ 29 → ペルシアン 29
    pat = bytes([0x50, 0x00, 25, 0x5F, 24, 0x6F, 29, 0x73, 0xFF])
    hs = [m.start() for m in re.finditer(re.escape(pat), bytes(g))]; assert len(hs) == 1, hs
    g[hs[0] + 7] = 0x35
    log.append('アジトの サカキ：イワーク Lv25・サイホーン Lv24・ペルシアン Lv29（ピカチュウ版）')


# ---------------------------------------------------------------- トキワの 森（ピカチュウ版の 2人）
FOREST = 'G26_084'
PK_TEXTS = {
    0x619CC: bytes.fromhex('00c8b47fc8b44fb1c5c07f418590ae827fd3dfc3d9e657'),
    0x619E3: bytes.fromhex('00b3bf33bce2e3e7e658'),
    0x619ED: bytes.fromhex('00badec5c67fbb26bcc3d37f418590ae824f2ede2ede7fd0c2b6d7c5b2c955b7dfc47fbabac6ca7fb2c5b2c9d6e757'),
    0x61A1C: bytes.fromhex('00bbb2b7e2b3c97f5ddd7fd22bbd4f3eb8c67fb6c3d9b6c5e657'),
    0x61A36: bytes.fromhex('00567fbedfb6b84f86ad8f41e3b6d77fbf30c3c0c9c658'),
    0x61A4D: bytes.fromhex('00b6c0b8c37fbab329b77f33b7d94f93a5ab8da6dfc37fbbb2bab330d6e757'),
}
LASS, BUG = 0x19, 0x24
SPR_LASS, SPR_BUG = 0x24, 0x27        # クリスタル版の 番号（c2g で 金へ）
NEW_TR = [(LASS, SPR_LASS, 2, 41, 0x06, 0, [(6, 0x1D), (6, 0x20)], (0x619CC, 0x619E3, 0x619ED), 'サオリ'),
          (BUG, SPR_BUG, 13, 17, 0x09, 4, [(8, 0x0A), (8, 0x0B)], (0x61A1C, 0x61A36, 0x61A4D), 'ケンタ')]


def forest_setup(E, g, MOD, VAN):
    import gold_p10
    from trainers import merged
    L = merged(VAN, MOD, bytes(g[:0x200000]))
    pids = []
    for cls, spr, x, y, mv, sight, party, tx, nm in NEW_TR:
        data = enc(nm) + b'\x50\x00' + b''.join(bytes([lv, sp]) for lv, sp in party) + b'\xff'
        pids.append(len(L[cls - 1]) + 1 + sum(1 for c, _ in gold_p10.EXTRA if c == cls))
        gold_p10.EXTRA.append((cls, data))
    fls = [flag(), flag()]
    def f(E_, gb, alloc, grom, coords, objs, cbs):
        X = E_.X
        for k, (cls, spr, x, y, mv, sight, party, tx, nm) in enumerate(NEW_TR):
            seen, win, aft = (PK_TEXTS[o] for o in tx)
            body = bytearray(); a0 = alloc(len(seen) + len(win) + len(aft) + 8 + 12, gb)
            s_a = a0; body += seen; w_a = a0 + len(body); body += win; a_a = a0 + len(body); body += aft
            x_a = a0 + len(body); body += bytes([0x65, 0x47, 0x4C]) + w16(a_a) + bytes([0x53, 0x49, 0x90])
            t_a = a0 + len(body)
            body += w16(fls[k]) + bytes([cls, pids[k]]) + w16(s_a) + w16(w_a) + b'\0\0' + w16(x_a)
            grom[fo(gb, a0):fo(gb, a0) + len(body)] = body
            objs.append(bytearray([X.sprite(spr, FOREST), y + 4, x + 4, mv, 0, 0xFF, 0xFF, 0x02, sight]) + w16(t_a) + w16(fls[k]))
            LOG.append('トキワの森：%s (%d,%d) クラス %02X 番号 %d フラグ %03X（%02X:%04X）' % (nm, x, y, cls, pids[k], fls[k], gb, t_a))
    chain(FOREST, f)


# ---------------------------------------------------------------- そのほか（組んだ あと）
DOJO = 'FightingDojo'
POKEFAN_M, BLACK_BELT = 0x2D, 0x41
GYARADOS = 129
FW_GFX = 0x60
KIT_GYARADOS = '/tmp/kfx/gfxdata/follow/130_gyarados.2bpp'
GIFT_NICK = (0x31, 0x7D2F)
DEPT_ROOF_TS_TABLES = {0x1D: (5, 6, 9, 10), 0x2D: (13, 14), 0x31: (1, 2)}


def misc_apply(g, log, M, names):
    # かくとう道場
    at = M[names[DOJO]]['attr']; sb = at['scbank']; o = fo(sb, at['events']) + 2
    o += 1 + 5 * g[o]; o += 1 + 8 * g[o]; o += 1 + 5 * g[o]; n = g[o]; k = 0
    for i in range(n):
        p = o + 1 + 13 * i
        if g[p] == POKEFAN_M: g[p] = BLACK_BELT; k += 1
    assert k == 5, k
    log.append('かくとう道場：5人を SPRITE_BLACK_BELT に')
    # 旅館の こども：タイルセットの 色の 表（バンク 80）
    ts = M[(26, 125)]['ts']; TS = fo(g[0x2DB8 + 19], r16(g, 0x2DB9)); e = TS + 15 * ts
    pm = fo(0x80, r16(g, e + 13))
    nib = [(g[pm + i] >> (4 * h)) & 15 for i in range(0x80) for h in (0, 1)]
    assert [t for t, v in enumerate(nib) if v & 7 == 7] == [0x25, 0x35], [hex(t) for t, v in enumerate(nib) if v & 7 == 7]
    for t in (0x25, 0x35):
        q = pm + t // 2
        g[q] = (g[q] & 0xF0) | 4 if t % 2 == 0 else (g[q] & 0x0F) | 4 << 4
    log.append('旅館の ベンチの こども：タイル $25/$35 の 色 7（文章の 窓）→ 4（タイルセット %d、80:%04X）' % (ts, r16(g, e + 13)))
    # つれあるきの ギャラドス：正面（止まり・歩き）
    A = open(KIT_GYARADOS, 'rb').read(); assert len(A) == 384
    o = (FW_GFX + GYARADOS // 42) * 0x4000 + (GYARADOS % 42) * 384
    m = (FW_GFX + 7 + GYARADOS // 42) * 0x4000 + (GYARADOS % 42) * 384
    assert g[o + 64:o + 128] == A[64:128]
    for f_ in (0, 3):
        g[o + 64 * f_:o + 64 * (f_ + 1)] = A[64 * f_:64 * (f_ + 1)]
        g[m + 64 * f_:m + 64 * (f_ + 1)] = mask(bytes(A[64 * f_:64 * (f_ + 1)]))
    log.append('つれあるきの ギャラドス：正面の 絵（%02X:%04X）と 下の 白' % (o // 0x4000, 0x4000 + o % 0x4000))
    # もらった ポケモンの ニックネームの 問い
    o = fo(*GIFT_NICK)
    old = b'\x00' + enc('もらった　') + b'\x50\x01\x87\xcf\x00' + enc('に<LINE>ニックネームを　つけますか？') + b'\x57'
    assert bytes(g[o:o + len(old)]) == old, g[o:o + len(old)].hex(' ')
    new = b'\x01\x87\xcf\x00' + enc('に<LINE>ニックネームを　つけますか？') + b'\x57'
    g[o:o + len(old)] = new + bytes(len(old) - len(new))
    log.append('もらった ポケモンの ニックネームの 問い：「もらった」を 外した（31:7D2F）')
    # デパート 屋上の 机：天板の 中の 床の タイルを 茶の 色に（金の 屋上の タイルセットの 色の 表）
    roof_tables(g, log, M)


def roof_tables(g, log, M):
    """デパート 屋上（G26_131）の 机：中の マスが 床の タイル $37（パレット 6 の 青）→ $37 の 写しを 空きの $5A に 置いて
       茶（パレット 5）で 使う（ブロック $1D・$2D・$31）"""
    import gsclz, subprocess, tempfile
    def lz(data):
        with tempfile.TemporaryDirectory() as d:
            open(d + '/a', 'wb').write(data)
            subprocess.run([gold_tutor.PG + '/tools/lzcompress', d + '/a', d + '/b'], check=True, stdout=subprocess.DEVNULL)
            return open(d + '/b', 'rb').read()
    FLOOR1, TOP_TILE, TABLE_PAL = 0x37, 0x5A, 5
    CELLS = {0x1D: (5, 6, 9, 10), 0x2D: (13, 14), 0x31: (1, 2)}
    m = M[(26, 131)]; ts = m['ts']; TS = fo(g[0x2DB8 + 19], r16(g, 0x2DB9)); e = TS + 15 * ts
    gf = gsclz.unlz(g, fo(g[e], r16(g, e + 1))); gf = bytearray(gf[0] if isinstance(gf, tuple) else gf)
    assert len(gf) == 0x600 and not any(gf[16 * TOP_TILE:16 * TOP_TILE + 16])
    meta = fo(g[e + 3], r16(g, e + 4))
    gf[16 * TOP_TILE:16 * TOP_TILE + 16] = gf[16 * FLOOR1:16 * FLOOR1 + 16]
    for b, cells in CELLS.items():
        for c in cells:
            assert g[meta + 16 * b + c] == FLOOR1, (hex(b), c); g[meta + 16 * b + c] = TOP_TILE
    pm = fo(0x80, r16(g, e + 13)); q = pm + TOP_TILE // 2
    g[q] = (g[q] & 0xF0) | TABLE_PAL if TOP_TILE % 2 == 0 else (g[q] & 0x0F) | TABLE_PAL << 4
    data = lz(bytes(gf)); a = NBF[0]; o = fo(NB, a); assert a + len(data) <= 0x8000 and not any(g[o:o + len(data)])
    g[o:o + len(data)] = data; NBF[0] = a + len(data)
    g[e:e + 3] = bytes([NB]) + w16(a)
    log.append('デパート 屋上の 机：中の マスを タイル $%02X（$%02X の 写し、茶）に（タイルセット %d、絵 %02X:%04X）' % (TOP_TILE, FLOOR1, ts, NB, a))


def mask(d):
    """follow_gen.py の make_mask（1こま）：かこまれた 色 0 の 所を 色 1 に"""
    px = [[0] * 16 for _ in range(16)]
    for k, (ox, oy) in enumerate(((0, 0), (8, 0), (0, 8), (8, 8))):
        t = d[k * 16:k * 16 + 16]
        for y in range(8):
            for x in range(8): px[oy + y][ox + x] = ((t[y * 2] >> (7 - x)) & 1) | (((t[y * 2 + 1] >> (7 - x)) & 1) << 1)
    seen = set(); st = [(x, y) for x in range(16) for y in (0, 15)] + [(x, y) for y in range(16) for x in (0, 15)]
    st = [q for q in st if px[q[1]][q[0]] == 0]
    while st:
        x, y = st.pop()
        if (x, y) in seen: continue
        seen.add((x, y))
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if 0 <= a < 16 and 0 <= b < 16 and px[b][a] == 0 and (a, b) not in seen: st.append((a, b))
    mm = [[1 if (px[y][x] == 0 and (x, y) not in seen) else 0 for x in range(16)] for y in range(16)]
    out = bytearray()
    for (ox, oy) in ((0, 0), (8, 0), (0, 8), (8, 8)):
        for y in range(8):
            lo = 0
            for x in range(8): lo |= mm[oy + y][ox + x] << (7 - x)
            out += bytes([lo, 0])
    return bytes(out)


def apply(g, log):
    from redmap import port_maps
    import cmaps, maps as _maps
    M = port_maps(bytearray(g))
    names = {mm['name']: (mm['group'], mm['num']) for mm in cmaps.maplist(g, _maps.GMGP, 'pokegold')}
    log.extend(LOG)
    roof_apply(g, log, names)
    dept_hooks(g, log)
    spinners(g, log, M, [(26, 22), (26, 23), names['ViridianGym']])
    giovanni(g, log, M, (26, 24))
    misc_apply(g, log, M, names)


def setup(E, g, MOD, VAN):
    global NB
    NB = E.next_bank; E.next_bank += 1
    roof_setup()
    celadon_setup(MOD)
    dept_setup()
    hideout_setup()
    forest_setup(E, g, MOD, VAN)
    assert not P135, P135
    return NB
