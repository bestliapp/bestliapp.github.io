"""Builds the per-profession landing pages ("Bestli for hair salons" etc.).

    python _seo/build_for.py

Writes /for/<slug>/index.html (English) and /<lang>/for/<slug>/index.html for every language in
LANGS, with canonical + hreflang links between the language versions. The text lives in
_seo/text_<lang>.py (one dict per language, same keys as text_en.py). _i18n/build.py adds these
pages to sitemap.xml.
"""
import datetime, html, importlib.util, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://bestli.app"
LANGS = ["en", "hu", "de", "da", "nl", "es"]
# After the founding offer ends, the static HTML shows the standard price too (the script
# below only fixes pages built before that date).
OFFER_OVER = datetime.date.today() >= datetime.date(2027, 1, 1)
SLUGS = ["hair-salons", "nail-salons", "beauty-salons", "massage", "yoga-pilates", "personal-trainers",
         "tutors", "photographers", "cleaning", "small-business"]
APPSTORE = "https://apps.apple.com/app/id6816223412"
PLAY = "https://play.google.com/store/apps/details?id=com.bathorizsolt.bookli"
ICONS = {  # one simple line icon per feature card
    0: '<path d="M8 2v4M16 2v4M3 10h18M5 4h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>',
    1: '<path d="M21 12a9 9 0 1 1-3-6.7L21 8M21 3v5h-5"/>',
    2: '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0"/>',
    3: '<path d="M3 3v18h18M7 15l4-4 3 3 5-6"/>',
}


def load(lang):
    spec = importlib.util.spec_from_file_location("text_" + lang, os.path.join(HERE, "text_%s.py" % lang))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.T


def url(lang, slug):
    return "/for/%s/" % slug if lang == "en" else "/%s/for/%s/" % (lang, slug)


def home(lang):
    return "/" if lang == "en" else "/%s/" % lang


def legal(lang, sec):
    return "/%s/" % sec if lang == "en" else "/%s/%s/" % (sec, lang)


e = html.escape

