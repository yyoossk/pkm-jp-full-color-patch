"""報告の 直し（第144弾。クリスタル版 カントー＆ジョウトの キット「報告の直し_第144弾」から。銀の アドレスで）
 1 シルフカンパニー：
   ・スクリプトの バンク $7A に 空きが ない → $7A を あいて いる バンク SILPH_COPY に 写し（K5.copy_bank：この 3つの マップが
     使わない 所は 0）、5F（26,27）・9F（26,31）・11F（26,33）の スクリプトの バンクを そちらに。
     ※ 今後 5F・9F・11F の スクリプトを 直す ときは SILPH_COPY の ほうを 書きかえる（$7A の ほうは もう 使われない）。
   ・赤と 同じ 落とし物：5F (12,3) ピーピーエイダー（フラグ $A50）、9F (2,15) まんたんのくすり（フラグ $A51）。
   ・11F 社長室の パソコン：(10,12) を 上向きに 調べると パソコン（special PokemonCenterPC）。
   ・11F の サカキ（人 4）：右 (7,12) に いる ときは 向き合って から 話す（戦いの あとも）。戦いの あとは アジトと 同じく
     暗く なる → 消える → 明るく もどる（金銀の special：47 FadeOutToBlack・50 ReloadSpritesNoPalettes・49 FadeInFromBlack）。
   ・曲は 銀では もう 赤の 曲（phase_sound4_red：シルフ $6D・発電所 $6A）なので 直さない。
 2 ものまねむすめの 家 2F（25,12）：
   ・ピッピにんぎょう：もって いると 何も 聞かずに 受け取り、金銀の わざマシン31（どろかけ）を わたして いた（$65:$6F0C）。
     → 赤の あいさつの あと「ピッピにんぎょうを あげますか？」、はい → お礼に その場で ものまねを 教える、いいえ → 「そっかー…… ざんねーん！」。
     もらった 印は もとの $9D6。
   ・2回目からの「何度でも 教える」（phase_zzzz_tutor）は、使われて いない 写し（$D9:$6A59・$9DA）に つないで いたので
     ここ（$65:$6EF9・$9D6）に 直した（phase_zzzz_tutor の NPCS）。
   ・赤と 同じ 落とし物：(1,1) きんのたま（フラグ $A52）。銀の この 部屋では (1,1) は 本だなの 右（(0,1) と 同じ 本だなの 文）
     なので、(1,1) の ほうを 落とし物に する。
 3 人の 多い 部屋の 重さ：画面の 行ごとの 割りこみ（rSTAT の h-blank、はじめに 1回 8 に する）が、演出を 使って いない
   とき（hLCDCPointer $FFC8 ＝ 0）も 毎フレーム 144回 動いて いた。道場で 1歩 17コマ（外は 16コマ）。
   → VBlank の 最後（GameTimer を よぶ 所 $0168）で、hLCDCPointer ≠ 0 なら rSTAT＝8、0 なら 0。
     銀の バンク 0 に 空きが ないので、使われて いない VBlank_Unused（hVBlank＝3、どこからも 書かれない）の 頭 $02C4 に 置き、
     表（$0170）の 3番を VBlank_Normal（$0180）に。時計機能なし版（tools/mbc5.py）は $0168 の 行き先を 読んで その 先に つなぐ。
 4 トレーナーカードの カントーの バッジの 絵：phase_zzzzzzzzz_k134 の 中（絵 4・5 を 入れかえ）。
 5 状態異常の 表示：
   (a) リュックから ボールを 投げた あと：_ReturnToBattle_UseBall（$09:$7663〜）が 戦闘の 画面を 作りなおす とき、
       状態異常の ますの 色（自分は VRAM バンク1 の 文字 $7C〜$7E）が 消え、自分の 状態は HP の バーの タイル、相手は 黒に なって いた。
       → 最後（$09:$7692：LoadStandardMenuHeader・WaitBGMap・SetDefaultBGPAndOBP）の あとに UpdateBattleHuds（$3B3B）と WaitBGMap。
   (b) 手持ちの 画面で 状態異常を 治した とき：src/partycells_silver.asm（色が 変わる ますを ApplyAttrmap の 前に 空白に）。
 6 セキチクの ラプラス：銀では 第127弾で 消して いる ので 直さない。"""
