---
name: translate-official-pdf
description: Translate an official Hebrew PDF letter (pension fund, Tax Authority, bank, Bituach Leumi, municipality, health fund) into a natural English PDF saved next to the original as <name>-en.pdf, locally or in the same Google Drive folder. Handles password-locked PDFs (often the last 4 digits of the ID), RTL extraction order, keeps every amount, date and ID exactly, and stamps an UNOFFICIAL MACHINE TRANSLATION notice on top. Use on "translate this letter", "what does this Hebrew PDF say in English", "English version of this document", a Drive link or file ID to a Hebrew PDF.
---

# Translate an official Hebrew PDF

Output: `<original stem>-en.pdf` beside the original, with the notice box on top and "Translated by Claude." in
the footer. Plugin root below is `${CLAUDE_PLUGIN_ROOT}`. Read `~/.config/oleh-kit/config.json` first if it exists
(`OLEH_KIT_CONFIG` overrides the path; schema `config/config.example.json`); every key has a default.

**Never compile or build anything.** Python runs only as a short script (with `uv run --with ...` when it needs a
package, never pip). The PDF is a headless-browser print, not Typst or LaTeX.

## 1. Get the file

- **Local path:** use it as it is. The output folder is the original's folder.
- **Google Drive** (link, file ID, or "the letter in folder X"): get the file's name and parent folder ID, then
  download it into a fresh temp dir. Routes and their limits: `references/google-drive.md`. In short: the MCP
  download URL only works when the MCP server runs on this machine; otherwise use `rclone backend copyid`.

Working files go in a temp dir (`mktemp -d`), never next to the original.

## 2. Unlock it if needed

```bash
uv run --with pypdf --with cryptography ${CLAUDE_PLUGIN_ROOT}/scripts/decrypt_pdf.py "<file.pdf>"
```

- `{"encrypted": false}`: carry on with the original.
- `{"needs_password": true}`: ask the user for the password. Say that Israeli institutions usually lock letters with
  the **last 4 digits of the ID number** (some use the full ID, or the date of birth); show `pdf_password_hint` from
  config if set. Re-run with `--password`. Exit code 2 = wrong password: ask again, don't guess in a loop.
- The decrypted copy stays in the temp dir. Never upload or save it anywhere else.

## 3. Extract the text, and look at the page

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/extract_text.py "<file.pdf>" --images "$TMP/pages"
```

It strips the bidi control characters, repairs lines stored in visual order, and renders each page to PNG. **Read
every page image.** Use the text for exact strings (numbers, names, URLs) and the image for structure: letterhead,
which value belongs to which label, table columns (in RTL tables the rightmost column is first), stamps,
handwriting. Act on every warning. No text layer = a scan: translate from the images and say so in a
`translator-note`. Details: `references/rtl-extraction.md`.

## 4. Translate

Default engine: **Claude, in-session** (`engine: "claude"`). Why this is the default: `references/engines.md`.

- Read `references/glossary.md` and use its renderings (הוראת קבע = standing order / direct debit, עמית = member,
  אסמכתא = proof of payment, ...).
- Natural English in the configured variant (`english_variant`, default en-GB): it should read like a letter an
  English-speaking institution would send, not word-for-word Hebrew. Don't add, soften or summarise. Keep threats,
  deadlines and conditions exactly as strong as the original.
- **Copy every number exactly**: amounts with their decimals, dates in the letter's own format, ID, account, branch,
  policy and phone numbers (with `*` codes). After writing, check each number in your JSON against the extracted text.
- Keep the structure: write the letter as blocks in `references/translation-schema.md` (sender, meta, address,
  salutation, subject, paragraphs, fields, tables, lists, closing, letter-footer), top to bottom as in the original.
- Ambiguity you can't resolve from context goes in a short `translator-note`, not a guess.

With `engine: "deepl"`: send the paragraphs and table cells through `scripts/deepl_translate.py` (key from the env var
in `deepl.api_key_env`), then put the results into the same block structure and fix glossary terms. Set `engine` in
the JSON to "DeepL API (EN-GB)" and `footer_credit` to "Translated by DeepL; laid out by Claude." If the key is
missing or the call fails, say so and fall back to Claude.

Fill `source.filename` (the original filename), `source.location` (the folder path, or "Google Drive, folder X"),
`engine` (engine and model, e.g. "Claude (claude-opus-5-5), translating in-session") and `translated_on` (today,
YYYY-MM-DD). Write the JSON to the temp dir.

## 5. Render and check

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/render_pdf.py "$TMP/translation.json" "$TMP/out/<stem>-en.pdf"
pdftoppm -r 80 -png "$TMP/out/<stem>-en.pdf" "$TMP/out/check"
```

Read every `check-*.png` before saving. Check: the notice box is on top with the right filename, location, date and
engine; tables have the right columns; nothing is cut off; "Translated by Claude." is in the footer of every page.
Fix the JSON and re-render if not.

## 6. Save next to the original

- **Local:** copy to the original's folder as `<stem>-en.pdf`. If that file exists, ask before overwriting.
- **Drive:** upload to the original's parent folder with the name `<stem>-en.pdf` (`create_drive_file`, routes in
  `references/google-drive.md`). If staging, say in one line that the file is leaving the machine. Delete the staged
  object afterwards. Then download the uploaded file and compare SHA-256 with the local PDF.

## 7. Report

The output path or Drive link, the engine used, and anything the reader must act on, in two or three lines (for
example: "it says the 10 Nov standing order bounced because the account is closed; they want 1,500.00 NIS by cheque
or transfer"). Don't paste the whole translation back.

## Don'ts

- Don't save the decrypted PDF, the extracted Hebrew text or the JSON next to the original or in any repo.
- Don't use a real letter as a test fixture; `tests/fixtures/` holds a synthetic one.
- Don't drop the notice or claim the translation is official or certified.
