---
name: install-israeli-skills
description: Set an oleh up with the Israel-specific agent skills that matter most after aliyah: add the marketplace, pick from a short olim-first menu, confirm, install. Points to the Israeli AI index (website and GitHub) for everything else, including third-party skills. Use on "install Israeli skills", "what other Israel plugins are there", "set me up for life in Israel", "skills for olim".
---

# Install Israeli skills

Oleh-Kit is the front door; these do the specialised work. Install nothing without an explicit yes.

## Where the skills are

| Source | What | How |
|---|---|---|
| Marketplace `danielrosehill/Claude-Code-Plugins` | Claude Code plugins, including the Israel ones below | `claude plugin marketplace add danielrosehill/Claude-Code-Plugins` |
| Marketplace `danielrosehill/Israel-Research-Skills` | `israel-research`: instruction-only research skills (Kol Zchut, which office handles what, phone numbers, opening hours, travel warnings, medicines). Also works in ChatGPT | `claude plugin marketplace add danielrosehill/Israel-Research-Skills` |
| Israeli AI index: https://danielrosehill.github.io/Israeli-AI/ (repo `danielrosehill/Israeli-AI`) | Curated map of Israel-specific agent skills, MCP servers and tools by many authors | Browse; for third-party skills use `israel-agent-skills:discover-israel-skills` |

## Olim-first menu

Check what's installed (`claude plugin list`), then show this menu with installed / not installed per line:

| # | Plugin (`name@marketplace`) | Why an oleh wants it |
|---|---|---|
| 1 | `israel-research@israel-research` | Rights on Kol Zchut, which office handles what, phone-number quirks (star numbers that fail from abroad), Shabbat-relative hours |
| 2 | `israel-agent-skills@danielrosehill` | Kol Zchut lookups, Home Front Command guidelines and shelters, medicines, municipal reporting; its `install-israel-plugins` lists every Israel plugin in the marketplace |
| 3 | `rtl-skills@danielrosehill` | Write Hebrew email, formal letters and documents that actually render right to left |
| 4 | `israel-post@danielrosehill` | Registered letters online, branch appointments, parcel tracking |
| 5 | `maccabi-online-skills@danielrosehill` | Maccabi health fund portal (Maccabi members only) |
| 6 | `israel-opening-hours@danielrosehill` | "Opens an hour after Shabbat" turned into a clock time |
| 7 | `netek-disconnect@danielrosehill` | Cancel Israeli subscriptions (mobile, internet, TV) |
| 8 | `eml-toolkit@danielrosehill` | Turn Hebrew email threads into readable PDFs, e.g. to translate them |

Before offering one, check its `name` against the marketplace's `.claude-plugin/marketplace.json` (names change; the
marketplace is authoritative).

## Procedure

1. Show the menu; ask which (`all`, `none`, numbers).
2. Repeat the choice back; wait for yes.
3. Add any missing marketplace (commands above), then `claude plugin install <name>@<marketplace>` per plugin.
4. `claude plugin list` again and report per plugin. Say to restart Claude Code to load the new skills.
5. Mention the index website for anything not on the menu.

Don't uninstall, update or change settings.
