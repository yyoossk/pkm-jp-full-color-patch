"""第142・143弾（報告の 直し、クリスタル版 Ver.1.4.12・1.4.13）を 金へ。apply(g, MOD, log)：組んだ あと（第141弾の あと）。
 金で 同じ ことが 起きた もの：
 ・22番道路の ゲートの 北の 確かめ：見張り (11,2) と 同じ 2行目（x 8〜10）に（gold_p139 の 座標イベント）。
 ・シルフカンパニー（MOD の マップ）：
   - 階段・エレベーター（一番上の 行の ワープ）の 当たりが 上向きの 出口マット（$78）で、北の 壁に 押した ときだけ 移った
     → 乗れば 移る 階段（$7A）。金の タイルセット 30（Facility）の ブロック 24・7C・7D、32（Interior）の 1D・1E（シルフ だけが 使う）。
   - 9階の 仮眠室：回復の 曲 → 白く なって もどる → 曲を もどす → 文（タワーの 結界と 同じ）。
   - 7階の シゲル：戦いの あと 歩いて 去ってから 消える（(3,2) は 赤と 同じ 道、(3,3) は 下2・右2）。通り道に 連れ歩きが いれば
     ボールに もどす（第139弾の 処理）。
   - 5階の ポケモン レポート：通信進化の 代わりに Lv37 で 進化する ことに 合う 文に。
   - 6階の 研究員（クラス 20 の 11番）の 名前 タケシ → タクヤ。
 ・かくとう道場の 師範の 負けた あとの セリフ：「ふたつとも もって いって くれい！」。
 ・タマムシの 池の 向こうの おじいさん：金の わざマシン41（かみなりパンチ）を 渡しながら タマゴうみの 説明を して いた
   → 渡さずに その場で タマゴうみを 教える（もらった 印 9C4 を 立てる。2回目からは 第66弾の 教え技の まま）。
 ・サファリゾーン（26:88・90・92・94）の 夜：ヘッダーの 色を「時間で かわる」に、第97弾（gold_fixes.fix97）の 朝・夜の 色で
   この 4つを 道路と して あつかい、土地の 絵（金 45）の 朝・夜の 色を 足す（トキワの 森は そのまま）。
 ・図鑑の 進化の ページ（追加機能の DI_ReadEvo を 呼ぶ 2か所）：ジョウトに 着く（$34C）まで 進化先が 152 以上の 進化を 出さない。
 ・連れ歩きの 後ろ・横の 絵を キットの 元の 絵から 作り直す（白目は 頭の 前半分 だけ、イシツブテ・ゴローン・ゴローニャの 白目、
   ポリゴンの 色1・2）。ポリゴン・ラプラスの 正面・手持ち・そらをとぶの アイコンを キットの 正面の 絵に。
 ・第143弾：ジョウトに 着く（$34C）まで 進化先が 152 以上の 進化を しない（EvolveAfterBattle の .proceed、10:646E）。
 ・第143弾：ゲームコーナーの 景品（金の わざマシンの 受付 8F:4869）を 赤と 同じ りゅうのいかり 3300（教える）・
   わざマシン15 はかいこうせん 5500・みがわり 7700（教える）に（教え技の 表に りゅうのいかり・みがわりを 足す：gold_tutor）。
 ・第143弾：なみのりの 絵を 青（OBJ パレット 1）に（_UpdateSprites の 01:599B、主人公で wPlayerState が 4 の とき）。
 金に 当てはまらない もの：かげぶんしん（金は 第128弾の たいあたりの 演出を 入れて いない）、トレーナーカードの カントーの
 バッジ 5・6（金は 第134弾で 入れかえて ある）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check'))
import c2g, gold_hfi, gold_tutor, gold_p135, gold_p138, gold_p139
from gold_p135 import S, fo, w16, r16, enc, T

NB = None
SPC = c2g.G['special']
W_GROUP, W_NUM, W_Y, W_X = 0xD9C6, 0xD9C7, 0xD9C8, 0xD9C9
EV_ARRIVED = 0x34C
FL_ARR, FL_ARR_MASK = 0xD7AA + (EV_ARRIVED >> 3), 1 << (EV_ARRIVED & 7)


def bank_tail(g, b):
    e = (b + 1) * 0x4000
    while e > b * 0x4000 and g[e - 1] == 0: e -= 1
    return e


def put_bank(g, b, data, gap=4):
    o = bank_tail(g, b) + gap; assert o + len(data) <= (b + 1) * 0x4000, ('あきが ない', hex(b), len(data))
    g[o:o + len(data)] = data; return 0x4000 + o % 0x4000


def find1(g, b, pat):
    s = b * 0x4000; i = g.find(pat, s, s + 0x4000)
    assert i >= 0 and g.find(pat, i + 1, s + 0x4000) < 0, (hex(b), pat.hex())
    return i


def put_s(g, build):
    """build(base) → S。NB の あきに 置く"""
    base = 0x4000 + (bank_tail(g, NB) + 4) % 0x4000 if bank_tail(g, NB) > NB * 0x4000 else 0x4000
    s = build(base); d = s.done(); o = fo(NB, base)
    assert base + len(d) <= 0x8000 and not any(g[o:o + len(d)]); g[o:o + len(d)] = d
    return s


# ---------------------------------------------------------------- シルフカンパニー
FACILITY, INTERIOR = 30, 32
COLL_CARPET_UP, COLL_STAIRCASE = 0x78, 0x7A
F9, F7, F5 = (26, 33), (26, 31), (26, 29)
RIVAL = 0x0A
U, D, L, R = 0x0D, 0x0C, 0x0E, 0x0F


def ts_coll(g, ts):
    t = fo(g[0x2DB8 + 19], r16(g, 0x2DB9)) + 15 * ts
    return fo(g[t + 6], r16(g, t + 7))


def silph_stairs(g, log):
    from redmap import port_maps
    M = port_maps(bytearray(g))
    n = 0
    for ts, blocks in ((FACILITY, (0x24, 0x7C, 0x7D)), (INTERIOR, (0x1D, 0x1E))):
        users = sorted(k for k, v in M.items() if v['ts'] == ts and any(b in bytes(v['blk']) for b in blocks))
        assert all(k == (25, 10) or (k[0] == 26 and 26 <= k[1] <= 36) for k in users), users
        co = ts_coll(g, ts)
        for b in blocks:
            q = co + 4 * b
            for k in range(4):
                if g[q + k] == COLL_CARPET_UP: g[q + k] = COLL_STAIRCASE; n += 1
    for k in [(25, 10)] + [(26, m) for m in range(26, 37)]:
        m = M[k]; co = ts_coll(g, m['ts'])
        for x, y, _ in m['warps']:
            if y: continue
            blk = m['blk'][(y // 2) * m['w'] + x // 2]
            assert g[co + 4 * blk + (y % 2) * 2 + x % 2] == COLL_STAIRCASE, (k, x, y, hex(blk))
    log.append('シルフカンパニーの 階段・エレベーター（一番上の 行）：出口マット $78 → 階段 $7A（%d マス）' % n)


def path(x, y, steps):
    t = []
    for d in steps:
        x += {R: 1, L: -1}.get(d, 0); y += {D: 1, U: -1}.get(d, 0)
        t.append((x, y))
    return t


def silph_nurse_rival(g, log):
    # 9F の 看護婦：faceplayer / opentext / writetext t1 / waitbutton / closetext / special HealParty / opentext / writetext t2 / ...
    e = gold_p139.events(g, F9); sb = e['sb']
    nurse = [o for o in e['objs'] if g[o] == 0x37]; assert len(nurse) == 1
    o = fo(sb, r16(g, nurse[0] + 9))
    assert g[o:o + 3] == bytes([0x6A, 0x47, 0x4C]) and g[o + 5:o + 10] == bytes([0x53, 0x49, 0x0F, SPC['HealParty'], 0]) \
        and g[o + 10:o + 12] == bytes([0x47, 0x4C]) and g[o + 14:o + 17] == bytes([0x53, 0x49, 0x90]), g[o:o + 17].hex()
    t2 = r16(g, o + 12)
    # 7F の シゲル：戦いの あと（... farwritetext / waitbutton / closetext / disappear 0A / setevent / playmapmusic / end）
    i = -1
    for b in range(0x80, 0xC0):
        s = b * 0x4000
        j = g.find(bytes([0x53, 0x49, 0x6D, RIVAL, 0x33]), s, s + 0x4000)
        while j >= 0:
            if g[j + 7:j + 9] == bytes([0x81, 0x90]) and g[j - 4] == 0x4B and g[j - 3] == sb: assert i < 0; i = j
            j = g.find(bytes([0x53, 0x49, 0x6D, RIVAL, 0x33]), j + 1, s + 0x4000)
    assert i > 0
    after = i + 2; tail = bytes(g[after:after + 7])
    nb9, nb8 = gold_p139.NB, gold_p138.NB
    upd2, on2, chk = gold_p139.HOLD['upd2'], gold_p139.HOLD['on2'], gold_p139.HOLD['chk']
    off = gold_p138.HEAL_LAB['off']

    def stub(tiles):
        l = gold_p139.put(g, b''.join(bytes([x + 4, y + 4]) for x, y in tiles) + b'\xff')
        return gold_p139.put(g, bytes([0x21]) + w16(l) + bytes([0xC3]) + w16(chk))
    WALK, RIGHT2 = [L, U, U, R, R, R, D], [D, D, R, R]
    sW = stub(path(3, 3, WALK)); sR = stub(path(3, 4, RIGHT2))

    def build(base):
        s = S(base)
        s.L('nurse')
        s.op('special', (SPC['HealParty'],)); s.raw(bytes([0x7E]) + w16(gold_p138.MUS_HEAL))
        s.op('special', (SPC['FadeOutToWhite'],)); s.op('pause', 16); s.op('special', (SPC['FadeInFromWhite'],))
        s.op('pause', 90); s.op('special', (SPC['RestartMapMusic'],))
        s.op('opentext'); s.raw(bytes([0x4B, sb]) + w16(t2)); s.op('waitbutton'); s.op('closetext'); s.op('end')
        k = [0]
        def ball(go):
            s.raw(bytes([0x0E, nb9]) + w16(on2))
            s.L('lp%d' % k[0]); s.op('pause', 1); s.raw(bytes([0x0E, nb9]) + w16(upd2)); s.op('iftrue', 'lp%d' % k[0])
            s.raw(bytes([0x0E, nb8]) + w16(off)); s.op('sjump', go); k[0] += 1
        s.L('rival'); s.op('readmem', (W_Y,)); s.op('ifequal', 3, 'r3')
        s.raw(bytes([0x0E, nb9]) + w16(sW)); s.op('iffalse', 'w2'); ball('w2')
        s.L('w2'); s.op('applymovement', RIVAL, 'mw'); s.op('sjump', 'gone')
        s.L('r3'); s.raw(bytes([0x0E, nb9]) + w16(sR)); s.op('iffalse', 'r4'); ball('r4')
        s.L('r4'); s.op('applymovement', RIVAL, 'mr')
        s.L('gone'); s.raw(tail)
        s.L('mw'); s.raw(bytes(WALK + [0x47]))
        s.L('mr'); s.raw(bytes(RIGHT2 + [0x47]))
        return s
    s = put_s(g, build)
    g[o + 7:o + 11] = bytes([0x04, NB]) + w16(s.lab['nurse'])
    g[after:after + 4] = bytes([0x04, NB]) + w16(s.lab['rival'])
    log.append('シルフカンパニー 9F の 看護婦：回復の 曲・白く なって もどる（%02X:%04X）、7F の シゲル：歩いて 去ってから 消える'
               '（連れ歩きが 通り道なら ボールへ、%02X:%04X、%X）' % (NB, s.lab['nurse'], NB, s.lab['rival'], after))


def silph_report(g, log):
    e = gold_p139.events(g, F5); sb = e['sb']
    key = enc('こうかん　ケーブルを　とおすと')
    hit = []
    for ob in e['objs']:
        p = fo(sb, r16(g, ob + 9))
        if g[p] not in (0x51, 0x52): continue
        t = r16(g, p + 1); q = fo(sb, t); end = g.index(0x57, q)
        if bytes(g[q:end]).find(key) >= 0: hit.append((ob, p, t, end - q))
    assert len(hit) == 1, hit
    ob, p, t, n = hit[0]
    assert g.count(bytes([g[p]]) + w16(t), sb * 0x4000, (sb + 1) * 0x4000) == 1
    new = T('<……>　ポケモン　レポートだ！<PARA>こうかん　ケーブルを　とおすと<LINE>しんかする　といわれた<CONT>ポケモン　4しゅるいが'
            '<CONT>レベル37で　しんか　する<CONT>ことが　わかった！')
    def build(base):
        s = S(base)
        s.L('sc'); s.op('opentext'); s.op('writetext', 'tx'); s.op('waitbutton'); s.op('closetext'); s.op('end')
        s.L('tx'); s.raw(new)
        return s
    s = put_s(g, build)
    q = fo(sb, t); g[q:q + 4] = bytes([0x04, NB]) + w16(s.lab['sc'])
    g[ob + 9:ob + 11] = w16(t)
    log.append('シルフカンパニー 5F の ポケモン レポート：Lv37 で 進化する 文（%02X:%04X）' % (NB, s.lab['sc']))


def silph_scientist(g, log):
    from trainers import groups
    import __main__; TB = __main__.TB
    ptrs, G = groups(bytes(g), TB, 0x595C, 79, stops=(0x5511, 0x8000))
    e = G[19][10]; assert e[:e.index(0x50) + 1] == enc('タケシ') + b'\x50', e.hex()
    s = TB * 0x4000; i = g.find(e, s, s + 0x4000); assert i >= 0 and g.find(e, i + 1, s + 0x4000) < 0
    new = enc('タクヤ') + b'\x50'; assert len(new) == e.index(0x50) + 1
    g[i:i + len(new)] = new
    log.append('シルフカンパニー 6F の 研究員（クラス 20 の 11番）：タケシ → タクヤ（%02X:%04X）' % (TB, 0x4000 + i % 0x4000))


# ---------------------------------------------------------------- 道場・タマムシの おじいさん
def dojo_text(g, log):
    old = enc('どうか！<LINE>すきな　ほうを　えらんで　くれい！') + b'\x57'
    i = g.find(old); assert i > 0 and g.find(old, i + 1) < 0
    new = enc('ふたつとも<LINE>もって　いって　くれい！') + b'\x57'
    assert len(new) <= len(old)
    g[i:i + len(old)] = new + b'\x50' * (len(old) - len(new))
    log.append('かくとう道場の 師範：「ふたつとも もって いって くれい！」（%02X:%04X）' % (i // 0x4000, 0x4000 + i % 0x4000))


FL_TM41 = 0x09C4


def old_man(g, log):
    pat = bytes([0x31]) + w16(FL_TM41) + bytes([0x08])
    hits = []
    i = g.find(pat)
    while i >= 0:
        if g[i + 6:i + 9] == bytes([0x6A, 0x47, 0x4C]): hits.append(i)
        i = g.find(pat, i + 1)
    assert len(hits) == 1, hits
    h = hits[0]; hb = h // 0x4000; cont = 0x4000 + h % 0x4000 + 6     # 「まだ」以外（もらった あと）は もとの つづきへ
    nb, sym = gold_tutor.TUTOR
    MV = gold_p135.MV
    def build(base):
        s = S(base)
        s.L('om'); s.op('checkevent', (FL_TM41,)); s.op('iffalse', 'first'); s.far(hb, cont)
        s.L('first'); s.op('faceplayer'); s.op('opentext'); s.op('writetext', 'a'); s.op('setevent', (FL_TM41,))
        s.op('writetext', 'q'); s.op('yesorno'); s.op('iffalse', 'no')
        s.tutor(MV['SOFTBOILED'], 'ok')
        s.L('no'); s.op('writetext', 'later'); s.op('waitbutton'); s.op('closetext'); s.op('end')
        s.L('ok'); s.op('writetext', 'okt'); s.op('waitbutton'); s.op('closetext'); s.op('end')
        s.L('a'); s.raw(T('やあ　やあ！<PARA>わたしは　いつも　きみが<LINE>そこを　とおるのを　みてたが<CONT>やっと　あう　ことが　できた！'
                          '<PARA>それでは　とっておきの<LINE>わざを　きみに　おしえよう！<PARA>その　わざは<LINE>タマゴうみ　である！'
                          '<PARA>これを　つかえる　ポケモンは<LINE>1しゅるい　だけ　である！<PARA>そういう　ポケモンは<LINE>ラッキー　である！'))
        s.L('q'); s.raw(T('タマゴうみを<LINE>おぼえさせるかね？'))
        s.L('okt'); s.raw(T('うむ！<LINE>たいせつに　つかうのだぞ！'))
        s.L('later'); s.raw(T('そうか<……><PARA>おぼえさせたく　なったら<LINE>いつでも　はなしかけてね！'))
        return s
    s = put_s(g, build)
    g[h:h + 4] = bytes([0x04, NB]) + w16(s.lab['om']); g[h + 4:h + 6] = b'\x90\x90'
    log.append('タマムシの おじいさん：わざマシンを 渡さず タマゴうみを 教える（%02X:%04X、%02X:%04X）'
               % (NB, s.lab['om'], hb, 0x4000 + h % 0x4000))


# ---------------------------------------------------------------- サファリゾーンの 夜
SAFARI = [(26, 88), (26, 90), (26, 92), (26, 94)]
DAY = [[(27, 31, 27), (21, 21, 21), (13, 13, 13), (7, 7, 7)], [(27, 31, 27), (31, 19, 24), (30, 10, 6), (7, 7, 7)],
       [(22, 31, 10), (12, 25, 1), (5, 14, 0), (7, 7, 7)], [(31, 31, 31), (8, 12, 31), (1, 4, 31), (7, 7, 7)],
       [(27, 31, 27), (31, 31, 7), (31, 16, 1), (7, 7, 7)], [(27, 31, 27), (24, 18, 7), (20, 15, 3), (7, 7, 7)],
       [(27, 31, 27), (15, 31, 31), (5, 17, 31), (7, 7, 7)]]
NITE = [[(15, 14, 24), (11, 11, 19), (7, 7, 12), (0, 0, 0)], [(15, 14, 24), (14, 7, 17), (13, 0, 8), (0, 0, 0)],
        [(15, 14, 24), (8, 13, 19), (0, 11, 13), (0, 0, 0)], [(15, 14, 24), (5, 5, 17), (3, 3, 10), (0, 0, 0)],
        [(30, 30, 11), (16, 14, 18), (16, 14, 10), (0, 0, 0)], [(15, 14, 24), (12, 9, 15), (8, 4, 5), (0, 0, 0)],
        [(15, 14, 24), (13, 12, 23), (11, 9, 20), (0, 0, 0)]]
FIT = ((0.32, 0.209, 0.102, -1.722), (-0.146, 0.567, -0.021, 0.541), (-0.086, 0.679, 0.192, 1.121))
def unpack(c): return (c & 31, (c >> 5) & 31, c >> 10)
def pack(t): return t[0] | t[1] << 5 | t[2] << 10
def night(pi, ci, col):
    if col == (7, 7, 7) and ci == 3: return (0, 0, 0)
    if pi < 7 and DAY[pi][ci] == col: return NITE[pi][ci]
    if ci == 0 and col == (27, 31, 27): return (15, 14, 24)
    return tuple(max(0, min(31, round(a * col[0] + b * col[1] + c * col[2] + d))) for a, b, c, d in FIT)
def morning(pi, ci, col): return (28, 31, 16) if col == (27, 31, 27) else col


def safari_night(g, M, log):
    from redmap import port_maps
    PM = port_maps(bytearray(g))
    ts = {PM[k]['ts'] for k in SAFARI}; assert ts == {45}, ts
    for k in SAFARI:
        h = PM[k]['hdr']; assert g[h + 2] == 0x06 and g[h + 7] & 0x0F == 0x01, (k, g[h:h + 9].hex())
        g[h + 7] &= 0xF0
    # 第97弾の 色の 処理（7E）：はじめの ld a,[wTileset]（外の タイルセットか）と ld a,[wEnvironment]（町・道路か）
    W_ENV, W_TS = 0xD075, 0xD074
    b7 = gold_hfi.EB * 0x4000
    k = g.find(bytes([0xFA, W_ENV & 0xFF, W_ENV >> 8, 0x3D, 0xFE, 0x02, 0xD0]), b7, b7 + 0x4000); assert k > 0
    j = g.find(bytes([0xFA, W_TS & 0xFF, W_TS >> 8, 0x47, 0x21]), k, k + 0x40); assert j > 0
    tab = fo(gold_hfi.EB, r16(g, j + 5))
    p = g.rfind(bytes([0xFA, W_TS & 0xFF, W_TS >> 8, 0xFE]), b7, k); assert 0 < k - p < 0x60
    outs = g[p + 4]
    q = g.find(bytes([0x3E]), k, k + 0x60)
    while not (g[q + 2] == 0xCD and r16(g, q + 3) == 0x0DB6): q = g.find(bytes([0x3E]), q + 1, k + 0x60)
    DB = g[q + 1]
    ents = []; t = tab
    while g[t] != 0xFF: ents.append(bytes(g[t:t + 5])); t += 5
    assert not any(e[0] == 45 for e in ents)
    # 土地の 絵（MOD の タイルセット $31）の 昼の 色：MOD の 6A の 表から
    mt = fo(0x6A, 0x6F2B); day = None
    while M[mt] != 0xFF:
        if M[mt] == 0x31: day = fo(0x6A, r16(M, mt + 1))
        mt += 3
    assert day
    cols = [unpack(r16(M, day + 2 * i)) for i in range(28)]
    sets = [b''.join(w16(pack(fn(i // 4, i % 4, c))) for i, c in enumerate(cols)) for fn in (morning, night)]
    am = put_bank(g, DB, sets[0]); an = put_bank(g, DB, sets[1])
    newtab = b''.join(ents) + bytes([45]) + w16(am) + w16(an) + b'\xff'
    ta = gold_hfi.put(g, newtab)
    # z ＝ サファリの 4つ（26:88・90・92・94）
    isf = gold_hfi.put(g, bytes([0xFA]) + w16(W_GROUP) + bytes([0xFE, 26, 0xC0, 0xFA]) + w16(W_NUM) +
                       bytes([0xD6, 88, 0x38, 0x07, 0xFE, 7, 0x30, 0x03, 0xE6, 0x01, 0xC9, 0xF6, 0x01, 0xC9]))
    h_ts = gold_hfi.put(g, bytes([0xCD]) + w16(isf) + bytes([0x20, 0x03, 0x3E, outs, 0xC9, 0xFA]) + w16(W_TS) + b'\xc9')
    h_env = gold_hfi.put(g, bytes([0xCD]) + w16(isf) + bytes([0x20, 0x03, 0x3E, 0x02, 0xC9, 0xFA]) + w16(W_ENV) + b'\xc9')
    g[p:p + 3] = bytes([0xCD]) + w16(h_ts)
    g[k:k + 3] = bytes([0xCD]) + w16(h_env)
    g[j + 5:j + 7] = w16(ta)
    log.append('サファリゾーン 26:88・90・92・94：時間で かわる 色、朝・夜の 色（タイルセット 45、%02X:%04X/%04X、表 7E:%04X）'
               % (DB, am, an, ta))


# ---------------------------------------------------------------- 図鑑の 進化・進化
DIB = 0x49
DI_TMP5 = 0xCF9E + 5


def dex_evo(g, log):
    sym = {}
    for l in open('/home/claude/work/ref/kin64.sym'):
        a, _, n = l.strip().partition(' ')
        if a[:3] == '49:': sym[n] = int(a[3:], 16)
    re_ = sym['DI_ReadEvo']
    callers = [i for i in range(fo(DIB, 0x4000), fo(DIB, 0x8000) - 3) if g[i:i + 3] == b'\xcd' + w16(re_)]
    assert len(callers) == 2, callers
    chk = put_bank(g, NB, b'\x79\xa7\x20\x03\xf6\x01\xc9'                     # ld a,c / and a / jr nz / or 1 / ret
                   + b'\xfa' + w16(DI_TMP5) + b'\xfe\x98\x38\x07'
                   + b'\xfa' + w16(FL_ARR) + bytes([0xE6, FL_ARR_MASK]) + b'\xc8'
                   + b'\x79\xa7\xc9')
    st = 0x4000 + (bank_tail(g, DIB) + 2) % 0x4000
    stub = b'\xcd' + w16(re_) + b'\xe5\x4f' + bytes([0x3E, NB, 0x21]) + w16(chk) + b'\xcf\xe1\x79'
    stub += b'\x28' + bytes([(-(len(stub) + 2)) & 0xFF]) + b'\xc9'
    assert put_bank(g, DIB, stub, 2) == st
    for c in callers: g[c + 1:c + 3] = w16(st)
    log.append('図鑑の 進化：ジョウトに 着く まで 第二世代への 進化を 出さない（%02X:%04X、%02X:%04X）' % (DIB, st, NB, chk))


PROCEED, DONT3 = 0x646E, 0x6564


def evolve(g, log):
    o = fo(0x10, PROCEED)
    assert g[o:o + 13] == bytes.fromhex('fa24d0ea3ad03e01ea46d1e57e'), g[o:o + 13].hex()
    assert g[fo(0x10, DONT3):fo(0x10, DONT3) + 2] == b'\x23\xc3'
    body = gold_hfi.put(g, bytes([0x7E, 0xFE, 152, 0x38, 0x06, 0xFA]) + w16(FL_ARR) + bytes([0xE6, FL_ARR_MASK, 0xC8]) +
                        bytes([0xFA, 0x24, 0xD0, 0xEA, 0x3A, 0xD0, 0x3E, 0x01, 0xEA, 0x46, 0xD1, 0xB7, 0xC9]))
    g[o:o + 11] = bytes([0xCD]) + w16(gold_hfi.HFI) + w16(body) + bytes([0xCA]) + w16(DONT3) + b'\0\0\0'
    log.append('進化：ジョウトに 着く まで 進化先が 152 以上の 進化を しない（10:%04X → 7E:%04X）' % (PROCEED, body))


# ---------------------------------------------------------------- なみのりの 絵
SURF_SITE = 0x598C
W_PLAYER_STRUCT, W_PLAYER_STATE = 0xD1F0, 0xD675


def surf(g, log):
    want = bytes.fromhex('21060009577ee607b257cdc87f000000000000')
    assert g[SURF_SITE:SURF_SITE + len(want)] == want, g[SURF_SITE:SURF_SITE + len(want)].hex()
    a = put_bank(g, NB, bytes([0x78, 0xFE, W_PLAYER_STRUCT >> 8, 0xC0, 0x79, 0xFE, W_PLAYER_STRUCT & 0xFF, 0xC0,
                               0xFA]) + w16(W_PLAYER_STATE) + bytes([0xFE, 4, 0xC0, 0x7A, 0xE6, 0xF8, 0xF6, 1, 0x57, 0xC9]))
    p = SURF_SITE + 13
    g[p:p + 6] = bytes([0x3E, NB, 0x21]) + w16(a) + b'\xcf'
    log.append('なみのりの 絵：wPlayerState が 4 の とき OBJ パレット 1（01:%04X → %02X:%04X）' % (p, NB, a))


# ---------------------------------------------------------------- ゲームコーナーの 景品
PB = 0x8F
VENDOR = 0x4869
INTRO, ASK, NO_CASE, CANCEL, ASKBUY, NOT_ENOUGH, NO_ROOM, HERE = 0x4836, 0x482B, 0x47AB, 0x47C4, 0x47EE, 0x4819, 0x4802, 0x47E5
TM15 = 0xCE
PRIZES = (('teach', 'DRAGON_RAGE', 'りゅうのいかり', 3300), ('give', TM15, 'わざマシン15', 5500), ('teach', 'SUBSTITUTE', 'みがわり', 7700))


def prizes(g, log):
    v = fo(PB, VENDOR)
    assert g[v:v + 16] == bytes.fromhex('6a474c36485321360 8ab474c2b480f4e'.replace(' ', '')), g[v:v + 16].hex()
    assert g[fo(PB, ASKBUY):fo(PB, ASKBUY) + 6] == bytes([0x4C, 0xF3, 0x47, 0x4E, 0x90, 0x00])
    nb, sym = gold_tutor.TUTOR; MV = gold_p135.MV
    items = [nm + '　' * (7 - len(nm)) + '　' + str(c) for _, _, nm, c in PRIZES] + ['やめる']
    width = max(len(enc(s)) for s in items) + 2
    def build(base):
        s = S(base)
        def far(op, a): s.raw(bytes([op, PB]) + w16(a))
        s.L('v'); s.op('faceplayer'); s.op('opentext'); far(0x4B, INTRO); s.op('waitbutton')
        s.op('checkitem', 0x36); s.op('iftrue', 'ask'); far(0x04, NO_CASE)
        s.L('ask'); far(0x4B, ASK)
        s.L('loop'); s.op('special', (SPC['DisplayCoinCaseBalance'],))
        s.op('loadmenu', 'mh'); s.op('verticalmenu'); s.op('closewindow')
        for i in range(3): s.op('ifequal', i + 1, 'p%d' % i)
        far(0x04, CANCEL)
        for i, (kind, what, nm, coins) in enumerate(PRIZES):
            s.L('p%d' % i); s.raw(bytes([0x27]) + w16(coins)); s.op('ifequal', 2, 'ne')
            if kind == 'give':
                s.raw(bytes([0x41, what, 0x00])); far(0x01, ASKBUY); s.op('iffalse', 'cn')
                s.raw(bytes([0x1F, what, 0x01])); s.op('iffalse', 'nr')
                s.raw(bytes([0x26]) + w16(coins))
                s.op('waitsfx'); s.raw(bytes([0x84, 0x22, 0x00])); far(0x4B, HERE); s.op('waitbutton'); s.op('sjump', 'loop')
            else:
                s.op('writetext', 'q%d' % i); s.op('yesorno'); s.op('iffalse', 'cn')
                s.op('setval', MV[what]); s.op('callasm', nb, (sym['Tutor'],)); s.op('ifnotequal', 0, 'cn')
                s.raw(bytes([0x26]) + w16(coins))
                s.op('waitsfx'); s.raw(bytes([0x84, 0x22, 0x00])); s.op('writetext', 'thx'); s.op('waitbutton'); s.op('sjump', 'loop')
        s.L('ne'); far(0x04, NOT_ENOUGH)
        s.L('nr'); far(0x04, NO_ROOM)
        s.L('cn'); far(0x04, CANCEL)
        s.L('mh'); s.raw(bytes([0x40, 0x02, 0x00, 0x0B, width])); s.fix.append((len(s.b), 'md')); s.raw(b'\0\0\x01')
        s.L('md'); s.raw(bytes([0x80, len(items)]) + b''.join(enc(x) + b'\x50' for x in items))
        for i, (kind, what, nm, coins) in enumerate(PRIZES):
            if kind == 'teach': s.L('q%d' % i); s.raw(T('%sを　%dまいで<LINE>おしえて　もらいますか？' % (nm, coins)))
        s.L('thx'); s.raw(T('まいど　ありがとう<LINE>ございます！'))
        return s
    s = put_s(g, build)
    g[v:v + 4] = bytes([0x04, NB]) + w16(s.lab['v'])
    log.append('ゲームコーナーの 景品：りゅうのいかり 3300（教える）・わざマシン15 5500・みがわり 7700（教える）（%02X:%04X）' % (NB, s.lab['v']))


# ---------------------------------------------------------------- 連れ歩きの 絵・アイコン
FW_GFX, FW_MASK, MINI_BANK = 0x60, 0x67, 0x40
KIT = '/tmp/kfx/gfxdata/follow'
NEW_FRONT = (130, 131, 137)
BACK_MODE = {137: 'swap'}
EYES_IN_BODY_COLOR = (74, 75, 76)


def icons(g, log):
    import csv
    import kit_p137_icons as P
    Tt = 64
    rows = list(csv.reader(open(os.path.join(KIT, '一覧.csv'), encoding='utf-8-sig')))[1:]
    by = {r[0]: r[1] for r in rows}

    def eyes(px):
        res = []
        for c in P.comps(px, 1):
            if len(c) > 2 or max(y for x, y in c) >= 10 or max(x for x, y in c) >= 9: continue
            nb_ = set()
            for x, y in c:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = x + dx, y + dy
                    if 0 <= a < 16 and 0 <= b < 16: nb_.add(px[b][a])
            if 3 in nb_ and 2 in nb_: res += c
        return res

    def eyes2(px):
        res = []
        for c in P.comps(px, 2):
            if len(c) > 2 or max(y for x, y in c) >= 12 or max(x for x, y in c) >= 9: continue
            nb_ = set()
            for x, y in c:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = x + dx, y + dy
                    if 0 <= a < 16 and 0 <= b < 16 and (a, b) not in c: nb_.add(px[b][a])
            if nb_ == {1, 3}: res += c
        return res

    def enclosed(px):
        out = P.outside(px)
        return [[1 if px[y][x] == 0 and (x, y) not in out else 0 for x in range(16)] for y in range(16)]

    eyed = []; gapped = []
    for sp in range(1, 252):
        idx = sp - 1
        o = (FW_GFX + idx // 42) * 0x4000 + (idx % 42) * 384
        m = (FW_MASK + idx // 42) * 0x4000 + (idx % 42) * 384
        A = open(os.path.join(KIT, by['%03d' % sp] + '.2bpp'), 'rb').read(); assert len(A) == 384
        kit = [P.unpack(A[f * Tt:(f + 1) * Tt]) for f in range(6)]
        mi = (MINI_BANK + sp // 128) * 0x4000 + (sp % 128) * 128
        for f in ((0, 1, 2, 3, 4, 5) if sp in NEW_FRONT else (1, 2, 4, 5)):
            px = [row[:] for row in kit[f]]
            wh = [[0] * 16 for _ in range(16)]
            if f not in (0, 3) and BACK_MODE.get(sp) == 'swap':
                for y in range(16):
                    for x in range(16):
                        if px[y][x] in (1, 2): px[y][x] = 3 - px[y][x]
            if f in (2, 5):
                e = eyes(px) + (eyes2(px) if sp in EYES_IN_BODY_COLOR else [])
                for x, y in e: px[y][x] = 0; wh[y][x] = 1
                if e and sp not in eyed: eyed.append(sp)
            mk = enclosed(px)
            q = [[1 if wh[y][x] else px[y][x] for x in range(16)] for y in range(16)]
            out = P.outside(q)
            for c in P.comps(q, 0, out):
                if len(c) >= P.BIG:
                    for x, y in c: mk[y][x] = 0
                    if sp not in gapped: gapped.append(sp)
            for y in range(16):
                for x in range(16):
                    if wh[y][x]: mk[y][x] = 1
            g[o + f * Tt:o + (f + 1) * Tt] = P.pack(px)
            g[m + f * Tt:m + (f + 1) * Tt] = P.pack([[c & 1 for c in row] for row in mk])
        if sp in NEW_FRONT:
            g[mi:mi + Tt] = g[o:o + Tt]; g[mi + Tt:mi + 2 * Tt] = g[o + 3 * Tt:o + 4 * Tt]
    log.append('連れ歩きの 後ろ・横の 絵を キットから 作り直し（白目は 頭の 前半分 だけ %d しゅるい、すきま：%s、ポリゴンの 色）、'
               'ポリゴン・ラプラス（ギャラドス）の 正面と 手持ちの アイコン ＝ キットの 正面' % (len(eyed), ' '.join(map(str, gapped))))


def setup(E):
    global NB
    NB = E.next_bank; E.next_bank += 1
    return NB


def apply(g, M, log):
    silph_stairs(g, log)
    silph_nurse_rival(g, log)
    silph_report(g, log)
    silph_scientist(g, log)
    dojo_text(g, log)
    old_man(g, log)
    safari_night(g, M, log)
    dex_evo(g, log)
    evolve(g, log)
    surf(g, log)
    prizes(g, log)
    icons(g, log)
