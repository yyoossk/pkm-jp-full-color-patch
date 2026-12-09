"""報告の 直し（第138弾。phase_zzzzzzzzzzz_k137 の あと。クリスタル版の キットから、銀で 起きる ものだけ）
 1 ポケモンタワー 7F（26,18）：ムサシと コジロウは (10,12)・(11,12) に 乗ると 下りて きて 戦う（ロケット団の 曲）。
   フジ老人：2人に 勝つ 前は 2人との 戦いに、勝った あとは 新しい フラグ $A4E を 立てて 家へ（タワーの フジ老人は 消える）。
   5F（26,16）：隠しアイテム ピーピーエイダー (4,12)（フラグ $A4F）。結界：回復の 曲・白く なって もどる・文・回復。
   結界を 出た ことを 調べる マスは 出られる 8 マス だけに。
 2 ポケモンセンター：回復アニメ「みる」の ときは 連れ歩きを ボールに もどし（$C8F8 ≠ 0 の 間 Fw_Desired が「連れ歩かない」）、
   話が 終わる 前に もどす（最初の 1歩で ボールから 出る）。「みない」の ときも SFX_FULL_HEAL を 鳴らす。
 3 ゲームコーナーの コイン 11 か所：BGEVENT_IFNOTSET（拾った あとは 話しかけ音も 出ない）。(12,15) は そのまま。
 4 かくとう道場の ボール：先に 図鑑を 出し、からておうに 勝つ 前は「しはんの だいじな かくとう ポケモン みたいだ」で 終わる。
   図鑑の 画面は 4ドット 下へ（hSCY を -4、BG の 31行目を 黒の 空白に）。"""
import os, sys, importlib
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools')); sys.path.insert(0, os.path.join(H, 'phases'))
from gsc import fo
TU = importlib.import_module('phase_zzzz_tutor')
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')


def r16(rom, o): return rom[o] | rom[o + 1] << 8
def w16(v): return bytes([v & 0xFF, v >> 8])


def text(s):
    from jptext import enc
    ls = s.split('\n'); b = b'\x00' + enc(ls[0])
    for l in ls[1:]: b += b'\x4F' + enc(l)
    return b + b'\x57'


# ---------------------------------------------------------------- 1 タワー
SB = 0x7B
T5F, T7F = (26, 16), (26, 18)
EV_JJ, EV_ZONE, EV_FUJI_GONE, EV_ELIXER = 0x0C12, 0x0C3E, 0xA4E, 0xA4F
ELIXER = 0x41
MUS_ROCKET, MUS_HEAL = 0x39, 0x0D
SP_HEAL, SP_FADE_OUT_WHITE, SP_FADE_IN_WHITE, SP_RESTART_MUSIC = 27, 46, 48, 60
JJ, FUJI_OLD, ZONE_OLD, REARM, ZONE_TEXT = 0x7CB9, 0x7CAC, 0x7846, 0x7859, 0x7954
JESSIE, JAMES = 2, 3
DOWN, UP, LEFT, RIGHT = 0, 1, 2, 3


