import os, hashlib
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# ---- App Store launch switch -------------------------------------------------
# Leave empty until Apple approves the app. Then paste the numeric App Store ID
# (App Store Connect › App Information › Apple ID, e.g. "6741234567") and rebuild:
# every page switches from "Coming soon" to the official badge, the Safari app banner
# and a QR code. Also set AppContact.appStoreID in the app (Feedback.swift).
APP_STORE_ID = "6824567991"  # Live since Nov 2, 2026

STORE_URL = f"https://apps.apple.com/app/id{APP_STORE_ID}" if APP_STORE_ID else ""
# Apple's official badge artwork (unaltered SVGs from Apple's marketing resources), hosted here.
# The Apple Marketing Tools URL did not load on the live site (Nov 2, 2026).
BADGE_BLACK = "img/app-store-badge-black.svg"
BADGE_WHITE = "img/app-store-badge-white.svg"

def store_badge(height=54):
    """The official Download on the App Store badge, or a Coming soon label before launch."""
    if not STORE_URL:
        return '<span class="soon">Coming soon to the App Store</span>'
    return (f'<a class="store-badge" href="{STORE_URL}" aria-label="Download DiaPetic on the App Store">'
            f'<picture><source srcset="{BADGE_WHITE}" media="(prefers-color-scheme: dark)">'
            f'<img src="{BADGE_BLACK}" alt="Download on the App Store" height="{height}" style="height:{height}px;width:auto"></picture></a>')

def store_qr():
    """QR code to the App Store page, for people reading on a computer (hidden on phones)."""
    if not STORE_URL:
        return ""
    import segno, io
    buf = io.BytesIO()
    segno.make(STORE_URL, error="m").save(buf, kind="svg", scale=4, border=2, dark="#1C1B2E", light="#FFFFFF", xmldecl=False, svgns=True)
    svg = buf.getvalue().decode()
    return f'<div class="store-qr"><div class="qr-img" role="img" aria-label="QR code linking to DiaPetic on the App Store">{svg}</div><p>Scan with your iPhone camera to open the App Store.</p></div>'

NOTIFY = ('<p class="note">To be notified when DiaPetic is available, email '
          '<a href="mailto:support@diapetic.com?subject=Notify%20me%20when%20DiaPetic%20is%20available">support@diapetic.com</a>.</p>')

# Cloudflare Web Analytics: page views and visitors, no cookies. Described on the privacy page.
CF_BEACON = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "420821ef366d4f3c9e3bdb2dcd1cd6da"}'></script><!-- End Cloudflare Web Analytics -->"""

NAV = [("index.html", "Home"), ("help.html", "How to use"), ("learn.html", "Learn"), ("faq.html", "FAQ & support"), ("privacy.html", "Privacy")]

# ---- Search engines -------------------------------------------------------------
# Every page gets a canonical address and full Open Graph tags; indexable pages are listed in
# sitemap.xml, which robots.txt points to. The home page's one address is https://diapetic.com/
# (links say "/" instead of "index.html", so search engines never see two copies of it).
SITE = "https://diapetic.com"
import datetime, json, html as htmlmod
TODAY = datetime.date.today().isoformat()
SITEMAP = []   # (url, lastmod), filled in by page()

def href(h):
    return "/" if h == "index.html" else h

def page_url(fname):
    return f"{SITE}/" if fname == "index.html" else f"{SITE}/{fname}"

def jsonld(data):
    return f'\n<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'

def plain(s):
    """HTML answer → plain text for structured data."""
    import re
    return htmlmod.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip().replace(" .", ".").replace(" ,", ",")

ORG = {"@type": "Organization", "name": "DiaPetic", "url": f"{SITE}/", "logo": f"{SITE}/apple-touch-icon.png",
       "email": "support@diapetic.com",
       "sameAs": ["https://www.instagram.com/diapeticapp/", "https://www.tiktok.com/@diapeticapp", "https://apps.apple.com/app/id6824567991"]}

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "articles_content.py")).read())
def article_file(slug): return f"{slug}.html"
ART = {a[0]: a for a in ARTICLES}
def article_cards(slugs=None):
    items = [ART[x] for x in slugs] if slugs else ARTICLES
    return "".join(f'<a class="chapter" href="{article_file(a[0])}"><span class="num">{i}</span><span><strong>{a[3]}</strong><span>{a[2]}</span></span></a>'
                   for i, a in enumerate(items, 1))

def icon(path):
    return f'<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'

ICONS = {
 "syringe": '<path d="M18 2l4 4M17 7l3-3M19 9 9 19l-4 1 1-4L16 6zM7 13l4 4M10 10l4 4"/>',
 "bell": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
 "cross": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2M12 10.5v6M9 13.5h6"/>',
 "bowl": '<path d="M3 11h18a9 9 0 0 1-18 0zM8 7c0-1.5 1-2 1-3M12 7c0-1.5 1-2 1-3M16 7c0-1.5 1-2 1-3"/>',
 "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 "box": '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
 "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M8 7h8M8 11h6"/>',
 "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><circle cx="8" cy="11" r="2.5"/><path d="M4.5 16.5c.8-1.6 2-2.3 3.5-2.3s2.7.7 3.5 2.3M14 10h5M14 13h5"/>',
 "mic": '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/>',
}

CSSV = hashlib.md5(open(os.path.join(OUT, "style.css"), "rb").read()).hexdigest()[:8]

def page(fname, title, desc, body, nav_key=None, og_type="website", schema=None, noindex=False, lastmod=None):
    nav = "".join(f'<a href="{href(h)}"{" aria-current=\"page\"" if h == (nav_key or fname) else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{href(h)}">{t}</a>' for h, t in NAV)
    url = page_url(fname)
    if noindex:
        seo = '\n<meta name="robots" content="noindex">'
    else:
        seo = f'\n<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">'
        SITEMAP.append((url, lastmod or TODAY))
    seo += f'\n<meta property="og:type" content="{og_type}">\n<meta property="og:site_name" content="DiaPetic">\n<meta name="twitter:card" content="summary">'
    for s in (schema or []):
        seo += jsonld(s)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://diapetic.com/img/icon-dog.png">
