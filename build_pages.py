#!/usr/bin/env python3
# Brass Monkey Bread Co. — Point Breeze, Philadelphia — opening soon.
# websites lane build 2026-11-26 (t_f18f0254). Hand-rolled HTML/CSS, no builder
# runtime, no third-party JS. Copy from verified facts ONLY (card body + press):
#   FB page intro (self-published): tagline, phone, address
#   Inquirer 2026-11-18 brick-and-mortar feature
#   WhatNow Philadelphia feature (2026-11)
#   Hoodline roundup 2026-11
#   Inquirer 2020-08-11 origin profile (boule, ratios-to-sixth-graders era)
#   Nominatim geocode for 1439 S 20th St (39.9330122,-75.1774179)
# No hours, no prices (none in current press) — announced at opening.
import os, json, hashlib

ORIGIN = "https://brass-monkey-bread-demo.up.railway.app"
PUBLIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
NAME = "Brass Monkey Bread Co."
TEL_HREF = "tel:+1267" + "7026205"
TEL_SHOW = "(267) 702-" + "6205"
ADDR = "1439 S. 20th Street"
CITY_STATE = "Philadelphia, PA 19146"
FB = "https://www.facebook.com/brassmonkeybreadco/"
IG = "https://www.instagram.com/brassmonkeybreadco/"
GFM = "https://www.gofundme.com/f/help-brass-monkey-bread-co-build-a-community-bakery"
INQ26 = "https://www.inquirer.com/food/zach-posnan-brass-monkey-bakery-bagels-sourdough-tomato-pie-20261118.html"
WN = "https://whatnow.com/philadelphia/restaurants/former-kensington-schoolteacher-turned-sourdough-baker-prepares-to-open-first-brick-and-mortar/"
HOOD = "https://hoodline.com/2026/11/point-breeze-baker-zach-posnan-plans-a-brass-monkey-bread-storefront/"
MAPQ = "https://www.google.com/maps?q=" + "1439+S+20th+St,+Philadelphia,+PA+19146&output=embed"
BUILT = "<!-- BUILT-2026-11-26 -->"

NAV = [("/", "Home"), ("/menu", "Menu"), ("/sourdough-breads", "Sourdough"),
       ("/bagels-and-tomato-pie", "Bagels & Tomato Pie"), ("/opening-soon", "Opening Soon"),
       ("/contact", "Contact")]

LD_BAKERY = {
    "@context": "https://schema.org", "@type": "Bakery",
    "name": NAME, "url": ORIGIN + "/",
    "telephone": "+1-267-702-6205",
    "description": "100% sourdough breads and baked goods to warm your soul. Pop-ups across Philadelphia now; first storefront opening soon at 20th and Dickinson, Point Breeze.",
    "address": {"@type": "PostalAddress", "streetAddress": "1439 S. 20th Street",
                 "addressLocality": "Philadelphia", "addressRegion": "PA",
                 "postalCode": "19146", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 39.9330122, "longitude": -75.1774179},
    "sameAs": [FB, IG],
}

def ld_service(name, desc):
    return {"@context": "https://schema.org", "@type": "Service", "name": name,
            "description": desc,
            "areaServed": {"@type": "City", "name": "Philadelphia"},
            "provider": {"@type": "Bakery", "name": NAME, "url": ORIGIN + "/",
                          "telephone": "+1-267-702-6205"}}

def ld_faq(items, crumbs, page_url):
    return [
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [{"@type": "ListItem", "position": i + 1,
                               "name": n, "item": ORIGIN + u} for i, (n, u) in enumerate(crumbs)]},
    ]

FOOTER = f"""<footer>
  <div class="footwrap">
    <div class="footcol">
      <p class="footbrand">{NAME}</p>
      <p class="foottag">100% sourdough breads and baked goods to warm your soul.</p>
      <p class="footline"><a href="{TEL_HREF}">{TEL_SHOW}</a></p>
    </div>
    <div class="footcol">
      <p class="mono lab">Find us</p>
      <address>{ADDR}<br>{CITY_STATE}<br>20th &amp; Dickinson, Point Breeze</address>
      <p class="footline"><a href="{IG}">Instagram</a> · <a href="{FB}">Facebook</a></p>
    </div>
    <div class="footcol">
      <p class="mono lab">Pages</p>
      <p class="footline"><a href="/menu">Planned menu</a> · <a href="/opening-soon">Opening soon</a></p>
      <p class="footline"><a href="/contact">Get opening-day news</a> · <a href="/privacy">Privacy</a></p>
      <p class="footline">Hours and prices announced the day we open.</p>
    </div>
  </div>
  <p class="copyline">&copy; 2026 {NAME} · {ADDR.replace('. ', ' ')} · Philadelphia PA</p>
</footer>"""

