---
name: handy-tools
description: Recommend the right AI or Hebrew-language tool for a task, from a curated, dated bookmark list - adding nikud (vowel points) to Hebrew, decoding Hebrew abbreviations (ראשי תיבות / kitzurim), machine translation, speech recognition (dictating English with Hebrew words in it, transcribing Hebrew audio), Hebrew LLMs and TTS, Israeli open-data APIs, and the Israeli AI index. Use on "how do I add nikud", "what does this abbreviation stand for", "best Hebrew ASR", "voice typing with Hebrew words", "Hebrish", "Hebrew LLM", "Israeli open data API", "handy tools", "bookmarks".
---

# Handy tools

The list is `references/bookmarks.json` (plugin root): about 20 entries, each with what it's for, who it's for
(`everyone` or `developers`), `best_for`, licence, and `verified_on` or `unverified`. It is the only source; don't
recommend tools from memory in its place.

## Recommend

1. Work out the task and whether the user is a developer (code, pipeline, model) or not (a web page will do).
2. Use `recommendations` in the JSON for the common cases, then the matching `group`
   (index, nikud, kitzurim, translation, asr, developer). Give **one** pick first, with why, then at most two alternatives.
3. For each: name, link, one line, and "verified <date>" (or "unverified: <note>"). Include the licence for
   developer picks, and any `note` that changes what to do (an API that needs a key, a model that needs
   `trust_remote_code`).
4. When an Oleh-Kit skill or a companion plugin does the job, say so: a whole Hebrew letter goes to
   `translate-official-pdf`; nikud inside a Claude session goes to `jewish-texts-reference:add-nikkud`;
   data.gov.il queries to `israel-open-data` (see `israeli-plugins`).

## Speech recognition: which one

- **Dictating English with Hebrew words in it** (the oleh's daily mix: "the kupa wants a hitchaivut"): **Hebrish**.
  Free, on-device, no account. Android voice keyboard (F-Droid or APK), Ubuntu `.deb` tray app, Windows installer;
  links and versions in its `note`. The `hebrish` plugin (`israeli-plugins`) walks through installing it. Say it's
  made by this plugin's author.
- **Transcribing Hebrew-language audio** (a recorded call or meeting in Hebrew): **ivrit.ai**'s Whisper fine-tunes.
- **Building it into an app or server**: `hebrish-models` for code-switching, `ivrit-ai-asr` for Hebrew, with
  `ivrit-ai-datasets` for evaluation.

Do the small job directly when it's quicker than pointing (decode one abbreviation you're sure of, say), but still
name the tool for next time.

## Re-check or add

Same rules as `olim-starter-resources`: open the official page (`source_url`), update `verified_on`, or mark
`unverified` with the reason. A new entry needs `id`, `name`, `group`, `url`, `what`, `audience`, `best_for`,
`licence`, `status`, `verified_on`, `source_url`, `note`. Keep the list curated (about 15-25): replace rather than
pile up. Validate with `python3 -m json.tool`.
