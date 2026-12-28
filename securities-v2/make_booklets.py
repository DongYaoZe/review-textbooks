"""Generate the two standalone booklets without maintaining copies of the chapters."""
from pathlib import Path

root = Path(__file__).resolve().parent
source = (root / "main.tex").read_text(encoding="utf-8")
start = source.index(r"\thispagestyle{empty}")
prefix = source[:start]
# The standalone booklets have their own navigation and no full-volume footer.
footer = r"\renewcommand{\extra}{\ifcsname ext#1\endcsname\csname ext#1\endcsname\else\hyperref[R2]{精读目录}\fi}"
if footer not in prefix:
    raise ValueError("The chapter navigation in main.tex has changed.")
prefix = prefix.replace(footer, "")
cover = source[start:source.index(r"\pdfbookmark[0]{从这里开始}")]
cover = cover.replace("期末自学读本 · 第二版", "第二版 · 估值分册")
valuation = source[source.index(r"\unit{N}"):source.index(r"\unit{C}")]
valuation = valuation.replace(r"\go{E7}", "全书 E7")
sector = source[source.index(r"\unit{F}"):source.index(r"\unit{R}")]
sector = sector.replace(r" \go{D3} 的", "")
outputs = {
    "valuation": prefix.replace(r"\hyperref[index]", r"\hyperref[N1]")
                 + r"\hypersetup{pdftitle={证券行业研究 · 从零学估值}}" + "\n"
                 + cover + valuation,
    "industries": prefix + "\\input{industry-index}\n" + sector + "\\input{maps}\n",
}
for name, content in outputs.items():
    (root / (name + ".tex")).write_text(content + "\\end{document}\n", encoding="utf-8")