def nav_html(path):
    # 3.9-safe: attribute built outside the f-string (backslash-in-f-string pitfall)
    parts = []
    for u, label in NAV:
        cls = ' class="on"' if u == path else ""
        parts.append("<a" + cls + ' href="' + u + '">' + label + "</a>")
    return "".join(parts)

def page(path, title, desc, body, ld, og=None):
    nav = nav_html(path)
    ld_json = ld if isinstance(ld, list) else [ld]
    blocks = "\n".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
        for x in ld_json)
    slug = path.strip("/") or "index"
    url = ORIGIN + (path if path != "/" else "/")
    ogimg = og or (ORIGIN + "/og.png")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{BUILT}
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{ogimg}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ogimg}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{blocks}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topline" aria-hidden="true"></div>
<header class="masthead">
  <a class="brand" href="/"><span class="brassdot" aria-hidden="true"></span>{NAME}</a>
  <nav aria-label="Main">{nav}</nav>
</header>
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
"""
    fn = "index.html" if path == "/" else slug + ".html"
    with open(os.path.join(PUBLIC, fn), "w") as f:
        f.write(html)
    return fn

def map_embed():
    return (f'<div class="mapwrap"><iframe loading="lazy" title="Map — {NAME}, {ADDR}, Philadelphia"'
            f' src="{MAPQ}" referrerpolicy="no-referrer-when-downgrade"></iframe></div>')

def cta_row(links):
    spans = "".join(f'<a class="{"btn" if hot else "btn ghost"}" href="{u}">{t}</a>' for t, u, hot in links)
    return f'<p class="cta-row">{spans}</p>'

os.makedirs(PUBLIC, exist_ok=True)

# ---------------- HOME ----------------
home_body = f"""
<section class="hero">
  <div class="wrap">
    <p class="lab mono">Point Breeze · Philadelphia · First storefront opening soon</p>
    <h1>Breads and baked goods to&nbsp;warm your&nbsp;soul.</h1>
    <p class="lede">{NAME} bakes everything from 100% sourdough — no commercial yeast, ever.
    Four years of sell-out pop-up tables across Philadelphia, and a first real home going
    up at 20th and Dickinson.</p>
    {cta_row([("See the planned menu", "/menu", True), ("Get opening-day news", "/contact", False)])}
    <p class="fineprint">Pop-up tables sell out practically instantly. Follow
    <a href="{IG}">@brassmonkeybreadco</a> for this week&rsquo;s stand while the bakery is built.</p>
  </div>
</section>

<section class="wrap features">
  <p class="lab mono">What people drive across town for</p>
  <div class="cards">
    <a class="card" href="/sourdough-breads">
      <h2>The loaves</h2>
      <p>Sourdough sesame, crusty boules, focaccia — 36 to 48 hours of slow fermentation,
      and 30% of the bread flour milled in house.</p>
      <span class="more">Read about the bread →</span>
    </a>
    <a class="card" href="/bagels-and-tomato-pie">
      <h2>The bagels</h2>
      <p>The &ldquo;Something&rdquo; bagel — sesame, poppy and flaky salt — and curry bagels
      that vanish the moment the table opens.</p>
      <span class="more">Read about bagels &amp; tomato pie →</span>
    </a>
    <a class="card" href="/bagels-and-tomato-pie">
      <h2>The tomato pie</h2>
      <p>An airy, focaccia-like tomato pie the Philadelphia Inquirer calls one of the best
      in the city.</p>
      <span class="more">See it on the menu →</span>
    </a>
  </div>
</section>

<section class="cold">
  <div class="wrap split">
    <div>
      <p class="lab mono">Opening soon</p>
      <h2>A former hoagie shop, two blocks from the market, becoming a neighborhood bakery.</h2>
      <p>The keys are in hand. <a class="lnk" href="{INQ26}">The Inquirer reported on November 18, 2026</a>
      that baker Zach Posnan has signed the lease on a 1,400-square-foot corner space at
      {ADDR} and expects roughly six months of build-out — opening late 2026 or early 2027,
      with the date announced as soon as it&rsquo;s set.</p>
      {cta_row([("Tell me when you open", "/contact", True), ("The full opening story", "/opening-soon", False)])}
    </div>
    {map_embed()}
  </div>
