"""報告の 直し（第145〜147弾。クリスタル版 カントー＆ジョウトの キット「報告の直し_第145〜147弾」から。銀の アドレスで）
 第145弾（ジョウトで 殿堂入りした あと）
  1 ニビの おじいさん：銀の もとの スクリプト（$35:$5C8B、銀では にじいろのはね B2・もらった 印 $078）は、ニビを 赤の 町に
    した ときに いなく なって いた。赤の ニビ（ポケモンセンターの 下の 道 (18,27)、左右に 歩く）に 足し、ジョウトの 四天王に
    勝つ（$44）まで 隠す（フラグ $A53、マップの OBJECTS コールバック。前からの コールバック $7C93 へ 続ける）。
  2 カツラの 再戦：グレンジム（26,59）の カツラは 赤の スクリプト（$63:$4F55）で 第50・87弾の 再戦に 届いて いなかった。
    「もう 勝った」の 飛び先を、四天王に 勝った あとは 第87弾の 再戦（$66:$6EBB の 写し。いいえ → 赤の 文）へ。
    第87弾の 最初の 文から「しまの かざんが ふんかして ジムは ここに うつったんじゃ」を 消した。
  3 23番道路の クリムゾンバッジの 係（$64:$4A19）：第50弾が カツラの 再戦へ 飛ばして いたのを、もとの
    checkflag ENGINE_VOLCANOBADGE（銀 $28）・iftrue $4A2D に 戻した。
 第146弾（ジョウトに 着いた あとの カントー。着いた 印 $B34 まで 隠す：フラグ $A54）
  4 物を くれる 人 8人を 赤の マップに（スクリプトは 銀の もとの もの）：シルフ1F の 社員（アップグレード $29:$791E）、
    ニビの ポケモンセンターの 交換4（$34:$7EB3）、14番道路の 交換5（$36:$75CC）、10番道路の ポケモンセンターに 発電所の
    交換6（$9C:$6578）、クチバの マックスアップの 人（$35:$6E3E）、育て屋（26,148）の きよめのおふだ（$29:$7F3B）、
    2番道路の 家（26,80）の きんのたま（$26:$7D4E）、タマムシマンション 屋上の 家（26,135）の わざマシン03（$27:$6D48）。
    スクリプトの バンクに 空きが ない マップは K5.copy_bank で 空いた バンクへ（$7A → $D6：シルフ1F・10番道路の PC、
    $78 → $D7：ニビ・トキワの PC、$69 → $D8：2番道路の 家・タマムシの 食堂、$62 → $DC：育て屋、$C7 → $DE：クチバ）。
    ※ 今後 これらの マップの スクリプトを 直す ときは 写しの ほうを 書きかえる。
  5 ポケモン大好きクラブの 会長（$65:$654C）：ジョウトに 着いた あとは 銀の もとの 会長（$2C:$5B99、ギャロップの 話・
    ふしぎなアメ）へ。新しい 最初の 文。
 第147弾
  6 発電所の 所長：10番道路の ポケモンセンター (8,4)、カントーの 電気が 戻った 印 $0CD の あと（隠す $A55）。
    わざマシン07（でんじほう $C6、もらった 印 $0DF）。
  7 トレーナーハウスの 受付：トキワの ポケモンセンター (8,4)、四天王に 勝った あと（隠す $A56）。1日1回
    （ENGINE_FOUGHT_IN_TRAINER_HALL_TODAY 銀 $56）、CAL 3 と 戦う。
    GetTrainerName（$0E:$5918 と 写しの $E2:$5918）：ふしぎなおくりものの 名前を 読むのは CAL 2 だけに。
  8 タマムシの 食堂：カウンターの 端 (6,1) に たべのこし（印 $0F9）。
  9 25番道路の ケビン (37,8)：ジョウトに 着いた あと（$A54）。新しい 文 → きんのたま → 銀の ケビンの 文と 勝負。"""
import os, sys, importlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools'))
from gsc import fo
TU = importlib.import_module('phase_zzzz_tutor')
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')
K9 = importlib.import_module('phase_zzzzzzzzzzzzz_k139')
K12 = importlib.import_module('phase_zzzzzzzzzzzzzzzz_k142')
Asm, R, w16, r16 = K9.Asm, K12.R, K12.w16, K12.r16

