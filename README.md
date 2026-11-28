# Mingjie Lu · Personal academic website — V3

Editorial redesign of V2 for GitHub Pages, English-first. Seven independent pages, responsive layout, 10-language in-place switcher, three homepage image crops from original AI conceptual panorama (not research data), DOI-based metrics. Original photo retained. No phone number or unpublished manuscript titles included.

## Preview on Mac

1. Unzip the archive to a new folder. Keep V2 as backup.
2. Open Terminal, enter `cd ` (with a trailing space), drag the V3 folder containing `index.html` into Terminal, and press Enter.
3. Run `python3 -m http.server 8001` and open http://localhost:8001/index.html. Use port 8001 so an existing V2 server on port 8000 need not be stopped.
4. Stop with Ctrl+C. Preview is local and does not deploy to the domain.

## Deployment

The contents (not the enclosing folder) should be uploaded to the root of `Mingjie-Lu/Mingjie-Lu.github.io`, branch `main`. Keep `CNAME` (`mingjielu.com`) and `.nojekyll`. Preserve existing DNS settings. Back up the main branch before replacing old pages. If earlier language directories `zh/` and `ja/` are present on GitHub, they are obsolete; they can be removed after checking any inbound links. The repository must remain publicly accessible to use free GitHub Pages. Repository Settings → Pages should remain Deploy from a branch → main → /(root). Enable Enforce HTTPS when available.

For web upload, GitHub’s browser uploader may skip dotfiles or reject workflow edits; verify `.nojekyll` and `.github/workflows/metrics.yml` separately. To upload using Git, use the already configured account; do not publish any private data or API key. No deployment was performed when creating this archive.

## Site content & translation

`index.html`, `research.html`, `publications.html`, `projects.html`, `impact.html`, `cv.html`, `contact.html` are the canonical English pages. `assets/i18n.js` provides an embedded curated phrase dictionary for Simplified Chinese, Traditional Chinese, French, German, Italian, Latin, Arabic, Japanese and Korean plus English. It translates matching website UI and descriptive text locally, without sending visitor text to an outside translation provider. It remembers the language locally and uses `?lang=...`; Arabic uses RTL. It is not a general-purpose machine translator: edit the dictionary alongside new copy. The Latin and other translations are draft translations and should be reviewed by fluent speakers before publication. Official publication names, authors, journals, DOI, software identifiers and data-source names intentionally retain original language. Some technical labels are not localized.

`assets/editorial.css` contains V3 overrides; `assets/style.css` contains inherited base styles. The three editorial image files are crops of a single original generated artwork, and are marked as conceptual, not patient imagery. Existing SVG artwork remains where referenced. Replace illustrations with owned/authorized research figures when available. The supplied ORCID titles/author lists remain as in V2; publisher metadata has not been independently verified for every record.

## Citation metrics

Browser fetches individual DOI records from Crossref or OpenAlex on load, on Refresh, and every 15 min when the page is visible. Data sources never mixed. Aggregates are calculated only for four listed publications when all counts are available. API errors show last complete cache (if available) or missing-value dashes; they never fabricate zero counts. The retrieval timestamp is not the time a citation occurred. `data/publications.json` and the DOI array in `assets/site.js` must be synchronized with the HTML publication cards when adding publications. Homepage static first-author count should also be updated.

`.github/workflows/metrics.yml` is a daily/manual job for citation snapshot refresh. The optional free OpenAlex API key must be saved as a GitHub Actions repository secret `OPENALEX_API_KEY`, never in the public JavaScript. A GitHub Actions bot commit may not trigger branch Pages deployment; the browser tries fetching snapshots directly from the public repo's raw URL, then the local deployed snapshot. The API can be rate-limited or blocked; test using your own network. Google Scholar, Scopus and WoS not integrated. No actual citation figures are bundled. To trigger a first snapshot after deployment: Actions → Refresh citation snapshots → Run workflow. Check Actions logs for errors; do not assume it ran until confirmed.

## Validation performed

- Syntax checks and internal link/asset checks.
- Browser DOM/render testing by loading the source HTML/CSS/JS and images into Chromium with mock API responses (real local network access was blocked). Home desktop/mobile, all 10 language options including Arabic RTL, publication filtering/search and grid toggle, and impact metrics calculations exercised.
- Real public deployment, live APIs and cross-browser behavior still require verification.
