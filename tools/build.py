#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
# Writes every page of the Joel Ardway Photography demo into the repo root.
# Run from the repo root: python3 tools/build.py
import html, os
from PIL import Image
from photos import PHOTOS

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://martialsystems.github.io/wedding-photographer-demo/"
NAME = "Joel Ardway Photography"
PHONE = "(219) 555-0174"
TEL = "+12195550174"
EMAIL = "studio@ardwayphoto.example"
ADDR = "212 Mill Street, Cass Hollow, IN 46999"

def esc(s): return html.escape(s, quote=True)

_dims = {}
def dims(name, w):
    if name not in _dims:
        _dims[name] = Image.open(os.path.join(SITE, "img", f"{name}-600.webp")).size
    W, H = _dims[name]
    return w, round(H * w / W)

def img(name, sizes, eager=False, alt=None, high=False):
    a = PHOTOS[name][2] if alt is None else alt
    w, h = dims(name, 1000)
    srcset = ", ".join(f"img/{name}-{x}.webp {x}w" for x in (400, 600, 1000, 1600))
    load = 'loading="eager"' if eager else 'loading="lazy" decoding="async"'
    pr = ' fetchpriority="high"' if high else ""
    return (f'<img src="img/{name}-1000.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{esc(a)}" {load}{pr}>')

NAV = [("portfolio.html", "Weddings"), ("packages.html", "Packages &amp; pricing"),
       ("booking.html", "Booking &amp; FAQ"), ("about.html", "About")]

def header(cur):
    links = []
    for href, label in NAV:
        c = ' aria-current="page"' if href == cur else ""
        links.append(f'<a href="{href}"{c}>{label}</a>')
    c = ' aria-current="page"' if cur == "contact.html" else ""
    links.append(f'<a class="nav-cta" href="contact.html"{c}>Check a date</a>')
    home_cur = ' aria-current="page"' if cur == "index.html" else ""
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head" data-nav>
<div class="container">
<a class="brand" href="index.html"{home_cur}><strong>Joel Ardway</strong><span>Wedding &amp; portrait photography, Cass Hollow, Indiana</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="nav" id="site-nav" aria-label="Main">
{chr(10).join(links)}
</nav>
</div>
</header>'''

FOOTER = f'''<footer class="site-foot">
<div class="container">
<div class="foot-cols">
<div>
<p class="foot-name">{NAME}</p>
<p>Weddings and portraits in northern Indiana and southwest Michigan.</p>
<p>Studio visits by appointment<br>{ADDR}</p>
<p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
<div>
<h2>Pages</h2>
<ul>
<li><a href="portfolio.html">Weddings</a></li>
<li><a href="packages.html">Packages &amp; pricing</a></li>
<li><a href="booking.html">Booking &amp; FAQ</a></li>
<li><a href="about.html">About</a></li>
<li><a href="contact.html">Check a date</a></li>
</ul>
</div>
<div>
<h2>Quick answers</h2>
<ul>
<li><a href="packages.html#travel">Travel fees</a></li>
<li><a href="packages.html#delivery">Gallery delivery</a></li>
<li><a href="booking.html#payments">Retainer and payments</a></li>
<li><a href="about.html#credits">Photo credits</a></li>
</ul>
</div>
</div>
<div class="foot-legal">
<p>Demo site by <a href="https://martialwebstudios.com/">Martial Web Studios</a>, a Martial Systems LLC studio. Joel Ardway Photography, its couples, venues, prices, address and phone number are fictional.</p>
<p>Photos are by Pexels photographers, used under the Pexels License. The people in them are not clients and do not endorse this business.</p>
<p>&copy; 2026 Martial Systems LLC. All rights reserved.</p>
</div>
</div>
</footer>'''

def page(fname, title, desc, cur, body, scripts=""):
    full_title = title if fname == "index.html" else f"{title} | {NAME}"
    canon = BASE_URL + ("" if fname == "index.html" else fname)
    doc = f'''<!doctype html>
