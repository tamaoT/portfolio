# Tamao Takahashi · Portfolio

GitHub Pages project site at https://tamaot.github.io/portfolio/. Preserve the existing static/media directory for the résumé.

The published page loads data/records.json via records.js. Edit each achievement once in Japanese and English. Include news.en and news.ja for a news item. The five newest news entries, category pages and yearly timelines refresh on page load. No external service, build token or Actions workflow is needed. The generated HTML is a fallback when offline or if the live data fails validation.

For a full rebuild run python3 build.py, python3 test_views.py and python3 test_records.py with Python 3.10+, lxml and a recent Node.js. Use python3 -m http.server 8000 --bind 127.0.0.1 for a local test. Keep the public index, records.js and data directory together on the configured Pages branch. Commit the snapshot with the data to keep offline and script-free access current.
