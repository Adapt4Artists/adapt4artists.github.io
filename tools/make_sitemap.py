#!/usr/bin/env python3
"""Regenerate sitemap.xml and the Sitemap line in robots.txt.

Usage:  python3 tools/make_sitemap.py https://your-real-domain.example/optional/subpath
Skips files starting with "_" (e.g. guides/_template.html) and 404.html.
Uses each file's modified date as <lastmod>. No dependencies.
"""
import sys, pathlib, datetime, re

root = pathlib.Path(__file__).resolve().parent.parent
base = (sys.argv[1] if len(sys.argv) > 1 else "https://example.invalid").rstrip("/")

pages = []
for p in sorted(root.rglob("*.html")):
    rel = p.relative_to(root).as_posix()
    if p.name.startswith("_") or p.name == "404.html" or rel.startswith("_research/"):
        continue
    url = base + "/" + ("" if rel == "index.html" else rel)
    mod = datetime.date.fromtimestamp(p.stat().st_mtime).isoformat()
    pages.append((url, mod))

xml = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for url, mod in pages:
    xml.append(f"  <url><loc>{url}</loc><lastmod>{mod}</lastmod></url>")
xml.append("</urlset>")
(root / "sitemap.xml").write_text("\n".join(xml) + "\n")

rb = root / "robots.txt"
txt = rb.read_text()
txt = re.sub(r"(?m)^Sitemap:.*$", f"Sitemap: {base}/sitemap.xml", txt)
rb.write_text(txt)
print(f"Wrote sitemap.xml with {len(pages)} URLs for base {base}")