CSS = """
@font-face{font-family:Manrope;font-weight:500;font-display:swap;src:url(/assets/fonts/manrope-500.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+1F00-2115,U+2117-FFFF}@font-face{font-family:Manrope;font-weight:500;font-display:swap;src:url(/assets/fonts/manrope-500-ext.woff2) format("woff2");unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+02BD-02C5,U+02C7-02D9,U+02DB,U+02DD-036F,U+1E00-1EFF}@font-face{font-family:Manrope;font-weight:500;font-display:swap;src:url(/assets/fonts/manrope-500-cyrgr.woff2) format("woff2");unicode-range:U+0370-052F,U+2116}
@font-face{font-family:Manrope;font-weight:700;font-display:swap;src:url(/assets/fonts/manrope-700.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+1F00-2115,U+2117-FFFF}@font-face{font-family:Manrope;font-weight:700;font-display:swap;src:url(/assets/fonts/manrope-700-ext.woff2) format("woff2");unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+02BD-02C5,U+02C7-02D9,U+02DB,U+02DD-036F,U+1E00-1EFF}@font-face{font-family:Manrope;font-weight:700;font-display:swap;src:url(/assets/fonts/manrope-700-cyrgr.woff2) format("woff2");unicode-range:U+0370-052F,U+2116}
@font-face{font-family:Manrope;font-weight:800;font-display:swap;src:url(/assets/fonts/manrope-800.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+1F00-2115,U+2117-FFFF}@font-face{font-family:Manrope;font-weight:800;font-display:swap;src:url(/assets/fonts/manrope-800-ext.woff2) format("woff2");unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+02BD-02C5,U+02C7-02D9,U+02DB,U+02DD-036F,U+1E00-1EFF}@font-face{font-family:Manrope;font-weight:800;font-display:swap;src:url(/assets/fonts/manrope-800-cyrgr.woff2) format("woff2");unicode-range:U+0370-052F,U+2116}
:root{--bg:#fffdf9;--bg2:#f7f2ea;--ink:#17120d;--ink2:#3b3229;--muted:#7a6e62;--line:#ece4d8;--orange:#f47b00;--orange-d:#c25f00;--soft:#fff1dc;--max:1100px}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Manrope,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit}img{max-width:100%;display:block}
h1,h2,h3{font-weight:800;margin:0;letter-spacing:-.03em}
.wrap{width:min(calc(100% - 40px),var(--max));margin:auto}
header{position:sticky;top:0;z-index:5;background:rgba(255,253,249,.88);backdrop-filter:saturate(1.4) blur(12px);-webkit-backdrop-filter:saturate(1.4) blur(12px);border-bottom:1px solid var(--line)}
.nav{height:64px;display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:800;font-size:20px;letter-spacing:-.03em}
.brand img{width:34px;height:34px;border-radius:10px}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--ink);color:#fff;text-decoration:none;font-weight:700;font-size:15px;padding:10px 18px;border-radius:999px}
.hero{position:relative;padding:56px 0 40px;overflow:hidden}
.hero:before{content:"";position:absolute;inset:-30% -10% auto auto;width:620px;height:620px;background:radial-gradient(closest-side,rgba(244,123,0,.18),transparent);pointer-events:none}
.hero-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center}
.kicker{display:inline-block;background:var(--soft);color:var(--orange-d);font-size:13px;font-weight:800;letter-spacing:.02em;padding:6px 14px;border-radius:999px}
h1{font-size:clamp(36px,5.4vw,62px);line-height:1.04;margin:20px 0 18px}
.lead{font-size:clamp(17px,1.7vw,20px);color:var(--muted);margin:0 0 28px;max-width:560px}
.stores{display:flex;gap:12px;flex-wrap:wrap;align-items:center}
.stores img{height:48px;width:auto}
.trust{margin-top:18px;color:var(--muted);font-size:14px;font-weight:600}
.phone{justify-self:center;width:min(300px,78vw);height:auto;border:11px solid #141414;border-radius:46px;overflow:hidden;box-shadow:0 30px 70px rgba(70,35,0,.22),0 0 0 2px #9a9aa0}
section{padding:56px 0}
.alt{background:var(--bg2)}
h2{font-size:clamp(28px,3.6vw,40px);line-height:1.1;margin-bottom:28px}
.feats{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.feat{background:#fff;border:1px solid var(--line);border-radius:22px;padding:26px}
.feat svg{width:42px;height:42px;padding:9px;border-radius:12px;background:linear-gradient(135deg,#ffb15c,var(--orange));stroke:#fff;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.feat h3{font-size:20px;margin:16px 0 8px}
.feat p{margin:0;color:var(--ink2)}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;counter-reset:s}
.step{background:#fff;border:1px solid var(--line);border-radius:22px;padding:26px;counter-increment:s}
.step:before{content:counter(s);display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;margin-bottom:14px}
.step h3{font-size:18px;margin-bottom:6px}.step p{margin:0;color:var(--ink2)}
.also{display:grid;grid-template-columns:repeat(3,1fr);gap:10px 24px;list-style:none;padding:0;margin:0}
.also li{display:flex;gap:10px;align-items:flex-start;font-weight:600;color:var(--ink2)}
.also li:before{content:"";flex:none;width:20px;height:20px;margin-top:2px;border-radius:50%;background:var(--orange) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12l5 5L20 7'/%3E%3C/svg%3E") center/14px no-repeat}
.price{background:var(--ink);color:#fff;border-radius:28px;padding:40px;display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:center}
.price h2{margin-bottom:10px;color:#fff}
.price p{margin:0;color:#e9dfd3}
.price .big{font-size:20px;font-weight:700;color:#fff;margin-bottom:10px}
.price .tag{display:inline-block;background:var(--orange);color:#fff;font-weight:800;font-size:12px;padding:4px 10px;border-radius:999px;margin-bottom:12px}
.faq details{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 22px;margin-bottom:12px}
.faq summary{cursor:pointer;font-weight:800;font-size:17px;list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";color:var(--orange-d);font-size:22px;line-height:1}
.faq details[open] summary:after{content:"–"}
.faq p{margin:10px 0 0;color:var(--ink2)}
.read{margin:26px 0 0;font-weight:700}.read a{color:#b35600;text-decoration:none}.read a:after{content:" \\2192"}.read a:hover{text-decoration:underline}.read+.read{margin-top:8px}
.end{text-align:center}
.end .stores{justify-content:center;margin-top:20px}
.others{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:36px}
.others a{text-decoration:none;font-weight:700;font-size:14px;border:1px solid var(--line);background:#fff;padding:9px 16px;border-radius:999px}
.others a:hover{border-color:var(--orange);color:var(--orange-d)}
footer{padding:32px 0 44px;color:var(--muted);font-size:13px;border-top:1px solid var(--line)}
.foot{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
.foot nav a{text-decoration:none;font-weight:600;color:var(--ink2);margin-left:18px}
.foot nav a:first-child{margin-left:0}
@media (max-width:860px){.hero-grid,.price{grid-template-columns:1fr}.phone{margin-top:8px}.steps,.also{grid-template-columns:1fr}}
@media (max-width:620px){.feats{grid-template-columns:1fr}.cta span{display:none}.price{padding:28px}section{padding:44px 0}}
@media (prefers-color-scheme:dark){:root{--bg:#14110d;--bg2:#1b1712;--ink:#f6efe6;--ink2:#d9cfc2;--muted:#a89a8a;--line:#2e271f;--soft:#3a2a17}
 header{background:rgba(20,17,13,.88)}.feat,.step,.faq details,.others a{background:#1f1a14}.cta{background:#f6efe6;color:#17120d}.price{background:#241d15}}
"""


