# 点零分支 Dotted Zero

有人看 `ilL10Oo` 样张时留了句话：`0` 还是中间加一点比较好，和 `o` 分开。这一支就只办这一件事。

## 改了什么

在 `U+0030` 的字腔正中补一枚圆点轮廓，四段三次曲线拟圆，逆时针合拢。点的中心取 `0` 外框的几何中心，半径随字重走，不随格宽走：

| 字重 | 中心 | 半径 | 圆点轮廓 |
| --- | --- | --- | --- |
| Regular | (250, 357) | 45.3 | 1 条 moveto + 4 条 curveto + closepath |
| Bold | (250, 362) | 62.1 | 同上 |

NF Wide 的 `0` 只是整体平移了 50 单位，中心跟着变成 (300, 357) / (300, 362)，半径不变，点在两种格宽下一样大。

CFF charstring 从 41 项变成 61 项，多出来的 20 项就是这枚圆点；原来的 40 项逐个相同。字形的 bbox、advance、字重、hinting、外框与内腔一根线没动。

## 四枚字体

| 家族 | 文件 | 格宽 |
| --- | --- | --- |
| `Mochi Mono NF Dot` | `MochiMonoNF-Dot-Regular.otf`、`MochiMonoNF-Dot-Bold.otf` | 500 / 1000 |
| `Mochi Mono NF Wide Dot` | `MochiMonoNF-Wide-Dot-Regular.otf`、`MochiMonoNF-Wide-Dot-Bold.otf` | 600 / 1200 |

以 NF 分支四枚为底，完整 Nerd Fonts 图标、162 组 `calt` / `liga` 连字、`isFixedPitch = 1`、Panose 比例值 9 与垂直度量全部沿用。基础版与 Ligature 家族保持原来的 `0`，没有跟着改。

## 验收

逐枚与源字体比对，四枚全过：

- 表清单一致，`cmap`、`GSUB`、`hhea`、`hmtx`、`maxp`、`OS/2`、`post` 七张表逐字节一致
- 26,938 枚字形里只有 `uni0030` 一枚的 charstring 变化，其余 26,937 枚逐枚相同
- `0` 的 bbox 与 advance 不变，步进集合仍是 `{0, 500, 1000}` 或 `{0, 600, 1200}`
- 版权行（nameID 0）、许可说明（nameID 13）与许可 URL 原样保留；只改了 Family / Full / PostScript / Version 这些名字字段
- 三张样张四边 9% 安全区墨迹 0 越界，缺字 0

样张：`specimen-dotted-zero.png`（`0 / O / o` 对照、代码实景、点特写与格线尺、四枚字体、图标与连字）、`specimen-zero-compare.png`（原版与点零版并排）、`specimen-ilL10Oo-dot.png`（歧义七字与字号阶梯）。每张图的每个字都由被展示的那枚字体自己排出，格线按真实 advance 计算。

## 复现

```bash
pip install fonttools pillow
python3 build/build_dotted_zero.py --src ../_mochi_out/fonts --out ../_mochi_dot/fonts
python3 build/preview_dotted_zero.py
```

脚本里的 `dot_radius()` 决定圆点大小，`add_dot()` 决定轮廓方向；改这两处即可调点的大小与位置，其余不动。
