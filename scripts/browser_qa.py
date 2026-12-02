"""Browser regression checks and screenshots. Run after the Jekyll build.
pip install -r scripts/requirements.txt
python scripts/browser_qa.py
Uses installed Chrome/Edge, or a Playwright-managed Chromium.
"""
from __future__ import annotations
import functools
import http.server
import json
import os
from pathlib import Path
import threading
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".local-review"
OUT.mkdir(exist_ok=True)
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(ROOT / "_site")))
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{server.server_port}"
routes = ["/", "/research/", "/publications/", "/projects/", "/experience/", "/about/", "/CV/", "/courses/",
          "/research/h-netts/", "/research/mica/", "/research/halludetect/", "/research/timing-matters/",
          "/projects/qpeedle/", "/projects/semantic-rnd/", "/projects/decision-focused-forecasting/",
          "/projects/playlist-recommendation/", "/404.html"]
report = {"pages": [], "console_errors": [], "request_failures": [], "screenshots": []}
try:
    with sync_playwright() as pw:
        executable = os.environ.get("PORTFOLIO_BROWSER")
        if not executable and os.name == "nt":
            executable = next((p for p in [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"] if Path(p).is_file()), None)
        browser = pw.chromium.launch(headless=True, **({"executable_path": executable} if executable else {}))
        for color in ("light", "dark"):
            context = browser.new_context(color_scheme=color, reduced_motion="reduce")
            page = context.new_page()
            page.on("pageerror", lambda exc: report["console_errors"].append(str(exc)))
            page.on("requestfailed", lambda req: report["request_failures"].append({"url":req.url,"failure":req.failure}))
            for width in (360, 390, 768, 1024, 1440):
                page.set_viewport_size({"width":width, "height":1000 if width > 800 else 844})
                for route in routes:
                    response = page.goto(BASE + route, wait_until="networkidle")
                    assert response.status == 200, (route, response.status)
                    assert page.locator("h1").count() == 1, route
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), ("overflow",route,width,color)
                    assert page.locator("html").get_attribute("data-theme") == color, (route,color)
                    report["pages"].append({"route":route,"width":width,"theme":color,"overflow":False})
                    if route == "/" and width in (390,1440):
                        name = f"home-{'mobile' if width == 390 else 'desktop'}-{color}.png"
                        page.screenshot(path=str(OUT / name), full_page=True)
                        page.screenshot(path=str(OUT / name.replace(".png", "-viewport.png")))
                        report["screenshots"].append(name)
                    if route in ("/research/halludetect/", "/projects/") and width in (390,1440) and color == "light":
                        name = ("halludetect" if "halludetect" in route else "projects") + f"-{width}.png"
                        page.screenshot(path=str(OUT / name), full_page=True)
                        report["screenshots"].append(name)
            page.set_viewport_size({"width":390,"height":844})
            page.goto(BASE)
            page.get_by_role("button",name="Menu").click()
            assert page.locator("#primary-nav").is_visible()
            assert page.get_by_role("button",name="Menu").get_attribute("aria-expanded") == "true"
            page.keyboard.press("Escape")
            assert not page.locator("#primary-nav").is_visible()
            assert page.get_by_role("button",name="Menu").evaluate("(el) => el === document.activeElement")
            page.get_by_role("button",name="Switch to").click()
            target = "dark" if color == "light" else "light"
            page.reload()
            assert page.locator("html").get_attribute("data-theme") == target
            page.goto(BASE + "/projects/")
            page.get_by_role("button",name="ML systems",exact=True).click()
            assert page.locator(".work-card:visible").count() == 1
            assert "1 project shown" in page.locator("[data-filter-status]").inner_text()
            # Filtering can bring lazy archive images into view; let those requests finish.
            page.wait_for_load_state("networkidle")
            page.get_by_role("button",name="All work",exact=True).click()
            assert page.locator(".work-card:visible").count() == 8
            page.wait_for_load_state("networkidle")
            page.goto(BASE + "/publications/")
            page.locator("details").first.locator("summary").click()
            page.evaluate("Object.defineProperty(navigator, 'clipboard', {value: {writeText: async () => {throw new Error('blocked')}}})")
            page.locator("[data-copy-citation]").first.click()
            assert "Select and copy" in page.locator(".copy-status").first.inner_text()
            context.close()
        context = browser.new_context(java_script_enabled=False, viewport={"width":390,"height":844})
        page = context.new_page()
        page.goto(BASE + "/projects/")
        assert page.locator(".work-card:visible").count() == 8
        assert page.locator("#primary-nav").is_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        context.close()
        context = browser.new_context(viewport={"width":1440,"height":1000})
        page = context.new_page()
        page.goto(BASE)
        page.keyboard.press("Tab")
        assert page.locator(".skip-link").evaluate("(el) => el === document.activeElement")
        page.keyboard.press("Enter")
        assert page.locator("#main").evaluate("(el) => el === document.activeElement")
        context.close()
        browser.close()
    assert not report["console_errors"], report["console_errors"]
    assert not report["request_failures"], report["request_failures"]
    report["status"] = "passed"
    print(f"Passed {len(report['pages'])} responsive/theme page checks; menu, theme persistence, filters, citation fallback, keyboard skip link, and no-JavaScript checks.")
finally:
    server.shutdown()
    (OUT / "browser-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
