"""Typeset each set and assemble the bookmarked volume."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent


def run(source):
    print(source.name, flush=True)
    cmd = ["xelatex", "-no-shell-escape", "-interaction=nonstopmode", "-recorder",
           "-halt-on-error", "-file-line-error", source.name]
    with source.with_suffix(".txt").open("wb") as log:
        subprocess.run(cmd, cwd=ROOT, check=True, stdout=log, stderr=subprocess.STDOUT)


if __name__ == "__main__":
    for path in sorted(ROOT.glob("set-*.tex")):
        run(path)
    for _ in range(3):
        run(ROOT / "main.tex")