EV_BEAT_E4, EV_ARRIVED, EV_POWER = 0x44, 0xB34, 0xCD
HIDE_WING, HIDE_JOHTO, HIDE_MANAGER, HIDE_RECEPT = 0xA53, 0xA54, 0xA55, 0xA56
CB_OBJECTS = 2


def far(b, a): return bytes([0x04, b]) + w16(a)


def text_copy(rom, b, a):
    o = fo(b, a); e = TU.text_extent(rom, b, a); assert rom[e - 1] == 0x57, (hex(b), hex(a))
    return bytes(rom[o:e])


def add_people(rom, G, M, people, show_ev, flag, bk=None, extra=None):
    """people: [(sprite, x, y, movement, radius, pal|type, script)]  script = (bank, addr) か 'label'（extra の Asm の 中）
    show_ev が 立つ まで flag で 隠す（OBJECTS コールバック。前からの ものへ 続ける）"""
    ao, sb, ev = K5.events(rom, G, M)
    if bk is None: bk = K5.Bank(rom, sb)
    assert bk.b == sb
    scenes, cbs, _ = TU.read_mapscripts(rom, sb, r16(rom, ao + 7))
    old = [r16(c, 1) for c in cbs if c[0] == CB_OBJECTS]; assert len(old) <= 1
    a = extra or Asm()
    a.label('cb'); a.db(0x31, w16(show_ev), 0x09, 'cb_on', 0x33, w16(flag))
    a.label('cb_go')
    if old: a.db(0x03, w16(old[0]))
    else: a.db(0x8F)
    a.label('cb_on'); a.db(0x32, w16(flag), 0x03, 'cb_go')
    for i, p in enumerate(people):
        if isinstance(p[6], tuple): a.label('p%d' % i); a.db(far(*p[6]))
    L = a.place(bk)
    ncb = [c for c in cbs if c[0] != CB_OBJECTS] + [bytes([CB_OBJECTS]) + w16(L['cb'])]
    ms = bytes([len(scenes)]) + b''.join(scenes) + bytes([len(ncb)]) + b''.join(ncb)
    rom[ao + 7:ao + 9] = w16(bk.put(ms))
    assert len(ev['objects']) + len(people) <= 15, (G, M)
    for i, (spr, x, y, mv, rad, pal, s) in enumerate(people):
        ptr = L['p%d' % i] if isinstance(s, tuple) else L[s]
        ev['objects'].append(bytes([spr, y + 4, x + 4, mv, rad, 0xFF, 0xFF, pal, 0]) + w16(ptr) + w16(flag))
    K5.set_events(rom, G, M, ev, bk)
    return L


# ---------------------------------------------------------------- 1 ニビの おじいさん
PEWTER, GRAMPS = (14, 2), (0x35, 0x5C8B)


def wing(rom, log):
    o = fo(*GRAMPS)
    assert rom[o:o + 6] == bytes.fromhex('6a471809a95c') and rom[fo(0x35, 0x5CA9):fo(0x35, 0x5CA9) + 3] == bytes.fromhex('317800')
    ev = K5.events(rom, *PEWTER)[2]; assert not any(ob[0] == 0x2F for ob in ev['objects'])
    L = add_people(rom, *PEWTER, [(0x2F, 18, 27, 0x05, 0x02, 0x90, GRAMPS)], EV_BEAT_E4, HIDE_WING)
    log.append('第145弾 1：ニビ (18,27) の おじいさん（にじいろのはね、$44 の あと、フラグ $%03X、コールバック $67:%04X）' % (HIDE_WING, L['cb']))


# ---------------------------------------------------------------- 2・3 カツラ・23番道路
SITE, POST, RB, BLOCK = (0x63, 0x4F55), 0x4FB4, 0x66, 0x6EBB
VOLCANO = 0x28


