import json, os, shutil

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.urbanangelsllanharan.co.uk'
BOOKSY = 'https://booksy.com/en-gb/82966_urban-angels_hair-salon_1786125_llanharry'
INSTA = 'https://www.instagram.com/explore/locations/556032164/urban-angels-llanharan/'
FB = 'https://www.facebook.com/urbanangelsllanharan/'
TEL = 'tel:+441443449333'
PHONE = '01443 449333'
MAP_EMBED = 'https://www.google.com/maps?q=Urban+Angels,+13+Rose+Terrace,+Llanharan,+Pontyclun+CF72+9RH&amp;output=embed'
MAP_LINK = 'https://www.google.com/maps/search/?api=1&amp;query=Urban+Angels+13+Rose+Terrace+Llanharan+CF72+9RH'

IMG = {k: f'assets/images/{k}.jpg' for k in ['hero', 'balayage', 'blonde', 'copper', 'dark', 'gloss', 'rose', 'wide']}

TEAM = [
    ('Naomi', 'Co-owner &amp; stylist', 'Our most-reviewed stylist, known for consistent cuts and first-class service.', 'balayage'),
    ('Charlotte', 'Co-owner &amp; stylist', 'Co-runs the salon and has a loyal cut-and-blow-dry following.', 'blonde'),
    ('Kate', 'Stylist', '<span class="tbc">[Short bio: specialisms, years in hair, favourite service]</span>', 'dark'),
    ('Savannah', 'Stylist', 'Clients book her for full colour. <span class="tbc">[Add short bio]</span>', 'copper'),
    ('Amy', 'Stylist', 'Highlights and colour work. <span class="tbc">[Add short bio]</span>', 'rose'),
    ('Saffron', 'Stylist', '<span class="tbc">[Short bio: specialisms, years in hair, favourite service]</span>', 'gloss'),
]

SERVICES = [
    ('cuts', 'Cuts &amp; styling', 'From a quick tidy to a full reshape, finished with a proper blow-dry.', 'dark', 'Cut and blow-dry finish', [
        ('Cut and blow dry', '45 min', '£45', 45), ('Reshape', '1 hr', '£50', 50), ('Blow dry', '30 min', '£30', 30),
        ('Hair up', '45 min+', '£40', 40), ('Gents cut', '30 min', '£20', 20)]),
    ('colour', 'Colour', 'Regrowth, full colour, foils and hand-painted balayage.', 'balayage', 'Balayage result', [
        ('Regrowth colour', '30 min', '£50', 50), ('Full colour', '45 min', '£55', 55), ('Partial highlights', '30 min', '£60', 60),
        ('Combination colour', '1 hr+', '£65', 65), ('Full highlights', '1 hr+', '£70', 70),
        ('Combination colour, cut &amp; blow dry', '2 hr 30+', '£110', 110), ('Balayage', '1 hr 15+', 'POA', None), ('Toner', '15 min', '£15', 15)]),
    ('treatments', 'Treatments', 'Strengthen, repair and smooth.', 'gloss', 'Smooth, glossy finish', [
        ('Olaplex add-on', '15 min', '£10', 10), ('Kerastraight', '45 min – 1 hr 30', 'From £175', 175)]),
    ('kids', 'Kids', 'Patient, friendly cuts for under-13s.', 'rose', 'Kids cut', [
        ('Boys cut (under 13)', '30 min', '£15', 15), ('Girls cut &amp; blow dry (under 13)', '45 min+', '£35', 35)]),
]

FAQS = [
    ('How do I book?', 'Book online 24/7 on Booksy, where you can choose your stylist, or call the salon on 01443 449333.'),
    ('Do you cut children’s hair?', 'Yes. Boys’ cuts for under-13s are £15, and girls’ cut and blow-dries for under-13s are £35.'),
    ('Do you do men’s haircuts?', 'Yes. A gents cut is £20 and takes around 30 minutes.'),
    ('How much is balayage?', 'Balayage is priced at consultation because it depends on length and thickness. Call us for a guide price.'),
    ('Is there parking nearby?', '[Confirm parking details with the salon]'),
]

