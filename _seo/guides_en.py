# Articles for /guides/<slug>/ (English). Built by _seo/build_guides.py.
# Only claims that are true for the app today (see Bookli_Android/docs/seo/SEO_AUDIT.md §3).
# "published" is the date shown on the page and in the Article data; set it when the owner approves.
# Translations (guides_<lang>.py) use the same slugs and take "published" from here.

UI = {
    "kicker": "Guide",
    "cta_h": "Try Bestli",
    "cta_p": "Free for your clients. Businesses pay one monthly price, with no commission per booking.",
    "pricing": "See pricing",
    "features": "All features",
    "guide": "User guide",
    "months": ["January", "February", "March", "April", "May", "June", "July", "August", "September",
               "October", "November", "December"],
    "date": "{d} {month} {y}",
    "read": "How to take bookings without a website",
}

ARTICLES = [
    {
        "slug": "booking-without-website",
        "title": "How to take bookings without a website | Bestli",
        "desc": "No website yet? How small businesses take appointments with a booking link, a QR code at the "
                "desk and a free client app. A practical guide.",
        "h1": "How to take bookings without a website",
        "lead": "Plenty of good businesses don't have a website, and don't need one to get booked. "
                "What clients need is a quick way to see what you offer and pick a time. "
                "Here is how to get there with what you already have: a phone and a profile people can find.",
        "published": "2026-12-21",
        "related": ["small-business", "hair-salons", "personal-trainers"],
        "body": """
<h2>What clients need before they book</h2>
<p>Whatever tool you use, a client wants four things before they commit to a time:</p>
<ul>
<li><strong>What you offer</strong>: each service, how long it takes and what it costs.</li>
<li><strong>When you're free</strong>: real free times, not "message me".</li>
<li><strong>Where it happens</strong>: your address, their home, or online.</li>
<li><strong>How to change or cancel</strong>, and until when that's free.</li>
</ul>
<p>When one of these is missing, people message you to ask, and a one-minute booking becomes a
conversation.</p>

<h2>Option 1: messages and calls</h2>
<p>When you're just starting, booking by phone, text or DM works. It's personal and needs no setup.
It gets harder as you get busier:</p>
<ul>
<li>You answer at night and between clients.</li>
<li>Finding a time takes several messages back and forth.</li>
<li>Two people can be promised the same slot.</li>
<li>Nobody reminds the client the day before.</li>
<li>Notes about clients end up spread across apps and paper.</li>
</ul>
<p>For a few bookings a week that's fine. Past that, it starts to eat your evenings.</p>

<h2>Option 2: a booking app and one link to share</h2>
<p>A booking app keeps your services, prices and working hours in one place and shows clients only
the times that are actually free. You share one link, clients see your page and book. When you
compare apps, check:</p>
<ul>
<li>Is it <strong>free for your clients</strong>?</li>
<li>Is there a <strong>fee or commission per booking</strong>, or one fixed price?</li>
<li>Do clients get a <strong>reminder</strong> before the visit?</li>
<li>Does it run on the phone you already carry?</li>
<li>Can you <strong>add phone and walk-in bookings</strong> yourself, so everything sits in one calendar?</li>
</ul>

<h2>Where to put your link</h2>
<ul>
<li><strong>Your social profile</strong>: put it in the bio, for example "Book here:" and the link.</li>
<li><strong>Google Business Profile</strong>: add it as your website or booking link, so people who find you on
Google Maps can go straight to your services.</li>
<li><strong>Your replies</strong>: when someone writes "do you have time on Friday?", answer with the link.</li>
<li><strong>A QR code</strong> at the desk, on the mirror or on a card, so clients book their next visit
before they leave.</li>
<li><strong>Your e-mail signature</strong>.</li>
</ul>

<h2>Setting it up in Bestli</h2>
<ol>
<li>Download Bestli (free on iPhone, iPad and Android) and create your business: name, category, and
your address or that you work online.</li>
<li>Add your services with their length and price.</li>
<li>Set your hours, breaks and days off. Special hours change a single date.</li>
<li>Choose your booking rules: confirm each request yourself or let bookings confirm automatically,
and set until when clients can cancel for free.</li>
<li>Working with others? Invite your staff; each person gets their own hours.</li>
<li>Tap <strong>Share your business</strong> or <strong>Show QR code</strong>, and print a poster or cards for your counter.</li>
</ol>
<p>Clients book in the free Bestli app. Your link opens your page with your services and reviews, and
sends people who don't have the app yet to the App Store or Google Play. Clients who still call or walk
in: add them with <strong>+</strong>, so your calendar stays complete.</p>

<h2>Getting found by new clients</h2>
<p>Your link brings people who already know you. New clients can also find you in the app's
<strong>Discover</strong> tab, on a list or a map, filtered by category, distance or who's open now. Reviews after
each visit help them choose. Clients who saved your business can get your last-minute free slots
when you announce one (up to three a day).</p>

<h2>A simple start for this week</h2>
<ul class="check">
<li>Write down your services, how long each takes and the price.</li>
<li>Set your hours for the next few weeks, including days off.</li>
<li>Put your link in your social bio and your Google Business Profile.</li>
<li>Answer the next booking message with the link.</li>
<li>Put a QR code where clients pay.</li>
</ul>
""",
    },
]