def tower(rom, log, ctx=None):
    bk = K5.Bank(rom, SB)
    h, ao = TU.header(rom, *T7F); assert rom[ao + 6] == SB
    ev = TU.read_events(rom, SB, r16(rom, ao + 9))
    ob = ev['objects']
    assert ev['coords'] == [] and ev['bgs'] == [] and len(ob) == 3 and ob[0][0] == 0x75 and ob[1][0] == 0x76 and ob[2][0] == 0x2F
    assert (ob[2][9] | ob[2][10] << 8) == FUJI_OLD and ob[2][11:13] == b'\xff\xff'
    assert rom[fo(SB, JJ):fo(SB, JJ) + 2] == b'\x47\x4c'
    # スクリプトは $A1 に（$7B は のこり 少ない）。$7B には 4 バイトの farsjump だけ
    cb = K5.Bank(rom, K5.CODE)
    def far(b_, a_): return bytes([0x04, b_]) + w16(a_)
    ce = cb.put(b'\x90')
    m4 = cb.put(bytes([0x0C, 0x0C, 0x0C, 0x0C, 0x47])); m3 = m4 + 1
    S = {}; JJS = {}
    for lab, jess, jam, jface, mface, pface in (('cL', m3, m4, DOWN, LEFT, UP), ('cR', m4, m3, RIGHT, DOWN, LEFT)):
        a_ = cb.put(bytes([0x31]) + w16(EV_JJ) + bytes([0x09]) + w16(ce) +
                    bytes([0x7E, MUS_ROCKET, 0x00, 0x75, 0, UP,
                           0x68, JESSIE]) + w16(jess) + bytes([0x68, JAMES]) + w16(jam) +
                    bytes([0x75, JESSIE, jface, 0x75, JAMES, mface, 0x75, 0, pface]) + far(SB, JJ))
        S[lab] = bk.put(far(K5.CODE, a_))
        JJS[lab] = (S[lab], a_, jess, jam)
    fn = cb.put(bytes([0x31]) + w16(EV_JJ) + bytes([0x08, 0, 0, 0x33]) + w16(EV_FUJI_GONE) + far(SB, FUJI_OLD) + far(SB, JJ))
    o_ = fo(K5.CODE, fn); rom[o_ + 4:o_ + 6] = w16(fn + 13)
    fuji = bk.put(far(K5.CODE, fn))
    for x, y, lab in ((10, 12, 'cL'), (11, 12, 'cR')):
        ev['coords'].append(bytes([0xFF, y, x, 0]) + w16(S[lab]) + b'\0\0')
    o = bytearray(ob[2]); o[9:11] = w16(fuji); o[11:13] = w16(EV_FUJI_GONE); ev['objects'][2] = bytes(o)
    rom[ao + 9:ao + 11] = w16(bk.put(TU.build_events(ev)))
    if ctx is not None:      # 第139弾：2人が 歩く マス（ムサシ・コジロウの 位置から 下へ 3／4 歩）
        js, jm = ob[0], ob[1]
        def walk(o_, n): return [(o_[2] - 4, o_[1] - 4 + k) for k in range(1, n + 1)]
        ctx['k138_jj'] = {x: (JJS[lab][0], JJS[lab][1], walk(js, 3 if JJS[lab][2] == m3 else 4) + walk(jm, 3 if JJS[lab][3] == m3 else 4))
                          for x, lab in ((10, 'cL'), (11, 'cR'))}
    # 5F：結界の スクリプト
    zo = fo(SB, ZONE_OLD)
    old = bytes([0x31]) + w16(EV_ZONE) + bytes([0x09]) + w16(ZONE_OLD + 18) + bytes([0x33]) + w16(EV_ZONE) + bytes([0x47, 0x4C]) + w16(ZONE_TEXT) + \
        bytes.fromhex('53490f1b0090') + bytes([0x32]) + w16(EV_ZONE) + b'\x90'
    assert rom[zo:zo + len(old)] == old, rom[zo:zo + 23].hex()
    ze = cb.put(b'\x90')
    za = cb.put(bytes([0x31]) + w16(EV_ZONE) + bytes([0x09]) + w16(ze) + bytes([0x33]) + w16(EV_ZONE) +
                bytes([0x0F]) + w16(SP_HEAL) + bytes([0x7E, MUS_HEAL, 0x00, 0x0F]) + w16(SP_FADE_OUT_WHITE) +
                bytes([0x8A, 16, 0x0F]) + w16(SP_FADE_IN_WHITE) + bytes([0x8A, 90, 0x0F]) + w16(SP_RESTART_MUSIC) +
                bytes([0x47, 0x4B, SB]) + w16(ZONE_TEXT) + bytes([0x53, 0x49, 0x90]))
    zone = ZONE_OLD; rom[zo:zo + 4] = far(K5.CODE, za)      # 元の 結界の スクリプトの 頭を farsjump に
    h, ao = TU.header(rom, *T5F); assert rom[ao + 6] == SB
    ev5 = TU.read_events(rom, SB, r16(rom, ao + 9))
    assert len(ev5['coords']) == 16 and ev5['bgs'] == []
    ev5['coords'] = [bytes([0xFF, y, x, 0]) + w16(zone) + b'\0\0' for (x, y) in ((10, 8), (11, 8), (10, 9), (11, 9))] + \
                    [bytes([0xFF, y, x, 0]) + w16(REARM) + b'\0\0' for (x, y) in ((10, 7), (11, 7), (9, 8), (9, 9), (12, 8), (12, 9), (10, 10), (11, 10))]
    # その場で 書きなおす（座標イベントが 4 つ へった 分に 隠しアイテムの データも 入る）
    st, en = ev5['range']; assert st == fo(SB, r16(rom, ao + 9))
    ev5['bgs'] = [bytes([12, 4, 7, 0, 0])]
    n0 = len(TU.build_events(ev5)); ia = r16(rom, ao + 9) + n0
    ev5['bgs'] = [bytes([12, 4, 7]) + w16(ia)]
    data = TU.build_events(ev5) + w16(EV_ELIXER) + bytes([ELIXER])
    assert len(data) <= en - st, (len(data), en - st)
    rom[st:en] = data + bytes(en - st - len(data))
    log.append('第138弾 1：タワー 7F の ムサシと コジロウ・フジ老人（$%X）、5F の 結界と ピーピーエイダー（$%X）' % (EV_FUJI_GONE, EV_ELIXER))