REVIEWS = [
    ('“Great hair cut as always, very friendly staff”', 'Deborah · Cut &amp; blow dry with Naomi · Booksy'),
    ('“i absolutely love my hair i’m so happy ❤”', 'Adrienne · Cut &amp; blow dry with Naomi · Booksy'),
    ('“As usual first class service and so friendly”', 'Nicola · Cut &amp; blow dry with Naomi · Booksy'),
    ('“My cut is always stylish and easy to manage”', 'Booksy client'),
    ('<span class="tbc">[Google review: pick a favourite]</span>', '[Name] · Google'),
    ('<span class="tbc">[Google review: pick a favourite]</span>', '[Name] · Google'),
]

HOURS = [('Monday', '9:30am – 5:30pm'), ('Tuesday', None), ('Wednesday', None), ('Thursday', None),
         ('Friday', None), ('Saturday', None), ('Sunday', None)]


import html as _html
def bk(service=None, staff=None, category=None):
    a = f'href="{BOOKSY}" data-book target="_blank" rel="noopener"'
    esc = lambda v: _html.escape(_html.unescape(v), quote=True)
    if service: a += f' data-service="{esc(service)}"'
    if category: a += f' data-category="{esc(category)}"'
    if staff: a += f' data-staff="{esc(staff)}"'
    return a


def logo(uid):
    g = f'ua-wing-{uid}'
    wing = ('<path d="M254 70 C 214 34, 156 14, 92 18 C 138 32, 196 54, 252 82 Z"/>'
            '<path d="M254 76 C 214 52, 160 42, 112 46 C 154 58, 200 74, 252 88 Z"/>'
            '<path d="M254 82 C 220 68, 176 66, 136 72 C 172 80, 210 88, 252 92 Z"/>')
    return (f'<svg viewBox="0 0 520 170" role="img" aria-label="Urban Angels Llanharan">'
            f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" style="stop-color:var(--wing-0)"/><stop offset=".55" style="stop-color:var(--wing-1)"/>'
            f'<stop offset="1" style="stop-color:var(--wing-2)"/></linearGradient></defs>'
            f'<g fill="url(#{g})" style="stroke:var(--wing-edge)" stroke-width="1.5" stroke-linejoin="round">{wing}'
            f'<g transform="translate(520 0) scale(-1 1)">{wing}</g></g>'
            f'<ellipse cx="260" cy="30" rx="30" ry="8" fill="none" style="stroke:var(--logo-pink)" stroke-width="4.5"/>'
            f'<text x="260" y="134" text-anchor="middle" font-family="Barlow Condensed, Arial Narrow, sans-serif" font-style="italic" font-weight="800" font-size="80" letter-spacing="1" textLength="486" lengthAdjust="spacingAndGlyphs">'
            f'<tspan style="fill:var(--logo-ink)">URBAN</tspan><tspan style="fill:var(--logo-pink)">ANGELS</tspan></text>'
            f'<text x="260" y="163" text-anchor="middle" font-family="Barlow Condensed, Arial Narrow, sans-serif" font-weight="600" font-size="17" letter-spacing="9" textLength="150" lengthAdjust="spacingAndGlyphs" style="fill:var(--logo-place)">LLANHARAN</text>'
            f'</svg>')


SUN = '<svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MOON = '<svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
BURGER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

NAV = [('index.html', 'Home', 'home'), ('services.html', 'Services &amp; prices', 'services'),
       ('team.html', 'Our team', 'team'), ('reviews.html', 'Reviews', 'reviews'), ('visit.html', 'Visit us', 'visit')]


