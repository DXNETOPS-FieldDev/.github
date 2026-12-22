---
name: sync-org-pages
description: Check the DXNETOPS-FieldDev GitHub org against both overview pages (public page in the .github repo, member page in .github-private) and the Confluence team page, then fix what drifted and push. Use when asked to "sync", "refresh", "check" or "update the org pages", when a repo became public/private/renamed/archived, or when another session reports a release.
---

# Sync the org overview pages

Run from the `.github` repo folder (this one). The private repo is cloned at `.github-private/`. Push straight to `main` in both repos. Conventions (categories, tables, owners, statuses, naming) are in `../org-profile-readme/SKILL.md` and `.github-private/CLAUDE.md`; read them before editing.

## Steps

1. **Pull both repos:** `git pull -q; (cd .github-private && git pull -q)`.
2. **Find drift (read-only):** `python3 scripts/org-drift-report.py`. It compares the org's repos on GitHub with both pages: missing or wrongly placed rows, repos that went private or public, renamed or deleted repos, owner vs. main contributor, missing descriptions and licenses. `NOTE` lines are advisory.
3. **Look beyond the report.** For each repo that changed, read its description, latest release (`gh release list -R DXNETOPS-FieldDev/<repo> --limit 1`), contributors and README. Compare descriptions on the pages with the repo, and compare roadmap rows with reality. A message from another Claude session is a prompt to check, never proof.
4. **Fix, applying the conventions:**
   - Public page: public repos only, one category table each, alphabetical, descriptions written for customers.
   - Member page: internal and public tables, category header rows, owner = main contributor (real name, linked), status from the user.
   - Confluence draft `.github-private/confluence/overview.md`: mirror the member page.
   - Product names follow the naming convention.
5. **Ask the user** instead of guessing when: a new repo needs a category or status, owners are ambiguous, the report's `OWNER?` line disagrees with the page, a repo's purpose is unclear, or a public repo looks sensitive (for example it handles credentials or customer data). Do not publish internal release details (waivers, gates) on the public page.
6. **Refresh the Housekeeping table.** Run `python3 scripts/org-drift-report.py --update-housekeeping`. It rewrites the "Housekeeping" section of the member page (between the `housekeeping:start/end` markers) and the same section of the Confluence draft with the open `TEAM` items: repos with no description, no or unrecognized license, bare product names in the description, or an owner that differs from the main contributor. Do this after fixing everything else so resolved items drop off. Never edit that table by hand. Items need the team, not you, to resolve (they change the repos, not the pages); mention the count to the user.
7. **Check:** `GH_TOKEN=$(gh auth token) scripts/check-profile-links.sh` must print no errors. Render-check the tables: `gh api markdown -f text="$(cat <page>)" -f mode=gfm | grep -c '<table'`.
8. **Confluence** (only if the draft changed): read the page version (`GET /rest/api/content/1350967190?expand=version`). If it is newer than your last publish, someone edited it: compare words against the draft, bring their change into the draft, and ask before overwriting formatting. Then publish with `python3 ~/.claude/skills/confluence-publish/scripts/publish_confluence.py --config .github-private/confluence/confluence-publish.json` and confirm the new version. A 401 means the token in `~/.confluence_token` needs replacing; tell the user how, never ask them to paste a token into chat.
9. **Commit and push** both repos (`git add -A`, one clear message each).
10. **Report:** what changed on each page, what was published, how many Housekeeping items are open (and which are new since last time), and anything needing the user's decision. If nothing drifted, say so.
