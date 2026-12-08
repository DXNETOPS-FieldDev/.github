#!/usr/bin/env bash
# Verifies the public org profile (profile/README.md):
#  - FAIL if any linked DXNETOPS-FieldDev repo is not public (or does not exist)
#  - FAIL if a public org repo is not listed on the page (so a newly public repo gets added)
set -uo pipefail
ORG=DXNETOPS-FieldDev
README="${1:-profile/README.md}"
fail=0

linked=$(grep -o "github.com/$ORG/[A-Za-z0-9_.-]*" "$README" | sed "s#.*/##" | sort -u)
for r in $linked; do
  vis=$(gh api "repos/$ORG/$r" --jq .visibility 2>/dev/null || echo "missing")
  if [ "$vis" != "public" ]; then
    echo "::error file=$README::$r is '$vis' but is linked on the public page"
    fail=1
  else
    echo "ok   $r"
  fi
done

public=$(gh api --paginate "orgs/$ORG/repos?type=public&per_page=100" --jq '.[]|select(.archived|not)|.name' | grep -v '^\.github$' | sort -u)
for r in $public; do
  if ! echo "$linked" | grep -qx "$r"; then
    echo "::error file=$README::public repo $r is not listed on the profile page"
    fail=1
  fi
done
exit $fail