<!-- Copyright (c) 2026 Martial Systems LLC. All rights reserved. Demo site by Martial Web Studios. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#f7f4ee">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="site.js" defer></script>
<script src="same-page.js" defer></script>
<script src="scroll-nav.js" defer></script>
{scripts}</body>
</html>
'''
    with open(os.path.join(SITE, fname), "w") as f:
        f.write(doc)

def facts(rows):
    return '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"

def facts_stack(rows):
    return facts(rows).replace('<dl class="facts">', '<dl class="facts facts--stack">', 1)

def table(head, rows, cls="", caption=""):
    th = "".join(f'<th scope="col"{" class=num" if h.startswith("~") else ""}>{h.lstrip("~")}</th>' for h in head)
    body = []
    for r in rows:
        cells = []
        for i, (h, v) in enumerate(zip(head, r)):
            lab = esc(html.unescape(h.lstrip("~")))
            num = ' class="num price"' if h.startswith("~") else ""
            if i == 0:
                cells.append(f'<th scope="row" data-th="{lab}"><span>{v}</span></th>')
            else:
                cells.append(f'<td data-th="{lab}"{num}><span>{v}</span></td>')
        body.append("<tr>" + "".join(cells) + "</tr>")
    cap = f"<caption>{caption}</caption>" if caption else ""
    return f'<div class="table-wrap"><table class="{cls}">{cap}<thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'

# ---------------------------------------------------------------- weddings
WEDDINGS = [
  dict(slug="wedding-grace-daniel.html", couple="Grace &amp; Daniel", venue="The Ostley House",
       town="Cass Hollow, Indiana", date="Saturday, September 19, 2026", short="September 19, 2026",
       hours="9 hours, 12:30 to 9:30 pm", team="Joel Ardway and Anna Ruiz", guests="180",
       delivered="740", turnaround="October 27, 2026 (38 days)", package="Full day with second photographer",
       cover=["gd-11", "gd-14"], card="gd-14",
       photos=["gd-01","gd-04","gd-02","gd-03","gd-05","gd-06","gd-07","gd-08","gd-09","gd-10","gd-11","gd-13","gd-12","gd-14","gd-15"],
       lead="Getting ready in a third-floor attic room with one east window, portraits under the oaks, and a carriage-barn reception.",
       story=[
        "Grace got ready in the attic bedroom on the third floor of the Ostley House. It has one window facing east, and by 1:30 the light comes straight across the floorboards, so we hung the dress there and made most of the getting-ready photos within six feet of it.",
        "Her sister Leah did up the buttons, all 42 of them, which took eleven minutes. Grace wrote Daniel a letter at the desk by the stairs while we waited for her mother to arrive.",
        "They decided against a first look, so the wedding party photos happened in two halves: Daniel and his groomsmen on the north lawn at 2:45, Grace and her bridesmaids by the old garden gate at 3:15, and everyone together in the ten minutes after the ceremony. Anna covered Daniel's side all afternoon.",
        "Ceremony at 4:30 on the south lawn, reception in the carriage barn. The barn has low light and dark beams, so I set one flash on a stand in the corner by the dance floor and left it there all night.",
       ]),
  dict(slug="wedding-talia-marcus.html", couple="Talia &amp; Marcus", venue="Halvey Orchard Farm",
       town="near Rensford, Indiana", date="Saturday, June 13, 2026", short="June 13, 2026",
       hours="8 hours, 1:00 to 9:00 pm", team="Joel Ardway and Anna Ruiz", guests="140",
       delivered="612", turnaround="July 17, 2026 (34 days)", package="Full day, plus a second photographer for 4 hours",
       cover=["tm-03", "tm-07"], card="tm-05",
       photos=["tm-01","tm-02","tm-03","tm-13","tm-12","tm-04","tm-05","tm-06","tm-07","tm-08","tm-09","tm-10","tm-11","tm-14"],
       lead="A grass-aisle ceremony under a wooden arch at the bottom of the orchard, 140 guests, and petals from the bride's grandmother's garden.",
       story=[
        "Talia and Marcus got married under the wooden arch at the bottom of the orchard, with their guests on folding chairs set right on the grass. The arch faces west, which is pleasant for guests but means the couple is backlit at 4:30 in June.",
        "I stood on the left side of the aisle for the processional and moved behind the last row for the vows, so I was never between the guests and the arch. Anna stayed up front on the right to get Marcus's face as Talia walked in.",
        "Talia's grandmother brought the petals from her own garden. The flower girls ran out halfway down the aisle, so the cousins threw the rest during the recessional; that is the black and white frame below.",
        "They signed the license at a table beside the arch right after the ceremony, which saved a walk up to the house. Family formals took 18 minutes for 11 groups, because Talia's aunt had the list printed and called out names.",
       ]),
  dict(slug="wedding-nina-theo.html", couple="Nina &amp; Theo", venue="Corran Lake Pavilion",
       town="Corran Lake, Michigan", date="Saturday, October 10, 2026", short="October 10, 2026",
       hours="6 hours, 2:00 to 8:00 pm", team="Joel Ardway", guests="70",
       delivered="410", turnaround="November 13, 2026 (34 days)", package="Ceremony and portraits, plus 2 extra hours",
       cover=["nt-05", "nt-09"], card="nt-09",
       photos=["nt-01","nt-02","nt-03","nt-04","nt-05","nt-06","nt-07","nt-08","nt-09","nt-10","nt-11"],
       lead="A 70-guest ceremony under a glass canopy, a gray October sky, and 25 minutes of portraits on the lawn above the lake.",
       story=[
        "The forecast that week said 70 percent chance of rain, and it stayed gray from morning on. The pavilion has a glass roof over the ceremony area, so nothing had to move indoors.",
        "Overcast is easy light for portraits. Nobody squints, and a white dress keeps its detail instead of glowing. We walked down to the lawn by the water for 25 minutes between the ceremony and dinner while the guests had cider in the pavilion.",
        "The rain started at 6:40, after we were back inside. Dinner was at one long table, and the centerpieces were green apples from Theo's parents' orchard, which they handed out to guests on the way out.",
        "Corran Lake is 74 miles from Cass Hollow, so the travel fee was 28 miles round trip past my free radius: $20.",
       ]),
]

def wedding_page(i, w):
    gal = []
    for k, n in enumerate(w["photos"]):
        lg = ' class="lg"' if k < 2 else ""
        sizes = "(max-width: 700px) 100vw, 50vw" if k < 2 else "(max-width: 700px) 50vw, 33vw"
        gal.append(f'<a{lg} href="img/{n}-1600.webp" data-link-skip>{img(n, sizes, eager=k < 2)}</a>')
    prev_w = WEDDINGS[i - 1]; next_w = WEDDINGS[(i + 1) % len(WEDDINGS)]
    story = "".join(f"<p>{p}</p>" for p in w["story"])
    body = f'''<section class="page-head">
