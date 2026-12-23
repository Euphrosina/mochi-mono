#!/usr/bin/env python3
"""v1.300 斜体分支独立验收。"""
import json
import math
import random
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

R = Path(__file__).resolve().parents[2]
IT = R / 'fonts'
SOURCES = {
    'MochiMono-Italic.otf': '_mochi/fonts/MochiMono-Regular.otf',
    'MochiMono-BoldItalic.otf': '_mochi/fonts/MochiMono-Bold.otf',
    'MochiMonoLigature-Italic.otf': '_mochi/fonts/MochiMonoLigature-Regular.otf',
    'MochiMonoLigature-BoldItalic.otf': '_mochi/fonts/MochiMonoLigature-Bold.otf',
    'MochiMonoNF-Italic.otf': '_mochi_out/fonts/MochiMonoNF-Regular.otf',
    'MochiMonoNF-BoldItalic.otf': '_mochi_out/fonts/MochiMonoNF-Bold.otf',
    'MochiMonoNF-Wide-Italic.otf': '_mochi_out/fonts/MochiMonoNF-Wide-Regular.otf',
    'MochiMonoNF-Wide-BoldItalic.otf': '_mochi_out/fonts/MochiMonoNF-Wide-Bold.otf',
    'MochiMonoNF-Dot-Italic.otf': '_mochi_dot/fonts/MochiMonoNF-Dot-Regular.otf',
    'MochiMonoNF-Dot-BoldItalic.otf': '_mochi_dot/fonts/MochiMonoNF-Dot-Bold.otf',
    'MochiMonoNF-Wide-Dot-Italic.otf': '_mochi_dot/fonts/MochiMonoNF-Wide-Dot-Regular.otf',
    'MochiMonoNF-Wide-Dot-BoldItalic.otf': '_mochi_dot/fonts/MochiMonoNF-Wide-Dot-Bold.otf',
}
K, SCALE, MARGIN = 0.16, 0.79576, 12
res = {'version': '1.300', 'shear': K, 'scale': SCALE,
       'effective_angle': round(math.degrees(math.atan(SCALE * K)), 2),
       'fonts': {}, 'checks': []}


def chk(label, ok, detail=''):
    res['checks'].append({'check': label, 'pass': bool(ok), 'detail': detail})
    assert ok, label + ' ' + str(detail)


def shear_bounds(gs, name):
    bp = BoundsPen(gs)
    gs[name].draw(TransformPen(bp, (1, 0, K, 1, 0, 0)))
    return bp.bounds


for name, rel in SOURCES.items():
    g = TTFont(str(IT / name)); b = TTFont(str(R / rel))
    tag = name[:-4]
    chk(tag + ' cmap 逐码位一致',
        g.getBestCmap() == b.getBestCmap())
    chk(tag + ' 字形名与数量一致',
        g.getGlyphOrder() == b.getGlyphOrder() and g['maxp'].numGlyphs == b['maxp'].numGlyphs)
    chk(tag + ' 全部步进一致',
        all(g['hmtx'][n][0] == b['hmtx'][n][0] for n in b.getGlyphOrder()))
    for t in ('GSUB', 'GPOS', 'BASE', 'VORG', 'vhea', 'vmtx', 'OS/2'):
        if t in b and t != 'OS/2':
            chk(tag + ' ' + t + ' 表编译逐字节一致', b.getTableData(t) == g.getTableData(t))
    chk(tag + ' OS/2 fsSelection 斜体位',
        bool(g['OS/2'].fsSelection & 0x1) and not (g['OS/2'].fsSelection & 0x40))
    chk(tag + ' head.macStyle 斜体位', bool(g['head'].macStyle & 0x2))
    chk(tag + ' post.italicAngle', abs(g['post'].italicAngle + 7.3) < 0.15,
        g['post'].italicAngle)
    chk(tag + ' hhea caret', (g['hhea'].caretSlopeRise, g['hhea'].caretSlopeRun,
                             g['hhea'].caretOffset) == (1000, 127, 0))
    chk(tag + ' name 家族与样式',
        g['name'].getDebugName(1) == b['name'].getDebugName(1) and
        g['name'].getDebugName(2) in ('Italic', 'Bold Italic'))
    advs = sorted({v[0] for v in g['hmtx'].metrics.values()})

    # 抽样：几何一致性、轮廓数、lsb、格内墨迹
    rnd = random.Random(11)
    picked = rnd.sample(b.getGlyphOrder(), 300)
    gs_b, gs_g = b.getGlyphSet(), g.getGlyphSet()
    bbox_bad = contour_bad = lsb_bad = overflow = 0
    orig_fits = 0; orig_overflow = 0
    for n in picked:
        sh = shear_bounds(gs_b, n)
        adv = g['hmtx'][n][0]
        bp = BoundsPen(gs_g); gs_g[n].draw(bp)
        b0 = BoundsPen(gs_b); gs_b[n].draw(b0)
        fits = bool(b0.bounds) and b0.bounds[0] >= -MARGIN - 8 and b0.bounds[2] <= adv + MARGIN + 8
        if not fits and b0.bounds: orig_overflow += 1
        if fits: orig_fits += 1
        if sh and bp.bounds:
            dx = adv / 2 - SCALE * (sh[0] + sh[2]) / 2
            exp = (SCALE * sh[0] + dx, sh[1], SCALE * sh[2] + dx, sh[3])
            if max(abs(x - y) for x, y in zip(exp, bp.bounds)) > 3: bbox_bad += 1
            if fits and (bp.bounds[0] < -MARGIN - 8 or bp.bounds[2] > adv + MARGIN + 8): overflow += 1
            if abs(g['hmtx'][n][1] - bp.bounds[0]) > 2: lsb_bad += 1
        rb, rg = RecordingPen(), RecordingPen()
        gs_b[n].draw(rb); gs_g[n].draw(rg)
        cb = sum(1 for op, _ in rb.value if op == 'moveTo')
        cg = sum(1 for op, _ in rg.value if op == 'moveTo')
        if cb != cg: contour_bad += 1
    chk(tag + ' 抽样 300 枚 bbox 与仿射预期一致', bbox_bad == 0, bbox_bad)
    chk(tag + ' 抽样 300 枚轮廓数一致', contour_bad == 0, contour_bad)
    chk(tag + ' 抽样 300 枚 lsb 与新 xMin 一致', lsb_bad == 0, lsb_bad)
    chk(tag + ' 原本落在格内的抽样字形斜体后仍不越格', overflow == 0, (overflow, orig_fits, orig_overflow))
    res['fonts'][name] = {'source': Path(rel).name, 'codepoints': len(g.getBestCmap()),
                          'glyphs': g['maxp'].numGlyphs, 'advances': advs,
                          'italicAngle': g['post'].italicAngle,
                          'fsSelection': hex(g['OS/2'].fsSelection),
                          'macStyle': hex(g['head'].macStyle),
                          'caretSlopeRun': g['hhea'].caretSlopeRun,
                          'FontBBox': list(g['CFF '].cff.topDictIndex[0].FontBBox)}
    g.close(); b.close()

out = R / 'images/斜体验收.json'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, ensure_ascii=False, indent=2) + '\n')
print('验收项', len(res['checks']), '| 通过', sum(x['pass'] for x in res['checks']))
print('字体', len(res['fonts']), '| 有效倾角', res['effective_angle'])
