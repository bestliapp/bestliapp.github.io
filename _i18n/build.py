#!/usr/bin/env python3
"""Translated copies of the website, built from the English pages.

The English pages are the source (the PAGES list below: index.html, features/, pricing/, whats-new/, ideas/, faq/, about/ and
delete-account/). The header, footer, styles and scripts are copied in each of them, so a change
there has to be made in every page. Edit them as usual, then run

    python3 _i18n/build.py

from the repository root. It
  1. collects every piece of visible text (and alt/aria-label/meta text) of the English pages into
     _i18n/en.json, keyed by a hash of the English text, together with the strings of the small
     pages that are translated in the browser (_i18n/runtime.en.json);
  2. writes /<lang>/index.html and /<page>/<lang>/index.html for every page and language in LANGS,
     using _i18n/<lang>.json. Text that has no translation yet stays in English and is listed;
  3. writes assets/i18n-runtime.js (reset-password, get and business-link pages);
  4. refreshes canonical/hreflang links, the language menus and sitemap.xml.

Changing an English sentence changes its key, so the old translation is no longer used and the
build lists the key as missing for each language until it is translated."""
import glob, hashlib, html, json, os, re, subprocess, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.join(ROOT, "_i18n")
BASE = "https://bestli.app"

# Same order and names as the guide's language menu.
LANGS = [("en", "English"), ("hu", "Magyar"), ("de", "Deutsch"), ("fr", "Français"), ("it", "Italiano"),
         ("es", "Español"), ("nl", "Nederlands"), ("pt", "Português"), ("da", "Dansk"), ("sv", "Svenska"),
         ("no", "Norsk"), ("fi", "Suomi"), ("pl", "Polski"), ("cs", "Čeština"), ("sk", "Slovenčina"),
         ("sl", "Slovenščina"), ("hr", "Hrvatski"), ("sr", "Српски"), ("sr-Latn", "Srpski (latinica)"),
         ("bg", "Български"), ("ro", "Română"), ("el", "Ελληνικά"), ("et", "Eesti"), ("lv", "Latviešu"),
         ("lt", "Lietuvių"), ("ru", "Русский"), ("uk", "Українська"), ("tr", "Türkçe"), ("hi", "हिन्दी"),
         ("th", "ไทย"), ("ja", "日本語"), ("ko", "한국어"), ("zh-Hans", "简体中文")]
CODES = [c for c, _ in LANGS]

# Pages built per language: English source, URL of the English page, URL pattern of the others.
PAGES = [
    {"src": "index.html", "url": "/", "lang_url": "/{l}/"},
    {"src": "delete-account/index.html", "url": "/delete-account/", "lang_url": "/delete-account/{l}/"},
    {"src": "features/index.html", "url": "/features/", "lang_url": "/features/{l}/"},
    {"src": "pricing/index.html", "url": "/pricing/", "lang_url": "/pricing/{l}/"},
    {"src": "whats-new/index.html", "url": "/whats-new/", "lang_url": "/whats-new/{l}/"},
    {"src": "ideas/index.html", "url": "/ideas/", "lang_url": "/ideas/{l}/"},
    {"src": "faq/index.html", "url": "/faq/", "lang_url": "/faq/{l}/"},
    {"src": "about/index.html", "url": "/about/", "lang_url": "/about/{l}/"},
    {"src": "guide/index.html", "url": "/guide/", "lang_url": "/guide/{l}/"},
]
# Hand-written sections that already exist per language (folder name per language code).
SECTIONS = {
    "privacy": {c: ("sr" if c == "sr-Latn" else c) for c in CODES},
    "terms": {c: ("sr" if c == "sr-Latn" else c) for c in CODES},
}

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
INLINE = {"a", "strong", "em", "b", "i", "br", "small", "span", "code", "sup", "sub", "u", "mark", "abbr", "time", "s"}
OPAQUE = {"script", "style", "svg", "noscript", "select"}
ATTRS = ["alt", "aria-label", "title", "placeholder", "data-alt", "data-caption", "data-ios", "data-android", "data-label"]
META = {("name", "description"), ("property", "og:title"), ("property", "og:description")}
KEEP = {"Bestli", "Instagram", "@bestliapp", "bestli.app", "App Store", "Google Play", "Bestli - Book Appointments"}


def key_of(text):
    return "h" + hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]


class Node:
    def __init__(self, tag=None, attrs=None, start="", end=""):
        self.tag, self.attrs, self.start, self.end, self.children = tag, dict(attrs or []), start, end, []