<meta property="og:image:alt" content="DiaPetic app icon: Obi the dog">{seo}
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="style.css?v={CSSV}">{f'\n<meta name="apple-itunes-app" content="app-id={APP_STORE_ID}">' if APP_STORE_ID else ""}
</head>
<body>
<header class="site-head">
<div class="wrap">
<a class="brand" href="/" aria-label="DiaPetic home"><img class="brand-icon" src="img/icon-dog.png" alt=""><picture><source srcset="img/logo-dark.svg" media="(prefers-color-scheme: dark)"><img class="logo" src="img/logo.svg" alt="DiaPetic" width="146" height="33"></picture></a>
<nav class="nav" aria-label="Main">{nav}</nav>
</div>
</header>
<main>
{body}
</main>
<footer class="site-foot">
<div class="wrap">
<div class="foot-get">{store_badge(40)}</div>
<p>© 2026 DiaPetic · <a href="mailto:support@diapetic.com">support@diapetic.com</a></p>
<p class="foot-social">Follow DiaPetic: <a href="https://www.instagram.com/diapeticapp/" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/share/1FDAjA8MnR/" rel="noopener">Facebook</a> · <a href="https://www.tiktok.com/@diapeticapp" rel="noopener">TikTok</a></p>
<nav aria-label="Footer">{foot}</nav>
</div>
</footer>
{CF_BEACON}
</body>
</html>
'''
    open(os.path.join(OUT, fname), "w").write(html)

# ---------------- Home ----------------
def feature(ic, title, text):
    return f'<div class="feature"><span class="dot" style="color:var(--indigo)">{icon(ICONS[ic])}</span><h3>{title}</h3><p>{text}</p></div>'

home = f'''
<section class="hero">
<div class="wrap">
<div>
<h1><span class="eyebrow h1-eyebrow">Diabetes care for dogs and cats</span>Every shot. Every meal.</h1>
<p class="lead">Made for anyone caring for a diabetic dog or cat, especially in the first weeks after a diagnosis. DiaPetic reminds you when each shot is due and shows when the last one was given, so you do not have to guess. At checkup time, your records become a report for your vet.</p>
<div class="cta">
{store_badge(54) if STORE_URL else '<a class="btn btn-primary" href="#get">Coming soon to the App Store</a>'}
<a class="btn btn-ghost" href="help.html">Read the guide</a>
</div>
<p class="note" style="margin-top:14px">Free to use, with no trial period and no ads. Everything stays on your iPhone. No account, no tracking.</p>
</div>
<img class="hero-icon" src="img/icon-dog.png" alt="DiaPetic app icon: Obi, a curly-haired dog, with an orange collar and a red blood-drop tag" width="300" height="300">
</div>
</section>

<section>
<div class="wrap">
<div class="section-head">
<p class="eyebrow">What it does</p>
<h2>Built for the daily routine of a diabetic dog or cat</h2>
<p>Diabetes care means insulin twice a day, carefully timed meals, and regular conversations with your vet. DiaPetic keeps it all in one place, so you can see what has been given and what is still due.</p>
</div>
<div class="features">
{feature("syringe", "Quick daily logging", "Morning and evening share one card, with the routine for the time of day in front and a progress bar for what is done. Record each shot with the time it was given, how much of each meal was eaten, glucose and ketone results, and a brief daily check-in that defaults to normal. You can log a shot from the reminder itself, without opening the app.")}
{feature("bell", "Reminders for each day", "Reminders for insulin, meals, medications, glucose checks and appointments, with a follow-up if a shot has not been recorded.")}
{feature("doc", "Reports for your veterinarian", "Clear summaries covering 7 to 180 days, including shots, appetite, symptoms, weight, glucose curves, ketone tests and dose history, ready to share as a PDF. Your vet can see how things went between visits.")}
{feature("cross", "Help in an emergency", "An emergency button on every screen with step-by-step guidance for low blood sugar, missed or repeated doses and other urgent situations.")}
{feature("box", "Supply tracking", "Keeps track of the insulin bottle in use, spare bottles, syringes and food, and alerts you before anything runs low. That leaves time to order a refill. If your pharmacy sends refills on a schedule, DiaPetic can track each delivery date too.")}
{feature("card", "Your pet's card", "Your pet's photo, breed, age, weight, microchip number and vet clinic on one card, ready to share as an information sheet with a sitter, boarding facility or new clinic.")}
{feature("mic", "A daily journal", "Record observations by typing or speaking. Entries are saved with the day's records and included in your reports.")}
</div>
</div>
</section>

<section class="story">
<div class="wrap">
<img src="img/icon-dog.png" alt="" width="300" height="300" style="width:min(260px,70%);border-radius:22%;justify-self:center">
<div>
<p class="eyebrow">Our story</p>
<h2 style="margin-top:10px">Made for Obi</h2>
<p style="margin-top:14px">DiaPetic began as a tracker the developer built for his diabetic Sheepadoodle, Obi, to keep his insulin, meals and vet notes in order.</p>
<p>Other families caring for a diabetic pet need the same thing, so DiaPetic is now on the App Store. The daily care tools are free, because a new diagnosis brings enough costs already. Everything stays on your iPhone. No account, no tracking.</p>
</div>
</div>
</section>


<section>
<div class="wrap">
<div class="section-head">
<p class="eyebrow">Inside the app</p>
<h2>Real screens from the app</h2>
</div>
<div class="shots">
<figure class="shot"><img src="img/reports.jpg" alt="Reports screen showing food eaten, calories, shots given, weight and a Share a PDF report button" width="600" height="1304" loading="lazy"><figcaption>Progress reports for your vet</figcaption></figure>
<div style="display:flex;flex-direction:column;gap:18px">
<figure class="shot"><img src="img/appointment.jpg" alt="Next vet appointment card with call and calendar buttons" width="600" height="560" loading="lazy"><figcaption>Appointments synced with your calendar</figcaption></figure>
<figure class="shot"><img src="img/diet.jpg" alt="Diet summary with calories per pound and the morning and evening split" width="600" height="473" loading="lazy"><figcaption>Detailed nutrition tracking</figcaption></figure>
</div>
<figure class="shot"><img src="img/icons-grid.png" alt="Thirty-four app icons: Obi the dog and an orange kitty in regular, gold tag, seasonal and holiday styles" width="784" height="1784" loading="lazy"><figcaption>Dog and cat app icons with seasonal designs (Gold)</figcaption></figure>
</div>
</div>
</section>

<section>
<div class="wrap">
<div class="section-head">
<p class="eyebrow">Guides for owners</p>
<h2>Help for the first months of pet diabetes</h2>
<p>Plain guides on keeping records and getting ready for vet visits, whether or not you use DiaPetic.</p>
</div>
<nav class="chapters" aria-label="Guides for owners">{article_cards(HOME_FEATURED)}</nav>
<p style="margin-top:20px"><a href="learn.html">See all {len(ARTICLES)} guides for owners</a></p>
</div>
</section>

