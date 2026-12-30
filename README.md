# daily-paper
A morning paper for an e-reader.

- `editions/DATE.json` holds one day's stories and lessons. `FORMAT.md` describes it.
- `make/` draws the front page and section banners in one of twelve styles and builds the page.
- Each edition also comes as a Kobo book (`DATE.kepub.epub`) whose front page opens stories when tapped. The site's home page offers the newest one.
- When a new edition is pushed, GitHub publishes it and saves it to Instapaper, which the e-reader downloads from.

Stories are short summaries that link to the original reporting. Photos come from Wikimedia Commons and carry their own licenses, credited on the page. Fonts are listed in `fonts/README.md`.