def blaine(rom, log):
    o = fo(*SITE)
    assert rom[o:o + 9] == bytes([0x6A, 0x47, 0x31, 0x63, 0x08, 0x09, POST & 0xFF, POST >> 8, 0x4C]), rom[o:o + 9].hex()
    q = fo(RB, BLOCK); blk = bytearray(rom[q:q + 0x1F])
    assert blk[:3] == bytes([0x31, EV_BEAT_E4, 0]) and blk[3] == 0x08 and blk[10] == 0x08 and blk[19:22] == bytes([0x5D, 0x2E, 0x03]) and blk[-1] == 0x90
    lp = r16(blk, 4); assert r16(blk, 11) == lp and rom[fo(RB, lp):fo(RB, lp) + 2] == bytes([0x04, 0x64])
    a = Asm(); a.label('blk'); a.db(bytes(blk)); a.label('red'); a.db(far(*SITE[:1], POST))
    L = a.place(K5.Bank(rom, RB))
    base = fo(RB, L['blk'])
    for k in (4, 11): rom[base + k:base + k + 2] = w16(L['red'])
    st = K5.Bank(rom, SITE[0]).put(far(RB, L['blk']))
    rom[o + 6:o + 8] = w16(st)
    # 第87弾の 最初の 文から 火山の 文を 消す（同じ 場所で 短く）
    frag = R('しまの　かざんが　ふんかして')[1:-1]
    lo, hi = fo(RB, 0x4000), fo(RB, 0x8000)
    t = rom.find(frag, lo, hi); assert t > 0 and rom.find(frag, t + 1, hi) < 0
    pe = rom.index(0x51, t) + 1                                   # 次の <PARA> まで
    end = rom.index(0x57, pe) + 1
    new = rom[pe:end]; n = end - t
    rom[t:end] = new + bytes(n - len(new))
    g = fo(0x64, 0x4A19)
    assert rom[g:g + 6] == bytes([0x04, RB, 0xB1, 0x6E, 0x90, 0x90]) and rom[fo(RB, 0x6EB1):fo(RB, 0x6EB1) + 3] == bytes([0x34, VOLCANO, 0])
    assert rom[fo(RB, lp) + 2:fo(RB, lp) + 4] == bytes([0x2D, 0x4A])
    rom[g:g + 6] = bytes([0x34, VOLCANO, 0x00, 0x09, 0x2D, 0x4A])
    log.append('第145弾 2・3：グレンジムの カツラの 再戦（$63:%04X → $66:%04X）、23番道路の 係を もとに（$64:4A19）' % (st, L['blk']))


# ---------------------------------------------------------------- 4 物を くれる 人
SILPH1, PEWTER_PC, ROUTE14, R10_PC, VERMILION = (25, 10), (14, 6), (17, 2), (7, 8), (12, 3)
DAYCARE, TRADE_HOUSE, ROOF_HOUSE, VIRIDIAN_PC, DINER, ROUTE25 = (26, 148), (26, 80), (26, 135), (23, 9), (26, 121), (7, 16)
CHECK = {(0x29, 0x791E): '6a4731de00', (0x34, 0x7EB3): '6a47950453', (0x36, 0x75CC): '6a47950553', (0x9C, 0x6578): '6a47950653',
         (0x35, 0x6E3E): '6a4731e200', (0x29, 0x7F3B): '6a4731db00', (0x26, 0x7D4E): '6a4731c800', (0x27, 0x6D48): '6a4731da00'}


def gifts(rom, log, banks):
    for (b, a), h in CHECK.items(): assert rom[fo(b, a):fo(b, a) + 5].hex() == h, (hex(b), hex(a))
    L = {}
    for m, ppl in ((SILPH1, [(0x43, 7, 11, 0x06, 0, 0x90, (0x29, 0x791E))]),
                   (PEWTER_PC, [(0x2D, 7, 2, 0x06, 0, 0x80, (0x34, 0x7EB3))]),
                   (ROUTE14, [(0x29, 14, 45, 0x06, 0, 0xA0, (0x36, 0x75CC))]),
                   (VERMILION, [(0x2D, 14, 21, 0x06, 0, 0x80, (0x35, 0x6E3E))]),
                   (DAYCARE, [(0x30, 6, 4, 0x08, 0, 0xB0, (0x29, 0x7F3B))]),
                   (TRADE_HOUSE, [(0x3A, 6, 4, 0x08, 0, 0x90, (0x26, 0x7D4E))]),
                   (ROOF_HOUSE, [(0x4B, 6, 2, 0x08, 0, 0xA0, (0x27, 0x6D48))])):
        L[m] = add_people(rom, *m, ppl, EV_ARRIVED, HIDE_JOHTO, banks.get(m))
    log.append('第146弾 4：シルフ1F・ニビの PC・14番道路・クチバ・育て屋・2番道路の 家・マンション 屋上の 家に 物を くれる 人'
               '（$B34 の あと、フラグ $%03X）' % HIDE_JOHTO)


