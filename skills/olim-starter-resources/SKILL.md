---
name: olim-starter-resources
description: A starter pack of checked resources for new immigrants to Israel (Ministry of Aliyah and Integration, Nefesh B'Nefesh, AACI counselling on rights and bureaucracy, Kol Zchut, Bituach Leumi and Tax Authority English pages, the ERAN olim support line), each marked verified with a date or unverified. Shows them, filters by need, and adds new ones. Use on "where do I get help as an oleh", "who helps new immigrants", "olim resources", "add a resource".
---

# Olim starter resources

The list is `references/resources.json` (plugin root). It is the only source: don't add entries from memory in the
answer.

## Show

1. Read the JSON. Filter by what the user needs (`category`: government, aliyah-organisation,
   rights-and-bureaucracy-help, rights, emotional-support) or show all, grouped by category.
2. One short block each: name, what it does, contact, languages, and the status, e.g. "verified 2026-11-29".
   Mark anything verified more than 6 months ago as "may be out of date" and offer to re-check it.
3. Include each entry's `note` when it changes what the user should do (e.g. Kol Zchut has no English edition).
4. Emotional support (ERAN) appears once, in its place in the list, without extra emphasis, unless the user asks
   for it or describes distress.

## Re-check one

Open its `source_url` (and `url`). If the facts still match, set `verified_on` to today. If they changed, fix the
fields and say what changed. If the page can't be reached after two or three routes (fetch, search snippet, a
browser), set `status` to `unverified` and say why in `note`.

## Add one

1. Ask for (or find) the official page. Read it.
2. Append an object to `resources`:
   ```json
   {"id": "kebab-case", "name": "...", "category": "one of the categories above, or a new one",
    "url": "https://...", "what": "one line: what it does for olim", "contact": "phone / email / hours, or null",
    "languages": ["English"], "status": "verified", "verified_on": "YYYY-MM-DD",
    "source_url": "the official page you checked", "note": null}
   ```
   Not confirmed on an official page: `"status": "unverified"`, `"verified_on": null`, reason in `note`.
3. Bump `updated`, validate (`python3 -m json.tool references/resources.json`), and commit if working in the repo.

Personal contacts (your own lawyer, accountant, counsellor) don't belong here: this file is public.
