# CLAUDE.md — DXNETOPS-FieldDev org overview pages

This folder manages two GitHub org overview pages:

- `profile/README.md` — the **public** page (repo: `DXNETOPS-FieldDev/.github`, this repo)
- `.github-private/profile/README.md` — the **member-only** page (repo: `DXNETOPS-FieldDev/.github-private`, a separate nested clone that the outer repo ignores via `.git/info/exclude`)

Edit procedure and gotchas: `.claude/skills/org-profile-readme/SKILL.md`.

## Product naming convention

In any text we write — page copy, descriptions, docs, messages — use these product names. `*` is a wildcard for whatever follows.

| Write this... | ...as this |
|---|---|
| `Spectrum *` | `DX NetOps Spectrum *` |
| `Performance Center *` | `DX NetOps Portal *` |
| `Spectrum NCM *` | `DX NetOps NCM *` |

Rules:
- **Most specific match wins.** `Spectrum NCM *` matches both rule 1 and rule 3; rule 3 applies, so it becomes `DX NetOps NCM *`, never `DX NetOps Spectrum NCM *`.
- Don't double-prefix: text that already says `DX NetOps Spectrum` stays as is.
- This governs **display names in prose**. Don't rewrite code identifiers, URLs, repo names, API paths, or OData entity names that happen to contain the old product name.
- "NetOps Portal" is the short form once `DX NetOps Portal` has been established in the same sentence or table.

This same convention is kept in the netops-dashboard-studio and netops-dashboard-factory repos. If you change it here, change it there.