# ---------------------------------------------------------------- 2 ポケモンセンター
STD, FB = 0x36, 0x49
FW_BANK, FW_DESIRED, FW_UPDATE, W_FW_BALL = 0x4B, 0x42C5, 0x43A7, 0xD789
HIDE = 0xC8F8
SCRIPT_VAR = 0xD165
SFX_FULL_HEAL = 0x05


def heal(rom, log, ctx=None):
    j = fo(STD, 0x40BE); assert rom[j] == 0x04 and rom[j + 1] == FB
    base = r16(rom, j + 2); s = fo(FB, base)
    assert rom[s] == 0x0E and rom[s + 1] == FB and rom[s + 4] == 0x09, rom[s:s + 8].hex()
    get_var = r16(rom, s + 2); fast = r16(rom, s + 5)
    anim = bytes(rom[s + 7:s + 7 + 26]); assert rom[s + 33:s + 37] == bytes([0x04, STD, 0xD8, 0x40])
    e = fo(STD, 0x40F8); assert rom[e] == 0x04 and rom[e + 1] == FB
    endold = r16(rom, e + 2)
    assert rom[fo(FB, endold):fo(FB, endold) + 8] == bytes([0x8A, 0x0A, 0x53, 0x49, 0x75, 0x00, 0x00, 0x90])
    # Fw_Desired の 頭（ldh a,[hCGB] / and a / jr z, .no）→ call hook（$C8F8 が 0 で なければ z ＝ 連れ歩かない）
    d = fo(FW_BANK, FW_DESIRED); assert rom[d:d + 4] == bytes([0xF0, 0xE8, 0xA7, 0x28])
    fb = K5.Bank(rom, FW_BANK)
    hk = fb.put(bytes([0xFA]) + w16(HIDE) + bytes([0xA7, 0x20, 0x04, 0xF0, 0xE8, 0xA7, 0xC9, 0xAF, 0xC9]))
    rom[d:d + 3] = bytes([0xCD]) + w16(hk)
    b = K5.Bank(rom, FB)
    upd = b.put(bytes([0x3E, 0x25, 0x21, 0x10, 0x7E, 0xCF,                       # 第139弾：人を 動かし（$25:$7E10）
                       0x21, 0xDF, 0xCF, 0x7E, 0xF5, 0xCB, 0xC6, 0xCD, 0x1C, 0x19,  # wVramState bit0 を 立てて UpdateSprites
                       0xF1, 0xEA, 0xDF, 0xCF, 0xFA]) + w16(W_FW_BALL) +
                bytes([0x3D, 0xFE, 0x02, 0x9F, 0xE6, 0x01, 0xEA]) + w16(SCRIPT_VAR) + b'\xC9')
    on = b.put(bytes([0x3E, 0x01, 0xEA]) + w16(HIDE) + bytes([0xC3]) + w16(upd))
    off = b.put(bytes([0xAF, 0xEA]) + w16(HIDE) + b'\xC9')
    # みる：callasm on / .l: pause 1 / callasm upd / iftrue .l（ボールの アニメが 終わるまで）/ 回復の アニメ / 戻る
    watch = b.put(bytes([0x0E, FB]) + w16(on) + bytes([0x8A, 0x01, 0x0E, FB]) + w16(upd) + bytes([0x09, 0, 0]) + anim + bytes([0x04, STD, 0xD8, 0x40]))
    o = fo(FB, watch + 4 + 7); assert rom[o - 1] == 0x09; rom[o:o + 2] = w16(watch + 4)   # iftrue の 行き先（第139弾で 直した：前は 命令を こわして いた）
    # みない：HealParty / playsound SFX_FULL_HEAL / waitsfx
    fast2 = b.put(bytes([0x0F]) + w16(SP_HEAL) + bytes([0x84, SFX_FULL_HEAL, 0x00, 0x85, 0x04, STD, 0xD8, 0x40]))
    new = b.put(bytes([0x0E, FB]) + w16(get_var) + bytes([0x09]) + w16(fast2) + bytes([0x03]) + w16(watch))
    rom[j + 2:j + 4] = w16(new)
    end = b.put(bytes([0x0E, FB]) + w16(off) + bytes([0x8A, 0x0A, 0x53, 0x49, 0x75, 0x00, 0x00, 0x90]))
    rom[e + 2:e + 4] = w16(end)
    if ctx is not None: ctx['k138_heal'] = {'bank': FB, 'on': on, 'off': off, 'upd': upd}
    log.append('第138弾 2：ポケモンセンター（みる：連れ歩きを ボールに、みない：SFX_FULL_HEAL）$%02X:$%04X' % (FB, new))


