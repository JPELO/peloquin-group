# Peloquin Group Lab Site

Static site for GitHub Pages. No build step — just push and it's live.

## What updates automatically vs. by hand

| Feature | How it works |
|---|---|
| Publications | Auto-refreshed daily from your **ORCID** record via `.github/workflows/update-data.yml`. Keep ORCID current (most journals/Crossref push to it automatically) and this list stays current with zero effort. |
| News | Candidates are found daily from a **Google Alerts RSS feed**, but nothing is published automatically. Each candidate opens a **GitHub Issue assigned to you** — GitHub emails you about it — and you reply **approve** or **reject** to that email (or comment directly on GitHub). Approved items are appended to the site automatically. News is site-wide; it isn't tied to any individual. |
| Students | Hand-edited in `data/students.json`. Add an entry, optionally add a photo, done. |
| Project figures | Drop an image at `assets/img/projects/<slug>.jpg` — no code changes needed. |
| Hero image / your headshot | Drop `assets/img/hero.jpg` and `assets/img/jake.jpg`. |

There's no public API for "articles that mention me" from NC State's site or from LinkedIn, and scraping either would violate their terms of service — Google Alerts → RSS is the closest ToS-friendly equivalent, and it's what the news automation uses. See the approval flow below for how a candidate item actually gets published.

Google Scholar also has no public API. The publications automation uses ORCID instead, which is official, free, and (for most academics) already kept in sync via Crossref. If you'd rather pull directly from Scholar, tools like the `scholarly` Python package exist, but Google actively blocks/CAPTCHAs that kind of traffic, so it's not something to depend on for an unattended nightly job.

## One-time setup

### 1. Publications (ORCID)
1. In your GitHub repo: **Settings → Secrets and variables → Actions → Variables tab**
2. Add a repository variable named `ORCID_ID` with your ORCID iD, e.g. `0000-0002-5925-2005`

### 2. News (Google Alerts + email approval)

There's no public API for "articles that mention me" from NC State's site or from LinkedIn, and scraping either would violate their terms of service — Google Alerts → RSS is the closest ToS-friendly equivalent for finding candidates. But nothing found this way goes on the site automatically; you approve each one first.

**Set up the alert:**
1. Go to [google.com/alerts](https://www.google.com/alerts) and create an alert, e.g. `"Jake Peloquin" NC State`
2. Click the alert's edit (pencil) icon → "Deliver to" → **RSS feed**
3. Copy the RSS feed URL it gives you
4. In GitHub: **Settings → Secrets and variables → Actions → Secrets tab** → add `ALERTS_RSS_URLS` with that URL (comma-separate multiple feeds if you make more than one alert)

**Set up approval:**
5. In the same Settings area, click the **Variables tab** → add `NEWS_APPROVER_GITHUB_USERNAME` with your GitHub username
6. Make sure your GitHub notification settings send you an email when you're assigned an issue (Settings → Notifications on GitHub.com — this is on by default)

**How approval works day-to-day:**
- The daily job finds candidate items and opens one GitHub Issue per item, titled "📰 Approve news item: …", assigned to you
- GitHub emails you (standard "you were assigned an issue" notification)
- **Reply to that email** with the word **approve** or **reject** anywhere in your reply — GitHub turns email replies into issue comments automatically
- A second workflow reads your reply: "approve" appends the item to `data/news.json` and closes the issue with a confirmation; "reject" just closes it
- You can also just comment directly on the issue in GitHub instead of replying by email — same effect
- Only comments from the `NEWS_APPROVER_GITHUB_USERNAME` account are honored, so no one else can approve/reject on your behalf

### 3. Enable the workflow
The workflow runs automatically once `ORCID_ID` and `ALERTS_RSS_URLS` are set (daily at 09:00 UTC), or trigger it manually from the **Actions** tab → "Sync publications & propose news" → **Run workflow**.

### 4. GitHub Pages
**Settings → Pages → Source: Deploy from branch → main / (root)**

## Adding a student

Edit `data/students.json`, add an object to the `phd`, `ms`, or `undergrad` array:

```json
{
  "id": "unique-slug-no-spaces",
  "name": "Full Name",
  "photo": "",
  "role": "PhD Student",
  "project": "One-line project description",
  "bio": "A few sentences about them.",
  "education": [
    { "degree": "B.S., Mechanical Engineering", "school": "Some University" }
  ],
  "email": "",
  "links": [{ "label": "LinkedIn", "url": "https://..." }]
}
```

If a student doesn't want a public photo, just leave `"photo": ""` — the site shows an initials avatar instead. If they do, save the photo in `assets/img/students/` and put the filename in `photo`.

Their profile page is automatically live at `students/index.html?id=unique-slug-no-spaces` — no new HTML file needed.

## Adding a project figure

Each project card in `index.html` has a `data-slug="..."` attribute on its `.project-figure` div. Save an image at `assets/img/projects/<slug>.jpg` and it appears automatically on next page load.

## Local preview

Since this uses `fetch()` to load the JSON files, opening `index.html` directly (`file://`) won't work in most browsers. Run a tiny local server from the project root instead:

```
python3 -m http.server 8000
```

then visit `http://localhost:8000`.