def page(lang, slug, T, P):
    t = P[slug]
    me = url(lang, slug)
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, BASE, url(l, slug)) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, url("en", slug))
    feats = "".join(
        '<div class="feat"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><h3>%s</h3><p>%s</p></div>' % (ICONS[i], e(h), e(p))
        for i, (h, p) in enumerate(t["features"]))
    steps = "".join('<div class="step"><h3>%s</h3><p>%s</p></div>' % (e(h), e(p)) for h, p in T["steps"])
    also = "".join("<li>%s</li>" % e(x) for x in T["also"])
    faqs = t["faq"] + T["faq"]
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), e(a)) for q, a in faqs)
    others = "".join('<a href="%s">%s</a>' % (url(lang, s), e(P[s]["name"])) for s in SLUGS if s != slug)
    stores = ('<div class="stores"><a href="%s" aria-label="App Store"><img src="/assets/badges/app-store.svg" alt="App Store" width="144" height="48"></a>'
              '<a href="%s" aria-label="Google Play"><img src="/assets/badges/google-play.png" alt="Google Play" width="162" height="48"></a></div>') % (APPSTORE, PLAY)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "MobileApplication", "name": "Bestli", "url": BASE + me, "description": t["desc"],
         "applicationCategory": "BusinessApplication", "operatingSystem": "iOS, Android",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Bestli", "item": BASE + home(lang)},
            {"@type": "ListItem", "position": 2, "name": t["name"], "item": BASE + me}]},
    ]}
    return """<!doctype html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(base)s%(me)s">
%(alts)s
<meta property="og:type" content="website"><meta property="og:locale" content="%(locale)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(base)s%(me)s">
<meta property="og:image" content="%(base)s/assets/og/%(lang)s.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/bestli-logo.webp" type="image/webp"><link rel="apple-touch-icon" href="/assets/bestli-logo.webp">
<link rel="preload" href="/assets/fonts/manrope-800.woff2" as="font" type="font/woff2" crossorigin>
<style>%(css)s</style>
<script type="application/ld+json">%(ld)s</script>
<script src="/assets/consent.js" defer></script>
</head>
<body>
<header><div class="wrap nav"><a class="brand" href="%(home)s"><img src="/assets/bestli-logo-120.webp" alt="" width="34" height="34">Bestli</a><a class="cta" href="/get/">%(get)s</a></div></header>
<main>
<section class="hero"><div class="wrap hero-grid"><div>
<span class="kicker">%(kicker)s</span>
<h1>%(h1)s</h1>
<p class="lead">%(lead)s</p>
%(stores)s
<div class="trust">%(trust)s</div>
</div><img class="phone" src="%(img)s" srcset="%(img_400)s 400w, %(img_560)s 560w, %(img)s 700w" sizes="278px" alt="%(alt)s" width="700" height="1517" fetchpriority="high"></div></section>
<section class="alt"><div class="wrap"><h2>%(why)s</h2><div class="feats">%(feats)s</div>%(read)s</div></section>
<section><div class="wrap"><h2>%(steps_h)s</h2><div class="steps">%(steps)s</div></div></section>
<section class="alt"><div class="wrap"><h2>%(also_h)s</h2><ul class="also">%(also)s</ul></div></section>
<section><div class="wrap"><div class="price"><div><h2>%(price_h)s</h2><p>%(price_free)s</p></div>
<div><div data-offer="founding"%(f_hidden)s><span class="tag">%(founding_tag)s</span><p class="big">%(founding)s</p></div>
<div data-offer="standard"%(s_hidden)s><p class="big">%(standard)s</p></div><p>%(price_note)s</p></div></div></div></section>
<section class="alt faq"><div class="wrap"><h2>%(faq_h)s</h2>%(faq)s</div></section>
<section class="end"><div class="wrap"><h2>%(end_h)s</h2><p class="lead" style="margin:0 auto">%(end_p)s</p>%(stores)s
<div class="others">%(others)s</div></div></section>
</main>
<footer><div class="wrap foot"><div>© Bestli</div><nav><a href="%(home)s">%(home_l)s</a><a href="%(features)s">%(features_l)s</a><a href="%(pricing)s">%(pricing_l)s</a><a href="%(guide)s">%(guide_l)s</a><a href="%(privacy)s">%(privacy_l)s</a><a href="%(terms)s">%(terms_l)s</a></nav></div></footer>
<script>
// The founding-member offer ends on 1 January 2027; after that only the standard price shows.
if (new Date() >= new Date("2027-01-01T00:00:00")) {
  document.querySelector('[data-offer="founding"]').hidden = true;
  document.querySelector('[data-offer="standard"]').hidden = false;
}
</script>
</body>
</html>
""" % dict(
        lang=lang, title=e(t["title"]), desc=e(t["desc"]), base=BASE, me=me, alts=alts, css=CSS,
        ld=json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), home=home(lang), get=e(T["get"]),
        kicker=e(t["kicker"]), h1=e(t["h1"]), lead=e(t["lead"]), stores=stores, trust=e(T["trust"]),
        img="/assets/screenshots/for/%s/%s.jpg" % (lang, slug), img_400="/assets/screenshots/for/%s/%s-400.webp" % (lang, slug), img_560="/assets/screenshots/for/%s/%s-560.webp" % (lang, slug), alt=e(t["alt"]), why=e(t["why"]), feats=feats, steps_h=e(T["steps_h"]), steps=steps,
        also_h=e(T["also_h"]), also=also, price_h=e(T["price_h"]), price_free=e(T["price_free"]),
        founding_tag=e(T["founding_tag"]), founding=e(T["founding"]), standard=e(T["standard"]),
        price_note=e(T["price_note"]), faq_h=e(T["faq_h"]), faq=faq, end_h=e(T["end_h"]), end_p=e(T["end_p"]),
        others=others, home_l=e(T["home"]), guide=("/guide/" if lang == "en" else "/guide/%s/" % lang),
        guide_l=e(T["guide"]), features=("/features/" if lang == "en" else "/features/%s/" % lang), features_l=e(T["features_l"]),
        pricing=("/pricing/" if lang == "en" else "/pricing/%s/" % lang), pricing_l=e(T["pricing_l"]), privacy=legal(lang, "privacy"), privacy_l=e(T["privacy"]),
        terms=legal(lang, "terms"), terms_l=e(T["terms"]),
        locale={"en": "en_US", "hu": "hu_HU", "de": "de_DE", "da": "da_DK", "nl": "nl_NL", "es": "es_ES"}[lang],
        read=guide_link(lang, slug),
        f_hidden=(" hidden" if OFFER_OVER else ""), s_hidden=("" if OFFER_OVER else " hidden"))