def header(active):
    cur = ' aria-current="page"'
    links = ''.join(
        f'<li><a href="{h}"{cur if k == active else ""}>{l}</a></li>' for h, l, k in NAV)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="Urban Angels Llanharan, home">{logo("h")}</a>
    <nav class="main-nav" id="main-nav" aria-label="Main"><ul>{links}</ul></nav>
    <div class="header-actions">
      <a class="header-phone" href="{TEL}">{PHONE}</a>
      <button class="icon-btn theme-toggle" type="button" aria-label="Switch to light mode" title="Switch to light mode">{SUN}{MOON}</button>
      <a class="btn btn-primary btn-sm" {bk()}>Book now</a>
      <button class="icon-btn menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav" aria-label="Open menu">{BURGER}</button>
    </div>
  </div>
</header>'''


def footer():
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-col">
        <div class="footer-brand">{logo("f")}</div>
        <p>Family-run hair salon in the heart of Llanharan since 2003.</p>
      </div>
      <div class="footer-col">
        <h2>Find us</h2>
        <address>13 Rose Terrace<br>Llanharan, Pontyclun<br>CF72 9RH</address>
        <a href="{TEL}">{PHONE}</a>
      </div>
      <div class="footer-col">
        <h2>Opening hours</h2>
        <p>Mon 9:30am – 5:30pm<br><span class="tbc">Other days [confirm]</span><br><a href="visit.html">All opening hours</a></p>
      </div>
      <div class="footer-col">
        <h2>Follow</h2>
        <a href="{INSTA}" rel="noopener">Instagram</a>
        <a href="{FB}" rel="noopener">Facebook</a>
        <a class="book" {bk()}>Book on Booksy →</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© <span id="year">2026</span> Urban Angels Llanharan</p>
      <p>Hairdresser serving Llanharan, Brynna, Llanharry, Pontyclun &amp; Talbot Green</p>
    </div>
  </div>
</footer>'''


def salon_schema():
    return {
        '@context': 'https://schema.org', '@type': 'HairSalon', '@id': SITE + '/#salon',
        'name': 'Urban Angels Llanharan', 'alternateName': 'Urban Angels', 'url': SITE + '/',
        'logo': SITE + '/assets/logo.svg', 'image': [SITE + '/assets/images/hero.jpg'],
        'telephone': '+44 1443 449333', 'priceRange': '£15–£175', 'foundingDate': '2003',
        'address': {'@type': 'PostalAddress', 'streetAddress': '13 Rose Terrace', 'addressLocality': 'Llanharan',
                    'addressRegion': 'Rhondda Cynon Taf', 'postalCode': 'CF72 9RH', 'addressCountry': 'GB'},
        'geo': {'@type': 'GeoCoordinates', 'latitude': 51.5339, 'longitude': -3.4455},
        'areaServed': ['Llanharan', 'Brynna', 'Llanharry', 'Pontyclun', 'Talbot Green'],
        'openingHoursSpecification': [
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Monday', 'opens': '09:30', 'closes': '17:30'}],
        'sameAs': [FB, INSTA, BOOKSY],
        'potentialAction': {'@type': 'ReserveAction', 'name': 'Book on Booksy',
                            'target': {'@type': 'EntryPoint', 'urlTemplate': BOOKSY}},
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Hair services', 'itemListElement': [
            {'@type': 'Offer', 'price': str(p), 'priceCurrency': 'GBP',
             'itemOffered': {'@type': 'Service', 'name': n.replace('&amp;', '&')}}
            for _, _, _, _, _, items in SERVICES for n, _, _, p in items if p is not None]},
    }


def crumbs(name, path):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': name, 'item': SITE + '/' + path}]}


def ld(*objs):
    return '\n'.join('<script type="application/ld+json">\n' + json.dumps(o, ensure_ascii=False, indent=2) + '\n</script>' for o in objs)


