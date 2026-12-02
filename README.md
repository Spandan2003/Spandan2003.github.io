# Spandan Anaokar · research & engineering portfolio

A static, responsive Jekyll portfolio for [spandan2003.github.io](https://spandan2003.github.io/). No backend, frontend framework, external fonts, tracking, or client API keys. The original al-folio MIT license is retained in LICENSE.

## Project documentation

Agents should start with [AGENTS.md](AGENTS.md). Focused references cover [architecture](docs/architecture.md), [content editing](docs/content.md), [development and Git workflow](docs/development.md), and [validation](docs/validation.md). These developer documents are committed source but are excluded from the generated website.

## Preview and build

Use Ruby 3.2 or 3.3 with Bundler. Windows RubyInstaller needs its DevKit for Jekyll's native dependencies.

```sh
gem install bundler -v 2.5.23
bundle _2.5.23_ install
bundle _2.5.23_ exec jekyll serve --livereload
```

Open http://127.0.0.1:4000/. For a production build:

```sh
bundle _2.5.23_ exec jekyll build --trace
bundle _2.5.23_ exec jekyll doctor
```

For this Windows Google Drive checkout, the tested alternative is:

```powershell
python scripts/build_wsl.py
python -m http.server 4000 --bind 127.0.0.1 --directory _site
```

The helper uses Ubuntu-24.04 in WSL (Ruby, build-essential, zip, unzip), copies source into a temporary build directory, and copies the generated output back to ignored `_site/`. It avoids trying to mount Google Drive in WSL. Gems are cached under the WSL user's `~/.cache/spandan-portfolio/`. It performs no Git mutations or deployment. Stop the preview with Ctrl+C.

## Content model

- `_data/profile.yml`: affiliation, expected graduation, contact links, portrait, CV setting, content-update date.
- `_work/*.md`: the single canonical record for each research/project case study. Front matter drives home cards, indexes, and detail-page headers. The Markdown body holds the full explanation.
- `_data/publications.yml`: exact author lists, publication status, venue, resource links, and BibTeX.
- `_data/experience.yml`, `_data/news.yml`, `_data/directions.yml`: timeline, updates, research interests.
- `_data/archive.yml`: older project descriptions and retained artifacts.
- `_includes/` and `_layouts/`: reusable templates.
- `assets/css/portfolio.css`: typography, color tokens, themes, layouts, breakpoints.
- `assets/js/appearance.js`: first-paint theme selection; `portfolio.js`: navigation, theme control, filters, citation copying.

The older theme's unused sources are retained for history, but the new layouts do not load Bootstrap, jQuery, analytics, Disqus, web fonts, or the old theme styles. The legacy Sass entry point is excluded from builds.

### Add or update a case study

Copy an existing `_work/*.md` file. Give it a unique `slug` and `permalink`. Required fields are checked by `scripts/check_site.py`. Use `featured: true` and `priority` to place it on the homepage. Supported domains: `time-series`, `llm`, `systems`, `applied`. One canonical permalink is used everywhere, even when a project appears in several indexes.

Add sections as Markdown H2 headings and keep the `sections` table-of-contents IDs consistent. Use supported diagram names from `_includes/diagram.html`, or add an accessible original SVG with a caption and text alternative. Label conceptual illustrations; measured plots must include axes, units, setup, and a public source. Keep private drafts outside this public repository, for example in locally ignored `.local-review/`.

### Add a paper or update news

Add one record to the corresponding `_data/*.yml` file. Publication records require the official author order, precise venue/status, a verified URL, and BibTeX. Do not list a course project as a publication. News is manually ordered newest first; use substantive updates and confirmed dates.

### Replace the CV or portrait

Only use an approved public CV with contact details reviewed for disclosure. Place it at a stable PDF URL and set `cv_pdf` in `_data/profile.yml`. A blank value suppresses download buttons and the inline preview, providing an email request instead. The current public CV is served from `/CV.pdf`; the homepage download and CV-page preview use the same configured asset.

The existing public portrait is preserved, with a 640px WebP derivative used by the new layouts. Set `portrait` to change it. Keep dimensions and descriptive alt text.

### Routes and migration

| Existing URL | Result |
| --- | --- |
| `/` | Redesigned homepage |
| `/projects/` | Curated work index plus earlier-project archive |
| `/CV/` | Current CV/contact landing page |
| `/CV.pdf` | Owner-updated public PDF, used by the preview and download links |
| `/work/` | Static redirect with a fallback link to `/experience/` |
| `/courses/` | Curated coursework page |
| `/blog/` | Useful links to research, publications, and projects |
| `/news/news_list/` | Static redirect to homepage news |
| Existing `/assets/pdf/`, images, videos, and slides | Paths retained |

`/CV/` remains uppercase to preserve its established URL and avoid a `/cv/` output collision on Windows. New sections use `/research/`, `/publications/`, `/experience/`, `/about/`, and canonical case-study paths. Template/example posts are excluded from the public build. The Google verification file and original favicon remain available.

## Validation

```sh
python -m pip install -r scripts/requirements.txt
python scripts/check_site.py
python scripts/check_site.py --external
python scripts/browser_qa.py
```

The first check validates required content fields, generated HTML structure, local links/fragments, output route collisions, required assets, and public-output boundaries. External-link checks report HTTP errors separately from inaccessible hosts; results are written to ignored `.local-review/external-links.json`.

Browser QA uses installed Chrome/Edge on Windows, or Playwright Chromium on other systems (`python -m playwright install chromium`). Set `PORTFOLIO_BROWSER` to override the executable. It checks the primary pages and case studies at 360, 390, 768, 1024, and 1440px in both themes, then tests interactions and JavaScript-free rendering. Screenshots and reports go to `.local-review/`, excluded from Git and Jekyll.

## GitHub Pages

The site retains a Pages-compatible Jekyll 3.10 build and the existing user-site URL, with an empty `baseurl`. Only the supported sitemap plugin is required; there is no new Actions deployment workflow or hosting-setting change.

Review locally before publishing. After approval, use the repository's configured Pages source branch and normal Git review process. The legacy `bin/deploy` script force-pushes and rewrites branches; it is retained as legacy source and is not part of this workflow.

Source-control ignore rules and Jekyll output exclusions are separate protections. Never place private resumes, reports, credentials, or review notes in public assets or commit them to this repository.
