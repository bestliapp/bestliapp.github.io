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
    {
        "slug": "reduce-no-shows",
        "title": "How to reduce no-shows: 7 things that work | Bestli",
        "desc": "Empty slots cost you money. Seven practical ways to cut no-shows: reminders, clear "
                "cancellation rules, fair fees, waitlists and more.",
        "h1": "How to reduce no-shows: 7 things that work",
        "lead": "A client who doesn't turn up costs you more than one appointment: the time was kept free, "
                "and nobody else could book it. You can't stop every no-show, but most of them can be prevented. "
                "These seven habits work for salons, therapists, trainers and anyone who works by appointment.",
        "published": "2026-12-22",
        "related": ["hair-salons", "massage", "personal-trainers"],
        "body": """
<h2>First, work out what no-shows cost you</h2>
<p>You don't need industry statistics, just your own numbers. Count the no-shows of the last month and
multiply by what a typical visit brings in.</p>
<ul>
<li>4 no-shows a month × $40 a visit = <strong>$160 a month</strong>, or almost $2,000 a year.</li>
<li>Add the late cancellations you couldn't fill, because for your calendar they're the same thing.</li>
</ul>
<p>Once you have that number, it's easier to decide which of the steps below are worth the effort.</p>

<h2>1. Remind clients the evening before</h2>
<p>Most no-shows aren't rude, they're forgotten. A reminder the evening before is the simplest fix: early
enough to cancel or move the visit, late enough to still be remembered. A good reminder says what, when
and where, and how to change it if plans have changed.</p>

<h2>2. Make the cancellation rule clear before people book</h2>
<p>Decide until when a client can cancel or move a visit for free, for example 24 hours before. Then show
that rule where people book, not only when something goes wrong. A client who knows the rule up front is
far more likely to cancel in time.</p>

<h2>3. Decide on a fee for late cancellations and no-shows</h2>
<p>A fee isn't about the money, it makes the appointment feel like a commitment. If you use one:</p>
<ul>
<li>Keep it fair, for example a share of the price rather than the full amount.</li>
<li>Say it plainly before the booking is made, in the same words every time.</li>
<li>Decide in advance when you let it go (illness, an emergency, a first time), and stick to it.</li>
</ul>

<h2>4. Make cancelling easy</h2>
<p>This sounds backwards, but it works. If cancelling means an awkward phone call, some people simply don't
come. If they can cancel or move the visit in a few taps, you hear about it in time and can offer the
slot to someone else.</p>

<h2>5. Fill the gap when someone cancels</h2>
<ul>
<li><strong>A waitlist</strong> for busy times or classes: when a place opens up, the next person can take it.</li>
<li><strong>Announce a free slot</strong> to clients who already know you, for example "a 14:00 slot just opened
today".</li>
<li><strong>Regular clients</strong> who book the same time every week leave fewer gaps to begin with.</li>
</ul>

<h2>6. Keep a note of repeat no-shows</h2>
<p>Most clients miss an appointment once and never again. A few do it again and again. Keep a note on the
client's card, so you notice the pattern, and talk to them: ask them to confirm the day before, or to
book only when they're sure.</p>

<h2>7. Write your rules down once</h2>
<p>Cancellation window, fee, what happens if someone is late: put it all in one short text that clients
read and accept before their first visit. It saves you explaining it again and again, and nobody can say
they didn't know.</p>

<h2>How Bestli helps</h2>
<ul>
<li>Clients get a <strong>reminder the evening before</strong> their booking.</li>
<li>You set a <strong>free-cancellation window</strong>. Until then clients cancel or reschedule in the app; after it
they have to call you.</li>
<li>You can set a <strong>late-cancellation or no-show fee</strong>. Clients see it on your page, when they book and
once free cancellation has ended. Bestli takes no payments: you charge the fee yourself.</li>
<li><strong>House rules</strong> that a client reads and accepts before their first booking with you.</li>
<li>Mark a booking as <strong>no-show</strong>: the count appears on the client's card, and you see your
no-show rate in Insights.</li>
<li><strong>Waitlist</strong> for full group classes, and <strong>Announce a free slot</strong> to clients who saved
your business (up to 3 a day).</li>
<li><strong>Recurring bookings</strong> for regulars, and a rebooking reminder per service.</li>
</ul>
""",
    },
    {
        "slug": "commission-vs-subscription",
        "title": "Booking app fees: commission or monthly price? | Bestli",
        "desc": "Commission on every booking or one monthly price? A worked example with your own "
                "numbers, and what else to check before you choose an app.",
        "h1": "Booking app fees: commission or monthly price?",
        "lead": "Booking apps are paid for in two main ways: a share of every booking, or one fixed price a month. "
                "Both can be fair. Which one costs you less depends on your own numbers, and it takes "
                "five minutes to work out.",
        "published": "2026-12-22",
        "related": ["small-business", "hair-salons", "massage"],
        "body": """
<h2>The two models in plain words</h2>
<ul>
<li><strong>Commission</strong>: the app keeps a percentage of what the client pays for each booking, or a fixed fee
per booking. The more you're booked, the more you pay.</li>
<li><strong>Monthly price</strong>: you pay the same amount every month, however many bookings you get. The more
you're booked, the less each booking costs you.</li>
</ul>
<p>Some apps mix the two, for example a monthly price plus a fee for bookings from new clients they bring in.</p>

<h2>A worked example</h2>
<p>Take your own numbers: how many bookings you get a month, and what a typical visit costs.</p>
<ul>
<li>120 bookings a month × $40 a visit = $4,800 booked through the app.</li>
<li>At a 5% commission that's <strong>$240 a month</strong>.</li>
<li>A monthly price of $8.99 stays <strong>$8.99</strong>, whether you have 20 bookings or 200.</li>
</ul>
<p>The calculator on our <a href="/pricing/">pricing page</a> does this with your own numbers and currency.</p>

<h2>When a commission can make sense</h2>
<p>If you get very few bookings, a commission can be the cheaper choice. With 5 bookings a month at $30,
a 5% commission is $7.50. Past a handful of bookings a month, a fixed price is almost always cheaper,
and the gap grows every month you get busier.</p>
<p>A commission can also be worth it when the app really brings you new clients you wouldn't find any
other way. Then the question is what a new client is worth to you, not only what the app costs.</p>

<h2>Other costs to check</h2>
<ul class="check">
<li><strong>Card fees</strong>: if the app takes the payment, there's usually a card fee on top.</li>
<li><strong>Text-message reminders</strong>: some apps charge for each SMS or sell them in bundles.</li>
<li><strong>Staff</strong>: is there a price per staff member or per calendar?</li>
<li><strong>New-client fees</strong>: is there a higher fee for clients who found you through the app?</li>
<li><strong>Cancelling</strong>: can you leave any time, and can you take your data with you?</li>
<li><strong>Your clients</strong>: is booking free for them?</li>
</ul>

<h2>How Bestli charges</h2>
<ul>
<li>Free for clients, always.</li>
<li><strong>No commission and no fee per booking.</strong> Clients pay you directly, the way you already take payments.</li>
<li>One monthly price for every business tool, staff accounts included. Billed by Apple or Google, and you
can cancel any time.</li>
<li>From 1 January 2027, new businesses get one free month, then $8.99/month. Businesses created before that
date are founding members: free until 1 February 2027, then $4.99/month for their first year.</li>
<li>Reminders are push notifications in the app, so there's nothing extra to pay for them. You can export
your bookings and revenue as CSV at any time.</li>
</ul>
""",
    },
]
