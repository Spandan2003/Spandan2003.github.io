"""Build this Google Drive checkout using WSL without mounting the virtual H: drive.
Windows usage: python scripts/build_wsl.py
Prerequisites in Ubuntu-24.04: ruby-full, build-essential, zip, unzip.
Build dependencies are cached in the WSL user's home; source and output use temporary folders.
No Git writes, pushes, or deployments.
"""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
if os.name != "nt":
    raise SystemExit("This helper is for Windows. On Linux/macOS use bundle exec jekyll build.")
temp = Path(tempfile.mkdtemp(prefix="spandan-portfolio-"))
names = subprocess.check_output(["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=ROOT).decode("utf-8").split("\0")
with zipfile.ZipFile(temp / "source.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for name in names:
        if not name:
            continue
        path = ROOT / name
        if path.is_file() and path.suffix.lower() not in {".docx", ".env"}:
            archive.write(path, name)
prefix = ["wsl", "--cd", "/tmp", "-d", "Ubuntu-24.04", "--"]
linux_temp = subprocess.check_output(prefix + ["wslpath", "-u", temp.as_posix()], text=True).strip()
script = """set -eu
export GEM_HOME="$HOME/.cache/spandan-portfolio/gems"
export PATH="$GEM_HOME/bin:$PATH"
if ! gem list -i bundler -v 2.5.23 >/dev/null; then
  gem install bundler -v 2.5.23 --no-document
fi
build_dir=$(mktemp -d /tmp/spandan-portfolio.XXXXXX)
unzip -q "$1/source.zip" -d "$build_dir"
cd "$build_dir"
ruby --version
bundle _2.5.23_ config set --local path "$HOME/.cache/spandan-portfolio/bundle"
bundle _2.5.23_ install --jobs 4 --retry 2
bundle _2.5.23_ exec jekyll build --trace
bundle _2.5.23_ exec jekyll doctor
bundle _2.5.23_ lock --add-platform x86_64-linux x64-mingw-ucrt
cp Gemfile.lock "$1/Gemfile.lock"
cd _site
zip -q -r "$1/site.zip" .
"""
process = subprocess.run(prefix + ["bash", "-s", "--", linux_temp], input=script.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
review = ROOT / ".local-review"
review.mkdir(exist_ok=True)
(review / "build-log.txt").write_text(process.stdout.decode("utf-8", errors="replace"), encoding="utf-8")
print(process.stdout.decode("utf-8", errors="replace"))
if process.returncode:
    raise SystemExit(process.returncode)
site = (ROOT / "_site").resolve()
if site.parent != ROOT.resolve() or site.name != "_site":
    raise SystemExit("Unexpected build output path")
# _site is a generated, ignored directory, never a source directory.
if site.exists():
    shutil.rmtree(site)
site.mkdir()
with zipfile.ZipFile(temp / "site.zip") as output:
    for member in output.infolist():
        target = (site / member.filename).resolve()
        if not target.is_relative_to(site):
            raise SystemExit("Unsafe build archive path")
    output.extractall(site)
shutil.copyfile(temp / "Gemfile.lock", ROOT / "Gemfile.lock")
print(f"Built and validated with Jekyll. Output: {site}")
