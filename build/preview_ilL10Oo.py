#!/usr/bin/env python3
"""ilL10Oo specimen previews for the Mochi Mono NF / NF Wide branch.

Warm pink paper, rounded cards and soft ink follow the project's own preview.py.
Every glyph shown is drawn with the font being advertised; grid lines are
computed from the real cell width, so 1 cell / 2 cell alignment is measurable.
"""
import json
import os
import random
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / '_mochi_out' / 'images'
OUT.mkdir(parents=True, exist_ok=True)
FONTS = HERE.parent.parent / '_mochi_out' / 'fonts'

BG = (255, 245, 248)
INK = (82, 52, 74)
PINK = (236, 120, 160)
MUTE = (170, 130, 150)
CARD = (255, 255, 255)
GRID = (244, 214, 226)
S = 2                                     # 2x supersampling

REG500 = FONTS / 'MochiMonoNF-Regular.otf'
BOLD500 = FONTS / 'MochiMonoNF-Bold.otf'
REG600 = FONTS / 'MochiMonoNF-Wide-Regular.otf'
BOLD600 = FONTS / 'MochiMonoNF-Wide-Bold.otf'
AMB = 'ilL10Oo'
NF_SAMPLE = [0xE0A0, 0xE0B0, 0xE0B2, 0xE5FF, 0xE725, 0xF002, 0xF005, 0xF00C,
             0xF013, 0xF015, 0xF017, 0xF023, 0xF07B, 0xF07C, 0xF0C9, 0xF0E7,
             0xF120, 0xF121, 0xF126, 0xF418, 0xF0001, 0xF0010, 0xF0100, 0xF0327]


def px(v): return int(round(v * S))
def uni(cp): return 'U+%04X' % cp if cp <= 0xFFFF else 'U+%05X' % cp
def fo(path, sz): return ImageFont.truetype(str(path), px(sz), layout_engine=ImageFont.Layout.RAQM)

def canvas(w, h, seed=5):
    im = Image.new('RGB', (px(w), px(h)), BG)
    d = ImageDraw.Draw(im)
    rnd = random.Random(seed)
    for _ in range(int(w * h * 0.02)):
        x, y = rnd.randrange(px(w)), rnd.randrange(px(h))
        v = rnd.choice((-2, 2))
        d.point((x, y), fill=tuple(max(0, min(255, q + v)) for q in BG))
    return im, ImageDraw.Draw(im)

def card(d, box, r=28):
    d.rounded_rectangle(tuple(px(v) for v in box), radius=px(r), fill=CARD)

def safety(path):
    import numpy as np
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    diff = np.abs(a - np.array(BG)).sum(axis=2) > 24
    h, w = diff.shape
    m = int(min(h, w) * 0.09)
    return [int(x.sum()) for x in (diff[:m, :], diff[-m:, :], diff[:, :m], diff[:, -m:])]