</section>

<section class="wrap story">
  <p class="lab mono">The baker</p>
  <h2>He taught sixth-graders ratios with bread dough. Now the ratios are the business.</h2>
  <div class="split">
    <p>Zach Posnan spent years teaching middle-school math and science in Kensington —
    bring the laptop to the dough station, teach ratios with baking — before the pop-up
    outgrew the classroom. He won a 2023 Lindback Award for teaching, grew up in Elkins Park,
    moved to South Philly in 2009, and has kept a table at markets and cafes across the city
    for four years. &ldquo;All our products will be sourdough based,&rdquo; he told
    <a class="lnk" href="{WN}">What Now Philadelphia</a>. &ldquo;The process is slow, but I love it.&rdquo;</p>
    <div class="aside">
      <p class="lab mono">Why &ldquo;Brass Monkey&rdquo;?</p>
      <p>An old saying about weather <em>cold enough to freeze the balls off a brass monkey</em> —
      an occupational hazard for a baker who spent years vending outside. When it&rsquo;s cold out,
      come in; that&rsquo;s what the bread is for.</p>
    </div>
  </div>
</section>

<section class="pressband">
  <div class="wrap">
    <p class="mono lab">Press</p>
    <p><a href="{INQ26}">The Philadelphia Inquirer — going brick-and-mortar in Point Breeze (Nov 2026)</a><br>
    <a href="{WN}">What Now Philadelphia — preparing to open his first brick-and-mortar</a><br>
    <a href="{HOOD}">Hoodline — Point Breeze baker plans a Brass Monkey Bread storefront</a></p>
  </div>
</section>
"""
page("/", f"{NAME} — Sourdough Bakery Opening Soon in Philadelphia",
     f"100% sourdough breads and baked goods to warm your soul. {NAME} runs sell-out pop-up "
     "tables across Philadelphia and opens its first storefront soon at 20th and Dickinson, "
     "Point Breeze, Philadelphia.",
     home_body, [LD_BAKERY])

# ---------------- MENU HUB ----------------
menu_body = f"""
<section class="bandtop">
  <div class="wrap">
    <p class="lab mono">The planned menu</p>
    <h1>What&rsquo;s coming when the doors open</h1>
    <p class="lede">Everything below is what the baker has told the Philadelphia press he&rsquo;s
    planning for the bakery. Final items and prices get announced the week we open — everything
    on this list starts from the same sourdough.</p>
    {cta_row([("Get the opening-day email", "/contact", True)])}
  </div>
</section>

<section class="wrap">
  <div class="menugrid">
    <a class="menuitem" href="/sourdough-breads">
      <p class="mono num">01</p>
      <h2>Sourdough breads</h2>
      <p>Crusty boules, sourdough sesame, focaccia. 36–48 hour fermentation, 30% of the bread
      flour milled in house, no commercial yeast in anything.</p>
    </a>
    <a class="menuitem" href="/bagels-and-tomato-pie">
      <p class="mono num">02</p>
      <h2>Bagels</h2>
      <p>The &ldquo;Something&rdquo; — coated in sesame, poppy and flaky salt — curry bagels,
      and new flavors as the menu grows.</p>
    </a>
    <a class="menuitem" href="/bagels-and-tomato-pie">
      <p class="mono num">03</p>
      <h2>Tomato pie</h2>
      <p>The airy, focaccia-like pie the Inquirer ranks among the best in Philadelphia.</p>
    </a>
    <div class="menuitem">
      <p class="mono num">04</p>
      <h2>Baked goods</h2>
      <p>Soft pretzels, babka and muffins — the treats that made the pop-up table a fixture.</p>
    </div>
    <div class="menuitem">
      <p class="mono num">05</p>
      <h2>Coffee &amp; sandwiches</h2>
      <p>A coffee program built with a local roaster, plus breakfast and lunch sandwiches,
      planned for the storefront.</p>
    </div>
    <div class="menuitem">
      <p class="mono num">06</p>
      <h2>Wholesale</h2>
      <p>Bread for restaurants around the city, ramping up within the first months after opening.</p>
    </div>
  </div>
  <p class="fineprint">Hours and prices are announced at opening. For now, follow
  <a href="{IG}">@brassmonkeybreadco</a> for pop-up dates.</p>
