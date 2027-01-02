# -*- coding: utf-8 -*-
"""Static site generator: Burnham Health Pharmacy (Midnight navy design)."""
import json, os, re, shutil, html, datetime
from content import VACCINES, PRIVATE_VACCINES, CONDITIONS

OUT = '/home/user/site/dist'
CRAWL = '/mnt/project-files/website-rebuild/current-site-crawl.json'
SITE = 'https://burnhamhealthpharmacy.co.uk'
TODAY = datetime.date.today().isoformat()
REVIEWED = '2026-12-16'  # last pharmacist review shown in page schema; change only after a real review

# ---- Business facts (edit here) ----
NAME = 'Burnham Health Pharmacy'
TAG = 'Weight Loss & Travel Clinic'
PHONE = '01628 603 170'; TEL = '+441628603170'
EMAIL = 'info@burnhamhealthpharmacy.co.uk'
STREET = '30 High Street'; TOWN = 'Burnham'; COUNTY = 'Buckinghamshire'; PC = 'SL1 7JP'
HOURS = [('Monday', '09:00', '18:00'), ('Tuesday', '09:00', '18:00'), ('Wednesday', '09:00', '18:00'),
         ('Thursday', '09:00', '18:00'), ('Friday', '09:00', '18:00'), ('Saturday', '09:00', '14:00'), ('Sunday', None, None)]
SUPT = 'Atish Ghai'; SUPT_GPHC = '2077457'
PREMISES_GPHC = '1029095'
GMAPS = 'https://www.google.com/maps/search/?api=1&query=Burnham+Health+Pharmacy+30+High+Street+Burnham+SL1+7JP'
GMAPS_EMBED = 'https://www.google.com/maps?q=Burnham+Health+Pharmacy,+30+High+Street,+Burnham,+SL1+7JP&output=embed'

esc = html.escape
crawl = {x['u']: x for x in json.load(open(CRAWL))}
from articles import NEW_ARTICLES, NEW_BY_URL
PAGES = []  # (path, title) for sitemap
NOINDEX = set()

def hrs_short():
    return [('Mon–Fri', '9am–6pm'), ('Saturday', '9am–2pm'), ('Sunday', 'Closed')]

# ---------- icons ----------
def ic(name, size=22, stroke='currentColor'):
    P = {
     'plane': '<path d="M2 16l20-8-20-8 4 8-4 8z" transform="translate(0 4) scale(1 .5)"/><path d="M10.5 13.5L3 11l1.5-1.5 9 .5 4-4a2.1 2.1 0 013 3l-4 4 .5 9L15.5 23 13 15.5"/>',
     'syringe': '<path d="M18 2l4 4M17 7l3-3M19 9l-8.7 8.7a2 2 0 01-2.8 0l-2.2-2.2a2 2 0 010-2.8L14 4M9 11l4 4M5 19l-3 3M14 4l6 6"/>',
     'cross': '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
     'scale': '<path d="M12 3v18M5 7h14M5 7l-3 7a4 4 0 006 0L5 7zM19 7l-3 7a4 4 0 006 0l-3-7z"/>',
     'ear': '<path d="M6 9a6 6 0 1112 0c0 3-2 4.5-3 6s-1 4-4 4a3 3 0 01-3-3"/><path d="M9.5 9a2.5 2.5 0 015 0c0 1.5-2 2-2 3.5"/>',
     'rx': '<path d="M7 21V3h6a4 4 0 010 8H7M11 11l8 10M19 13l-6 8"/>',
     'heart': '<path d="M20.8 4.6a5.5 5.5 0 00-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 00-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 000-7.8z"/><path d="M3 12h4l2-3 3 6 2-3h7"/>',
     'pin': '<path d="M12 22s7-6.2 7-12a7 7 0 10-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
     'phone': '<path d="M22 16.9v3a2 2 0 01-2.2 2 19.8 19.8 0 01-8.6-3.1 19.5 19.5 0 01-6-6A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7c.1.9.4 1.8.7 2.7a2 2 0 01-.5 2.1L8 9.8a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4c.9.3 1.8.6 2.7.7a2 2 0 011.7 2z"/>',
     'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
     'cal': '<rect x="3" y="4" width="18" height="17" rx="3"/><path d="M3 9h18M8 2v4M16 2v4"/>',
     'check': '<path d="M20 6L9 17l-5-5"/>',
     'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
     'truck': '<path d="M1 4h14v12H1zM15 8h4l3 4v4h-7"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',
     'shield': '<path d="M12 22s8-3.5 8-10V5l-8-3-8 3v7c0 6.5 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>',
     'star': '<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
     'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>',
     'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
     'mail': '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="M2 7l10 6 10-6"/>',
     'pill': '<rect x="2" y="8" width="20" height="8" rx="4" transform="rotate(-45 12 12)"/><path d="M8.5 8.5l7 7"/>',
     'book': '<path d="M4 19.5A2.5 2.5 0 016.5 17H20V3H6.5A2.5 2.5 0 004 5.5v14zM20 17v4H6.5"/>',
    }
    fill = 'currentColor' if name == 'star' else 'none'
    return f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 24 24" fill="{fill}" stroke="{stroke}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'

