"""報告の 直し（第139弾。phase_zzzzzzzzzzzz_k138 の あと。クリスタル版の キットから、銀で 起きる ものだけ）
 1 22番道路の ゲート（23,13）：グレーバッジの 確かめが 22番道路の 入口と 南の 出口（26番道路）の 間 (10,11) だけで、
   北（23番道路）は 確かめず、南は グレーバッジだけで ジョウトへ 行けた。
   北：赤と 同じ 確かめ（見張り (11,2)、3行目を 上向きに 踏むと なければ 1マス もどす）。
   南：ジョウトに 着く（$D773 bit4 ＝ フラグ $B34）まで 見張り (8,11) が 止める（殿堂入り（$B32）の 前・後で 文が ちがう）。
   座標イベントは シーン 0・1 の 両方。スクリプト・文は $72、イベントの 表と 入口は $71。
 2 ポケモンの ふえ：SFX_POKEFLUTE は 最初の 1音だけ、戦いの 中では 鳴らない → ラジオの ふえの 曲（$40）を 3秒、
   そのあと もとの 曲（$A1）。カビゴンの スクリプト 2つ（$73:$55D6・$DB:$58B1）と、リュックから 使う とき（$03）。
 3 15番道路 ゲート 2F：左の 双眼鏡（赤の 文・フリーザーの 絵と 鳴き声）、博士の 助手の がくしゅうそうちの 文。
 4 連れ歩き：ポケモンセンターの 回復（みる）で ボールに もどる 間も 人を 動かして 画面に 出す（$25:$7E10 ＋ UpdateSprites）。
   タワー 2F の シゲル・7F の ムサシと コジロウが 歩く 道に 連れ歩きが いれば、先に ボールに もどす。
 5 スクリプトから 出す 図鑑の ページ（5か所）を 1つの 処理（$A1）に：hSCX ＝ 0・hSCY ＝ -4 で 出して もどす、
   人を 出してから 描く、さいごに hBGMapMode ＝ 0（セキチクの 看板の あと マップが くずれない）。
 ※ 第138弾の フラグ $A4E・$A4F は $D756（あき）で、ほかの ものと かさならない（クリスタルの $AF0 の 問題は 起きない）。"""
import os, sys, importlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools')); sys.path.insert(0, os.path.join(H, 'phases'))
from gsc import fo
import jptext
TU = importlib.import_module('phase_zzzz_tutor')
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')
K8 = importlib.import_module('phase_zzzzzzzzzzzz_k138')


def r16(rom, o): return rom[o] | rom[o + 1] << 8
def w16(v): return bytes([v & 0xFF, v >> 8])
def T(s): return b'\x00' + jptext.enc(s) + b'\x57'


class Asm:
    """スクリプト／コードを ラベルつきで 組む（2回目に アドレスを 入れる）"""
    def __init__(s): s.b = bytearray(); s.lab = {}; s.fix = []
    def db(s, *v):
        for x in v:
            if isinstance(x, str): s.fix.append((len(s.b), x)); s.b += b'\0\0'
            elif isinstance(x, (bytes, bytearray)): s.b += x
            else: s.b.append(x)
    def dw(s, v): s.b += w16(v)
    def label(s, n): s.lab[n] = len(s.b)
    def place(s, bank_obj):
        a = bank_obj.put(bytes([0xFF]) * len(s.b))
        for o, n in s.fix: s.b[o:o + 2] = w16(a + s.lab[n])
        bank_obj.rom[fo(bank_obj.b, a):fo(bank_obj.b, a) + len(s.b)] = s.b
        s.base = a
        return {k: a + v for k, v in s.lab.items()}


# ---------------------------------------------------------------- 1 ゲート
GATE = (23, 13)
GNO, GYES = 0x5093, 0x50CC
ENGINE_BOULDER = 0x22
EV_ARRIVED, EV_KANTO_HOF = 0xB34, 0xB32
DOWN, UP, LEFT, RIGHT = 0, 1, 2, 3
TEXTS = {
    'tj1': 'ここから　さきは　ジョウトちほうへ<LINE>つづく　みちだ！<PARA>いまは　まだ<LINE>とおす　わけには　いかないな！',
    'tj2': 'ここから　さきは　ジョウトちほうへ<LINE>つづく　みちだ！<PARA>ジョウトへ　いくなら<LINE>クチバから　でている　ふねで<CONT>ワカバタウンへ　わたると　いい！',
    'tgate': 'ここは　チャンピオンロードの　ゲート！<LINE>つよい　トレーナーが　とおるんだ！',
}