<section id="get">
<div class="wrap">
<div class="section-head">
<p class="eyebrow">Pricing</p>
<h2>Free to use, with an optional one-time upgrade</h2>
<p>The tools for your pet's daily safety are part of the free app: shots, reminders, emergency help and your records.</p>
</div>
<div class="pricing">
<div class="plan">
<h3>Free</h3>
<p class="price">$0</p>
<p class="note">Everything you need for daily care</p>
<ul>
<li>Daily logging of shots, meals and check-ins</li>
<li>Glucose and ketone records</li>
<li>Insulin reminders and follow-ups for unrecorded shots</li>
<li>Emergency guidance on every screen</li>
<li>Appointments with calendar sync</li>
<li>Supply tracking, journal and backups</li>
<li>On-screen reports for the last 30 days</li>
<li>No trial period and no ads</li>
</ul>
</div>
<div class="plan pro">
<h3>DiaPetic Gold</h3>
<p class="price">$9.99 <span class="note">one time, no subscription</span></p>
<p class="note">Pay once and it is yours. Thank you for supporting DiaPetic.</p>
<ul>
<li>PDF and CSV reports for your vet</li>
<li>90- and 180-day trends</li>
<li>Multiple pets</li>
<li>Your pet's photo</li>
<li>Medication schedules with your own times</li>
<li>Medication supply with refill reminders</li>
<li>Custom reminders, such as heartworm prevention, refills and vaccines</li>
<li>Dog and cat app icons with seasonal designs, or a gold collar tag</li>
<li>Shared with your Family Sharing group</li>
</ul>
</div>
</div>
<div class="get-app">
<div>
<h3>{"Download DiaPetic" if STORE_URL else "Coming soon to the App Store"}</h3>
<p>{"Free to use on iPhone. Start with today's shots and meals, and add DiaPetic Gold ($9.99, one time, no subscription) when you want longer reports or more pets." if STORE_URL else "DiaPetic for iPhone will be available on the App Store soon."}</p>
{store_badge(54) if STORE_URL else NOTIFY}
</div>
{store_qr()}
</div>
<p class="safety" style="margin-top:24px"><strong>Important:</strong> DiaPetic is a record-keeping tool. It does not recommend insulin doses or changes to treatment and is not a substitute for veterinary care. Always follow your veterinarian's instructions.</p>
</div>
</section>
'''
APP_SCHEMA = {"@context": "https://schema.org", "@type": "SoftwareApplication",
  "name": "DiaPetic: Pet Diabetes Log", "alternateName": "DiaPetic",
  "operatingSystem": "iOS, watchOS", "applicationCategory": "HealthApplication",
  "description": "An iPhone app for tracking a diabetic dog or cat: insulin shots, meals, glucose readings, ketone tests, reminders, supplies and PDF reports for your vet. Everything stays on your iPhone, with no account. It never recommends insulin doses.",
  "url": f"{SITE}/", "downloadUrl": STORE_URL, "installUrl": STORE_URL,
  "image": f"{SITE}/img/icon-dog.png", "screenshot": f"{SITE}/img/reports.jpg",
  "author": ORG, "publisher": ORG,
  "offers": [
    {"@type": "Offer", "name": "DiaPetic", "price": "0", "priceCurrency": "USD", "category": "free", "url": STORE_URL},
    {"@type": "Offer", "name": "DiaPetic Gold (one time, no subscription)", "price": "9.99", "priceCurrency": "USD", "url": STORE_URL}]}
SITE_SCHEMA = {"@context": "https://schema.org", "@type": "WebSite", "name": "DiaPetic", "url": f"{SITE}/", "publisher": ORG}
page("index.html", "DiaPetic: Diabetes Tracker for Dogs and Cats", "Log insulin shots, meals and glucose for your diabetic dog or cat, get reminders, and share clear reports with your vet. Free for iPhone, no account.", home, schema=[APP_SCHEMA, SITE_SCHEMA])

# ---------------- Screen illustrations (demo pet "Biscuit") ----------------
def tog(on): return f'<span class="m-tog{" on" if on else ""}"></span>'
def pill(t, color, fill=False):
    return (f'<span class="m-pill m-fill" style="background:var({color}-f);color:var({color}-o)">{t}</span>' if fill
            else f'<span class="m-pill" style="color:var({color}-t);background:color-mix(in srgb, var({color}) 15%, transparent)">{t}</span>')
def fig(body, cap, alt):
    return f'<figure class="shotfig"><div class="mock" role="img" aria-label="{alt}">{body}</div><figcaption>{cap}</figcaption></figure>'

def ring(label, center, frac, color):
    # At a glance ring: grey track, colored arc from the top, label under it.
    r = 15; c = 2 * 3.14159 * r
    arc = f'<circle cx="20" cy="20" r="{r}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" stroke-dasharray="{c*frac:.1f} {c:.1f}" transform="rotate(-90 20 20)"/>' if frac > 0 else ''
    return (f'<div style="text-align:center;flex:1"><svg viewBox="0 0 40 40" width="52" height="52" aria-hidden="true">'
            f'<circle cx="20" cy="20" r="{r}" fill="none" stroke="var(--m-sep)" stroke-width="5"/>{arc}'
            f'<text x="20" y="24" text-anchor="middle" font-size="10" font-weight="800" fill="var(--m-fg)">{center}</text></svg>'
            f'<span class="m-sub" style="font-weight:700;color:var(--m-fg)">{label}</span></div>')
def glance(rings):
    return ('<div class="m-row" style="border:0;padding:0 2px"><span class="m-b">At a glance</span><span class="m-v" style="color:var(--m-indigo-t)">Edit</span></div>'
            '<div style="display:flex;gap:4px;margin:4px 0 12px">' + ''.join(rings) + '</div>')

MOCKS = {
"setup": fig('''
<div class="m-h">Insulin prescribed by your veterinarian</div>
<div class="m-card"><div class="m-row"><span>Insulin</span><span class="m-v">Vetsulin · U-40 ›</span></div></div>
<div class="m-h" style="color:var(--m-orange-t)">Morning shot</div>
<div class="m-card"><div class="m-row"><span>Units</span><span class="m-v">8</span></div><div class="m-row"><span>Time</span><span class="m-v">7:00 AM</span></div></div>
<div class="m-h" style="color:var(--m-indigo-t)">Evening shot</div>
<div class="m-card"><div class="m-row"><span>Units</span><span class="m-v">8</span></div><div class="m-row"><span>Time</span><span class="m-v">7:00 PM</span></div></div>
<div class="m-foot">Set units to 0 for a shot your pet doesn't get. DiaPetic records doses; it never recommends one.</div>
''', "Enter the insulin, doses and times exactly as prescribed.", "Setup screen with the prescribed insulin, morning shot 8 units at 7 AM and evening shot 8 units at 7 PM"),

"day": fig('''
''' + glance([ring("Meals","1/2",0.5,"var(--m-orange)"), ring("Shots","0/2",0,"var(--m-indigo)"), ring("Calories","48%",0.48,"#A65BE8")]) + '''
<div class="m-rt">
<div class="m-rt-tabs"><span class="m-rt-front">☀︎ Morning <i>· 7:00 AM</i></span><span class="m-rt-back">☾ Evening</span></div>
<div class="m-rt-band"><span class="m-rt-seg"></span><span class="m-rt-seg"></span><span class="m-rt-seg"></span><b>0 of 3 done</b></div>
<div class="m-rt-body">
<div class="m-rt-item"><span class="m-rt-ic">🍴</span><div><span class="m-b">Meal</span> <span class="m-rt-d">Feed first</span>
<div class="m-seg m-rt-meal"><span>All</span><span>Most</span><span>Some</span><span>None</span></div></div></div>
<div class="m-rt-item"><span class="m-rt-ic">💉</span><div><span class="m-b">Insulin</span> <span class="m-rt-d">8 units Vetsulin U-40</span>
<div class="m-rt-last"><i aria-hidden="true"></i>Last shot: Right shoulder, last night</div>
<div class="m-rt-giverow"><div class="m-rt-give">Give 8 units</div><span class="m-rt-pin" aria-hidden="true"><svg width="16" height="16" viewBox="0 0 18 18"><path d="M9 16 C9 16 3.5 10.5 3.5 7 A5.5 5.5 0 0 1 14.5 7 C14.5 10.5 9 16 9 16 Z" fill="none" stroke="#CC660A" stroke-width="1.8" stroke-linejoin="round"/><circle cx="9" cy="7" r="2" fill="#CC660A"/></svg></span></div></div></div>
<div class="m-rt-item"><span class="m-rt-ic">💊</span><div><span class="m-b">Supplements</span> <span class="m-rt-d">1 to check off</span>
<div><span class="m-rt-chip"><span class="m-check" aria-hidden="true"></span>Fish oil</span></div></div></div>
</div></div>
<div class="m-sheet" style="margin-top:10px">
<div><b>When was the shot given?</b>Record the time Biscuit actually got the insulin.</div>
<div>Just now (7:04 AM)</div><div>At the scheduled time (7:00 AM)</div><div>A different time…</div>
</div>
<div class="m-h" style="margin-top:12px">Today's log</div>
<div class="m-tiles">
<div class="m-tile"><span class="m-sub" style="color:var(--m-green-t)">Check-ins</span><b>Normal</b><span class="m-sub">Nothing different</span></div>
<div class="m-tile"><span class="m-sub" style="color:var(--m-red-t)">Glucose &amp; ketones</span><b>142</b><span class="m-sub">at 6:50 AM</span></div>
<div class="m-tile"><span class="m-sub" style="color:var(--m-green-t)">Walks</span><b>No walks</b><span class="m-sub">Add a walk</span></div>
<div class="m-tile"><span class="m-sub" style="color:var(--m-indigo-t)">Log weight</span><b>48 lb</b><span class="m-sub">Last on Oct 12</span></div>
</div>
''', "At a glance rings sit under the date. The routine for the time of day is in front, with the other routine's tab behind it, and tiles open the rest of the day.", "Tracker with At a glance rings for meals, shots and calories, the routine card with the Morning tab in front and the Evening tab behind, a progress bar showing 0 of 3 done, meal buttons All, Most, Some and None, a line saying the last shot was given in the right shoulder last night, a Give 8 units button with a pin button beside it for the shot location, Fish oil to check off, the When was the shot given menu, and tiles for check-ins, glucose and ketones, walks and weight"),

"journal": fig('''
<div class="m-nav"><span>Cancel</span><b>Thu, Oct 15</b><span class="m-b">Save</span></div>
<div class="m-mic"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/></svg></div>
<div style="text-align:center;font-weight:600;color:var(--m-indigo-t);font-size:14px">Tap to talk about the day</div>
<div class="m-card" style="margin-top:8px"><div class="m-row" style="display:block">Ate all his breakfast but seemed tired after our walk. Drinking a bit more water tonight. Ask the vet about the new food.</div></div>
<div class="m-card"><div class="m-row"><span>Time</span><span class="m-v">8:40 PM</span></div></div>
''', "Tap the microphone to dictate a journal entry.", "Journal editor with a large microphone button and a dictated entry"),

"reminders": fig('''
<div class="m-h" style="color:var(--m-indigo-t)">Insulin</div>
<div class="m-card"><div class="m-row"><span>Insulin time</span>''' + tog(True) + '''</div><div class="m-row"><span>Nudge if a shot isn't logged</span>''' + tog(True) + '''</div></div>
<div class="m-h" style="color:var(--m-orange-t)">Meals and care</div>
<div class="m-card"><div class="m-row"><span>Meals</span>''' + tog(True) + '''</div><div class="m-row"><span>Glucose checks</span>''' + tog(False) + '''</div></div>
<div class="m-h" style="color:var(--m-blue-t)">Supplies</div>
<div class="m-card"><div class="m-row"><span>Insulin running low</span>''' + tog(True) + '''</div><div class="m-row"><span>Time to open a new bottle</span>''' + tog(True) + '''</div></div>
''', "Choose the reminders that suit your routine.", "Reminders screen with switches for insulin time, missed-shot nudge, meals, glucose checks and supplies"),