# ---------------------------------------------------------------- 5 会長
FAN, FAN_S = (0x65, 0x654C), 0x2C
FAN_INTRO = ('おお　<P>くん！<L>ひさしぶり　じゃのう！<PARA>3ねん　たっても<L>わしの　ポケモンあいは<CONT>'
             'かわっとらんぞ！<PARA>きみは　また　わしの<L>ポケモン　じまんを<CONT>ききに　きたの　かね？')


def fanclub(rom, log):
    o = fo(*FAN); assert rom[o:o + 6] == bytes.fromhex('6a4731290b09'), rom[o:o + 8].hex()
    again = r16(rom, o + 6)
    c = fo(FAN_S, 0x5B99); assert rom[c:c + 18] == bytes.fromhex('6a4731d40009c55b31d30009b25b4c315c4e'), rom[c:c + 18].hex()
    a = Asm()
    a.label('s'); a.db(0x31, w16(EV_ARRIVED), 0x09, 'j', 0x03, w16(again))
    a.label('j'); a.db(0x31, w16(0xD4), 0x09, 'c', 0x31, w16(0xD3), 0x09, 'c')
    a.db(0x4C, 't', far(FAN_S, 0x5BAA))
    a.label('c'); a.db(far(FAN_S, 0x5B9B))
    a.label('t'); a.db(R(FAN_INTRO))
    L = a.place(K5.Bank(rom, FAN[0]))
    rom[o + 6:o + 8] = w16(L['s'])
    log.append('第146弾 5：ポケモン大好きクラブの 会長（ジョウトの あと $2C:5B99 へ、$65:%04X）' % L['s'])


# ---------------------------------------------------------------- 6 所長・7 受付
TM07, LEFTOVERS, NUGGET = 0xC6, 0x92, 0x24
EV_TM07, EV_LEFTOVERS, EV_NUGGET_BRIDGE, EV_BEAT_KEVIN = 0xDF, 0xF9, 0xD8, 0x558
ENGINE_TRAINER_HALL, CAL, CAL3 = 0x56, 0x0C, 3
M_INTRO = ('わしは　カントーの　でんきを<L>まもる　はつでんしょの<CONT>しょちょう　じゃ！'
           '<PARA>きみが　ジョウトの<L>チャンピオンの<CONT><P>くん　か！'
           '<PARA>ジョウトとの　あいだに<L>リニアが　はしるように<CONT>なってな'
           '<PARA>はつでんしょも<L>フル　かいてん！<CONT>わしは　きげんが　いいんじゃ！'
           '<PARA>そうじゃ！<L>きみに　これを　やろう！')
M_TM07 = ('わざマシン07は<L>でんじほう！<CONT>あたると　かならず　まひする<CONT>でんきの　わざ　じゃ！'
          '<PARA>めいちゅうは　ひくいが<L>いりょくは<CONT>ばつぐん　じゃぞ！')
M_AFTER = 'はつでんしょが<L>うごいて　いれば<CONT>カントーは　あんしん　じゃ！'
R_INTRO = ('ここは　トレーナーハウスの<L>うけつけ　です！'
           '<PARA>つよい　トレーナーと<L>1にち　1かい<CONT>しょうぶ　できますよ！')
R_NAME = 'きょうの　あいては<L>とても　つよい　トレーナー！<CONT>しょうぶ　しますか？'
R_GO, R_NO = 'それでは　はじめましょう！', 'また　きて　くださいね！'
R_DONE = 'きょうの　しょうぶは<L>もう　おわりました！<CONT>また　あした　どうぞ！'
TH_BEATEN = (0x26, 0x7B4B)


