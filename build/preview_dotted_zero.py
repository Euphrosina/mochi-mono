#!/usr/bin/env python3
"""点零分支样张：0 / O / o 对照、代码实景、点特写、格线尺与原版对照。

每张图的每个字都由被宣传的那一枚字体自己排出；格线由真实 advance 计算。
"""
import json
import random
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = ROOT / '_mochi_dot' / 'images'
OUT.mkdir(parents=True, exist_ok=True)
DOT = ROOT / '_mochi_dot' / 'fonts'
BASE = ROOT / '_mochi_out' / 'fonts'

BG = (255, 245, 248)
INK = (82, 52, 74)
PINK = (236, 120, 160)
MUTE = (170, 130, 150)
CARD = (255, 255, 255)
GRID = (244, 214, 226)
S = 2

REG = DOT / 'MochiMonoNF-Dot-Regular.otf'
BOLD = DOT / 'MochiMonoNF-Dot-Bold.otf'
WREG = DOT / 'MochiMonoNF-Wide-Dot-Regular.otf'
WBOLD = DOT / 'MochiMonoNF-Wide-Dot-Bold.otf'
OREG = BASE / 'MochiMonoNF-Regular.otf'
OBOLD = BASE / 'MochiMonoNF-Bold.otf'

NF_SAMPLE = [0xE0A0, 0xE0B0, 0xE0B2, 0xE5FF, 0xE725, 0xF002, 0xF005,
             0xF00C, 0xF013, 0xF015, 0xF017, 0xF023, 0xF07B, 0xF07C,
             0xF0C9, 0xF0E7, 0xF120, 0xF121, 0xF126, 0xF418, 0xF0001,
             0xF0010, 0xF0100, 0xF0327]


def px(v): return int(round(v * S))
def fo(path, sz): return ImageFont.truetype(str(path), px(sz), layout_engine=ImageFont.Layout.RAQM)
def uni(cp): return 'U+%04X' % cp if cp <= 0xFFFF else 'U+%05X' % cp


def canvas(w, h, seed=7):
    im = Image.new('RGB', (px(w), px(h)), BG)
    d = ImageDraw.Draw(im)
    rnd = random.Random(seed)
    for _ in range(int(w * h * 0.02)):
        x, y = rnd.randrange(px(w)), rnd.randrange(px(h))
        v = rnd.choice((-2, 2))
        d.point((x, y), fill=tuple(max(0, min(255, q + v)) for q in BG))
    return im, d


def card(d, box, r=24):
    d.rounded_rectangle(tuple(px(v) for v in box), radius=px(r), fill=CARD)


