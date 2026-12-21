# Draws one app-style phone screen per profession and language for the /for/ pages.
# Output: assets/screenshots/for/<lang>/<slug>.jpg (700x1517, like the real screenshots).
# Usage: python _seo/illus.py [slug ...]   (needs Microsoft Edge; serves the site on a local port)
import http.server, os, socketserver, subprocess, sys, threading, json, html
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STR = os.path.join(os.path.dirname(ROOT), "Bookli_Android", "app", "src", "main", "assets", "strings")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
LANGS = ["en", "hu", "de", "da", "nl", "es"]
SLUGS = ["hair-salons", "nail-salons", "beauty-salons", "massage", "yoga-pilates", "personal-trainers",
         "tutors", "photographers", "cleaning", "small-business"]
e = html.escape

UI_KEYS = ["Book Appointment", "Cancel", "Staff", "No preference", "Available times", "Date", "Close",
           "Group class", "Choose a session", "%lld places left", "1 place left", "Full", "Good morning",
           "Today", "This month", "Rating", "Upcoming", "Next 14 days", "Next:", "Average", "All staff",
           "Confirmed", "Pending", "Completed", "Online", "Reviews", "Services", "Book", "per person",
           "Join waitlist", "min", "Open now", "Packages", "Dashboard", "Bookings", "Clients", "Revenue",
           "Settings", "reviews", "Service", "Notes"]


def ui(lang):
    out = {k: k for k in UI_KEYS}
    if lang != "en":
        d = json.load(open(os.path.join(STR, lang + ".json"), encoding="utf-8"))
        for k in UI_KEYS:
            out[k] = d.get(k, k)
    return out


def money(lang, usd):
    if lang == "hu":
        step = 500 if usd * 210 >= 5000 else 100
        v = int(round(usd * 210.0 / step) * step)
        return "{:,}".format(v).replace(",", "\u202f") + "\u00a0Ft"
    if lang == "da":
        return "{:,}".format(int(round(usd * 7 / 5.0) * 5)).replace(",", ".") + "\u00a0kr"
    if lang == "en":
        return "${:,}".format(usd)
    v = int(round(usd * 0.9))
    return "€\u00a0%d" % v if lang == "nl" else "%d\u00a0€" % v


DAYS = {"en": "Mon Tue Wed Thu Fri Sat Sun", "hu": "H K Sze Cs P Szo V",
        "de": "Mo. Di. Mi. Do. Fr. Sa. So.", "da": "man. tirs. ons. tors. fre. lør. søn.",
        "nl": "ma di wo do vr za zo", "es": "lun mar mié jue vie sáb dom"}
JAN = {"en": "Jan", "hu": "jan.", "de": "Jan.", "da": "jan.", "nl": "jan", "es": "ene"}


def day(lang, d):  # a day in January 2027; 1 Jan 2027 is a Friday
    wd = DAYS[lang].split()[(d + 3) % 7]
    m = JAN[lang]
    return {"en": "%s, %s %d" % (wd, m, d), "hu": "%s %d., %s" % (m, d, wd),
            "de": "%s, %d. %s" % (wd, d, m), "da": "%s %d. %s" % (wd, d, m),
            "nl": "%s %d %s" % (wd, d, m), "es": "%s, %d %s" % (wd, d, m)}[lang]


