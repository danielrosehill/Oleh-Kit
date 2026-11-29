# Translation JSON (input to `scripts/render_pdf.py`)

The agent writes the translated letter as JSON; the renderer turns it into HTML and prints it to PDF. Blocks follow
the original letter top to bottom, so the English keeps its structure. Example: `tests/fixtures/synthetic-letter.json`.

```json
{
  "source": {"filename": "letter.pdf", "location": "local folder ~/Documents/letters"},
  "engine": "Claude (claude-opus-5-5), translating in-session",
  "translated_on": "2026-11-29",
  "title": "Optional: the subject, in English",
  "footer_credit": "Optional: defaults to 'Translated by Claude.'",
  "blocks": [ ... ]
}
```

`source.location` is how the user would find the original: the local folder, or "Google Drive, folder X" (shared
drive name included where there is one). `engine` names the engine and model actually used; it is printed in the
notice.

## Block types

| type | fields | for |
|---|---|---|
| `sender` | `lines` (list) or `text` | Letterhead / institution |
| `meta` | `rows`: `[[label, value], ...]` | Date, reference no., file no. |
| `address` | `label` (optional), `lines` | Addressee block (לכבוד) |
| `salutation` | `text` | "Dear Sir or Madam," |
| `subject` | `lines` or `text` | הנדון, centred and bold |
| `heading` | `text` | Section headings inside the letter |
| `paragraph` | `text` | Body text |
| `fields` | `rows`: `[[label, value], ...]` | Label/value lines laid out side by side (form-style) |
| `table` | `caption` (optional), `header`, `rows` | Tables, columns in **reading order** (rightmost Hebrew column first) |
| `list` | `intro` (optional), `items` | Contact channels, required documents |
| `closing` | `lines` | "Yours sincerely," + signatory |
| `letter-footer` | `lines` or `text` | The institution's printed footer |
| `translator-note` | `text` | Anything the reader must know: illegible part, handwriting, a term with no exact English equivalent, a stamp. Use sparingly |

## Rules

- Copy every number exactly as printed: amounts (with decimals), dates (keep the letter's format, `10/11/2026` stays
  `10/11/2026`), ID numbers, account and branch numbers, policy numbers, phone numbers including `*` short codes.
- Names of people: keep the order the letter uses (Israeli forms often put the surname first) and transliterate.
- Institutions: English name if one is in established use (glossary), else transliterate.
- URLs and emails are copied as they are; the renderer links them.