"supplies": fig('''
<div class="m-h" style="color:var(--m-blue-t)">Insulin bottles</div>
<div class="m-card" style="padding:12px">
<div style="display:flex;align-items:center;gap:10px"><svg viewBox="0 0 40 40" width="48" height="48" aria-hidden="true"><circle cx="20" cy="20" r="15" fill="none" stroke="var(--m-sep)" stroke-width="5"/><circle cx="20" cy="20" r="15" fill="none" stroke="var(--m-blue)" stroke-width="5" stroke-linecap="round" stroke-dasharray="66 94.2" transform="rotate(-90 20 20)"/><text x="20" y="24" text-anchor="middle" font-size="10" font-weight="800" fill="var(--m-fg)">30d</text></svg>
<span><span class="m-b">Insulin on hand</span><span class="m-sub">Lasts until about Dec 30</span></span></div>
<div style="position:relative;height:46px;margin:14px 6px 4px">
<div style="position:absolute;left:0;right:0;top:20px;height:4px;border-radius:2px;background:color-mix(in srgb, var(--m-blue) 35%, transparent)"></div>
<div style="position:absolute;left:0;width:38%;top:20px;height:4px;border-radius:2px;background:var(--m-blue)"></div>
<span style="position:absolute;left:-5px;top:15px;width:14px;height:14px;border-radius:50%;background:var(--m-blue)"></span>
<span style="position:absolute;left:38%;top:15px;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:var(--m-card);border:3px solid var(--m-blue);box-sizing:border-box"></span>
<span style="position:absolute;left:82%;top:14px;width:16px;height:16px;margin-left:-8px;border-radius:50%;background:var(--m-orange)"></span>
<span style="position:absolute;right:-5px;top:15px;width:14px;height:14px;border-radius:50%;background:var(--m-card);border:3px solid var(--m-blue);box-sizing:border-box"></span>
<span class="m-sub" style="position:absolute;left:0;top:34px">Today</span><span class="m-sub" style="position:absolute;left:38%;top:-4px;transform:translateX(-50%)">Open next</span><span class="m-sub" style="position:absolute;right:0;top:-4px">Runs out</span>
</div>
<div class="m-tiles" style="grid-template-columns:repeat(3,minmax(0,1fr));margin-top:6px">
<div class="m-tile"><span class="m-sub">Open next</span><b style="font-size:16px">Nov 22</b></div>
<div class="m-tile" style="background:color-mix(in srgb, var(--m-orange) 18%, var(--m-card))"><span class="m-sub">Order by</span><b style="font-size:16px">Dec 23</b></div>
<div class="m-tile"><span class="m-sub">Runs out</span><b style="font-size:16px">Dec 30</b></div>
</div>
<span class="m-sub" style="margin-top:6px">Dates use the current dose: 8 units, twice a day.</span>
</div>
<div class="m-card" style="margin-top:10px"><div class="m-row"><span>Bottle in use</span><span class="m-v">210 units ›</span></div><div class="m-row"><span>Unopened bottles</span><span class="m-v">1 ›</span></div><div class="m-row"><span>Prescription</span><span class="m-v">2 refills left ›</span></div></div>
<div class="m-btns">''' + pill("Open new bottle", "--m-blue", True) + pill("Got a new bottle", "--m-blue") + '''</div>
''', "The timeline shows when to open the next bottle, when to order a refill and when the insulin runs out.", "Insulin bottles page with a ring showing 30 days of insulin on hand, a timeline with Today, Open next, an orange Order by pin and Runs out, date tiles for Nov 22, Dec 23 and Dec 30, and rows for the bottle in use, unopened bottles and the prescription"),