# Names and service names per language
C = {
 "en": dict(clients=["Emma Clarke", "Olivia Reed", "Liam Foster", "Sophia Hayes", "Noah Bennett", "Mia Turner"],
            staff=["Anna", "Mark", "Julia"],
            hair=["Women's cut & blow-dry", "Men's cut", "Cut & beard trim", "Colour", "Balayage"],
            nail_biz="Luna Nails", nail_cat="Nails",
            nail=["Gel manicure", "Gel removal + new set", "Nail extensions", "Nail art (per nail)", "Pedicure"],
            facial="Deep-cleansing facial",
            spa="Calm Massage & Spa", mass=["Swedish massage", "Hot stone massage", "Sports massage", "Back & neck massage"],
            yoga="Morning vinyasa yoga",
            pt=["Personal training 1:1", "Small group training", "Online coaching"]),
 "hu": dict(clients=["Kovács Anna", "Nagy Eszter", "Szabó Bence", "Tóth Réka", "Horváth Dávid", "Varga Lilla"],
            staff=["Anna", "Márk", "Júlia"],
            hair=["Női hajvágás és szárítás", "Férfi hajvágás", "Hajvágás + szakáll", "Festés", "Balayage"],
            nail_biz="Luna Nails", nail_cat="Köröm",
            nail=["Géllakk manikűr", "Géllakk leoldás + új", "Műköröm építés", "Díszítés (körmönként)", "Pedikűr"],
            facial="Mélytisztító arckezelés",
            spa="Nyugalom Masszázs", mass=["Svédmasszázs", "Forróköves masszázs", "Sportmasszázs", "Hát- és nyakmasszázs"],
            yoga="Reggeli vinyasa jóga",
            pt=["Személyi edzés 1:1", "Kiscsoportos edzés", "Online coaching"]),
 "de": dict(clients=["Lena Fischer", "Sarah Wagner", "Jonas Becker", "Laura Schulz", "Felix Hoffmann", "Mia Koch"],
            staff=["Anna", "Markus", "Julia"],
            hair=["Damenhaarschnitt & Föhnen", "Herrenhaarschnitt", "Haarschnitt + Bart", "Färben", "Balayage"],
            nail_biz="Luna Nails", nail_cat="Nägel",
            nail=["Shellac-Maniküre", "Ablösen + neuer Shellac", "Nagelverlängerung", "Nail Art (pro Nagel)", "Pediküre"],
            facial="Tiefenreinigende Gesichtsbehandlung",
            spa="Ruhepol Massage", mass=["Klassische Massage", "Hot-Stone-Massage", "Sportmassage", "Rücken- & Nackenmassage"],
            yoga="Morgen-Vinyasa-Yoga",
            pt=["Personal Training 1:1", "Kleingruppentraining", "Online-Coaching"]),
 "da": dict(clients=["Emma Jensen", "Ida Nielsen", "Lucas Hansen", "Sofie Pedersen", "William Larsen", "Freja Andersen"],
            staff=["Anna", "Mads", "Julie"],
            hair=["Dameklip & føn", "Herreklip", "Klip + skæg", "Farvning", "Balayage"],
            nail_biz="Luna Nails", nail_cat="Negle",
            nail=["Gelemanicure", "Aftagning + ny gele", "Negleforlængelse", "Neglekunst (pr. negl)", "Pedicure"],
            facial="Dybderensende ansigtsbehandling",
            spa="Ro Massage & Spa", mass=["Svensk massage", "Hot stone-massage", "Sportsmassage", "Ryg- og nakkemassage"],
            yoga="Morgen-vinyasa yoga",
            pt=["Personlig træning 1:1", "Småholdstræning", "Onlinecoaching"]),
 "nl": dict(clients=["Emma de Vries", "Sanne Jansen", "Daan Bakker", "Lotte Visser", "Sem Smit", "Julia Meijer"],
            staff=["Anna", "Mark", "Julia"],
            hair=["Knippen & föhnen dames", "Herenknipbeurt", "Knippen + baard", "Kleuren", "Balayage"],
            nail_biz="Luna Nails", nail_cat="Nagels",
            nail=["Gellak manicure", "Gellak verwijderen + nieuw", "Kunstnagels", "Nail art (per nagel)", "Pedicure"],
            facial="Dieptereinigende gezichtsbehandeling",
            spa="Rust Massage & Spa", mass=["Zweedse massage", "Hotstonemassage", "Sportmassage", "Rug- en nekmassage"],
            yoga="Ochtend vinyasa yoga",
            pt=["Personal training 1-op-1", "Small group training", "Online coaching"]),
 "es": dict(clients=["Lucía García", "Sofía Martínez", "Mateo López", "Valeria Sánchez", "Diego Romero", "Carmen Ruiz"],
            staff=["Ana", "Marcos", "Julia"],
            hair=["Corte y peinado mujer", "Corte hombre", "Corte + barba", "Coloración", "Balayage"],
            nail_biz="Luna Nails", nail_cat="Uñas",
            nail=["Manicura de gel", "Retirar gel + nuevo", "Uñas acrílicas", "Nail art (por uña)", "Pedicura"],
            facial="Limpieza facial profunda",
            spa="Calma Masajes & Spa", mass=["Masaje sueco", "Masaje con piedras calientes", "Masaje deportivo", "Masaje de espalda y cuello"],
            yoga="Yoga vinyasa matutino",
            pt=["Entrenamiento personal 1:1", "Entrenamiento en grupo reducido", "Coaching en línea"]),
}

