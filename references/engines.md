# Translation engines: which one, and why

Decision (2026-11-29): **the default engine is Claude itself, translating in-session.** It costs nothing beyond
the session, needs no API key, follows `glossary.md`, keeps numbers verbatim on instruction, and returns the
letter already structured for the renderer. DeepL is supported as an option when the user configures a key.
Google Cloud Translation is not wired in: on the sample it was the most literal of the three, and it needs a
paid Google Cloud key.

## Language support (checked 2026-11-29)

| Engine | Hebrew → English | Source | Key needed |
|---|---|---|---|
| Claude (in-session) | yes | n/a | none (the session itself) |
| DeepL | **yes, since 24 June 2025** (Translator and API; Hebrew is DeepL's second RTL language after Arabic) | DeepL press release, 2025-06-24: https://www.deepl.com/en/press-release/deepl-accelerates-global-business-connectivity-and-document-translation-with-new-languages ; DeepL blog: https://www.deepl.com/en/blog/vietnamese-thai-hebrew-launch | DeepL API key (Free tier: 500,000 characters a month) |
| Google Cloud Translation | yes (`he`, legacy `iw`) | https://cloud.google.com/translate/docs/languages | Google Cloud API key, billed per character |

## Sample comparison (2026-11-29, one tiny sample)

Two generic sentences from a real Israeli pension-fund letter (no personal data):

> אי תשלום הפרמיה עשוי לפגוע בזכויותיך הפנסיוניות, שכן תכנית הפנסיה מבוססת על הפקדות רצופות בפועל לתכנית.
> ניתן להסדיר את החוב על ידי שליחת המחאה בדואר ו/או בהעברה בנקאית בצירוף אסמכתא מתאימה.

| Engine (route used) | Output |
|---|---|
| Google Translate (translate.google.com in a browser; the free `translate_a` endpoint returned HTTP 429) | Failure to pay the premium may harm your pension rights, since the pension plan is based on actual continuous deposits to the plan. The debt can be settled by sending a check by mail and/or by bank transfer along with a suitable reference. |
| DeepL (deepl.com/translator in a browser, EN-GB; the unauthenticated JSON-RPC route is refused with an "older version" notice) | Failure to pay the premium may affect your pension entitlements, as the pension scheme is based on actual, continuous contributions to the scheme. The debt can be settled by sending a cheque by post and/or by bank transfer, accompanied by the relevant supporting documentation. |
| Claude (in-session, with the glossary) | Not paying the premium may harm your pension rights, because the pension plan is based on contributions actually being paid into it without interruption. You can settle the arrears by sending a cheque by post and/or by bank transfer, together with the relevant proof of payment. |

Reading: all three are usable. Google is the most literal ("deposits", "a suitable reference" for אסמכתא, which
is misleading: the letter means the transfer confirmation). DeepL is fluent and idiomatic ("contributions",
"supporting documentation"). Claude matched DeepL on fluency and got אסמכתא right as proof of payment, because the
glossary says so. It also keeps the letter's structure (addressee block, tables, contact list) in the same pass, which
neither MT engine does from extracted text. One sample is not a benchmark; it was enough to choose a default.

## Using DeepL

Set `"engine": "deepl"` in `~/.config/oleh-kit/config.json` and put the key in the environment variable named by
`deepl.api_key_env` (default `DEEPL_API_KEY`). Free keys end in `:fx` and use `api-free.deepl.com`; the script picks
the host from the key. `scripts/deepl_translate.py` sends paragraphs, not the whole page, so the agent can put the
results back into the letter's structure. Numbers, IDs, dates and amounts are wrapped in `<keep>` tags and passed with
`tag_handling=xml` + `ignore_tags=keep`, so DeepL cannot reformat them. The glossary is applied by the agent
afterwards; DeepL glossaries are not used.

The rendered notice names the engine actually used (e.g. "DeepL API (EN-GB)"), and the footer reads
"Translated by DeepL; laid out by Claude." in that case.
