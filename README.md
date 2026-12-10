# EC Tracker

Study tracker of European Commission initiatives of the 2024-2029 mandate, by Directorate-General and by
political priority, with key targets, status of legislative files and implementing agencies.

Site: https://andrealcolombo.github.io/ec-tracker/

## How it is kept up to date
- **Every day (GitHub Action, free):** `scripts/check_procedures.py` reads the European Parliament Open Data API
  for every tracked procedure and adds new votes, decisions and agreements to the timelines.
  `scripts/collect_news.py` collects Council press releases and Commission news and matches them to cards.
  Results go to `data/candidates.md`. The site is rebuilt and deployed to GitHub Pages.
- **Every week (Claude review):** the candidates are reviewed and the substance is updated
  (see `ops/weekly_review_prompt.md`).

## Structure
- `data/data.json` – all content (cards, DGs, priorities, agencies, procedures, energy primer, update log)
- `site/template.html` – the page; `scripts/build.py` injects the data into `_site/index.html`
- `data/ep_state.json`, `data/candidates.json` – state of the daily checks

Content comes from public EU sources cited on each card. Doubts are listed on each card under "To be verified".
