"""Validate canonical content, generated HTML, routes, and public-output boundaries.
Usage: python scripts/check_site.py [--external]
Requires PyYAML for source validation; generated-HTML checks use the standard library.
"""
from __future__ import annotations
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote, urljoin
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"
errors = []
def check(condition, message):
    if not condition:
        errors.append(message)

required = {"slug", "title", "summary", "category", "domain", "status", "affiliation",
            "dates", "role", "diagram", "diagram_alt", "caption", "evidence",
            "links", "index_url", "index_title", "featured", "priority", "sections", "permalink"}
routes = []
for source in sorted((ROOT / "_work").glob("*.md")):
    raw = source.read_text(encoding="utf-8")
    meta = yaml.safe_load(raw.split("---", 2)[1])
    check(required <= meta.keys(), f"{source.name}: missing fields {required - meta.keys()}")
    check(meta["domain"] in {"time-series", "llm", "systems", "applied"}, f"{source.name}: invalid domain")
    check(isinstance(meta["featured"], bool), f"{source.name}: featured must be boolean")
    check(isinstance(meta["priority"], int), f"{source.name}: priority must be integer")
    check(meta["permalink"].endswith("/") and meta["permalink"].startswith("/"), f"{source.name}: invalid permalink")
    routes.append(meta["permalink"].lower())
    for link in meta["links"]:
        check(bool(link.get("label")) and bool(link.get("url")), f"{source.name}: incomplete resource link")
    for section in meta["sections"]:
        check(bool(section.get("id")) and bool(section.get("title")), f"{source.name}: incomplete table of contents")
check(len(routes) == len(set(routes)), "Duplicate case-study routes")
papers = yaml.safe_load((ROOT / "_data/publications.yml").read_text(encoding="utf-8"))
check(len({p["id"] for p in papers}) == len(papers), "Duplicate publication IDs")
for paper in papers:
    check(all(paper.get(k) for k in ("title", "authors", "venue", "year", "type", "url", "bibtex")), f"Publication {paper.get('id')}: incomplete metadata")
    check("Spandan Anaokar" in paper["authors"], f"{paper['id']}: missing author")
    check(paper["url"].startswith("https://"), f"{paper['id']}: invalid paper URL")

class Document(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.ids, self.links, self.images = path, [], [], []
        self.h1, self.title, self.description, self.canonical, self.redirect = 0, False, False, None, False
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self.title = True
        if tag == "meta" and a.get("name") == "description":
            self.description = bool(a.get("content"))
        if tag == "meta" and a.get("http-equiv", "").lower() == "refresh":
            self.redirect = True
            target = a.get("content", "").split("url=", 1)
            if len(target) == 2:
                self.links.append(target[1])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag == "img":
            check("alt" in a, f"{self.path}: image missing alt")
            check("width" in a and "height" in a, f"{self.path}: image missing dimensions")
        if tag in {"a", "link"} and "href" in a:
            self.links.append(a["href"])
        if tag in {"img", "script", "video", "source", "iframe"} and "src" in a:
            self.links.append(a["src"])

check(SITE.is_dir(), "No _site output. Run bundle exec jekyll build first.")
documents = {p: Document(p) for p in SITE.rglob("*.html") if not p.name.startswith("google")}
check(bool(documents), "No generated HTML found")
folded = [str(p.relative_to(SITE)).lower() for p in documents]
check(len(folded) == len(set(folded)), "Case-insensitive output route collision")
external = set()
for path, doc in documents.items():
    relative = "/" + path.relative_to(SITE).as_posix()
    check(doc.h1 == 1, f"{relative}: expected one H1, found {doc.h1}")
    check(doc.title, f"{relative}: missing title")
    check(doc.redirect or doc.description, f"{relative}: missing description")
    check(bool(doc.canonical) and doc.canonical.startswith("https://spandan2003.github.io/"), f"{relative}: invalid canonical URL")
    duplicates = [key for key, count in Counter(doc.ids).items() if count > 1]
    check(not duplicates, f"{relative}: duplicate IDs {duplicates}")
    text = path.read_text(encoding="utf-8")
    for banned in ("MASTER RESUME", "EDITOR NOTE", "FACT-CHECK / INTERVIEW", "G-XXXXXXXXX", "googletagmanager.com", "disqus.com", "project 1", "a post with comments"):
        check(banned not in text, f"{relative}: disallowed public content: {banned}")
    for href in doc.links:
        check(bool(href) and href != "#", f"{relative}: empty link")
        parts = urlsplit(href)
        if parts.scheme in {"mailto", "tel", "data"}:
            continue
        if parts.scheme in {"http", "https"} and parts.netloc != "spandan2003.github.io":
            external.add(href)
            continue
        resolved = urlsplit(urljoin("https://spandan2003.github.io" + relative, href))
        destination = SITE / unquote(resolved.path).lstrip("/")
        if destination.is_dir():
            destination = destination / "index.html"
        check(destination.exists(), f"{relative}: missing target {href}")
        if resolved.fragment and destination in documents:
            check(unquote(resolved.fragment) in documents[destination].ids, f"{relative}: missing fragment {href}")
for p in SITE.rglob("*"):
    if not p.is_file():
        continue
    rel = p.relative_to(SITE).as_posix()
    check(not any(part in {".local-review", ".local-tools", ".git", "scripts"} for part in p.relative_to(SITE).parts), f"Private/tooling directory in public output: {rel}")
    check(p.suffix.lower() not in {".docx", ".env", ".py", ".rb"}, f"Private/source file in output: {rel}")
    check("Master_Resume" not in p.name and "Bullet_Bank" not in p.name, f"Private resume in output: {rel}")
for url in ("/", "/research/", "/publications/", "/projects/", "/experience/", "/about/", "/CV/", "/work/", "/courses/"):
    check((SITE / url.lstrip("/") / "index.html").exists(), f"Required route missing: {url}")
for path in ("CV.pdf", "assets/pdf/research/chatbot.pdf", "assets/pdf/research/noiseinject.pdf", "assets/pdf/research/automation_report.pdf", "assets/pdf/project/PH567.pdf", "404.html", "sitemap.xml", "robots.txt"):
    check((SITE / path).is_file(), f"Preserved or required asset missing: {path}")
print(f"Checked {len(routes)} case studies, {len(papers)} publications, {len(documents)} HTML pages, and {len(external)} external URLs.")
if argparse.ArgumentParser().parse_known_args()[1] and "--external" in __import__("sys").argv:
    def probe(url):
        try:
            with urlopen(Request(url, headers={"User-Agent": "PortfolioLinkCheck/1.0"}), timeout=15) as r:
                return {"url": url, "status": r.status, "state": "reachable"}
        except HTTPError as exc:
            return {"url": url, "status": exc.code, "state": "broken" if exc.code in {404, 410} else "unreachable"}
        except Exception as exc:
            return {"url": url, "state": "unreachable", "reason": type(exc).__name__}
    results = list(ThreadPoolExecutor(max_workers=6).map(probe, sorted(external)))
    review = ROOT / ".local-review"
    review.mkdir(exist_ok=True)
    (review / "external-links.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    for result in results:
        if result["state"] != "reachable":
            print(f"{result['state']}: {result['url']} ({result.get('status', result.get('reason'))})")
    print(Counter(r["state"] for r in results))
if errors:
    print("\n".join(errors))
    raise SystemExit(1)
print("Content, internal links, HTML structure, preserved assets, and public-output checks passed.")