def page(fname, active, title, desc, body, schemas):
    canonical = SITE + '/' + ('' if fname == 'index.html' else fname)
    html = f'''<!doctype html>
<html lang="en-GB" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<!-- Temporary preview hosting: remove the next line when the site goes live on its own domain -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0E0C0D">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Urban Angels Llanharan">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/images/hero.jpg">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<script>(function(){{try{{var t=localStorage.getItem('ua-theme');if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}}})();</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,600;0,700;1,700;1,800&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
{ld(*schemas)}
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
<div class="mobile-book-bar" role="region" aria-label="Quick booking">
  <a class="btn btn-primary" {bk()}>Book online</a>
  <a class="btn btn-outline" href="{TEL}">Call</a>
</div>
<div class="book-toast" role="status" aria-live="polite" hidden><p class="book-toast-text"></p><button type="button" class="book-toast-close" aria-label="Dismiss">×</button></div>
<dialog class="book-dialog" aria-labelledby="book-dialog-title">
  <div class="book-dialog-head"><h2 id="book-dialog-title">Book your appointment</h2><button type="button" class="icon-btn book-dialog-close" aria-label="Close booking">×</button></div>
  <p class="book-dialog-pick muted" hidden></p>
  <div id="booksy-widget-slot" class="booksy-widget-slot"></div>
  <p class="book-dialog-alt muted">Having trouble? <a {bk()}>Open Booksy in a new tab</a> or call <a href="{TEL}">{PHONE}</a>.</p>
</dialog>
<script src="js/booking-config.js" defer></script>
<script src="js/site.js" defer></script>
</body>
</html>
'''
    open(os.path.join(OUT, fname), 'w').write(html)


def media(img, alt, tag, cls='media', extra=''):
    return (f'<div class="{cls}"{extra}><img src="{IMG[img]}" alt="{alt}" loading="lazy" decoding="async">'
            f'<p class="ph-tag">Placeholder · {tag}</p></div>')


def breadcrumb(name):
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li aria-current="page">{name}</li></ol></nav>'


def find_band():
    return f'''<section class="find-band">
  <div class="container">
    <div class="copy">
      <h2 class="h2">Find us on Rose Terrace</h2>
      <p style="font-size:17px">13 Rose Terrace, Llanharan, Pontyclun CF72 9RH. A few minutes from Brynna, Llanharry and Talbot Green.</p>
      <div class="btn-row">
        <a class="btn btn-dark" href="visit.html">Opening hours &amp; directions</a>
        <a class="btn btn-ghost" href="{TEL}">{PHONE}</a>
      </div>
    </div>
    <div class="map"><iframe title="Map showing Urban Angels, 13 Rose Terrace, Llanharan" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>'''


# ---------------- HOME ----------------
svc_cards = [
    ('Cuts &amp; blow-dries', 'Restyles, reshapes and blow-dries for women, men and kids.', 'From £15', 'dark', 'cut and blow-dry finish', 'cuts'),
    ('Colour', 'Regrowth, full colour, combination colour and toners.', 'From £50', 'copper', 'rich colour result', 'colour'),
    ('Highlights &amp; balayage', 'Partial or full foils, and hand-painted balayage.', 'From £60', 'blonde', 'balayage before and after', 'colour'),
    ('Treatments', 'Olaplex bond repair and Kerastraight smoothing.', 'From £10', 'gloss', 'glossy smooth finish', 'treatments'),
]
cards = '\n'.join(f'''<a class="card" href="services.html#{anchor}">
  {media(img, alt.capitalize(), alt)}
  <div class="card-body"><h3>{t}</h3><p class="muted">{b}</p><p class="price-from">{f}</p></div>
</a>''' for t, b, f, img, alt, anchor in svc_cards)
team_mini = '\n'.join(f'''<a class="team-mini" href="team.html">
  <div class="avatar"><img src="{IMG[img]}" alt="" loading="lazy"><span class="monogram" aria-hidden="true">{n[0]}</span></div>
  <h3>{n}</h3>
</a>''' for n, _, _, img in TEAM)
gal = [('balayage', 'balayage'), ('blonde', 'blonde highlights'), ('dark', 'bob cut'), ('copper', 'copper colour'), ('gloss', 'sleek finish'), ('rose', 'pink tones')]
gallery = '\n'.join(media(k, l.capitalize() + ' (placeholder image)', l) for k, l in gal)
faqs = '\n'.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)

