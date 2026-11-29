# Oleh-Kit: working notes

Public Claude Code plugin `oleh-kit` (repo `danielrosehill/Oleh-Kit`), registered in the public marketplace
`danielrosehill/Claude-Code-Plugins` (category Regional). A toolkit for olim dealing with Hebrew bureaucracy.

Release tier: small (tags `v1.0`, `v1.1`, ...; one step per release, a breaking change goes to the next major;
never rewrite a tag). Keep `.claude-plugin/plugin.json` `version` and the marketplace entry in step.

## Rules

- **Generic and public.** No personal names, ID numbers, addresses, accounts or emails anywhere in the repo. User
  settings live in `~/.config/oleh-kit/config.json` (override `OLEH_KIT_CONFIG`; schema `config/config.example.json`).
- **Never a real letter as a fixture.** `tests/fixtures/` holds a synthetic letter (`synthetic-letter.he.html` is its
  source; the PDF is a headless-Chrome print of it; the locked copy uses password `0018`). Run `bash tests/smoke.sh`.
- **No compiling or building.** Scripts are standard-library Python, or `uv run --with <pkg>` (never pip). PDFs are
  rendered by headless Chromium `--print-to-pdf`; no Typst, LaTeX or other compilers.
- Every rendered translation carries the UNOFFICIAL MACHINE TRANSLATION notice (wording in `scripts/render_pdf.py`)
  and the footer line "Translated by Claude." (or `footer_credit` when DeepL translated).
- Engine choice and the sample comparison: `references/engines.md`. Update it if the default changes.
- Glossary terms: `references/glossary.md`, one table per domain.
- Pointer skills (`find-my-rights`, `install-israeli-skills`) route to other public plugins instead of duplicating
  them. Olim resources live in `references/resources.json`, each with `status` + `verified_on` + `source_url`.
- Data files the skills read: `israeli-plugins.json` (public plugins only: check `gh repo view --json visibility`
  before adding), `olim-picks.json` (Daniel's dated picks; `picked_on` must move when it changes),
  `bookmarks.json` (curated, about 15-25 entries, same verified/unverified rules as resources).

## Layout

```
.claude-plugin/plugin.json
skills/<name>/SKILL.md
scripts/            decrypt_pdf.py, extract_text.py, render_pdf.py, deepl_translate.py
templates/          letter.html (render template)
references/         glossary, engines, rtl-extraction, translation-schema, google-drive
config/             config.example.json
tests/              smoke.sh, fixtures/
```

First live run: 2026-11-29, a one-page pension-fund letter from Google Drive (Shared Drive), engine Claude in-session.
