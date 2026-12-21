#!/usr/bin/env python3
"""Check the generated site's essential routes, navigation, assets and data.

Usage: python3 tools/check-site.py public
No network requests or third-party Python packages are required.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree


REQUIRED_PAGES = {
    "/": "Tierheilpraxis",
    "/about/": "Jessica",
    "/contact/": "Kontaktformular",
    "/impressum/": "Impressum",
    "/behandlung/behandlungsmethoden/": "behandlung/vorgehen/",
    "/behandlung/vorgehen/": "Individuelles Behandlungskonzept",
    "/elemente/": "Elemente",
    "/elemente/hund/": "Elemente",
    "/kurse/": "Kurse",
    "/pages/blog/": "Blog",
    "/quiz/": "quizData",
    "/quiz/hund/": "quizData",
    "/prototyp/komplett/": "JessICan",
    "/prototyp/sanft/": "JessICan",
}


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.in_title = False
        self.in_nav = False
        self.nav: list[str] = []
        self.canonical = ""
        self.description = ""
        self.noindex = False
        self.redirect = ""
        self.ld: list[str] = []
        self.assets: list[str] = []
        self.script_id: str | None = None
        self.script_data: dict[str, str] = {}
        self.forms: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href") or ""
        if tag == "meta":
            content = a.get("content") or ""
            if a.get("name") == "description":
                self.description = content
            if a.get("name") == "robots" and "noindex" in content:
                self.noindex = True
            if a.get("http-equiv") == "refresh":
                self.redirect = content
        if tag == "title":
            self.in_title = True
        if tag == "nav":
            self.in_nav = True
        if tag == "a" and self.in_nav and a.get("href"):
            self.nav.append(a["href"])
        if tag in {"script", "img", "source"} and a.get("src"):
            self.assets.append(a["src"])
        if tag == "link" and set((a.get("rel") or "").split()) & {
            "stylesheet", "preload", "icon", "manifest", "apple-touch-icon", "mask-icon"
        } and a.get("href"):
            self.assets.append(a["href"])
        if tag == "script" and a.get("type") == "application/ld+json":
            self.script_id = f"ld-{len(self.ld)}"
            self.ld.append(self.script_id)
            self.script_data[self.script_id] = ""
        elif tag == "script" and a.get("id"):
            self.script_id = a["id"]
            self.script_data[self.script_id] = ""
        if tag == "form" and a.get("action"):
            self.forms.append(a["action"])

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        if tag == "nav":
            self.in_nav = False
        if tag == "script":
            self.script_id = None

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data
        if self.script_id:
            self.script_data[self.script_id] += data


def site_path(root: Path, path: str) -> Path:
    candidate = (root / unquote(path).lstrip("/")).resolve()
    if not candidate.is_relative_to(root):
        raise ValueError(f"Path leaves build directory: {path}")
    return candidate / "index.html" if candidate.is_dir() else candidate


def check(root: Path) -> int:
    root = root.resolve()
    if not root.is_dir():
        raise ValueError(f"Build directory does not exist: {root}")
    sitemap = ElementTree.parse(root / "sitemap.xml")
    locations = [e.text or "" for e in sitemap.findall(".//{*}loc")]
    if not locations:
        raise ValueError("Sitemap contains no URLs")
    origin = urlsplit(locations[0])
    base = f"{origin.scheme}://{origin.netloc}"
    settings = tomllib.loads((Path(__file__).resolve().parents[1] / "config.toml").read_text())["extra"]
    if len(set(locations)) != len(locations):
        raise ValueError("Duplicate URL in sitemap")
    count = 0
    for location in locations:
        url = urlsplit(location)
        if url.netloc != origin.netloc or url.scheme != origin.scheme:
            raise ValueError(f"Sitemap must use the build origin: {location}")
        page = Page()
        html = site_path(root, url.path).read_text(encoding="utf-8")
        page.feed(html)
        if page.noindex or page.redirect or page.canonical != location:
            raise ValueError(f"Non-indexable or non-canonical sitemap entry: {location}")
        if not page.title.strip() or not page.description.strip():
            raise ValueError(f"Missing title or description: {location}")
        if "/behandlung/behandlungsmethoden/" in html:
            raise ValueError(f"Link to previous treatment catalogue: {location}")
        if "/ueberarbeitung/" in html or "Therapieplan" in html or "Das Formular verschickt keine Nachrichten" in html:
            raise ValueError(f"Preview reference or obsolete wording on {location}")
        data = [json.loads(page.script_data[key]) for key in page.ld]
        if url.path == "/behandlung/vorgehen/":
            faq = next((item for item in data if item.get("@type") == "FAQPage"), {})
            if "Bioresonanz" in str(faq) or any(
                    term in html.lower() for term in ("anamnesebogen", "fragebogen", "behandlungsvertrag")):
                raise ValueError("Obsolete information about preparation or individual services")
        if url.path in {"/", "/contact/", "/behandlung/vorgehen/"}:
            business = next((item for item in data if item.get("@type") == "LocalBusiness"), {})
            radius = settings["radius_km"]
            area = business.get("areaServed", {})
            if (area.get("@type") != "GeoCircle" or area.get("geoRadius") != radius * 1000
                    or f"{radius} km um Lichtenberg" not in html):
                raise ValueError(f"Visible or structured service area missing on {location}")
            if ("keine Neukunden aufnehmen" in html) != settings["aufnahmestopp"]:
                raise ValueError(f"Incorrect intake notice on {location}")
            if "€" in html or "Ferntherapie" in html:
                raise ValueError(f"Obsolete treatment prices or services on {location}")
        count += 1
    print(f"PASS {count} canonical sitemap entries, metadata and structured data")
    for path, marker in REQUIRED_PAGES.items():
        file = site_path(root, path)
        html = file.read_text(encoding="utf-8")
        page = Page()
        page.feed(html)
        if marker not in html or not page.title.strip():
            raise ValueError(f"Missing content or page title: {path}")
        for url in page.nav + page.assets:
            full = urlsplit(urljoin(base + path, url))
            if full.netloc != origin.netloc or full.scheme not in {"http", "https"}:
                continue
            local = site_path(root, full.path)
            if not local.is_file() or local.stat().st_size == 0:
                raise ValueError(f"Missing navigation target or asset on {path}: {full.path}")
            count += 1
        if path == "/behandlung/behandlungsmethoden/":
            target = base + "/behandlung/vorgehen/"
            if page.canonical != target or page.redirect != f"0; url={target}":
                raise ValueError("Previous treatment URL must redirect to the canonical visit page")
        if path == "/contact/" and "https://formspree.io/f/mnqylged" not in page.forms:
            raise ValueError("Contact form destination changed")
        if path in {"/quiz/", "/quiz/hund/"}:
            data = json.loads(page.script_data["quizData"])
            questions = data["questions"]
            if len(questions) != data["total"] or not questions:
                raise ValueError(f"Incomplete quiz data: {path}")
            if any(len(q["a"]) != 5 for q in questions):
                raise ValueError(f"Incomplete quiz answer options: {path}")
        count += 1
        print(f"PASS {path}")
    for path, magic in {
        "/fonts/Lora-Regular.woff2": b"wOF2",
        "/documents/Anamnesefragebogen_Hund.pdf": b"%PDF",
        "/documents/Anamnesefragebogen_Pferd.pdf": b"%PDF",
    }.items():
        if not site_path(root, path).read_bytes().startswith(magic):
            raise ValueError(f"Invalid binary asset: {path}")
        count += 1
    for path in ("/", "/behandlung/vorgehen/", "/contact/", "/pages/blog/", "/quiz/", "/quiz/hund/"):
        if not any(urlsplit(url).path == path for url in locations):
            raise ValueError(f"Required page missing from sitemap: {path}")
    cname = (root / "CNAME").read_text().strip()
    if cname != "tierheilpraxis-jessican.de":
        raise ValueError("Production CNAME changed")
    manifest_path = "/favicons/site.webmanifest"
    manifest = json.loads(site_path(root, manifest_path).read_text(encoding="utf-8"))
    for icon in manifest.get("icons", []):
        url = urlsplit(urljoin(base + manifest_path, icon["src"]))
        if url.netloc != origin.netloc:
            raise ValueError("Manifest icon must be hosted on the site")
        if not site_path(root, url.path).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError(f"Missing or invalid manifest icon: {url.path}")
        count += 1
    print(f"PASS {count} route, navigation, asset and data checks; sitemap and CNAME valid")
    # Both GitHub Actions and Netlify use this entry point. Check every generated
    # page and CSS file so a future external font/script cannot slip through.
    guard_path = Path(__file__).with_name("check-local-resources.py")
    guard_spec = importlib.util.spec_from_file_location("local_resources", guard_path)
    guard = importlib.util.module_from_spec(guard_spec)
    guard_spec.loader.exec_module(guard)
    count += guard.check(root, base + "/")
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build_dir", type=Path)
    args = parser.parse_args()
    try:
        check(args.build_dir)
    except (OSError, ValueError, KeyError, ElementTree.ParseError) as error:
        parser.exit(1, f"FAIL {error}\n")
