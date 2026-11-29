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
| `install-israeli-skills` | Sets you up with the Israel-specific skills that matter most after aliyah, from the marketplace and the [Israeli AI index](https://danielrosehill.github.io/Israeli-AI/) |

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

Other public plugins that pick up where Oleh-Kit stops. `install-israeli-skills` installs them for you.

| Plugin | For |
|---|---|
| [`israel-research`](https://github.com/danielrosehill/Israel-Research-Skills) | Kol Zchut in depth, which office handles what, Israeli phone-number quirks, Shabbat-relative opening hours, travel warnings (own marketplace; also works in ChatGPT) |
| [`israel-agent-skills`](https://github.com/danielrosehill/Claude-Israel-Agent-Skills-Plugin) | Kol Zchut lookups, Home Front Command guidelines and shelters, medicines, municipal reporting, and a finder for third-party Israeli skills |
| [`rtl-skills`](https://github.com/danielrosehill/RTL-Skills) | Writing back: Hebrew email, formal letters and documents that render right to left |
| [`eml-toolkit`](https://github.com/danielrosehill/Claude-Eml-Toolkit) | Hebrew email threads to PDF, ready to translate |
| [`docx-redline`](https://github.com/danielrosehill/Docx-Redline-Plugin) | Hebrew Word documents: read, comment, redline |
| [`israel-post`](https://github.com/danielrosehill/Israel-Post-Plugin) | Registered letters online, branch appointments, parcel tracking |
| [`maccabi-online-skills`](https://github.com/danielrosehill/Maccabi-Online-Skills) | The Maccabi health fund portal |
| [`israel-opening-hours`](https://github.com/danielrosehill/Claude-Israel-Opening-Hours-Plugin) | "Reopens an hour after Shabbat" as a clock time |
| [Israel Phonebook Manager](https://github.com/danielrosehill/Israel-Phonebook-Manager) | Saving offices and call centres with counter hours, star numbers and documents to bring |
| [`netek-disconnect`](https://github.com/danielrosehill/netek-disconnect-plugin) | Cancelling Israeli subscriptions |
| [`israel-foi`](https://github.com/danielrosehill/Israel-FOI-Plugin) | Freedom of Information requests in Hebrew |
| [`jewish-utilities`](https://github.com/danielrosehill/Claude-Jewish-Utilities-Plugin) | Hebrew-calendar dates on letters converted to Gregorian |

More Israel-specific skills, MCP servers and tools by many authors: the
[Israeli AI index](https://danielrosehill.github.io/Israeli-AI/).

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