# ---------- navigation ----------
TRAVEL_LINKS = [(v['short'], '/' + v['slug'] + '/') for v in VACCINES] + [('Anti-malaria tablets', '/anti-malaria-tablets/'), ('Hajj & Umrah vaccines', '/hajj-umrah-vaccinations/')]
NAV = [
 ('Private Services', [
   ('All private services', '/private-services/', 'Overview and booking'),
   ('Weight management', '/weight-loss-clinic/', 'Pharmacist-led programme'),
   ('Shingles vaccine', '/shingles-vaccine/', 'Adults 50+'),
   ('MenB vaccine', '/menb-vaccine/', 'Meningitis B protection'),
   ('Pneumonia vaccine', '/pneumonia-vaccine/', 'Private pneumococcal'),
   ('HPV vaccine', '/human-papillomavirus-vaccine/', 'Adults up to 45'),
   ('Chickenpox vaccine', '/chickenpox-vaccination/', 'Children and adults'),
   ('Private flu jab', '/flu-vaccination/', 'If not eligible on the NHS'),
   ('Private COVID-19 vaccine', '/private-covid-19-vaccination/', 'Subject to availability'),
 ]),
 ('Travel Clinic', [('Travel clinic overview', '/travel-clinic-services/', ''), ('Travel vaccine checker', '/travel-vaccine-checker/', ''), ('Yellow Fever Centre', '/yellow-fever/', '')] + [(a, b, '') for a, b in TRAVEL_LINKS if b != '/yellow-fever/']),
 ('NHS Services', [
   ('All NHS services', '/nhs-services/', ''),
   ('Pharmacy First', '/pharmacy-first/', ''),
 ] + [(c['name'], '/' + c['slug'] + '/', '') for c in CONDITIONS] + [
   ('NHS flu jab', '/flu-vaccination/', ''),
   ('Blood pressure check', '/regular-blood-pressure-testing/', ''),
   ('Contraceptive pill', '/oral-contraception/', ''),
   ('Emergency contraception', '/emergency-contraception/', ''),
   ('Walk-in services', '/walk-in-services/', ''),
 ]),
 ('Prescriptions', [
   ('Nominate us', '/nominate-us/', 'Send your NHS prescriptions here'),
   ('Repeat prescriptions', '/repeat-prescriptions/', 'Order and collect, or delivery'),
   ('Free delivery', '/repeat-prescriptions/#delivery', 'To your door'),
 ]),
]

