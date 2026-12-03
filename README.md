# nomadechosounds.com

Static site for Nomad Echo Sounds. Hosted on GitHub Pages. `.github/workflows/deploy.yml` deploys on every push to `main` and once a day refreshes the video library from the channel feed.

- `index.html` — home page
- `tinnitus-masking-sounds/` — tinnitus masking guide
- `assets/style.css` — shared styles
- `sitemap.xml`, `robots.txt`, `404.html`, `CNAME`
- `scripts/`, `data/`, `content-plan.md` are not published to the site

- `scripts/add_video_schema.py` runs on every deploy and adds VideoObject structured data to every page that embeds a channel video (data from `data/videos.json`). Nothing to do by hand for new articles.

- `scripts/add_analytics.py` runs on every deploy and inserts the Google Tag Manager container (GTM-M7P4ZR7T) into every page, with Consent Mode (analytics cookies off by default for EU/UK/CH). Do not paste the GTM code into pages by hand. If analytics changes, update `privacy/index.html` first.
- `scripts/lite_youtube.py` runs on every deploy and replaces YouTube iframes with a thumbnail + play button; the real player loads on click. Keep writing plain `<iframe src="https://www.youtube-nocookie.com/embed/ID" title="...">` in pages. GTM loads after the page `load` event so it never delays the first paint.
- Keep content images under ~1600 px wide and ~250 KB.
