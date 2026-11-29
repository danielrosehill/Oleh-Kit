#!/usr/bin/env python3
"""Extract Hebrew text from a PDF in logical (reading) order.

    python3 scripts/extract_text.py <in.pdf> [--images DIR] [--dpi 100]

Prints JSON: {"source", "method", "pages": [{"page", "text", "image"}], "warnings": [...]}

What it fixes (see references/rtl-extraction.md for the details and the wrong turns):
  * `pdftotext -layout` (poppler) wraps runs in bidi embedding controls (U+202A..U+202E) and
    sometimes marks (U+200E/U+200F, U+2066..U+2069). They are stripped; the text underneath is
    already in logical order.
  * Some generators store Hebrew in visual order, so a line comes out reversed ("םולש" for
    "שלום"). Detected by Hebrew final letters (ך ם ן ף ץ) at the start of words instead of the
    end, and repaired by reversing the Hebrew runs of that line.
  * `-raw` output from some PDFs spaces out every letter ("ש ל ו ם"); if `-layout` yields
    nothing, the raw text is collapsed back into words.
  * With `-layout`, table columns of an RTL table come out left-to-right on the line, i.e.
    the LAST column first. That is reported in warnings; read the page image to map columns.
  * No text at all = scanned image: a warning says so; translate from the page images instead.

`--images DIR` also renders each page to PNG (pdftoppm) so the agent can look at the layout,
tables and anything the text layer missed. Falls back to pypdf when pdftotext is missing
(run then with: uv run --with pypdf scripts/extract_text.py ...).
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys

BIDI_CONTROLS = re.compile("[‎‏‪-‮⁦-⁩﻿]")
HEB = "֐-׿יִ-ﭏ"
HEB_WORD = re.compile(f"[{HEB}][{HEB}\"'״׳]*")
FINALS = set("ךםןףץ")
HEB_RUN = re.compile(f"[{HEB}][{HEB}\\s\"'״׳.,:\\-]*[{HEB}]|[{HEB}]")


def line_is_visual(line: str) -> bool:
    """True when the line's Hebrew words look stored in visual (reversed) order."""
    start = end = 0
    for w in HEB_WORD.findall(line):
        if len(w) < 2:
            continue
        if w[0] in FINALS:
            start += 1
        if w[-1] in FINALS:
            end += 1
    return start >= 2 and start > end


def fix_visual_line(line: str) -> str:
    # Reverse each Hebrew run character-wise; the run order on the line is then also reversed
    # relative to the Latin/number runs, which a reader resolves; good enough for translation.
    return HEB_RUN.sub(lambda m: m.group(0)[::-1], line)


def collapse_spaced_letters(text: str) -> str:
    # "ש ל ו ם  ע ו ל ם" -> "שלום עולם": single Hebrew letters separated by single spaces.
    return re.sub(f"(?<=[{HEB}]) (?=[{HEB}](?:\\s|$))", "", text)


NEUTRAL_FIXES = [
    # "תאריך01.12.2026 :" -> "תאריך: 01.12.2026"   (label glued to a number, its colon pushed past it)
    (re.compile(f"([{HEB}.])(\\*?\\d[\\d./\\-]*\\d) ([:.,])"), r"\1\3 \2"),
    # "הנדון :אי" / "לקוחות  ,03" -> "הנדון: אי" / "לקוחות, 03"   (punctuation stuck to the next word)
    (re.compile(f"(?<=[{HEB}\\w\"]) +([:,;.])(?=[{HEB}\\d])"), r"\1 "),
    # "30ימים" -> "30 ימים"
    (re.compile(f"(\\d)([{HEB}])"), r"\1 \2"),
    # "שלוחה .2" at line end -> "שלוחה 2."
    (re.compile(f"([{HEB}]) \\.(\\d+)$"), r"\1 \2."),
]


def fix_neutrals(line: str) -> str:
    """Poppler attaches neutral punctuation next to a number to the number's LTR run, so it lands on the
    wrong side once the bidi controls are gone. Put it back where a Hebrew reader sees it."""
    if not re.search(f"[{HEB}]", line):
        return line
    for rx, rep in NEUTRAL_FIXES:
        line = rx.sub(rep, line)
    return line


def clean(text: str, warnings: list, page: int) -> str:
    text = BIDI_CONTROLS.sub("", text)
    out, fixed = [], 0
    for line in text.splitlines():
        if line_is_visual(line):
            line = fix_visual_line(line)
            fixed += 1
        out.append(fix_neutrals(line).rstrip())
    if fixed:
        warnings.append(f"page {page}: {fixed} line(s) were in visual order and were reversed; check them against the page image")
    return "\n".join(out).strip("\n")


def pdftotext(pdf: str, mode: str, page: int) -> str:
    r = subprocess.run(["pdftotext", mode, "-enc", "UTF-8", "-f", str(page), "-l", str(page), pdf, "-"],
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def page_count(pdf: str) -> int:
    if shutil.which("pdfinfo"):
        r = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True)
        m = re.search(r"^Pages:\s+(\d+)", r.stdout, re.M)
        if m:
            return int(m.group(1))
    from pypdf import PdfReader  # type: ignore
    return len(PdfReader(pdf).pages)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--images", default=None, help="directory for page PNGs")
    ap.add_argument("--dpi", type=int, default=100)
    a = ap.parse_args()

    warnings: list = []
    pages = []
    n = page_count(a.pdf)
    method = "pdftotext -layout" if shutil.which("pdftotext") else "pypdf"
    reader = None
    for p in range(1, n + 1):
        if method == "pdftotext -layout":
            raw = pdftotext(a.pdf, "-layout", p)
            if not raw.strip():
                raw = collapse_spaced_letters(pdftotext(a.pdf, "-raw", p))
        else:
            if reader is None:
                from pypdf import PdfReader  # type: ignore
                reader = PdfReader(a.pdf)
            raw = reader.pages[p - 1].extract_text() or ""
        text = clean(raw, warnings, p)
        if not text.strip():
            warnings.append(f"page {p}: no text layer (scanned image?); translate from the page image")
        pages.append({"page": p, "text": text, "image": None})

    if any(re.search(f"[{HEB}].{{8,}}\\s{{4,}}.*[{HEB}]", pg["text"]) for pg in pages):
        warnings.append("multi-column lines found: in RTL tables the rightmost column is printed LAST on each line; map columns from the page image")

    if a.images and shutil.which("pdftoppm"):
        os.makedirs(a.images, exist_ok=True)
        subprocess.run(["pdftoppm", "-r", str(a.dpi), "-png", a.pdf, os.path.join(a.images, "page")], check=False)
        imgs = sorted(glob.glob(os.path.join(a.images, "page-*.png")))
        for pg, img in zip(pages, imgs):
            pg["image"] = img
    elif a.images:
        warnings.append("pdftoppm not found: no page images (install poppler-utils)")

    print(json.dumps({"source": a.pdf, "method": method, "pages": pages, "warnings": warnings},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