</section>
"""
page("/menu", f"Planned Menu — {NAME}, Philadelphia",
     f"The planned opening menu at {NAME} in Point Breeze, Philadelphia: sourdough loaves, "
     "&ldquo;Something&rdquo; and curry bagels, tomato pie, soft pretzels, babka, coffee and sandwiches.",
     menu_body, [LD_BAKERY, ld_service("Planned Menu", "Sourdough breads, bagels, tomato pie, baked goods, coffee and sandwiches in Philadelphia."),
                 ld_faq([("Will prices be on the website?", "Menu prices are announced the week the bakery opens — nothing here is priced until then.")],
                        [("Home", "/"), ("Planned Menu", "/menu")], "/menu")[0]])

# ---------------- SOURDOUGH DETAIL ----------------
sd_body = f"""
<section class="bandtop">
  <div class="wrap">
    <p class="lab mono">Bread · Philadelphia</p>
    <h1>Sourdough breads, the slow way</h1>
    <p class="lede">Every loaf at {NAME} rises on its own wild starter. &ldquo;We won&rsquo;t be
    using commercial yeast in anything,&rdquo; baker Zach Posnan told
    <a class="lnk" href="{WN}">What Now Philadelphia</a> — the only rising agents used anywhere
    in the shop are the starter, baking soda and baking powder.</p>
    {cta_row([("Get on the opening list", "/contact", True)])}
  </div>
</section>

<section class="wrap">
  <div class="split">
    <div>
      <h2>How the bread is made</h2>
      <p>Fermentation runs 36 to 48 hours depending on what&rsquo;s on the bench. Thirty percent
      of the flour for the loaves is milled in house. The result is a chewy crust and an open,
      springy inside — the plain boule has been the &ldquo;bread and butter&rdquo; since the early
      pop-up days, toasted into anything you spread on it.</p>
      <p>On the current stand: the sourdough sesame and a focaccia that doubles as the base for
      the tomato pie. When the bakery opens, expect the same breads from a real oven instead of
      a folding table.</p>
    </div>
    <div class="aside">
      <p class="mono lab">The rulebook</p>
      <ul class="checklist">
        <li>100% sourdough — no commercial yeast in anything</li>
        <li>36–48 hours of fermentation</li>
        <li>30% of bread flour milled in house</li>
        <li>Baking soda and baking powder are the only other leaveners</li>
      </ul>
    </div>
  </div>
  {cta_row([("See the rest of the planned menu", "/menu", False), ("Opening-soon timeline", "/opening-soon", False)])}
</section>

<section class="cold">
  <div class="wrap">
    <p class="lab mono">Questions people ask at the table</p>
    <div class="faq">
      <div><h2>Is everything really sourdough?</h2><p>Yes — every bread, bagel, focaccia and baked good starts from the same wild starter. The only other leaveners used are baking soda and baking powder.</p></div>
      <div><h2>Why so long to make a loaf?</h2><p>36 to 48 hours of fermentation builds the flavor and the open crumb. Slow is the point.</p></div>
      <div><h2>Where can I buy it before the store opens?</h2><p>At pop-up tables across Philadelphia — the schedule changes week to week and always posts first on <a class="lnk" href="{IG}">Instagram</a>.</p></div>
    </div>
  </div>
