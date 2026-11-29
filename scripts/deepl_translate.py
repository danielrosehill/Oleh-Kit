#!/usr/bin/env python3
"""Optional engine: translate Hebrew paragraphs with the DeepL API.

    echo '["paragraph 1", "paragraph 2"]' | DEEPL_API_KEY=... python3 scripts/deepl_translate.py [--target EN-GB]

Reads a JSON list of Hebrew strings on stdin, prints a JSON list of English strings in the same order.
Numbers, dates, IDs and amounts are wrapped in <keep> tags so DeepL leaves them exactly as they are.
Key: environment variable DEEPL_API_KEY (or --key-env NAME). Free keys end in ':fx' and use api-free.deepl.com.
Standard library only. DeepL has supported Hebrew since 2025-06-24 (see references/engines.md).
"""
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request

KEEP = re.compile(r"(\*?\d[\d.,/:\-]*\d|\*?\d)")


def protect(s: str) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return KEEP.sub(r"<keep>\1</keep>", s)


def unprotect(s: str) -> str:
    s = re.sub(r"</?keep>", "", s)
    return s.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", default="EN-GB", help="EN-GB or EN-US")
    ap.add_argument("--key-env", default="DEEPL_API_KEY")
    a = ap.parse_args()

    key = os.environ.get(a.key_env)
    if not key:
        raise SystemExit(f"{a.key_env} is not set")
    host = "api-free.deepl.com" if key.endswith(":fx") else "api.deepl.com"
    texts = json.load(sys.stdin)
    if not isinstance(texts, list):
        raise SystemExit("stdin must be a JSON list of strings")

    out = []
    for i in range(0, len(texts), 50):  # DeepL accepts up to 50 texts per request
        batch = texts[i:i + 50]
        form = [("source_lang", "HE"), ("target_lang", a.target), ("tag_handling", "xml"),
                ("ignore_tags", "keep"), ("preserve_formatting", "1")] + [("text", protect(t)) for t in batch]
        req = urllib.request.Request(f"https://{host}/v2/translate", data=urllib.parse.urlencode(form).encode(),
                                     headers={"Authorization": f"DeepL-Auth-Key {key}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            out += [unprotect(t["text"]) for t in json.load(r)["translations"]]
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