home = f'''<div class="container">
  <section class="hero">
    <div class="hero-copy">
      <p class="eyebrow">Hair salon · Llanharan · Since 2003</p>
      <h1>Your hair,<br><span class="accent">your way.</span></h1>
      <p class="lead">A family-run, relaxed and fun salon on Rose Terrace. Precision cuts, colour, balayage and blow-dries from a team of six stylists who know your name.</p>
      <div class="btn-row">
        <a class="btn btn-primary" {bk()}>Book your appointment</a>
        <a class="btn btn-outline" href="services.html">See prices</a>
      </div>
      <p class="muted" style="margin-top:-8px">Prefer to talk? Call <a href="{TEL}">{PHONE}</a></p>
      <div class="rating-line"><span class="stars" aria-hidden="true">★★★★★</span><span class="muted">5.0 from 178 Booksy reviews</span></div>
    </div>
    {media('hero', 'Balayage hair finished at Urban Angels Llanharan', 'swap for a balayage shot from Instagram', 'media hero-media')}
  </section>
</div>

<section class="review-band" aria-label="Reviews">
  <div class="container">
    <div class="band-copy">
      <p class="big">100% five-star</p>
      <p style="font-size:18px;font-weight:500">Every one of our 178 Booksy reviews is 5 stars. <span style="opacity:.75">Google: [score] from [count] reviews.</span></p>
    </div>
    <div class="quote-pair">
      <figure class="quote-mini"><blockquote>“Great hair cut as always, very friendly staff”</blockquote><figcaption>Deborah · with Naomi</figcaption></figure>
      <figure class="quote-mini"><blockquote>“As usual first class service and so friendly”</blockquote><figcaption>Nicola · with Naomi</figcaption></figure>
    </div>
    <a class="text-link" href="reviews.html">Read all reviews →</a>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head"><h2 class="h2">What we do</h2><a class="text-link" href="services.html">Full price list →</a></div>
    <div class="grid grid-4">
{cards}
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container grid grid-3" style="gap:40px">
    <div class="stat"><p class="num">23 yrs</p><h3>Family-run since 2003</h3><p class="muted">The same salon, the same Rose Terrace door and the same relaxed welcome for over two decades.</p></div>
    <div class="stat"><p class="num">6</p><h3>Stylists, one team</h3><p class="muted">Book Naomi, Charlotte, Kate, Savannah, Amy or Saffron directly on Booksy.</p></div>
    <div class="stat"><p class="num">24/7</p><h3>Online booking</h3><p class="muted">Grab a late-night or weekend slot any time. They go fast, especially before Christmas.</p></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head"><h2 class="h2">Our team</h2><a class="text-link" href="team.html">View the team →</a></div>
    <div class="grid grid-6">
{team_mini}
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head"><h2 class="h2">Recent work</h2><a class="text-link" href="{INSTA}" rel="noopener">Follow on Instagram →</a></div>
    <div class="gallery">
{gallery}
    </div>
  </div>
</section>

<section class="section">
  <div class="container faq-wrap">
    <div class="faq-intro">
      <h2 class="h2">Questions</h2>
      <p class="muted">Still unsure? Call us on <a href="{TEL}">{PHONE}</a> or message us on <a href="{FB}" rel="noopener">Facebook</a>.</p>
    </div>
    <div class="faq-list">
{faqs}
    </div>
  </div>
</section>

{find_band()}'''

faq_schema = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q.replace('’', "'"), 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
    for q, a in FAQS if not a.startswith('[')]}

page('index.html', 'home', 'Urban Angels Llanharan | Hair Salon in Llanharan, Pontyclun',
     'Family-run hair salon on Rose Terrace since 2003. Cuts, colour, balayage &amp; blow-dries. 178 five-star reviews. Book online 24/7.',
     home, [salon_schema(), faq_schema])

