#!/usr/bin/env python3
"""Check whether a PDF is password-protected and, if so, decrypt it.

Run through uv (never pip):
    uv run --with pypdf --with cryptography scripts/decrypt_pdf.py <in.pdf> [--password P] [--out OUT.pdf]

Output: one JSON object on stdout.
    {"encrypted": false, "path": "<in.pdf>"}                       not locked: use the original
    {"encrypted": true, "needs_password": true}                     locked, no/wrong password given
    {"encrypted": true, "decrypted": true, "path": "<OUT.pdf>"}     decrypted copy written

Exit code 0 in all three cases; 2 when a password was given and is wrong; 1 on other errors.
The decrypted copy is a working file: write it to a temp dir, never next to the original
and never upload it. Many Israeli institutions lock letters with the last 4 digits of the
recipient's ID number (teudat zehut); some use the full ID or the date of birth (DDMMYYYY).
"""
import argparse
import json
import os
import sys
import tempfile

from pypdf import PdfReader, PdfWriter


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--password", default=None)
    ap.add_argument("--out", default=None, help="where to write the decrypted copy (default: temp dir)")
    a = ap.parse_args()

    reader = PdfReader(a.pdf)
    if not reader.is_encrypted:
        print(json.dumps({"encrypted": False, "path": a.pdf}))
        return 0

    # Some PDFs are "encrypted" with an empty user password (owner restrictions only).
    for pw in ([a.password] if a.password is not None else []) + [""]:
        try:
            if reader.decrypt(pw):
                break
        except Exception:  # noqa: BLE001  wrong password or unsupported cipher
            continue
    else:
        print(json.dumps({"encrypted": True, "needs_password": True}))
        return 2 if a.password is not None else 0

    out = a.out or os.path.join(tempfile.mkdtemp(prefix="oleh-kit-"), "decrypted.pdf")
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    if reader.metadata:
        writer.add_metadata({k: v for k, v in reader.metadata.items() if isinstance(v, str)})
    with open(out, "wb") as fh:
        writer.write(fh)
    print(json.dumps({"encrypted": True, "decrypted": True, "path": out}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
