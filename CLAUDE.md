# CLAUDE.md — DXNETOPS-FieldDev org overview pages

This folder manages two GitHub org overview pages:

- `profile/README.md` — the **public** page (repo: `DXNETOPS-FieldDev/.github`, this repo)
- `.github-private/profile/README.md` — the **member-only** page (repo: `DXNETOPS-FieldDev/.github-private`, a separate nested clone that the outer repo ignores via `.git/info/exclude`)

To check everything and bring both pages and Confluence up to date, run `/sync-org-pages` (`.claude/skills/sync-org-pages/SKILL.md`, backed by `scripts/org-drift-report.py`).

Edit procedure, conventions and gotchas: `.claude/skills/org-profile-readme/SKILL.md` (public page) and `.github-private/CLAUDE.md` (member page and the Confluence sync).

## Product naming convention

In any text we write — page copy, descriptions, docs, messages — use these product names.

| When you see | Rename it to |
|---|---|
| Spectrum | DX NetOps Spectrum |
| Performance Center | DX NetOps Portal |
| NCM | DX NetOps NCM |

**How to apply it.** This is not a find-and-replace. When you see a term in the left column, read the words next to it first, then decide:

1. **The neighbors confirm it is the product.** Rename it to the name on the right.
2. **The neighbors change what it means.** Name the thing the whole phrase refers to. For example, "Spectrum NCM compliance" is about NCM, so it becomes "DX NetOps NCM compliance", not "DX NetOps Spectrum NCM compliance".
3. **It already carries the full name.** Leave it alone. "DX NetOps Spectrum" stays as is.
4. **It is not the product at all.** Leave it alone. This covers "frequency spectrum", code identifiers, URLs, repository names, API paths and OData entity names.
5. **You cannot tell.** Do not guess. Leave it as is and mention it, so the owner can decide.

| Text | Result |
|---|---|
| Spectrum alarms | DX NetOps Spectrum alarms |
| Spectrum NCM compliance | DX NetOps NCM compliance |
| Performance Center OData | DX NetOps Portal OData |
| DX NetOps Spectrum | no change |
| performance_center (identifier) | no change |

This convention is also published on the team Confluence page (draft: `.github-private/confluence/overview.md`) and kept in the netops-dashboard-studio and netops-dashboard-factory repos. If you change it here, change it there.
