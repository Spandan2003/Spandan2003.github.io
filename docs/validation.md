# Validation and review evidence

## Choose checks by change

| Change | Appropriate verification |
| --- | --- |
| Developer docs only | Links/paths/commands review and git diff --check |
| Build exclusions, dependencies, routing, Liquid, or content schema | Real Jekyll build + doctor, then check_site.py |
| Content, links, metadata, or figures | Build, check_site.py, inspect affected pages; external checks when links change |
| Shared CSS, navigation, theme, filters, or citation interaction | Build, check_site.py, browser_qa.py, visual desktop/mobile review |
| Accessibility finding | Targeted browser/axe verification of affected components after the fix |

Do not rerun expensive browser suites for unrelated documentation-only changes once the relevant checks pass. Never claim a test passed if the environment prevented it.

## Content and generated-output checks

```sh
python -m pip install -r scripts/requirements.txt
python scripts/check_site.py
python scripts/check_site.py --external
```

Run after a real build. The script validates required work fields, domain values, route uniqueness, publication records, one H1 per generated page, titles/descriptions/canonicals, duplicate IDs, image alternatives/dimensions, href/src targets/fragments, required routes/assets, and selected privacy/placeholder boundaries.

External checks distinguish 404/410 failures from hosts that block or cannot answer automated requests. Results go to .local-review/external-links.json. A blocked host is not proof that a link is broken.

Developer instructions and docs must stay out of the generated website:

```powershell
Test-Path _site/AGENTS.md
Test-Path _site/docs
```

Both should print False. Their source files are intentionally committed to the repository; they are not confidential files.

## Browser suite

```sh
python scripts/browser_qa.py
```

Requires Playwright from scripts/requirements.txt. Windows uses installed Chrome/Edge by default. Other systems can install Playwright Chromium with `python -m playwright install chromium`. Override the executable with PORTFOLIO_BROWSER when needed.

For the optional workspace-local Python installation:

```powershell
python -u -X utf8 -c "import sys,pathlib,runpy; sys.path.insert(0,str(pathlib.Path('.local-tools/python').resolve())); runpy.run_path('scripts/browser_qa.py',run_name='__main__')"
```

The suite starts its own temporary local HTTP server and closes it afterward. It checks 17 routes at five widths in both themes (170 page checks with the current route list), horizontal overflow, HTTP responses, headings, theme behavior, mobile menu/focus, filters/status, citation fallback, the keyboard skip link, and JavaScript-free rendering. Console errors and request failures are recorded.

Screenshots and browser-report.json go to ignored .local-review/. Review both the first screen and full page. Do not commit generated screenshots or private review reports unless the user explicitly changes this policy.

## Other checks

- `git diff --check`: changed-file whitespace.
- `node --check assets/js/appearance.js` and `node --check assets/js/portfolio.js`: JavaScript syntax, when Node is available.
- Lighthouse CLI: homepage performance, accessibility, best practices, and SEO. Use desktop and mobile configurations against the local build, and record actual settings/results.
- axe-core: automated WCAG-tagged checks on representative routes in both themes and sizes. It supplements keyboard/visual review rather than proving complete conformance.

Lighthouse/axe were installed as temporary QA tools during the redesign, not application dependencies. A future agent should use available tools or install them only when relevant, rather than search the repository for an npm application.

## Recorded redesign baseline

On December 1, 2026, the redesign passed the Jekyll build/doctor and content/internal-link/public-output checks. Browser verification passed 170 responsive/theme checks with no JavaScript errors or failed requests. A separate normal clipboard-copy check and 36 axe scans passed, with zero reported violations.

Lighthouse 12.8.2 measured desktop Performance 100 and mobile Performance 97; Accessibility, Best Practices, and SEO were 100 in both configurations. These are historical local measurements, not guaranteed future scores. Of 17 unique external URLs, 16 responded successfully; LinkedIn blocked automated access with HTTP 999.

Detailed local artifacts may exist in .local-review/: qa-summary.md, owner-review.md, build-log.txt, browser-report.json, axe-report.json, external-links.json, Lighthouse HTML/JSON reports, baseline screenshots, redesigned home screenshots, and case-study/project screenshots. They are ignored, excluded from Jekyll, and optional on other checkouts. Do not recreate private editorial notes inside committed documentation.