def header(active=''):
    items = []
    for i, (label, links) in enumerate(NAV):
        wide = ' wide' if len(links) > 9 else ''
        sub = ''.join(f'<a href="{h}"><b>{esc(t)}</b>{f"<span>{esc(d)}</span>" if d else ""}</a>' for t, h, d in links)
        items.append(f'<li class="dd"><button type="button" class="ddb" aria-expanded="false" aria-controls="dd{i}">{label}<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button><div class="ddp{wide}" id="dd{i}">{sub}</div></li>')
    items.append('<li><a class="nl" href="/prices/">Prices</a></li><li><a class="nl" href="/contact-us/">Contact</a></li>')
    mob = []
    for label, links in NAV:
        mob.append('<details><summary>' + label + '</summary>' + ''.join(f'<a href="{h}">{esc(t)}</a>' for t, h, d in links) + '</details>')
    mob.append('<a class="mtop" href="/prices/">Prices</a><a class="mtop" href="/about-us/">About us</a><a class="mtop" href="/contact-us/">Contact &amp; opening hours</a>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>{ic('pin',15)} {STREET}, {TOWN} {PC}</span><span class="hide-s" data-open-status>{ic('clock',15)} Mon–Fri 9am–6pm · Sat 9am–2pm</span><a href="tel:{TEL}">{ic('phone',15)} {PHONE}</a></div></div>
<header class="hdr"><div class="wrap hrow">
<a class="logo" href="/" aria-label="{NAME} home"><span class="lm">{ic('cross',22,'#fff')}</span><span><b>Burnham Health</b><small>Pharmacy · {TAG}</small></span></a>
<nav class="dnav" aria-label="Main"><ul>{''.join(items)}</ul></nav>
<div class="hcta"><a class="btn btn-g" href="/booking/">Book online</a><button type="button" class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu">{ic('menu',22)}</button></div>
</div>
<div class="mnav" id="mnav" hidden>{''.join(mob)}<a class="btn btn-g blk" href="/booking/">Book an appointment</a><a class="btn btn-o blk" href="tel:{TEL}">Call {PHONE}</a></div>
</header>'''

def mini_header():
    return f'''<header class="hdr"><div class="wrap hrow"><span class="logo"><span class="lm">{ic('cross',22,'#fff')}</span><span><b>Burnham Health</b><small>Pharmacy · Travel Clinic</small></span></span><div class="hcta" style="display:flex"><a class="btn btn-o hide-s" href="tel:{TEL}">{ic('phone',18)} {PHONE}</a><a class="btn btn-g" style="display:inline-flex" href="#book">Book</a></div></div></header>'''

def mini_footer():
    prem = f' · Premises GPhC {PREMISES_GPHC}' if PREMISES_GPHC else ''
    return f'''<footer class="ftr"><div class="wrap fbase" style="margin-top:0;border:0"><p><b style="color:#fff">{NAME}</b>, {STREET}, {TOWN}, {PC} · <a href="tel:{TEL}">{PHONE}</a></p><p>Superintendent Pharmacist: {SUPT} (GPhC registration <a href="https://www.pharmacyregulation.org/registers" rel="noopener">{SUPT_GPHC}</a>){prem} · <a href="/privacy-policy/">Privacy policy</a> · <a href="#" data-cookie-settings>Cookie settings</a></p><p class="sm">All treatment is subject to a consultation with our pharmacist and is only provided where clinically appropriate.</p></div></footer>
<div class="dock"><a href="tel:{TEL}">{ic('phone',18)}Call</a><a href="#book" class="dk-b">{ic('cal',18)}Book</a><a href="{GMAPS}" rel="noopener">{ic('pin',18)}Directions</a></div>'''

def ad_book_section():
    # Booking block for ads landing pages: keeps visitors on the page, so they
    # never reach the main menu (which names individual vaccines).
    return f'''<section class="sec" id="book"><div class="wrap"><div class="bookwrap" data-booking><div class="bk-fallback"><h2>Book your appointment</h2><p>Call us and we will book you in straight away. Or email us your travel dates and a few times that suit you, and we will reply to confirm.</p><div class="btns"><a class="btn btn-g" href="tel:{TEL}">{ic('phone',18)} Call {PHONE}</a><a class="btn btn-ghost" style="color:var(--ink,#0B1F3A);border-color:currentColor" href="mailto:{EMAIL}?subject=Travel%20health%20appointment">Email {EMAIL}</a></div><p class="sm">Open Monday to Friday 9am to 6pm and Saturday 9am to 2pm. 30 High Street, Burnham, {PC}.</p></div></div></div></section>'''

def footer():
    hrs = ''.join(f'<li><span>{d}</span><b>{t}</b></li>' for d, t in hrs_short())
    prem = f' · Premises GPhC registration {PREMISES_GPHC}' if PREMISES_GPHC else ''
    return f'''<footer class="ftr"><div class="wrap fgrid">
<div><a class="logo inv" href="/"><span class="lm">{ic('cross',22,'#fff')}</span><span><b>Burnham Health</b><small>Pharmacy · {TAG}</small></span></a>
<p>{STREET}, {TOWN}, Slough {PC}<br><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="sm">Serving Burnham, Slough, Maidenhead, Windsor, Taplow, Farnham Royal, Cippenham and Dorney.</p></div>
<div><h3>Private services</h3><a href="/travel-clinic-services/">Travel clinic</a><a href="/yellow-fever/">Yellow Fever Centre</a><a href="/weight-loss-clinic/">Weight management</a><a href="/private-services/">Private vaccinations</a><h3 style="margin-top:18px">NHS services</h3><a href="/pharmacy-first/">NHS Pharmacy First</a><a href="/flu-vaccination/">NHS flu jab</a><a href="/regular-blood-pressure-testing/">Blood pressure check</a><a href="/oral-contraception/">Contraception</a></div>
<div><h3>Patients</h3><a href="/nominate-us/">Nominate us</a><a href="/repeat-prescriptions/">Repeat prescriptions</a><a href="/booking/">Book online</a><a href="/blogs/">Health advice blog</a><a href="/faqs/">FAQs</a><a href="/about-us/">About us</a><a href="/contact-us/">Contact</a></div>
<div><h3>Areas</h3><a href="/pharmacy-in-burnham/">Pharmacy in Burnham</a><a href="/pharmacy-in-slough/">Pharmacy in Slough</a><a href="/pharmacy-in-maidenhead/">Pharmacy in Maidenhead</a><a href="/pharmacy-in-windsor/">Pharmacy in Windsor</a><h3 style="margin-top:18px">Opening hours</h3><ul class="hrs">{hrs}</ul></div>
</div>
<div class="wrap fbase"><p>{NAME} · Superintendent Pharmacist: {SUPT} (GPhC registration <a href="https://www.pharmacyregulation.org/registers" rel="noopener">{SUPT_GPHC}</a>){prem} · ICO registration ZA849666. Registered with the <a href="https://www.pharmacyregulation.org/registers" rel="noopener">General Pharmaceutical Council</a>.</p>
<p><a href="/privacy-policy/">Privacy policy</a> · <a href="#" data-cookie-settings>Cookie settings</a> · <a href="/complaints/">Complaints &amp; feedback</a> · <a href="/sitemap.xml">Sitemap</a> · © {datetime.date.today().year} {NAME}</p>
<p class="sm">Information on this website is general and does not replace advice from a healthcare professional. In an emergency call 999. For urgent advice call NHS 111.</p></div>
</footer>
<div class="dock"><a href="tel:{TEL}">{ic('phone',18)}Call</a><a href="/booking/" class="dk-b">{ic('cal',18)}Book</a><a href="{GMAPS}" rel="noopener">{ic('pin',18)}Directions</a></div>'''

def org_schema():
    oh = []
    for d, o, c in HOURS:
        if o: oh.append({"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": c})
    return {"@context": "https://schema.org", "@type": "Pharmacy", "@id": SITE + "/#pharmacy", "name": NAME,
            "alternateName": f"{NAME} – {TAG}", "url": SITE + "/", "telephone": TEL, "email": EMAIL,
            "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": TOWN, "addressRegion": COUNTY, "postalCode": PC, "addressCountry": "GB"},
            "hasMap": GMAPS, "openingHoursSpecification": oh, "priceRange": "££", "image": SITE + "/assets/shopfront.jpg",
            "areaServed": [{"@type": "City", "name": n} for n in ["Burnham", "Slough", "Maidenhead", "Windsor", "Taplow", "Farnham Royal", "Cippenham", "Dorney"]],
            "employee": {"@type": "Person", "name": SUPT, "jobTitle": "Superintendent Pharmacist"}}

def page(path, title, desc, body, schema=None, crumbs=None, noindex=False, ogtype='website', minimal=False, insitemap=True):
    url = SITE + path
    sch = [org_schema()] if path == '/' else []
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
        for i, (n, h) in enumerate(crumbs, 2):
            items.append({"@type": "ListItem", "position": i, "name": html.unescape(n), "item": SITE + (h or path)})
        sch.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if schema: sch += schema if isinstance(schema, list) else [schema]
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in sch)
    robots = 'noindex, follow' if noindex else 'index, follow, max-snippet:-1, max-image-preview:large'
    if noindex: NOINDEX.add(path)
    elif insitemap: PAGES.append(path)
    doc = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0B1F3A">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=20261231">
{ld}
</head>
<body>
{mini_header() if minimal else header()}
<main id="main">
{breadcrumb(crumbs) if crumbs and not minimal else ''}{body.replace('href="/booking/"', 'href="#book"') + ad_book_section() if minimal else body}
</main>
{mini_footer() if minimal else footer()}
<script src="/assets/config.js?v=20261230"></script>
<script src="/assets/site.js?v=20261230" defer></script>
</body>
</html>'''
    d = OUT + path
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(doc)

def breadcrumb(crumbs):
    parts = ['<a href="/">Home</a>']
    for n, h in crumbs:
        parts.append(f'<a href="{h}">{n}</a>' if h else f'<span aria-current="page">{n}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap">' + ' <span class="sep">/</span> '.join(parts) + '</div></nav>'

# ---------- building blocks ----------
def hero(kicker, h1, sub, cta=('Book online', '/booking/'), side=None, chips=None):
    ch = ''
    if chips: ch = '<div class="trust">' + ''.join(f'<span>{ic("check",16)}{c}</span>' for c in chips) + '</div>'
    sd = side or f'''<div class="glass"><div class="gl-h">{ic('clock',18)}<b data-open-label>Opening hours</b></div><ul class="hrs">{''.join(f'<li><span>{d}</span><b>{t}</b></li>' for d,t in hrs_short())}</ul><div class="gl-a"><a href="tel:{TEL}">{ic('phone',16)} {PHONE}</a><a href="{GMAPS}" rel="noopener">{ic('pin',16)} Directions</a></div></div>'''
    return f'''<section class="hero"><div class="wrap hgrid">
<div><div class="kick">{kicker}</div><h1>{h1}</h1><p class="lead">{sub}</p>
<div class="btns"><a class="btn btn-m" href="{cta[1]}">{ic('cal',18)} {cta[0]}</a><a class="btn btn-ghost" href="tel:{TEL}">{ic('phone',18)} {PHONE}</a></div>{ch}</div>
<div class="hside">{sd}</div></div></section>'''

def card(title, text, href, tag=None, icon='cross', cta='Find out more'):
    t = f'<span class="tag {"nhs" if tag=="NHS" else ""}">{tag}</span>' if tag else ''
    return f'<a class="card" href="{href}"><span class="ci">{ic(icon,24)}</span>{t}<h3>{title}</h3><p>{text}</p><span class="more">{cta} {ic("arrow",16)}</span></a>'

def grid(cards, cls='g3'):
    return f'<div class="grid {cls}">' + ''.join(cards) + '</div>'

def sec(h2, inner, kicker=None, intro=None, cls='', id_=None):
    k = f'<div class="kick dk">{kicker}</div>' if kicker else ''
    i = f'<p class="intro">{intro}</p>' if intro else ''
    idt = f' id="{id_}"' if id_ else ''
    return f'<section class="sec {cls}"{idt}><div class="wrap">{k}<h2>{h2}</h2>{i}{inner}</div></section>'

def faq_html(faqs, title='Frequently asked questions'):
    if not faqs: return '', None
    items = ''.join(f'<details class="fq"><summary>{esc(q)}</summary><div><p>{a}</p></div></details>' for q, a in faqs)
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faqs]}
    return sec(title, f'<div class="faqs">{items}</div>'), schema

