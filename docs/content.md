# Content editing and publication boundaries

## Canonical sources

| Content | Edit |
| --- | --- |
| Name, affiliation, expected graduation, intro, email/social links, portrait, CV setting, update month | `_data/profile.yml` |
| Header navigation | `_data/navigation.yml` |
| Research/project metadata and full case-study body | `_work/*.md` |
| Papers, authors, venues, status, links, BibTeX | `_data/publications.yml` |
| Research/industry timeline | `_data/experience.yml` |
| Recent updates, manually newest first | `_data/news.yml` |
| Research-direction editorial blocks | `_data/directions.yml` |
| Earlier-project summaries and artifact links | `_data/archive.yml` |
| Education summary | `_includes/education.html` |
| About/coursework prose | `_pages/about.md`, `_pages/courses.md` |

Do not edit the old `_data/projects.yml`, `_data/research.yml`, or `_news/` to change the current site. Do not copy project summaries into index templates.

## Work record schema

Copy an existing `_work/*.md` file and retain the YAML front matter delimiter. Current records use JSON-style scalar/array values inside valid YAML.

| Fields | Meaning |
| --- | --- |
| `slug`, `title`, `permalink` | Stable identity, display title, one canonical trailing-slash URL |
| `summary`, `evidence` | Card/detail abstract and concise supported result or technical focus |
| `category`, `domain`, `status` | Display category, filter value, honest publication/development status |
| `affiliation`, `dates`, `role` | Context and contribution attribution |
| `featured`, `priority` | Boolean homepage selection and integer ordering |
| `index_title`, `index_url` | Breadcrumb/back-link destination |
| `diagram`, `diagram_alt`, `caption` | Schematic variant, meaningful alternative, context/source |
| `links` | Array of `{label, url}`; use an empty array when no resource is public |
| `sections` | Array of `{id, title}` matching Markdown H2 anchors |

Allowed domains: `time-series`, `llm`, `systems`, `applied`.
Existing diagram keys: `sequence`, `nf4`, `reliability`, `curriculum`, `decision`, `curiosity`, `timing`, `retrieval`.

A good body explains the problem, approach, personal contribution, and evaluation/limitations when evidence is available. Use research questions and ongoing status when results are unavailable. Do not invent metrics, code URLs, or charts to fill a section.

Homepage selection uses `featured: true` then `priority`. Research indexes group canonical records by domain; the project index renders all work, with optional client-side filters. An item listed in several places must still link to its single permalink.

Work cards display the first two resource links (for example, Paper and Code); detail pages display the full link group. Keep the original collaborative repository as the code destination when it is the canonical source, and distinguish the team implementation from personal contributions.

Keep unapproved drafts outside the public repository. This project has no separate approval workflow or protected draft collection; a new ordinary work record can appear in indexes immediately.

## Publications

Each publication requires `id`, `title`, full `authors`, `venue`, `year`, `type`, verified `url`, and `bibtex`. Optional `code` and `case_study` links appear only when present.

Current type strings used by the publication-page grouping are `Industry Track`, `Workshop`, and `Preprint`. If adding another type, update the page grouping deliberately. IDs must be unique. Preserve exact official author order/spelling and distinguish preprints, workshop papers, conference papers, and non-publication projects.

Prefer official proceedings/manuscripts over stale summaries. Keep detector metrics separate from response-generation metrics, percentages separate from percentage-point changes, and measured outcomes separate from projections.

## CV, contact, and figures

A blank `profile.cv_pdf` intentionally produces a request-by-email action. Only set a PDF path after the owner approves a public version and its contact details. Never export a private master resume as the public CV. When a public PDF is configured, the homepage download action and CV-page inline preview use that same path. Keep the direct PDF fallback link for browsers without embedded PDF support. Preserve the established /CV/ page and old asset URLs unless migration is explicitly authorized.

Keep degree/role/status text explicit; do not automatically mark a degree completed based on the date. Confirm changes to durable contact information.

Use original/approved portraits and diagrams. Schematic signals are illustrative, not experimental data. Measured charts need source, environment, baseline, metric/unit, and readable axes. Retain collaborator attribution and licenses.

## Private information

Private resumes, editorial registers, research permissions, benchmark drafts, employer logs/code, participant data, phone numbers, financial details, and credentials must not be introduced to tracked content or public output.

Private local review notes may exist in ignored `.local-review/`. They are optional local context, never public content and never something to copy into docs. Existing tracked public assets may contain historical information; do not silently rewrite or delete them while performing an unrelated task. Flag relevant issues to the owner.

After an approved content update, maintain `profile.updated` and run the appropriate checks in [validation.md](validation.md).
