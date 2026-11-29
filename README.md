# LIRAM lab website

A complete static website with a white horizontal header, full-width lab-photo banner and spacious research sections, prepared for free hosting on GitHub Pages. All nine original pages from the lab's Google Sites website have been migrated. The site uses plain HTML/CSS, a small script for navigation and publication search, and a Python build script with no third-party dependencies.

**Start with [EDITING.md](EDITING.md) to update lab information.**

## Preview on your computer

Open a terminal in this folder:

```powershell
python scripts/build.py
python scripts/check.py
python -m http.server 4173 --bind 127.0.0.1 --directory _site
```

Visit http://127.0.0.1:4173. Stop the server with Ctrl+C. After editing, rebuild and refresh. The generated `_site/index.html` also opens directly as a local file; all 13 content pages work without a server.

## Publish on GitHub Pages

1. Create an empty **public** GitHub repository, such as `liram-lab`, with `main` as its default branch.
2. Add this project folder's contents to the repository root. Keep `.github/workflows/pages.yml`; it builds and publishes the site. Do not put the whole project inside an extra nesting folder.
3. In the repository, open **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
4. Push or commit the files to `main`. If the first workflow ran before Pages was enabled, open **Actions → Publish lab website → Run workflow** to retry.
5. After the workflow succeeds, GitHub displays the published URL under **Settings → Pages**. A project repository uses `https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/`; a repository named `YOUR-USERNAME.github.io` uses `https://YOUR-USERNAME.github.io/`.

Future commits to `main` rebuild and publish automatically. The workflow also offers a manual Run workflow button. No domain purchase or paid builder is needed with the GitHub-provided address.

Official reference: [Custom GitHub Pages workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

The public site is hosted on [GitHub Pages](https://titurs.github.io/liram-lab/). The source is maintained in [TituRS/liram-lab](https://github.com/TituRS/liram-lab).

## Navigation and new pages

The top navigation contains Home, Research, Awards, Publications, Teaching, Team, Join, Resources and Events. Members is labeled Team; Honors and Awards is labeled Awards. Facilities remains available through Resources. The four new pages are editable in `content/teaching.html`, `content/join.html`, `content/resources.html` and `content/events.html`. Teaching and Events have honest starter messages because course and event details were not supplied. Join links to the faculty profile for contact information; it makes no claim of open positions.

## What was migrated

- Home, Members, Facilities, Research, Composites, Bio-inspired Materials, Semiconductor Reliability, Publications, and Honors and Awards.
- All original body text: PI biography, seven student profiles, equipment specifications, research descriptions, 36 journal/conference publications, grants, awards and student honors.
- Original emphasis and links, research figures, portraits and equipment photos. Header backgrounds are archived; the redesigned site uses the requested top-navigation layout.
- Seven Google Drive references: six videos and one PowerPoint presentation. Each has an embedded viewer and a direct link.

**Embedded media limitation:** The underlying Drive file binaries remain on Google Drive. Playback depends on their existing sharing permissions and service availability. Files were not downloaded, and end-to-end playback was not verified. Access restrictions are not bypassed. You can replace an embed with an owned MP4 or another public video host.

Facts are preserved as published, including historical dates, duplicate composite-research descriptions, and the gas gun's “Under construction” status. No newer accomplishments or member statuses were invented.

## Project layout

| Location | Purpose |
| --- | --- |
| `content/*.html` | Editable page content, marked with section comments |
| `site.json` | Shared lab name, university, profile links, menu and research links |
| `content/pages.json` | Page titles, source file names and published paths |
| `assets/styles.css` | Colors, fonts, header, banner and responsive layout |
| `assets/site.js` | Mobile menu defaults and publication search |
| `assets/original/` | Original downloaded images |
| `assets/fonts/` | Self-hosted fonts and open font licenses |
| `assets/provenance.json` | Official logo and font source URLs |
| `scripts/build.py` | Dependency-free static site builder |
| `scripts/check.py` | Normal site checks and optional migration audit |
| `.github/workflows/pages.yml` | GitHub Pages deployment |
| `source/` | Original source archive; do not edit for website updates |
| `.impeccable/mocks/` | Mockups and saved generation prompts |
| `.impeccable/review/` | Desktop/mobile verification screenshots |
| `_site/` | Generated site; recreated by the builder and ignored by Git |

`prepare_content.py` and `import_source.py` were one-time migration helpers requiring Beautiful Soup. They are unnecessary for normal editing, previewing or publishing. Do not rerun them over edited content.

## Verification

`python scripts/check.py` verifies current page structure, local links/assets, image alternative text, one primary heading per page and titled embeds. This is the normal publishing check and allows intentional updates to lab facts.

`python scripts/check.py --source-audit` additionally compares text and embed counts with the original migration snapshot. It is for auditing the initial migration; expected failures after intentional wording changes do not mean your updated site is broken. The publishing workflow does not run this optional audit.

Browser checks covered desktop/mobile layouts, all 13 pages fitting the phone width, mobile menu navigation, and publication filtering with matching and empty results. External profile links and Drive playback are outside the local link check.