<div class="container">
<p class="label"><a href="portfolio.html">Weddings</a> / {w["couple"]}</p>
<div class="grid">
<div class="c-7">
<h1 data-link-target="{w["couple"]} at {w["venue"]}, {w["couple"]}, See {w["couple"]}&#39;s gallery, Previous wedding: {w["couple"]}, Next wedding: {w["couple"]}">{w["couple"]} at {w["venue"]}</h1>
<p class="lede">{w["lead"]}</p>
{story}
</div>
<div class="c-5">
{facts([("Venue", f'{w["venue"]}, {w["town"]}'), ("Date", w["date"]), ("Coverage", w["hours"]),
        ("Photographers", w["team"]), ("Guests", w["guests"]), ("Package", w["package"]),
        ("Photos delivered", w["delivered"]), ("Gallery delivered", w["turnaround"])])}
</div>
</div>
</div>
</section>
<section class="section" id="photos">
<div class="container">
<div class="sec-head"><h2>Photos from the day</h2><p class="muted small">{len(w["photos"])} of {w["delivered"]}, in the order they were taken. Select a photo to open it larger.</p></div>
<div class="gallery">
{chr(10).join(gal)}
</div>
<div class="links-row">
<a href="{prev_w["slug"]}">Previous wedding: {prev_w["couple"]}</a>
<a href="{next_w["slug"]}">Next wedding: {next_w["couple"]}</a>
<a class="button" href="contact.html">Check your date</a>
</div>
</div>
</section>'''
    page(w["slug"], f'{html.unescape(w["couple"])} at {w["venue"]}',
         f'{html.unescape(w["couple"])} at {w["venue"]}, {w["town"]}, {w["short"]}. Wedding photos by Joel Ardway.',
         "portfolio.html", body)

# ---------------------------------------------------------------- packages data
PKG_HEAD = ["Package", "Coverage", "Photographers", "Photos (approx.)", "~Price"]
PKG_ROWS = [
  ["Elopement", "2 hours, one location, up to 20 guests", "Joel", "150 to 200", "$1,150"],
  ["Ceremony and portraits", "4 hours", "Joel", "300 to 400", "$2,250"],
  ["Full day", "8 hours", "Joel", "550 to 700", "$3,600"],
  ["Full day with second photographer", "9 hours, second photographer for 6", "Joel and Anna Ruiz", "700 to 900", "$4,450"],
]

def home():
    cards = []
    for w in WEDDINGS:
        cards.append(f'''<article class="wedding">
<a class="photo" href="{w["slug"]}" tabindex="-1" aria-hidden="true" data-link-skip>{img(w["card"], "(max-width: 600px) 100vw, (max-width: 900px) 50vw, 33vw", alt="")}</a>
<h3><a href="{w["slug"]}">{w["couple"]}</a></h3>
<p>{w["venue"]}, {w["town"]}</p>
<p>{w["short"]} &middot; {w["hours"].split(",")[0]}, {w["delivered"]} photos</p>
</article>''')
    timeline = table(["Time", "What happens", "What I'm photographing"], [
        ["1:00 pm", "I arrive where you're getting ready", "Dress, rings, shoes, invitation, the room"],
        ["2:00 pm", "Final dressing", "Buttons, veil, parents seeing you dressed, letters"],
        ["2:45 pm", "First look, if you want one", "Couple portraits, 30 minutes"],
        ["3:15 pm", "Wedding party", "Group photos, then smaller groups, 30 minutes"],
        ["4:00 pm", "Guests arrive", "Ceremony site and decor before anyone sits down"],
        ["4:30 pm", "Ceremony", "Processional, vows, rings, kiss, recessional"],
        ["5:00 pm", "Family photos", "Your list, about 12 groupings in 20 minutes"],
        ["5:30 pm", "Cocktail hour", "Candids, reception room before guests come in"],
        ["6:15 pm", "Entrances, toasts, dinner", "Toasts and reactions. I eat when you eat."],
        ["7:05 pm", "Ten minutes outside", "Sunset portraits, then back to your guests"],
        ["7:30 pm", "First dance, parent dances, cake", "All of it, plus the guests watching"],
        ["9:00 pm", "Coverage ends", "After an hour of open dancing"],
    ], cls="timeline", caption="A full-day timeline for a 4:30 ceremony in late September, when sunset is around 7:20. I send a version built around your day two weeks before the wedding.")
    body = f'''<section class="page-head page-head--strip">
