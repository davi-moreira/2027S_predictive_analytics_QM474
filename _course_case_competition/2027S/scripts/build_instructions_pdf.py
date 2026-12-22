#!/usr/bin/env python3
"""Build course_case_competition_instructions.pdf from the Markdown beside it.

Same look and same checks as the milestone PDFs (scripts/build_milestone_pdfs.py): every date must carry the right
weekday and be known to the calendar, the Due and Opens rows must match deadlines_2027S.csv, and the voice check
must pass. Any failure stops the build.

Usage (repo root): python3 _course_case_competition/2027S/scripts/build_instructions_pdf.py
"""
import datetime as dt
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[3] / "scripts"))
import build_milestone_pdfs as b  # noqa: E402

SRC = HERE.parents[1] / "course_case_competition_instructions.md"
#: Competition dates that are not class sessions or deadlines: the live window's target closes (NYSE 2027).
LIVE_DATES = {dt.date(2027, 4, d) for d in (2, 9, 16, 23)} | {dt.date(2027, 3, 29), dt.date(2027, 4, 25)}

if __name__ == "__main__":
    rows = b.load_deadlines()
    known = {r["opens"] for r in rows} | {r["due"] for r in rows} | b.calendar_dates() | LIVE_DATES
    meta = b.front_matter(SRC)
    # this document has math: `$` is allowed when every line's signs are paired
    text = SRC.read_text()
    errs = [e for e in b.check(SRC, meta, rows, known) if "bare $" not in e]
    errs += [f"line {n}: unpaired $" for n, line in enumerate(text.splitlines(), 1) if line.count("$") % 2]
    if "—" in text:
        errs.append("em dash in student-facing text")
    if errs:
        sys.exit("✗ not built:\n  - " + "\n  - ".join(errs))
    with tempfile.TemporaryDirectory() as td:
        tpl = Path(td) / "template.typ"
        tpl.write_text(b.TEMPLATE)
        b.render(SRC, tpl, SRC.with_suffix(".pdf"))
    print(f"✓ {SRC.with_suffix('.pdf').name}: {b.pages(SRC.with_suffix('.pdf'))} pages")