def gate(rom, log):
    h, ao = TU.header(rom, *GATE); sb = rom[ao + 6]; assert sb == 0x71
    ev = TU.read_events(rom, sb, r16(rom, ao + 9))
    assert [c[:3] for c in ev['coords']] == [bytes([0, 11, 10])] and len(ev['objects']) == 3, ev
    ob0 = ev['objects'][0]; assert ob0[0] == 0x43 and ob0[1] == 11 + 4 and ob0[2] == 8 + 4
    a = Asm()
    def body_text(lab): a.db(0x4C, lab)
    rf = lambda: a.db(0x1C, 0x09)                                    # readvar VAR_FACING
    # 北：グレーバッジ
    a.label('cn'); rf(); a.db(0x07, UP, 'nop')                       # ifnotequal UP
    a.db(0x34, w16(ENGINE_BOULDER), 0x09, 'cn_y')                  # 第141弾：持って いれば 初めての ときだけ 赤の 文 → シーン 2
    a.db(0x75, 5, DOWN, 0x47, 0x4C, w16(GNO), 0x53, 0x49, 0x68, 0, 'mv_down', 0x90)
    a.label('cn_y'); a.db(0x47, 0x4C, w16(GYES), 0x53, 0x49, 0x14, 2, 0x90)
    a.label('tn'); a.db(0x6A, 0x47, 0x34, w16(ENGINE_BOULDER), 0x09, 'tn_y', 0x4C, w16(GNO), 0x53, 0x49, 0x90)
    a.label('tn_y'); a.db(0x4C, w16(GYES), 0x53, 0x49, 0x90)
    # 南：ジョウトに 着くまで
    a.label('cs'); rf(); a.db(0x07, DOWN, 'nop')
    a.db(0x31, w16(EV_ARRIVED), 0x09, 'nop')
    a.db(0x75, 2, RIGHT, 0x75, 0, LEFT, 0x47, 0x00, 'jt', 0x49, 0x68, 0, 'mv_up', 0x90)   # 第141弾：サトシも 見張りの 方へ
    a.label('jt'); a.db(0x31, w16(EV_KANTO_HOF), 0x09, 'jt2', 0x4C, 'tj1', 0x53, 0x90)
    a.label('jt2'); a.db(0x4C, 'tj2', 0x53, 0x90)
    a.label('ts'); a.db(0x6A, 0x47, 0x31, w16(EV_ARRIVED), 0x09, 'ts_y', 0x00, 'jt', 0x49, 0x90)
    a.label('ts_y'); a.db(0x4C, 'tgate', 0x53, 0x49, 0x90)
    a.label('nop'); a.db(0x90)
    a.label('mv_up'); a.db(0x0D, 0x47)
    a.label('mv_down'); a.db(0x0C, 0x47)
    for k, t in TEXTS.items(): a.label(k); a.db(T(t))
    L = a.place(K5.Bank(rom, 0x72))
    b71 = K5.Bank(rom, sb)
    st = {k: b71.put(bytes([0x04, 0x72]) + w16(L[k])) for k in ('cn', 'cs', 'tn', 'ts')}
    o = bytearray(ob0); o[9:11] = w16(st['ts']); ev['objects'][0] = bytes(o)
    ev['objects'].append(bytes([0x43, 2 + 4, 11 + 4, 0x08, 0x00, 0xFF, 0xFF, 0x00, 0x00]) + w16(st['tn']) + b'\xff\xff')
    cs = [(2, x, 'cn') for x in range(8, 11)] + [(11, 10, 'cs')]   # 第142弾：北は 見張りと 同じ 2行目（赤と 同じ）
    ev['coords'] = [bytes([sc, y, x, 0]) + w16(st[l]) + b'\0\0' for sc in (0, 1) for y, x, l in cs] + \
                   [bytes([2, 11, 10, 0]) + w16(st['cs']) + b'\0\0']        # 第141弾：シーン 2 ＝ 北は すんだ
    rom[ao + 9:ao + 11] = w16(b71.put(TU.build_events(ev)))
    mo = fo(sb, r16(rom, ao + 7)); assert rom[mo] == 2 and rom[mo + 9] == 0, rom[mo:mo + 10].hex()
    rom[ao + 7:ao + 9] = w16(b71.put(bytes(rom[mo:mo + 1 + 8]).replace(b'\x02', b'\x03', 1) + bytes(rom[mo + 5:mo + 9]) + b'\x00'))
    log.append('第139弾 1：22番道路の ゲート（北：グレーバッジ・見張り (11,2)、南：ジョウトに 着くまで 止める）$72:%04X' % L['cn'])


