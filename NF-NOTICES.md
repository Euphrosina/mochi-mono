# 来源与许可台账 / Source and license notices

本文件记录 Mochi Mono NF 与 Mochi Mono NF Wide 两枚家族的全部上游来源、改动与许可处理。整份字体软件按 **SIL Open Font License 1.1** 发布,许可全文见 [OFL.txt](OFL.txt)。

## 1. 字形骨架

| 项目 | 内容 |
| --- | --- |
| 上游 | Noto Sans Mono CJK SC,Copyright 2014-2021 Adobe (http://www.adobe.com/) |
| 许可 | SIL OFL 1.1 |
| 本项目改动 | 笔画端点与转角圆角化、字符集精简、非等宽字形适配等宽网格(见 `OFL.txt` 开头声明) |
| 本次改动 | 轮廓重绘为 name-keyed CFF;NF Wide 版每个字形在放宽后的格子里重新居中 |

Adobe 版权行原文保留在 `OFL.txt` 首行,并写进两枚字体的 `name` 表 copyright 字段。`OFL.txt` 开头没有声明 Reserved Font Name,新家族名不触碰上游保留字名。

## 2. 私用区图标

| 项目 | 内容 |
| --- | --- |
| 直接来源 | 一套以 SIL OFL 1.1 发布的 Nerd Fonts 补丁字体(`glyf` 二次曲线,UPM 2000,图标格宽 1220) |
| 图标谱系 | [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) 的 Powerline、Powerline Extra、Font Awesome、Octicons、Devicons、Codicons、Seti-UI、Weather、Material Design Icons 等图标集;各图标集自有许可,由上游补丁字体统一以 OFL 1.1 集成 |
| 数量 | 10,379 个私用区码位:BMP `U+E000–F8FF` 3,499 枚,补充 PUA-A `U+F0000+` 6,880 枚 |
| 本次改动 | 逐码位精确转换为 CFF 三次曲线,按 `cell / 1220` 等比缩放,每枚占一格;未重绘、未增删、未改码位 |

图标字形来自上游补丁字体,不是本仓库手绘;仓库原有的 `build_ligature.py` 手绘图标仍属于 Ligature 家族,两路互不覆盖。Nerd Fonts 各图标集的原始版权与许可归各自权利人所有,随上游补丁字体的 OFL 分发;若需追溯单个图标集的原始许可,请查 Nerd Fonts 项目内的 `LICENSE` 与各图标集说明。

## 3. 连字与 Powerline 形状

162 组编程连字由本仓库 `build_ligature.py` 的形状代码生成,在 `build_nf.py` 里按 500 或 600 的格宽重新实例化,属于本项目自有形状,不引入新的第三方字形。NF 家族的 Powerline 区段由上游图标集覆盖,不再使用 Ligature 家族的手绘版本。

## 4. OFL 1.1 合规要点

- 字体软件整体以 OFL 1.1 发布,不夹带其他许可的字体文件
- 分发时附 `OFL.txt` 全文与 Adobe 版权行(本文件亦随仓库附带)
- 修改版不得使用上游保留字名:本次使用的 `Mochi Mono NF` / `Mochi Mono NF Wide` 均为新名
- 不得单独出售字体本身;样张图片属于「用字体创建的文档」,不受字体许可约束
- `name` 表保留 licenseDescription 与 licenseInfoURL 字段,指向 OFL 与许可 URL

## 5. 考据数字

构建与验收的全部数字(26,787 码位、26,938 字形、10,379 枚图标、162 组连字、9% 安全区等)均可在 [NF-BRANCH.md](NF-BRANCH.md)、`images/样张自检.json` 与 `build/build_nf.py` 里查回,不依赖外部未公开资料。