"vet": fig('''
<div class="m-h" style="color:var(--m-red-t)">Next appointment</div>
<div class="m-card">
<div class="m-row" style="display:block"><span class="m-b">Glucose curve</span><span class="m-sub" style="color:var(--m-fg)">Thu, Oct 22 · 8:00 AM – 4:00 PM</span><span class="m-sub">Bring: the insulin, a morning meal, your questions</span></div>
<div class="m-btns" style="display:grid;grid-template-columns:repeat(3,1fr)">''' + pill("Call", "--m-red") + pill("Directions", "--m-red") + pill("In Calendar", "--m-red") + '''</div>
</div>
''', "Each appointment shows the time, what to bring, and quick actions.", "Next appointment card for a glucose curve with Call, Directions and In Calendar buttons"),

"reports": fig('''
<div class="m-title">Reports</div>
<div class="m-h">At a glance · 30 days</div>
<div class="m-tiles">
<div class="m-tile"><span class="m-sub" style="color:var(--m-green-t)">Food eaten</span><b>96%</b><span class="m-sub">of planned meals</span></div>
<div class="m-tile"><span class="m-sub" style="color:var(--m-orange-t)">Calories a day</span><b>712</b><span class="m-sub">97% of target</span></div>
<div class="m-tile"><span class="m-sub" style="color:var(--m-indigo-t)">Shots given</span><b>100%</b><span class="m-sub">0 not logged</span></div>
<div class="m-tile"><span class="m-sub" style="color:var(--m-blue-t)">Weight</span><b>48 lb</b><span class="m-sub">steady</span></div>
</div>
<div class="m-card" style="margin-top:10px"><div class="m-row"><span>Share a PDF report</span><span class="m-v">›</span></div></div>
<div class="m-h" style="margin-top:10px">Details</div>
<div class="m-card"><div class="m-row"><span>Shot consistency</span><span class="m-v">›</span></div><div class="m-row"><span>Symptoms</span><span class="m-v">›</span></div><div class="m-row"><span>Food and diet</span><span class="m-v">›</span></div></div>
''', "A summary of recent weeks, with a page for each topic.", "Reports at a glance: food eaten 96 percent, 712 calories a day, shots given 100 percent, weight 48 pounds, with Share a PDF report and Details rows"),

"pettab": fig('''
<div class="m-petcard"><span class="m-gold-label">DIAPETIC GOLD</span><span class="m-share" aria-hidden="true">&#x2191;</span>
<img class="m-petcard-photo" src="img/biscuit.jpg" alt="" width="64" height="64">
<div class="m-petcard-name">Biscuit</div>
<div class="m-petcard-sub">Labrador Retriever<br>7 yrs, 2 mos · Neutered male · 66 lbs</div>
<div class="m-petcard-tags"><span>Type 1 diabetes</span><span>Vetsulin U-40</span><span>Twice a day</span></div>
<div class="m-petcard-grid"><div><i>Color</i>Yellow</div><div><i>Birthday</i>Sep 12, 2019</div><div><i>Microchip</i>985112006543210</div><div><i>Vet clinic</i>Maple Street Animal Clinic<br><u>(555) 010-2468</u></div></div>
</div>
<div class="m-h">Biscuit's details</div>
<div class="m-card"><div class="m-row"><span>Pet details</span><span class="m-v">›</span></div><div class="m-row"><span>Insulin and shot times</span><span class="m-v">›</span></div><div class="m-row"><span>Meals and treats</span><span class="m-v">›</span></div><div class="m-row"><span>Supplements</span><span class="m-v">›</span></div><div class="m-row"><span>Medications</span><span class="m-v">›</span></div><div class="m-row"><span>Home tests</span><span class="m-v">›</span></div><div class="m-row"><span>Weight</span><span class="m-v">›</span></div></div>
<div class="m-h">Staying on top of it</div>
<div class="m-card"><div class="m-row"><span>Reminders</span><span class="m-v">›</span></div><div class="m-row"><span>Insulin Supplies</span><span class="m-v">›</span></div></div>
<div class="m-card" style="margin-top:10px"><div class="m-row"><span>Support DiaPetic</span><span class="m-v">›</span></div></div>
<div class="m-h">App</div>
<div class="m-card"><div class="m-row"><span>App icon</span><span class="m-v">›</span></div><div class="m-row"><span>Help and support</span><span class="m-v">›</span></div><div class="m-row"><span>Backup</span><span class="m-v">›</span></div><div class="m-row"><span>App settings</span><span class="m-v">›</span></div></div>
''', "Your pet's card, then a short list of rows, each opening its own page.", "Pet tab opening with Biscuit's indigo card with a gold border: photo, name, breed, age, sex and weight, tags, color, birthday, microchip and vet clinic, then rows for pet details, insulin and shot times, meals and treats, supplements, medications, home glucose and weight, then Reminders and Insulin Supplies, Support DiaPetic, and the app rows"),

"emergency": fig('''
<div class="m-title" style="color:var(--m-red-t)">Emergency</div>
<div class="m-card"><div class="m-row" style="justify-content:center">''' + pill("Help me decide what to do", "--m-red", True) + '''</div></div>
<div class="m-h">Call now</div>
<div class="m-card"><div class="m-row"><span>Your veterinarian</span><span class="m-v" style="color:var(--m-red-t)">Call</span></div><div class="m-row"><span>Emergency clinic</span><span class="m-v" style="color:var(--m-red-t)">Call</span></div><div class="m-row"><span>Pet poison hotline</span><span class="m-v" style="color:var(--m-red-t)">Call</span></div></div>
<div class="m-h">Quick guides</div>
<div class="m-card"><div class="m-row"><span>Low blood sugar</span><span class="m-v">›</span></div><div class="m-row"><span>Unsure if the shot was given</span><span class="m-v">›</span></div></div>
''', "Calls, guided questions and step-by-step guides, available from every screen.", "Emergency screen with a Help me decide button, call buttons and quick guides"),

"backup": fig('''
<div class="m-title">Backup and restore</div>
<div class="m-card"><div class="m-row" style="justify-content:center">''' + pill("Back up now", "--m-blue", True) + '''</div><div class="m-row"><span>Last backup</span><span class="m-v">Today, 7:10 AM</span></div><div class="m-row"><span>Weekly automatic copy</span><span class="m-v">Keeps 4</span></div></div>
<div class="m-card"><div class="m-row"><span style="color:var(--m-blue-t)">Restore from backup</span><span class="m-v">›</span></div></div>
<div class="m-foot">Save the file to iCloud Drive or anywhere in Files.</div>
''', "Back up to iCloud Drive or Files, and restore on a new iPhone.", "Backup and restore screen with Back up now and Restore from backup"),
}

# ---------------- Guide (How to use hub + chapters) ----------------
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "guide_content.py")).read())

def chapter_file(slug): return f"guide-{slug}.html"

def chapter_desc(summary):
    """One-line summary plus a closing line, picked so the description lands at 140-160 characters."""
    for tail in ("Part of the DiaPetic guide to tracking a diabetic dog or cat on iPhone.",
                 "Part of the free DiaPetic guide to tracking a diabetic dog or cat's care on iPhone.",
                 "Part of the free DiaPetic guide to tracking a diabetic dog or cat's insulin, meals and care on iPhone."):
        d = f"{summary} {tail}"
        if len(d) >= 140: break
    return d

