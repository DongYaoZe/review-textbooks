from pathlib import Path
import datetime as dt
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "collections" / "_source_pdf"
DEST = ROOT / "collections"
SNAP = DEST / "_source_pdf"
DEST.mkdir(parents=True, exist_ok=True)
SNAP.mkdir(parents=True, exist_ok=True)

def date_key(v):
    if not isinstance(v, str): return None
    m = re.search(r"(20\d{2})[/\-.](\d{1,2})[/\-.](\d{1,2})", v)
    if m:
        year, month, day = map(int, m.groups())
        try: return (year,month,day)
        except ValueError: pass
    m = re.search(r"(20\d{2})[/\-.](\d{1,2})",v)
    if m:
        year, month = map(int,m.groups())
        if 1 <= month <= 12: return (year,month,15)
    return None

def academic_year(obj, paper_id):
    value = obj.get("academic_year","")
    if not isinstance(value,str): value=""
    m = re.search(r"(20\d{2})\s*[/\-—–~～至]\s*(?:20)?(\d{2,4})",value)
    if m:
        first = int(m.group(1))
        second = int(m.group(2))
        if second < 100: second = first // 100 * 100 + second
        return (first, second)
    m = re.search(r"20\d{2}", paper_id)
    if m:
        first = int(m.group())
        return (first,first)
    return (9999,9999)

def is_mid(obj,paper_id):
    raw_kind = str(obj.get("exam_kind") or obj.get("exam_type") or "")
    course = str(obj.get("course") or obj.get("catalog_course") or "")
    title = str(obj.get("original_title") or obj.get("title") or "")
    # 只将纯“数理统计”课程的期中卷归入期末部分；
    # “概率论与数理统计”期中保持期中类。
    is_statistics = ("数理统计" in course and "概率论" not in course) or ("数理统计" in title and "概率论" not in title)
    if "期末" in raw_kind: return False, "卷面期末"
    if "期中" in raw_kind: return (False, "数理统计期中列入期末") if is_statistics else (True,"卷面期中")
    if "midterm" in paper_id.lower(): return (False,"数理统计期中列入期末") if is_statistics else (True,"文件标识期中")
    return False,"期别未明确，暂置期末"

def tex_escape(s):
    chars={"\\":r"\textbackslash{}","{":r"\{","}":r"\}","%":r"\%","#":r"\#","&":r"\&","_":r"\_","$":r"\$","~":r"\textasciitilde{}","^":r"\textasciicircum{}"}
    return "".join(chars.get(ch,ch) for ch in s)

def simple_title(obj,pid):
    s=str(obj.get("original_title") or obj.get("title") or "")
    if not s or s=="未注明": s=pid.replace("_"," ")
    s=" ".join(s.split()).strip()
    # 中文目录标题适度缩短，详情保留在各卷第一页
    return s[:60]+("…" if len(s)>60 else "")

entries=[]
for path in sorted((ROOT/"metadata").glob("*.json")):
    pid=path.stem
    plain=OUTPUT/(pid+".pdf")
    if not plain.is_file(): raise FileNotFoundError(plain)
    try: obj=json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as e: raise RuntimeError(str(path)+" JSON invalid: "+str(e))
    mid,reason=is_mid(obj,pid)
    dy=academic_year(obj,pid)
    exact=date_key(obj.get("exam_date"))
    # 已知具体日期优先；无日期时按可确认学年顺序。
    # 第二学期的无日期卷排于该学年后一年的六月附近；其余排于首年的十一月附近。
    semester=str(obj.get("semester") or "")
    inferred=(dy[1],6,15) if dy[1]<9999 and (("第二" in semester) or (not mid and dy[1]>dy[0])) else (dy[0],11,15)
    ordering=exact if exact else inferred
    stamp=(str(obj.get("exam_date")) if exact else str(obj.get("academic_year") or "年份未注明"))
    if stamp in ("未注明","None",""): stamp=pid.split("_")[0]
    entries.append({"id":pid,"title":simple_title(obj,pid),"midterm":mid,"reason":reason,
     "sort":ordering,"year_label":stamp,"paper":plain,
     "solutions":OUTPUT/(pid+"_solutions.pdf"),
     "academic_year":obj.get("academic_year"),"exam_date":obj.get("exam_date")})
entries.sort(key=lambda e:(0 if e["midterm"] else 1,e["sort"],e["id"]))

def snapshot(src):
    return src

def page_count(path):
    cmd=["pdfinfo",str(path)]
    output=subprocess.run(cmd,capture_output=True,timeout=15)
    if output.returncode: raise RuntimeError("pdfinfo failed: "+str(path))
    m=re.search(rb"Pages:\s*(\d+)",output.stdout)
    if not m: raise RuntimeError("PDF page count missing: "+str(path))
    return int(m.group(1))

