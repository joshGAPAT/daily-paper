# Day file format

One file per day: `editions/YYYY-MM-DD.json`. Copy the newest one as a starting point.

Check it with `python3 make/build.py --check`. Look at it with `python3 make/build.py preview --only YYYY-MM-DD --no-photos`, then open `preview/img/*-front.jpg`. If a line says "text too tight", shorten that text. Pushing the file to `main` publishes and sends it.

| Field | What goes in it |
|---|---|
| `date` | Same as the file name |
| `style` | `null` to rotate, or one of: pixel, medieval, card, retro, zine, comic, desktop, journal, psych, blueprint, arcade, tarot |
| `rev` | 1. Raise it by one when you resend a corrected edition |
| `front.headline` | Up to 62 characters. The lead story |
| `front.deck` | Up to 135 characters |
| `front.art` | A picture name from the list below, matching the lead |
| `front.story` | The number of the story the headline opens when tapped |
| `front.bubble` | What the picture says in the comic style. Up to 3 lines of 18 characters, split with `|` |
| `front.figure` | Caption in the journal and card styles. Up to 38 characters |
| `front.callouts` | Exactly 3 labels for the blueprint style. Up to 14 characters a line, split with `|` |
| `front.teasers` | Exactly 4: `label` (11 characters), `headline` (58), `art`, `story` (the number of the story it opens) |
| `sections[]` | `topic`, `title` (14 characters), `art`, `stories[]` |
| `stories[]` | `headline`, `body` (list of paragraphs), `source` {`name`, `url`}, optional `solid` (how strong the evidence is), optional `photo` {`commons`: exact Wikimedia Commons file name, `alt`} |
| `lessons[]` | `topic`, `title`, `art`, `headline`, `body`: paragraphs, or {`list`: []}, {`steps`: []}, {`box`: "text to copy"} |
| `full_reads[]` | 2 to 5 full articles to send alongside: `url`, `title`. Only ones that open without signing in or paying. Sent with rev 1 only |

Stories number themselves in order, so set the `story` numbers last. Each build also makes `DATE.kepub.epub`, the same paper as a Kobo book with a front page you can tap. Check it with `epubcheck`. Links to sources appear only in a list at the end, so every story has to make sense without them. Only `<em>`, `<strong>`, `<a href="https://...">` and `<br>` are allowed in text. No long dashes. A story link can't repeat one that already ran.

Pictures: raptor, trike, longneck, robot, bubble, heart, dumbbell, ball, gamepad, cards, rocket, whale, octopus, owl, paw, toucan, book, bulb, gear, coin, magnet, brain.
