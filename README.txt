name: Handle news approval reply

on:
  issue_comment:
    types: [created]

permissions:
  contents: write
  issues: write

jobs:
  handle-reply:
    if: contains(github.event.issue.labels.*.name, 'pending-news')
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Process approval / rejection
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          NEWS_APPROVER_GITHUB_USERNAME: ${{ vars.NEWS_APPROVER_GITHUB_USERNAME }}
          GITHUB_EVENT_PATH: ${{ github.event_path }}
        run: python scripts/approve_news.py