class Tree(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.root = Node()
        self.stack = [self.root]
        self.feed(src)
        self.close()

    def add(self, x):
        self.stack[-1].children.append(x)

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.get_starttag_text())
        self.add(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self.add(Node(tag, attrs, self.get_starttag_text()))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                self.stack[i].end = "</%s>" % tag
                del self.stack[i:]
                return
        self.add("</%s>" % tag)

    def handle_data(self, d): self.add(d)
    def handle_entityref(self, n): self.add("&%s;" % n)
    def handle_charref(self, n): self.add("&#%s;" % n)
    def handle_comment(self, d): self.add("<!--%s-->" % d)
    def handle_decl(self, d): self.add("<!%s>" % d)
    def handle_pi(self, d): self.add("<?%s>" % d)


def ser(x):
    if isinstance(x, str):
        return x
    return x.start + "".join(ser(c) for c in x.children) + x.end


def plain(raw):
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).strip()


def translatable(raw):
    t = plain(raw)
    return bool(re.search(r"[^\W\d_]", t)) and t not in KEEP and not re.fullmatch(r"\S+@\S+", t)


def is_inline(x):
    if isinstance(x, str):
        return True
    return x.tag in INLINE and all(is_inline(c) for c in x.children)


def walk(node, tr, found):
    """Rebuilds node's children with text replaced by tr(raw) and records every segment in found."""
    out = []
    runs, cur = [], []
    for c in node.children:
        if is_inline(c):
            cur.append(c)
        else:
            runs.append(cur); runs.append(c); cur = []
    runs.append(cur)
    for r in runs:
        if isinstance(r, Node):
            out.append(elem(r, tr, found))
            continue
        direct = any(isinstance(c, str) and not c.startswith("<") and plain(c) for c in r)
        raw = "".join(ser(c) for c in r)
        if direct and translatable(raw):
            lead = raw[: len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()):]
            body = raw.strip()
            found.append(body)
            out.append(lead + tr(body) + trail)
        else:
            out.extend(elem(c, tr, found) if isinstance(c, Node) else c for c in r)
    return "".join(out)


def start_tag(n, tr, found):
    s = n.start
    names = list(ATTRS)
    if n.tag == "meta" and any((a, n.attrs.get(a)) in META for a in ("name", "property")):
        names.append("content")
    for a in names:
        m = re.search(r'(\s%s=")([^"]*)(")' % re.escape(a), s)
        if not m or not translatable(m.group(2)):
            continue
        text = html.unescape(m.group(2))
        found.append(text)
        new = tr(text, attr=True)
        if new is not None:
            s = s[: m.start(2)] + new + s[m.end(2):]
    return s


def elem(n, tr, found):
    start = start_tag(n, tr, found)
    if n.tag in OPAQUE:
        if n.tag == "script" and n.attrs.get("type") == "application/ld+json":
            pass
        return start + "".join(ser(c) for c in n.children) + n.end
    if n.tag == "title":
        raw = "".join(ser(c) for c in n.children).strip()
        found.append(raw)
        return start + tr(raw) + n.end
    return start + walk(n, tr, found) + n.end


def segments(src):
    found = []
    doc = Tree(src).root
    "".join(elem(c, lambda t, attr=False: t, found) if isinstance(c, Node) else c for c in doc.children)
    return found


def render(src, table):
    """table: key -> translation. Returns (html, missing English strings)."""
    missing = []

    def tr(text, attr=False):
        t = table.get(key_of(text))
        if t is None:
            missing.append(text)
            t = text
        if attr:
            return html.escape(t, quote=True).replace("&#x27;", "&#39;")
        return t

    doc = Tree(src).root
    found = []
    out = "".join(elem(c, tr, found) if isinstance(c, Node) else c for c in doc.children)
    return out, missing


# ---- per-language rewriting -------------------------------------------------------------------

def lang_url(page, l):
    return page["url"] if l == "en" else page["lang_url"].format(l=l)


def head_links(page, l):
    links = '<link rel="canonical" href="%s%s">' % (BASE, lang_url(page, l))
    links += "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (c, BASE, lang_url(page, c)) for c in CODES)
    links += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, page["url"])
    return links


def menu_options(page, l):
    return "".join('<option value="%s"%s>%s</option>' % (lang_url(page, c), " selected" if c == l else "", name)
                   for c, name in LANGS)


FOR_LANGS = ("hu", "de", "da", "nl", "es")