import os, sys, importlib, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'tools'))
from gsc import fo
TU = importlib.import_module('phase_zzzz_tutor')
K5 = importlib.import_module('phase_zzzzzzzzzz_k135')
K9 = importlib.import_module('phase_zzzzzzzzzzzzz_k139')
K12 = importlib.import_module('phase_zzzzzzzzzzzzzzzz_k142')
Asm, R, w16, r16, find1 = K9.Asm, K12.R, K12.w16, K12.r16, K12.find1
CODE = K5.CODE

# ---------------------------------------------------------------- 1 シルフカンパニー
SB, SILPH_COPY = 0x7A, 0xD5
F5, F9, F11 = (26, 27), (26, 31), (26, 33)
FLAG_ELIXER, FLAG_MAXPOT, FLAG_NUGGET = 0xA50, 0xA51, 0xA52
ELIXER, MAX_POTION, NUGGET, POKE_DOLL, MIMIC = 0x41, 0x0F, 0x24, 0x25, 0x66
BG_UP, BG_ITEM = 1, 7
SP_PC, SP_FADEOUT, SP_FADEIN, SP_RELOADSPR = 28, 47, 49, 50
GIO, GIO_FLAG, GIO_SCRIPT, GIO_MOVE = 4, 0x0C2B, 0x7345, 0x736B
TXT_BEFORE, TXT_AFTER, TXT_WIN = 0x7587, 0x75F2, 0x7662
W_X = 0xD9C9
LEFT, RIGHT = 2, 3


def silph(rom, log):
    o = fo(SB, GIO_SCRIPT)
    old = bytes.fromhex('312b0c096a73474c8775534968046b73636276' '00005d47025e5f474cf27553496d04332b0c' '90')
    assert rom[o:o + len(old)] == old, rom[o:o + len(old)].hex()
    ev11 = K5.events(rom, *F11)[2]
    assert [r16(c, 4) for c in ev11['coords']][3:] == [0x733F, 0x7342], ev11['coords']
    assert ev11['objects'][GIO - 2][0] == 0x3F and r16(ev11['objects'][GIO - 2], 11) == GIO_FLAG
    bk = K5.copy_bank(rom, SB, SILPH_COPY, [F5, F9, F11])
    d5 = bk.put(w16(FLAG_ELIXER) + bytes([ELIXER]))
    d9 = bk.put(w16(FLAG_MAXPOT) + bytes([MAX_POTION]))
    pc = bk.put(bytes([0x47, 0x0F]) + w16(SP_PC) + bytes([0x49, 0x90]))
    a = Asm()
    a.label('gio'); a.db(0x31, w16(GIO_FLAG), 0x09, 'done')
    a.db(0x47, 0x4C, w16(TXT_BEFORE), 0x53, 0x49)
    a.db(0x68, GIO, w16(GIO_MOVE))
    a.db(0x00, 'face')                                                   # scall
    a.db(0x63, w16(TXT_WIN), 0, 0)                                        # winlosstext
    a.db(0x5D, 0x47, 0x02, 0x5E, 0x5F)                                    # loadtrainer・startbattle・reloadmapafterbattle
    a.db(0x00, 'face')
    a.db(0x47, 0x4C, w16(TXT_AFTER), 0x53, 0x49)
    a.db(0x0F, w16(SP_FADEOUT), 0x0F, w16(SP_RELOADSPR))
    a.db(0x6D, GIO, 0x33, w16(GIO_FLAG))
    a.db(0x8A, 15, 0x0F, w16(SP_FADEIN))
    a.label('done'); a.db(0x90)
    a.label('face'); a.db(0x19, w16(W_X), 0x07, 7, 'fe')                 # 右（7,12）なら 向き合う
    a.db(0x75, 0, LEFT, 0x75, GIO, RIGHT)
    a.label('fe'); a.db(0x90)
    ga = a.place(bk)['gio']
    for (G, M), add, cptr in ((F5, [(12, 3, BG_ITEM, d5)], None), (F9, [(2, 15, BG_ITEM, d9)], None),
                              (F11, [(10, 12, BG_UP, pc)], {0x733F: ga, 0x7342: ga})):
        ev = K5.events(rom, G, M)[2]
        for (x, y, t, p) in add:
            assert not any(b[0] == y and b[1] == x for b in ev['bgs']), (G, M, x, y)
            ev['bgs'].append(bytes([y, x, t]) + w16(p))
        if cptr:
            ev['coords'] = [c[:4] + w16(cptr.get(r16(c, 4), r16(c, 4))) + c[6:] for c in ev['coords']]
        K5.set_events(rom, G, M, ev, bk)
    log.append('第144弾 1：シルフ 5F・9F・11F の スクリプトの バンク $7A → 写し $%02X、落とし物 5F (12,3)・9F (2,15)、'
               '社長室の パソコン (10,12)、サカキ（向き合う・暗転 $%02X:%04X）' % (SILPH_COPY, SILPH_COPY, ga))


