# Build, preview, Git, and publication

## Standard Ruby environment

Use Ruby 3.2 or 3.3 and Bundler 2.5.23. Windows RubyInstaller requires DevKit/MSYS2 for native Jekyll dependencies.

```sh
gem install bundler -v 2.5.23
bundle _2.5.23_ install
bundle _2.5.23_ exec jekyll serve --livereload
```

Preview: http://127.0.0.1:4000/. Production checks:

```sh
bundle _2.5.23_ exec jekyll build --trace
bundle _2.5.23_ exec jekyll doctor
```

The Gemfile explicitly includes kramdown-parser-gfm because `kramdown.input: GFM` requires it. Use the lockfile rather than opportunistically upgrading dependencies during unrelated edits. There is no npm install/build step for the application.

## This Windows Google Drive checkout

The H: Google Drive virtual filesystem is not directly mounted by WSL. The tested workaround is:

```powershell
python scripts/build_wsl.py
python -m http.server 4000 --bind 127.0.0.1 --directory _site
```

Stop the preview with Ctrl+C. The build helper:

1. Reads tracked and nonignored untracked paths with Git; no commit, checkout, or push.
2. Copies public project source into a temporary ZIP, skipping DOCX/environment files.
3. Uses Ubuntu-24.04 in WSL, with Ruby/build tools/zip/unzip installed.
4. Caches Bundler under the WSL user's `~/.cache/spandan-portfolio/gems` and dependencies under `~/.cache/spandan-portfolio/bundle`.
5. Runs the real Jekyll build and doctor, resolves Linux/Windows lockfile platforms, and returns _site and Gemfile.lock to the checkout.
6. Writes a build log to ignored `.local-review/build-log.txt`.

The helper replaces only its generated `_site/` directory after checking its resolved path. Do not store hand-authored files there.

On this machine, Python development tools may be installed under ignored `.local-tools/python/`. That folder is optional and is not required on a fresh checkout. Normal Python dependency installation is documented in [validation.md](validation.md).

### Known Windows pitfalls

- Separate /CV/ and /cv/ output directories collide. Keep the existing uppercase route.
- A standalone portable Ruby without DevKit cannot compile eventmachine/http_parser dependencies. Use the WSL helper or a complete RubyInstaller+DevKit installation.
- Passing a shell script to WSL with Windows text-mode stdin turns LF into CRLF. The helper deliberately sends UTF-8 bytes.
- Pass Windows paths to wslpath with forward slashes. The helper uses Path.as_posix().
- Source files use LF through .gitattributes.
- In a restricted agent sandbox, writes to this virtual drive or Git metadata may need native tool escalation. Follow the tool's permission mechanism; do not work around denials.

## Git workflow and local review

Inspect status before changing branches or staging. Preserve unrelated user work. Use a task branch when practical and follow the user's explicit commit/merge request. Stage only reviewed project source; check staged names/statistics and exclusions before committing.

Merging into local main updates the local checkout only. It does not update GitHub or the public website. A build can be previewed from any branch; merging is not required to view it locally.

Commit/merge permission does not imply push/deployment permission. After an authorized local merge, verify branch, log, and clean status. Keep the task branch unless the user requests deletion. Do not force-push or rewrite history.

## GitHub Pages

This remains a Jekyll user site at https://spandan2003.github.io with empty baseurl. No new Actions deployment workflow was introduced. Preserve the repository's configured Pages source and verify actual GitHub settings when publication is requested; source files alone do not prove remote Pages settings.

Never run legacy bin/deploy. It can delete/recreate deployment branches, remove source files in a deployment branch, and force-push. It is retained historical source, not the supported workflow.

When the owner explicitly authorizes publication, use their chosen normal Git/Pages workflow and inspect its result. No publication has been authorized by these documents.