<div class="container">
<div class="strip">
{img("gd-11", "(max-width: 700px) 50vw, 33vw", eager=True, high=True)}
{img("tm-07", "(max-width: 700px) 50vw, 33vw", eager=True)}
{img("nt-05", "(max-width: 700px) 50vw, 33vw")}
</div>
</div>
</section>
<section class="section" id="intro">
<div class="container grid">
<div class="c-7">
<h1 data-link-target="Wedding photographer in Cass Hollow, Indiana, Home">Wedding photographer in Cass Hollow, Indiana</h1>
<p class="lede">I'm Joel Ardway. I photograph about 25 weddings a year, mostly within an hour of home: orchards and barns around Rensford, churches here in town, and the lake venues up in southwest Michigan.</p>
<p>On the day, my job is to keep the timeline on track, get the family photos done in about twenty minutes, and then stay out of your way so you can enjoy your own wedding. You get a sneak peek of 30 photos within three days and the full gallery in five to six weeks.</p>
<div class="links-row"><a class="button" href="contact.html">Check your date</a><a href="packages.html">See packages and prices</a></div>
</div>
<div class="c-5">
<h2>At a glance</h2>
{facts([("Weddings from", "$2,250 for 4 hours"), ("Most couples book", "Full day, 8 hours, $3,600"),
        ("Gallery delivery", "5 to 6 weeks"), ("Travel", "Free within 60 miles of Cass Hollow"),
        ("To hold a date", "Signed contract and a 30% retainer"), ("Now booking", "2027 weddings and portrait sessions")])}
</div>
</div>
</section>
<section class="section" id="recent">
<div class="container">
<div class="sec-head"><h2>Recent weddings</h2><a href="portfolio.html">All weddings</a></div>
<div class="weddings">
{chr(10).join(cards)}
</div>
</div>
</section>
<section class="section" id="day">
<div class="container grid">
<div class="c-8">
<h2>What a full wedding day looks like</h2>
{timeline}
</div>
<div class="c-4">
<figure>{img("gd-13", "(max-width: 900px) 100vw, 33vw")}<figcaption>Ten minutes outside at sunset is usually enough. The Ostley House, September 2026.</figcaption></figure>
</div>
</div>
</section>
<section class="section section--tint" id="packages">
<div class="container">
<div class="sec-head"><h2>Packages</h2><a href="packages.html">Full price list and add-ons</a></div>
{table(PKG_HEAD, PKG_ROWS, "stack", "Prices for 2027. Every package includes an online gallery with full-resolution downloads and a print release.")}
</div>
</section>
<section class="section" id="where">
<div class="container grid">
<div class="c-7 prose">
<h2>Where I work</h2>
<p>Most of my weddings are within an hour of Cass Hollow. Venues I've photographed at more than once:</p>
<ul class="plain cols">
<li>The Ostley House, Cass Hollow</li>
<li>St. Brigid Catholic Church, Cass Hollow</li>
<li>Halvey Orchard Farm, Rensford</li>
<li>Millbrook Grange Hall, Millbrook</li>
<li>The Foundry on Third, Wexford</li>
<li>Corran Lake Pavilion, Corran Lake, MI</li>
<li>Cass Hollow Country Club</li>
<li>First Methodist Church, Rensford</li>
</ul>
<p>Anywhere within 60 miles has no travel fee. Past that it's $0.70 a mile for the extra distance. The <a href="packages.html#travel">travel fees</a> section has the details and an example.</p>
</div>
<div class="c-5">
<figure>{img("reception-night", "(max-width: 900px) 100vw, 40vw")}<figcaption>Reception under string lights at Halvey Orchard Farm.</figcaption></figure>
</div>
</div>
</section>
<section class="section" id="ask">
<div class="container">
<div class="note">
<h2>Not sure yet?</h2>
<p>Send me your date and venue, even if nothing else is decided. I reply within one business day, usually the same evening, and I'll tell you straight away if I'm already booked.</p>
<p><a class="button" href="contact.html">Check your date</a></p>
</div>
</div>
</section>'''
    page("index.html", "Joel Ardway Photography | Wedding photographer in Cass Hollow, Indiana",
         "Wedding and portrait photographer in Cass Hollow, Indiana. Full-day coverage from $3,600, galleries in 5 to 6 weeks, free travel within 60 miles.",
         "index.html", body)

def portfolio():
    rows = []
    for w in WEDDINGS:
        a, b = w["cover"]
        rows.append(f'''<article class="wrow">