def manager(rom, log, bk):
    a = Asm()
    a.label('m'); a.db(0x6A, 0x47, 0x31, w16(EV_TM07), 0x09, 'm_after')
    a.db(0x4C, 'mi', 0x54, 0x9D, TM07, 1, 0x08, 'm_end', 0x33, w16(EV_TM07), 0x4C, 'mt', 0x53, 0x49, 0x90)
    a.label('m_after'); a.db(0x4C, 'ma', 0x53)
    a.label('m_end'); a.db(0x49, 0x90)
    a.label('mi'); a.db(R(M_INTRO)); a.label('mt'); a.db(R(M_TM07)); a.label('ma'); a.db(R(M_AFTER))
    L = add_people(rom, *R10_PC, [(0x48, 7, 2, 0x06, 0, 0x90, (0x9C, 0x6578))], EV_ARRIVED, HIDE_JOHTO, bk)
    # 所長は 別の 印（電気が 戻った あと）で 隠すので、もう 1度 コールバックを 足す（前の ものへ 続く）
    L2 = add_people(rom, *R10_PC, [(0x40, 8, 4, 0x06, 0, 0x90, 'm')], EV_POWER, HIDE_MANAGER, bk, a)
    log.append('第146弾 4・第147弾 6：10番道路の PC に 発電所の 交換6 (7,2)・所長 (8,4)（わざマシン07、$0CD の あと、$D6:%04X）' % L2['m'])


def receptionist(rom, log, bk):
    a = Asm()
    a.label('r'); a.db(0x6A, 0x47, 0x34, w16(ENGINE_TRAINER_HALL), 0x09, 'r_done')
    a.db(0x4C, 'ri', 0x54, 0x4C, 'rn', 0x4E, 0x08, 'r_no')
    a.db(0x36, w16(ENGINE_TRAINER_HALL), 0x4C, 'rg', 0x53, 0x49)
    a.db(0x63, 'rb', 0, 0, 0x5D, CAL, CAL3, 0x5E, 0x5F, 0x90)
    a.label('r_no'); a.db(0x4C, 'rx', 0x53, 0x49, 0x90)
    a.label('r_done'); a.db(0x4C, 'rd', 0x53, 0x49, 0x90)
    for k, s in (('ri', R_INTRO), ('rn', R_NAME), ('rg', R_GO), ('rx', R_NO), ('rd', R_DONE)): a.label(k); a.db(R(s))
    a.label('rb'); a.db(text_copy(rom, *TH_BEATEN))
    L = add_people(rom, *VIRIDIAN_PC, [(0x42, 8, 4, 0x06, 0, 0x90, 'r')], EV_BEAT_E4, HIDE_RECEPT, bk, a)
    log.append('第147弾 7：トキワの PC の トレーナーハウスの 受付 (8,4)（1日1回 CAL 3、$D7:%04X）' % L['r'])


GTN_OLD = bytes.fromhex('79fe0c201c3e00cd9d30fa6baba7cdad30280e3e00cd9d30216cabcd5059c3ad30')


def cal_name_fix(rom, log):
    c = bytearray()
    c += bytes([0x79, 0xFE, CAL, 0x20, 0]); j1 = len(c) - 1          # ld a,c / cp CAL / jr nz,normal
    c += bytes([0x78, 0xFE, 0x02, 0x20, 0]); j2 = len(c) - 1         # ld a,b / cp 2 / jr nz,normal
    c += bytes.fromhex('afcd9d30' 'fa6baba7' '2809')                  # OpenSRAM 0・旗・jr z,.close
    c += bytes.fromhex('216cabcd5059c3ad30')                          # 相手の 名前・jp CloseSRAM
    c += bytes.fromhex('cdad30')                                      # .close: CloseSRAM
    c += bytes(33 - len(c))
    for k in (j1, j2): c[k] = (33 - (k + 1)) & 0xFF
    for b in (0x0E, 0xE2):
        o = fo(b, 0x5918); assert bytes(rom[o:o + 33]) == GTN_OLD, hex(b)
        rom[o:o + 33] = c
    log.append('第147弾 7：GetTrainerName（$0E・$E2:5918）ふしぎなおくりものの 名前は CAL 2 だけ')


