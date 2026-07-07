#!/usr/bin/env python3
"""
Poll Google Alerts RSS feeds for candidate news items and open a GitHub Issue
for each new one, asking for approval before it's published to the site.

Nothing is written to data/news.json directly by this script. Instead:
  1. This script finds new items (from RSS) not already published and not
     already pending, and opens one GitHub Issue per item, labeled
     'pending-news' and assigned to NEWS_APPROVER_GITHUB_USERNAME.
  2. GitHub emails that person about the new issue (standard GitHub
     notification behavior for issues assigned to you).
  3. They reply to that email (or comment on the issue directly) with
     "approve" or "reject".
  4. A separate workflow (.github/workflows/approve-news.yml, running
     scripts/approve_news.py) reads that reply and either appends the item
     to data/news.json and closes the issue, or just closes it.

Feeds: comma-separated Google Alerts RSS URLs in ALERTS_RSS_URLS.
This is site-wide news only — items aren't tied to any individual.

How to get a Google Alerts RSS URL:
  1. https://www.google.com/alerts -> create an alert (e.g. "Jake Peloquin" NC State)
  2. Edit the alert (pencil icon) -> "Deliver to" -> RSS feed
  3. Copy that URL into the ALERTS_RSS_URLS secret (comma-separate multiple)

Requires GITHUB_TOKEN (with issues:write) and GITHUB_REPOSITORY, both of
which are supplied automatically by the calling workflow.
"""
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "news.json")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
GITHUB_REPOSITORY = os.environ.get("GITHUB_REPOSITORY", "")  # "owner/repo"
API_ROOT = os.environ.get("GITHUB_API_URL", "https://api.github.com")
APPROVER = os.environ.get("NEWS_APPROVER_GITHUB_USERNAME", "").strip()
PENDING_LABEL = "pending-news"


def strip_html(text):
    return re.sub(r"<[^>]+>", "", text or "").strip()


def fetch_feed_items(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        xml_bytes = resp.read()
    root = ET.fromstring(xml_bytes)
    items = []
    for item in root.findall(".//item"):
        title = strip_html(item.findtext("title", ""))
        link = item.findtext("link", "")
        pub_date_raw = item.findtext("pubDate", "")
        desc = strip_html(item.findtext("description", ""))[:280]
        try:
            pub_date = datetime.strptime(pub_date_raw[:25], "%a, %d %b %Y %H:%M:%S").date().isoformat()
        except Exception:
            pub_date = datetime.now(timezone.utc).date().isoformat()
        if not title or not link:
            continue
        items.append({"date": pub_date, "type": "Mention", "title": title, "body": desc, "link": link})
    return items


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


def get_pending_links():
    """Links already sitting in an open 'pending-news' issue, so we don't ask twice."""
    issues = gh_request("GET", f"/issues?labels={PENDING_LABEL}&state=open&per_page=100")
    links = set()
    for issue in issues or []:
        m = re.search(r"<!--\s*link:\s*(\S*)\s*-->", issue.get("body", ""))
        if m and m.group(1) != "None":
            links.add(m.group(1))
    return links


def open_pending_issue(item):
    body = (
        f"A new site-wide news item was found. Reply **approve** to publish it, "
        f"or **reject** to discard it.\n\n"
        f"**Date:** {item['date']}\n"
        f"**Title:** {item['title']}\n"
        f"**Summary:** {item['body']}\n"
        f"**Source:** {item['link']}\n\n"
        f"<!-- link: {item['link']} -->\n"
        f"```json\n{json.dumps(item, ensure_ascii=False)}\n```"
    )
    payload = {
        "title": f"📰 Approve news item: {item['title'][:70]}",
        "body": body,
        "labels": [PENDING_LABEL],
    }
    if APPROVER:
        payload["assignees"] = [APPROVER]
    return gh_request("POST", "/issues", payload)


def main():
    feed_urls = [u.strip() for u in os.environ.get("ALERTS_RSS_URLS", "").split(",") if u.strip()]
    if not feed_urls:
        print("ALERTS_RSS_URLS not set — skipping news sync.")
        return
    if not GITHUB_TOKEN or not GITHUB_REPOSITORY:
        print("GITHUB_TOKEN / GITHUB_REPOSITORY not available — cannot open approval issues.", file=sys.stderr)
        return

    with open(DATA_PATH, "r", encoding="utf-8") as f:
        published = json.load(f)
    published_links = {n.get("link") for n in published.get("news", []) if n.get("link")}
    pending_links = get_pending_links()

    opened = 0
    for url in feed_urls:
        try:
            items = fetch_feed_items(url)
        except Exception as e:
            print(f"Feed failed, skipping ({url}): {e}", file=sys.stderr)
            continue
        for item in items:
            if item["link"] in published_links or item["link"] in pending_links:
                continue
            open_pending_issue(item)
            pending_links.add(item["link"])
            opened += 1

    print(f"Opened {opened} new approval issue(s).")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"News sync failed (non-fatal): {e}", file=sys.stderr)
        sys.exit(0)
