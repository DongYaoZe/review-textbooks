"""Build selected textbooks from source in fresh, isolated directories."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
BOOKS = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
DIST = ROOT / "dist"


def compile_tex(work, stem):
    """Repeat XeLaTeX for contents, links, last-page labels and TikZ overlays."""
    log = work / (stem + ".log")
    cmd = ["xelatex", "-no-shell-escape", "-recorder", "-interaction=nonstopmode",
           "-file-line-error", "-halt-on-error", stem + ".tex"]
    for n in range(4):
        with (work / (stem + ".txt")).open("wb") as stream:
            subprocess.run(cmd, cwd=work, stdout=stream, stderr=subprocess.STDOUT, check=True)
        info = log.read_text(encoding="utf-8", errors="replace")
        if n >= 1 and "Rerun to get" not in info and "Rerun LaTeX" not in info:
            break


def build(key):
    entry = BOOKS[key]
    work = Path(tempfile.mkdtemp(prefix=key + "-", dir=ROOT / ".build"))
    print(f"[{key}] {work}", flush=True)
    try:
        shutil.copytree(ROOT / key, work, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("*.log", "*.aux", "*.out", "*.fls",
                                                      "*.toc", "*.xdv", "*.fdb_latexmk",
                                                      "_source_pdf", "__pycache__", "output"))
        if (work / "build.py").exists():
            subprocess.run([sys.executable, "build.py"], cwd=work, check=True)
        else:
            if (work / "make_booklets.py").exists():
                subprocess.run([sys.executable, "make_booklets.py"], cwd=work, check=True)
            for stem in entry["outputs"]:
                compile_tex(work, stem)
        for stem, name in entry["outputs"].items():
            shutil.copyfile(work / (stem + ".pdf"), DIST / name)
            print(f"[{key}] dist/{name}", flush=True)
        if (work / "quiz.html").exists():
            shutil.copyfile(work / "quiz.html", DIST / entry["outputs"]["main"].replace(".pdf", "-quiz.html"))
    except Exception:
        print(f"[{key}] Failed. See {work} for TeX logs.", file=sys.stderr)
        raise
    else:
        shutil.rmtree(work)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("books", nargs="*", help="directory names from the catalog")
    parser.add_argument("--all", action="store_true", help="build all books")
    parser.add_argument("--list", action="store_true", help="list book directories")
    parser.add_argument("-j", type=int, default=1, help="number of books to build in parallel")
    args = parser.parse_args()
    if args.list:
        for key in BOOKS:
            print(f'{key:26} {BOOKS[key]["title"]}')
        sys.exit()
    keys = list(BOOKS) if args.all else list(dict.fromkeys(args.books))
    if not keys or any(k not in BOOKS for k in keys) or args.j < 1:
        parser.error("Choose --all or valid book directories from --list, and use -j >= 1.")
    if not shutil.which("xelatex"):
        parser.error("XeLaTeX is missing from PATH.")
    DIST.mkdir(exist_ok=True)
    (ROOT / ".build").mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.j) as pool:
        list(pool.map(build, keys))
