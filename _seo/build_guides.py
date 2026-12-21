"""Builds the guide articles: /guides/<slug>/ (English) and /<lang>/guides/<slug>/.

    python _seo/build_guides.py

The text lives in _seo/guides_<lang>.py (UI labels + ARTICLES, same slugs in every language);
languages are the same as the trade pages (build_for.LANGS). The look (CSS, header, footer, store
badges) comes from _seo/build_for.py. An article with an empty "published" date in guides_en.py is a
draft in every language: it gets noindex and _i18n/build.py leaves it out of sitemap.xml.
"""
import datetime, html, importlib.util, json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


F = _load("build_for")
LANGS = [l for l in F.LANGS if os.path.exists(os.path.join(HERE, "guides_%s.py" % l))]
e = html.escape
LOCALE = {"en": "en_US", "hu": "hu_HU", "de": "de_DE", "da": "da_DK", "nl": "nl_NL", "es": "es_ES"}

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


def url(lang, slug):
    return "/guides/%s/" % slug if lang == "en" else "/%s/guides/%s/" % (lang, slug)


def sec(lang, name):
    """/pricing/, /features/, /guide/ in the page's language."""
    return "/%s/" % name if lang == "en" else "/%s/%s/" % (name, lang)


def page(lang, a, UI, published):
    T = F.load(lang)
    P = T["profs"]
    me = url(lang, a["slug"])
    draft = not published
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, F.BASE, url(l, a["slug"])) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (F.BASE, url("en", a["slug"]))
    stores = ('<div class="stores"><a href="%s" aria-label="App Store"><img src="/assets/badges/app-store.svg" alt="App Store" width="144" height="48"></a>'
              '<a href="%s" aria-label="Google Play"><img src="/assets/badges/google-play.png" alt="Google Play" width="162" height="48"></a></div>') % (F.APPSTORE, F.PLAY)
    related = "".join('<a href="%s">%s</a>' % (F.url(lang, s), e(P[s]["name"])) for s in a["related"])
    article = {"@type": "Article", "headline": a["h1"], "description": a["desc"], "url": F.BASE + me,
               "inLanguage": lang, "author": {"@type": "Organization", "name": "Bestli", "url": F.BASE + "/"},
               "publisher": {"@type": "Organization", "name": "Bestli", "url": F.BASE + "/",
                             "logo": {"@type": "ImageObject", "url": F.BASE + "/assets/bestli-logo-120.webp"}},
               "image": F.BASE + "/assets/og/%s.jpg" % lang, "mainEntityOfPage": F.BASE + me}
    meta = ""
    if published:
        article["datePublished"] = article["dateModified"] = published
        d = datetime.date.fromisoformat(published)
        shown = UI["date"].format(d=d.day, month=UI["months"][d.month - 1], y=d.year)
        meta = '<p class="meta">Bestli · <time datetime="%s">%s</time></p>' % (d.isoformat(), e(shown))
    ld = {"@context": "https://schema.org", "@graph": [article, {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Bestli", "item": F.BASE + F.home(lang)},
        {"@type": "ListItem", "position": 2, "name": a["h1"], "item": F.BASE + me}]}]}
    return """<!doctype html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
%(robots)s<link rel="canonical" href="%(base)s%(me)s">
%(alts)s
<meta property="og:type" content="article"><meta property="og:locale" content="%(locale)s">
<meta property="og:title" content="%(h1)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(base)s%(me)s">
<meta property="og:image" content="%(base)s/assets/og/%(lang)s.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/bestli-logo.webp" type="image/webp"><link rel="apple-touch-icon" href="/assets/bestli-logo.webp">
<style>%(css)s</style>
<script type="application/ld+json">%(ld)s</script>
<script src="/assets/consent.js" defer></script>
</head>
<body>
<header><div class="wrap nav"><a class="brand" href="%(home)s"><img src="/assets/bestli-logo-120.webp" alt="" width="34" height="34">Bestli</a><a class="cta" href="/get/">%(get)s</a></div></header>
<main>
<section class="hero"><div class="wrap article">
<span class="kicker">%(kicker)s</span>
<h1>%(h1)s</h1>
%(meta)s<p class="lead">%(lead)s</p>
%(body)s
<div class="cta-box"><h2>%(cta_h)s</h2>
<p>%(cta_p)s</p>
%(stores)s
<p class="links"><a href="%(pricing)s">%(pricing_t)s</a><a href="%(features)s">%(features_t)s</a><a href="%(guide)s">%(guide_t)s</a></p>
<div class="others" style="justify-content:flex-start">%(related)s</div></div>
</div></section>
</main>
<footer><div class="wrap foot"><div>© Bestli</div><nav><a href="%(home)s">%(home_l)s</a><a href="%(features)s">%(features_l)s</a><a href="%(pricing)s">%(pricing_l)s</a><a href="%(guide)s">%(guide_l)s</a><a href="%(privacy)s">%(privacy_l)s</a><a href="%(terms)s">%(terms_l)s</a></nav></div></footer>
</body>
</html>
""" % dict(lang=lang, title=e(a["title"]), desc=e(a["desc"]), base=F.BASE, me=me, alts=alts, css=CSS, locale=LOCALE[lang],
           robots='<meta name="robots" content="noindex">\n' if draft else "",
           ld=json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), home=F.home(lang), get=e(T["get"]),
           kicker=e(UI["kicker"]), h1=e(a["h1"]), meta=meta, lead=e(a["lead"]), body=a["body"].strip(), stores=stores,
           cta_h=e(UI["cta_h"]), cta_p=e(UI["cta_p"]), pricing=sec(lang, "pricing"), features=sec(lang, "features"),
           guide=sec(lang, "guide"), pricing_t=e(UI["pricing"]), features_t=e(UI["features"]), guide_t=e(UI["guide"]),
           related=related, home_l=e(T["home"]), features_l=e(T["features_l"]), pricing_l=e(T["pricing_l"]),
           guide_l=e(T["guide"]), privacy=F.legal(lang, "privacy"), privacy_l=e(T["privacy"]),
           terms=F.legal(lang, "terms"), terms_l=e(T["terms"]))


def main():
    en = _load("guides_en")
    dates = {a["slug"]: a["published"] for a in en.ARTICLES}
    n = 0
    for lang in LANGS:
        mod = _load("guides_" + lang)
        for a in mod.ARTICLES:
            out = os.path.join(F.ROOT, url(lang, a["slug"]).strip("/"), "index.html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8", newline="\n").write(page(lang, a, mod.UI, dates[a["slug"]]))
            n += 1
    print("guides: %d pages in %s (%d drafts)" % (n, ", ".join(LANGS), sum(not d for d in dates.values())))


if __name__ == "__main__":
    main()
