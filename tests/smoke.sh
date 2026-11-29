#!/usr/bin/env bash
# Smoke test on the synthetic letter: unlock, extract, render, check numbers survive. No network, no build.
# Run: bash tests/smoke.sh      (needs uv, poppler-utils, Chromium or Chrome)
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); FX=$ROOT/tests/fixtures; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
run_py() { uv run -q --with pypdf --with cryptography python3 "$@"; }

r=$(run_py "$ROOT/scripts/decrypt_pdf.py" "$FX/synthetic-letter-locked.pdf"); echo "$r" | grep -q '"needs_password": true'
set +e; run_py "$ROOT/scripts/decrypt_pdf.py" "$FX/synthetic-letter-locked.pdf" --password 9999 >/dev/null; rc=$?; set -e; [ $rc -eq 2 ]
run_py "$ROOT/scripts/decrypt_pdf.py" "$FX/synthetic-letter-locked.pdf" --password 0018 --out "$T/unlocked.pdf" | grep -q '"decrypted": true'

python3 "$ROOT/scripts/extract_text.py" "$T/unlocked.pdf" --images "$T/pages" > "$T/x.json"
for s in "01.12.2026" "000000018" "987.65" "123456" "15/11/2026" "הוראת קבע"; do grep -q "$s" "$T/x.json" || { echo "missing in extraction: $s"; exit 1; }; done
! grep -qP '[\x{202A}-\x{202E}]' "$T/x.json"

python3 "$ROOT/scripts/render_pdf.py" "$FX/synthetic-letter.json" "$T/synthetic-letter-en.pdf" >/dev/null
pdftotext -layout "$T/synthetic-letter-en.pdf" "$T/en.txt"
for s in "UNOFFICIAL MACHINE TRANSLATION" "synthetic-letter.pdf" "987.65" "000000018" "Translated by Claude."; do grep -q "$s" "$T/en.txt" || { echo "missing in PDF: $s"; exit 1; }; done
echo "smoke test passed"