def ul(items): return '<ul class="ticks">' + ''.join(f'<li>{ic("check",18)}<span>{x}</span></li>' for x in items) + '</ul>'

def cta_band(h='Ready to book?', p='Book online or give us a call and we will find a time that suits you.'):
    return f'''<section class="sec"><div class="wrap"><div class="ctab"><div><h2>{h}</h2><p>{p}</p></div><div class="btns"><a class="btn btn-m" href="/booking/">{ic('cal',18)} Book online</a><a class="btn btn-ghost" href="tel:{TEL}">{ic('phone',18)} {PHONE}</a></div></div></div></section>'''

def aside(extra=''):
    return f'''<aside class="side"><div class="sbox"><h3>Book an appointment</h3><p>Book online or call us and we will find a time that suits you.</p><a class="btn btn-g blk" href="/booking/">Book online</a><a class="btn btn-o blk" href="tel:{TEL}">Call {PHONE}</a></div>
<div class="sbox lite"><h3>Find us</h3><p>{STREET}, {TOWN}, {PC}</p><ul class="hrs">{''.join(f'<li><span>{d}</span><b>{t}</b></li>' for d,t in hrs_short())}</ul><a href="{GMAPS}" rel="noopener" class="lnk">Get directions {ic('arrow',16)}</a></div>{extra}</aside>'''

