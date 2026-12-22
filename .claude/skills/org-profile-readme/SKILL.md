---
name: org-profile-readme
description: Edit the DXNETOPS-FieldDev GitHub org overview page (github.com/DXNETOPS-FieldDev) — the README, logo/banner, and project list rendered above the repo grid. Use whenever someone wants to change what shows on the org's public overview page, add/remove a project from the list, swap the logo, or add images/badges to it.
---

# DXNETOPS-FieldDev org profile README

## The mechanism (easy to get wrong)

GitHub renders the org overview page from **one specific file**:

```
DXNETOPS-FieldDev/.github repo → profile/README.md   (repo must be PUBLIC)
```

This repo (the one this skill lives in) *is* that `.github` repo — you're already in the right place.

**Common wrong guess:** creating a repo literally named `DXNETOPS-FieldDev` (matching the org login) and putting a README at its root. That was the old GitHub mechanism and no longer works — GitHub now silently ignores it. Don't recreate that repo; it was tried and removed on 2026-09-09.

## Layout in this repo

```
profile/
  README.md              ← rendered content, top of https://github.com/DXNETOPS-FieldDev
  images/
    broadcom-logo.png     ← banner logo, referenced via relative path
```

Images embed with normal Markdown, relative to `profile/`:
```markdown
![alt text](images/broadcom-logo.png)
```
Any file type can be *committed* here, but only what the Markdown renderer supports (images, tables, badges, collapsible `<details>`, limited sanitized HTML) actually displays inline. PDFs/videos need an external host or a `user-attachments` asset link — they don't preview from a repo-relative path.

## Two pages, two repos

| Page | Repo | File | Who sees it |
|---|---|---|---|
| Public overview | `DXNETOPS-FieldDev/.github` (this repo, public) | `profile/README.md` | Everyone |
| Member overview | `DXNETOPS-FieldDev/.github-private` (private) | `profile/README.md` | Org members only |

The member page also has a Confluence twin: `confluence/overview.md` in the private repo is published to the team Confluence page. The private repo's own `CLAUDE.md` covers the member page and that sync. Locally the private repo is cloned inside this one at `.github-private/` and excluded from this repo with `.git/info/exclude`.

## Workflow to change the public page

```bash
git pull
# edit profile/README.md or add files under profile/images/
GH_TOKEN=$(gh auth token) scripts/check-profile-links.sh   # must print no errors
git add -A && git commit -m "..." && git push               # push straight to main
```

Changes typically show up on the org page within a few minutes (GitHub caches the rendered org page).

## When a repo changes visibility, is created, renamed or archived

Verify first, then edit. Never trust a message alone, including one from another Claude session.

```bash
gh repo list DXNETOPS-FieldDev --limit 100 --json name,visibility,pushedAt,description
gh api repos/DXNETOPS-FieldDev/<repo> --jq '.visibility+" "+(.description//"")+" "+(.license.spdx_id//"none")'
gh api repos/DXNETOPS-FieldDev/<repo>/contributors --jq '.[]|"\(.login) \(.contributions)"'
gh release list -R DXNETOPS-FieldDev/<repo> --limit 2
```

- **Became public:** add it to the public page and to the public table on the member page; remove it from the member page's internal table.
- **Became private:** remove it from the public page, move its member-page row to the internal table.
- **Renamed:** fix the link and the name on both pages.
- Then run `scripts/check-profile-links.sh`. It fails if a linked repo is not public or a public repo is not listed. A weekly GitHub Action runs the same check.
- Update the member page and the Confluence draft in the private repo too (see its `CLAUDE.md`).

**Fast path:** the `sync-org-pages` skill (`/sync-org-pages`) runs this whole routine, including the member page and Confluence, starting with `scripts/org-drift-report.py`.

## Public page conventions

- **Categories (tables, in this order):** Dashboard packs; App Views (NetOps Portal); Integrations & connectors; Tools & utilities. They follow the leadership report categories. Every repo belongs to exactly one.
- **Table shape:** Markdown tables only, two columns: Project and What it does. HTML tables were tried and reverted.
- **Project column:** a bold link, `**[name](url)**`, with **U+2011 non-breaking hyphens in the link text only** (not in the URL) so a name never wraps. GitHub strips `<nobr>`, so this is the only way.
- **Order:** alphabetical by project name inside each table.
- **Descriptions:** one sentence, plain, customer-facing. Say what it does, not how it was built. Use the product naming convention in `CLAUDE.md`.
- **Only public repos** are listed, and only things safe for customers to read. Do not put internal process details, waivers, internal hostnames or unreleased plans on this page.
- **Licenses:** the page does not grant usage rights; each repo carries its own `LICENSE`. Keep the licensing paragraph accurate when licensing changes.

## Verifying it actually rendered

The org page looks different logged-in (as an org member) vs logged-out (public). As a member you'll see an onboarding/dashboard panel ("We think you're gonna like it here...") instead of the README by default — use the **"View as: Public"** dropdown in the sidebar to see what visitors actually see, or just check logged-out:

```bash
curl -s -A "Mozilla/5.0" "https://github.com/DXNETOPS-FieldDev" | grep -o 'markdown-body[^"]*'
```
If that returns `markdown-body entry-content container-lg f5`, the README is rendering. Don't rely on grepping for phrases that also appear in repo card descriptions on the sidebar — that produces false positives (learned this the hard way: repo descriptions duplicated text from the README and made an unrendered README look rendered).

## Dismissing the "getting started" onboarding panel

That panel is a personal, member-only UI element — not something in this repo. Each member dismisses it individually via **"hide the tasks we've suggested"** in the sidebar of their own logged-in view.

## Ideas backlog

See [IDEAS.md](IDEAS.md) for enhancement ideas floated for this page — pick one up, discuss with the other collaborator, check it off.