# The newer pages' names and services, per language.
for _l, _d in {
 "en": {
  "tut": [
   "Maths 1:1",
   "English conversation",
   "Exam prep group"
  ],
  "photo_biz": "Lens & Light Studio",
  "photo_cat": "Photo & video",
  "photo": [
   "Portrait session",
   "Family photoshoot",
   "Business headshots",
   "Product photos",
   "Online consultation"
  ],
  "clean": "Home cleaning (2–3 rooms)",
  "note": "Baker Street 12, 3rd floor. Door code 2580. Please bring eco products.",
  "small_biz": "Nova Studio",
  "small": [
   "Consultation",
   "First appointment",
   "Follow-up session",
   "Consultation"
  ]
 },
 "hu": {
  "tut": [
   "Matek 1:1",
   "Angol társalgás",
   "Érettségi-felkészítő csoport"
  ],
  "photo_biz": "Fény Fotóstúdió",
  "photo_cat": "Fotó és videó",
  "photo": [
   "Portréfotózás",
   "Családi fotózás",
   "Üzleti portré",
   "Termékfotózás",
   "Online konzultáció"
  ],
  "clean": "Lakástakarítás (2–3 szoba)",
  "note": "Fő utca 12., 3. emelet. Kapukód: 2580. Környezetbarát szereket kérek.",
  "small_biz": "Nova Stúdió",
  "small": [
   "Konzultáció",
   "Első alkalom",
   "Követő alkalom",
   "Konzultáció"
  ]
 },
 "de": {
  "tut": [
   "Mathe 1:1",
   "Englisch Konversation",
   "Abi-Vorbereitung Gruppe"
  ],
  "photo_biz": "Lichtblick Fotostudio",
  "photo_cat": "Foto & Video",
  "photo": [
   "Porträtshooting",
   "Familienshooting",
   "Business-Porträts",
   "Produktfotos",
   "Online-Beratung"
  ],
  "clean": "Wohnungsreinigung (2–3 Zimmer)",
  "note": "Hauptstraße 12, 3. OG. Türcode 2580. Bitte Öko-Reiniger mitbringen.",
  "small_biz": "Nova Studio",
  "small": [
   "Beratung",
   "Ersttermin",
   "Folgetermin",
   "Beratung"
  ]
 },
 "da": {
  "tut": [
   "Matematik 1:1",
   "Engelsk samtale",
   "Eksamenshold"
  ],
  "photo_biz": "Lys & Linse Studio",
  "photo_cat": "Foto & video",
  "photo": [
   "Portrætsession",
   "Familiefotografering",
   "Erhvervsportrætter",
   "Produktfotos",
   "Onlinekonsultation"
  ],
  "clean": "Hjemmerengøring (2–3 værelser)",
  "note": "Nørregade 12, 3. sal. Dørkode 2580. Brug gerne miljøvenlige midler.",
  "small_biz": "Nova Studio",
  "small": [
   "Konsultation",
   "Første aftale",
   "Opfølgning",
   "Konsultation"
  ]
 },
 "nl": {
  "tut": [
   "Wiskunde 1-op-1",
   "Engelse conversatie",
   "Examentraining groep"
  ],
  "photo_biz": "Licht & Lens Studio",
  "photo_cat": "Foto & video",
  "photo": [
   "Portretshoot",
   "Familieshoot",
   "Zakelijke portretten",
   "Productfoto's",
   "Online adviesgesprek"
  ],
  "clean": "Schoonmaak aan huis (2–3 kamers)",
  "note": "Kerkstraat 12, 3e verdieping. Deurcode 2580. Graag milieuvriendelijke middelen.",
  "small_biz": "Nova Studio",
  "small": [
   "Adviesgesprek",
   "Eerste afspraak",
   "Vervolgafspraak",
   "Adviesgesprek"
  ]
 },
 "es": {
  "tut": [
   "Matemáticas 1:1",
   "Conversación en inglés",
   "Grupo de preparación de exámenes"
  ],
  "photo_biz": "Luz y Lente Estudio",
  "photo_cat": "Foto y vídeo",
  "photo": [
   "Sesión de retrato",
   "Sesión familiar",
   "Retratos corporativos",
   "Fotos de producto",
   "Consulta en línea"
  ],
  "clean": "Limpieza a domicilio (2–3 habitaciones)",
  "note": "Calle Mayor 12, 3.º piso. Código de la puerta 2580. Productos ecológicos, por favor.",
  "small_biz": "Estudio Nova",
  "small": [
   "Consulta",
   "Primera cita",
   "Sesión de seguimiento",
   "Consulta"
  ]
 }
}.items():
    C[_l].update(_d)