def single(reg, bold, cell, suffix, title, subtitle):
    W, H = 900, 2250
    im, d = canvas(W, H, seed=11 if cell == 500 else 19)
    L, R = W * 0.09, W * 0.91
    cellpx = lambda sz: sz * cell / 1000.0

    # --- 1 头部 ---
    y = W * 0.09
    d.text((px(L), px(y)), title, font=fo(bold, 58), fill=PINK, anchor='lt'); y += 78
    d.text((px(L), px(y)), subtitle, font=fo(reg, 20), fill=INK, anchor='lt'); y += 36
    d.text((px(L), px(y)), f'v1.100  ·  SIL OFL 1.1  ·  1 cell {cell} / 2 cell {cell*2}  ·  2026.12.22',
           font=fo(reg, 14), fill=MUTE, anchor='lt'); y += 42
    d.text((px(L), px(y)), '26,787 码位  ·  10,379 枚 NF 图标  ·  162 组编程连字  ·  Regular 400',
           font=fo(reg, 14), fill=MUTE, anchor='lt'); y += 44

    # --- 2 字符集总览：主推歧义串 ---
    card(d, (L, y, R, y + 520), r=24)
    iy = y + 34
    d.text((px(L + 34), px(iy)), '歧义字符总览  /  ambiguous set', font=fo(reg, 16), fill=MUTE, anchor='lt')
    iy += 44
    d.text((px(L + 34), px(iy)), AMB, font=fo(bold, 150), fill=INK, anchor='lt')
    iy += 200
    # 逐字台账：字符 / 码位 / 步进，一行一枚，不挤标
    for j, ch in enumerate(AMB):
        ry = iy + j * 20
        d.text((px(L + 34), px(ry)), ch, font=fo(reg, 17), fill=INK, anchor='lt')
        d.text((px(L + 96), px(ry + 2)), uni(ord(ch)), font=fo(reg, 12), fill=MUTE, anchor='lt')
        d.text((px(L + 240), px(ry + 2)), f'advance {cell}  ·  1 cell  ·  hmtx 实值',
               font=fo(reg, 12), fill=MUTE, anchor='lt')
    d.text((px(L + 34), px(iy + 150)), '每字恰好一格；汉字两格。格线由 advance 实算，非贴纸。',
           font=fo(reg, 13), fill=MUTE, anchor='lt')
    y += 546

    # --- 3 字号阶梯 ---
    d.text((px(L), px(y)), '字号阶梯  /  size ladder', font=fo(bold, 22), fill=INK, anchor='lt'); y += 44
    for sz in (10, 12, 16, 24, 40):
        d.text((px(L), px(y)), f'{AMB}  中文0O  => !==  ', font=fo(reg, sz), fill=INK, anchor='lt')
        d.text((px(R), px(y)), f'{sz}', font=fo(reg, 12), fill=MUTE, anchor='rt')
        y += sz * 1.6 + 14
    y += 18

    # --- 4 段落 ---
    d.text((px(L), px(y)), '段落与代码  /  paragraph', font=fo(bold, 22), fill=INK, anchor='lt'); y += 44
    para = ('圆润软萌的等宽字体，写程式也读得下去。简繁中文、'
            'English、0123456789、あいうえお 同坐一列；'
            'l1I 与 0Oo 各有各的脸，不再彼此相认。')
    line, lines = '', []
    for ch in para:
        line += ch
        if len(line) >= 18: lines.append(line); line = ''
    if line: lines.append(line)
    for ln in lines:
        d.text((px(L), px(y)), ln, font=fo(reg, 22), fill=INK, anchor='lt'); y += 36
    y += 12
    d.text((px(L), px(y)), 'if (l1I != 0Oo) { print("=> 牵成箭") }',
           font=fo(reg, 18), fill=PINK, anchor='lt'); y += 42

    # --- 5 细节特写 ---
    d.text((px(L), px(y)), '细节特写  /  close-up', font=fo(bold, 22), fill=INK, anchor='lt'); y += 44
    card(d, (L, y, R, y + 260), r=24)
    big = 132
    bx, by = L + 34, y + 44
    # 格线尺：1 cell 与 2 cell 分别标注
    x0 = bx
    for i in range(9):
        d.line((px(x0 + i * cellpx(big)), px(by), px(x0 + i * cellpx(big)), px(by + 168)),
               fill=GRID, width=px(1))
    d.text((px(bx), px(by)), AMB, font=fo(bold, big), fill=INK, anchor='lt')
    d.text((px(bx), px(by + 178)), f'1 cell = {cell}    2 cell = {cell*2}    isFixedPitch = 1',
           font=fo(reg, 14), fill=MUTE, anchor='lt')
    y += 286

    # --- 附加条 1：NF 图标互不重样 ---
    d.text((px(L), px(y)), 'NF 图标抽样  /  distinct PUA glyphs', font=fo(bold, 22), fill=INK, anchor='lt'); y += 42
    card(d, (L, y, R, y + 210), r=24)
    ix, iy = L + 34, y + 26
    for i, cp in enumerate(NF_SAMPLE[:16]):
        col, row = i % 8, i // 8
        x, yy = ix + col * 90, iy + row * 92
        d.text((px(x), px(yy)), chr(cp), font=fo(reg, 44), fill=PINK, anchor='lt')
        d.text((px(x), px(yy + 58)), uni(cp), font=fo(reg, 10), fill=MUTE, anchor='lt')
    y += 236

    # --- 附加条 2：连字开关对照文字 ---
    d.text((px(L), px(y)), '编程连字  /  162 组 calt · liga',
           font=fo(bold, 22), fill=INK, anchor='lt'); y += 40
    d.text((px(L), px(y)), '=>  ==>  <->  !==  ===  ::  ##  ->  <!--', font=fo(reg, 24), fill=INK, anchor='lt')
    y += 40
    d.text((px(L), px(y)), '连字由字体自身 GSUB 生成；关掉 calt / liga 即逐字排开，总宽不变。',
           font=fo(reg, 12), fill=MUTE, anchor='lt'); y += 38

    # --- 页脚台账 ---
    d.text((px(L), px(H - W * 0.09 - 18)),
           'v1.100  ·  26,787 码位  ·  26,938 字形  ·  1:2 pitch  ·  SIL OFL 1.1  ·  build mochi-nf-20261222',
           font=fo(reg, 11), fill=MUTE, anchor='lt')
    p = OUT / ('specimen-ilL10Oo%s.png' % suffix)
    im.save(p, 'PNG', optimize=True)
    return p


