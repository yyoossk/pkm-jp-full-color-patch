"""第145〜147弾（報告の 直し、クリスタル版 Ver.1.4.15〜1.4.17）を 金へ。setup(E)：gold_p144 の あと。apply(g, log)：組んだ あと。
 金で 同じ ことが 起きた もの（MOD の カントーは 赤の マップなので、金の もとの マップに いた 人が いない）：
 ・第145弾
   - ニビシティの ぎんいろのはねの おじいさん（金の もとの スクリプト 35:5C8B）：赤の ニビ (18,27) に、ジョウトの 四天王に
     勝つ（$44）まで かくす（マップの OBJECTS コールバック、前からの コールバックへ 続ける）。
   - グレンジムの カツラ（A5:505B）：「もう 勝った」の 飛び先を、$44 の あとは 再戦（97 の 再戦の かたまりの 写し、
     いいえ／勝つ 前は 赤の 文 A5:5207）。再戦の 最初の 文から「しまの かざんが ふんかして ジムは ここに うつったんじゃ」を 消す。
   - 23番道路の クリムゾンバッジの 係（91:499E・91:4C26 → 97:4403）：バッジが あると 再戦の かたまり（97:440D）へ
     行って いた → 通れる 所（97:44E4 → 91:4A0A）へ。
 ・第146弾：ジョウトに 着く（$34C）まで かくす 8人（金の もとの スクリプトへ 遠く ジャンプ。交換 4〜6 は 第123弾の 表）：
   シルフ 1F の 社員（アップグレード 29:791E）、ニビの ポケモンセンターの 交換 4、14番道路の 交換 5、10番道路の
   ポケモンセンターの 交換 6、クチバの マックスアップの 人（35:6E3E）、育て屋の きよめのおふだの おばあさん（29:7F3B）、
   2番道路の 家の きんのたまの 人（26:7D4E）、タマムシマンション 屋上の 家の わざマシン03の 人（27:6D48）。
   ポケモン大好きクラブの 会長：ジョウトに 着いた あとは 新しい 最初の 文 → 金の ギャロップの 話と ふしぎなアメ（2C:5B99）。
 ・第147弾：10番道路の ポケモンセンター (8,4) の 発電所の 所長（$0CD の あと、わざマシン07）、トキワの ポケモンセンター (8,4) の
   トレーナーハウスの 受付（$44 の あと、1日1回、CAL 3）、タマムシの 食堂の たべのこし (6,1)、25番道路の ケビン (37,8)
   （$34C の あと、きんのたま → 金の ケビンの 文と 勝負 2F:6777）。トレーナーの 名前（0E:5918 GetTrainerName）は
   ふしぎなおくりものの 名前を CAL 2 だけ 読む（まっさらの セーブで CAL 3 が「9999…」に なる のは 金も 同じ）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c2g, gold_p135
from gold_p135 import S, T, fo, w16, r16, chain, chain_bgs

gold_p135.OP.update(verbosegiveitem=0x9D, setflag=0x35, winlosstext=0x63, loadtrainer=0x5D, startbattle=0x5E,
                    reloadmapafterbattle=0x5F, trade=0x95)
NB = None
NBF = [0x4000]
LOG = []
EV = c2g.G['event']
H_WING, H_JOHTO, H_MANAGER, H_RECEPT = c2g.EV_P145
EV_BEAT_E4, EV_ARRIVED = 0x44, 0x34C
EV_POWER = EV['EVENT_RESTORED_POWER_TO_KANTO']
EV_TM07 = EV['EVENT_GOT_TM07_ZAP_CANNON']
EV_LEFTOVERS = EV['EVENT_FOUND_LEFTOVERS_IN_CELADON_CAFE']
EV_NUGGET_BRIDGE = EV['EVENT_CLEARED_NUGGET_BRIDGE']
EV_BEAT_KEVIN = EV['EVENT_BEAT_COOLTRAINERM_KEVIN']
ENGINE_TRAINER_HALL = c2g.G['engine']['ENGINE_FOUGHT_IN_TRAINER_HALL_TODAY']
CAL, CAL3 = 0x0C, 3
TM07, LEFTOVERS, NUGGET = 0xC6, 0x92, 0x24
CB_OBJECTS = 2

M_INTRO = T('わしは　カントーの　でんきを<LINE>まもる　はつでんしょの<CONT>しょちょう　じゃ！'
            '<PARA>きみが　ジョウトの<LINE>チャンピオンの<CONT><PLAYER>くん　か！'
            '<PARA>ジョウトとの　あいだに<LINE>リニアが　はしるように<CONT>なってな'
            '<PARA>はつでんしょも<LINE>フル　かいてん！<CONT>わしは　きげんが　いいんじゃ！'
            '<PARA>そうじゃ！<LINE>きみに　これを　やろう！')
M_TM07 = T('わざマシン07は<LINE>でんじほう！<CONT>あたると　かならず　まひする<CONT>でんきの　わざ　じゃ！'
           '<PARA>めいちゅうは　ひくいが<LINE>いりょくは<CONT>ばつぐん　じゃぞ！')
M_AFTER = T('はつでんしょが<LINE>うごいて　いれば<CONT>カントーは　あんしん　じゃ！')
R_INTRO = T('ここは　トレーナーハウスの<LINE>うけつけ　です！'
            '<PARA>つよい　トレーナーと<LINE>1にち　1かい<CONT>しょうぶ　できますよ！')
R_NAME = T('きょうの　あいては<LINE>とても　つよい　トレーナー！<CONT>しょうぶ　しますか？')
R_GO = T('それでは　はじめましょう！')
R_NO = T('また　きて　くださいね！')
R_DONE = T('きょうの　しょうぶは<LINE>もう　おわりました！<CONT>また　あした　どうぞ！')
K_NUGGET = T('ゴールデンブリッジを<LINE>わたりきったね！'
             '<PARA>むかしは　ロケットだんが<LINE>ここで　ほうびを<CONT>くばって　いたらしいけど<……>'
             '<PARA>いまは　ぼくが　かわりに<LINE>わたして　いるんだ！')
FAN_INTRO = T('おお　<PLAYER>くん！<LINE>ひさしぶり　じゃのう！<PARA>3ねん　たっても<LINE>わしの　<POKEMON>あいは<CONT>'
              'かわっとらんぞ！<PARA>きみは　また　わしの<LINE><POKEMON>　じまんを<CONT>ききに　きたの　かね？')

# 金の もとの スクリプト（組んだ ROM でも 金の ROM と 同じ 中身：apply で 確かめる）
G_WING = (0x35, 0x5C8B, '6a4718'),
G_SCRIPTS = {'wing': (0x35, 0x5C8B, '6a471809a95c317900'), 'upgrade': (0x29, 0x791E, '6a4731de0009'),
             'hpup': (0x35, 0x6E3E, '6a4731e20009'), 'cleanse': (0x29, 0x7F3B, '6a4731db0009'),
             'nugget': (0x26, 0x7D4E, '6a4731c80009'), 'tm03': (0x27, 0x6D48, '6a4731da0009'),
             'kevin': (0x2F, 0x675C, '6a4731580509'), 'chair': (0x2C, 0x5B99, '6a4731d40009c55b')}
KEVIN_SEEN, KEVIN_AFTER, KEVIN_NOROOM = 0x6777, 0x678A, 0x678E
CHAIR_CHECKS, CHAIR_YESNO = 0x5B9B, 0x5BAA
TH_BEATEN = (0x26, 0x7B4B)


def put_nb(g, build):
    a = NBF[0]; sc = build(a); data = sc.done(); assert a + len(data) <= 0x8000, 'バンクが あふれた'
    o = fo(NB, a); assert not any(g[o:o + len(data)]); g[o:o + len(data)] = data; NBF[0] = a + len(data); return sc


def text_at(g, b, a):
    o = fo(b, a); e = g.index(0x57, o); return bytes(g[o:e + 1])


# ---------------------------------------------------------------- 人を 足す（マップごと）
# マップ → [(名前, 人の 絵（クリスタルの 番号、c2g で 金へ）, x, y, 動き, 範囲, 色|種類, 作り方, (出す 印, かくす 印))]
def far_to(key):
    def b(s, g):
        bk, ad, _ = G_SCRIPTS[key]; s.far(bk, ad)
    return b


def trade(n):
    def b(s, g):
        s.op('faceplayer'); s.op('opentext'); s.op('trade', n); s.op('waitbutton'); s.op('closetext'); s.op('end')
    return b


def manager(s, g):
    s.op('faceplayer'); s.op('opentext'); s.op('checkevent', (EV_TM07,)); s.op('iftrue', 'm_after')
    s.op('writetext', 'm_intro'); s.op('promptbutton'); s.op('verbosegiveitem', TM07, 1); s.op('iffalse', 'm_end')
    s.op('setevent', (EV_TM07,)); s.op('writetext', 'm_tm'); s.op('waitbutton'); s.op('closetext'); s.op('end')
    s.L('m_after'); s.op('writetext', 'm_aft'); s.op('waitbutton')
    s.L('m_end'); s.op('closetext'); s.op('end')
    s.L('m_intro'); s.raw(M_INTRO); s.L('m_tm'); s.raw(M_TM07); s.L('m_aft'); s.raw(M_AFTER)


def receptionist(s, g):
    s.op('faceplayer'); s.op('opentext'); s.op('checkflag', (ENGINE_TRAINER_HALL,)); s.op('iftrue', 'r_done')
    s.op('writetext', 'r_intro'); s.op('promptbutton')
    s.op('writetext', 'r_nm'); s.op('yesorno'); s.op('iffalse', 'r_no')
    s.op('setflag', (ENGINE_TRAINER_HALL,)); s.op('writetext', 'r_go'); s.op('waitbutton'); s.op('closetext')
    s.op('winlosstext', 'r_beaten', (0,)); s.op('loadtrainer', CAL, CAL3); s.op('startbattle'); s.op('reloadmapafterbattle'); s.op('end')
    s.L('r_no'); s.op('writetext', 'r_n'); s.op('waitbutton'); s.op('closetext'); s.op('end')
    s.L('r_done'); s.op('writetext', 'r_dn'); s.op('waitbutton'); s.op('closetext'); s.op('end')
    s.L('r_intro'); s.raw(R_INTRO); s.L('r_nm'); s.raw(R_NAME); s.L('r_go'); s.raw(R_GO)
    s.L('r_n'); s.raw(R_NO); s.L('r_dn'); s.raw(R_DONE)
    s.L('r_beaten'); s.raw(text_at(g, *TH_BEATEN))


def kevin(s, g):
    kb = G_SCRIPTS['kevin'][0]
    s.op('faceplayer'); s.op('opentext'); s.op('checkevent', (EV_BEAT_KEVIN,)); s.op('iftrue', 'k_after')
    s.op('checkevent', (EV_NUGGET_BRIDGE,)); s.op('iftrue', 'k_seen')
    s.op('writetext', 'k_ng'); s.op('promptbutton'); s.op('verbosegiveitem', NUGGET, 1); s.op('iffalse', 'k_end')
    s.op('setevent', (EV_NUGGET_BRIDGE,))
    s.L('k_seen'); s.far(kb, KEVIN_SEEN)
    s.L('k_after'); s.far(kb, KEVIN_AFTER)
    s.L('k_end'); s.far(kb, KEVIN_NOROOM)
    s.L('k_ng'); s.raw(K_NUGGET)


W_JOHTO = (EV_ARRIVED, H_JOHTO)
PEOPLE = {
    'PewterCity': [('ぎんいろのはねの おじいさん', 0x2F, 18, 27, 0x05, 0x02, 0x90, far_to('wing'), (EV_BEAT_E4, H_WING))],
    'SilphCo1F': [('アップグレードの 社員', 0x43, 7, 11, 0x06, 0, 0x90, far_to('upgrade'), W_JOHTO)],
    'PewterPokecenter1F': [('交換 4', 0x2D, 7, 2, 0x06, 0, 0x80, trade(4), W_JOHTO)],
    'Route14': [('交換 5', 0x29, 14, 45, 0x06, 0, 0xA0, trade(5), W_JOHTO)],
    'Route10Pokecenter1F': [('交換 6', 0x48, 7, 2, 0x06, 0, 0x90, trade(6), W_JOHTO),
                            ('発電所の 所長', 0x40, 8, 4, 0x06, 0, 0x90, manager, (EV_POWER, H_MANAGER))],
    'VermilionCity': [('マックスアップの 人', 0x2D, 14, 21, 0x06, 0, 0x80, far_to('hpup'), W_JOHTO)],
    'G26_150': [('きよめのおふだの おばあさん', 0x30, 6, 4, 0x08, 0, 0xB0, far_to('cleanse'), W_JOHTO)],
    'G26_082': [('きんのたまの 人', 0x3A, 6, 4, 0x08, 0, 0x90, far_to('nugget'), W_JOHTO)],
    'G26_137': [('わざマシン03の 人', 0x4B, 6, 2, 0x08, 0, 0xA0, far_to('tm03'), W_JOHTO)],
    'ViridianPokecenter1F': [('トレーナーハウスの 受付', 0x42, 8, 4, 0x06, 0, 0x90, receptionist, (EV_BEAT_E4, H_RECEPT))],
    'Route25': [('ケビン', 0x23, 37, 8, 0x08, 0, 0xA0, kevin, W_JOHTO)],
}
ADDED = {}      # cname → [(名前, 人の 番号, x, y, かくす 印)]


def people_hook(cname, plist):
    def f(E_, gb, alloc, grom, coords, objs, cbs):
        def stub(a):
            p = alloc(4, gb); grom[fo(gb, p):fo(gb, p) + 4] = bytes([0x04, NB]) + w16(a); return p
        old = [i for i, (t, p) in enumerate(cbs) if t == CB_OBJECTS]; assert len(old) <= 1, cname
        conds = []
        for nm, spr, x, y, mv, rad, pal, build, cond in plist:
            assert not any((ob[2] - 4, ob[1] - 4) == (x, y) for ob in objs), (cname, x, y)
            sc = put_nb(grom, lambda base, build=build: (lambda s: (s.L('p'), build(s, grom), s)[2])(S(base)))
            objs.append(bytearray([E_.X.sprite(spr, cname), y + 4, x + 4, mv, rad, 0xFF, 0xFF, pal, 0]) + w16(stub(sc.lab['p'])) + w16(cond[1]))
            ADDED.setdefault(cname, []).append((nm, len(objs) + 1, x, y, cond))
            if cond not in conds: conds.append(cond)
        assert len(objs) <= 16, cname
        oldp = cbs[old[0]][1] if old else None
        def cb(base):
            s = S(base); s.L('cb')
            for k, (ev, hide) in enumerate(conds):
                s.op('checkevent', (ev,)); s.op('iftrue', 'on%d' % k); s.op('setevent', (hide,)); s.op('sjump', 'nx%d' % k)
                s.L('on%d' % k); s.op('clearevent', (hide,)); s.L('nx%d' % k)
            if oldp is not None: s.far(gb, oldp)
            else: s.op('endcallback')
            return s
        sc = put_nb(grom, cb); st = stub(sc.lab['cb'])
        if old: cbs[old[0]] = (CB_OBJECTS, st)
        else: cbs.append((CB_OBJECTS, st))
        LOG.append('%s：%s（OBJECTS コールバック %02X:%04X%s）' % (
            cname, '、'.join('%s (%d,%d) 人 %d・$%03X の あと（かくす %03X）' % (nm, x, y, i, c[0], c[1]) for nm, i, x, y, c in ADDED[cname]),
            NB, sc.lab['cb'], '、もとの %02X:%04X へ 続く' % (gb, oldp) if oldp is not None else ''))
    chain(cname, f)


def setup(E):
    global NB
    NB = E.next_bank; E.next_bank += 1
    for cname, plist in PEOPLE.items(): people_hook(cname, plist)
    def diner(E_, gb, alloc, grom):
        d = alloc(3, gb); grom[fo(gb, d):fo(gb, d) + 3] = w16(EV_LEFTOVERS) + bytes([LEFTOVERS])
        LOG.append('タマムシの 食堂：カウンターの はし (6,1) に 隠し アイテム たべのこし（フラグ %03X）' % EV_LEFTOVERS)
        return [bytes([1, 6, 7]) + w16(d)]
    chain_bgs('G26_123', diner)
    return NB


# ---------------------------------------------------------------- 組んだ あと
def bank_tail(g, b):
    e = (b + 1) * 0x4000
    while e > b * 0x4000 and g[e - 1] == 0: e -= 1
    return e


def put_bank(g, b, data, gap=2):
    t = bank_tail(g, b); o = t + gap
    assert o + len(data) <= (b + 1) * 0x4000, ('あきが ない', hex(b), len(data))
    g[o:o + len(data)] = data; return 0x4000 + o % 0x4000


def expect(g, b, a, hx):
    want = bytes.fromhex(hx.replace(' ', '')); o = fo(b, a)
    assert bytes(g[o:o + len(want)]) == want, ('%02X:%04X' % (b, a), g[o:o + len(want)].hex(), hx)


RB, BLOCK, GUARD_BLK = 0x97, 0x440D, 0x4403
CIN = (0xA5, 0x505B)
RED_POST = 0x5207
FAN = (0x99, 0x52E8)


def blaine(g, log):
    # 23番道路の 係：checkflag VOLCANOBADGE ; iftrue 再戦 → iftrue 通る 所
    expect(g, RB, GUARD_BLK, '34 28 00 09 0d 44 04 91 a2 49')
    expect(g, RB, 0x44E4, '04 91 0a 4a')
    sites = [m for m in range(0x91 * 0x4000, 0x92 * 0x4000) if g[m:m + 4] == bytes([0x04, RB]) + w16(GUARD_BLK)]
    assert len(sites) == 2, [hex(m) for m in sites]
    g[fo(RB, GUARD_BLK) + 4:fo(RB, GUARD_BLK) + 6] = w16(0x44E4)
    log.append('23番道路の クリムゾンバッジの 係：バッジが あれば 通れる（%02X:%04X、91:%s から）'
               % (RB, GUARD_BLK, '・'.join('%04X' % (0x4000 + m % 0x4000) for m in sites)))
    # カツラ：再戦の かたまりの 写し（いいえ・勝つ 前は 赤の 文）
    expect(g, *CIN, '6a 47 31 63 08 09') ; expect(g, CIN[0], CIN[1] + 6, w16(RED_POST).hex())
    o = fo(RB, BLOCK); blk = bytearray(g[o:o + 0x1F])
    assert blk[:6] == bytes.fromhex('314400 08e444') and blk[9:13] == bytes.fromhex('4e 08e444') and blk[19:22] == bytes([0x5D, 0x2E, 0x03]) and blk[-1] == 0x90, blk.hex()
    data = bytes(blk) + bytes([0x04, CIN[0]]) + w16(RED_POST)
    base = put_bank(g, RB, data, 16)
    red = base + 0x1F
    q = fo(RB, base)
    for k in (4, 11): assert r16(g, q + k) == 0x44E4; g[q + k:q + k + 2] = w16(red)
    st = put_bank(g, CIN[0], bytes([0x04, RB]) + w16(base), 1)
    g[fo(*CIN) + 6:fo(*CIN) + 8] = w16(st)
    # 最初の 文の かざんの 話
    old = gold_p135.enc('ウォーッ！　<PLAYER>か！<LINE>3ねんぶり　じゃのう！<PARA>しまの　かざんが　ふんかして<LINE>'
                        'ジムは　ここに　うつったんじゃ<PARA>ジョウトでも　チャンピオンか！')
    new = gold_p135.enc('ウォーッ！　<PLAYER>か！<LINE>3ねんぶり　じゃのう！<PARA>ジョウトでも　チャンピオンか！')
    R = bytes(g[RB * 0x4000:(RB + 1) * 0x4000]); t = R.find(old); assert t > 0 and R.find(old, t + 1) < 0
    t += RB * 0x4000; e = g.index(0x57, t) + 1
    rest = bytes(g[t + len(old):e]); g[t:e] = new + rest + bytes(len(old) - len(new))
    log.append('グレンジムの カツラ：$44 の あとは 再戦（%02X:%04X → %02X:%04X、いいえ・勝つ 前は 赤の 文 %02X:%04X）、'
               '最初の 文の かざんの 話を 消した（%02X:%04X）' % (CIN[0], st, RB, base, CIN[0], RED_POST, RB, 0x4000 + t % 0x4000))


def fanclub(g, log):
    expect(g, *FAN, '6a 47 31 41 03 09'); again = r16(g, fo(*FAN) + 6)
    cb_, ca = G_SCRIPTS['chair'][:2]
    expect(g, cb_, ca, '6a 47 31 d4 00 09 c5 5b 31 d3 00 09 b2 5b 4c 31 5c 4e')
    def b(base):
        s = S(base)
        s.L('s'); s.op('checkevent', (EV_ARRIVED,)); s.op('iftrue', 'j'); s.far(FAN[0], again)
        s.L('j'); s.op('checkevent', (0xD4,)); s.op('iftrue', 'c'); s.op('checkevent', (0xD3,)); s.op('iftrue', 'c')
        s.op('writetext', 't'); s.far(cb_, CHAIR_YESNO)
        s.L('c'); s.far(cb_, CHAIR_CHECKS)
        s.L('t'); s.raw(FAN_INTRO)
        return s
    sc = put_nb(g, b)
    st = put_bank(g, FAN[0], bytes([0x04, NB]) + w16(sc.lab['s']), 1)
    g[fo(*FAN) + 6:fo(*FAN) + 8] = w16(st)
    log.append('ポケモン大好きクラブの 会長：ジョウトに 着いた あとは 新しい 文 → 金の ギャロップの 話と ふしぎなアメ'
               '（%02X:%04X → %02X:%04X → %02X:%04X）' % (FAN[0], st, NB, sc.lab['s'], cb_, CHAIR_CHECKS))


GTN = (0x0E, 0x5918)
GTN_OLD = '201c' '3e00cd9d30fa6baba7cdad30280e' '3e00cd9d30216cabcd5059c3ad30'


def cal_block(n):
    """jr nz,.normal（CAL で ない）から .normal の 前まで（n バイト）：CAL 2 の ときだけ ふしぎなおくりものの 名前"""
    c = bytearray()
    c += bytes([0x20, 0]); j1 = len(c) - 1
    c += bytes([0x78, 0xFE, 0x02, 0x20, 0]); j2 = len(c) - 1
    c += bytes.fromhex('afcd9d30' 'fa6baba7' '2809')
    c += bytes.fromhex('216cabcd5059c3ad30')
    c += bytes.fromhex('cdad30')
    c += bytes(n - len(c))
    for k in (j1, j2): c[k] = (n - (k + 1)) & 0xFF
    return bytes(c)


def cal_name(g, log):
    """0E:5918（電話 など）と TB:591B（戦いの 名前。TB:54F0 から 来る）の 2つ"""
    import __main__
    TB = __main__.TB
    expect(g, 0x0E, 0x5918, '79fe0c' + GTN_OLD)
    expect(g, TB, 0x54F0 + 9, '79fe0cc31b59'); expect(g, TB, 0x591B, GTN_OLD)
    for b, a in ((0x0E, 0x591B), (TB, 0x591B)):
        o = fo(b, a); g[o:o + 30] = cal_block(30)
    log.append('トレーナーの 名前（0E:5918・%02X:591B）：ふしぎなおくりものの 相手の 名前は CAL 2 だけ' % TB)


def apply(g, log):
    k = open(os.environ.get('KIN64', '/home/claude/work/ref/kin64.gbc'), 'rb').read()
    for key, (b, a, hx) in G_SCRIPTS.items():
        o = fo(b, a); want = bytes.fromhex(hx); assert bytes(g[o:o + len(want)]) == want, (key, g[o:o + 12].hex())
        assert bytes(g[o:o + 64]) == k[o:o + 64], key
    log.extend(LOG)
    blaine(g, log)
    fanclub(g, log)
    cal_name(g, log)