# Which guide articles each trade page links to (only articles with a "published" date in guides_en.py).
GUIDE_ON = {
    "booking-without-website": ("small-business", "cleaning", "tutors", "photographers", "personal-trainers"),
    "reduce-no-shows": ("hair-salons", "nail-salons", "beauty-salons", "massage", "personal-trainers", "yoga-pilates"),
    "commission-vs-subscription": ("small-business", "hair-salons", "nail-salons", "beauty-salons", "massage"),
}


def guide_link(lang, slug):
    """Links to the guide articles that fit this trade page, in the page's language, titled as the article."""
    path = os.path.join(HERE, "guides_%s.py" % lang)
    if not os.path.exists(path):
        return ""
    published = {a["slug"] for a in load_module("guides_en").ARTICLES if a.get("published")}
    titles = {a["slug"]: a["h1"] for a in load_module("guides_" + lang).ARTICLES}
    out = ""
    for article, trades in GUIDE_ON.items():
        if slug in trades and article in published and article in titles:
            href = "/guides/%s/" % article if lang == "en" else "/%s/guides/%s/" % (lang, article)
            out += '<p class="read"><a href="%s">%s</a></p>' % (href, e(titles[article]))
    return out


def load_module(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def small_image(path, widths=(400, 560)):
    """Smaller WebP copies of a hero screenshot (shown about 278 px wide); remade when the original changes."""
    for width in widths:
        small = path[:-4] + "-%d.webp" % width
        if os.path.exists(small) and os.path.getmtime(small) >= os.path.getmtime(path):
            continue
        from PIL import Image
        im = Image.open(path).convert("RGB")
        im.resize((width, round(im.height * width / im.width)), Image.LANCZOS).save(small, "WEBP", quality=80, method=6)


def main():
    en = load("en")
    for lang in LANGS:
        T = load(lang)
        missing = [k for k in en if k not in T] + ["%s.%s" % (s, k) for s in SLUGS for k in en["profs"][s] if k not in T["profs"].get(s, {})]
        if missing:
            raise SystemExit("%s: missing %s" % (lang, missing))
        for slug in SLUGS:
            small_image(os.path.join(ROOT, "assets", "screenshots", "for", lang, slug + ".jpg"))
            out = os.path.join(ROOT, url(lang, slug).strip("/"), "index.html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8", newline="\n").write(page(lang, slug, T, T["profs"]))
    print("for-pages: %d" % (len(LANGS) * len(SLUGS)))


if __name__ == "__main__":
    main()
