# 斜体分支 / Italic notes

`v1.300` 给六个家族各添一枚 Italic 与一枚 Bold Italic，共 **12 枚**。原六家族的 12 枚正体一个字节没动，等宽、连字、图标与点零各支照旧。

| 家族 | Italic | Bold Italic |
| --- | --- | --- |
| Mochi Mono | `MochiMono-Italic.otf` | `MochiMono-BoldItalic.otf` |
| Mochi Mono Ligature | `MochiMonoLigature-Italic.otf` | `MochiMonoLigature-BoldItalic.otf` |
| Mochi Mono NF | `MochiMonoNF-Italic.otf` | `MochiMonoNF-BoldItalic.otf` |
| Mochi Mono NF Wide | `MochiMonoNF-Wide-Italic.otf` | `MochiMonoNF-Wide-BoldItalic.otf` |
| Mochi Mono NF Dot | `MochiMonoNF-Dot-Italic.otf` | `MochiMonoNF-Dot-BoldItalic.otf` |
| Mochi Mono NF Wide Dot | `MochiMonoNF-Wide-Dot-Italic.otf` | `MochiMonoNF-Wide-Dot-BoldItalic.otf` |

## 怎么斜的

汉字没有真正的 italic 传统，这一支是**几何倾斜（oblique）**：对每一枚 CFF 轮廓的每个点施加同一组仿射变换

```
x' = s · (x + K · y) + dx_glyph
y' = y
```

| 参数 | 值 | 说明 |
| --- | --- | --- |
| `K` | 0.16 | 整体右倾量，atan(K) ≈ 9.1° |
| `s` | 0.79576 | 全库统一的横向量表，由最紧的一枚字形定出 |
| 有效倾角 | **7.26°** | atan(s·K)，即 `post.italicAngle` |
| `dx_glyph` | 逐字形 | 把墨迹重心放回自己的步进格中央 |

为什么不只用一次斜切：斜过去以后，原本刚好占满一格的字会横向溢出，终端会把多出来的墨迹裁掉。于是先按全库最紧的字形统一收拢 `s`，再逐字形居中；`s` 对 12 枚字体是同一个值，混用家族不会忽然变宽变窄。原本就跨格的字形（部分连字、Powerline 长符号）不参与定 `s`，照旧跨格，不为它们收窄全库。

**步进一律不变**：NF 系 1 cell 500 / 2 cell 1000，NF Wide 系 600 / 1200；`cmap`、字形名、字形数、码位数、GSUB `calt` / `liga`、GPOS、竖排度量全部逐项不动。162 组连字与 10,379 枚 NF 图标也一起斜过去。

## 斜体元数据

| 表 | 改动 |
| --- | --- |
| `name` | 家族名不变；2 = `Italic` / `Bold Italic`，4、6、3、5 同步改写，字体菜单里归在同一家族下 |
| `OS/2.fsSelection` | 置 ITALIC 位 0x1，清 REGULAR 位 0x40，BOLD 位保留 |
| `head.macStyle` | 置 Italic 位 0x2，Bold 位保留 |
| `post.italicAngle` | −7.3（右倾为负） |
| `hhea.caretSlopeRise/Run/Offset` | 1000 / 127 / 0 |
| `CFF FontBBox`、`head` bbox、`hhea` 边界 | 按变换后轮廓重算 |
| `hmtx` | advance 不动，lsb 按新 xMin 重算 |

## 实测验收

每枚字体回读后逐项核对：码位数、`cmap` 指向、字形名集合、全部 advance、`GSUB`/`GPOS`/`BASE`/`VORG`/`vhea`/`vmtx` 编译逐字节一致；`fsSelection`、`macStyle`、`italicAngle`、`caretSlopeRun` 按上表落位。另抽 200 枚字形，把原轮廓按同一仿射变换推出 expected bbox，与新轮廓实测 bbox 比对（允许 CFF 重编码吃掉亚单位零长线段带来的 3 单位误差），差异 0；原本落在格内的字形斜体后仍不越格，原本就跨格的照旧跨格。台账在 `images/斜体验收.json`。

三张样张四边 9% 安全区逐像素核过，墨迹 0 越界、缺字 0。

## 诚实的边界

- 这是 oblique，不是重新设计的意大利体：笔形、圆头、字腔比例都没变，只是整体倾斜并轻微收窄；CJK  italics 通常也是这么做的
- 轮廓统一收拢约 20%，斜体看起来会比正体略瘦；换来的是墨迹不越格、等宽列不歪
- CFF 轮廓重编码会丢掉极少数亚单位零长线段（每枚字库几百处），坐标取整后差异在 1 单位以内，目测不可见
- 约 9,800 枚 NF 图标与部分长连字、Powerline 符号原本就跨格，斜体也一样，不替它们收窄全库；这不是合并出了错
- 没有做可变字体的 `slnt` 轴，两档字重仍是各自独立的静态文件

## 复现

```bash
pip install fonttools pillow numpy
python3 build/build_mochi_italic.py --out fonts-italic
python3 build/preview_italic.py
python3 build/verify_italic.py
```

`build_mochi_italic.py` 顶部的 `K` 与 `MARGIN` 决定倾角和格内余量，`s` 由全库自动算出。

---

**English.** `v1.300` adds one Italic and one Bold Italic to each of the six families — 12 static fonts — while leaving all upright fonts untouched. The CFF outlines receive a uniform oblique transform `x' = s·(x + K·y) + dx`, `y' = y`, with `K = 0.16` and a global horizontal scale `s = 0.79576` derived from the tightest glyph, giving an effective slant of 7.26°. Each glyph's ink is re-centred in its own advance cell so no overflow occurs. All advances, cmap entries, glyph names, GSUB/GPOS features, ligatures and NF icon codepoints are unchanged; only outlines and italic-related metadata (`name`, `fsSelection`, `macStyle`, `post.italicAngle`, caret slope, bboxes, lsb) were rewritten. This is an oblique, not a redesigned italic.
