---
name: find-my-rights
description: Answer "what am I entitled to?" for an English-speaking oleh using Kol Zchut, Israel's rights wiki, which has had no English edition since February 2023. Searches in Hebrew, reads the article, and explains it in English with the Hebrew source linked. Routes to the full Kol Zchut skills in israel-research or israel-agent-skills when installed. Use on "what are my rights", "am I entitled to", "as a new immigrant can I get", "kol zchut", arnona discount, olim tax credit points, sal klita, Bituach Leumi benefits, severance, notice period, maternity leave.
---

# Find my rights (Kol Zchut for English speakers)

Kol Zchut (כל זכות, https://www.kolzchut.org.il) is the first stop for Israeli rights and entitlements. Its English
edition was removed on 2 February 2023 (`/en/` now shows a notice saying so), so **search in Hebrew, answer in English**.
Hebrew, Arabic and Russian editions remain (checked 2026-11-29).

## Prefer the full skills if they're installed

These do the job in depth (Hebrew search terms by domain, the MediaWiki API, citing, when to escalate). Check the
available skills list and use the first one present:

1. `israel-research:kol-zchut-rights`: repo `danielrosehill/Israel-Research-Skills`, `skills/kol-zchut-rights/`
   (domain term tables in its `references/hebrew-search-terms.md`, API patterns in `references/api.md`).
2. `israel-agent-skills:kol-zchut-lookup`: repo `danielrosehill/Claude-Israel-Agent-Skills-Plugin`.

Neither installed: run the short version below, and offer `install-israeli-skills` afterwards.

## Short version

1. **Turn the question into Hebrew terms.** Prefer a narrow term that is likely an article title: `הנחה בארנונה לעולים`
   (arnona discount for olim), `נקודות זיכוי לעולים` (olim tax credit points), `סל קליטה` (absorption basket),
   `פיצויי פיטורים` (severance), `הודעה מוקדמת לפיטורים` (notice of dismissal), `דמי לידה` (maternity pay),
   `דמי אבטלה` (unemployment benefit). `references/glossary.md` has more.
2. **Find the article**, stopping at the first that works:
   - web search `site:kolzchut.org.il <Hebrew terms>`;
   - the search API: `https://www.kolzchut.org.il/w/he/api.php?action=query&list=search&srsearch=<terms>&srlimit=8&format=json`
     (article URL = `https://www.kolzchut.org.il/he/<title, spaces as underscores>`);
   - the olim topic page: search `site:kolzchut.org.il עולים ותושבים חוזרים`.
3. **Read the article itself** before answering, not just the snippet. If fetching is blocked, say you are working
   from snippets and give the link.
4. **Answer in English:** the direct answer first (entitled or not, how much, for how long), then the conditions that
   decide it, then how to claim and which office handles it. Keep Hebrew names of forms and offices in brackets so
   the user can say them on the phone. Link the Hebrew article(s) and say "Kol Zchut (Hebrew), checked <date>".
5. Amounts and rates change every January: give the figure with the article's own "updated" date, and say to confirm
   with the authority before acting on it.

Not for case law or a specific ruling: say so and point to a lawyer, or AACI's counselling service for olim
(`olim-starter-resources`).
