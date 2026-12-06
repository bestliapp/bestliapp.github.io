# Translating the Bestli website

Bestli is a booking app for appointment-based businesses (salons, physios, tutors, coaches …),
free for clients; businesses pay a subscription. The website's English pages are the source;
`_i18n/build.py` turns them into one copy per language using `_i18n/<lang>.json`.

## What to translate

* `_i18n/en.json` – the homepage and the account-deletion page, as `key: English`.
* `_i18n/runtime.en.json` – short strings of small pages (password reset, payment result,
  business links) shown in the browser's language.

Write `_i18n/<lang>.json` in this shape (UTF-8, valid JSON, every key of both files):

```json
{
 "text":    { "h0254b91113": "…", "…": "…" },
 "runtime": { "reset.title": "…", "biz.reviews": {"one": "{n} …", "other": "{n} …"} }
}
```

If the file already exists, keep its existing `text` entries and add the missing ones.

Check it with `python3 _i18n/check.py <lang>` (run from the repository root) and fix everything it
reports. "identical to English" is only a hint – brand names may stay English.

## Rules

* **Terminology comes from the app.** `/var/mnt/data/Files/Projects/Bookli_Android-main/app/src/main/assets/strings/<lang>.json`
  maps the app's English UI text to the language (e.g. category names such as "Hair & barber",
  "Physiotherapy", tab and screen names such as "Discover", "Bookings", "Founding members",
  setting names such as "Export my data", "Delete account"). Where the website names something
  from the app, use exactly the app's word. Look terms up with `grep` or a short script instead
  of reading the whole file.
* **Register and tone** follow the existing guide in the same language,
  `guide/<lang>/index.html` (e.g. du/Sie, tu/vous, te/Ön). Read its first screen to match it.
  The tone is plain, friendly and direct; short sentences; no marketing hype.
* **HTML stays intact.** Some strings contain tags such as `<strong>…</strong>`, `<br>`,
  `<span>…</span>`, `<small>…</small>` or `<a href="…">…</a>`. Keep every tag with exactly the
  same attributes (you may move a tag within the sentence). Keep `href` values unchanged.
  Where the English writes an entity such as `&amp;` or `&#x27;`, write the character as an
  entity (`&amp;`) or plainly (`'`), never introduce a bare `<`.
* **Keep as they are:** Bestli, App Store, Google Play, Apple, Google, iPhone, iPad, Android,
  CSV, VAT may be translated to the local term for VAT (e.g. ÁFA, MwSt., moms), email addresses,
  URLs. Prices stay in dollars exactly as written (`$4.99`, `$8.99`, `$0`); translate "/month".
* **Dates** in the local format and with local month names (e.g. "1 February 2027" →
  "2027. február 1." in Hungarian, "1. Februar 2027" in German).
* **First person:** the "Who makes Bestli" section is written by Zsolt, the developer, in the
  first person – keep it personal ("Hi, I'm Zsolt.").
* **Plural forms** (`biz.reviews`): give the CLDR cardinal categories the language uses, each
  with `{n}`: one/other (hu, de, nl, sv, da, no, fi, et, it, es, pt, bg, el, tr, hi),
  one/many/other (fr), one/few/other (ro, hr, sr, sr-Latn), one/two/few/other (sl),
  one/few/many/other (pl, cs, sk, ru, uk, lt), zero/one/other (lv), other only (ja, ko, zh-Hans, th).
  `biz.minutes` is a string like "{n} perc".
* Short labels (buttons, chips, menu items, aria-labels such as "Close", "Back to top",
  "Enlarge: Booking") must stay short. Screenshot captions have the form "Screen — description";
  keep the dash.
* `sr` is Serbian in Cyrillic, `sr-Latn` the same text in Latin script, `zh-Hans` Simplified
  Chinese, `no` Norwegian Bokmål.