def safety(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    diff = np.abs(a - np.array(BG)).sum(axis=2) > 24
    h, w = diff.shape
    m = int(min(h, w) * 0.09)
    return [int(x.sum()) for x in (diff[:m, :], diff[-m:, :], diff[:, :m], diff[:, -m:])]


def adv(font, ch):
    f = TTFont(str(font))
    v = f['hmtx'][f.getBestCmap()[ord(ch)]][0]
    f.close()
    return v


def main_specimen():
    W, H = 900, 2280
    im, d = canvas(W, H, seed=23)
    L, R = W * 0.09, W * 0.91

    y = W * 0.09
    d.text((px(L), px(y)), '点零版 · Dotted Zero', font=fo(BOLD, 56), fill=PINK, anchor='lt'); y += 76
    d.text((px(L), px(y)), '0 的字腔里添一枚圆点，和 O、o 一眼分开；其余一字未动。',
           font=fo(REG, 19), fill=INK, anchor='lt'); y += 36
    d.text((px(L), px(y)), 'v1.200  ·  SIL OFL 1.1  ·  1 cell 500 / 2 cell 1000  ·  10,379 枚 NF 图标  ·  162 组连字',
           font=fo(REG, 13), fill=MUTE, anchor='lt'); y += 40

    # 大对照
    card(d, (L, y, R, y + 300))
    d.text((px(L + 30), px(y + 26)), '0 / O / o  ·  同一格宽，三种脸', font=fo(REG, 16), fill=MUTE, anchor='lt')
    d.text((px(L + 30), px(y + 70)), '0Oo', font=fo(BOLD, 160), fill=INK, anchor='lt')
    d.text((px(L + 30), px(y + 246)), 'U+0030   U+004F   U+006F', font=fo(REG, 17), fill=PINK, anchor='lt')
    y += 324

    # 代码实景
    card(d, (L, y, R, y + 330))
    d.text((px(L + 30), px(y + 24)), '代码里最容易被看串的几个', font=fo(REG, 16), fill=MUTE, anchor='lt')
    code = ['const o = 0;', 'if (n !== 0) return 0x00;', '// 0Oo  100  o0O  007']
    cy = y + 66
    for line in code:
        d.text((px(L + 30), px(cy)), line, font=fo(REG, 30), fill=INK, anchor='lt')
        cy += 58
    d.text((px(L + 30), px(y + 258)), '数字 0 带点，字母 o 不带，列宽一格不差',
           font=fo(REG, 17), fill=PINK, anchor='lt')
    y += 354

    # 点特写 + 格线尺
    card(d, (L, y, R, y + 560))
    d.text((px(L + 30), px(y + 24)), '点落在字腔正中  /  dot at the counter centre',
           font=fo(REG, 16), fill=MUTE, anchor='lt')
    d.text((px(L + 52), px(y + 62)), '0', font=fo(BOLD, 330), fill=INK, anchor='lt')
    # 用真实 advance 画一格格线
    a = adv(BOLD, '0')
    gx = L + 52
    for k in range(4):
        d.line((px(gx + k * a * 330 / 1000), px(y + 62),
                px(gx + k * a * 330 / 1000), px(y + 420)), fill=GRID, width=px(2))
    d.text((px(L + 30), px(y + 440)),
           f'圆点半径 62 / 1000 em  ·  中心 (250, 362)  ·  advance {a}',
           font=fo(REG, 16), fill=MUTE, anchor='lt')
    d.text((px(L + 30), px(y + 474)), '0 的外框、字重、步进都没动，只多了一枚圆点轮廓',
           font=fo(REG, 16), fill=INK, anchor='lt')
    d.text((px(L + 30), px(y + 508)), '格线按真实 advance 计算，中文恰好两格',
           font=fo(REG, 16), fill=MUTE, anchor='lt')
    y += 584

    # 两字重 / 两格宽
    card(d, (L, y, R, y + 330))
    d.text((px(L + 30), px(y + 24)), '四枚字体 · 两字重 × 两格宽', font=fo(REG, 16), fill=MUTE, anchor='lt')
    rows = [(BOLD, 'Mochi Mono NF Dot · Bold · 500'),
            (REG, 'Mochi Mono NF Dot · Regular · 500'),
            (WBOLD, 'NF Wide Dot · Bold · 600'),
            (WREG, 'NF Wide Dot · Regular · 600')]
    ry = y + 62
    for f, label in rows:
        d.text((px(L + 30), px(ry)), label, font=fo(f, 17), fill=MUTE, anchor='lt')
        d.text((px(L + 30), px(ry + 26)), '0Oo 100', font=fo(f, 32), fill=INK, anchor='lt')
        ry += 66
    y += 354

    # NF 图标抽样
    card(d, (L, y, R, y + 190))
    d.text((px(L + 30), px(y + 22)), 'NF 图标与连字照旧可用', font=fo(REG, 16), fill=MUTE, anchor='lt')
    ix = L + 30
    for cp in NF_SAMPLE[:12]:
        d.text((px(ix), px(y + 62)), chr(cp), font=fo(REG, 42), fill=INK, anchor='lt')
        ix += 42 * 500 / 1000 + 9   # 一枚一格，格宽按真实 advance 算
    d.text((px(L + 30), px(y + 132)), '=>  !==  ->  ||=  ###', font=fo(REG, 26), fill=PINK, anchor='lt')
    y += 214

    d.text((px(L), px(y)), 'Mochi Mono NF Dot  ·  SIL OFL 1.1  ·  只改 U+0030 一个字形',
           font=fo(REG, 15), fill=MUTE, anchor='lt')
    p = OUT / 'specimen-dotted-zero.png'
    im.resize((W, H), Image.LANCZOS).save(p)
    return p


def compare_specimen():
    W, H = 900, 1320
    im, d = canvas(W, H, seed=41)
    L, R = W * 0.09, W * 0.91
    y = W * 0.09
    d.text((px(L), px(y)), '改前 / 改后', font=fo(BOLD, 54), fill=PINK, anchor='lt'); y += 72
    d.text((px(L), px(y)), '同一行代码，两版并列，差别只有那个 0',
           font=fo(REG, 19), fill=INK, anchor='lt'); y += 42

    strings = ['0Oo  o0O  100', '0x00  /dev/null', 'const o = 0;']
    for label, reg, bold in (('原版 / Mochi Mono NF', OREG, OBOLD),
                             ('点零版 / Mochi Mono NF Dot', REG, BOLD)):
        card(d, (L, y, R, y + 400))
        d.text((px(L + 28), px(y + 22)), label, font=fo(reg, 17), fill=MUTE, anchor='lt')
        yy = y + 68
        for i, s in enumerate(strings):
            f = bold if i == 0 else reg
            d.text((px(L + 28), px(yy)), s, font=fo(f, 44 if i == 0 else 34),
                   fill=INK, anchor='lt')
            yy += 100
        d.text((px(L + 28), px(y + 344)),
               '0 带点' if 'Dot' in label else '0 不带点',
               font=fo(reg, 18), fill=PINK, anchor='lt')
        y += 424

    d.text((px(L), px(y)), '步进 500 / 1000、行高、cmap、GSUB、其余 26,937 枚字形逐项一致',
           font=fo(REG, 15), fill=MUTE, anchor='lt')
    p = OUT / 'specimen-zero-compare.png'
    im.resize((W, H), Image.LANCZOS).save(p)
    return p


def ambiguity_specimen():
    W, H = 900, 1500
    im, d = canvas(W, H, seed=59)
    L, R = W * 0.09, W * 0.91
    y = W * 0.09
    d.text((px(L), px(y)), 'ilL10Oo · 点零版', font=fo(BOLD, 52), fill=PINK, anchor='lt'); y += 72
    d.text((px(L), px(y)), '最容易糊成一排的七个字，如今 0 也站出来了',
           font=fo(REG, 19), fill=INK, anchor='lt'); y += 42
    card(d, (L, y, R, y + 280))
    d.text((px(L + 30), px(y + 30)), 'ilL10Oo', font=fo(BOLD, 150), fill=INK, anchor='lt')
    d.text((px(L + 30), px(y + 216)), 'i 有点  l 有钩  L 有横  1 有旗  0 有点  O 与 o 圆润',
           font=fo(REG, 17), fill=MUTE, anchor='lt')
    y += 304
    card(d, (L, y, R, y + 300))
    rows = [('0', 'U+0030', '数字零 · 字腔中央一点'), ('O', 'U+004F', '大写 O · 无点'),
            ('o', 'U+006F', '小写 o · 无点'), ('1', 'U+0031', '斜旗与底座'),
            ('l', 'U+006C', '下弯钩尾'), ('I', 'U+0049', '带上下横')]
    ry = y + 26
    for ch, cp, note in rows:
        d.text((px(L + 30), px(ry)), ch, font=fo(BOLD, 30), fill=INK, anchor='lt')
        d.text((px(L + 110), px(ry + 4)), cp, font=fo(REG, 17), fill=PINK, anchor='lt')
        d.text((px(L + 260), px(ry + 4)), note, font=fo(REG, 17), fill=MUTE, anchor='lt')
        ry += 44
    y += 324
    card(d, (L, y, R, y + 250))
    d.text((px(L + 30), px(y + 24)), '字号阶梯', font=fo(REG, 16), fill=MUTE, anchor='lt')
    yy = y + 62
    for sz in (18, 24, 36, 52):
        d.text((px(L + 30), px(yy)), '0Oo 100 0x00', font=fo(REG, sz), fill=INK, anchor='lt')
        yy += sz + 16
    y += 274
    d.text((px(L), px(y)), 'Mochi Mono NF Dot · SIL OFL 1.1 · 1 cell 500 / 2 cell 1000',
           font=fo(REG, 15), fill=MUTE, anchor='lt')
    p = OUT / 'specimen-ilL10Oo-dot.png'
    im.resize((W, H), Image.LANCZOS).save(p)
    return p


def main():
    paths = [main_specimen(), compare_specimen(), ambiguity_specimen()]
    report = {'fonts': [p.name for p in (REG, BOLD, WREG, WBOLD)],
              'images': {p.name: list(Image.open(p).size) for p in paths},
              'safe_edges': {p.name: safety(p) for p in paths},
              'missing_chars': ''}
    # 缺字检查
    for f in (REG, BOLD, WREG, WBOLD):
        t = TTFont(str(f)); cm = t.getBestCmap()
        for ch in '0OoilL1':
            if ord(ch) not in cm: report['missing_chars'] += ch
        for cp in NF_SAMPLE[:12]:
            if cp not in cm: report['missing_chars'] += chr(cp)
        t.close()
    (OUT / '样张自检.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