# ---------------- SERVICES ----------------
groups = []
for gid, title, intro, img, alt, items in SERVICES:
    rows = '\n'.join(f'<li><a class="svc-row" {bk(service=n, category=title)}><span class="svc-name">{n}</span><span class="svc-time">{t}</span><span class="svc-price">{p}</span><span class="svc-book">Book →</span></a></li>' for n, t, p, _ in items)
    groups.append(f'''<section class="svc-group" id="{gid}" aria-labelledby="{gid}-h">
  <div class="svc-side">
    <h2 class="h2" id="{gid}-h">{title}</h2>
    <p class="muted">{intro}</p>
    {media(img, alt, alt.lower())}
  </div>
  <ul class="svc-list">
{rows}
  </ul>
</section>''')
services = f'''<div class="container">
  <section class="page-intro">
    {breadcrumb('Services &amp; prices')}
    <h1>Services <span class="accent">&amp; prices</span></h1>
    <p class="lead">Cuts, colour, balayage and treatments at our Llanharan salon. Prices and times match our live Booksy menu. Tap any service to book it on Booksy, or call {PHONE}.</p>
    <nav class="chip-row" aria-label="Service categories">
      <a class="chip" href="#cuts">Cuts &amp; styling</a><a class="chip" href="#colour">Colour</a><a class="chip" href="#treatments">Treatments</a><a class="chip" href="#kids">Kids</a>
    </nav>
  </section>
  {''.join(groups)}
  <section class="section-sm" style="padding-bottom:96px">
    <div class="cta-panel">
      <div style="flex:1 1 420px;display:flex;flex-direction:column;gap:10px">
        <h2 class="h2">Not sure what you need?</h2>
        <p style="font-size:17px">Colour changes and balayage start with a chat. Call us and we'll match you with the right stylist.</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-dark" href="{TEL}">Call {PHONE}</a>
        <a class="btn btn-ghost" {bk()}>Book on Booksy</a>
      </div>
    </div>
  </section>
</div>'''
page('services.html', 'services', 'Hair Prices Llanharan | Cuts, Colour &amp; Balayage | Urban Angels',
     'Cut &amp; blow dry £45, full colour £55, highlights from £60, gents £20, kids from £15. Book your stylist online at Urban Angels Llanharan.',
     services, [salon_schema(), crumbs('Services & prices', 'services.html')])

# ---------------- TEAM ----------------
team_cards = '\n'.join(f'''<article class="card team-card">
  <div class="media"><img src="{IMG[img]}" alt="" loading="lazy"><span class="monogram" aria-hidden="true">{n[0]}</span><p class="ph-tag">Placeholder · {n} headshot</p></div>
  <div class="card-body">
    <p class="role">{role}</p>
    <h2>{n}</h2>
    <p class="muted">{bio}</p>
    <div class="btn-row" style="align-items:center;margin-top:6px"><a class="btn btn-outline btn-sm" {bk(staff=n)}>Book with {n}</a><a class="text-link" style="padding:8px 0" href="{TEL}">or call</a></div>
  </div>
</article>''' for n, role, bio, img in TEAM)
team = f'''<div class="container">
  <section class="page-intro">
    {breadcrumb('Our team')}
    <h1>Our <span class="accent">team</span></h1>
    <p class="lead">Family-run since 2003 by Naomi and Charlotte. Six stylists, one relaxed salon, and plenty of regulars who've followed us for years.</p>
  </section>
  <section class="grid grid-3" style="gap:24px;padding:24px 0 80px">
{team_cards}
  </section>
</div>
<section class="section section-alt">
  <div class="container split">
    {media('wide', 'The Urban Angels team inside the salon', 'team photo inside the salon')}
    <div style="display:flex;flex-direction:column;gap:16px">
      <h2 class="h2">A relaxed, family-run salon</h2>
      <p style="font-size:17px">Clients come back for the cuts and stay for the chat. Most of our reviews are from regulars who say the same thing: “as always” and “as usual”.</p>
      <a class="text-link" href="reviews.html">Read the reviews →</a>
    </div>
  </div>
</section>'''
page('team.html', 'team', 'Our Stylists | Urban Angels Hair Salon, Llanharan',
     'Meet Naomi, Charlotte, Kate, Savannah, Amy and Saffron, the family-run team at Urban Angels in Llanharan.',
     team, [salon_schema(), crumbs('Our team', 'team.html')])