cards = "".join(
    f'<a class="chapter" href="{chapter_file(slug)}"><span class="num">{i}</span><span><strong>{title}</strong><span>{summary}</span></span></a>'
    for i, (slug, title, summary, _intro, _secs, _mocks) in enumerate(CHAPTERS, 1))
hub = f'''
<div class="wrap">
<header class="page-head narrow">
<p class="eyebrow">How to use</p>
<h1>The DiaPetic guide</h1>
<p>This guide explains each part of DiaPetic in detail. If you are new to the app, begin with <a href="{chapter_file("getting-started")}">Getting started</a> and then read <a href="{chapter_file("tracker")}">The Daily Tracker</a>. You can open the guide from within the app at any time under your pet\u2019s tab \u203a Help and support. The illustrations show a sample pet named Biscuit.</p>
</header>
<nav class="chapters" aria-label="Guide chapters">{cards}</nav>
<h2 id="owner-guides" style="margin-top:44px">Guides for owners</h2>
<p style="margin-top:8px">Longer guides for owners on the first months, daily care, vet visits and what to do when something seems wrong are on the <a href="learn.html">Learn</a> page.</p>
<p class="safety" style="margin-top:32px"><strong>Please note:</strong> DiaPetic keeps records and sends reminders. It does not recommend insulin doses or changes to treatment. Always follow your veterinarian\u2019s instructions.</p>
<p style="margin:20px 0 56px">If you cannot find what you need, see the <a href="faq.html">FAQ</a> or email <a href="mailto:support@diapetic.com">support@diapetic.com</a>.</p>
</div>
'''
page("help.html", "How to Use DiaPetic | Pet Diabetes Log Guide", "The complete DiaPetic guide: setup, daily logging, food, medications, glucose, reminders, supplies, vet visits, reports, emergencies and backups.", hub)

for i, (slug, title, summary, intro, secs, mocks) in enumerate(CHAPTERS):
    toc = "".join(f'<li><a href="#{a}">{h}</a></li>' for a, h, _ in secs)
    # place each illustration after the section it belongs to
    placed = {"setup": "insulin", "day": "shots", "journal": "journal", "reminders": "insulin",
              "supplies": "syringes", "vet": "appointments", "reports": "progress", "emergency": "summary", "backup": "restore", "pettab": "help"}
    body_secs = ""
    for a, h, html in secs:
        body_secs += f'<h2 id="{a}">{h}</h2>{html}'
        for m in mocks:
            if placed.get(m) == a:
                body_secs += MOCKS[m]
    prev_link = f'<a href="{chapter_file(CHAPTERS[i-1][0])}">\u2039 {CHAPTERS[i-1][1]}</a>' if i > 0 else '<a href="help.html">\u2039 All chapters</a>'
    next_link = f'<a href="{chapter_file(CHAPTERS[i+1][0])}">{CHAPTERS[i+1][1]} \u203a</a>' if i < len(CHAPTERS) - 1 else '<a href="faq.html">FAQ \u203a</a>'
    body = f'''
<div class="wrap narrow">
<header class="page-head">
<p class="eyebrow"><a href="help.html">Guide</a> \u00b7 Chapter {i + 1} of {len(CHAPTERS)}</p>
<h1>{title}</h1>
{intro}
</header>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>{toc}</ol></nav>
<article class="article">
{body_secs}
<nav class="pager" aria-label="Chapters">{prev_link}{next_link}</nav>
</article>
</div>
'''
    page(chapter_file(slug), f"{title} \u00b7 DiaPetic guide", chapter_desc(summary), body, nav_key="help.html")

# ---------------- FAQ ----------------
faq_groups = [
("Using the app", [
("Is DiaPetic free?", "<p>Yes. Daily logging, insulin reminders, emergency help, the Vet tab, supply tracking, backups and on-screen reports for the last 30 days are free to use, with no trial period and no ads. DiaPetic Gold is an optional one-time purchase of $9.99 that adds PDF reports for your vet, longer trends, more pets and other extras.</p>"),
("I forgot to record a shot. Can I add it later?", "<p>Yes. Go to that day on the Tracker by swiping back or using the calendar button, tap <strong>Give</strong> on the shot, and choose <strong>A different time…</strong> to enter when it was given.</p>"),
("What does \"Not logged\" mean?", "<p>It means the scheduled time has passed and no shot has been recorded yet. It does not necessarily mean the shot was missed. If reminders are on, DiaPetic will send a follow-up.</p><p>If you are unsure whether the shot was given, do not give another one. Call your vet.</p>"),
("Does DiaPetic recommend insulin doses?", "<p>No. Insulin doses must always come from your veterinarian. DiaPetic records the prescribed dose and what was actually given, so your veterinarian has accurate information for making those decisions.</p>"),
("Can I track ketones?", "<p>Yes. Open the <strong>Glucose &amp; ketones</strong> tile on the Tracker and tap <strong>Add ketone test</strong>. You can record a urine strip result (Negative, Trace, Small, Moderate or Large) or a blood ketone meter reading in mmol/L. A positive result asks you to call your veterinarian and links to the DKA guide. Ketone tests are free and appear in History, Reports and the PDF report. See <a href=\"guide-glucose.html#ketones\">Ketone tests</a>.</p>"),
("Can I log a shot without opening the app?", "<p>Yes. Press and hold the shot reminder and tap <strong>Given just now</strong>. The button also appears on an Apple Watch. It records the prescribed units at the current time. If the shot needs a second look, for example if a shot is already logged, DiaPetic records nothing and sends a message explaining why.</p>"),
("Why did DiaPetic ask if I am sure?", "<p>DiaPetic asks before saving a shot when another shot is already logged within about 10 hours of that time. This helps catch the same shot being given twice, for example when two people care for your pet. The check only compares the times in your records. It never suggests a dose.</p><p>If you are unsure whether a shot was given, do not give another one. Call your vet.</p>"),
("Can I record where each shot was given?", "<p>Yes, on iPhone. Tap the pin button beside <strong>Give</strong> and tap the spot on the outline of your dog or cat: the scruff, either shoulder, either side or either hip. The card then shows where the last shot was given, which helps if your veterinarian has asked you to switch sides. Choosing a spot is optional and free. DiaPetic only records the location and never suggests one, so ask your vet which spots to use.</p>"),
("Can I use DiaPetic for a cat, or for more than one pet?", "<p>Yes. DiaPetic works for both dogs and cats. Your first pet is free, and additional pets are included with DiaPetic Gold.</p>"),
("Can two people use DiaPetic for the same pet?", "<p>Not yet. Each iPhone currently keeps its own records. Sharing between family members is planned for a future update.</p>"),
("Why are reminders not appearing?", "<p>First, go to iPhone <strong>Settings › Notifications › DiaPetic</strong> and make sure notifications are allowed. Then check that a Focus mode, such as Sleep or Do Not Disturb, is not silencing them. In DiaPetic, open your pet's tab › Reminders to confirm that the reminder is turned on.</p>"),
("Can I speak instead of typing?", "<p>Yes. In the journal and the suggestion box, tap the microphone and speak. The first time, your iPhone will ask for permission to use the microphone and speech recognition.</p>"),
]),
("Your data and privacy", [
("Where is my information stored?", "<p>Your information is stored only on your iPhone. DiaPetic has no accounts, advertising, analytics or servers. Information leaves your phone only when you choose to share it, for example by sending a report or saving a backup.</p>"),
("Can my vet see my records?", "<p>Your vet sees only what you send, such as a PDF report or an email from the Vet tab. There is no online portal or automatic sharing.</p>"),
("How do I move to a new iPhone?", "<p>On your current iPhone, go to your pet's tab › Backup and restore, tap <strong>Back up now</strong> and save the file to iCloud Drive. On the new iPhone, install DiaPetic, open Backup and restore, tap <strong>Restore from backup…</strong> and select the file.</p>"),
("What happens to my records if I delete the app?", "<p>Deleting the app removes its data from your iPhone. Your records can be recovered only from a backup, so be sure to make one first.</p>"),
]),
("DiaPetic Gold and purchases", [
("What does DiaPetic Gold include? Is it a subscription?", "<p>It is not a subscription. DiaPetic Gold is a one-time purchase of $9.99. It adds PDF and CSV reports, 90- and 180-day trends, medication schedules with your own times, medication supply with refill reminders, multiple pets, your pet's photo, custom reminders, and dog and cat app icons with seasonal designs or a gold collar tag. It is shared with your Family Sharing group.</p>"),
("Why is there no subscription?", "<p>DiaPetic was made by the owner of a diabetic dog, who knows how quickly insulin, supplies and vet visits add up. Paying once for Gold felt fairer than another monthly bill. You buy it once, and it is shared with your Family Sharing group.</p>"),
("How do I redeem a DiaPetic Gold code?", "<p>Open DiaPetic Gold in the app, from the Gold card in your pet's tab or any button marked (Gold), and tap <strong>Redeem a code</strong>. Type the code and confirm. Gold unlocks as soon as the App Store accepts the code. If the code came with a QR code, you can also scan it with your iPhone's camera.</p>"),
("How do I restore DiaPetic Gold on another iPhone?", "<p>Open the Gold screen in your pet's tab and tap <strong>Restore purchase</strong> while signed in with the same Apple Account.</p>"),
("What are tips?", "<p>Tips are optional contributions, available under <em>Support DiaPetic</em>, that help cover the cost of maintaining the app. They do not add any features. The tools for your pet's safety are part of the free app.</p>"),
("How do I change the app icon?", "<p>With DiaPetic Gold, go to your pet's tab › App icon. Choose Obi the dog or Kitty, then choose Seasons and holidays (the icon changes through the year), keep it the same all year, keep one seasonal look, or choose the Gold tag look with a gold collar tag and a star.</p>"),
]),
]
groups = ""
for g, items in faq_groups:
    groups += f"<h2>{g}</h2>" + "".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in items)