# ---------------------------------------------------------------- 2 ものまねむすめ
CC_MAP, CC_BANK = (25, 12), 0x65
CC_DOLL, CC_HI = 0x6F0C, 0x6F38
GOT_DOLL = 0x09D6


def copycat(rom, log, ctx):
    o = fo(CC_BANK, CC_DOLL)
    assert rom[o:o + 17] == bytes.fromhex('4cba6f549ddf01081e6f20250133d60949'), rom[o:o + 17].hex()
    q = fo(CC_BANK, 0x6EF9) + 5                                           # 何度でも 教える（tutor）の あとの もとの 流れ
    assert rom[q:q + 9] == bytes([0x09, 0x24, 0x6F, 0x21, POKE_DOLL, 0x09]) + w16(CC_DOLL) + b'\x4c', rom[q:q + 9].hex()
    assert r16(rom, q + 9) == CC_HI
    mt = ctx['kt_movetutor']; TB = TU.CODE_BANK
    a = Asm()
    a.label('doll'); a.db(0x4B, CC_BANK, w16(CC_HI), 0x54)              # farwritetext（赤の あいさつ）・promptbutton
    a.db(0x4C, 'ask', 0x4E, 0x08, 'keep')
    a.db(0x20, POKE_DOLL, 0x01, 0x33, w16(GOT_DOLL))                     # takeitem・setevent
    a.db(0x4C, 'thx', 0x4E, 0x08, 't_no')
    a.db(0x15, MIMIC, 0x0E, TB, w16(mt), 0x06, 0, 't_ok')                # setval・callasm KT_MoveTutor・ifequal 0
    a.label('t_no'); a.db(0x4C, 'no', 0x53, 0x49, 0x90)
    a.label('t_ok'); a.db(0x4C, 'ok', 0x53, 0x49, 0x90)
    a.label('keep'); a.db(0x4C, 'keep_t', 0x53, 0x49, 0x90)
    for k, s in (('ask', 'ピッピにんぎょうを<L>あげますか？'),
                 ('thx', 'わあー！<L>ピッピにんぎょう　くれるのー！<PARA>うれしーい！<PARA><……>じゃあねー！<L>おれいに　あたしの　だいすきな'
                         '<PARA>ものまねを<L>おしえて　あげるー！<PARA>ものまねを<L>おぼえさせる？'),
                 ('ok', 'ものまねって<L>たのしいよねー！<PARA>また　いつでも<L>おしえて　あげるー！'),
                 ('no', 'そっかー<……><PARA>おぼえさせたく　なったら<L>いつでも　はなしかけてね！'),
                 ('keep_t', 'そっかー<……><L>ざんねーん！')):
        a.label(k); a.db(R(s))
    Lb = a.place(K5.Bank(rom, CODE))
    rom[o:o + 4] = bytes([0x04, CODE]) + w16(Lb['doll'])
    # 落とし物 (1,1)
    ao, b, ev = K5.events(rom, *CC_MAP); assert b == CC_BANK
    hit = [i for i, g in enumerate(ev['bgs']) if g[0] == 1 and g[1] == 1]
    assert len(hit) == 1 and ev['bgs'][hit[0]][2] == 0 and any(g[0] == 1 and g[1] == 0 for g in ev['bgs'])
    dn = K5.Bank(rom, CC_BANK).put(w16(FLAG_NUGGET) + bytes([NUGGET]))
    ev['bgs'][hit[0]] = bytes([1, 1, BG_ITEM]) + w16(dn)
    K5.set_events(rom, *CC_MAP, ev, K5.Bank(rom, CC_BANK), inplace=True)
    log.append('第144弾 2：ものまねむすめ（ピッピにんぎょうを 聞いて その場で ものまね、$%02X:%04X）・きんのたま (1,1)' % (CODE, Lb['doll']))