# ---------------------------------------------------------------- 2 ポケモンの ふえ
PLAY_MUSIC2, DELAY_FRAMES, CH1_MUSIC, MUSIC_FLUTE, FLUTE_FRAMES = 0x3CDE, 0x033C, 0xC001, 0x40, 180
SNORLAX = [(0x73, 0x55D6), (0xDB, 0x58B1)]


def flute(rom, log):
    cb = K5.Bank(rom, K5.CODE)
    fl = cb.put(bytes([0xFA]) + w16(CH1_MUSIC) + bytes([0x5F, 0xFA]) + w16(CH1_MUSIC + 1) + bytes([0x57, 0xD5, 0x11]) +
                w16(MUSIC_FLUTE) + bytes([0xCD]) + w16(PLAY_MUSIC2) + bytes([0x0E, FLUTE_FRAMES, 0xCD]) + w16(DELAY_FRAMES) +
                bytes([0xD1, 0xCD]) + w16(PLAY_MUSIC2) + b'\xC9')
    for b, s in SNORLAX:
        o = fo(b, s); assert rom[o:o + 4] == bytes([0x84, 0x26, 0x00, 0x85]), rom[o:o + 4].hex()
        rom[o:o + 4] = bytes([0x0E, K5.CODE]) + w16(fl)
    o = fo(3, 0x795B)
    assert rom[o:o + 16] == bytes.fromhex('fa 21 cf a7 21 90 79 ca 30 0f 21 bf 79 cd 30 0f')
    rom[o:o + 16] = bytes.fromhex('21 bf 79 cd 30 0f fa 21 cf a7 21 90 79 ca 30 0f')
    o = fo(3, 0x7990)
    t = bytes.fromhex('00 b3 e3 de e7 4f bd 3a d7 bc b2 7f c8 b2 db 30 e7 58')     # うーん！／すばらしい ねいろだ！
    assert rom[o:o + 2] == b'\x00\x54' and rom[o + 11:o + 29] == bytes([0x51]) + t[1:]
    rom[o:o + len(t)] = t
    o = fo(3, 0x79D2)
    assert rom[o:o + 20] == bytes.fromhex('fa 08 d1 a7 20 0b d5 11 26 00 cd 70 3d cd 77 3d d1 c3 70 12')
    rom[o:o + 17] = bytes([0xD5, 0x3E, K5.CODE, 0x21]) + w16(fl) + bytes([0xCF, 0xD1]) + bytes(9)
    log.append('第139弾 2：ポケモンの ふえ（ラジオの 曲 3秒 → もとの 曲）$%02X:%04X' % (K5.CODE, fl))


# ---------------------------------------------------------------- 3 15番道路 ゲート 2F
G15_BANK, G15_EVENTS, G15_AIDE = 0x73, 0x74DE, 0x59CD
ARTICUNO = 144
AIDE = ('がくしゅうそうちを<LINE>もたせた　<POKEMON>は<CONT>たたかわなくても<CONT>けいけんちが　もらえます'
        '<PARA>でも　たたかった　<POKEMON>と<LINE>わけあうので<CONT>1ぴき　あたりの　わけまえは<CONT>すくなく　なります')
BINOC = 'ぼうえんきょうを<LINE>のぞいた<……><PARA>おおきな　とりが<LINE>キラキラ　ひかりながら<CONT>うみの　ほうへ　とんでいく<……>'


def route15(rom, log):
    hit = None
    for G in range(1, 27):
        for M in range(1, 140):
            try:
                h, ao = TU.header(rom, G, M)
            except Exception: break
            if ao + 11 < len(rom) and rom[ao + 6] == G15_BANK and r16(rom, ao + 9) == G15_EVENTS: hit = ao
    assert hit
    ao = hit
    ev = TU.read_events(rom, G15_BANK, G15_EVENTS)
    assert len(ev['bgs']) == 1 and ev['bgs'][0][:3] == bytes([2, 6, 1]), ev['bgs']
    o = fo(G15_BANK, G15_AIDE); assert rom[o:o + 3] == bytes([0x4C, 0x2A, 0x70])
    bk = K5.Bank(rom, G15_BANK)
    ta = bk.put(T(AIDE)); rom[o + 1:o + 3] = w16(ta)
    t = bk.put(T(BINOC)); e = bk.put(b'\x00\x57')
    sc = bk.put(bytes([0x47, 0x4C]) + w16(t) + bytes([0x53, 0x4C]) + w16(e) + bytes([0x83]) + w16(ARTICUNO) +
                bytes([0x55, ARTICUNO, 0x53, 0x56, 0x49, 0x90]))
    ev['bgs'] = [bytes([2, 1, 1]) + w16(sc)] + ev['bgs']
    rom[ao + 9:ao + 11] = w16(bk.put(TU.build_events(ev)))
    log.append('第139弾 3：15番道路 ゲート 2F：左の 双眼鏡（フリーザー）$73:%04X、助手の がくしゅうそうちの 文' % sc)


