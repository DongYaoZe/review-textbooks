# 大学物理 II：近代物理基础（26秋精编复习课本）

面向南京大学《大学物理 II》期末考试（**第 22—30 章 近代物理基础**，以 `26秋大物下ppt` 与 `作业说明.txt` 为准）的图文并茂 LaTeX 自编课本。

## 内容特色
- **权威融合**：以 `26秋大物下ppt` 为核心教学大纲（完整纳入 26 秋新增 §24.6 量子力学形式理论、全部课堂例题与推荐作业），融合卢德馨《大学物理学（第二版）》教材框架与 `DongYaoZe/university-physics-solutions` 多轮校勘题解。
- **双语衔接**：中文主体流畅推导 + 核心术语附英文 + `Final2`（2003—2020 九套共 55 题）全量按章融入，保留英文原题、中文精译、解题思路与详尽解答（含历年参考答案勘误）。
- **纯矢量重绘插图**：全书使用 TikZ 与 PGFPlots 精确绘制 40+ 幅高清物理示意图与函数图像，无需外部位图文件。
- **考前速查附录**：书末附物理常数表、必备数学工具、全书核心公式卡、基本粒子量子数与守恒律总表，以及 Final2 55 题年份—章节双向索引。

## 目录结构
- `main.tex`：主控编译文件
- `preamble.tex`：版式、字体、色卡、自定义 `tcolorbox` 环境与 TikZ/PGFPlots 样式
- `chapters/cover_preface.tex`：矢量封面、期末周分层复习指南与 Final2 考频图
- `chapters/ch22.tex` ~ `chapters/ch30.tex`：第 22—30 章正文、插图、例题、作业与真题
- `chapters/appendices.tex`：附录 A—E
- `compile.cmd`：Windows 一键两次 XeLaTeX 编译脚本

## 编译说明
- **本地编译**（推荐 TeX Live 2024/2026）：运行 `compile.cmd` 或执行两次 `xelatex main.tex`。
- **TeXPage / Overleaf 云端编译**：打包本目录上传，选择编译器 **XeLaTeX**，主文件设为 `main.tex` 即可。全部使用 TeX Live 内置 Fandol 中文字体与 TeX Gyre Termes / Heros / Termes Math 字体，零本地字体依赖。