# ---------------------------------------------------------------- 8 食堂・9 ケビン
def diner(rom, log, bk):
    ao, sb, ev = K5.events(rom, *DINER); assert sb == bk.b
    assert not any(g[0] == 1 and g[1] == 6 for g in ev['bgs'])
    d = bk.put(w16(EV_LEFTOVERS) + bytes([LEFTOVERS]))
    ev['bgs'].append(bytes([1, 6, 7]) + w16(d))
    K5.set_events(rom, *DINER, ev, bk)
    log.append('第147弾 8：タマムシの 食堂 (6,1) に たべのこし（印 $0F9）')


KB = 0x2F
K_OLD = bytes.fromhex('6a47315805098a6731d8000977674c4d6a549d2401088e6733d8004c8a6a534963c46a00005d1b115e5f335805474cd96a534990')
K_NUGGET = ('ゴールデンブリッジを<L>わたりきったね！'
            '<PARA>むかしは　ロケットだんが<L>ここで　ほうびを<CONT>くばって　いたらしいけど<……>'
            '<PARA>いまは　ぼくが　かわりに<L>わたして　いるんだ！')


def kevin(rom, log):
    assert bytes(rom[fo(KB, 0x675C):fo(KB, 0x675C) + len(K_OLD)]) == K_OLD
    a = Asm()
    a.label('k'); a.db(0x6A, 0x47, 0x31, w16(EV_BEAT_KEVIN), 0x09, 'k_after', 0x31, w16(EV_NUGGET_BRIDGE), 0x09, 'k_seen')
    a.db(0x4C, 'kn', 0x54, 0x9D, NUGGET, 1, 0x08, 'k_end', 0x33, w16(EV_NUGGET_BRIDGE))
    a.label('k_seen'); a.db(0x4B, KB, w16(0x6A8A), 0x53, 0x49)
    a.db(0x63, 'kb', 0, 0, 0x5D, 0x1B, 0x11, 0x5E, 0x5F, 0x33, w16(EV_BEAT_KEVIN), 0x47)
    a.label('k_after'); a.db(0x4B, KB, w16(0x6AD9), 0x53)
    a.label('k_end'); a.db(0x49, 0x90)
    a.label('kn'); a.db(R(K_NUGGET)); a.label('kb'); a.db(text_copy(rom, KB, 0x6AC4))
    L = add_people(rom, *ROUTE25, [(0x23, 37, 8, 0x08, 0, 0xA0, 'k')], EV_ARRIVED, HIDE_JOHTO, None, a)
    log.append('第147弾 9：25番道路の ケビン (37,8)（きんのたま → 勝負、$74:%04X）' % L['k'])


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    wing(rom, log)
    blaine(rom, log)
    banks = {}
    bk = K5.copy_bank(rom, 0x7A, 0xD6, [SILPH1, R10_PC]); banks[SILPH1] = banks[R10_PC] = bk
    bk = K5.copy_bank(rom, 0x78, 0xD7, [PEWTER_PC, VIRIDIAN_PC]); banks[PEWTER_PC] = banks[VIRIDIAN_PC] = bk
    bk = K5.copy_bank(rom, 0x69, 0xD8, [TRADE_HOUSE, DINER]); banks[TRADE_HOUSE] = banks[DINER] = bk
    banks[DAYCARE] = K5.copy_bank(rom, 0x62, 0xDC, [DAYCARE])
    banks[VERMILION] = K5.copy_bank(rom, 0xC7, 0xDE, [VERMILION])
    gifts(rom, log, banks)
    fanclub(rom, log)
    manager(rom, log, banks[R10_PC])
    receptionist(rom, log, banks[VIRIDIAN_PC])
    cal_name_fix(rom, log)
    diner(rom, log, banks[DINER])
    kevin(rom, log)
    log.append('第145〜147弾：スクリプトの バンク $7A→$D6（シルフ1F・10番道路の PC）、$78→$D7（ニビ・トキワの PC）、'
               '$69→$D8（2番道路の 家・食堂）、$62→$DC（育て屋）、$C7→$DE（クチバ）')
    return rom