# ---------------------------------------------------------------- 4 連れ歩き（タワー 2F・7F）
OBJ_STRUCTS, OBJ_LEN, FW_SPRITE = 0xD1F0, 0x28, 0xE2
SCRIPT_VAR, W_X = 0xD165, 0xD9C9
SB = 0x7B


def path(x, y, steps):
    t = []
    for d in steps:
        x += {'R': 1, 'L': -1}.get(d, 0); y += {'D': 1, 'U': -1}.get(d, 0)
        t.append((x, y))
    return t


def follow(rom, log, ctx):
    hk = ctx['k138_heal']; FB = hk['bank']
    cb = K5.Bank(rom, K5.CODE)
    # FwOnTiles：hl ＝（x＋4, y＋4）の 表（$FF）、連れ歩きが どれかに 立って いれば wScriptVar ＝ 1
    chk = cb.put(bytes([0xE5, 0x11]) + w16(OBJ_LEN) + bytes([0x21]) + w16(OBJ_STRUCTS + OBJ_LEN) + bytes([0x06, 12,
        0x7E, 0xFE, FW_SPRITE, 0x28, 0x08, 0x19, 0x05, 0x20, 0xF7, 0xE1, 0xAF, 0x18, 0x18,
        0x11, 0x10, 0x00, 0x19, 0x4E, 0x23, 0x46, 0xE1,
        0x2A, 0xFE, 0xFF, 0x28, 0x0B, 0xB9, 0x2A, 0x20, 0xF7, 0xB8, 0x20, 0xF4, 0x3E, 0x01, 0x18, 0x01, 0xAF,
        0xEA]) + w16(SCRIPT_VAR) + b'\xC9')
    def stub(tiles):
        l = cb.put(b''.join(bytes([x + 4, y + 4]) for x, y in tiles) + b'\xff')
        return cb.put(bytes([0x21]) + w16(l) + bytes([0xC3]) + w16(chk))
    ctx['k139_chk'] = chk
    a = Asm(); n = [0]
    def away(st, go_bank, go):
        n[0] += 1; lp = 'lp%d' % n[0]; fj = 'fj%d' % n[0]
        a.db(0x0E, K5.CODE, w16(st), 0x08, fj, 0x0E, FB, w16(hk['on']))
        a.label(lp); a.db(0x8A, 1, 0x0E, FB, w16(hk['upd']), 0x09, lp, 0x0E, FB, w16(hk['off']))
        a.label(fj); a.db(0x04, go_bank, w16(go))
    # 2F の シゲル（第137弾）
    gk = ctx['k137_rival']
    o = fo(SB, gk['jmp']); assert rom[o] == 0x03 and r16(rom, o + 1) == gk['aft']
    q = fo(SB, gk['aft']); assert rom[q] == 0x19 and r16(rom, q + 1) == W_X and rom[q + 3:q + 5] == bytes([0x06, 15])
    al = r16(rom, q + 5); assert rom[q + 7] == 0x68 and rom[fo(SB, al)] == 0x68
    sR = stub(path(14, 5, 'RDDRDDRR')); sL = stub(path(14, 5, 'DDRRRRDD'))
    a.label('gary'); a.db(0x19, w16(W_X), 0x06, 15, 'gl')
    away(sR, SB, gk['aft'] + 7)
    a.label('gl'); away(sL, SB, al)
    # 7F の ムサシと コジロウ（第138弾）
    jk = ctx['k138_jj']
    for x, (stub7b, to, tiles) in jk.items():
        a.label('jj%d' % x); a.db(0x31, w16(K8.EV_JJ), 0x09, 'jje%d' % x)
        away(stub(tiles), K5.CODE, to)
        a.label('jje%d' % x); a.db(0x90)
    L = a.place(cb)
    rom[q:q + 4] = bytes([0x04, K5.CODE]) + w16(L['gary'])     # $7B は いっぱい：aft の 頭（readmem）を farsjump に（aft＋7・al は そのまま 使う）
    for x, (stub7b, to, tiles) in jk.items():
        s = fo(SB, stub7b); assert rom[s:s + 4] == bytes([0x04, K5.CODE]) + w16(to)
        rom[s + 2:s + 4] = w16(L['jj%d' % x])
    log.append('第139弾 4：タワー 2F の シゲル・7F の ムサシと コジロウ：道に 連れ歩きが いれば ボールに（$%02X:%04X）' % (K5.CODE, L['gary']))