# ---------------- REVIEWS ----------------
rev_cards = '\n'.join(f'''<figure class="review-card"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><blockquote>{t}</blockquote><figcaption>{w}</figcaption></figure>''' for t, w in REVIEWS)
reviews = f'''<div class="container">
  <section class="page-intro">
    {breadcrumb('Reviews')}
    <h1>178 reviews. <span class="accent">All five stars.</span></h1>
    <p class="lead">We don't say it, our clients do. Here's what Llanharan thinks of us on Booksy, Google and Facebook.</p>
  </section>
  <section class="grid grid-3" style="padding-bottom:56px">
    <div class="score-card hot">
      <p class="label">Booksy</p><p class="score">5.0</p><p style="font-weight:500">178 reviews · 100% five-star</p>
      <div class="bars" aria-label="Rating breakdown: 178 five-star, 0 four-star, 0 three-star">
        <div class="bar"><span>5</span><span class="track"><span class="fill" style="display:block;width:100%"></span></span><span>178</span></div>
        <div class="bar"><span>4</span><span class="track"></span><span>0</span></div>
        <div class="bar"><span>3</span><span class="track"></span><span>0</span></div>
      </div>
    </div>
    <div class="score-card">
      <p class="label">Google</p><p class="score tbc" style="font-style:italic">[score]</p><p class="muted">[count] reviews</p>
      <a href="#">Leave us a Google review →</a>
    </div>
    <div class="score-card">
      <p class="label">Facebook</p><p class="score">88%</p><p class="muted">recommend · 64 reviews</p>
      <a href="{FB}" rel="noopener">See us on Facebook →</a>
    </div>
  </section>
  <section style="padding-bottom:96px">
    <h2 class="h2" style="margin-bottom:28px">What clients say</h2>
    <div class="grid grid-3">
{rev_cards}
    </div>
    <div class="btn-row" style="padding-top:32px">
      <a class="btn btn-primary" {bk()}>Book an appointment</a>
      <a class="btn btn-outline" {bk()} target="_blank" rel="noopener">All 178 reviews on Booksy</a>
    </div>
  </section>
</div>'''
page('reviews.html', 'reviews', '5-Star Hairdresser Reviews Llanharan | Urban Angels',
     'Every one of our 178 Booksy reviews is five stars. Read what clients say about Urban Angels hair salon in Llanharan.',
     reviews, [salon_schema(), crumbs('Reviews', 'reviews.html')])

