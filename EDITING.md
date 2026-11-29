# How to update the lab website

Edit the files below, save, and commit to GitHub. Once Pages is configured, the workflow publishes changes automatically. Use GitHub's pencil button, VS Code, or another text editor.

**Do not edit `_site/`: it is generated and will be replaced.**

## Find what you want to change

| Information | File to edit | Look for |
| --- | --- | --- |
| Lab name and university | [site.json](site.json) | `name`, `full_name`, `institution` |
| Faculty, Scholar and ResearchGate links | [site.json](site.json) | `profiles` |
| Top menu and research topic links | [site.json](site.json) | `navigation`, `research_topics` |
| Banner photograph, description and caption | [site.json](site.json) | `hero`: `image`, `alt`, `caption`, `position` |
| Research-area thumbnails | [site.json](site.json) | `research_topics`: `image` |
| Homepage news and dated lab announcements | [content/updates.html](content/updates.html) | Copy the commented article example; newest first |
| Welcome, mission, goals and research figure | [content/home.html](content/home.html) | `EDIT` comments, paragraph text and `<figure>` |
| PI biography and research interests | [content/members.html](content/members.html) | `Principal Investigator`, `Biography`, `Research Interests` |
| Student names, roles, interests and photos | [content/members.html](content/members.html) | One `<article class="team-profile">` per person |
| Equipment descriptions and specifications | [content/facilities.html](content/facilities.html) | One `<section class="facility">` per instrument |
| Research vision figure | [content/research.html](content/research.html) | `<img src=...>` |
| Composite projects and videos | [content/research--composites.html](content/research--composites.html) | Project headings, list items and iframes |
| Bio-inspired materials | [content/research--bio-inspired-damage-tolerant-materials.html](content/research--bio-inspired-damage-tolerant-materials.html) | Project text, poster and video |
| Semiconductor research | [content/research--semiconductor-reliability.html](content/research--semiconductor-reliability.html) | Characterization, creep, figures and video |
| Journal and conference papers | [content/publications.html](content/publications.html) | `Journal`, `Conference`, one `<li>` per paper |
| Grants, awards and student honors | [content/honors-and-awards.html](content/honors-and-awards.html) | Section headings and list items |
| Courses and teaching materials | [content/teaching.html](content/teaching.html) | Course names, semesters and links |
| Joining the lab and openings | [content/join.html](content/join.html) | Contact and application information |
| Shared lab resources | [content/resources.html](content/resources.html) | Equipment, publications, software and guides |
| Upcoming and past events | [content/events.html](content/events.html) | Event titles, dates, descriptions and links |
| Page titles | [content/pages.json](content/pages.json) | `title` |
| Colors, fonts, header and spacing | [assets/styles.css](assets/styles.css) | Variables near the top, beginning with `--` |

Search a file for a person's name, paper title or equipment name. Section comments mark content boundaries. The homepage's `{{research_topics}}` and `{{profiles}}` placeholders fill from `site.json`; leave them in place. You may freely rewrite homepage paragraphs and add further sections.

The Team menu item opens `content/members.html`; Awards opens `content/honors-and-awards.html`. Those existing filenames preserve the migrated page addresses. Facilities is linked from Resources.

## Change text

Keep the HTML tags and change what is between them:

```html
<h2>Equipment name</h2>
<p>Updated description of the equipment.</p>
```

`<h2>` is a heading, `<p>` a paragraph, `<strong>` bold, and `<em>` italic. Write `&amp;` for an ampersand and `&lt;` for a less-than sign in text. In JSON, keep double quotes, brackets and commas in place; do not leave a comma after the final item.

## Add or update a member

In `content/members.html`, copy a complete `<article class="team-profile">` into the appropriate role section. Update the name, role, research details, and both image paths. Use the new photo's actual pixel dimensions for `width` and `height`.

Remove the entire article to remove a profile. To add a role group, copy a `<section class="team-group">` and give its heading a unique `id` that matches the section's `aria-labelledby`.

## Replace a photo or figure

1. Add your image to `assets/photos/` (create the folder if needed), using a simple filename such as `jawaad-portrait.jpg`.
2. In the content file, update **both** the image's `src` and its enclosing link's `href` to `{{root}}assets/photos/jawaad-portrait.jpg`.
3. Update `alt` to describe the person or figure.

Keep `{{root}}` exactly as shown; it keeps paths working on research subpages and GitHub project URLs. Existing image filenames are machine-generated; their enclosing member or equipment section identifies them. Clicking a site figure opens the full-resolution original.

## Add a publication

Find the Journal or Conference `<ol>` list in `content/publications.html`, then add a `<li>` inside it:

```html
<li>Author, A., Author, B. (YEAR). Paper title. Journal name, volume, pages.
  <a href="https://doi.org/REPLACE-WITH-REAL-DOI">DOI</a>
</li>
```

Use the real citation and a verified DOI. Insert immediately after `<ol>` for newest-first ordering. Search automatically includes new entries.

## Add a grant or award

In `content/honors-and-awards.html`, add an item using the same tag as its neighbors, usually `<li>` inside the corresponding list. Include the actual title, sponsor, role, amount and dates as appropriate.

## Update a video

Each video has a Google Drive iframe and a direct link in its figcaption. Replace the file ID in **both** URLs; update the iframe title and link text. Confirm that sharing permissions allow your website audience to view it.

```html
<iframe src="https://drive.google.com/file/d/FILE_ID/preview"
        title="Descriptive video title" loading="lazy" allowfullscreen></iframe>
```

For an owned MP4 in the repository, replace the iframe with:

```html
<video controls preload="metadata" style="max-width:100%">
  <source src="{{root}}assets/videos/experiment.mp4" type="video/mp4">
  Your browser cannot play this video.
</video>
```

Large video files can make a Git repository slow to upload/download; keeping them on a suitable public video host is often easier.

## Preview and publish

For local editing, run these in the project folder:

```powershell
python scripts/build.py
python scripts/check.py
python -m http.server 4173 --bind 127.0.0.1 --directory _site
```

Open http://127.0.0.1:4173. If a server is already running, just rebuild and refresh. Review, then commit to `main`.

On GitHub: open a content file, click the pencil, edit, and **Commit changes**. The Actions tab shows the publication result. See [README.md](README.md) for first-time Pages setup.

The normal check accepts intentional content edits. The separate `--source-audit` option only audits the original migration and is expected to report differences after you rewrite original text. It is not part of automatic deployment.

## Change the homepage banner

In `site.json`, set `hero.image` to a real lab image path, update its `alt` and `caption`, and adjust `position` if the subject needs a different crop. The current banner uses the original drop-tower photograph. The full lab name and institution come from shared settings. Use a wide high-resolution photograph when available. Research-area tile images are separate `image` fields under `research_topics`; the original full research-vision figure remains in `content/home.html`.

## Add a homepage update

Edit `content/updates.html`. Remove the paragraph with `class="updates-empty"` when posting your first announcement. Copy the example article from the comment at the top into `updates-grid`, outside the comment, and replace the date and text. For example, the structure is:

```html
<article class="lab-update">
  <h3><time datetime="2026-11-15">November 15, 2026</time></h3>
  <p>Replace this with your actual lab announcement.</p>
</article>
```

The date above is illustrative. Use the announcement's real date. Add an optional `<a href="https://...">Read more</a>` with a real link. Place new articles before older ones. Updates use two columns on desktop and one on phones; the panel scrolls when it fills. The `{{latest_updates}}` placeholder in `content/home.html` controls its position, currently directly before Connect with LIRAM. Rebuild to see edits. No announcements from the reference lab are included.