# ---------------------------------------------------------------- 3 ゲームコーナー
GC = (21, 19)
GC_COINS = [(0, 8), (1, 16), (3, 11), (3, 14), (4, 12), (9, 12), (9, 15), (16, 14), (10, 16), (11, 7), (15, 8)]


def coins(rom, log):
    h, ao = TU.header(rom, *GC); sb = rom[ao + 6]; assert sb == K5.COPY7A
    ev = TU.read_events(rom, sb, r16(rom, ao + 9))
    bk = K5.Bank(rom, sb, [GC] + K5.HIDEOUT)
    n = 0; bgs = []
    for g in ev['bgs']:
        y, x, t = g[0], g[1], g[2]
        if (x, y) in GC_COINS:
            assert t == 0, (x, y, t)
            p = g[3] | g[4] << 8; q = fo(sb, p); s = q
            if rom[q] == 0x04: s = fo(rom[q + 1], r16(rom, q + 2))
            assert rom[s] == 0x31 and rom[s + 3] == 0x09, rom[s:s + 6].hex()
            g = bytes([y, x, 6]) + w16(bk.put(rom[s + 1:s + 3] + w16(p))); n += 1
        bgs.append(g)
    assert n == 11, n
    ev['bgs'] = bgs
    rom[ao + 9:ao + 11] = w16(bk.put(TU.build_events(ev)))
    log.append('第138弾 3：ゲームコーナーの コイン %d か所 → BGEVENT_IFNOTSET' % n)


# ---------------------------------------------------------------- 4 かくとう道場
DOJO_BANK, BEAT_MASTER, DEX = 0x65, 0x9D2, 0x6A1C
SET_SEEN, FADE_TO_MENU, EXIT_ALL_MENUS = 0x3530, 0x2BCA, 0x2BEE
W_DEX_MON, H_SCY = 0xD143, 0xD2
MSG = 'しはんの　だいじな\nかくとう　ポケモン　みたいだ'