for e in entries:
    e["paper_snapshot"]=snapshot(e["paper"])
    e["paper_pages"]=page_count(e["paper_snapshot"])
    if e["solutions"].is_file():
        e["solution_snapshot"]=snapshot(e["solutions"])
        e["solution_pages"]=page_count(e["solution_snapshot"])
    else:
        e["solution_snapshot"]=None
        e["solution_pages"]=0

def make_tex(solutions):
    collection_name="历年概率论与数理统计_答案合集" if solutions else "历年概率论与数理统计_原卷合集"
    label="参考解答" if solutions else "原卷题面"
    parts=[
    r"\documentclass[UTF8,11pt,a4paper]{ctexart}",
    r"\usepackage[margin=19mm,top=23mm,bottom=21mm]{geometry}",
    r"\usepackage{pdfpages}",
    r"\usepackage[unicode,bookmarksopen=true,bookmarksnumbered=true,colorlinks=true,linkcolor=blue]{hyperref}",
    r"\hypersetup{pdftitle={历年概率论与数理统计试卷汇编 - "+label+r"},pdfauthor={试卷整理}}",
    r"\setcounter{tocdepth}{2}",
    r"\setcounter{secnumdepth}{-2}",
    r"\setlength{\parindent}{0pt}",
    r"\begin{document}",
    r"\thispagestyle{empty}",
    r"\vspace*{40mm}",
    r"\begin{center}",
    r"{\heiti\fontsize{22}{32}\selectfont 概率论与数理统计\par}",
    r"\vspace{10mm}",
    r"{\heiti\fontsize{19}{27}\selectfont 历年试卷汇编\par}",
    r"\vspace{10mm}",
    r"{\large "+label+r"\par}",
    r"\vspace{11mm}",
    r"{\normalsize 期中试卷 \quad／\quad 期末试卷\par}",
    r"\vspace{4mm}",
    r"{\small 各部分依考试时间由早到晚编排\par}",
    r"\end{center}",
    r"\vfill",
    r"\begin{center}\small 数理统计期中试卷收录于期末部分\end{center}",
    r"\newpage",
    r"\tableofcontents",
    r"\clearpage",
    r"\pagestyle{empty}",
    r"\markboth{}{}",
    ]
    for mid,segment in [(True,"第一部分：期中试卷"),(False,"第二部分：期末试卷")]:
        parts.extend([r"\clearpage",r"\phantomsection",
                      r"\section*{"+segment+r"}",
                      r"\addcontentsline{toc}{section}{"+segment+r"}",
                      r"\vspace{6mm}",
                      r"本部分按可确认的考试日期、学年顺序编排。",
                      r"\clearpage"])
        group=[e for e in entries if e["midterm"]==mid]
        for seq,e in enumerate(group,1):
            title=e["year_label"]+"　"+e["title"]
            title=tex_escape(title)
            tag=("s" if solutions else "q")+str(seq)+("m" if mid else "f")
            selected=e["solution_snapshot"] if solutions else e["paper_snapshot"]
            if selected is None:
                parts.extend([
                r"\clearpage",
                r"\phantomsection",
                r"\addcontentsline{toc}{subsection}{"+title+r"（答案暂缺）}",
                r"\begin{center}",
                r"{\heiti\Large "+title+r"\par}",
                r"\vspace{20mm}",
                r"{\normalsize 本卷参考答案尚未提供。}",
                r"\end{center}",
                r"\clearpage"])
            else:
                path="collections/_source_pdf/"+selected.name
                # addtotoc 在所包含的第一页建立 TOC 目标和 PDF 书签
                parts.append(r"\includepdf[pages=-,pagecommand={\thispagestyle{empty}},addtotoc={1,subsection,2,{"+title+r"},"+tag+r"}]{"+path+r"}")
    parts.extend([r"\end{document}",""])
    target=DEST/(collection_name+".tex")
    target.write_text("\n".join(parts),encoding="utf-8")
    return target

question_tex=make_tex(False)
answer_tex=make_tex(True)
manifest={"generated_at":dt.datetime.now().isoformat(timespec="seconds"),
          "total_exam_count":len(entries),"midterm_count":sum(e["midterm"] for e in entries),
          "final_count":sum(not e["midterm"] for e in entries),
          "missing_answers":[e["id"] for e in entries if not e["solution_snapshot"]],
          "entries":[{"id":e["id"],"title":e["title"],"section":"期中" if e["midterm"] else "期末",
                      "sort_date":[*e["sort"]],"year_label":e["year_label"],
                      "classification":e["reason"],
                      "question_pdf_pages":e["paper_pages"],
                      "answer_pdf_pages":e["solution_pages"]} for e in entries]}
(DEST/"catalog_manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
print("TOTAL",manifest["total_exam_count"],"MID",manifest["midterm_count"],"FINAL",manifest["final_count"])
print("MISSING",manifest["missing_answers"])
for e in entries:
 print("ENTRY", "MID" if e["midterm"] else "FINAL",str(e["sort"]),e["id"],"q",e["paper_pages"],"a",e["solution_pages"])
print("GENERATED",question_tex.name,answer_tex.name)