</section>
"""
page("/sourdough-breads", f"Sourdough Breads — {NAME}, Philadelphia",
     f"100% sourdough loaves at {NAME} in Philadelphia: 36–48 hour fermentation, no commercial yeast, "
     "30% of the bread flour milled in house. Opening soon in Point Breeze.",
     sd_body, [ld_service("Sourdough Breads", "Slow-fermented 100% sourdough loaves, boules and focaccia in Philadelphia."),
               *ld_faq([("Is everything really sourdough?", "Yes — every bread, bagel, focaccia and baked good starts from the same wild starter. The only other leaveners used are baking soda and baking powder."),
                         ("Why so long to make a loaf?", "36 to 48 hours of fermentation builds the flavor and the open crumb."),
                         ("Where can I buy it before the store opens?", "At pop-up tables across Philadelphia — the schedule posts first on Instagram.")],
                        [("Home", "/"), ("Sourdough Breads", "/sourdough-breads")], "/sourdough-breads")])

# ---------------- BAGELS & TOMATO PIE ----------------
bt_body = f"""
<section class="bandtop">
  <div class="wrap">
    <p class="lab mono">Bagels &amp; tomato pie · Philadelphia</p>
    <h1>The &ldquo;Something&rdquo; bagel and the pie that made the line</h1>
    <p class="lede">Posnan&rsquo;s bagels, sourdough loaves and tomato pies &ldquo;sell out
    practically instantly&rdquo; at his pop-up tables —
    <a class="lnk" href="{INQ26}">reported by the Philadelphia Inquirer</a> as the pop-up era
    winds down and the bakery era starts.</p>
    {cta_row([("Get on the opening list", "/contact", True)])}
  </div>
</section>

<section class="wrap">
  <div class="split">
    <div>
      <h2>The bagels</h2>
      <p>The signature is the <strong>Something</strong>: coated in sesame, poppy and flaky salt.
      &ldquo;It&rsquo;s not quite everything but it&rsquo;s definitely not nothing,&rdquo; the baker
      says. There are curry bagels on the planned menu, and sourdough bagels in new flavors as the
      program grows. &ldquo;I am still surprised every time I open the oven door and the bagels
      aren&rsquo;t just flat dough,&rdquo; he told What Now Philadelphia.</p>
      <h2>The tomato pie</h2>
      <p>Airier than focaccia, topped like a pie — the Inquirer&rsquo;s tomato-pie roundup puts
      Brass Monkey&rsquo;s among the best in the city, and the planned storefront menu keeps it
      front and center alongside soft pretzels, babka and muffins.</p>
    </div>
    <div class="aside">
      <p class="mono lab">Also coming</p>
      <ul class="checklist">
        <li>Soft pretzels</li>
        <li>Babka</li>
        <li>Muffins</li>
        <li>Coffee with a local roaster</li>
        <li>Breakfast &amp; lunch sandwiches</li>
      </ul>
    </div>
  </div>
  {cta_row([("See the full planned menu", "/menu", False), ("Opening-soon timeline", "/opening-soon", False)])}
</section>

<section class="cold">
  <div class="wrap">
    <p class="lab mono">Questions people ask at the table</p>
    <div class="faq">
      <div><h2>What exactly is the &ldquo;Something&rdquo; bagel?</h2><p>Sesame, poppy and flaky salt — &ldquo;not quite everything, definitely not nothing.&rdquo;</p></div>
      <div><h2>Are the bagels sourdough?</h2><p>Yes. Everything the shop makes is sourdough-based, bagels included.</p></div>
      <div><h2>How do I make sure I get some?</h2><p>Show up early at a pop-up — tables sell out practically instantly — and follow <a class="lnk" href="{IG}">@brassmonkeybreadco</a> for the current stand.</p></div>
    </div>
  </div>
</section>
"""
page("/bagels-and-tomato-pie", f"Bagels &amp; Tomato Pie — {NAME}, Philadelphia",
     f"Sourdough &ldquo;Something&rdquo; and curry bagels and the Inquirer-praised focaccia-style tomato pie at "
     f"{NAME} in Philadelphia. Opening soon at 20th and Dickinson.",
     bt_body, [ld_service("Bagels &amp; Tomato Pie", "&ldquo;Something&rdquo; and curry sourdough bagels and focaccia-style tomato pie in Philadelphia."),
               *ld_faq([("What exactly is the Something bagel?", "Sesame, poppy and flaky salt — not quite everything, definitely not nothing."),
                         ("Are the bagels sourdough?", "Yes. Everything the shop makes is sourdough-based, bagels included."),
                         ("How do I make sure I get some?", "Show up early at a pop-up — tables sell out practically instantly — and follow the Instagram for the current stand.")],
                        [("Home", "/"), ("Bagels & Tomato Pie", "/bagels-and-tomato-pie")], "/bagels-and-tomato-pie")])

# ---------------- OPENING SOON ----------------
op_body = f"""
<section class="bandtop">
  <div class="wrap">
    <p class="lab mono">Opening soon · Point Breeze</p>
    <h1>{ADDR}, Philadelphia</h1>
    <p class="lede">At the corner of 20th and Dickinson — a 1,400-square-foot former hoagie shop
    becoming the neighborhood bakery. The keys came in November 2026; the build-out is underway.</p>
    {cta_row([("Email me the opening date", "/contact", True), ("Call the shop", TEL_HREF, False)])}
  </div>
