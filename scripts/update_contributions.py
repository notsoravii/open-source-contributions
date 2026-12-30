"""Refresh open-source PR data for @notsoravii using the GitHub CLI (`gh`)."""

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "notsoravii"
OUT_FILE = Path(__file__).resolve().parent.parent / "data" / "raw_prs_latest.json"

QUERY = """
query($q: String!, $cursor: String) {
  search(query: $q, type: ISSUE, first: 50, after: $cursor) {
    issueCount
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on PullRequest {
        number
        title
        url
        state
        isDraft
        createdAt
        updatedAt
        closedAt
        mergedAt
        additions
        deletions
        changedFiles
        headRefName
        baseRefName
        authorAssociation
        commits { totalCount }
        comments { totalCount }
        reviews { totalCount }
        labels(first: 20) { nodes { name } }
        repository {
          nameWithOwner
          url
          description
          isPrivate
          stargazerCount
          forkCount
          primaryLanguage { name }
          licenseInfo { spdxId }
        }
      }
    }
  }
}
"""


def fetch_external_prs(username: str) -> dict:
    cursor = None
    prs = []
    total = None
    q = f"is:pr author:{username} is:public -user:{username}"

    while True:
        cmd = ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"q={q}"]
        if cursor:
            cmd.extend(["-f", f"cursor={cursor}"])
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        if proc.returncode != 0:
            print(proc.stderr, file=sys.stderr)
            sys.exit(proc.returncode)
        data = json.loads(proc.stdout)["data"]["search"]
        if total is None:
            total = data["issueCount"]
        prs.extend([n for n in data["nodes"] if n])
        if not data["pageInfo"]["hasNextPage"]:
            break
        cursor = data["pageInfo"]["endCursor"]

    prs.sort(key=lambda p: p["createdAt"], reverse=True)
    return {
        "username": username,
        "fetchedAt": datetime.now(timezone.utc).isoformat(),
        "totalCount": total,
        "pullRequests": prs,
    }


def main():
    snapshot = fetch_external_prs(USERNAME)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved {len(snapshot['pullRequests'])} external public PRs to {OUT_FILE}")


if __name__ == "__main__":
    main()