CSS = """
@font-face{font-family:M;font-weight:500;src:url(/assets/fonts/manrope-500.woff2);unicode-range:U+D,U+20-7E,U+A0-FF,U+131,U+152-153,U+2C6,U+2DA,U+2DC,U+2011,U+2013-2014,U+2018-201A,U+201C-2022,U+2026,U+2030,U+2039-203A,U+2044,U+2060,U+2070,U+2074-2079,U+2080-2089,U+20A3,U+20A9-20AC,U+20AE,U+20B1,U+20B4,U+20B9-20BA,U+20BD,U+20BF,U+2122,U+2190-2193,U+21B5,U+2202,U+2205,U+220F,U+2211-2212,U+2215,U+221A,U+221E,U+222B,U+2248,U+2260,U+2264-2265,U+25CA,U+E001-E003,U+E007-E009,U+FB01-FB02}@font-face{font-family:M;font-weight:500;src:url(/assets/fonts/manrope-500-ext.woff2);unicode-range:U+100-113,U+116-12B,U+12E-130,U+134-137,U+139-13E,U+141-148,U+14A-14D,U+150-151,U+154-17E,U+192,U+1A0-1A1,U+1AF-1B0,U+218-21B,U+259,U+2C7,U+2D8-2D9,U+2DB,U+2DD,U+1E80-1E85,U+1E9E,U+1EA0-1EF9}@font-face{font-family:M;font-weight:500;src:url(/assets/fonts/manrope-500-cyrgr.woff2);unicode-range:U+374-375,U+37E,U+384-38A,U+38C,U+38E-3A1,U+3A3-3CE,U+400-45F,U+490-491,U+4AE-4AF,U+4BA-4BB,U+4E8-4E9,U+2116}
@font-face{font-family:M;font-weight:700;src:url(/assets/fonts/manrope-700.woff2);unicode-range:U+D,U+20-7E,U+A0-FF,U+131,U+152-153,U+2C6,U+2DA,U+2DC,U+2011,U+2013-2014,U+2018-201A,U+201C-2022,U+2026,U+2030,U+2039-203A,U+2044,U+2060,U+2070,U+2074-2079,U+2080-2089,U+20A3,U+20A9-20AC,U+20AE,U+20B1,U+20B4,U+20B9-20BA,U+20BD,U+20BF,U+2122,U+2190-2193,U+21B5,U+2202,U+2205,U+220F,U+2211-2212,U+2215,U+221A,U+221E,U+222B,U+2248,U+2260,U+2264-2265,U+25CA,U+E001-E003,U+E007-E009,U+FB01-FB02}@font-face{font-family:M;font-weight:700;src:url(/assets/fonts/manrope-700-ext.woff2);unicode-range:U+100-113,U+116-12B,U+12E-130,U+134-137,U+139-13E,U+141-148,U+14A-14D,U+150-151,U+154-17E,U+192,U+1A0-1A1,U+1AF-1B0,U+218-21B,U+259,U+2C7,U+2D8-2D9,U+2DB,U+2DD,U+1E80-1E85,U+1E9E,U+1EA0-1EF9}@font-face{font-family:M;font-weight:700;src:url(/assets/fonts/manrope-700-cyrgr.woff2);unicode-range:U+374-375,U+37E,U+384-38A,U+38C,U+38E-3A1,U+3A3-3CE,U+400-45F,U+490-491,U+4AE-4AF,U+4BA-4BB,U+4E8-4E9,U+2116}
@font-face{font-family:M;font-weight:800;src:url(/assets/fonts/manrope-800.woff2);unicode-range:U+D,U+20-7E,U+A0-FF,U+131,U+152-153,U+2C6,U+2DA,U+2DC,U+2011,U+2013-2014,U+2018-201A,U+201C-2022,U+2026,U+2030,U+2039-203A,U+2044,U+2060,U+2070,U+2074-2079,U+2080-2089,U+20A3,U+20A9-20AC,U+20AE,U+20B1,U+20B4,U+20B9-20BA,U+20BD,U+20BF,U+2122,U+2190-2193,U+21B5,U+2202,U+2205,U+220F,U+2211-2212,U+2215,U+221A,U+221E,U+222B,U+2248,U+2260,U+2264-2265,U+25CA,U+E001-E003,U+E007-E009,U+FB01-FB02}@font-face{font-family:M;font-weight:800;src:url(/assets/fonts/manrope-800-ext.woff2);unicode-range:U+100-113,U+116-12B,U+12E-130,U+134-137,U+139-13E,U+141-148,U+14A-14D,U+150-151,U+154-17E,U+192,U+1A0-1A1,U+1AF-1B0,U+218-21B,U+259,U+2C7,U+2D8-2D9,U+2DB,U+2DD,U+1E80-1E85,U+1E9E,U+1EA0-1EF9}@font-face{font-family:M;font-weight:800;src:url(/assets/fonts/manrope-800-cyrgr.woff2);unicode-range:U+374-375,U+37E,U+384-38A,U+38C,U+38E-3A1,U+3A3-3CE,U+400-45F,U+490-491,U+4AE-4AF,U+4BA-4BB,U+4E8-4E9,U+2116}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:390px;height:844px;overflow:hidden}
body{font-family:M,sans-serif;color:#1d1812;background:linear-gradient(165deg,#fffdf6 0%,#fdf3d6 45%,#f9e6b0 80%,#fff6e4 100%);position:relative;-webkit-font-smoothing:antialiased}
.sb{height:47px;display:flex;align-items:center;justify-content:space-between;padding:0 30px 0 44px;font-weight:700;font-size:16px}
.sb svg{height:12px}
.pad{padding:0 16px}
h1{font-size:30px;font-weight:800;letter-spacing:-.4px;margin:6px 0 12px}
.seg{display:flex;gap:6px;margin-bottom:10px}
.seg span{font-size:12px;font-weight:700;padding:6px 11px;border-radius:99px;background:#fff;color:#7a6a52;border:1px solid #efe3c8}
.seg span.on{background:#d9822b;color:#fff;border-color:#d9822b}
.card{background:#fff;border:1px solid #f0e6cf;border-radius:16px;box-shadow:0 1px 2px rgba(80,60,20,.05)}
.row{display:flex;align-items:center;gap:12px;padding:11px 13px;margin-bottom:8px}
.t{width:46px;flex:none}.t b{display:block;font-size:16px;font-weight:800}.t i{font-style:normal;font-size:10.5px;color:#9a8a70}
.who{flex:1;min-width:0}.who b{display:block;font-size:13.5px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.who i{display:block;font-style:normal;font-size:11.5px;color:#8a7a60;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pill{font-size:10.5px;font-weight:800;padding:4px 8px;border-radius:99px;white-space:nowrap}
.ok{background:#e7f6ea;color:#2f8a45}.pe{background:#fff1d6;color:#b26b00}.done{background:#f1eee8;color:#857a68}
.tab{position:absolute;left:12px;right:12px;bottom:22px;height:62px;border-radius:24px;background:rgba(255,255,255,.92);border:1px solid #efe5cc;display:flex;justify-content:space-around;align-items:center;box-shadow:0 6px 20px rgba(80,60,20,.10)}
.tab div{display:flex;flex-direction:column;align-items:center;font-size:9.5px;font-weight:700;color:#6b5d48;gap:3px;width:68px;text-align:center}
.tab div.on{color:#d9822b}.tab svg{width:21px;height:21px}
.lbl{font-size:12px;font-weight:800;letter-spacing:.6px;text-transform:uppercase;color:#9a8460;margin:14px 2px 8px}
.sheet{position:absolute;left:0;right:0;top:56px;bottom:0;border-radius:28px 28px 0 0;background:linear-gradient(170deg,#fffdf7,#fdf2d2 60%,#fbe9bb);box-shadow:0 -1px 0 #f3ead6}
.btn{display:inline-block;padding:9px 16px;border-radius:99px;border:1px solid #ecd9b4;background:rgba(255,255,255,.7);color:#c9772a;font-weight:700;font-size:15px}
.big{margin:16px 0 0;height:52px;border-radius:99px;background:linear-gradient(90deg,#e98d2d,#f0a24a);color:#fff;font-weight:800;font-size:17px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(233,141,45,.3)}
.chip{display:inline-block;font-size:13px;font-weight:700;padding:8px 13px;border-radius:99px;background:#fdf1dc;color:#c9772a;margin:0 5px 6px 0}
.chip.on{background:#d07a2a;color:#fff}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:7px}
.grid span{font-size:12.5px;font-weight:700;color:#c9772a;background:#fff6e6;border:1px solid #f4dcae;border-radius:10px;text-align:center;padding:9px 0}
.grid span.off{color:#c8c0b2;background:#f5f3ef;border-color:#f0ece4}.grid span.sel{background:#d07a2a;color:#fff;border-color:#d07a2a}
"""