<div class="wrow__photos">
<a href="{w["slug"]}" tabindex="-1" aria-hidden="true" data-link-skip>{img(a, "(max-width: 900px) 50vw, 29vw", alt="")}</a>
<a href="{w["slug"]}" tabindex="-1" aria-hidden="true" data-link-skip>{img(b, "(max-width: 900px) 50vw, 29vw", alt="")}</a>
</div>
<div class="wrow__text">
<h2><a href="{w["slug"]}">{w["couple"]}</a></h2>
<p>{w["lead"]}</p>
{facts([("Venue", f'{w["venue"]}, {w["town"]}'), ("Date", w["short"]), ("Coverage", w["hours"]), ("Guests", w["guests"]), ("Photos delivered", w["delivered"])])}
<p class="links-row"><a href="{w["slug"]}">See {w["couple"]}'s gallery</a></p>
</div>
</article>''')
    other = []
    for n, cap in [("first-dance", "First dance at the Cass Hollow Country Club, May 2026."),
                   ("dance-floor", "Open dancing at Millbrook Grange Hall, August 2026."),
                   ("details", "Bouquet and rings before the ceremony, St. Brigid Catholic Church, April 2026.")]:
        other.append(f'<figure class="c-4">{img(n, "(max-width: 900px) 100vw, 33vw")}<figcaption>{cap}</figcaption></figure>')
    body = f'''<section class="page-head">
<div class="container">
<h1 data-link-target="Weddings, All weddings">Weddings</h1>
<p class="lede">Three full weddings from the 2026 season, each shown in the order it happened, from getting ready to the end of the night. Every gallery here is a short selection; couples get the full set, usually 400 to 750 photos.</p>
</div>
</section>
<section class="section">
<div class="container">
{chr(10).join(rows)}
</div>
</section>
<section class="section" id="more">
<div class="container">
<div class="sec-head"><h2>From other weddings</h2><p class="muted small">Single frames from weddings that aren't posted in full.</p></div>
<div class="grid">
{chr(10).join(other)}
</div>
<div class="links-row"><a class="button" href="contact.html">Check your date</a><a href="packages.html">See packages and prices</a></div>
</div>
</section>'''
    page("portfolio.html", "Weddings", "Full wedding galleries by Joel Ardway: The Ostley House, Halvey Orchard Farm and Corran Lake Pavilion, 2026 season.", "portfolio.html", body)

def packages():
    pkg = table(["Package", "Coverage", "Photographers", "Engagement session", "Photos (approx.)", "~Price"], [
        ["Elopement", "2 hours, one location, up to 20 guests", "Joel", "Not included", "150 to 200", "$1,150"],
        ["Ceremony and portraits", "4 hours", "Joel", "Add for $450", "300 to 400", "$2,250"],
        ["Full day", "8 hours", "Joel", "Add for $450", "550 to 700", "$3,600"],
        ["Full day with second photographer", "9 hours, second photographer for 6", "Joel and Anna Ruiz", "Included", "700 to 900", "$4,450"],
    ], "stack", "Photo counts depend on the length of the day and the number of guests. I don't cap the number of photos you get.")
    addons = table(["Add-on", "Details", "~Price"], [
        ["Extra hour, booked ahead", "Added to the contract any time before the wedding", "$350"],
        ["Extra hour on the day", "Decided at the reception, billed afterward", "$400"],
        ["Second photographer", "4 hours, added to any package", "$650"],
        ["Engagement session", "1 hour, one location within 30 miles", "$450"],
        ["Rehearsal dinner", "Up to 2 hours, the night before", "$550"],
        ["Wedding album", "10x10 inch lay-flat, 30 pages, linen or leather cover", "$950"],
        ["Extra album pages", "Per two-page spread", "$45"],
        ["Parent albums", "8x8 inch copy of your album", "$360 each"],
        ["Rush delivery", "Full gallery within 3 weeks", "$500"],
    ], "stack")
    delivery = table(["What", "When"], [
        ["Sneak peek, 30 photos", "Within 72 hours of the wedding"],
        ["Full gallery", "5 to 6 weeks. Up to 7 weeks for weddings in September and October."],
        ["Album design, first draft", "3 weeks after you send me your favorites"],
        ["Printed album", "3 to 4 weeks after you approve the design"],
        ["Gallery hosting", "2 years from delivery. I keep an archive copy for 5 years after that."],
    ], "stack")
    portraits = table(["Session", "Length", "What you get", "~Price"], [
        ["Family", "1 hour, one location", "At least 40 edited photos", "$375"],
        ["Couples or engagement", "1 hour, one location", "At least 50 edited photos", "$450"],
        ["Senior portraits", "90 minutes, two locations", "At least 60 edited photos", "$395"],
        ["Headshots", "30 minutes, studio or your office", "5 retouched photos", "$225"],
    ], "stack", "Sessions are on weekday evenings and Sunday mornings. Local parks and my studio have no location fee.")
    body = f'''<section class="page-head">