faq_body = f'''
<div class="wrap narrow">
<header class="page-head">
<p class="eyebrow">FAQ &amp; support</p>
<h1>Frequently asked questions</h1>
<p>Answers to common questions about DiaPetic. For step-by-step instructions, see the <a href="help.html">guide</a>.</p>
</header>
<div class="faq article">
{groups}
<div class="contact">
<h2>Still need help?</h2>
<p>Please email us with your iPhone model and a description of what happened. We also welcome suggestions, which you can send from within the app under your pet's tab › Help and support › Suggestion box.</p>
<a href="mailto:support@diapetic.com">support@diapetic.com</a>
</div>
<p class="safety" style="margin-top:28px"><strong>In an emergency</strong>, call your veterinarian or the nearest emergency clinic. For possible poisoning, contact the ASPCA Animal Poison Control Center at (888) 426-4435. A consultation fee may apply.</p>
</div>
</div>
'''
FAQ_SCHEMA = {"@context": "https://schema.org", "@type": "FAQPage",
  "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
                 for _g, items in faq_groups for q, a in items]}
page("faq.html", "DiaPetic FAQ | Dog & Cat Diabetes Tracking Questions", "Answers about DiaPetic, the diabetes tracker for dogs and cats: logging shots, reminders, privacy, backups, DiaPetic Gold and how to reach support.", faq_body, schema=[FAQ_SCHEMA])

# ---------------- Privacy ----------------
# Dec 5, 2026: iPhone and Android. Set PRIVACY_EFFECTIVE to the day this goes live.
PRIVACY_EFFECTIVE = "December 5, 2026"
privacy_body = f'''
<div class="wrap narrow">
<header class="page-head">
<p class="eyebrow">Privacy</p>
<h1>Privacy policy</h1>
<p>Effective {PRIVACY_EFFECTIVE}</p>
</header>
<article class="article">
<p><strong>Summary:</strong> DiaPetic does not collect your data. The information you enter remains on your phone. The app has no accounts, advertising, analytics or tracking, and the developer operates no server that receives your information.</p>

<h2>Who we are</h2>
<p>DiaPetic ("we," "us") is an app for iPhone and Android phones made by an independent developer. You can contact us at <a href="mailto:support@diapetic.com">support@diapetic.com</a>.</p>

<h2>Information you enter</h2>
<p>Your pet's details, shots, meals, check-ins, glucose readings, journal entries, supplies, appointments and settings are stored only on your phone, in the app's private storage. We have no access to them.</p>

<h2>When information leaves your phone</h2>
<p>Information leaves your phone only when you choose to share it:</p>
<ul>
<li><strong>Sharing:</strong> reports, the pet information sheet and CSV files are sent only to the destinations you choose, such as email, Messages, AirDrop, Files, Google Drive or a printer.</li>
<li><strong>Email:</strong> emails to your vet and messages from the suggestion box are sent from your own email app, and you can review them before sending. Messages sent to us are used only to respond and to improve the app.</li>
<li><strong>Backups on iPhone:</strong> backup files are saved to the location you choose, such as iCloud Drive or Files. Backups stored in iCloud are kept in your own iCloud account under Apple's terms.</li>
<li><strong>Backups on Android:</strong> backup files are saved to the location you choose, such as Google Drive or a folder on your phone. Weekly copies are kept inside DiaPetic unless you choose a folder for them. DiaPetic turns off Android's automatic cloud backup, so the system does not copy your records to Google. Android's phone-to-phone transfer can move them directly to a new phone.</li>
</ul>

<h2>Permissions the app may ask for</h2>
<h3>On iPhone</h3>
<ul>
<li><strong>Notifications:</strong> to deliver the reminders you turn on.</li>
<li><strong>Calendar:</strong> to add your pet's appointments to your calendar and update or remove them when you change them in the app. DiaPetic does not read or share your other events.</li>
<li><strong>Camera:</strong> only to read calorie information from pet food labels. No photos are taken or saved.</li>
<li><strong>Location:</strong> only to find veterinarians and emergency clinics near you, using Apple Maps. Your location is not stored.</li>
<li><strong>Microphone and speech recognition:</strong> only while you dictate a journal entry or suggestion. Recordings are not saved; only the resulting text is kept. Speech is processed on your iPhone when supported; otherwise it is processed by Apple under Apple's privacy policy.</li>
</ul>
<p>You can change any of these permissions in iPhone Settings › DiaPetic.</p>
<h3>On Android</h3>
<ul>
<li><strong>Notifications:</strong> to deliver the reminders you turn on.</li>
<li><strong>Alarms and reminders:</strong> so insulin reminders arrive on time.</li>
<li><strong>Start after a restart:</strong> so your reminders are set again after the phone restarts.</li>
</ul>
<p>DiaPetic for Android has no internet permission, so it cannot send anything over the internet by itself. It does not ask for your camera, photos, location, calendar or microphone. The pet photo, maps and calendar open in the apps you already use, and only what you pick comes back to DiaPetic. You can change these permissions in Settings › Apps › DiaPetic.</p>

<h2>Purchases and ratings</h2>
<p>On iPhone, purchases of DiaPetic Gold and tips are processed by Apple through the App Store. On Android, purchases of DiaPetic Gold are processed by Google through Google Play. We do not receive your payment information. Apple and Google may provide us with anonymous sales information, such as the number of purchases. Rating requests are displayed by Apple or Google.</p>

<h2>Children</h2>
<p>DiaPetic is intended for adults caring for a pet and is not directed at children. We do not knowingly collect information from anyone.</p>

<h2>This website</h2>
<p>diapetic.com does not use cookies. It uses Cloudflare Web Analytics to count page views and see which pages are visited. Cloudflare provides this service and does not track individual visitors for these counts. None of this involves the app or anything you enter in it. The site is hosted by GitHub Pages, which may keep standard server logs, such as IP addresses, for security purposes under GitHub's privacy statement.</p>

<h2>Not veterinary advice</h2>
<p>DiaPetic is a record-keeping tool. It does not recommend insulin doses or changes to treatment and is not a substitute for veterinary care.</p>

<h2>Changes to this policy</h2>
<p>If this policy changes, we will update this page and its effective date. If a change affects how your information is handled, we will also describe it in the app's release notes.</p>

<h2>Contact</h2>
<p>For questions about this policy, email <a href="mailto:support@diapetic.com">support@diapetic.com</a>.</p>
</article>
</div>
'''
page("privacy.html", "DiaPetic Privacy Policy", "DiaPetic does not collect your data. Everything you enter stays on your phone, with no account, no advertising and no tracking. Read the full policy.", privacy_body)