ICON = {
 "dash": '<svg viewBox="0 0 24 24" fill="currentColor"><rect x="3" y="12" width="4" height="9" rx="1"/><rect x="10" y="7" width="4" height="14" rx="1"/><rect x="17" y="3" width="4" height="18" rx="1"/></svg>',
 "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
 "cli": '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="9" cy="8" r="3.5"/><circle cx="17" cy="9" r="2.8"/><path d="M2 20c0-4 3.5-6 7-6s7 2 7 6zM15 20c0-2-.6-3.6-1.8-4.8 3.6-.6 8.8.6 8.8 4.8z"/></svg>',
 "rev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="6" width="20" height="13" rx="2"/><circle cx="12" cy="12.5" r="3"/></svg>',
 "set": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7zm9 3.5-2.2-.8.4-2.3-2-2-2.3.4L14 5h-4l-.9 2.3-2.3-.4-2 2 .4 2.3L3 12l2.2.8-.4 2.3 2 2 2.3-.4L10 19h4l.9-2.3 2.3.4 2-2-.4-2.3z"/></svg>',
}
SB = ('<div class="sb"><span>9:41</span><svg viewBox="0 0 68 12"><g fill="#1d1812"><rect x="0" y="8" width="3" height="4" rx="1"/>'
      '<rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/>'
      '<path d="M30 3.2a10 10 0 0 1 13 0l-1.6 1.7a7.6 7.6 0 0 0-9.8 0zM32.6 6a6.2 6.2 0 0 1 7.8 0l-1.7 1.8a3.8 3.8 0 0 0-4.4 0zM36.5 11.5l-2-2.1a2.6 2.6 0 0 1 4 0z"/>'
      '<rect x="48" y=".5" width="17" height="11" rx="3" fill="none" stroke="#1d1812" stroke-opacity=".45"/><rect x="50" y="2.5" width="13" height="7" rx="1.6"/>'
      '<rect x="66" y="4" width="1.6" height="4" rx=".8" opacity=".45"/></g></svg></div>')


def tabbar(U, on):
    items = [("dash", "Dashboard"), ("book", "Bookings"), ("cli", "Clients"), ("rev", "Revenue"), ("set", "Settings")]
    return '<div class="tab">%s</div>' % "".join(
        '<div class="%s">%s%s</div>' % ("on" if k == on else "", ICON[k], e(U[l])) for k, l in items)


def places(U, n):
    return U["1 place left"] if n == 1 else U["%lld places left"].replace("%lld", str(n))


def bookings_list(L, U, rows, tab_on, seg_today=True, chips=True):
    c = C[L]
    seg = '<div class="seg"><span class="%s">%s</span><span class="%s">%s</span></div>' % (
        "on" if seg_today else "", e(U["Today"]), "" if seg_today else "on", e(U["Upcoming"]))
    ch = ""
    if chips:
        ch = '<div class="seg">%s</div>' % "".join('<span class="%s">%s</span>' % ("on" if i == 0 else "", e(x))
                                                   for i, x in enumerate([U["All staff"]] + c["staff"]))
    return SB + '<div class="pad"><h1>%s</h1>%s%s%s</div>%s' % (e(U["Bookings"]), seg, ch, rows, tabbar(U, tab_on))


def status(U, s):
    return {"ok": '<span class="pill ok">%s</span>' % e(U["Confirmed"]),
            "pe": '<span class="pill pe">%s</span>' % e(U["Pending"]),
            "done": '<span class="pill done">%s</span>' % e(U["Completed"])}[s]


def scr_hair(L, U):
    c = C[L]; s = c["hair"]; st = c["staff"]; cl = c["clients"]
    data = [("09:00", 60, cl[0], s[0], st[0], "done"), ("10:00", 30, cl[2], s[1], st[1], "ok"),
            ("10:45", 45, cl[4], s[2], st[1], "ok"), ("11:00", 120, cl[1], s[4], st[0], "ok"),
            ("13:30", 90, cl[3], s[3], st[2], "pe"), ("15:00", 60, cl[5], s[0], st[2], "ok")]
    rows = "".join('<div class="card row"><div class="t"><b>%s</b><i>%d %s</i></div><div class="who"><b>%s</b><i>%s · %s</i></div>%s</div>'
                   % (t, m, e(U["min"]), e(n), e(sv), e(sf), status(U, x)) for t, m, n, sv, sf, x in data)
    return bookings_list(L, U, rows, "book")


