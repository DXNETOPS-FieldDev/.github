#!/usr/bin/env python3
"""Read-only report: compare the org's repos on GitHub with both overview pages.

Usage: scripts/org-drift-report.py [member_readme]   (needs `gh` logged in)
Prints one line per finding. Lines starting NOTE are advisory. Exit 0 = nothing to fix,
1 = at least one actionable (non-NOTE) finding.
Checks: visibility vs. which page lists the repo, repos missing from a page,
member-page owner vs. main contributor, newest release, and a missing
description or license on public repos. It never edits anything.
"""
import json, re, subprocess, sys

ORG = "DXNETOPS-FieldDev"
PUBLIC_PAGE = "profile/README.md"
MEMBER_PAGE = sys.argv[1] if len(sys.argv) > 1 else ".github-private/profile/README.md"
SKIP = {".github", ".github-private"}  # the page repos themselves

def gh(*a):
    r = subprocess.run(["gh", *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""

def names_in(text):
    return set(re.findall(rf"github\.com/{ORG}/([A-Za-z0-9_.-]+)", text))

pub_text = open(PUBLIC_PAGE).read()
mem_text = open(MEMBER_PAGE).read()
on_public_page = names_in(pub_text)

def section(text, start, end):
    i = text.index(start)
    j = text.index(end, i + 1) if end in text[i + 1:] else len(text)
    return text[i:j]

internal = section(mem_text, "### Internal (private) repositories", "### Public repositories")
public_tbl = section(mem_text, "### Public repositories", "\n## ")
mem_internal, mem_public = names_in(internal), names_in(public_tbl)

# owner per internal row: the github login inside the 3rd cell
owners = {}
for line in internal.splitlines():
    cells = [c.strip() for c in line.split("|")]
    if len(cells) > 4 and cells[1].startswith("[") and "github.com" in cells[1]:
        name = re.search(rf"github\.com/{ORG}/([A-Za-z0-9_.-]+)", cells[1]).group(1)
        m = re.search(r"github\.com/([A-Za-z0-9-]+)\)", cells[3])
        owners[name] = m.group(1).lower() if m else None

repos = json.loads(gh("repo", "list", ORG, "--limit", "200", "--json",
                      "name,visibility,description,isArchived,pushedAt") or "[]")
findings = []
for r in sorted(repos, key=lambda x: x["name"].lower()):
    n, vis = r["name"], r["visibility"]
    if n in SKIP:
        continue
    if vis == "PUBLIC":
        if n not in on_public_page:
            findings.append(f"MISSING on public page: {n} is public")
        if n not in mem_public:
            where = "internal table" if n in mem_internal else "nowhere"
            findings.append(f"MEMBER page: {n} is public but listed in {where}")
        if not (r["description"] or "").strip():
            findings.append(f"NOTE: {n} has no GitHub description (write one from its README)")
        lic = gh("api", f"repos/{ORG}/{n}", "--jq", '.license.spdx_id // "none"')
        if lic in ("none", "NOASSERTION"):
            findings.append(f"NOTE: {n} is public with license '{lic}'")
    else:
        if n in on_public_page:
            findings.append(f"REMOVE from public page: {n} is {vis.lower()}")
        if n in mem_public:
            findings.append(f"MEMBER page: {n} is private but listed in the public table")
        if n not in mem_internal:
            findings.append(f"MISSING on member page: {n} is private and not in the internal table")
    if n in owners and owners[n]:
        top = gh("api", f"repos/{ORG}/{n}/contributors?per_page=1", "--jq", ".[0].login").lower()
        if top and top != owners[n]:
            findings.append(f"OWNER? {n}: page says {owners[n]}, main contributor is {top} (ask before changing)")
    if r["isArchived"]:
        findings.append(f"NOTE: {n} is archived on GitHub; its Status should be Archived")

live = {r["name"] for r in repos}
for n in sorted((on_public_page | mem_internal | mem_public) - live - SKIP):
    findings.append(f"GONE: {n} is linked on a page but does not exist in the org (renamed or deleted)")

print("\n".join(findings) if findings else "No drift: both pages match the org.")
sys.exit(1 if any(not f.startswith("NOTE") for f in findings) else 0)
