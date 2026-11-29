# Oleh-Kit

**The starter kit for olim versus Hebrew bureaucracy.** A Claude Code plugin for new immigrants to Israel who keep
getting official letters they can't quite read: the pension fund, the Tax Authority, the bank, Bituach Leumi, the
municipality. Drop in the PDF, get back a clear English version saved right next to it.

Nothing here replaces the Hebrew original, a lawyer or an accountant. It just means you know what the letter says
before you call anyone.

## Skills

| Skill | What it does |
|---|---|
| `translate-official-pdf` | Hebrew PDF in, English PDF out, saved beside the original as `letter-en.pdf` (same local folder or same Google Drive folder). Unlocks password-protected letters (Israeli institutions love the last 4 digits of your ID), fixes right-to-left extraction order, keeps every amount, date and ID number exactly as printed, keeps the letter's layout (addressee, subject, tables), and stamps a clear **UNOFFICIAL MACHINE TRANSLATION** notice on top |

Ask in plain words: *"translate this letter"*, *"what does this Hebrew PDF say?"*, or paste a Drive link.

### What you get

A one- or two-page English PDF: the notice box (original filename, where it lives, the date and which engine
translated it, and that the Hebrew is authoritative), then the letter in the same order as the original, and a small
"Translated by Claude." line in the footer. The original is never modified.

### Which translation engine?

By default **Claude translates it itself, in the session**: no extra API key, no extra cost, and it follows a
glossary of Israeli bureaucratic terms (`references/glossary.md`) so a הוראת קבע is always a standing order and an
עמית is a member, not a colleague. On a small side-by-side with DeepL and Google Translate it was as fluent as DeepL and
less literal than Google (`references/engines.md`, with sources). DeepL (which added Hebrew in June 2025) is supported
if you have a key.

## Install

```bash
claude plugin marketplace add danielrosehill/Claude-Code-Plugins
claude plugin install oleh-kit@danielrosehill
```

Requirements on your machine: Python 3 and [`uv`](https://docs.astral.sh/uv/) (packages are pulled per run, nothing is
pip-installed), poppler-utils (`pdftotext`, `pdftoppm`), and Chromium or Google Chrome (the PDF is a headless-browser
print, so nothing is compiled). For Google Drive files: a Google Workspace MCP server, and optionally rclone.

## Settings

Everything personal stays out of the plugin, in `~/.config/oleh-kit/config.json`:

```bash
mkdir -p ~/.config/oleh-kit
cp config/config.example.json ~/.config/oleh-kit/config.json   # then edit
```

Engine (`claude` or `deepl`), English variant (en-GB by default: cheques, not checks), your Google account for Drive,
how to download from and upload to Drive, and a password hint. Every key is optional. Drive routes and their limits
are in `references/google-drive.md`.

## Privacy

Your letters stay where they are. The decrypted copy, the extracted Hebrew and the working files live in a temp dir.
With the default engine the text goes nowhere beyond your Claude session; with DeepL it goes to DeepL. For Drive, the
finished PDF may pass through a short-lived staging URL that you configure.

## Roadmap

Ideas for the next skills (not built yet):

- **`explain-this-letter`**: what does it want from me, by when, and what happens if I ignore it. The triage view.
- **`draft-hebrew-reply`**: write the reply in proper bureaucratic Hebrew from a few lines of English.
- **`bureaucracy-glossary`**: look up or explain a term (and grow `references/glossary.md` as you go).
- **`kol-zchut-lookup`**: check your rights on Kol Zchut (Hebrew-only since 2023) and explain them in English.

## Tests

`bash tests/smoke.sh` runs the scripts end to end on a synthetic letter (`tests/fixtures/`, all names and numbers
invented): unlock (password `0018`), extract, render, check the numbers survive. Real letters never go in this repo.

## License

MIT. Unofficial; not affiliated with any Israeli government body or institution.