def scr_trainers(L, U):
    c = C[L]; p = c["pt"]; cl = c["clients"]; st = c["staff"]
    def grp(d, items):
        return '<div class="lbl">%s</div>%s' % (e(day(L, d)), "".join(
            '<div class="card row"><div class="t"><b>%s</b><i>%d %s</i></div><div class="who"><b>%s</b><i>%s</i></div>%s</div>'
            % (t, m, e(U["min"]), e(a), e(b), x) for t, m, a, b, x in items))
    online = '<span class="pill" style="background:#e8f0ff;color:#3563c9">%s</span>' % e(U["Online"])
    group = '<span class="pill ok">4/6</span>'
    rows = grp(11, [("07:00", 60, cl[2], p[0] + " · " + st[0], status(U, "ok")),
                    ("12:00", 45, p[1], U["Group class"] + " · " + st[0], group),
                    ("18:30", 30, cl[5], p[2], online)]) + \
           grp(12, [("06:30", 60, cl[0], p[0] + " · " + st[1], status(U, "ok")),
                    ("17:00", 60, cl[3], p[0] + " · " + st[0], status(U, "pe"))])
    return bookings_list(L, U, rows, "book", seg_today=False, chips=False)


def scr_massage(L, U, biz=None, m=None, rev=4280):
    c = C[L]; m = m or c["mass"]; cl = c["clients"]; biz = biz or c["spa"]
    stat = lambda a, b, d: '<div class="card" style="padding:11px 13px"><div style="font-size:10px;font-weight:800;letter-spacing:.6px;color:#9a8460;text-transform:uppercase">%s</div><div style="font-size:21px;font-weight:800;margin:3px 0 1px">%s</div><div style="font-size:11px;color:#8a7a60">%s</div></div>' % (e(a), b, e(d))
    stats = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:9px">%s%s%s%s</div>' % (
        stat(U["Today"], "4", U["Next:"] + " 10:00"), stat(U["This month"], e(money(L, rev)), U["Revenue"]),
        stat(U["Rating"], "★ 4.9", U["Average"]), stat(U["Upcoming"], "23", U["Next 14 days"]))
    blocks = [("10:00", m[0], cl[1], 60), ("11:15", m[3], cl[4], 30), ("13:00", m[1], cl[0], 90), ("14:45", m[2], cl[3], 45)]
    sched = ""
    for i, (t, sv, n, mins) in enumerate(blocks):
        sched += ('<div style="display:flex;gap:10px;align-items:stretch"><div style="width:40px;font-size:11.5px;font-weight:700;color:#9a8460;padding-top:9px">%s</div>'
                  '<div style="flex:1;border-left:3px solid #e98d2d;background:#fff7ea;border-radius:8px;padding:7px 10px;margin:3px 0">'
                  '<div style="font-size:12.5px;font-weight:800">%s</div><div style="font-size:11px;color:#8a7a60">%s · %d %s</div></div></div>') % (t, e(sv), e(n), mins, e(U["min"]))
        if i < len(blocks) - 1:
            sched += '<div style="margin:0 0 0 50px;height:9px;border-radius:5px;background:repeating-linear-gradient(135deg,#efe6d4 0 4px,transparent 4px 8px)"></div>'
    body = ('<div class="pad"><div style="font-size:11px;font-weight:800;letter-spacing:.8px;color:#c9772a;text-transform:uppercase;margin-top:6px">%s</div>'
            '<div style="font-size:14px;color:#6b5d48;margin-top:10px">%s,</div><div style="font-size:23px;font-weight:800;margin:1px 0 14px">%s</div>%s'
            '<div class="card" style="margin-top:10px;padding:10px 12px"><div style="font-size:10px;font-weight:800;letter-spacing:.6px;color:#c9772a;text-transform:uppercase;margin-bottom:4px">%s</div>%s</div></div>') % (
        e(U["Dashboard"]), e(U["Good morning"]), e(biz), stats, e(U["Today"]), sched)
    return SB + body + tabbar(U, "dash")


def scr_nails(L, U):
    c = C[L]; n = c["nail"]
    svc = [(n[0], 60, 38), (n[1], 75, 45), (n[2], 120, 70), (n[3], 10, 4), (n[4], 60, 42)]
    rows = "".join('<div class="card row" style="padding:12px 14px"><div class="who"><b>%s</b><i>%d %s</i></div>'
                   '<div style="font-weight:800;font-size:14px;margin-right:4px">%s</div><span class="pill" style="background:#d07a2a;color:#fff;padding:6px 11px;font-size:11.5px">%s</span></div>'
                   % (e(a), m, e(U["min"]), e(money(L, p)), e(U["Book"])) for a, m, p in svc)
    head = ('<div style="height:178px;background:linear-gradient(135deg,#f7c6cf,#f3a6b8 45%%,#e98d9e);position:relative">%s'
            '<div style="position:absolute;left:18px;bottom:-30px;width:68px;height:68px;border-radius:20px;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.12);display:flex;align-items:center;justify-content:center;font-size:30px">💅</div></div>') % SB
    info = ('<div class="pad" style="padding-top:38px"><div style="font-size:25px;font-weight:800">%s</div>'
            '<div style="font-size:13px;color:#8a7a60;margin:3px 0 8px">%s · <b style="color:#1d1812">★ 4.9</b> (128 %s) · <span style="color:#2f8a45;font-weight:700">%s</span></div>'
            '<div class="seg" style="margin:12px 0 4px"><span class="on">%s</span><span>%s</span><span>%s</span></div>%s</div>') % (
        e(c["nail_biz"]), e(c["nail_cat"]), e(U["reviews"]), e(U["Open now"]), e(U["Services"]), e(U["Reviews"]), e(U["Packages"]), rows)
    return head + info


