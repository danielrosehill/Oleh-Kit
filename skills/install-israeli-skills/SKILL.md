---
name: install-israeli-skills
description: Set an oleh up with Israel-specific agent skills - Daniel's picks (olim-friendly skills he has personally used, dated), plus a live scan of the Israeli AI index for anything newer - then install the chosen ones on an explicit yes. Use on "install Israeli skills", "set me up for life in Israel", "skills for olim", "what's new in the Israeli skills index", "what other Israel plugins are there".
---

# Install Israeli skills

Oleh-Kit is the front door; these do the specialised work. Install nothing without an explicit yes.

## 1. Daniel's picks

Read `references/olim-picks.json`. Present it as **"Daniel's picks: skills he has personally used and found helpful,
as of <picked_on>"**, and say plainly that the list was current on that date and the index keeps changing (step 2
covers that). One line per pick: skill, plugin, and its `helps` line. Group by plugin so the user sees how few
installs cover them.

## 2. What's new in the live index

Fetch the current index at run time, best route first:

1. `https://danielrosehill.github.io/Israeli-AI/agent-skills/` (the website), or
2. `https://raw.githubusercontent.com/danielrosehill/Israeli-AI/main/agent-skills.md` (the source; tables of
   `| [Name](repo URL) | Description | Stars |`).

From the tables, list entries **not** covered by the picks or by `references/israeli-plugins.json` (match on repo
URL). For each: name, repo, the index's description, and the author (owner in the URL). Keep it to what could help
an oleh; say how many others you skipped and why (developer tooling, business-only). Note that third-party skills are
by other authors: Oleh-Kit hasn't checked them, and the user should look at the repo before installing. If the
fetch fails on both routes, say so and carry on with the picks.

## 3. Choose and install

1. Check what's installed: `claude plugin list`.
2. Ask which to install (`all picks`, numbers, names, `none`). Repeat the choice back and wait for yes.
3. Install:
   - Plugins in a marketplace: the commands in `references/israeli-plugins.json` (`claude plugin marketplace add
     <repo>` once, then `claude plugin install <name>@<marketplace>`).
   - Third-party skills from the index: if the repo has `.claude-plugin/marketplace.json`, add it as a marketplace and
     install from it. Otherwise hand over to `israel-agent-skills:discover-israel-skills` if installed, or clone the
     skill folder into `~/.claude/skills/<name>/` (sparse checkout for one folder of a monorepo) and say exactly where.
4. `claude plugin list` again; report per item. Tell the user to restart Claude Code to load the new skills.

Don't uninstall, update or change settings. For "which plugin does X" questions use `israeli-plugins` instead.
