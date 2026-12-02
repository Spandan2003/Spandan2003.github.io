# Architecture and file ownership

## Stack and design

The site is a static Jekyll 3.10 application with Liquid templates, Kramdown/GFM Markdown, plain CSS, vanilla JavaScript, and the supported jekyll-sitemap plugin. Ruby dependencies are declared in Gemfile and resolved in Gemfile.lock. There is no npm application, frontend bundling step, database, backend, or runtime API dependency.

The visual system uses a restrained academic/editorial layout: an approximately 1120px shell, a compact profile hero with the existing portrait, diagram-led work cards, publication rows, and a timeline. System fonts avoid remote font requests. Light/dark tokens live at the top of `assets/css/portfolio.css`; layout rules and media queries follow. Important breakpoints are 1100, 800, and 560px. Tests cover 360, 390, 768, 1024, and 1440px.

The original al-folio MIT license is retained in LICENSE. Old theme sources and useful public assets remain in the repository. They are not an invitation to restore Bootstrap, MDB, jQuery, remote fonts, MathJax, tracking, or the old theme's JavaScript stack.

## Rendering flow

1. `_config.yml` enables `_pages/`, the output-enabled `work` collection, its default case-study layout, Markdown, and sitemap generation.
2. `_layouts/default.html` supplies the HTML document, head, header, main region, and footer.
3. `_layouts/home.html` assembles profile, featured work, research directions, publications, experience, education, and news.
4. `_layouts/page.html` wraps ordinary index/content pages.
5. `_layouts/case-study.html` renders a work record's metadata, conceptual figure, Markdown body, resource links, and section navigation.
6. `_layouts/redirect.html` supplies static compatibility redirects with native fallback links.
7. Jekyll writes `_site/`; this folder is ignored and is never canonical source.

## Shared components

| File | Responsibility |
| --- | --- |
| `_includes/head.html` | Titles, descriptions, canonical/Open Graph metadata, Person JSON-LD on home, assets |
| `_includes/header.html` | Wordmark, navigation, mobile menu, theme button |
| `_includes/footer.html` | Contact/social links and manually maintained content-update date |
| `_includes/work-card.html` | Cards rendered from canonical work metadata |
| `_includes/diagram.html` | Original inline SVG schematic variants |
| `_includes/publication.html` | Publication authors, resource links, native BibTeX details/copy fallback |
| `_includes/education.html` | Shared education summary |
| `assets/js/appearance.js` | Synchronous first-paint theme selection from local storage/OS preference |
| `assets/js/portfolio.js` | Theme persistence, mobile menu, filters/status, citation copying |

Interactive controls are progressively enhanced: navigation/content/citations remain usable without JavaScript. Theme storage errors are handled. Escape closes the mobile menu and restores focus. Filter buttons expose pressed states and a live status. Clipboard errors expose selectable BibTeX.

## Routes and sources

| URL | Source |
| --- | --- |
| `/` | `_pages/home.md` + home layout |
| `/research/` | `_pages/research.html` |
| `/publications/` | `_pages/publications.html` |
| `/projects/` | `_pages/projects.md`; canonical work plus archive |
| `/experience/` | `_pages/experience.html` |
| `/about/` | `_pages/about.md` |
| `/CV/` | `_pages/CV.md`; intentionally uppercase |
| `/courses/` | `_pages/courses.md` |
| `/work/` | `_pages/work.md`; redirects to experience |
| `/blog/` | `blog/index.html`; useful work links, not an empty blog |
| `/news/news_list/` | `_pages/legacy-news.html`; redirects to home news |
| `/dropdown/` | `_pages/dropdown.md`; redirects to research |
| `/404.html` | `404.html` |
| `/sitemap.xml` | jekyll-sitemap |
| `/robots.txt` | `robots.txt` |

Case-study permalinks are explicit front matter, not inferred from folder names:

- Research: `h-netts`, `mica`, `halludetect`, `timing-matters` under `/research/<slug>/`.
- Projects: `qpeedle`, `decision-focused-forecasting`, `semantic-rnd`, `playlist-recommendation` under `/projects/<slug>/`.

Each source is `_work/<slug>.md`. An item may appear on multiple indexes, but it has one canonical detail URL.

## Assets and output boundaries

- `assets/img/portrait.webp` is a 640px derivative of the existing public `prof_pic.jpg`; the original remains available.
- Existing `assets/pdf/`, project/research images, videos, slides, `CV.pdf`, favicon.ico, and Google verification file retain their paths.
- Root CV.pdf is the owner-updated public CV; profile.cv_pdf controls its download promotion and native inline preview on /CV/.
- Old `assets/css/main.scss` is excluded from builds. New styling uses portfolio.css.
- Developer docs, AGENTS.md, README, scripts, dependencies, private review/tool folders, and legacy example collections are excluded through `_config.yml`.
- Git ignore rules and Jekyll exclusions are separate controls. Check both when adding tooling or private material.