def scr_beauty(L, U):
    c = C[L]
    times = ["09:00", "09:30", "10:00", "10:30", "11:00", "11:30", "13:00", "13:30", "14:00", "14:30", "15:00", "15:30", "16:00", "16:30", "17:00", "17:30"]
    off = {"10:00", "13:30", "16:00"}
    grid = "".join('<span class="%s">%s</span>' % ("off" if t in off else ("sel" if t == "11:00" else ""), t) for t in times)
    chips = "".join('<span class="chip %s">%s</span>' % ("on" if i == 0 else "", e(x)) for i, x in enumerate([U["No preference"]] + c["staff"][:2]))
    sec = lambda t: '<div style="font-size:14px;color:#8a8478;margin:16px 4px 7px">%s</div>' % e(t)
    box = lambda h: '<div style="background:#fff;border-radius:18px;padding:14px">%s</div>' % h
    body = ('<div class="sheet" style="background:#f2f1f5"><div style="display:flex;align-items:center;justify-content:space-between;padding:16px 16px 10px;background:#fff;border-radius:28px 28px 0 0">'
            '<span class="btn">%s</span><b style="font-size:16px;font-weight:800">%s</b><span class="btn" style="color:#c9772a">%s</span></div><div class="pad">%s%s%s%s%s%s%s%s</div></div>') % (
        e(U["Cancel"]), e(U["Book Appointment"]), e(U["Book"]),
        sec(U["Service"]), box('<div style="font-weight:800;font-size:15px">%s</div><div style="font-size:12.5px;color:#8a7a60;margin-top:2px">60 %s · %s</div>' % (e(c["facial"]), e(U["min"]), e(money(L, 65)))),
        sec(U["Staff"]), box(chips),
        sec(U["Date"]), box('<div style="display:flex;justify-content:space-between;align-items:center;font-size:15px"><span>%s</span><span style="background:#efeff2;border-radius:99px;padding:6px 12px">%s</span></div>' % (e(U["Date"]), e(day(L, 14)))),
        sec(U["Available times"]), box('<div class="grid">%s</div>' % grid))
    return SB + body


def scr_yoga(L, U):
    c = C[L]; st = c["staff"]
    sess = [(12, st[0], 3), (14, st[2], 0), (16, st[0], 6), (19, st[2], 1)]
    rows = ""
    for d, who, n in sess:
        pill = ('<span class="pill" style="background:#fbe7e3;color:#c4462f;font-size:12px;padding:6px 11px">%s</span>' % e(U["Full"])) if n == 0 else \
               ('<span class="pill ok" style="font-size:12px;padding:6px 11px">%s</span>' % e(places(U, n)))
        rows += '<div class="card row" style="padding:14px 16px;margin-bottom:9px"><div class="who"><b style="font-size:15px">%s · 07:30</b><i style="font-size:13px;margin-top:2px">%s</i></div>%s</div>' % (e(day(L, d)), e(who), pill)
    body = ('<div class="sheet"><div class="pad" style="padding-top:16px"><div style="text-align:right"><span class="btn">%s</span></div>'
            '<div style="font-size:27px;font-weight:800;margin:18px 0 4px;letter-spacing:-.3px">%s</div>'
            '<div style="font-size:13.5px;color:#8a7a60">👥 %s · %s %s · 60 %s</div><div class="lbl" style="margin-top:20px">%s</div>%s'
            '<div class="big">%s</div><div style="text-align:center;margin-top:14px;font-size:13.5px;font-weight:700;color:#c9772a">%s</div></div></div>') % (
        e(U["Close"]), e(c["yoga"]), e(U["Group class"]), e(money(L, 14)), e(U["per person"]), e(U["min"]),
        e(U["Choose a session"]), rows, e(U["Book"]), e(U["Join waitlist"]))
    return '<div style="position:absolute;inset:0;background:#cdc7b8"></div>' + SB + body


def scr_tutors(L, U):
    c = C[L]; p = c["tut"]; cl = c["clients"]
    def grp(d, items):
        return '<div class="lbl">%s</div>%s' % (e(day(L, d)), "".join(
            '<div class="card row"><div class="t"><b>%s</b><i>%d %s</i></div><div class="who"><b>%s</b><i>%s</i></div>%s</div>'
            % (t, m, e(U["min"]), e(a), e(b), x) for t, m, a, b, x in items))
    online = '<span class="pill" style="background:#e8f0ff;color:#3563c9">%s</span>' % e(U["Online"])
    rows = grp(11, [("15:00", 60, cl[2], p[0], status(U, "ok")),
                    ("16:30", 90, p[2], U["Group class"], '<span class="pill ok">3/5</span>'),
                    ("18:30", 45, cl[5], p[1], online)]) + \
           grp(12, [("15:00", 60, cl[0], p[0], status(U, "ok")),
                    ("17:00", 45, cl[3], p[1], online)])
    return bookings_list(L, U, rows, "book", seg_today=False, chips=False)