def related_posts(slugs):
    out = []
    for s in slugs:
        u = '/' + s + '/'
        if u in NEW_BY_URL: out.append(f'<li><a href="{u}">{esc(NEW_BY_URL[u]["title"])}</a></li>')
        elif u in crawl: out.append(f'<li><a href="{u}">{esc(clean_title(crawl[u]["t"]))}</a></li>')
    if not out: return ''
    return '<div class="sbox lite"><h3>Related advice</h3><ul class="rel">' + ''.join(out) + '</ul></div>'

def clean_title(t):
    return re.sub(r'\s*[|–-]\s*Burnham Health Pharmacy\s*$', '', t).strip()

def body_with_side(main, side):
    return f'<section class="sec"><div class="wrap twocol"><div class="prose">{main}</div>{side}</div></section>'

# ---------- crawl text to HTML (for preserved articles) ----------
def text_to_html(text, h2s, title):
    t = re.sub(r'\s+', ' ', text).strip()
    t = re.sub(r'^Skip to content\s*', '', t)
    t = re.sub(r'\s*(Submit|Post Comment)\s*$', '', t)
    t = t.replace('Kamsons Pharmacists', 'our pharmacists').replace('Kamsons', 'our')
    heads = [re.sub(r'\s+', ' ', h).strip() for h in h2s]
    # split on headings in order
    segs = []; pos = 0; cur_h = None
    for h in heads:
        k = t.find(h, pos)
        if k < 0: continue
        segs.append((cur_h, t[pos:k])); cur_h = h; pos = k + len(h)
    segs.append((cur_h, t[pos:]))
    out = []
    lead_h = None
    if len(segs) > 1 and not segs[0][1].strip():
        lead_h = segs[1][0]; segs = [(None, segs[1][1])] + segs[2:]
    for h, s in segs:
        if h: out.append(f'<h2>{esc(h)}</h2>')
        out.append(paras(s))
    return lead_h, '\n'.join(out)

def paras(s):
    s = s.strip()
    if not s: return ''
    sents = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9“"‘(])', s)
    out = []; buf = []
    for x in sents:
        x = x.strip()
        if not x: continue
        if x.endswith('?') and len(x) < 140 and not buf:
            out.append(f'<h3>{esc(x)}</h3>'); continue
        if x.endswith('?') and len(x) < 140 and buf:
            out.append('<p>' + esc(' '.join(buf)) + '</p>'); buf = []
            out.append(f'<h3>{esc(x)}</h3>'); continue
        buf.append(x)
        if len(buf) >= 3 or sum(len(b) for b in buf) > 420:
            out.append('<p>' + esc(' '.join(buf)) + '</p>'); buf = []
    if buf: out.append('<p>' + esc(' '.join(buf)) + '</p>')
    return '\n'.join(out)
