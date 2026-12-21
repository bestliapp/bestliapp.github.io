"""Swaps the founding-offer sentences ("Sign up before 1 January 2027 ...") for the standard offer.

    python _i18n/switch_2027.py

Run on or after 1 January 2027 (.github/workflows/offer-switch.yml does it). It edits the English
source pages, moves every language's translation to the new text's key (from offer-switch/2027.json),
and rebuilds the language pages, the /for/ pages and the sitemap. It also removes the founding-offer
countdown (home and Pricing: the .cd block, its style and script) and its translations ("drop" in
offer-switch/2027.json). Running it again changes nothing.
"""
import datetime, glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build  # noqa: E402  (PAGES, key_of)


def main():
    if datetime.date.today() < datetime.date(2027, 1, 1) and "--force" not in sys.argv:
        print("Before 1 January 2027: nothing to do (use --force to test).")
        return
    data = json.load(open(os.path.join(HERE, "offer-switch", "2027.json"), encoding="utf-8"))
    old, new = data["old"], data["new"]
    drop = [build.key_of(t) for t in data.get("drop", [])]
    countdown = re.compile(r'<!--cd-->.*?<!--/cd-->|<style id="cd-css">.*?</style>|<script id="cd-js">.*?</script>', re.S)
    changed = 0
    for page in build.PAGES:
        page = page["src"]
        p = os.path.join(ROOT, page)
        s = open(p, encoding="utf-8", newline="").read()
        t = s
        # Longest first: the calculator note starts with the hero pill's text.
        for k, text in sorted(old.items(), key=lambda kv: -len(kv[1])):
            t = t.replace(text, new["en"][k])
        t = countdown.sub("", t)
        if t != s:
            open(p, "w", encoding="utf-8", newline="").write(t)
            changed += 1
    for f in sorted(glob.glob(os.path.join(HERE, "*.json"))):
        lang = os.path.basename(f)[:-5]
        if lang not in new or lang == "en":
            continue
        d = json.load(open(f, encoding="utf-8"))
        for k, text in old.items():
            d["text"].pop(build.key_of(text), None)
            d["text"][build.key_of(new["en"][k])] = new[lang][k]
        for k in drop:
            d["text"].pop(k, None)
        with open(f, "w", encoding="utf-8", newline="\n") as out:
            json.dump(d, out, ensure_ascii=False, indent=1)
            out.write("\n")
    print("English pages changed:", changed)
    for script in ("_seo/build_for.py", "_i18n/build.py"):
        subprocess.run([sys.executable, "-I", os.path.join(ROOT, script)], check=True)
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "check.py")], check=True)


if __name__ == "__main__":
    main()