# ---------------------------------------------------------------- 5 図鑑の ページ
FADE_TO_MENU, SET_SEEN = 0x2BCA, 0x3530
H_SCX, H_SCY, H_BGMAPMODE = 0xD1, 0xD2, 0xD6
W_DEX_MON = 0xD143


def dex(rom, log):
    c = [0xCD, 0xCA, 0x2B,
         0xF0, H_SCX, 0xF5, 0xF0, H_SCY, 0xF5]
    for bank in (0, 1):                                   # BG の 32行目（上に 見える）を 空白に。割り込みを 止めて 書く
        c += [0x3E, bank, 0xE0, 0x4F, 0x21, 0xE0, 0x9B, 0x0E, 0x20,
              0xF3, 0xF0, 0x41, 0xE6, 0x02, 0x28, 0x03, 0xFB, 0x18, 0xF6,
              0x3E, 0x7F if bank == 0 else 0x00, 0x22, 0xFB, 0x0D, 0x20, 0xEF]
    c += [0xAF, 0xE0, 0x4F,
          0xAF, 0xE0, H_SCX, 0x3E, 0xFC, 0xE0, H_SCY,
          0xFA, 0x65, 0xD1, 0xEA, W_DEX_MON & 0xFF, W_DEX_MON >> 8,
          0x3E, 0x3E, 0x21, 0x69, 0x79, 0xCF,
          0xF1, 0xE0, H_SCY, 0xF1, 0xE0, H_SCX,
          # ExitAllMenus（EnableSpriteUpdates を UpdateSprites の 前に）
          0xCD, 0xAB, 0x33, 0xCD, 0x9C, 0x1B, 0xCD, 0x43, 0x2C, 0xCD, 0x60, 0x2F, 0xCD, 0x1C, 0x19, 0xCD, 0x13, 0x0D,
          0x06, 0x09, 0xCD, 0xE5, 0x34, 0xCD, 0xB8, 0x33, 0x3E, 0x23, 0x21, 0xC5, 0x41, 0xCF,
          0xAF, 0xE0, H_BGMAPMODE, 0xC9]
    assert rom[0x2BEE:0x2BEE + 32] == bytes.fromhex('cd ab 33 cd 9c 1b cd 43 2c cd 1c 19 cd 13 0d 06 09 cd e5 34 cd b8 33 3e 23 21 c5 41 cf cd 60 2f')
    cb = K5.Bank(rom, K5.CODE)
    r = cb.put(bytes(c))
    call = bytes([0x3E, K5.CODE, 0x21]) + w16(r) + bytes([0xCF, 0xC9])
    pa = bytes.fromhex('cd ca 2b fa 65 d1 ea 43 d1 3e 3e 21 69 79 cf')
    n = 0; i = rom.find(pa)
    while i >= 0:
        if i // 0x4000 != K5.CODE:
            assert rom[i + 15:i + 18] in (bytes.fromhex('cd ee 2b'), bytes.fromhex('c3 ee 2b')), rom[i:i + 20].hex()
            rom[i:i + 7] = call; n += 1
        i = rom.find(pa, i + 1)
    pb = bytes.fromhex('cd ca 2b f0 d2 f5 21 e0 9b 0e 20')        # 第138弾の 道場の 処理
    i = rom.find(pb); assert i >= 0 and rom.find(pb, i + 1) < 0
    rom[i:i + 7] = call; n += 1
    assert n == 5, n
    log.append('第139弾 5：図鑑の ページ %d か所 → $%02X:%04X（hSCX 0・hSCY -4、人を 先に、hBGMapMode 0）' % (n, K5.CODE, r))


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    gate(rom, log)
    flute(rom, log)
    route15(rom, log)
    follow(rom, log, ctx)
    dex(rom, log)
    return rom