<div class="container">
<h1 data-link-target="Packages &amp; pricing, Full price list and add-ons, See packages and prices">Packages &amp; pricing</h1>
<p class="lede">Prices for 2027 weddings. These are the whole prices: the online gallery, the downloads and the print release are part of every package, not extras.</p>
</div>
</section>
<section class="section" id="wedding-packages">
<div class="container">
<h2>Wedding packages</h2>
{pkg}
</div>
</section>
<section class="section" id="included">
<div class="container grid">
<div class="c-7 prose">
<h2>Included with every wedding</h2>
<ul class="plain">
<li>Online gallery with full-resolution and web-size downloads, hosted for 2 years</li>
<li>Print release, so you can print anywhere you like</li>
<li>A sneak peek of 30 photos within 72 hours</li>
<li>Color edits of every photo, and black and white versions of the ones that suit it</li>
<li>A planning questionnaire and a 30-minute timeline call two weeks before</li>
<li>Two camera bodies, each recording to two memory cards at once</li>
<li>A certificate of my $2 million liability insurance for your venue, if they ask</li>
</ul>
</div>
<div class="c-5">
<figure>{img("tm-06", "(max-width: 900px) 100vw, 40vw")}<figcaption>Signing the license at Halvey Orchard Farm, June 2026.</figcaption></figure>
</div>
</div>
</section>
<section class="section" id="add-ons">
<div class="container">
<h2>Add-ons</h2>
{addons}
</div>
</section>
<section class="section" id="travel">
<div class="container grid">
<div class="c-7 prose">
<h2>Travel fees</h2>
<p>Travel is free within 60 miles of Cass Hollow. That covers everything from Rensford and Wexford to the south end of Corran Lake.</p>
<p>Past 60 miles, I charge $0.70 a mile for the extra distance, both ways. For a venue 90 miles away, that's 30 extra miles each way: 60 miles at $0.70, or $42.</p>
<p>For venues more than 150 miles away, or more than 100 miles away when coverage ends after 10 pm, I add one night of lodging at cost, up to $175. Weddings that need a flight are quoted separately.</p>
</div>
<div class="c-5">
{facts([("Up to 60 miles", "No charge"), ("Over 60 miles", "$0.70 per extra mile, each way"), ("Over 150 miles", "Plus one night of lodging, up to $175"), ("Flights", "Quoted separately")])}
</div>
</div>
</section>
<section class="section" id="delivery">
<div class="container">
<h2>Gallery delivery</h2>
{delivery}
</div>
</section>
<section class="section" id="portraits">
<div class="container">
<h2>Portrait sessions</h2>
{portraits}
<div class="links-row"><a class="button" href="contact.html">Check your date</a><a href="booking.html">How booking works</a></div>
</div>
</section>'''
    page("packages.html", "Packages & pricing", "2027 wedding packages from $1,150 to $4,450, add-ons, travel fees, gallery delivery times and portrait session prices.", "packages.html", body)

FAQ = [
 ("Do you give us the RAW files?", ["No. You get every photo worth keeping, edited, at full resolution. The unedited files are the equivalent of a negative before it's printed, and I don't hand those out."]),
 ("How many photos will we get?", ["Roughly 70 to 80 for each hour of coverage. An 8-hour wedding with about 120 guests usually comes out between 550 and 700. I don't set a cap, and I don't pad the gallery with near-duplicates."]),
 ("Can we print the photos wherever we want?", ["Yes. Every gallery comes with a print release, so any lab or store will print them. If you want lab-quality prints without the hassle, you can also order them from the gallery."]),
 ("Do we need a second photographer?", ["Usually only if you have more than 150 guests, or if the two of you are getting ready more than ten minutes apart. For smaller weddings at one venue, one photographer covers it well."]),
 ("Do you need a meal?", ["Yes, please. A vendor meal served at the same time as your guests means I'm finished eating and back in place before toasts start."]),
 ("What if it rains?", ["We use the plan B your venue already has, and I bring two clear umbrellas. Overcast and light rain are actually good for portraits. The Corran Lake wedding in the portfolio was shot on a gray day with rain in the forecast."]),
 ("Do you photograph same-sex weddings?", ["Yes, of course. Every package, price and policy on this site is the same for every couple."]),
 ("Our officiant has rules about photos during the ceremony.", ["That's common, especially in churches. I call the officiant or the church office before the wedding and follow their rules. If I can't move during the service, I'll work from the back with a long lens."]),
 ("Will you post our photos online?", ["Only if you say yes. The contract has a checkbox for it, and you can change your mind later."]),
 ("How do you keep the photos safe?", ["Both cameras record to two cards at once. The same night, I copy everything to two separate drives, and a third copy goes to cloud storage within 48 hours."]),
 ("Do you shoot film or video?", ["No film, and no video. I'm glad to recommend videographers I've worked with."]),
]

def booking():
    faq = "".join(f'<details><summary>{q}</summary><div>{"".join(f"<p>{p}</p>" for p in a)}</div></details>' for q, a in FAQ)
    pay = table(["Item", "Terms"], [
        ["Retainer", "30% of the package total, due when you sign. It holds your date and is not refundable."],
        ["Balance", "Due 30 days before the wedding. You can split it into monthly payments at no extra cost."],
        ["How to pay", "Card or bank transfer through an online invoice. No surcharge for cards."],
        ["Changing your date", "Your retainer moves to a new date once, within 18 months, if I'm free that day."],
        ["Cancelling", "More than 90 days out, you owe the retainer only. 30 to 90 days out, 50% of the total. Under 30 days, the full amount."],
        ["If I can't be there", "If I'm sick or have an emergency, one of three photographers named in your contract covers the day, and I still edit your gallery. If none of them is free, I refund everything you've paid."],
    ], "stack")
    body = f'''<section class="page-head">
