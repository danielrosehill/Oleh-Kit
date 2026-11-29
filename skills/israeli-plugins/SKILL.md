---
name: israeli-plugins
description: Guide to the public Claude Code plugins for life in Israel and what each does for an oleh, starting with Green Invoice (invoicing for osek patur and osek murshe freelancers), then rights and offices, writing in Hebrew, everyday services (Israel Post, health fund, cancelling subscriptions), shopping, and data. Says which one fits a task and how to install it. Use on "is there a plugin for X in Israel", "Green Invoice", "invoicing as a freelancer in Israel", "which Israeli plugins are there", "what else works with Oleh-Kit".
---

# Israeli plugins

The list is `references/israeli-plugins.json` (plugin root): name, marketplace, repo, category, one line on what it
does for an oleh, and any prerequisite. Every repo in it was checked public on `checked_on`. Only list what's in the
file.

## Answer a "which plugin" question

1. Match the task to a plugin's `for_olim` line. Give the one that fits, with its prerequisite if it has one.
2. Show how to install it (below). Offer to run it for them through `install-israeli-skills`.
3. Nothing fits: say so, and point to the Israeli AI index (`handy-tools`, id `israeli-ai-agent-skills`) for skills
   by other authors.

## Give the tour

On "what's there", show the list grouped by `category`, **Green Invoice first**:

1. **work-and-money**: `greeninvoice-ops`. For freelancers registered as osek patur (exempt dealer) or osek murshe
   (licensed dealer): invoices and receipts, expenses from the inbox, monthly summaries. Needs the Green Invoice MCP
   server (`npx -y greeninvoice-mcp`, repo `danielrosehill/GreenInvoice-MCP`) and an API key from the Green Invoice
   account. Start in its sandbox.
2. **rights-and-offices**, 3. **hebrew-writing**, 4. **everyday-services**, 5. **shopping**, 6. **data-and-research**.

One line each, from `for_olim`.

## Install

```bash
claude plugin marketplace add <marketplaces[marketplace]>     # once per marketplace
claude plugin install <name>@<marketplace>
```

`marketplace: null` means not in a marketplace yet: follow `install_note`. Restart Claude Code afterwards.

## Keeping the list right

Add a plugin only after `gh repo view <repo> --json visibility` says PUBLIC, and its `name` matches the marketplace
manifest. Bump `checked_on`. Never list a private plugin, even by name.