# 404 and custom domain
page("404.html", "Page not found · DiaPetic", "The page you requested does not exist.", noindex=True, body='<div class="wrap narrow"><header class="page-head"><h1>Page not found</h1><p>The page you requested does not exist. Please visit the <a href="/">home page</a>, the <a href="help.html">guide</a> or the <a href="faq.html">FAQ</a>.</p></header></div>')
open(os.path.join(OUT, "CNAME"), "w").write("diapetic.com\n")
open(os.path.join(OUT, "README.md"), "w").write("# diapetic.com\n\nThe DiaPetic website: home, how to use, FAQ & support, privacy policy. Plain HTML and CSS, hosted on GitHub Pages.\n\nThe pages are generated from `build.py` in the app project; edit there or edit the HTML directly.\n")
# ---------------- Guides for owners ----------------
AUTHOR_LINE = "By the developer of DiaPetic, who cares for Obi, a diabetic Sheepadoodle"
def nice_date(d): return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")
for slug, ttag, desc, h1, intro, secs, published, modified in ARTICLES:
    toc = "".join(f'<li><a href="#{a}">{h}</a></li>' for a, h, _ in secs)
    body_secs = "".join(f'<h2 id="{a}">{h}</h2>{html}' for a, h, html in secs)
    src = SOURCES.get(slug, [])
    sources_html = f'<p class="note" style="margin-top:20px"><strong>Further reading:</strong> {" · ".join(src)}</p>' if src else ""
    others = "".join(f'<li><a href="{article_file(o[0])}">{o[3]}</a></li>' for o in ARTICLES if o[0] != slug)
    body = f'''
<div class="wrap narrow">
<header class="page-head">
<p class="eyebrow"><a href="learn.html">Learn</a></p>
<h1>{h1}</h1>
<p class="note">{AUTHOR_LINE} · Updated {nice_date(modified)}</p>
{intro}
</header>
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>{toc}</ol></nav>
<article class="article">
{body_secs}
<div class="get-app" style="margin-top:36px">
<div>
<h3>Try DiaPetic</h3>
<p>DiaPetic is free on iPhone. Everything stays on your iPhone. No account, no tracking. DiaPetic Gold is $9.99, one time, no subscription. <a href="/">Learn more about DiaPetic</a>.</p>
{store_badge(48)}
</div>
</div>
<p class="safety" style="margin-top:24px"><strong>Important:</strong> DiaPetic is a record-keeping tool. It does not recommend insulin doses or changes to treatment and is not a substitute for veterinary care. Always follow your veterinarian\u2019s instructions. This guide is general information, not medical advice for your pet.</p>
{sources_html}
<h2>More guides for owners</h2>
<ul>{others}</ul>
</article>
</div>
'''
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
              "image": f"{SITE}/img/icon-dog.png", "datePublished": published, "dateModified": modified,
              "author": ORG,
              "publisher": ORG, "mainEntityOfPage": page_url(article_file(slug)), "inLanguage": "en"}
    page(article_file(slug), ttag, desc, body, nav_key="learn.html", og_type="article", schema=[schema], lastmod=modified)

# ---------------- Learn hub ----------------
groups = "".join(f'<h2 style="margin-top:40px">{g}</h2><nav class="chapters" aria-label="{g}">{article_cards(sl)}</nav>' for g, sl in LEARN_GROUPS)
learn_body = f'''
<div class="wrap narrow">
<header class="page-head">
<p class="eyebrow">Learn</p>
<h1>Guides for owners of diabetic dogs and cats</h1>
<p class="lead">Plain guides on the first months after a diagnosis, daily care, vet visits and what to do when something seems wrong. They focus on keeping good records and knowing when to call your vet, whether or not you use DiaPetic.</p>
</header>
{groups}
<p class="safety" style="margin-top:40px"><strong>Important:</strong> These guides are general information, not medical advice for your pet. DiaPetic is a record-keeping tool. It does not recommend insulin doses or changes to treatment and is not a substitute for veterinary care. Always follow your veterinarian\u2019s instructions.</p>
<p style="margin:20px 0 56px">For step-by-step help with the app, see <a href="help.html">How to use DiaPetic</a>.</p>
</div>
'''
LEARN_SCHEMA = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Guides for owners of diabetic dogs and cats",
                "url": page_url("learn.html"), "publisher": ORG,
                "hasPart": [{"@type": "Article", "headline": a[3], "url": page_url(article_file(a[0]))} for a in ARTICLES]}
page("learn.html", "Pet Diabetes Guides for Dog and Cat Owners | DiaPetic",
     "Plain guides for owners of diabetic dogs and cats: the first 90 days, glucose meters, insulin schedules, vet visits, low blood sugar, ketones and when to call.",
     learn_body, schema=[LEARN_SCHEMA])

# robots.txt and sitemap.xml
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: {SITE}/sitemap.xml\n")
urls = "".join(f"<url><loc>{u}</loc><lastmod>{m}</lastmod></url>\n" for u, m in SITEMAP)
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print("built")
