#!/usr/bin/env python3
"""Compare the org's repos on GitHub with both overview pages. Read-only by default.

Usage:
  scripts/org-drift-report.py                      print findings (exit 1 if any need fixing)
  scripts/org-drift-report.py --update-housekeeping  also rewrite the Housekeeping table on the
                                                   member page and in the Confluence draft
Needs `gh` logged in. Run from the .github repo folder.

Findings are of two kinds:
  fix   - the pages are wrong (missing/misplaced row, gone repo). Fix the page.
  team  - the page is right but the repo needs work (no description, no license, wrong
          product name, owner mismatch). These go in the Housekeeping table for the team.
"""
import json, re, subprocess, sys
from datetime import date

ORG = "DXNETOPS-FieldDev"
PUBLIC_PAGE = "profile/README.md"
MEMBER_PAGE = ".github-private/profile/README.md"
DRAFT = ".github-private/confluence/overview.md"
SKIP = {".github", ".github-private"}
START, END = "<!-- housekeeping:start -->", "<!-- housekeeping:end -->"

def gh(*a):
    r = subprocess.run(["gh", *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""

def names_in(text):
    return set(re.findall(rf"github\.com/{ORG}/([A-Za-z0-9_.-]+)", text))

def section(text, start, end):
    i = text.index(start)
    j = text.find(end, i + 1)
    return text[i: j if j != -1 else len(text)]

pub_text = open(PUBLIC_PAGE).read()
mem_text = open(MEMBER_PAGE).read()
on_public_page = names_in(pub_text)
internal = section(mem_text, "### Internal (private) repositories", "### Public repositories")
public_tbl = section(mem_text, "### Public repositories", "\n## ")
mem_internal, mem_public = names_in(internal), names_in(public_tbl)

# login -> "[Real Name](profile)" from links already on the member page
people = {}
for name, login in re.findall(r"\[([^\]]+)\]\(https://github\.com/([A-Za-z0-9-]+)\)", mem_text):
    if login != ORG and name != login:
        people[login.lower()] = name
def person(login):
    return f"[{people[login.lower()]}](https://github.com/{login})" if login.lower() in people else f"[{login}](https://github.com/{login})"

owners = {}
for line in internal.splitlines():
    cells = [c.strip() for c in line.split("|")]
    if len(cells) > 4 and cells[1].startswith("[") and "github.com" in cells[1]:
        n = re.search(rf"github\.com/{ORG}/([A-Za-z0-9_.-]+)", cells[1]).group(1)
        m = re.search(r"github\.com/([A-Za-z0-9-]+)\)", cells[3])
        owners[n] = m.group(1).lower() if m else None

repos = json.loads(gh("repo", "list", ORG, "--limit", "200", "--json",
                      "name,visibility,description,isArchived") or "[]")
fix, team = [], []   # fix: (text); team: (repo, finding, action, owner_login)
for r in sorted(repos, key=lambda x: x["name"].lower()):
    n, vis, desc = r["name"], r["visibility"], (r["description"] or "").strip()
    if n in SKIP:
        continue
    top = gh("api", f"repos/{ORG}/{n}/contributors?per_page=1", "--jq", ".[0].login")
    if vis == "PUBLIC":
        if n not in on_public_page:
            fix.append(f"MISSING on public page: {n} is public")
        if n not in mem_public:
            fix.append(f"MEMBER page: {n} is public but listed in {'internal table' if n in mem_internal else 'nowhere'}")
        if not desc:
            team.append((n, "No description", top))
        lic = gh("api", f"repos/{ORG}/{n}", "--jq", '.license.spdx_id // "none"')
        if lic == "none":
            team.append((n, "No license", top))
        elif lic == "NOASSERTION":
            team.append((n, "License not recognized", top))
    else:
        if n in on_public_page:
            fix.append(f"REMOVE from public page: {n} is {vis.lower()}")
        if n in mem_public:
            fix.append(f"MEMBER page: {n} is private but listed in the public table")
        if n not in mem_internal:
            fix.append(f"MISSING on member page: {n} is private and not in the internal table")
    if desc:
        bad = []
        if re.search(r"Performance Center", desc): bad.append("Performance Center")
        if re.search(r"(?<!DX NetOps )\bSpectrum\b", desc): bad.append("Spectrum")
        if re.search(r"(?<!DX NetOps )\bNCM\b", desc): bad.append("NCM")
        if bad:
            team.append((n, "Product name (" + ", ".join(bad) + ")", top))
    if n in owners and owners[n] and top and top.lower() != owners[n]:
        team.append((n, f"Owner differs (main contributor {top})", top))
    if r["isArchived"]:
        team.append((n, "Archived on GitHub", top))

live = {r["name"] for r in repos}
for n in sorted((on_public_page | mem_internal | mem_public) - live - SKIP):
    fix.append(f"GONE: {n} is linked on a page but does not exist in the org (renamed or deleted)")

for f in fix:
    print("FIX  ", f)
for n, what, top in team:
    print(f"TEAM  {n}: {what}")
if not fix and not team:
    print("No drift: both pages match the org.")

LEGEND = [
    "**No description** — add a one-sentence About description in the repository settings. The overview pages are written from it.",
    "**No license** — decide on a license (the dashboard packs use MIT) and add a `LICENSE` file.",
    "**License not recognized** — GitHub can't read the `LICENSE` file. Use the plain license text with the copyright line first, as the dashboard packs now do.",
    "**Product name** — the About description uses a bare product name. Reword it using the product naming convention (see the Confluence page or `CLAUDE.md`). Check each case; code identifiers and API names stay as they are.",
    "**Owner differs** — confirm who owns the repository and update the member page.",
    "**Archived on GitHub** — set its Status to Archived on this page.",
]

def block():
    by = {}
    for n, what, top in team:
        e = by.setdefault(n, {"tags": [], "top": top})
        e["tags"].append(what)
    rows = ["| Repository | Needs attention | Who |", "|---|---|---|"]
    for n in sorted(by, key=str.lower):
        e = by[n]
        rows.append(f"| [{n}](https://github.com/{ORG}/{n}) | {', '.join(e['tags'])} | {person(e['top']) if e['top'] else '—'} |")
    intro = ("Open items from comparing the organization with these pages, so we keep the GitHub organization clean and accurate. "
             "**Who** is the repository's main contributor. Fix an item on GitHub or in the repository and it drops off this list at the next sync. "
             f"*Last checked {date.today().isoformat()}.*")
    if not team:
        return intro + "\n\nNothing open. The organization and these pages match."
    return intro + "\n\n" + "\n".join(rows) + "\n\n**How to fix each item**\n\n" + "\n".join("- " + l for l in LEGEND)

if "--update-housekeeping" in sys.argv:
    b = block()
    s = open(MEMBER_PAGE).read()
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END), START + "\n" + b + "\n" + END, s, flags=re.S)
    else:
        sec = f"## Housekeeping\n\n{START}\n{b}\n{END}\n\n---\n\n"
        i = s.index("## Getting started")
        s = s[:i] + sec + s[i:]
        s = s.replace('<a href="#getting-started">Getting started</a>',
                      '<a href="#housekeeping">Housekeeping</a> ·\n  <a href="#getting-started">Getting started</a>', 1)
    open(MEMBER_PAGE, "w").write(s)
    d = open(DRAFT).read()
    sec = f"## Housekeeping\n\n{b}\n\n"
    if "## Housekeeping" in d:
        d = re.sub(r"## Housekeeping\n.*?(?=\n## )", sec.rstrip("\n") + "\n", d, flags=re.S)
    else:
        i = d.index("## Getting started")
        d = d[:i] + sec + d[i:]
    open(DRAFT, "w").write(d)
    print(f"Housekeeping table updated ({len(team)} open items).")

sys.exit(1 if fix else 0)
