#!/usr/bin/env python3
"""Render a translated letter (JSON) to HTML, then to PDF with headless Chromium/Chrome.

    python3 scripts/render_pdf.py <translation.json> <out.pdf> [--html OUT.html] [--chrome PATH]

No compiler, no Typst, no LaTeX: the PDF is a headless-browser print (`--print-to-pdf`).
Standard library only. Schema: references/translation-schema.md. Every page carries the
footer line "Translated by Claude." (or `footer_credit` from the JSON when another engine did
the translating), and page 1 opens with the UNOFFICIAL MACHINE TRANSLATION notice.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "templates", "letter.html")
CHROME_CANDIDATES = [
    "chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "microsoft-edge",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]
URL = re.compile(r"(https?://[^\s<]+[^\s<.,;:)])")


def esc(s) -> str:
    s = html.escape(str(s))
    return URL.sub(r'<a href="\1">\1</a>', s)


def lines(v) -> str:
    return "<br>".join(esc(x) for x in (v if isinstance(v, list) else [v]))


def render_block(b: dict) -> str:
    t = b.get("type")
    if t == "sender":
        return f'<div class="sender">{lines(b.get("lines") or b.get("text"))}</div>'
    if t == "meta":
        rows = "".join(f'<div><span class="k">{esc(k)}:</span> {esc(v)}</div>' for k, v in b["rows"])
        return f'<div class="meta">{rows}</div>'
    if t == "address":
        label = f'<div class="k">{esc(b["label"])}</div>' if b.get("label") else ""
        return f'<div class="address">{label}{lines(b["lines"])}</div>'
    if t == "salutation":
        return f'<p class="salutation">{esc(b["text"])}</p>'
    if t == "subject":
        return f'<div class="subject">{lines(b.get("lines") or b.get("text"))}</div>'
    if t == "heading":
        return f'<h2>{esc(b["text"])}</h2>'
    if t == "paragraph":
        return f'<p>{esc(b["text"])}</p>'
    if t == "fields":
        cells = "".join(f'<div class="field"><span class="k">{esc(k)}:</span> <span class="v">{esc(v)}</span></div>'
                        for k, v in b["rows"])
        return f'<div class="fields">{cells}</div>'
    if t == "table":
        cap = f'<caption>{esc(b["caption"])}</caption>' if b.get("caption") else ""
        head = "".join(f"<th>{esc(h)}</th>" for h in b.get("header", []))
        body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in b["rows"])
        return f'<table>{cap}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'
    if t == "list":
        intro = f'<p>{esc(b["intro"])}</p>' if b.get("intro") else ""
        items = "".join(f"<li>{esc(i)}</li>" for i in b["items"])
        return f'{intro}<ul>{items}</ul>'
    if t == "closing":
        return f'<div class="closing">{lines(b["lines"])}</div>'
    if t == "letter-footer":
        return f'<div class="letter-footer">{lines(b.get("lines") or b.get("text"))}</div>'
    if t == "translator-note":
        return f'<div class="tnote"><span class="k">Translator\'s note:</span> {esc(b["text"])}</div>'
    raise SystemExit(f"unknown block type: {t!r}")


def notice(d: dict) -> str:
    src = d["source"]
    return (
        '<div class="notice"><strong>UNOFFICIAL MACHINE TRANSLATION.</strong> '
        "This is a machine-generated English translation of the official Hebrew document "
        f'<code>{esc(src["filename"])}</code> ({esc(src["location"])}), made on {esc(d["translated_on"])} '
        f"with {esc(d['engine'])}. It has no legal standing. The Hebrew original is authoritative.</div>"
    )


def build_html(d: dict) -> str:
    with open(TEMPLATE, encoding="utf-8") as fh:
        tpl = fh.read()
    body = notice(d) + "\n".join(render_block(b) for b in d["blocks"])
    return (tpl.replace("{{TITLE}}", esc(d.get("title") or d["source"]["filename"]))
               .replace("{{CREDIT}}", esc(d.get("footer_credit") or "Translated by Claude."))
               .replace("{{BODY}}", body))


def find_chrome(explicit):
    for c in ([explicit] if explicit else []) + [os.environ.get("OLEH_KIT_CHROME", "")] + CHROME_CANDIDATES:
        if c and (shutil.which(c) or os.path.exists(c)):
            return shutil.which(c) or c
    raise SystemExit("no Chromium/Chrome found: set OLEH_KIT_CHROME or config chrome_path")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("out")
    ap.add_argument("--html", default=None)
    ap.add_argument("--chrome", default=None)
    a = ap.parse_args()

    with open(a.json, encoding="utf-8") as fh:
        d = json.load(fh)
    for k in ("source", "engine", "translated_on", "blocks"):
        if k not in d:
            raise SystemExit(f"translation JSON is missing {k!r}")

    work = tempfile.mkdtemp(prefix="oleh-kit-render-")
    html_path = a.html or os.path.join(work, "letter.html")
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(build_html(d))

    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = [find_chrome(a.chrome), "--headless=new", "--disable-gpu", "--no-sandbox",
           f"--user-data-dir={os.path.join(work, 'profile')}", "--no-pdf-header-footer",
           "--run-all-compositor-stages-before-draw", "--virtual-time-budget=3000",
           f"--print-to-pdf={out}", "file://" + os.path.abspath(html_path)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0 or not os.path.exists(out) or os.path.getsize(out) == 0:
        sys.stderr.write(r.stderr[-2000:])
        raise SystemExit("Chrome print-to-pdf failed")
    print(json.dumps({"pdf": out, "html": html_path, "bytes": os.path.getsize(out)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
