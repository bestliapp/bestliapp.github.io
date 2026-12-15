"""Adds share tags (Open Graph and Twitter card) to the guide, privacy and terms pages, which are
written by hand and had none: og:title/og:description from the page's own <title> and meta
description, og:url from its canonical link (or its path), and the share image of its language
(assets/og/<lang>.jpg, made by _seo/og.py). Pages that already have og:title are left alone, so it
is safe to run again.

Run from the repository root:  python _seo/og_tags.py
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://bestliapp.github.io"
SECTIONS = ["guide", "privacy", "terms"]


def attr(v):
    return html.escape(html.unescape(v), quote=True)


def main():
    done = 0
    for sec in SECTIONS:
        for dirpath, _, files in os.walk(os.path.join(ROOT, sec)):
            if "index.html" not in files:
                continue
            p = os.path.join(dirpath, "index.html")
            s = open(p, encoding="utf-8", newline="").read()
            if 'property="og:title"' in s:
                continue
            lang = re.search(r'<html lang="([^"]+)"', s).group(1)
            title = re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip()
            m = re.search(r'<meta name="description" content="([^"]*)"', s)
            desc = m.group(1) if m else ""
            rel = os.path.relpath(dirpath, ROOT).replace(os.sep, "/")
            m = re.search(r'<link rel="canonical" href="([^"]+)"', s)
            url = m.group(1) if m else "%s/%s/" % (BASE, rel)
            img_lang = lang if os.path.isfile(os.path.join(ROOT, "assets", "og", lang + ".jpg")) else "en"
            tags = ('<meta property="og:type" content="website"><meta property="og:site_name" content="Bestli">'
                    '<meta property="og:title" content="%s">' % attr(title)
                    + ('<meta property="og:description" content="%s">' % attr(desc) if desc else "")
                    + '<meta property="og:url" content="%s">' % url
                    + '<meta property="og:image" content="%s/assets/og/%s.jpg">' % (BASE, img_lang)
                    + '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
                    '<meta name="twitter:card" content="summary_large_image">')
            s = s.replace("</title>", "</title>" + tags, 1)
            open(p, "w", encoding="utf-8", newline="").write(s)
            done += 1
    print("share tags added:", done)


if __name__ == "__main__":
    main()
