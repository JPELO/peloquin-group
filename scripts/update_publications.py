#!/usr/bin/env python3
"""
Fetch works from the ORCID public API and merge them into data/publications.json.

- Only ADDS new works (matched by DOI, or by title if no DOI). It never deletes
  or overwrites entries you've hand-edited.
- Requires the ORCID_ID environment variable, e.g. 0000-0002-5925-2005
  (set as a repository variable / secret and referenced in the workflow file).

ORCID's public API is free and requires no authentication for public records:
https://info.orcid.org/documentation/api-tutorials/api-tutorial-read-data-on-a-record/
"""
import json
import os
import sys
import urllib.request

ORCID_ID = os.environ.get("ORCID_ID", "").strip()
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "publications.json")
HEADERS = {"Accept": "application/json"}


def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_work_detail(put_code):
    url = f"https://pub.orcid.org/v3.0/{ORCID_ID}/work/{put_code}"
    return fetch_json(url)


def extract_doi(external_ids):
    for eid in (external_ids or {}).get("external-id", []):
        if eid.get("external-id-type", "").lower() == "doi":
            return eid.get("external-id-value", "")
    return ""


def main():
    if not ORCID_ID:
        print("ORCID_ID not set — skipping ORCID sync.")
        return

    summary = fetch_json(f"https://pub.orcid.org/v3.0/{ORCID_ID}/works")
    groups = summary.get("group", [])

    with open(DATA_PATH, "r", encoding="utf-8") as f:
        existing = json.load(f)

    existing_pubs = existing.get("publications", [])
    existing_dois = {p.get("doi", "").lower() for p in existing_pubs if p.get("doi")}
    existing_titles = {p.get("title", "").strip().lower() for p in existing_pubs}

    added = 0
    for group in groups:
        summaries = group.get("work-summary", [])
        if not summaries:
            continue
        s = summaries[0]
        title = (s.get("title", {}) or {}).get("title", {}).get("value", "").strip()
        if not title or title.lower() in existing_titles:
            continue

        doi = extract_doi(s.get("external-ids"))
        if doi and doi.lower() in existing_dois:
            continue

        year = ((s.get("publication-date") or {}).get("year") or {}).get("value")
        journal = (s.get("journal-title") or {}).get("value", "")

        existing_pubs.append({
            "year": int(year) if year else None,
            "title": title,
            "authors": "Peloquin, J.",  # ORCID summaries don't include full author lists
            "journal": journal,
            "doi": f"https://doi.org/{doi}" if doi else "",
            "pdf": "",
        })
        existing_titles.add(title.lower())
        if doi:
            existing_dois.add(doi.lower())
        added += 1

    existing["publications"] = existing_pubs
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"Added {added} new publication(s) from ORCID.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ORCID sync failed (non-fatal): {e}", file=sys.stderr)
        # Exit 0 so a transient ORCID outage never breaks the whole workflow run.
        sys.exit(0)