<div class="container">
<h1 data-link-target="Booking &amp; FAQ, How booking works">Booking &amp; FAQ</h1>
<p class="lede">How to hold your date, what you pay and when, and answers to the questions I get most weeks.</p>
</div>
</section>
<section class="section" id="steps">
<div class="container grid">
<div class="c-7">
<h2>How booking works</h2>
<ol class="steps">
<li><div><h3>Send me your date and venue</h3><p>Use the <a href="contact.html">inquiry form</a> or call. I reply within one business day to say whether I'm free, with the price list attached.</p></div></li>
<li><div><h3>Have a short call</h3><p>Twenty minutes by phone or video. I'll ask about the day, you ask me anything, and I'll tell you which package fits.</p></div></li>
<li><div><h3>Sign and pay the retainer</h3><p>The contract is signed online. Your date is held once the contract and the 30% retainer are both in. Until then I can't turn other couples away for that date.</p></div></li>
<li><div><h3>Pay the balance</h3><p>Due 30 days before the wedding, in one payment or in monthly payments.</p></div></li>
<li><div><h3>Plan the day</h3><p>Six weeks out you get a short questionnaire with your family photo list. Two weeks out we have a 30-minute call and I send a timeline built around your day.</p></div></li>
<li><div><h3>Get your photos</h3><p>Sneak peek within 72 hours. Full gallery in 5 to 6 weeks.</p></div></li>
</ol>
</div>
<div class="c-5">
<figure>{img("gd-06", "(max-width: 900px) 100vw, 40vw")}<figcaption>Grace writing to Daniel before the ceremony, The Ostley House.</figcaption></figure>
</div>
</div>
</section>
<section class="section" id="payments">
<div class="container">
<h2>Retainer and payments</h2>
{pay}
</div>
</section>
<section class="section" id="faq">
<div class="container">
<h2>Frequently asked questions</h2>
<div class="faq">{faq}</div>
<div class="links-row"><a class="button" href="contact.html">Check your date</a><a href="packages.html">See packages and prices</a></div>
</div>
</section>'''
    page("booking.html", "Booking & FAQ", "How to book Joel Ardway for your wedding: retainer, payment schedule, date changes, cancellations, and answers to common questions.", "booking.html", body)

def about():
    gear = table(["Item", "What I bring"], [
        ["Cameras", "Two Canon EOS R6 Mark II bodies, each recording to two cards at once"],
        ["Lenses", "35mm f/1.4, 85mm f/1.2, 24 to 70mm f/2.8, 100mm macro for rings and details"],
        ["Flash", "Two speedlights on camera, one more on a stand for dark reception rooms"],
        ["Backup", "A third camera body in the car, and batteries for 14 hours"],
        ["Storage", "Two drives the same night, plus a cloud copy within 48 hours"],
    ], "stack")
    by = {}
    for name, (pid, author, alt) in PHOTOS.items():
        by.setdefault(author, []).append((pid, alt))
    credits = []
    for author, items in sorted(by.items(), key=lambda kv: -len(kv[1])):
        links = ", ".join(f'<a href="https://www.pexels.com/photo/{pid}/" title="{esc(alt)}">{pid}</a>' for pid, alt in items)
        credits.append([esc(author), str(len(items)), links])
    credit_tbl = table(["Photographer", "Photos", "Pexels photo pages"], credits, "stack credits")
    body = f'''<section class="page-head">
<div class="container grid">
<div class="c-7">
<h1 data-link-target="About, About Joel">About Joel</h1>
<p class="lede">I've photographed weddings since 2015. Before that I spent six years as the staff photographer at the Wexford Courier, a twice-weekly paper, covering county fairs, high school football and a lot of city council meetings.</p>
<p>Newspaper work taught me three things I still use every Saturday: get the shot the first time, stay out of the way, and spell everyone's name right. It's also why my photos look the way they do. I don't pose people for long; I set up the light, put you somewhere good, and let things happen.</p>
<p>I live in Cass Hollow with my wife, Megan, and our two kids. From May through October I'm at a wedding most Saturdays. In the winter I do family sessions, edit, and design albums.</p>
{facts([("Weddings", "More than 190 since 2015"), ("Based in", "Cass Hollow, Indiana"), ("Second photographer", "Anna Ruiz, with me since 2021"), ("Insurance", "$2 million general liability"), ("Office hours", "Tuesday to Friday, 10 am to 4 pm")])}
</div>
<div class="c-5">
<figure id="about-photo">{img("about", "(max-width: 900px) 100vw, 40vw", eager=True, high=True)}<figcaption>Joel at the studio on Mill Street.</figcaption></figure>
</div>
</div>
</section>
<section class="section" id="on-the-day">
<div class="container grid">
<div class="c-7 prose">
<h2>How I work on the day</h2>
<ul class="plain">
<li>I arrive 15 minutes before my start time and find the venue coordinator first.</li>
<li>I carry your timeline and your family photo list on a printed card, and I call out the names for the family photos so you don't have to.</li>
<li>During the ceremony I stay at the sides and the back. No flash, and I don't stand in the aisle.</li>
<li>I'll tell you when something is running late and what we can trim, before it becomes a problem.</li>
<li>Couple portraits are short: 20 to 30 minutes before the ceremony and 10 minutes at sunset.</li>
</ul>
</div>
<div class="c-5">
<figure>{img("tm-02", "(max-width: 900px) 100vw, 40vw")}<figcaption>Marcus waiting at the arch, Halvey Orchard Farm.</figcaption></figure>
</div>
</div>
</section>
<section class="section" id="gear">
<div class="container">
<h2>Gear</h2>
{gear}
</div>
</section>
<section class="section" id="credits">
<div class="container">
<h2>Photo credits</h2>
<p class="prose">This is a demo website built by Martial Web Studios. Joel Ardway is a fictional photographer, so the photos on this site were taken by real photographers who share their work on Pexels, used under the <a href="https://www.pexels.com/license/">Pexels License</a>. They were resized and converted to WebP. The people in them are not clients of this business and do not endorse it.</p>
{credit_tbl}
</div>
</section>'''
    page("about.html", "About Joel", "About Joel Ardway, a wedding and portrait photographer in Cass Hollow, Indiana, photographing weddings since 2015.", "about.html", body)

def contact():
    body = f'''<section class="page-head">
