"""Extract the four-page review from the same TeX source as the full volume."""
from pathlib import Path

root = Path(__file__).resolve().parent
source = (root / "main.tex").read_text(encoding="utf-8")
front = source[:source.index(r"\thispagestyle{empty}")]
front = front.replace(r"\hyperref[index]{\key{证券行业研究}}", r"\key{证券行业研究}")
body = source[source.index(r"\unit{S}"):source.index(r"\unit{A}")]
(root / "quick.tex").write_text(
    front + r"\hypersetup{pdftitle={证券行业研究 · 考前四页}}" + "\n"
    + body + "\\end{document}\n", encoding="utf-8")