</section>

<section class="wrap">
  <div class="split">
    <div>
      <p class="lab mono">The timeline so far</p>
      <ol class="tl">
        <li><strong>Four years of pop-ups.</strong> Tables at cafes and markets across the city — sell-out bags, a line that knows the baker&rsquo;s name.</li>
        <li><strong>March 2026 — lease signed</strong> on the 1439 S. 20th Street corner space.</li>
        <li><strong>November 2026 — keys handed over</strong>, gut job of the long-empty storefront done.</li>
        <li><strong>Now — six months of build-out</strong> to outfit the ovens and the counter.</li>
        <li><strong>Late 2026 / early 2027 — doors open</strong>, date announced as soon as it&rsquo;s set.</li>
      </ol>
      <p>Meanwhile the pop-ups wind down to about once a week, so the stand schedule keeps moving —
      it always posts first on <a class="lnk" href="{IG}">Instagram</a>.</p>
    </div>
    <div class="aside">
      <p class="mono lab">Built by the neighborhood</p>
      <p>The bakery is being funded in public: the baker is putting in $100,000 of his own, a
      <a class="lnk" href="{GFM}">GoFundMe</a> campaign is matching it with donations, and
      <em>100 Little Monkeys</em> supporters at $1,000 get merch and free breakfast for a year.</p>
      <p class="mono lab">More than a bakery</p>
      <p>Baking classes for adults and kids are planned for the first months, and the hygiene
      closet Posnan kept in his classroom — tampons, toothbrushes, deodorant, take what you need —
      is coming to the shop.</p>
    </div>
  </div>
</section>

<section class="cold">
  <div class="wrap split">
    <div>
      <h2>Finding the shop</h2>
      <address class="bigaddr">{ADDR}<br>{CITY_STATE}</address>
      <p class="mono lab">Corner of 20th &amp; Dickinson, Point Breeze</p>
      <p class="footline"><a href="{TEL_HREF}">{TEL_SHOW}</a> · <a href="{IG}">Instagram</a> · <a href="{FB}">Facebook</a></p>
      {cta_row([("Get opening-day news", "/contact", True)])}
    </div>
    {map_embed()}
  </div>
</section>
"""
page("/opening-soon", f"Opening Soon — {NAME}, {ADDR}, Philadelphia",
     f"{NAME} opens its first brick-and-mortar bakery soon at 1439 S. 20th Street (20th and Dickinson), "
     "Point Breeze, Philadelphia — keys in hand, build-out underway, late 2026/early 2027 target.",
     op_body, [LD_BAKERY,
               *ld_faq([("When does the bakery open?", "Late 2026 or early 2027 — the keys came in November 2026 and the build-out is expected to take about six months. The exact opening date gets announced as soon as it is set."),
                         ("Where exactly is it?", "1439 S. 20th Street at the corner of 20th and Dickinson in Point Breeze, Philadelphia."),
                         ("Can I still get bread before it opens?", "Yes — the pop-ups continue on a roughly weekly schedule, posted first on Instagram.")],
                        [("Home", "/"), ("Opening Soon", "/opening-soon")], "/opening-soon")])

# ---------------- CONTACT ----------------
ct_body = f"""
<section class="bandtop">
  <div class="wrap">
    <p class="lab mono">Contact</p>
    <h1>Get opening-day news first</h1>
    <p class="lede">Questions, wholesale, press, or just want the date when the bakery on 20th
    Street opens — leave a note.</p>
  </div>
</section>

<section class="wrap">
  <div class="split">
    <form class="form" method="post" action="/contact">
      <label>Your name<input type="text" name="name" required autocomplete="name"></label>
      <label>Your email<input type="email" name="email" required autocomplete="email"></label>
      <label>Phone (optional)<input type="tel" name="phone" autocomplete="tel"></label>
      <label>Message<textarea name="message" rows="5" required placeholder="What do you want baked?"></textarea></label>
      <p><button class="btn" type="submit">Send it</button></p>
      <p class="fineprint">Messages go straight to the shop. We answer between mixing dough and
      demo ovens — opening news goes to everyone on this list at once.</p>
    </form>
    <div class="aside">
      <p class="mono lab">Or reach us the old way</p>
      <p class="footline"><a class="big" href="{TEL_HREF}">{TEL_SHOW}</a></p>
      <address>{ADDR}<br>{CITY_STATE}</address>
      <p class="footline"><a href="{IG}">@brassmonkeybreadco on Instagram</a><br>
      <a href="{FB}">Brass Monkey Bread Co. on Facebook</a></p>
      <p class="fineprint">Pop-up stand dates and the opening date always post there first.</p>
    </div>
  </div>
