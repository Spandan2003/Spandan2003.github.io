# Agent entry point

This repository is Spandan Anaokar's static personal research and engineering portfolio, hosted on GitHub Pages. Read this file first; then open only the task-relevant document below. The current application is custom Jekyll, not the old al-folio frontend.

## Read by task

| Task | Start here | Main source |
| --- | --- | --- |
| Understand architecture, routes, or migration | [docs/architecture.md](docs/architecture.md) | `_config.yml`, `_layouts/`, `_pages/` |
| Update profile, research, publications, experience, or news | [docs/content.md](docs/content.md) | `_data/`, `_work/` |
| Change appearance or interactions | [docs/architecture.md](docs/architecture.md) | `assets/css/portfolio.css`, `assets/js/appearance.js`, `assets/js/portfolio.js` |
| Build, preview, troubleshoot Windows/WSL, or prepare publication | [docs/development.md](docs/development.md) | `Gemfile.lock`, `scripts/build_wsl.py` |
| Choose checks or locate screenshots/results | [docs/validation.md](docs/validation.md) | `scripts/check_site.py`, `scripts/browser_qa.py` |

[README.md](README.md) is the human-facing quick start. These documents describe the implementation; source files remain authoritative.

## Working rules

- Check `git status --short` and the current branch before editing. Preserve unrelated changes. Follow the user's current instructions about branches, commits, and merges.
- Keep Jekyll/GitHub Pages compatibility, the existing user-site domain, and an empty `baseurl`. No backend, server routes, API keys, or frontend framework are needed.
- Edit each case study in its canonical `_work/*.md` record. Cards, indexes, and detail headers derive from it; do not create duplicate project descriptions in page templates.
- Profile/news/publications/experience belong in their respective `_data/*.yml` files. Do not update the unused legacy data files.
- Preserve existing valid asset/report URLs and `/CV/` capitalization. Separate `/CV/` and `/cv/` outputs collide on Windows.
- Do not infer graduation, employment, publication status, project completion, or performance from the calendar or a planned task. Use confirmed facts; keep team outcomes separate from personal contributions.
- Only publish approved public content. Never copy private resumes, editorial notes, employer material, participant records, credentials, or unapproved research details into tracked files or public assets.
- A blank `cv_pdf` in `_data/profile.yml` intentionally disables download promotion. Do not substitute a private master document or enable the old PDF without approval.
- Keep core content usable without JavaScript. Maintain visible keyboard focus, semantic headings, alt text, reduced-motion support, readable contrast, and labeled schematic versus measured figures.
- Run checks appropriate to the change; see the validation guide. Update these documents when architecture, commands, routes, or content ownership changes.
- Do not push or deploy without explicit user authorization. A local commit/merge does not authorize a push. Never run legacy `bin/deploy`: it rewrites branches and force-pushes.

## Avoid unnecessary discovery

Do not recursively read the repository or bulk-scan assets to orient yourself. Use the task table above. `_site/`, `vendor/`, and `.local-tools/` are generated/dependency material. `.local-review/` contains optional private local review artifacts, not canonical application source; consult it only when relevant and never commit it.

Legacy `_sass/`, old theme JavaScript/includes/layouts, `_data/projects.yml`, `_data/research.yml`, `_projects/`, `_posts/`, and `_news/` are retained historical source. The new site does not use their content as its source of truth.

## Fast local preview

An existing build can be served from the repository root:

```powershell
python -m http.server 4000 --bind 127.0.0.1 --directory _site
```

Open http://127.0.0.1:4000/. To rebuild this Windows Google Drive checkout, run `python scripts/build_wsl.py`. For ordinary Ruby environments use the Bundler commands in [docs/development.md](docs/development.md).