def localize_links(s, l):
    if l == "en":
        return s
    for sec, folders in SECTIONS.items():
        s = s.replace('href="/%s/"' % sec, 'href="/%s/%s/"' % (sec, folders[l]))
    s = s.replace('href="/delete-account/"', 'href="/delete-account/%s/"' % l)
    s = s.replace('class="brand" href="/"', 'class="brand" href="/%s/"' % l)
    # Links between the homepage and its sub-pages (/features/, /faq/, /about/), with or without #anchor.
    s = re.sub(r'href="/(features/|pricing/|whats-new/|ideas/|faq/|about/|)(#[^"]*)?"', lambda m: 'href="/%s%s/%s"' % (m.group(1), l, m.group(2) or ""), s)
    # The footer's "Booking app for" row: /for/ pages exist in a few languages (_seo/build_for.py).
    if l in FOR_LANGS:
        s = re.sub(r'href="/for/([a-z-]+/)"', r'href="/%s/for/\1"' % l, s)
    return s


AUTO_LD = re.compile(r'<script type="application/ld\+json" id="ld-auto">.*?</script>', re.S)


def structured_data(page, s, l):
    """FAQPage on the FAQ page and the app's offers on Pricing, built from the page's own
    (translated) text, so the markup always matches what the page shows."""
    s = AUTO_LD.sub("", s)
    url = BASE + lang_url(page, l)
    ld = None
    if page["src"] == "faq/index.html":
        qa = re.findall(r'<details class="qa"><summary><span>(.*?)</span>.*?<div class="ans">(.*?)</div></details>', s, re.S)
        if qa:
            ld = {"@context": "https://schema.org", "@type": "FAQPage", "url": url, "inLanguage": l, "mainEntity": [
                {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in qa]}
    elif page["src"] == "pricing/index.html":
        month = {"@type": "UnitPriceSpecification", "priceCurrency": "USD", "billingDuration": "P1M", "unitCode": "MON"}
        ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Bestli", "url": url, "inLanguage": l,
              "applicationCategory": "BusinessApplication", "operatingSystem": "iOS, Android",
              "offers": [
                  {"@type": "Offer", "price": "0", "priceCurrency": "USD", "category": "clients"},
                  {"@type": "Offer", "price": "8.99", "priceCurrency": "USD", "category": "business subscription",
                   "priceSpecification": dict(month, price="8.99")},
                  {"@type": "Offer", "price": "4.99", "priceCurrency": "USD", "category": "founding member, first year",
                   "priceValidUntil": "2026-12-31", "priceSpecification": dict(month, price="4.99")},
              ]}
    blocks = [ld] if ld else []
    if page["url"] != "/":
        # Home › this page, named as the page's own navigation link reads in this language.
        m = re.search(r'<a [^>]*href="%s"[^>]*>([^<]+)</a>' % re.escape(page["url"]), s)
        name = plain(m.group(1)) if m else plain(re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))
        blocks.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Bestli", "item": BASE + lang_url(PAGES[0], l)},
            {"@type": "ListItem", "position": 2, "name": name, "item": url}]})
    for b in blocks:
        tag = '<script type="application/ld+json" id="ld-auto">%s</script>' % json.dumps(b, ensure_ascii=False).replace("</", "<\\/")
        s = s.replace("</head>", tag + "</head>", 1)
    return s


OG_LOCALE = {"en": "en_US", "hu": "hu_HU", "de": "de_DE", "fr": "fr_FR", "it": "it_IT", "es": "es_ES", "nl": "nl_NL",
             "pt": "pt_PT", "da": "da_DK", "sv": "sv_SE", "no": "nb_NO", "fi": "fi_FI", "pl": "pl_PL", "cs": "cs_CZ",
             "sk": "sk_SK", "sl": "sl_SI", "hr": "hr_HR", "sr": "sr_RS", "sr-Latn": "sr_RS", "bg": "bg_BG", "ro": "ro_RO",
             "el": "el_GR", "et": "et_EE", "lv": "lv_LV", "lt": "lt_LT", "ru": "ru_RU", "uk": "uk_UA", "tr": "tr_TR",
             "hi": "hi_IN", "th": "th_TH", "ja": "ja_JP", "ko": "ko_KR", "zh-Hans": "zh_CN"}


def og_locale(s, l):
    s = re.sub(r'<meta property="og:locale" content="[^"]*">', "", s)
    if 'property="og:type"' not in s:
        return s
    return re.sub(r'(<meta property="og:type"[^>]*>)', r'\1<meta property="og:locale" content="%s">' % OG_LOCALE[l], s, count=1)


