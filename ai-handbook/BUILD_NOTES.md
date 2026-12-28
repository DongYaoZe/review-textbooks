# 编译与交付说明

## 主文件
`main.tex`

## 推荐编译器
XeLaTeX。

执行：
```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

也可双击 `compile.bat`。

## 依赖
常见 TeX Live / MiKTeX 宏包：
- ctexbook
- geometry
- amsmath / amssymb / amsfonts / bm / mathtools
- booktabs / array / longtable / tabularx / multirow
- enumitem / xcolor / graphicx
- caption / subcaption
- tikz（含 calc library）
- fancyhdr / titlesec / listings / tcolorbox
- hyperref / bookmark / microtype / url

## 已完成静态检查
- 所有 `\input` 目标存在：0 缺失。
- 核心目录共有14个 `\chapter`，对应第0--13章。
- `core/fragments/` 中无残留 `\chapter`。
- 自动整合产生的双反斜杠标题命令：0。
- 全部97个 TeX 文件花括号/环境数量检查：0个结构问题。
- 所有自定义 box 均已定义；直接 `tcolorbox` 由 tcolorbox 宏包原生提供。
- `lstlisting` 开闭数量一致。
- Secret scan：0发现。


## 编号
- 主体：第0--13章
- 扩展专题：第14--26章
- 实践：第27--45章
- 附录：A--I
