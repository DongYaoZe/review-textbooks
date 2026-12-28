"""Build both volumes from the same exam sources. Requires Python 3 and XeLaTeX."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
PARTS = ROOT / "collections" / "_source_pdf"


def typeset(source, name, folder):
    cmd = ["xelatex", "-no-shell-escape", "-interaction=nonstopmode",
           "-halt-on-error", "-file-line-error", "-recorder", "-jobname=" + name,
           "-output-directory=" + folder.relative_to(ROOT).as_posix(), source]
    print(name, flush=True)
    for step in range(4):
        with (folder / (name + ".txt")).open("wb") as log:
            subprocess.run(cmd, cwd=ROOT, check=True, stdout=log, stderr=subprocess.STDOUT)
        info = (folder / (name + ".log")).read_text("utf-8", errors="replace")
        if step and "Rerun to get" not in info and "Rerun LaTeX" not in info:
            break


def build_pair(path):
    source = path.relative_to(ROOT).as_posix()
    typeset(source, path.stem, PARTS)
    name = path.stem + "_solutions"
    driver = PARTS / (name + "_driver.tex")
    driver.write_text("\\def\\SHOWSOLUTIONS{1}\n\\input{" + source + "}\n", encoding="utf-8")
    typeset(driver.relative_to(ROOT).as_posix(), name, PARTS)


if __name__ == "__main__":
    PARTS.mkdir(parents=True, exist_ok=True)
    papers = sorted(p for p in (ROOT / "papers").glob("*.tex") if p.stem != "TEMPLATE")
    volumes = {"questions": "原卷", "solutions": "答案"}
    sources = {}
    for job, label in volumes.items():
        tex = ROOT / "collections" / ("历年概率论与数理统计_" + label + "合集.tex")
        sources[job] = tex.relative_to(ROOT).as_posix()
        ids = re.findall(r"collections/_source_pdf/([^{}]+)\.pdf", tex.read_text("utf-8"))
        suffix = "_solutions" if job == "solutions" else ""
        if not papers or sorted(ids) != sorted(p.stem + suffix for p in papers):
            raise ValueError(f"目录与试卷文件不一致。请检查 {tex.name}")
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(build_pair, papers))
    for job, source in sources.items():
        typeset(source, job, ROOT / "collections")
