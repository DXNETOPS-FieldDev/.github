# CLAUDE.md — DXNETOPS-FieldDev org overview pages

This folder manages two GitHub org overview pages:

- `profile/README.md` — the **public** page (repo: `DXNETOPS-FieldDev/.github`, this repo)
- `.github-private/profile/README.md` — the **member-only** page (repo: `DXNETOPS-FieldDev/.github-private`, a separate nested clone that the outer repo ignores via `.git/info/exclude`)

Edit procedure and gotchas: `.claude/skills/org-profile-readme/SKILL.md`.

## Product naming convention

In any text we write — page copy, descriptions, docs, messages — use these product names:

| Write this | As this |
|---|---|
| Spectrum | DX NetOps Spectrum |
| Performance Center | DX NetOps Portal |
| NCM | DX NetOps NCM |

- Don't double-prefix: text that already says `DX NetOps Spectrum` (or `DX NetOps NCM`) stays as is.
- This governs display names in prose. Don't rewrite code identifiers, URLs, repo names, API paths, or OData entity names that contain the old product name.

This convention is also published on the team Confluence page (draft: `.github-private/confluence/overview.md`) and kept in the netops-dashboard-studio and netops-dashboard-factory repos. If you change it here, change it there.
