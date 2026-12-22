# NF 分支说明 / NF branch notes

`v1.100` 新加两枚字体家族：**Mochi Mono NF**(0.5 em)与 **Mochi Mono NF Wide**(0.6 em),各有 Regular 400 与 Bold 700。原来的基础版与 Ligature 版一个字节没动。

## 做了什么

| 项目 | NF | NF Wide |
| --- | --- | --- |
| 1 cell / 2 cell | 500 / 1000 | 600 / 1200 |
| 汉字与西文比 | 2:1 | 2:1 |
| 码位 / 字形 | 26,787 / 26,938 | 26,787 / 26,938 |
| NF 私用区图标 | 10,379 | 10,379 |
| 编程连字 | 162 组 `calt` + `liga` | 162 组,按 600 格宽重画 |
| 字重 | Regular / Bold | Regular / Bold |

**图标来源与处理。** 取自一套 OFL 1.1 的 Nerd Fonts 补丁字体(`glyf` 二次曲线,UPM 2000,图标格宽 1220)。逐码位把轮廓精确转成 CFF 三次曲线,按 `cell / 1220` 等比缩放,不拉伸、不压扁,缩放后源格 0..1220 正好映射到 0..cell,格子中心对齐。BMP 私用区 3,499 枚、补充 PUA-A 6,880 枚;`cmap` 加了 format 12 子表,高位图标才找得出来。

**基础字形。** 原 16,408 个码位全部保留;轮廓重绘为 name-keyed CFF charstrings。0.6 版把每个字形在放宽后的格子里重新居中:原 1 cell 的 +50、原 2 cell 的 +100,步进同步改到 600 / 1200。垂直度量 1160 / -288、OS/2 880 / -120、`isFixedPitch = 1`、Panose 比例值 9 与基础版一致,终端行高不变。

**连字。** 复用仓库自己的 `build_ligature.py` 形状代码,把模块级 `CELL` 改成 500 或 600 后重新生成 162 组,GSUB 挂 `calt` 与 `liga`。连字宽度是 `n * cell`,所以关掉连字后总宽不变。

## 实测验收

- 四枚字体均可被 fontTools 与 Pillow 正常打开,26,938 个字形、26,787 个码位
- 基础版 16,408 个码位逐一保留,指向零变化
- 抽样 400 枚 NF 图标:空轮廓 0、CharString 反编译失败 0
- `ilL10Oo 中文 0O =>` 等关键字形步进严格等于 1 cell / 2 cell
- 三张样张四边 9% 安全区逐像素核过,墨迹越界 0,缺字 0
- `cmap` 子表:format 4 (3,1)、(0,3) 各 19,907,format 12 (3,10) 26,787
- 样张里的 `=>`、`!==` 由字体自身 GSUB 成形,不是画上去的贴纸

## 构建与复现

```bash
python3 build/build_nf.py --src fonts --nf /path/to/NerdFont-Patched.ttf --out fonts
python3 build/preview_ilL10Oo.py
```

`build_nf.py` 需要一份含完整 Nerd Fonts 私用区、且以 OFL 1.1 发布的补丁字体作为图标来源;`preview_ilL10Oo.py` 需要 Pillow 与 fontTools。样张自检结果写在 `images/样张自检.json`。

## 诚实的边界

- **「太细」没有靠加粗解决。** NF Wide 改的是格宽,不是笔画粗细;要更粗请用 Bold。
- NF 图标是上游原轮廓,没有跟着中文做圆角统一,端头比方头的中文更利落。
- 基础版 CFF 的 `vert` / `vrt2` 竖排特性没有迁移(字形重命名后引用失效),竖排仍用基础版。
- 上游补丁字体只提供私用区图标,不提供汉字;汉字覆盖仍是基础版的约 1.6 万字。
- 个别上游图标的墨迹会略微越出自己的格子(源字体如此),终端状态栏不受影响。

来源、版权行与许可台账见 [NF-NOTICES.md](NF-NOTICES.md)。
