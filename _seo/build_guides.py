"""Builds the guide articles (/guides/<slug>/, English only for now).

    python _seo/build_guides.py

The text lives in _seo/guides_en.py. The look (CSS, header, footer, store badges) comes from
_seo/build_for.py, so articles match the trade pages. An article with an empty "published" date
is a draft: it gets noindex and _i18n/build.py leaves it out of sitemap.xml.
"""
import datetime, html, importlib.util, json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


F = _load("build_for")
ARTICLES = _load("guides_en").ARTICLES
e = html.escape

CSS = F.CSS + """
.article{max-width:720px}
.article .lead{max-width:none}
.article h2{font-size:clamp(24px,3vw,30px);margin:44px 0 14px}
.article p,.article li{font-size:17px;color:var(--ink2)}
.article ul,.article ol{padding-left:22px}
.article li{margin:6px 0}
.article li strong,.article p strong{color:var(--ink)}
.article .check{list-style:none;padding:0}
.article .check li{position:relative;padding-left:30px}
.article .check li:before{content:"";position:absolute;left:0;top:5px;width:18px;height:18px;border-radius:6px;border:2px solid var(--orange)}
.meta{color:var(--muted);font-size:14px;font-weight:600;margin:-6px 0 8px}
.cta-box{background:var(--bg2);border:1px solid var(--line);border-radius:24px;padding:28px;margin-top:48px}
.cta-box h2{margin:0 0 8px!important}
.cta-box .stores{margin-top:18px}
.links{margin-top:18px;font-weight:700}
.links a{color:#b35600;text-decoration:none;margin-right:18px}
.links a:hover{text-decoration:underline}
"""


def page(a):
    T = F.load("en")
    P = T["profs"]
    me = "/guides/%s/" % a["slug"]
    draft = not a["published"]
    stores = ('<div class="stores"><a href="%s" aria-label="App Store"><img src="/assets/badges/app-store.svg" alt="App Store" width="144" height="48"></a>'
              '<a href="%s" aria-label="Google Play"><img src="/assets/badges/google-play.png" alt="Google Play" width="162" height="48"></a></div>') % (F.APPSTORE, F.PLAY)
    related = "".join('<a href="%s">%s</a>' % (F.url("en", s), e(P[s]["name"])) for s in a["related"])
    article = {"@type": "Article", "headline": a["h1"], "description": a["desc"], "url": F.BASE + me,
               "inLanguage": "en", "author": {"@type": "Organization", "name": "Bestli", "url": F.BASE + "/"},
               "publisher": {"@type": "Organization", "name": "Bestli", "url": F.BASE + "/",
                             "logo": {"@type": "ImageObject", "url": F.BASE + "/assets/bestli-logo-120.webp"}},
               "image": F.BASE + "/assets/og/en.jpg", "mainEntityOfPage": F.BASE + me}
    if a["published"]:
        article["datePublished"] = article["dateModified"] = a["published"]
    ld = {"@context": "https://schema.org", "@graph": [article, {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Bestli", "item": F.BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": a["h1"], "item": F.BASE + me}]}]}
    published = ""
    if a["published"]:
        d = datetime.date.fromisoformat(a["published"])
        published = '<p class="meta">Bestli · <time datetime="%s">%d %s %d</time></p>' % (d.isoformat(), d.day, d.strftime("%B"), d.year)
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
%(robots)s<link rel="canonical" href="%(base)s%(me)s">
<meta property="og:type" content="article"><meta property="og:locale" content="en_US">
<meta property="og:title" content="%(h1)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(base)s%(me)s">
<meta property="og:image" content="%(base)s/assets/og/en.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>%(css)s</style>
<script type="application/ld+json">%(ld)s</script>
<script src="/assets/consent.js" defer></script>
</head>
<body>
<header><div class="wrap nav"><a class="brand" href="/"><img src="/assets/bestli-logo-120.webp" alt="" width="34" height="34">Bestli</a><a class="cta" href="/get/">%(get)s</a></div></header>
<main>
<section class="hero"><div class="wrap article">
<span class="kicker">%(kicker)s</span>
<h1>%(h1)s</h1>
%(published)s<p class="lead">%(lead)s</p>
%(body)s
<div class="cta-box"><h2>Try Bestli</h2>
<p>Free for your clients. Businesses pay one monthly price, with no commission per booking.</p>
%(stores)s
<p class="links"><a href="/pricing/">See pricing</a><a href="/features/">All features</a><a href="/guide/">User guide</a></p>
<div class="others" style="justify-content:flex-start">%(related)s</div></div>
</div></section>
</main>
<footer><div class="wrap foot"><div>© Bestli</div><nav><a href="/">%(home_l)s</a><a href="/features/">%(features_l)s</a><a href="/pricing/">%(pricing_l)s</a><a href="/guide/">%(guide_l)s</a><a href="/privacy/">%(privacy_l)s</a><a href="/terms/">%(terms_l)s</a></nav></div></footer>
</body>
</html>
""" % dict(title=e(a["title"]), desc=e(a["desc"]), base=F.BASE, me=me, css=CSS,
           robots='<meta name="robots" content="noindex">\n' if draft else "",
           ld=json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), get=e(T["get"]), kicker=e(a["kicker"]),
           h1=e(a["h1"]), published=published, lead=e(a["lead"]), body=a["body"].strip(), stores=stores,
           related=related, home_l=e(T["home"]), features_l=e(T["features_l"]), pricing_l=e(T["pricing_l"]),
           guide_l=e(T["guide"]), privacy_l=e(T["privacy"]), terms_l=e(T["terms"]))


def main():
    for a in ARTICLES:
        out = os.path.join(F.ROOT, "guides", a["slug"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8", newline="\n").write(page(a))
    print("guides: %d (%d drafts)" % (len(ARTICLES), sum(not a["published"] for a in ARTICLES)))


if __name__ == "__main__":
    main()
