# Mochi Mono

[![version 1.300](https://img.shields.io/badge/version-1.300-ec78a0?style=flat-square)](../../releases) [![SIL OFL 1.1](https://img.shields.io/badge/license-SIL%20OFL%201.1-52344a?style=flat-square)](OFL.txt) [![NF icons 10,379](https://img.shields.io/badge/NF%20icons-10%2C379-ec78a0?style=flat-square)](NF-BRANCH.md) [![dotted zero](https://img.shields.io/badge/dotted%20zero-v1.200-ec78a0?style=flat-square)](DOTTED-ZERO.md) [![italic 7.26°](https://img.shields.io/badge/italic-7.26%C2%B0-ec78a0?style=flat-square)](ITALIC.md) [![12 italic fonts](https://img.shields.io/badge/italic%20fonts-12-52344a?style=flat-square)](ITALIC.md) [![1:2 monospace](https://img.shields.io/badge/pitch-1%3A2-52344a?style=flat-square)](NF-BRANCH.md)

圆润软萌的等宽字体,适合写代码,也适合日常阅读。
A soft, rounded monospace font for coding and everyday reading: Simplified and Traditional Chinese, English, digits and symbols.

![banner](images/banner.png)

## 六个版本 Six families

正体 12 枚如下;每个家族另有 Italic 与 Bold Italic 两枚,见[斜体分支](#斜体分支-italic)。

| 字体 Family | 文件 Files | 说明 |
| --- | --- | --- |
| **Mochi Mono** | `MochiMono-Regular.otf`, `MochiMono-Bold.otf` | 基础版,无连字 |
| **Mochi Mono Ligature** | `MochiMonoLigature-Regular.otf`, `MochiMonoLigature-Bold.otf` | 基础版 + 编程连字 + Powerline 符号 + 常用图标 |
| **Mochi Mono NF** | `MochiMonoNF-Regular.otf`, `MochiMonoNF-Bold.otf` | 完整 NF 图标 + 162 组连字,原格宽 0.5 em |
| **Mochi Mono NF Wide** | `MochiMonoNF-Wide-Regular.otf`, `MochiMonoNF-Wide-Bold.otf` | 同上,西文格宽放宽到 0.6 em |
| **Mochi Mono NF Dot** | `MochiMonoNF-Dot-Regular.otf`, `MochiMonoNF-Dot-Bold.otf` | NF 的点零版,数字 0 字腔中央多一点 |
| **Mochi Mono NF Wide Dot** | `MochiMonoNF-Wide-Dot-Regular.otf`, `MochiMonoNF-Wide-Dot-Bold.otf` | 同上,0.6 em 格宽 |

## 特点 Features

- **圆润可爱**:所有笔画端点与转角都做了圆角处理,Regular 和 Bold 两个字重
- **严格等宽**:英文和数字占 1 格,汉字占 2 格,终端与编辑器里对齐不跑偏;基础版与 NF 版为 500 / 1000 单位,NF Wide 为 600 / 1200 单位
- **简繁都有**:覆盖 GB2312(简体)与 Big5(繁體)全部汉字,约 1.6 万字
- **拼音友好**:ā á ǎ à、ü 等拼音字母已对齐到等宽网格
- **图标齐全**:NF 分支补齐 10,379 个私用区码位,不再是手绘的一小撮
- **斜体也有**:六个家族各添 Italic 与 Bold Italic,几何右倾 7.26°,步进一格不差
- **其他字符**:ASCII、Latin-1、常用标点与全角符号、箭头、数学符号、制表符、平假名、片假名、注音符号

![code](images/code.png)
![weights](images/weights.png)

## 连字版 Ligature family

编程连字(`calt` / `liga`),共 162 个,分为这几类:

| 类别 | 连字 |
| --- | --- |
| 箭头 | `->` `-->` `->>` `<-` `<--` `<<-` `<->` `<-->` `>->` `<-<` `-<` `-<<` `>-` `>>-` `<-\|` `\|->` `\|-->` |
| 双线箭头 | `=>` `==>` `=>>` `<==` `<=>` `<==>` `===>` `<===` `>=>` `<=<` `>>=` `<<=` `=<<` `<=\|` `\|=>` |
| 波浪线 | `~>` `~~>` `<~` `<~~` `<~>` `~~` `~~~` `~=` `=~` `-~` `~-` `!~` |
| 管道 | `\|>` `<\|` `<\|>` `\|\|>` `<\|\|` `\|\|\|>` `<\|\|\|` `\|-` `-\|` `\|=` `\|\|=` |
| 比较 | `==` `===` `====` `!=` `!==` `/=` `/==` `=/=` `=!=` `>=` `<=` |
| 赋值 | `:=` `=:` `::=` `=:=` `?=` `^=` `+=` `-=` `*=` `%=` `&=` `.=` |
| 尖括号 | `<<` `>>` `<<<` `>>>` `<>` `<$>` `<$` `$>` `<*>` `<*` `*>` `<+>` `<+` `+>` `<:` `:>` `<:<` `>:>` `</>` `</` `/>` |
| 注释 | `//` `///` `/*` `*/` `/**` `**/` `<!--` `<!---` |
| 重复符号 | `&&` `\|\|` `::` `..` `...` `;;` `##` `###` `####` `**` `***` `++` `+++` `??` `!!` `%%` `^^` `__` `\\` 等 |
| 其他 | `#(` `#{` `#[` `#_` `#?` `#!` `#:` `{\|` `\|}` `[\|` `\|]` `..<` `..=` `?.` `?:` `!.` 等 |

![ligatures](images/ligatures.png)

另外包含:

- **Powerline 与 Powerline Extra**:U+E0A0 到 U+E0A3、U+E0B0 到 U+E0BF,终端状态栏(oh-my-posh、starship、tmux、vim-airline 等)可用
- **常用图标**:按 Nerd Font 的码位手绘了一小部分,包括 git 分支、文件夹、文件、对勾、叉、警告、主页、搜索、星标、爱心、闪电、代码、终端、齿轮、时钟、锁、加号、菜单

![icons](images/icons.png)

Ligature 家族的图标只是手绘的一小部分,**不是完整的 Nerd Fonts 图标库**。想要全部图标,现在可以直接用下面的 NF 分支;原来的 Ligature 家族保持不动。

不想要连字的话,在编辑器里关掉连字功能,或者直接使用基础版。

## NF 分支 NF branch

有人反馈说字看着太细,也有人想要完整的 Nerd Fonts 图标。这一版把两件事一起办了,而且**两种格宽都做**,不必二选一。

**图标补齐。** 从一套 OFL 1.1 的 Nerd Fonts 补丁字体里,把私用区整包请进来:10,379 个码位,BMP 私用区 3,499 枚、补充 PUA-A 6,880 枚(靠 cmap format 12 子表才装得下)。Powerline、Devicons、Codicons、Material Design Icons 这些区段都在,不再只有手绘的几十枚。每枚图标恰好一格,汉字两格,中文、假名、注音与图标同坐一列。

**格宽二选一。** NF 保持原来的 0.5 em(1 cell 500 / 2 cell 1000);NF Wide 把西文一格放宽到 0.6 em(1 cell 600 / 2 cell 1200),每个字形在放宽后的格子里重新居中,2:1 的关系一点没动。162 组编程连字按各自格宽重新生成,`calt` / `liga` 照旧,`isFixedPitch = 1` 与 Panose 比例值 9 都在。

![ilL10Oo 样张:0.6 em 宽版,歧义字符、逐字台账、字号阶梯、细节特写与 NF 图标抽样](images/specimen-ilL10Oo-wide.png)

![两版宽度对照:同一副骨架,0.5 与 0.6 的格线由 advance 实算](images/specimen-width-compare.png)

**关于「太细」,说句实话。** NF Wide 改的是格宽,字符左右更宽松、不再挤在一起,**笔画粗细本身没变**;真想要更粗的笔画,请换 Bold 字重。这样写清楚,免得装完发现不是自己想要的那一种「不细」。

**ilL10Oo 样张**三张,都用被展示的那枚字体自己排:

| 图 | 内容 |
| --- | --- |
| `specimen-ilL10Oo.png` | NF 0.5 em:歧义七字、逐字码位台账、字号阶梯、段落、细节特写、图标抽样 |
| `specimen-ilL10Oo-wide.png` | NF Wide 0.6 em,同一套版式 |
| `specimen-width-compare.png` | 两版并排,格线由 advance 实算 |

`i` 有圆点、`l` 有弯钩、`L` 有横、`1` 有斜旗、`0` 与 `O` 与 `o` 各是各的宽窄和大小,七字放大到 132 逻辑像素时一眼能数清。四边 9% 安全区逐像素核过,墨迹 0 越界;缺字 0。

技术细节、构建方法、验收数字与来源台账写在 [NF-BRANCH.md](NF-BRANCH.md) 和 [NF-NOTICES.md](NF-NOTICES.md)。

## 点零分支 Dotted zero

有人看 `ilL10Oo` 样张时说,`0` 还是中间加一点比较好,和 `o` 分开。这一支就只办这一件事:在 `U+0030` 的字腔正中补一枚圆点轮廓,其余一字未动。

两枚家族 `Mochi Mono NF Dot` 与 `Mochi Mono NF Wide Dot`,各 Regular / Bold,共四枚。圆点的中心取 `0` 外框的几何中心,半径随字重走(Regular 45.3、Bold 62.1,单位 1/1000 em),不随格宽走;NF Wide 的 `0` 整体平移 50 单位,中心跟着挪,点一样大。

![点零版主样张:0 / O / o 对照、代码实景、点特写、四枚字体与图标抽样](images/specimen-dotted-zero.png)

![改前改后:同一行代码,两版并列](images/specimen-zero-compare.png)

![ilL10Oo 点零版:歧义七字与字号阶梯](images/specimen-ilL10Oo-dot.png)

逐枚核过:26,938 枚字形里只有 `uni0030` 的 charstring 变化,其余 26,937 枚逐枚相同;`cmap`、`GSUB`、`hhea`、`hmtx`、`maxp`、`OS/2`、`post` 七张表逐字节一致;`0` 的 bbox 与 advance 不变,步进仍是 500 / 1000 或 600 / 1200。基础版与 Ligature 家族保持原来的 `0`,没有跟着改。

技术细节、验收数字与复现方法写在 [DOTTED-ZERO.md](DOTTED-ZERO.md)。

## 斜体分支 Italic

给六个家族各添一枚 Italic 与一枚 Bold Italic,共 **12 枚**;正体 12 枚一个字节没动。字体菜单里仍归在同一家族下,选 `Italic` 或 `Bold Italic` 即可。

![斜体主样张:直立与右倾对照、代码实景、ilL10Oo、单字放大、六家族与 NF 图标](images/specimen-italic.png)

![改前改后:同一行字,只是整体往右靠了 7.26°](images/specimen-italic-compare.png)

![十二枚斜体:六个家族各两档字重](images/specimen-italic-families.png)

汉字没有真正的 italic 传统,这一支是**几何倾斜(oblique)**:同一组仿射变换 `x' = s·(x + K·y) + dx` 作用到每一枚 CFF 轮廓,`K = 0.16`,按全库最紧的一枚字形定出统一收拢 `s = 0.79576`,有效倾角 **7.26°**;再把每枚字形的墨迹重心放回自己的步进格中央。这样斜过去也不会横向溢出被终端裁掉。

**步进一律不变**:NF 系 500 / 1000,NF Wide 系 600 / 1200;`cmap`、字形名、162 组连字、10,379 枚 NF 图标、GSUB / GPOS 与竖排度量逐项不动。斜体元数据(`name`、`fsSelection`、`macStyle`、`post.italicAngle`、`hhea` caret、bbox、lsb)写齐。12 枚各跑一遍独立验收,抽样 300 枚字形的 bbox 与仿射预期一致、轮廓数一致,原本落在格内的斜体后仍不越格;三张样张四边 9% 安全区墨迹 0 越界、缺字 0。

说句实话:这是 oblique,不是重新设计的意大利体,笔形与圆头都没变;轮廓统一收拢约 20%,斜体看着会比正体略瘦。技术细节与复现方法见 [ITALIC.md](ITALIC.md)。

## 下载与安装 Install

在 `fonts/` 里下载需要的 `.otf` 文件,双击安装即可。

在编辑器里设置字体名,例如 VS Code:

```json
"editor.fontFamily": "'Mochi Mono NF Wide', monospace",
"editor.fontLigatures": true
```

把字体名换成 `'Mochi Mono Ligature'`、`'Mochi Mono NF'` 即可切到另外几路;想要带点的 `0`,用 `'Mochi Mono NF Dot'` 或 `'Mochi Mono NF Wide Dot'`。斜体不用换家族名,在编辑器里选 Italic / Bold Italic 样式即可;部分终端需要在字体设置里单独指定 `Mochi Mono NF Italic`。

## 自己构建 Build

基于 Noto Sans Mono CJK SC,用 [fontTools](https://github.com/fonttools/fonttools) 处理:

```bash
pip install fonttools pillow

# 1. 基础版:圆角化
python3 build/build.py \
  --regular NotoSansCJK-Regular.ttc \
  --bold NotoSansCJK-Bold.ttc \
  --out fonts

# 2. 连字版:在基础版上添加连字、Powerline 和图标
python3 build/build_ligature.py --src fonts --out fonts

# 3. NF 分支:完整图标 + 两种格宽(需一份 OFL 的 Nerd Fonts 补丁字体)
python3 build/build_nf.py --src fonts --nf /path/to/NerdFont-Patched.ttf --out fonts

# 4. 预览图(需要 Pillow)
python3 build/preview.py
python3 build/preview_ligature.py
python3 build/preview_ilL10Oo.py

# 5. 点零分支:只改 U+0030 一个字形
python3 build/build_dotted_zero.py --src fonts --out fonts
python3 build/preview_dotted_zero.py

# 6. 斜体分支:六个家族各两档字重
python3 build/build_mochi_italic.py --out fonts-italic
python3 build/preview_italic.py
python3 build/verify_italic.py
```

圆角半径可以在 `build/build.py` 的 `PARAMS` 里调整(`r_convex` 外角,`r_concave` 内角)。

## 已知限制 Notes

- 只收录了常用字符集,不含生僻字、日文汉字变体和韩文;NF 分支补的是图标,不是汉字
- 圆角是程序统一处理的,没有逐字手工调整,个别字的笔画交界处可能有小瑕疵,欢迎提 issue
- 连字是程序按规则用线条和字形拼出来的,没有逐个手工调整;`>>=`、`>=>` 这类多个箭头头叠在一起的形状比较紧凑,欢迎反馈
- NF 图标沿用上游轮廓,没有跟着中文一起做圆角,笔画端头会比方头的中文更利落一点
- 基础版的 `vert` / `vrt2` 竖排特性没有迁到 NF 分支(字形已重命名),竖排请用基础版
- NF Wide 只改格宽,不加粗笔画;要更粗请装 Bold
- 点零只落在 NF 与 NF Wide 两路;基础版与 Ligature 家族的 `0` 仍是原来的样子
- 斜体是几何倾斜(oblique),不是重新设计的意大利体;轮廓统一收拢约 20%,看着比正体略瘦,换来的是墨迹不越格。没有做可变字体的 `slnt` 轴

## 授权 License

基于 [Noto Sans Mono CJK SC](https://github.com/notofonts/noto-cjk)(Copyright 2014-2021 Adobe)修改,
使用 [SIL Open Font License 1.1](OFL.txt) 发布。

NF 分支另合并了一套 OFL 1.1 的 Nerd Fonts 图标字形,来源、版权行与改动清单见 [NF-NOTICES.md](NF-NOTICES.md)。点零分支只改 `U+0030` 一枚字形,不引入新的字形来源;斜体分支只在既有轮廓上做几何变换,也不引入新的字形来源,版权行与许可字段原样保留。整份字体仍按 OFL 1.1 发布,许可全文随仓库附带。
