"""Share images (og:image) for the homepage, one per language: assets/og/<lang>.jpg, 1200x630.

Each image shows the page's own translated headline and two of its "trust" lines next to two
phone screenshots, in the site's font and colours. It is drawn by rendering a small HTML page in
headless Edge, so every script (Japanese, Thai, Hindi …) uses the same fallback fonts as the site.

Run from the repository root after _i18n/build.py, with the local preview server running:
    python -m http.server 8765        (in another terminal)
    python _seo/og.py
"""
import html
import os
import re
import subprocess
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "og")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PORT = 8765

TEMPLATE = """<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<style>
@font-face{{font-family:Manrope;font-weight:500;src:url(/assets/fonts/manrope-500.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+1F00-2115,U+2117-FFFF}}@font-face{{font-family:Manrope;font-weight:500;src:url(/assets/fonts/manrope-500-ext.woff2) format("woff2");unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+02BD-02C5,U+02C7-02D9,U+02DB,U+02DD-036F,U+1E00-1EFF}}@font-face{{font-family:Manrope;font-weight:500;src:url(/assets/fonts/manrope-500-cyrgr.woff2) format("woff2");unicode-range:U+0370-052F,U+2116}}
@font-face{{font-family:Manrope;font-weight:700;src:url(/assets/fonts/manrope-700.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+1F00-2115,U+2117-FFFF}}@font-face{{font-family:Manrope;font-weight:700;src:url(/assets/fonts/manrope-700-ext.woff2) format("woff2");unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+02BD-02C5,U+02C7-02D9,U+02DB,U+02DD-036F,U+1E00-1EFF}}@font-face{{font-family:Manrope;font-weight:700;src:url(/assets/fonts/manrope-700-cyrgr.woff2) format("woff2");unicode-range:U+0370-052F,U+2116}}
@font-face{{font-family:Manrope;font-weight:800;src:url(/assets/fonts/manrope-800.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+1F00-2115,U+2117-FFFF}}@font-face{{font-family:Manrope;font-weight:800;src:url(/assets/fonts/manrope-800-ext.woff2) format("woff2");unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+02BD-02C5,U+02C7-02D9,U+02DB,U+02DD-036F,U+1E00-1EFF}}@font-face{{font-family:Manrope;font-weight:800;src:url(/assets/fonts/manrope-800-cyrgr.woff2) format("woff2");unicode-range:U+0370-052F,U+2116}}
html,body{{margin:0;width:1200px;height:630px;overflow:hidden;font-feature-settings:"locl" 0}}
body{{font-family:Manrope,"Segoe UI","Yu Gothic UI","Malgun Gothic","Microsoft YaHei UI","Leelawadee UI","Nirmala UI",sans-serif;
  background:radial-gradient(circle at 78% 40%,#ffe2b8 0,#fff4e4 38%,#fffaf2 70%);color:#17120d;position:relative}}
.copy{{position:absolute;left:72px;top:64px;width:600px;height:502px;display:flex;flex-direction:column}}
.brand{{display:flex;align-items:center;gap:14px;font-weight:800;font-size:30px}}
.brand img{{width:56px;height:56px}}
h1{{font-size:{size}px;line-height:1.08;font-weight:800;letter-spacing:-.02em;margin:auto 0 0}}
h1 span{{background:linear-gradient(90deg,#ea580c,#f59e0b);-webkit-background-clip:text;color:transparent}}
.trust{{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}}
.trust div{{font-size:20px;font-weight:700;color:#7a4a12;background:rgba(245,158,11,.16);border-radius:999px;padding:8px 18px}}
.ph{{position:absolute;width:236px;border-radius:38px;background:#111;padding:9px;box-shadow:0 30px 60px rgba(120,60,0,.25)}}
.ph img{{width:100%;display:block;border-radius:30px}}
.p1{{left:850px;top:58px;transform:rotate(4deg)}}
.p2{{left:700px;top:150px;transform:rotate(-5deg)}}
</style></head><body>
<div class="ph p2"><img src="/assets/screenshots/ios/discover.jpg"></div>
<div class="ph p1"><img src="/assets/screenshots/ios/dashboard.jpg"></div>
<div class="copy">
  <div class="brand"><img src="/assets/bestli-logo.webp" alt="">Bestli</div>
  <h1>{h1}</h1>
  <div class="trust"><div>{t1}</div><div>{t2}</div></div>
</div>
</body></html>"""


def langs():
    out = [("en", "index.html")]
    for d in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, d, "index.html")
        if re.fullmatch(r"[a-z]{2}(-[A-Za-z]+)?", d) and os.path.isfile(p) and \
                os.path.isfile(os.path.join(ROOT, "_i18n", d + ".json")):
            out.append((d, os.path.join(d, "index.html")))
    return out


def parts(page):
    s = open(os.path.join(ROOT, page), encoding="utf-8").read()
    h1 = re.search(r'<div class="hero-copy">.*?<h1>(.*?)</h1>', s, re.S).group(1)
    trust = re.search(r'<ul class="trust">(.*?)</ul>', s, re.S).group(1)
    items = [re.sub(r"<svg.*?</svg>|<[^>]+>", "", li).strip() for li in re.findall(r"<li>(.*?)</li>", trust, re.S)]
    # "Free for clients" and "iPhone, iPad & Android" (first and last line).
    return h1, items[0], items[-1]


def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(ROOT, "_og_tmp.html")
    only = sys.argv[1:]
    try:
        for lang, page in langs():
            if only and lang not in only:
                continue
            h1, t1, t2 = parts(page)
            text_len = len(re.sub(r"<[^>]+>", "", html.unescape(h1)))
            size = 68 if text_len <= 34 else 58 if text_len <= 48 else 50
            open(tmp, "w", encoding="utf-8").write(TEMPLATE.format(lang=lang, h1=h1, t1=t1, t2=t2, size=size))
            png = os.path.join(OUT, lang + ".png")
            subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1200,630",
                            "--virtual-time-budget=4000", "--screenshot=" + png, "http://localhost:%d/_og_tmp.html" % PORT],
                           capture_output=True, check=True)
            jpg = os.path.join(OUT, lang + ".jpg")
            Image.open(png).convert("RGB").save(jpg, quality=86, optimize=True, progressive=True)
            os.remove(png)
            print(lang, os.path.getsize(jpg) // 1024, "KB")
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


if __name__ == "__main__":
    main()
