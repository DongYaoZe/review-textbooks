
## 主体知识：第0--13章
0. 人工智能简介
1. 机器学习基础
2. 深度学习基础
3. 卷积神经网络
4. 循环神经网络
5. 注意力与 Transformer
6. 自然语言处理中的自监督学习
7. 计算机视觉中的自监督学习
8. 生成式模型基础
9. 生成式模型进阶
10. 分词与大语言模型
11. 多模态大模型
12. 大模型微调技术
13. 具身智能与多智能体简介

> 注：第0章到第13章按编号实际上共有14章。本工程完整采用全部14个编号章节。

## 扩展专题
原 v3 中未归入上述主线的理论内容全部保留，并调整为扩展专题：
- 数学工具
- 搜索、CSP与博弈
- 知识表示、逻辑与不确定性推理
- 概率图模型与贝叶斯推断
- 因果、不确定性与概率校准
- 现代计算机视觉
- NLP系统
- RAG、工具调用与Agent
- 图机器学习与GNN
- 推荐系统
- 时间序列
- 可信AI
- 大规模AI系统

## 实践
完整保留 v3 的19章实践：
- Colab/Python/NumPy
- 传统ML与神经网络手写
- PyTorch/CNN/RNN/Transformer
- 训练工程、综合项目、部署
- Pandas/sklearn、Hugging Face
- RAG、Agent、检测/分割、GNN、时间序列、MLOps

## 出版图形
本版新增纯 LaTeX/TikZ 图形，不依赖外部图片：
- 科技风封面
- 内扉页
- 第0--13章全书主线图
- 封底/尾页

## 工程规模
- 核心主章：14
- 原理论文件保留：29
- 实践章节：19
- 附录：9
- TeX 文件：97
- TeX 源码约：722 KB

## 编译
主文件：`main.tex`

推荐 XeLaTeX：
```powershell
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Windows 安装 XeLaTeX 后也可直接运行：
```
compile.bat
```

## 目录
- `core/`：第0--13章主体知识
- `core/fragments/`：由原v3理论章节无损整合形成的正文片段
- `chapters/`：原v3全部理论源文件，完整保留
- `practice/`：全部实践内容
- `appendices/`：9个附录
- `frontmatter/`：封面、前言、使用指南、主线图、参考文献、封底
- `CONTENT_MAPPING.md`：原内容如何被保留/重排的映射
- `BUILD_NOTES.md`：编译与静态检查说明
- `FINAL_REPORT.md`：最终重构报告
