"""Typeset each set and assemble the bookmarked volume."""
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent


def run(source):
    # The verbatim package only warns on a missing listing and can leave a blank appendix.
    for name in re.findall(r"\\verbatiminput\{([^}]+)\}", source.read_text(encoding="utf-8")):
        if not (ROOT / name).is_file():
            raise FileNotFoundError(f"{source.name} requires {name}")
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
