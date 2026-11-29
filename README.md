![Oleh-Kit banner](banner.png)

**The starter kit for olim versus Hebrew bureaucracy.** A Claude Code plugin for new immigrants to Israel who keep
getting official letters they can't quite read: the pension fund, the Tax Authority, the bank, Bituach Leumi, the
municipality. Drop in the PDF, get back a clear English version saved right next to it.

Nothing here replaces the Hebrew original, a lawyer or an accountant. It just means you know what the letter says
before you call anyone.

## Skills

| Skill | What it does |
|---|---|
| `translate-official-pdf` | Hebrew PDF in, English PDF out, saved beside the original as `letter-en.pdf` (same local folder or same Google Drive folder). Unlocks password-protected letters (Israeli institutions love the last 4 digits of your ID), fixes right-to-left extraction order, keeps every amount, date and ID number exactly as printed, keeps the letter's layout (addressee, subject, tables), and stamps a clear **UNOFFICIAL MACHINE TRANSLATION** notice on top |
| `find-my-rights` | "Am I entitled to...?" answered from Kol Zchut, Israel's rights wiki. Its English edition was taken down in 2023, so this searches in Hebrew and explains in English, with the Hebrew source linked. Hands over to the full Kol Zchut skills when you have them |
| `olim-starter-resources` | A starter pack of places that actually help olim (Ministry of Aliyah and Integration, Nefesh B'Nefesh, AACI counselling, Kol Zchut, Bituach Leumi and Tax Authority English pages, the ERAN olim line), each marked verified with a date. Easy to add your own: `references/resources.json` |
| `israeli-plugins` | Which plugin for which job in Israel, starting with Green Invoice for freelancers (osek patur / osek murshe), and how to install it. Public plugins only |
| `install-israeli-skills` | Daniel's picks (olim-friendly skills he has used, dated) plus a live scan of the [Israeli AI index](https://danielrosehill.github.io/Israeli-AI/) for anything newer; installs what you choose, on your yes |
| `handy-tools` | The right AI or Hebrew tool for the job from a short, dated bookmark list: nikud, abbreviations (ראשי תיבות), translation, speech recognition, Hebrew LLMs, Israeli open-data APIs |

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

## Works well with

Public plugins that pick up where Oleh-Kit stops, from the same author. Ask `israeli-plugins` which one fits, or let
`install-israeli-skills` install them. The list with install commands: `references/israeli-plugins.json`
(all checked public on 2026-11-29).

| Area | Plugin | For |
|---|---|---|
| Work and money | [`greeninvoice-ops`](https://github.com/danielrosehill/Claude-Green-Invoice-Ops-Plugin) | Freelancing as an osek patur or osek murshe? Issue invoices and receipts, log expenses from your inbox and get monthly summaries in Green Invoice (Morning), a widely used Israeli invoicing app, with Israeli VAT and date conventions built in |
| Rights and offices | [`israel-research`](https://github.com/danielrosehill/Israel-Research-Skills) | Rights on Kol Zchut, which office handles what (Misrad HaPnim, Bituach Leumi, Tax Authority, municipality), star numbers that fail from abroad, Shabbat-relative opening hours, salary conversion, personal-import VAT |
| Rights and offices | [`israel-agent-skills`](https://github.com/danielrosehill/Claude-Israel-Agent-Skills-Plugin) | Kol Zchut lookups, Home Front Command guidelines and nearby shelters, medicine availability and the drug registry, municipal hazard reports, flight board, and a finder for third-party Israeli skills |
| Rights and offices | [`israel-foi`](https://github.com/danielrosehill/Israel-FOI-Plugin) | Freedom of Information requests (חופש המידע): picks the right authority, drafts the request in Hebrew, files it and tracks the legal deadline |
| Hebrew writing | [`rtl-skills`](https://github.com/danielrosehill/RTL-Skills) | Writing back in Hebrew: email, formal letters, Google Docs and Sheets, Word and Excel files that really render right to left, with render checks |
| Hebrew writing | [`eml-toolkit`](https://github.com/danielrosehill/Claude-Eml-Toolkit) | Turn a Hebrew email thread into one readable PDF (right to left done properly), ready to translate with translate-official-pdf or to keep as evidence |
| Hebrew writing | [`docx-redline`](https://github.com/danielrosehill/Docx-Redline-Plugin) | Hebrew Word documents (leases, contracts) without Word: read them, add comments and tracked changes, render to PDF, keeping Hebrew right to left |
| Hebrew writing | [`hebrish`](https://github.com/Hebrish-ASR/Hebrish-Agent-Skills) | Set up Hebrish, on-device English dictation that writes the Hebrew words olim actually say (makolet, arnona, teudat zehut) correctly, on Linux or Android |
| Hebrew writing | [`jewish-texts-reference`](https://github.com/danielrosehill/Jewish-Texts-Reference-Plugin) | Add or strip nikud (vowel points) on any Hebrew text through Dicta's Nakdan, plus Sefaria lookups for Jewish texts |
| Hebrew writing | [`jewish-utilities`](https://github.com/danielrosehill/Claude-Jewish-Utilities-Plugin) | Hebrew-calendar dates on letters and forms converted to Gregorian (and back), holidays in Israel, Shabbat times |
| Everyday services | [`israel-post`](https://github.com/danielrosehill/Israel-Post-Plugin) | Send registered letters online (Israel Post prints and posts your PDF), book branch appointments, track parcels and see where to collect them |
| Everyday services | [`maccabi-online-skills`](https://github.com/danielrosehill/Maccabi-Online-Skills) | Maccabi health fund members: appointments, doctor messages, results, commitments (Form 17) and refunds through the Hebrew member portal, in your own signed-in Chrome |
| Everyday services | [`netek-disconnect`](https://github.com/danielrosehill/netek-disconnect-plugin) | Cancel Israeli subscriptions (mobile, internet, TV, credit cards) through netek.co.il, with the exact request shown before anything is sent |
| Everyday services | [`israel-opening-hours`](https://github.com/danielrosehill/Claude-Israel-Opening-Hours-Plugin) | "Reopens an hour after Shabbat" turned into a clock time, with stated hours from Google and easy.co.il |
| Everyday services | [`israel-phonebook-manager`](https://github.com/danielrosehill/Israel-Phonebook-Manager) | Save offices, clinics and call centres to Google Contacts with counter hours, call-centre hours, documents to bring and star numbers that won't connect from a foreign SIM |
| Shopping | [`israel-shopping`](https://github.com/danielrosehill/Claude-Israel-Shopping-Plugin) | Find where to buy something in Israel: Zap price tables, trusted local vendors, branch stock, and Amazon or AliExpress landed cost to compare |
| Shopping | [`aliexpress-israel-skills`](https://github.com/danielrosehill/Aliexpress-Israel-Skills) | AliExpress for an Israel-based buyer: real SKU prices, fast delivery to Israel, landed cost and the personal-import VAT threshold |
| Shopping | [`ikea-israel`](https://github.com/danielrosehill/Claude-IKEA-Israel-Plugin) | Furnishing the flat: real stock counts, aisle and bin, restock dates and ILS prices across IKEA Israel's branches |
| Data and research | [`israel-open-data`](https://github.com/danielrosehill/Israel-Open-Data-Plugin) | Search data.gov.il in English and pull Central Bureau of Statistics series such as the CPI (rent linkage, salary comparisons) |
| Data and research | [`israel-gis`](https://github.com/danielrosehill/Israel-GIS-Plugin) | Before renting or buying: query Jerusalem's open municipal map layers by address, and find the GIS for any other Israeli city |
| Data and research | [`israel-osint`](https://github.com/danielrosehill/Israel-OSINT) | Check out an Israeli company (a landlord's management firm, an employer, a contractor) from public records: registry, court cases, media, filings |
| Data and research | [`hebrew-ai-tools`](https://github.com/danielrosehill/Hebrew-AI-Tools) | For builders: evaluate LLMs on Hebrew, find Hebrew datasets, and a router to Hebrew AI models and benchmarks |

More Israel-specific skills, MCP servers and tools by many authors: the
[Israeli AI index](https://danielrosehill.github.io/Israeli-AI/).

## Handy bookmarks

`references/bookmarks.json` is a short, dated list of AI and Hebrew-language tools worth bookmarking, each checked on
its official page: the Israeli AI index, nikud (vowel point) tools and models (Dicta Nakdan, Dicta's menaked model,
Nakdimon, Phonikud), Hebrew abbreviation lookups, DeepL, speech recognition (Hebrish for English with Hebrew words in
it, ivrit.ai for Hebrew audio), and developer resources (Dicta's Hebrew LLMs, the Hebrew LLM leaderboard,
data.gov.il, the CBS API). Ask `handy-tools` for the right one.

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
- **`kol-zchut-lookup`**: a deeper Kol Zchut skill (the basics are in `find-my-rights` since v1.1).

## Tests

`bash tests/smoke.sh` runs the scripts end to end on a synthetic letter (`tests/fixtures/`, all names and numbers
invented): unlock (password `0018`), extract, render, check the numbers survive. Real letters never go in this repo.

## License

MIT. Unofficial; not affiliated with any Israeli government body or institution.