def dojo(rom, log):
    o = fo(DOJO_BANK, DEX)
    exp = bytes([0xFA, 0x65, 0xD1, 0x3D, 0xCD, 0x30, 0x35, 0xCD, 0xCA, 0x2B, 0xFA, 0x65, 0xD1, 0xEA, 0x43, 0xD1,
                 0x3E, 0x3E, 0x21, 0x69, 0x79, 0xCF, 0xCD, 0xEE, 0x2B, 0xC9])
    assert rom[o:o + len(exp)] == exp, rom[o:o + 26].hex()
    bk = K5.Bank(rom, DOJO_BANK)
    t = bk.put(text(MSG)); nt = bk.put(bytes([0x52]) + w16(t))
    sv = SCRIPT_VAR
    code = [0xFA, sv & 0xFF, sv >> 8, 0x3D, 0xCD, SET_SEEN & 0xFF, SET_SEEN >> 8,
            0xCD, FADE_TO_MENU & 0xFF, FADE_TO_MENU >> 8,
            0xF0, H_SCY, 0xF5,
            0x21, 0xE0, 0x9B, 0x0E, 0x20,
            0xF0, 0x41, 0xE6, 0x02, 0x20, 0xFA,
            0x3E, 0x7F, 0x22, 0x0D, 0x20, 0xF4,
            0x3E, 0x01, 0xE0, 0x4F,
            0x21, 0xE0, 0x9B, 0x0E, 0x20,
            0xF0, 0x41, 0xE6, 0x02, 0x20, 0xFA,
            0xAF, 0x22, 0x0D, 0x20, 0xF5,
            0xAF, 0xE0, 0x4F,
            0x3E, 0xFC, 0xE0, H_SCY,
            0xFA, sv & 0xFF, sv >> 8, 0xEA, W_DEX_MON & 0xFF, W_DEX_MON >> 8,
            0x3E, 0x3E, 0x21, 0x69, 0x79, 0xCF,
            0xF1, 0xE0, H_SCY,
            0xCD, EXIT_ALL_MENUS & 0xFF, EXIT_ALL_MENUS >> 8, 0xC9]
    dexc = bk.put(bytes(code))
    B = bytes(rom[fo(DOJO_BANK, 0x4000):fo(DOJO_BANK, 0x8000)])
    q = B.find(bytes([0xB6, 0x77, 0xCD, DEX & 0xFF, DEX >> 8, 0xE1, 0xF1, 0x77, 0xC9])); assert q > 0
    q += fo(DOJO_BANK, 0x4000); rom[q + 3:q + 5] = w16(dexc)
    h, ao = TU.header(rom, 25, 3); sb = rom[ao + 6]; assert sb == DOJO_BANK
    ev = TU.read_events(rom, sb, r16(rom, ao + 9)); nb = 0
    for ob in ev['objects']:
        if ob[0] != 0x79: continue
        q = fo(sb, ob[9] | ob[10] << 8); hd = bytes(rom[q:q + 14])
        assert hd[0] == 0x31 and r16(hd, 1) == BEAT_MASTER and hd[3] == 0x08 and hd[6] == 0x1B and hd[10] == 0x0E and hd[11] == DOJO_BANK, hd.hex()
        rom[q:q + 14] = hd[6:10] + hd[10:14] + bytes([0x31]) + w16(BEAT_MASTER) + bytes([0x08]) + w16(nt); nb += 1
    assert nb == 2
    log.append('第138弾 4：かくとう道場の ボール：図鑑が 先、勝つ 前は「しはんの だいじな…」、図鑑は 4ドット 下（$65:$%04X）' % dexc)


SCRIPT_VAR = 0xD165


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    tower(rom, log, ctx)
    heal(rom, log, ctx)
    coins(rom, log)
    dojo(rom, log)
    return rom