def finish(page, s, l):
    s = re.sub(r'<html lang="[^"]*"', '<html lang="%s"' % l, s, count=1)
    s = re.sub(r'<link rel="canonical"[^>]*>(?:<link rel="alternate" hreflang[^>]*>)*', lambda m: head_links(page, l), s, count=1)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + BASE + lang_url(page, l), s, count=1)
    # The share image in the page's language (made by _seo/og.py), where there is one.
    if os.path.isfile(os.path.join(ROOT, "assets", "og", l + ".jpg")):
        s = s.replace("/assets/og/en.jpg", "/assets/og/%s.jpg" % l)
    s = re.sub(r'(<select[^>]*data-lang-menu[^>]*>).*?(</select>)', lambda m: m.group(1) + menu_options(page, l) + m.group(2), s, count=1, flags=re.S)
    if l != "en":
        s = re.sub(r'<script id="lang-redirect">.*?</script>', "", s, count=1, flags=re.S)
    return localize_links(og_locale(structured_data(page, s, l), l), l)


def redirect_script(pattern, avail):
    """English page only: send a first-time visitor to their system language. A language picked
    from a language menu is remembered (consent.js) and wins; crawlers always get English."""
    return ('<script id="lang-redirect">(function(){try{var A=%s,P="%s",s=null,c=null;'
            'if(/bot|crawl|spider|slurp|lighthouse|headless/i.test(navigator.userAgent))return;'
            'try{s=localStorage.getItem("bestli-lang")}catch(e){}'
            'function f(t){t=String(t||"").toLowerCase();var b=t.split("-")[0],m=b==="zh"?"zh-Hans":b==="sr"?(/latn/.test(t)?"sr-Latn":"sr"):(b==="nb"||b==="nn")?"no":b;'
            'if(A.indexOf(m)<0&&m==="sr-Latn")m="sr";return A.indexOf(m)>=0?m:null}'
            'if(s)c=f(s);else{var l=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||""];'
            'for(var i=0;i<l.length;i++){if(String(l[i]).toLowerCase().split("-")[0]==="en")break;c=f(l[i]);if(c)break}}'
            'if(c&&c!=="en")location.replace(P.replace("{l}",c)+location.search+location.hash)}catch(e){}})();</script>'
            % (json.dumps(avail, separators=(",", ":")), pattern))


def with_redirect(s, pattern, avail):
    s = re.sub(r'<script id="lang-redirect">.*?</script>', "", s, count=1, flags=re.S)
    m = re.search(r'<meta charset="utf-8">', s) or re.search(r"<head>", s)
    assert m
    return s[: m.end()] + redirect_script(pattern, avail) + s[m.end():]


def sections():
    """English section pages get the redirect; translated ones get a logo link to their homepage."""
    for sec, folders in SECTIONS.items():
        avail = ["en"] + sorted(set(folders.values()) - {"en"})
        f = "%s/index.html" % sec
        s = open(f, encoding="utf-8").read()
        open(f, "w", encoding="utf-8").write(with_redirect(s, "/%s/{l}/" % sec, avail))
        for c in CODES[1:]:
            f = "%s/%s/index.html" % (sec, folders[c])
            s = open(f, encoding="utf-8").read()
            home = c if folders[c] == c else folders[c]
            s = s.replace('class="brand" href="/"', 'class="brand" href="/%s/"' % home)
            open(f, "w", encoding="utf-8").write(s)


# ---- runtime strings for the small pages ------------------------------------------------------

RUNTIME_JS = """/* Generated by _i18n/build.py from _i18n/runtime.*.json - do not edit by hand.
 * Picks the visitor's system language (navigator.languages) and fills every [data-i18n] element;
 * scripts can call BL_T(key) and BL_N(key, n) (plural forms). */
(function () {
  var S = %s;
  function pick() {
    var ls = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || "en"];
    for (var i = 0; i < ls.length; i++) { var c = BL_CODE(ls[i], S); if (c) return c; }
    return "en";
  }
  window.BL_CODE = function (tag, avail) {
    var t = String(tag || "").toLowerCase(), b = t.split("-")[0], has = function (c) { return Array.isArray(avail) ? avail.indexOf(c) >= 0 : !!avail[c]; };
    if (b === "en") return "en";
    if (b === "zh") return has("zh-Hans") ? "zh-Hans" : null;
    if (b === "sr") return (/latn/.test(t) && has("sr-Latn")) ? "sr-Latn" : (has("sr") ? "sr" : null);
    if (b === "nb" || b === "nn" || b === "no") return has("no") ? "no" : null;
    return has(b) ? b : null;
  };
  var L = window.BL_LANG = pick(), T = S[L] || S.en;
  document.documentElement.lang = L;
  window.BL_T = function (k) { return T[k] != null ? T[k] : S.en[k]; };
  window.BL_N = function (k, n) {
    var v = BL_T(k), c = "other";
    try { c = new Intl.PluralRules(L).select(n); } catch (e) {}
    var f = typeof v === "object" ? (v[c] || v.other) : v;
    return String(f).replace("{n}", n);
  };
  function apply() {
    var els = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < els.length; i++) { var v = BL_T(els[i].getAttribute("data-i18n")); if (v != null) els[i].textContent = v; }
    var a = document.querySelectorAll("[data-i18n-alt]");
    for (var j = 0; j < a.length; j++) { var w = BL_T(a[j].getAttribute("data-i18n-alt")); if (w != null) a[j].alt = w; }
    var t = document.querySelector("meta[name=bl-title]");
    if (t) document.title = BL_T(t.content);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", apply); else apply();
})();
"""


