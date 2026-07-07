#!/usr/bin/env python3
"""
Handles a reply on a 'pending-news' issue. Triggered by
.github/workflows/approve-news.yml on every new issue comment.

- If the commenter isn't NEWS_APPROVER_GITHUB_USERNAME, or the issue doesn't
  have the 'pending-news' label, this does nothing.
- If the comment contains "approve" (case-insensitive): the item embedded in
  the issue body is appended to data/news.json, the change is committed, and
  the issue is closed with a confirmation comment.
- If the comment contains "reject" or "deny": the issue is closed without
  publishing anything.
- Otherwise: posts a reminder comment asking for "approve" or "reject",
  and leaves the issue open.

Reading the event payload from GITHUB_EVENT_PATH (set automatically by
Actions) rather than the API means this needs no extra permissions beyond
what's already granted to comment/close/push.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "news.json")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
GITHUB_REPOSITORY = os.environ.get("GITHUB_REPOSITORY", "")
API_ROOT = os.environ.get("GITHUB_API_URL", "https://api.github.com")
APPROVER = os.environ.get("NEWS_APPROVER_GITHUB_USERNAME", "").strip().lower()
PENDING_LABEL = "pending-news"


def gh_request(method, path, payload=None):
    url = f"{API_ROOT}/repos/{GITHUB_REPOSITORY}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "peloquin-lab-news-bot",
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read()
        return json.loads(body) if body else None


def comment(issue_number, body):
    gh_request("POST", f"/issues/{issue_number}/comments", {"body": body})


def close_issue(issue_number):
    gh_request("PATCH", f"/issues/{issue_number}", {"state": "closed"})


def git_commit_and_push(message):
    subprocess.run(["git", "config", "user.name", "peloquin-lab-bot"], check=True)
    subprocess.run(["git", "config", "user.email", "actions@users.noreply.github.com"], check=True)
    subprocess.run(["git", "add", "data/news.json"], check=True)
    result = subprocess.run(["git", "diff", "--cached", "--quiet"])
    if result.returncode == 0:
        return  # nothing changed
    subprocess.run(["git", "commit", "-m", message], check=True)
    subprocess.run(["git", "push"], check=True)


def main():
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path:
        print("No GITHUB_EVENT_PATH — not running inside the expected workflow.", file=sys.stderr)
        return

    with open(event_path, "r", encoding="utf-8") as f:
        event = json.load(f)

    issue = event.get("issue", {})
    comment_obj = event.get("comment", {})
    issue_number = issue.get("number")
    labels = [l.get("name") for l in issue.get("labels", [])]
    commenter = (comment_obj.get("user", {}) or {}).get("login", "").lower()
    comment_body = (comment_obj.get("body") or "").strip().lower()

    if PENDING_LABEL not in labels:
        return  # not a news-approval issue; ignore

    if not APPROVER or commenter != APPROVER:
        print(f"Ignoring comment from '{commenter}' — not the configured approver.")
        return

    if re.search(r"\bapprove\b", comment_body):
        m = re.search(r"```json\s*(\{.*?\})\s*```", issue.get("body", ""), re.DOTALL)
        if not m:
            comment(issue_number, "Couldn't find the item data on this issue — publishing manually may be needed.")
            close_issue(issue_number)
            return
        item = json.loads(m.group(1))

        with open(DATA_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not any(n.get("link") == item.get("link") for n in data.get("news", [])):
            data.setdefault("news", []).append(item)
            with open(DATA_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
                f.write("\n")
            git_commit_and_push(f"Publish approved news item: {item.get('title', '')[:60]}")

        comment(issue_number, "✅ Published to the site.")
        close_issue(issue_number)

    elif re.search(r"\b(reject|deny)\b", comment_body):
        comment(issue_number, "❌ Not published.")
        close_issue(issue_number)

    else:
        comment(issue_number, "Reply with **approve** or **reject** to resolve this.")


if __name__ == "__main__":
    main()
