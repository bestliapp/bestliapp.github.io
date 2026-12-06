#!/usr/bin/env python3
"""Prints a language's translations in page order, next to the English, for proofreading.

    python3 _i18n/review.py da            # homepage, then the account-deletion page, then runtime strings
Each line: key, then the English, then the translation (tab-separated)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

lang = sys.argv[1]
os.chdir(build.ROOT)
d = json.load(open("_i18n/%s.json" % lang, encoding="utf-8"))
seen = set()
for p in build.PAGES:
    print("# ---- %s" % p["src"])
    for text in build.segments(open(p["src"], encoding="utf-8").read()):
        k = build.key_of(text)
        if k in seen:
            continue
        seen.add(k)
        print("%s\t%s\t%s" % (k, text, d["text"].get(k, "(MISSING)")))
print("# ---- runtime (password reset, payment result, business link pages)")
for k, v in json.load(open("_i18n/runtime.en.json", encoding="utf-8")).items():
    print("%s\t%s\t%s" % (k, json.dumps(v, ensure_ascii=False), json.dumps(d.get("runtime", {}).get(k), ensure_ascii=False)))