def scr_photo(L, U):
    c = C[L]; n = c["photo"]
    svc = [(n[0], 60, 150), (n[1], 90, 220), (n[2], 30, 90), (n[3], 120, 260), (n[4], 30, 0)]
    rows = "".join('<div class="card row" style="padding:12px 14px"><div class="who"><b>%s</b><i>%d %s</i></div>'
                   '<div style="font-weight:800;font-size:14px;margin-right:4px">%s</div><span class="pill" style="background:#d07a2a;color:#fff;padding:6px 11px;font-size:11.5px">%s</span></div>'
                   % (e(a), m, e(U["min"]), e(money(L, p)) if p else "", e(U["Book"])) for a, m, p in svc)
    head = ('<div style="height:178px;background:linear-gradient(135deg,#a9c6e8,#7fa3d1 45%%,#5d7fb5);position:relative">%s'
            '<div style="position:absolute;left:18px;bottom:-30px;width:68px;height:68px;border-radius:20px;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.12);display:flex;align-items:center;justify-content:center;font-size:30px">📸</div></div>') % SB
    info = ('<div class="pad" style="padding-top:38px"><div style="font-size:25px;font-weight:800">%s</div>'
            '<div style="font-size:13px;color:#8a7a60;margin:3px 0 8px">%s · <b style="color:#1d1812">★ 5.0</b> (64 %s) · <span style="color:#2f8a45;font-weight:700">%s</span></div>'
            '<div class="seg" style="margin:12px 0 4px"><span class="on">%s</span><span>%s</span><span>%s</span></div>%s</div>') % (
        e(c["photo_biz"]), e(c["photo_cat"]), e(U["reviews"]), e(U["Open now"]), e(U["Services"]), e(U["Reviews"]), e(U["Packages"]), rows)
    return head + info


def scr_clean(L, U):
    c = C[L]
    times = ["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00"]
    off = {"09:00", "13:00"}
    grid = "".join('<span class="%s">%s</span>' % ("off" if t in off else ("sel" if t == "10:00" else ""), t) for t in times)
    chips = "".join('<span class="chip %s">%s</span>' % ("on" if i == 0 else "", e(x)) for i, x in enumerate([U["No preference"]] + c["staff"][:2]))
    sec = lambda t: '<div style="font-size:14px;color:#8a8478;margin:14px 4px 7px">%s</div>' % e(t)
    box = lambda h: '<div style="background:#fff;border-radius:18px;padding:14px">%s</div>' % h
    body = ('<div class="sheet" style="background:#f2f1f5"><div style="display:flex;align-items:center;justify-content:space-between;padding:16px 16px 10px;background:#fff;border-radius:28px 28px 0 0">'
            '<span class="btn">%s</span><b style="font-size:16px;font-weight:800">%s</b><span class="btn" style="color:#c9772a">%s</span></div><div class="pad">%s%s%s%s%s%s%s%s%s%s</div></div>') % (
        e(U["Cancel"]), e(U["Book Appointment"]), e(U["Book"]),
        sec(U["Service"]), box('<div style="font-weight:800;font-size:15px">%s</div><div style="font-size:12.5px;color:#8a7a60;margin-top:2px">180 %s · %s</div>' % (e(c["clean"]), e(U["min"]), e(money(L, 95)))),
        sec(U["Staff"]), box(chips),
        sec(U["Date"]), box('<div style="display:flex;justify-content:space-between;align-items:center;font-size:15px"><span>%s</span><span style="background:#efeff2;border-radius:99px;padding:6px 12px">%s</span></div>' % (e(U["Date"]), e(day(L, 14)))),
        sec(U["Available times"]), box('<div class="grid">%s</div>' % grid),
        sec(U["Notes"]), box('<div style="font-size:14px;line-height:1.45;color:#3b3229">%s</div>' % e(c["note"])))
    return SB + body


def scr_small(L, U):
    c = C[L]
    return scr_massage(L, U, biz=c["small_biz"], m=c["small"], rev=3150)


SCREENS = {"hair-salons": scr_hair, "nail-salons": scr_nails, "beauty-salons": scr_beauty,
           "massage": scr_massage, "yoga-pilates": scr_yoga, "personal-trainers": scr_trainers,
           "tutors": scr_tutors, "photographers": scr_photo, "cleaning": scr_clean, "small-business": scr_small}


def main():
    tmp = os.path.join(ROOT, "_illus_tmp")
    os.makedirs(tmp, exist_ok=True)
    os.chdir(ROOT)
    srv = socketserver.TCPServer(("127.0.0.1", 0), http.server.SimpleHTTPRequestHandler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        for L in LANGS:
            U = ui(L)
            out_dir = os.path.join(ROOT, "assets", "screenshots", "for", L)
            os.makedirs(out_dir, exist_ok=True)
            for slug in (sys.argv[1:] or SLUGS):
                page = '<!doctype html><html lang="%s"><meta charset="utf-8"><style>%s</style><body>%s</body></html>' % (L, CSS, SCREENS[slug](L, U))
                hp = os.path.join(tmp, "%s-%s.html" % (L, slug))
                open(hp, "w", encoding="utf-8").write(page)
                png = hp[:-5] + ".png"
                subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=390,844",
                                "--force-device-scale-factor=2", "--virtual-time-budget=3000", "--screenshot=" + png,
                                "http://127.0.0.1:%d/_illus_tmp/%s-%s.html" % (port, L, slug)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
                im = Image.open(png).convert("RGB").resize((700, 1515), Image.LANCZOS)
                canvas = Image.new("RGB", (700, 1517), im.getpixel((350, 1514)))
                canvas.paste(im, (0, 0))
                canvas.save(os.path.join(out_dir, slug + ".jpg"), quality=86, optimize=True, progressive=True)
                print(L, slug)
    finally:
        srv.shutdown()
        for f in os.listdir(tmp):
            os.remove(os.path.join(tmp, f))
        os.rmdir(tmp)


if __name__ == "__main__":
    main()
