#!/usr/bin/env python3
"""Checks translation files against the English strings.

    python3 _i18n/check.py hu de ...     (no arguments: every _i18n/<lang>.json)

Reports, per language: invalid JSON, missing or unknown keys, HTML tags that differ from the
English (same tags with the same attributes must appear, in any order), lost {n} placeholders,
plural objects without "other", and strings left identical to the English (a hint, not an error)."""
import json, os, re, sys
from collections import Counter

I18N = os.path.dirname(os.path.abspath(__file__))
EN = json.load(open(os.path.join(I18N, "en.json"), encoding="utf-8"))
RT = json.load(open(os.path.join(I18N, "runtime.en.json"), encoding="utf-8"))
TAG = re.compile(r"<[^>]+>")


def check(lang):
    path = os.path.join(I18N, lang + ".json")
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        return ["invalid JSON: %s" % e], 0
    errs, same = [], 0
    text, rt = d.get("text", {}), d.get("runtime", {})
    for k in EN:
        if k not in text:
            errs.append("missing text %s: %s" % (k, EN[k][:60]))
            continue
        a, b = Counter(TAG.findall(EN[k])), Counter(TAG.findall(text[k]))
        if a != b:
            errs.append("tags differ %s: en %s / %s %s" % (k, sorted(a.elements()), lang, sorted(b.elements())))
        if re.search(r"<(?![/a-zA-Z!])", text[k]):
            errs.append("stray < in %s" % k)
        if text[k].strip() == EN[k].strip() and len(EN[k]) > 12:
            same += 1
    for k in text:
        if k not in EN:
            errs.append("unknown text key %s" % k)
    for k, v in RT.items():
        if k not in rt:
            errs.append("missing runtime %s" % k)
            continue
        t = rt[k]
        if isinstance(v, dict):
            if not isinstance(t, dict) or "other" not in t:
                errs.append("runtime %s must be an object with at least \"other\"" % k)
            elif any("{n}" not in x for x in t.values()):
                errs.append("runtime %s: every form needs {n}" % k)
        elif "{n}" in v and (not isinstance(t, (str, dict)) or "{n}" not in json.dumps(t)):
            errs.append("runtime %s lost {n}" % k)
        elif not isinstance(t, (str, dict)):
            errs.append("runtime %s must be a string" % k)
    return errs, same


def main():
    langs = sys.argv[1:] or sorted(f[:-5] for f in os.listdir(I18N)
                                   if f.endswith(".json") and f not in ("en.json", "runtime.en.json"))
    bad = 0
    for l in langs:
        errs, same = check(l)
        print("%-8s %s%s" % (l, "OK" if not errs else "%d problem(s)" % len(errs),
                             "  (%d strings identical to English)" % same if same else ""))
        for e in errs[:40]:
            print("    " + e)
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