# ---------------- VISIT ----------------
TBC = '<span class="tbc">[confirm]</span>'
hours = '\n'.join(f'<div><dt>{d}</dt><dd>{t if t else TBC}</dd></div>' for d, t in HOURS)
visit = f'''<div class="container">
  <section class="page-intro">
    {breadcrumb('Visit us')}
    <h1>Visit the <span class="accent">salon</span></h1>
    <p class="lead">Find us on Rose Terrace in Llanharan, a short hop from Brynna, Llanharry, Pontyclun and Talbot Green.</p>
  </section>
  <section class="visit-grid" style="padding-bottom:64px">
    <div class="map"><iframe title="Map showing Urban Angels, 13 Rose Terrace, Llanharan" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
    <div class="visit-side">
      <div class="info-card">
        <h2>Address</h2>
        <address style="font-size:17px">Urban Angels<br>13 Rose Terrace, Llanharan<br>Pontyclun CF72 9RH</address>
        <a class="text-link" href="{MAP_LINK}" rel="noopener">Get directions →</a>
      </div>
      <div class="info-card">
        <h2>Get in touch</h2>
        <a class="big-phone" href="{TEL}">{PHONE}</a>
        <a href="{FB}" rel="noopener">Message us on Facebook</a>
        <a class="btn btn-primary" style="align-self:flex-start;margin-top:6px" {bk()}>Book on Booksy</a>
      </div>
    </div>
  </section>
</div>
<section class="section section-alt">
  <div class="container" style="display:flex;flex-wrap:wrap;gap:48px">
    <div style="flex:1 1 320px;display:flex;flex-direction:column;gap:14px">
      <h2 class="h2">Opening hours</h2>
      <p class="muted">Late-night and weekend appointments go quickly. Book ahead, especially in December.</p>
    </div>
    <dl class="hours">
{hours}
    </dl>
  </div>
</section>
<section class="section">
  <div class="container grid grid-3" style="gap:24px">
    <div class="stat"><h3 class="h3">Parking</h3><p class="muted tbc">[Confirm: on-street parking on Rose Terrace / nearest car park]</p></div>
    <div class="stat"><h3 class="h3">Access</h3><p class="muted tbc">[Confirm: step-free entrance, accessible chair]</p></div>
    <div class="stat"><h3 class="h3">Cancellations</h3><p class="muted tbc">[Confirm: notice period and deposit policy, matching Booksy]</p></div>
  </div>
</section>'''
page('visit.html', 'visit', 'Opening Hours &amp; Directions | Urban Angels, 13 Rose Terrace, Llanharan',
     'Find Urban Angels hair salon at 13 Rose Terrace, Llanharan CF72 9RH. Call 01443 449333 or book online.',
     visit, [salon_schema(), crumbs('Visit us', 'visit.html')])

# ---------------- 404 ----------------
nf = f'''<div class="container"><section class="page-intro" style="padding-bottom:120px">
<h1>Page not <span class="accent">found</span></h1>
<p class="lead">That page has had a restyle. Try one of these instead.</p>
<div class="btn-row"><a class="btn btn-primary" href="index.html">Home</a><a class="btn btn-outline" href="services.html">Prices</a><a class="btn btn-outline" {bk()}>Book</a></div>
</section></div>'''
page('404.html', '', 'Page not found | Urban Angels Llanharan', 'Page not found.', nf, [])

# ---------------- extras ----------------
pages = ['', 'services.html', 'team.html', 'reviews.html', 'visit.html']
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{SITE}/{p}</loc><lastmod>2026-12-07</lastmod></url>\n' for p in pages) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
open(os.path.join(OUT, '.nojekyll'), 'w').write('')

# standalone logo files
def standalone(light):
    v = ({'--wing-0': '#E6E8EB', '--wing-1': '#A9AEB5', '--wing-2': '#6E737B', '--wing-edge': '#FFFFFF', '--logo-pink': '#C9587A', '--logo-ink': '#1E1A1B', '--logo-place': '#6B5F63'} if light else
         {'--wing-0': '#FFFFFF', '--wing-1': '#C9CDD3', '--wing-2': '#8C9199', '--wing-edge': '#0E0C0D', '--logo-pink': '#E58FA6', '--logo-ink': '#F4F1EF', '--logo-place': '#C9CDD3'})
    s = logo('s')
    for k, val in v.items():
        s = s.replace(f'var({k})', val)
    s = s.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    if not light:
        s = s.replace('<defs>', '<rect width="520" height="170" fill="#0E0C0D"/><defs>', 1)
    return s
open(os.path.join(OUT, 'assets', 'logo.svg'), 'w').write(standalone(False))
open(os.path.join(OUT, 'assets', 'logo-light.svg'), 'w').write(standalone(True))
open(os.path.join(OUT, 'assets', 'favicon.svg'), 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0E0C0D"/>'
    '<ellipse cx="32" cy="14" rx="13" ry="4" fill="none" stroke="#E58FA6" stroke-width="3"/>'
    '<text x="32" y="52" text-anchor="middle" font-family="Arial Narrow, Arial, sans-serif" font-style="italic" font-weight="800" font-size="32" fill="#F4F1EF">U<tspan fill="#E58FA6">A</tspan></text></svg>')
print('built')