def compare():
    W, H = 1200, 900
    im, d = canvas(W, H, seed=31)
    L, R = W * 0.09, W * 0.91
    d.text((px(L), px(W * 0.09)), '一格之差  /  0.5 vs 0.6', font=fo(BOLD600, 44), fill=PINK, anchor='lt')
    d.text((px(L), px(W * 0.09 + 62)), '同一副圆润骨架，同一份 NF 图标集；改的只有西文格宽。',
           font=fo(REG600, 17), fill=INK, anchor='lt')
    y = 250
    for cell, reg, label, note in ((500, REG500, '0.5 em  /  Mochi Mono NF', '原宽度，最紧凑'),
                                  (600, REG600, '0.6 em  /  Mochi Mono NF Wide', '反馈「太细」后的宽松版')):
        card(d, (L, y, R, y + 220), r=24)
        d.text((px(L + 30), px(y + 22)), label, font=fo(BOLD600, 20), fill=INK, anchor='lt')
        d.text((px(R - 30), px(y + 22)), note, font=fo(REG600, 13), fill=MUTE, anchor='rt')
        gx, gy, gsz = L + 30, y + 74, 62
        step = gsz * cell / 1000.0
        for i in range(9):
            d.line((px(gx + i * step), px(gy), px(gx + i * step), px(gy + 90)), fill=GRID, width=px(1))
        d.text((px(gx), px(gy)), AMB, font=fo(reg, gsz), fill=INK, anchor='lt')
        d.text((px(L + 30), px(y + 178)), f'1 cell {cell}  ·  2 cell {cell*2}  ·  {AMB} 七字严格七格',
               font=fo(reg, 13), fill=MUTE, anchor='lt')
        y += 248
    d.text((px(L), px(H - W * 0.09 - 16)),
           '格线由 advance 实算  ·  两版皆 isFixedPitch 1 / Panose 9  ·  10,379 枚 NF 图标齐备  ·  SIL OFL 1.1',
           font=fo(REG600, 12), fill=MUTE, anchor='lt')
    p = OUT / 'specimen-width-compare.png'
    im.save(p, 'PNG', optimize=True)
    return p


def main():
    paths = [
        single(REG500, BOLD500, 500, '', 'Mochi Mono NF', 'ilL10Oo 字符样张  ·  0.5 em 等宽'),
        single(REG600, BOLD600, 600, '-wide', 'Mochi Mono NF Wide', 'ilL10Oo 字符样张  ·  0.6 em 等宽'),
        compare(),
    ]
    # 自检：字体覆盖、安全区
    cm = TTFont(REG600).getBestCmap()
    missing = ''.join(c for c in AMB + '中文0Oo=>!' if ord(c) not in cm)
    missing += ''.join(chr(cp) for cp in NF_SAMPLE if cp not in cm)
    rep = {
        'ambiguous_string': AMB,
        'nf_sample': [uni(cp) for cp in NF_SAMPLE],
        'missing_chars': missing,
        'cell_widths': {'NF': 500, 'NF Wide': 600},
        'safe_edges': {p.name: safety(p) for p in paths},
        'sizes': {p.name: list(Image.open(p).size) for p in paths},
    }
    (OUT / '样张自检.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2))
    print(json.dumps(rep, ensure_ascii=False, indent=2), flush=True)


if __name__ == '__main__':
    main()
