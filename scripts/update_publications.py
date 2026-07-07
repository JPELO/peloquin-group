#!/usr/bin/env python3
"""
Fetch works from the ORCID public API and merge them into data/publications.json.

Only these fields are pulled/displayed: title, full author list, journal,
month, and year. Nothing else (no DOI/PDF links, no abstracts).

- Only ADDS new works (matched by DOI, or by title if no DOI). Never deletes
  or overwrites entries you've hand-edited — so if ORCID's data for a paper
  is incomplete, fix it once by hand in publications.json and it'll stick.
- Requires the ORCID_ID environment variable (repository variable), e.g.
  0000-0002-5925-2005

Two API calls per paper:
  1. GET /works           -> list of papers (title, journal, year only)
  2. GET /work/{put-code} -> full detail for one paper (full author list,
                              month, and sometimes a BibTeX/formatted
                              citation ORCID received from Crossref)

Full author lists and exact months are only as complete as what's actually
in the ORCID record for that paper. Most Crossref-synced journal articles
carry this; some entries (e.g. added manually, or from thinner sources)
may only have a partial list — those still come through, just shorter.

ORCID's public API is free and requires no authentication for public records:
https://info.orcid.org/documentation/api-tutorials/api-tutorial-read-data-on-a-record/
"""
import json
import os
import re
import sys
import urllib.request

ORCID_ID = os.environ.get("ORCID_ID", "").strip()
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "publications.json")
HEADERS = {"Accept": "application/json"}


def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def extract_doi(external_ids):
    for eid in (external_ids or {}).get("external-id", []):
        if eid.get("external-id-type", "").lower() == "doi":
            return eid.get("external-id-value", "")
    return ""


def format_author_name(full_name):
    """'Jake Peloquin' -> 'Peloquin, J.'  (assumes given-name(s) then family name)."""
    parts = [p for p in full_name.strip().split() if p]
    if len(parts) <= 1:
        return full_name.strip()
    family = parts[-1]
    initials = "".join(f"{p[0]}." for p in parts[:-1])
    return f"{family}, {initials}"


def parse_bibtex_field(bibtex, field):
    m = re.search(rf"{field}\s*=\s*[{{\"]([^}}\"]*)[}}\"]", bibtex, re.IGNORECASE)
    return m.group(1).strip() if m else ""


MONTH_NAMES = ["", "January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]


def get_full_work(put_code):
    return fetch_json(f"https://pub.orcid.org/v3.0/{ORCID_ID}/work/{put_code}")


def extract_fields(detail):
    """Pull just title, authors, journal, month, year from a full work record."""
    title = ((detail.get("title") or {}).get("title") or {}).get("value", "").strip()
    journal = (detail.get("journal-title") or {}).get("value", "")

    pub_date = detail.get("publication-date") or {}
    year_raw = (pub_date.get("year") or {}).get("value")
    month_raw = (pub_date.get("month") or {}).get("value")
    year = int(year_raw) if year_raw else None
    month = MONTH_NAMES[int(month_raw)] if month_raw and month_raw.isdigit() and 1 <= int(month_raw) <= 12 else ""

    contributors = ((detail.get("contributors") or {}).get("contributor") or [])
    names = []
    for c in contributors:
        credit_name = ((c.get("credit-name") or {}).get("value") or "").strip()
        if credit_name:
            names.append(format_author_name(credit_name))
    authors = ", ".join(names) if names else "Peloquin, J."

    # If ORCID has a BibTeX citation for this paper (common via Crossref),
    # prefer its journal name/volume/issue since it's often more complete.
    citation = detail.get("citation") or {}
    if citation.get("citation-type") == "BIBTEX" and citation.get("citation-value"):
        bib = citation["citation-value"]
        bib_journal = parse_bibtex_field(bib, "journal")
        volume = parse_bibtex_field(bib, "volume")
        number = parse_bibtex_field(bib, "number")
        pages = parse_bibtex_field(bib, "pages").replace("--", "–")
        if bib_journal:
            journal = bib_journal
        extra = ""
        if volume:
            extra = f", {volume}" + (f"({number})" if number else "")
        if pages:
            extra += f", pp. {pages}"
        journal = f"{journal}{extra}" if journal else journal

    doi = extract_doi(detail.get("external-ids"))
    return {
        "year": year,
        "month": month,
        "title": title,
        "authors": authors,
        "journal": journal,
        "doi": f"https://doi.org/{doi}" if doi else "",
    }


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

        put_code = s.get("put-code")
        try:
            detail = get_full_work(put_code)
            fields = extract_fields(detail)
        except Exception as e:
            print(f"Could not fetch full detail for put-code {put_code}, using summary only: {e}", file=sys.stderr)
            year = ((s.get("publication-date") or {}).get("year") or {}).get("value")
            fields = {
                "year": int(year) if year else None,
                "month": "",
                "title": title,
                "authors": "Peloquin, J.",
                "journal": (s.get("journal-title") or {}).get("value", ""),
                "doi": f"https://doi.org/{doi}" if doi else "",
            }

        existing_pubs.append(fields)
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
        sys.exit(0)