# ---------------------------------------------------------------- 3 h-blank の 割りこみ
VB_CALL, VB_TABLE, VB_UNUSED, VB_NORMAL, GAME_TIMER = 0x0168, 0x0170, 0x02C4, 0x0180, 0x1EA7
STAT_CODE = bytes([0xF0, 0xC8,        # ldh a, [hLCDCPointer]
                   0xA7,              # and a
                   0x28, 0x02,        # jr z, .off（a ＝ 0）
                   0x3E, 0x08,        # ld a, 8（h-blank の 割りこみ）
                   0xE0, 0x41,        # .off: ldh [rSTAT], a
                   0xC3]) + w16(GAME_TIMER)


def speed(rom, log):
    assert rom[VB_CALL:VB_CALL + 3] == bytes([0xCD]) + w16(GAME_TIMER)
    tb = [r16(rom, VB_TABLE + 2 * i) for i in range(8)]
    assert tb == [0x0180, 0x01F4, 0x02B0, 0x02C4, 0x0255, 0x0278, 0x0180, 0x0180], [hex(x) for x in tb]
    assert rom[VB_UNUSED:VB_UNUSED + 5] == bytes.fromhex('f09d3ce09d')          # VBlank_Unused（hVBlankCounter を ふやす）
    assert not re.search(rb'\x3e\x03\xe0\xa0', bytes(rom))                     # hVBlank ＝ 3 に する 所は ない
    assert rom[0x041B:0x0421] == bytes.fromhex('f5f0c8a7280f')                 # LCD：hLCDCPointer ＝ 0 なら もどる だけ
    rom[VB_TABLE + 6:VB_TABLE + 8] = w16(VB_NORMAL)
    rom[VB_UNUSED:VB_UNUSED + len(STAT_CODE)] = STAT_CODE
    rom[VB_CALL + 1:VB_CALL + 3] = w16(VB_UNUSED)
    log.append('第144弾 3：h-blank の 割りこみは hLCDCPointer ≠ 0 の 間 だけ（VBlank の 最後 $0168 → $%04X）' % VB_UNUSED)


# ---------------------------------------------------------------- 5 状態異常の 表示
BALL_TAIL = (0x09, 0x7692)
LOAD_MENU, WAIT_BGMAP, SET_DEFAULT_PALS, UPDATE_HUDS = 0x1B8D, 0x33AE, 0x34A8, 0x3B3B
PARTY_STUB = (0x02, 0x7F20)


def status(rom, log):
    import asmpatch
    o = fo(*BALL_TAIL)
    assert rom[o - 6:o + 9] == bytes.fromhex('cde334cd611a') + bytes([0xCD]) + w16(LOAD_MENU) + bytes([0xCD]) + w16(WAIT_BGMAP) + \
        bytes([0xC3]) + w16(SET_DEFAULT_PALS), rom[o - 6:o + 9].hex()
    assert rom[UPDATE_HUDS:UPDATE_HUDS + 13] == bytes.fromhex('3e0f21a55dcf3e0f21985ecfc9')
    code = b''.join(bytes([0xCD]) + w16(x) for x in (LOAD_MENU, WAIT_BGMAP, SET_DEFAULT_PALS, UPDATE_HUDS, WAIT_BGMAP)) + b'\xc9'
    a = K5.Bank(rom, CODE).put(code)
    rom[o:o + 9] = bytes([0x3E, CODE, 0x21]) + w16(a) + bytes([0xCF, 0xC9, 0, 0])
    # (b) 手持ちの 画面
    p = fo(*PARTY_STUB)
    assert rom[p:p + 9] == bytes.fromhex('3e4821524ecfc3cb5a'), rom[p:p + 9].hex()
    SIZE = 200
    code = K5.Bank(rom, CODE).put(b'\xff' * SIZE)
    src = open(os.path.join(H, 'src', 'partycells_silver.asm'), encoding='utf-8').read()
    d = dict(CODEM=code, BANKM=CODE, SIZE=SIZE, StatusColor_Party=r16(rom, p + 3))
    src = ''.join('DEF %s EQU $%X\n' % kv for kv in d.items()) + src
    asmpatch.overlay(rom, src)
    rom[p + 1] = CODE; rom[p + 3:p + 5] = w16(code)
    log.append('第144弾 5：ボールを 投げた あと 状態異常を かきなおす（$09:%04X → $%02X:%04X）・手持ちの 画面の 状態の ます（$%02X:%04X）'
               % (BALL_TAIL[1], CODE, a, CODE, code))


def apply(rom, ctx):
    log = ctx.setdefault('log', [])
    silph(rom, log)
    copycat(rom, log, ctx)
    speed(rom, log)
    status(rom, log)
    return rom
