#!/usr/bin/env python3
"""Checks the built site. Exits 1 if anything fails.

    python3 tools/check.py           # before publishing
    python3 tools/check.py --draft   # local preview: allows the placeholder email
"""
import json
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = "--draft" in sys.argv
PHONE = re.compile(r"\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b")
errors = []


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def exists(url):
    path = ROOT / url.split("#")[0].split("?")[0].lstrip("/")
    return (path / "index.html").is_file() if path.is_dir() else path.is_file()


site = "https://" + (ROOT / "CNAME").read_text().strip()
if f'SITE = "{site}"' not in (ROOT / "tools/build.py").read_text():
    errors.append("SITE in tools/build.py does not match CNAME")

pages = sorted(p for p in ROOT.rglob("*.html") if not any(x.startswith(".") for x in p.relative_to(ROOT).parts))
for file in pages:
    name, html = str(file.relative_to(ROOT)), file.read_text()
    page = Page()
    page.feed(html)
    if re.search(r"mailto:[^\"]*@(example|address)\.com", html) and not DRAFT:
        errors.append(f"{name}: placeholder email (build with SITE_EMAIL set)")
    if PHONE.search(re.sub(r"<[^>]+>", " ", html)):
        errors.append(f"{name}: looks like it contains a phone number")
    if sum(t == "h1" for t, _ in page.tags) != 1:
        errors.append(f"{name}: needs exactly one h1")
    if name != "404.html" and f'<link rel="canonical" href="{site}/' not in html:
        errors.append(f"{name}: canonical link is not on {site}")
    for tag, a in page.tags:
        if tag == "img" and not {"alt", "width", "height"} <= a.keys():
            errors.append(f"{name}: image without alt, width or height: {a.get('src')}")
        loads = [a["src"]] if "src" in a else []
        loads += [x.split()[0] for x in a.get("srcset", "").split(",") if x.strip()]
        if tag == "link" and a.get("rel") != "canonical":
            loads.append(a["href"])
        for url in loads:
            if not url.startswith("/"):
                errors.append(f"{name}: loads something from outside the site: {url}")
        for url in loads + ([a["href"]] if tag == "a" else []):
            if url.startswith("/") and not exists(url):
                errors.append(f"{name}: broken link {url}")

if re.search(r"url\([\"']?(https?:)?//", (ROOT / "assets/style.css").read_text()):
    errors.append("assets/style.css loads something from outside the site")

for album, photos in json.loads((ROOT / "tools/photos.json").read_text()).items():
    for p in photos:
        for w in (640, 1600):
            if not (ROOT / f"assets/photos/{p['name']}-{w}.webp").is_file():
                errors.append(f"{album}: missing {p['name']}-{w}.webp")

resume = ROOT / "assets/resume.pdf"
if resume.exists():
    if shutil.which("pdftotext"):
        text = subprocess.run(["pdftotext", str(resume), "-"], capture_output=True, text=True, check=True).stdout
        if not text.strip():
            errors.append("resume.pdf: no readable text, so it can't be checked")
        if PHONE.search(text):
            errors.append("resume.pdf: contains a phone number")
    else:
        print("SKIPPED: resume phone check (install pdftotext, e.g. brew install poppler)")

for e in errors:
    print("FAIL", e)
print(f"{len(pages)} pages checked, {len(errors)} problems" + (" (draft: placeholder email allowed)" if DRAFT else ""))
sys.exit(bool(errors))