def build_runtime(tables, report):
    en = json.load(open(os.path.join(I18N, "runtime.en.json"), encoding="utf-8"))
    out = {"en": en}
    for c in CODES[1:]:
        t = tables[c].get("runtime", {})
        miss = [k for k in en if k not in t]
        if miss:
            report.setdefault(c, []).extend("runtime:" + k for k in miss)
        out[c] = {k: t[k] for k in en if k in t}
    js = RUNTIME_JS % json.dumps(out, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    open(os.path.join(ROOT, "assets/i18n-runtime.js"), "w", encoding="utf-8").write(js)


# ---- sitemap ----------------------------------------------------------------------------------

def lastmod(path):
    d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return d or subprocess.run(["date", "+%F"], capture_output=True, text=True).stdout.strip()


def sitemap():
    urls = []
    for page in PAGES:
        for c in CODES:
            u = lang_url(page, c)
            urls.append((u, u.strip("/") + "/index.html" if u != "/" else "index.html"))
    for sec in SECTIONS:
        urls.append(("/%s/" % sec, "%s/index.html" % sec))
        for d in sorted(set(SECTIONS[sec].values()) - {"en"}):
            urls.append(("/%s/%s/" % (sec, d), "%s/%s/index.html" % (sec, d)))
    # Per-profession landing pages written by _seo/build_for.py (/for/<slug>/, /<lang>/for/<slug>/).
    for f in sorted(glob.glob(os.path.join(ROOT, "for", "*", "index.html")) + glob.glob(os.path.join(ROOT, "*", "for", "*", "index.html"))):
        rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
        urls.append(("/" + rel[: -len("index.html")], rel))
    # Guide articles written by _seo/build_guides.py; drafts carry noindex and stay out.
    for f in sorted(glob.glob(os.path.join(ROOT, "guides", "*", "index.html")) + glob.glob(os.path.join(ROOT, "*", "guides", "*", "index.html"))):
        if 'name="robots" content="noindex"' not in open(f, encoding="utf-8").read():
            rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
            urls.append(("/" + rel[: -len("index.html")], rel))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    lines += ["  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>" % (BASE, u, lastmod(f)) for u, f in urls]
    lines.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    return len(urls)


# ---- main -------------------------------------------------------------------------------------

def main():
    os.chdir(ROOT)
    srcs = {p["src"]: open(p["src"], encoding="utf-8").read() for p in PAGES}
    en = {}
    for p in PAGES:
        for text in segments(srcs[p["src"]]):
            en[key_of(text)] = text
    json.dump(en, open(os.path.join(I18N, "en.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    if sys.argv[1:] == ["extract"]:
        print("%d strings, %d words" % (len(en), sum(len(plain(v).split()) for v in en.values())))
        return

    tables, report = {}, {}
    for c in CODES[1:]:
        f = os.path.join(I18N, c + ".json")
        tables[c] = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
    for p in PAGES:
        src = srcs[p["src"]]
        open(p["src"], "w", encoding="utf-8").write(with_redirect(finish(p, src, "en"), p["lang_url"], CODES))
        for c in CODES[1:]:
            out, missing = render(src, tables[c].get("text", {}))
            dest = lang_url(p, c).strip("/") + "/index.html"
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            open(dest, "w", encoding="utf-8").write(finish(p, out, c))
            report.setdefault(c, []).extend(key_of(m) for m in missing)
    build_runtime(tables, report)
    sections()
    n = sitemap()
    print("sitemap: %d pages" % n)
    for c, miss in report.items():
        if miss:
            print("%s: %d untranslated" % (c, len(set(miss))))


if __name__ == "__main__":
    main()