</section>

<section class="cold">
  <div class="wrap">
    {map_embed()}
  </div>
</section>
"""
page("/contact", f"Contact — {NAME}, {ADDR.replace('Street','St')}, Philadelphia",
     f"Contact {NAME} in Philadelphia — opening-day news, questions and wholesale at 1439 S. 20th Street, "
     "Point Breeze. Call (267) 702-6205 or leave a message.",
     ct_body, [LD_BAKERY])

# ---------------- PRIVACY ----------------
pr_body = f"""
<section class="bandtop">
  <div class="wrap">
    <p class="lab mono">Privacy</p>
    <h1>Simple shop, simple privacy</h1>
  </div>
</section>
<section class="wrap prose">
  <ul class="checklist">
    <li>No cookies, no ad networks, no third-party analytics on this site.</li>
    <li>What you send through the contact form — name, email, phone, message — is used only to answer you and to send opening-day news. It is not sold or shared.</li>
    <li>You can ask us to delete anything you&rsquo;ve sent by calling the shop or replying to any email from it.</li>
    <li>Map previews on this site are served by Google; Google&rsquo;s own privacy policy covers that embed.</li>
  </ul>
  <p class="fineprint">{NAME} · {ADDR} · {CITY_STATE} · {TEL_SHOW}</p>
</section>
"""
page("/privacy", f"Privacy Policy — {NAME}, Philadelphia",
     f"Privacy policy for the {NAME} website — no cookies, no trackers; contact-form details are used only to reply and send opening news.",
     pr_body, [LD_BAKERY])

# ---------------- 404 ----------------
nf_body = f"""
<section class="bandtop">
  <div class="wrap">
    <p class="lab mono">404</p>
    <h1>That page sold out.</h1>
    <p class="lede">Nothing wrong with the bread — that page just isn&rsquo;t here.
    Everything starts at the front of the site.</p>
    {cta_row([("Back to the front page", "/", True), ("See the planned menu", "/menu", False)])}
  </div>
</section>
"""
page("/404", f"Page Not Found — {NAME}, Philadelphia",
     f"That page isn't on the {NAME} site — head back to the front page for sourdough breads, "
     "bagels, tomato pie and the Philadelphia opening-soon story.",
     nf_body, [])

# ---------------- THANKS ----------------
th_body = f"""
<section class="bandtop">
  <div class="wrap">
    <p class="lab mono">Received</p>
    <h1>You&rsquo;re on the list.</h1>
    <p class="lede">Your message is on its way to the shop. When the opening day on 20th Street is
    set, this list hears it first — and the pop-up table nearest you always posts there too.</p>
    {cta_row([("Back to the front page", "/", True), ("See the planned menu", "/menu", False)])}
  </div>
</section>
"""
page("/thanks", f"Message Received — {NAME}, Philadelphia",
     f"Your message reached {NAME} in Philadelphia — opening-day news for the Point Breeze bakery comes to this list first.",
     th_body, [LD_BAKERY])

# ---------------- sitemap / robots ----------------
pages = ["", "/menu", "/sourdough-breads", "/bagels-and-tomato-pie", "/opening-soon", "/contact", "/privacy"]
urls = "\n".join(f"<url><loc>{ORIGIN}{p if p else '/'}</loc><lastmod>2026-11-26</lastmod></url>" for p in pages)
sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""
with open(os.path.join(PUBLIC, "sitemap.xml"), "w") as f:
    f.write(sitemap)
with open(os.path.join(PUBLIC, "robots.txt"), "w") as f:
    f.write(f"""# Host: {ORIGIN.replace('https://','')}
User-agent: *
Allow: /

Sitemap: {ORIGIN}/sitemap.xml
""")

print("built:", sorted(os.listdir(PUBLIC)))