<div class="container">
<h1 data-link-target="Check a date, Check your date, inquiry form, Contact">Check a date</h1>
<p class="lede">Send me your date and venue and I'll tell you whether I'm free. I reply within one business day, usually the same evening.</p>
</div>
</section>
<section class="section" id="inquiry">
<div class="container grid">
<div class="c-8">
<h2>Wedding inquiry</h2>
<form class="form" id="inquiry-form" novalidate>
<div><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div><label for="f-partner">Your partner's name</label><input id="f-partner" name="partner"></div>
<div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div><label for="f-phone">Phone <span class="hint">Optional</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
<div><label for="f-date">Wedding date</label><input id="f-date" name="date" type="date"></div>
<div><label for="f-guests">Guest count <span class="hint">A guess is fine</span></label><input id="f-guests" name="guests" type="number" min="1" max="1000" inputmode="numeric"></div>
<div class="full"><label class="check"><input type="checkbox" name="no_date" id="f-nodate"> We haven't picked a date yet</label></div>
<div class="full"><label for="f-venue">Ceremony venue and town</label><input id="f-venue" name="venue" placeholder="St. Brigid Church, Cass Hollow"></div>
<div class="full"><label for="f-reception">Reception venue <span class="hint">If it's somewhere else</span></label><input id="f-reception" name="reception"></div>
<div><label for="f-package">Package you're looking at</label><select id="f-package" name="package"><option value="">Not sure yet</option><option>Elopement, $1,150</option><option>Ceremony and portraits, $2,250</option><option>Full day, $3,600</option><option>Full day with second photographer, $4,450</option><option>Portrait session</option></select></div>
<div><label for="f-heard">How did you find me?</label><select id="f-heard" name="heard"><option value="">Choose one</option><option>A friend or family member</option><option>Our venue</option><option>Another vendor</option><option>Search</option><option>Instagram</option><option>Other</option></select></div>
<div class="full"><label for="f-msg">Anything else I should know?</label><textarea id="f-msg" name="message"></textarea></div>
<div class="full"><button class="button" type="submit">Send inquiry</button>
<p class="form-status" id="form-status" role="status" aria-live="polite"></p></div>
</form>
</div>
<div class="c-4">
<h2>Other ways to reach me</h2>
{facts_stack([("Phone", f'<a href="tel:{TEL}">{PHONE}</a>'), ("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>'), ("Studio", f"{ADDR}<br>By appointment"), ("Office hours", "Tuesday to Friday, 10 am to 4 pm")])}
<p class="small muted">Most Saturdays from May to October I'm at a wedding, so weekend messages get an answer on Monday or Tuesday.</p>
</div>
</div>
</section>'''
    page("contact.html", "Check a date", "Check whether Joel Ardway is free for your wedding date. Inquiry form, phone, email and studio hours.", "contact.html", body)

def notfound():
    body = '''<section class="page-head">
<div class="container prose">
<h1>Page not found</h1>
<p class="lede">That page isn't here. It may have moved when the site was updated.</p>
<p><a href="index.html">Home</a> &middot; <a href="portfolio.html">Weddings</a> &middot; <a href="packages.html">Packages &amp; pricing</a> &middot; <a href="contact.html">Check a date</a></p>
</div>
</section>'''
    page("404.html", "Page not found", "Page not found.", "", body)

if __name__ == "__main__":
    home(); portfolio(); packages(); booking(); about(); contact(); notfound()
    for i, w in enumerate(WEDDINGS):
        wedding_page(i, w)
    pages = ["", "portfolio.html", "packages.html", "booking.html", "about.html", "contact.html"] + [w["slug"] for w in WEDDINGS]
    with open(os.path.join(SITE, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for p in pages:
            f.write(f"<url><loc>{BASE_URL}{p}</loc></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(SITE, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}sitemap.xml\n")
    print("built")
