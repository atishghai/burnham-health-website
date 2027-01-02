# -*- coding: utf-8 -*-
import os, re, json, shutil, html
import build as B
from build import *
from content import REGIONS, DESTINATIONS, PRICES, CONFIRMED_PRICES
PRICE_BY_URL = {l: (p, n) for g, its in PRICES for (nm_, p, n, l) in its if not nm_.startswith('NHS') and p != 'Free'}
VBY = {v['slug']: v for v in VACCINES}

shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)

SERVICE_URLS = set()
def S(u): SERVICE_URLS.add(u); return u

REVIEWS = [
 ('Raj B.', 'Pren, the pharmacist, was incredibly helpful when my 11-year-old was struggling with tonsillitis. She was patient, reassuring, and took the time to explain everything clearly.'),
 ('Tim S.', 'I have changed to this pharmacy as they are a lot more switched on than my previous one. Always busy here but so far haven\'t had to wait too long to collect my prescription.'),
 ('Pauline P.', 'Brilliant pharmacy with charming, helpful staff. Well done all of you for providing such a good service to us all.'),
]

def reviews_block():
    cards = ''.join(f'<figure class="rv"><div class="stars">{ic("star",16)*5}</div><blockquote>“{esc(t)}”</blockquote><figcaption>{n} · Google review</figcaption></figure>' for n, t in REVIEWS)
    return sec('What our patients say', f'<div class="grid g3">{cards}</div><p class="center"><a class="lnk" href="{GMAPS}" rel="noopener">Read all our Google reviews {ic("arrow",16)}</a></p>', kicker='REVIEWS', cls='alt')

def map_block(h2='Find us on Burnham High Street'):
    areas = [('Burnham', '/pharmacy-in-burnham/'), ('Slough', '/pharmacy-in-slough/'), ('Maidenhead', '/pharmacy-in-maidenhead/'), ('Windsor', '/pharmacy-in-windsor/')]
    chips = ''.join(f'<a class="chip on" href="{h}">{t} {ic("arrow",14)}</a>' for t, h in areas) + ''.join(f'<span class="chip">{t}</span>' for t in ['Taplow', 'Farnham Royal', 'Cippenham', 'Dorney', 'Eton', 'Stoke Poges', 'Hitcham', 'Lent Rise'])
    return f'''<section class="sec" id="find-us"><div class="wrap"><div class="findus">
<div class="mapbox photo" data-map="{GMAPS_EMBED}"><picture><source srcset="/assets/shopfront.webp" type="image/webp"><img src="/assets/shopfront.jpg" width="1086" height="825" loading="lazy" alt="Burnham Health Pharmacy shopfront at {STREET}, {TOWN}"></picture><div class="mapph"><b>{ic('pin',20)} {STREET}, {TOWN} {PC}</b><button type="button" class="btn btn-g" data-load-map>Show map</button><small>Loads Google Maps, which may set cookies.</small></div></div>
<div class="fcard"><div class="kick">FIND US</div><h2>{h2}</h2><p>{STREET}, {TOWN}, Slough {PC}</p><ul class="hrs">{''.join(f'<li><span>{d}</span><b>{t}</b></li>' for d,t in hrs_short())}</ul>
<div class="btns"><a class="btn btn-m" href="{GMAPS}" rel="noopener">{ic('pin',18)} Get directions</a><a class="btn btn-ghost" href="tel:{TEL}">{ic('phone',18)} Call us</a></div></div></div>
<div class="areas"><h3>Your local pharmacy for Burnham and nearby</h3><p>Patients visit us from across South Bucks and East Berkshire for travel vaccinations, NHS Pharmacy First and private clinics.</p><div class="chips">{chips}</div></div></div></section>'''

# ================= HOMEPAGE =================
finder_opts = [('Travel vaccinations', '/travel-clinic-services/'), ('Yellow fever vaccine', '/yellow-fever/'), ('Pharmacy First (NHS)', '/pharmacy-first/'), ('Weight management', '/weight-loss-clinic/'), ('Flu jab', '/flu-vaccination/'), ('Shingles vaccine', '/shingles-vaccine/'), ('MenB vaccine', '/menb-vaccine/'), ('Nominate us for prescriptions', '/nominate-us/'), ('Blood pressure check', '/regular-blood-pressure-testing/'), ('Contraception', '/oral-contraception/')]
finder = f'''<div class="glass finder"><div class="gl-h">{ic('clock',18)}<b data-open-label>Opening hours</b></div>
<form class="fnd" action="/booking/" data-finder><label for="fnd">What do you need help with?</label><div class="frow"><select id="fnd" name="service">{''.join(f'<option value="{h}">{t}</option>' for t,h in finder_opts)}</select><button class="btn btn-m" type="submit">Go {ic('arrow',16)}</button></div></form>
<div class="qtiles"><a href="/pharmacy-first/">{ic('cross',20)}<span>Pharmacy First</span></a><a href="/travel-clinic-services/">{ic('globe',20)}<span>Travel clinic</span></a><a href="/weight-loss-clinic/">{ic('scale',20)}<span>Weight loss</span></a><a href="/nominate-us/">{ic('rx',20)}<span>Nominate us</span></a></div>
<div class="gl-a"><a href="tel:{TEL}">{ic('phone',16)} {PHONE}</a><a href="{GMAPS}" rel="noopener">{ic('pin',16)} Directions</a></div></div>'''

home_hero = f'''<section class="hero home"><div class="wrap hgrid">
<div><div class="kick">BURNHAM HIGH STREET · NHS &amp; PRIVATE CLINIC</div><h1>Burnham's pharmacy &amp; travel clinic. <span class="mint">Care without the wait.</span></h1>
<p class="lead">NHS treatment, travel vaccines, weight management and private vaccinations for Burnham, Slough, Maidenhead and Windsor, from a pharmacist-led team who know you by name.</p>
<div class="btns"><a class="btn btn-m" href="/booking/">{ic('cal',18)} Book an appointment</a><a class="btn btn-ghost" href="#services">Browse services</a></div>
<div class="trust"><span>{ic('shield',16)}Registered Yellow Fever Centre</span><span>{ic('cross',16)}NHS Pharmacy First</span><span>{ic('truck',16)}Free prescription delivery</span></div></div>
<div class="hside">{finder}</div></div></section>
<div class="ticker" aria-hidden="true"><div class="tk">{''.join(f'<span>{t}</span>' for t in ['Travel vaccinations','Yellow fever centre','Free travel consultation','NHS Pharmacy First','Weight management','Flu jabs','Shingles vaccine','MenB vaccine','Free delivery','Blood pressure checks','Contraception']*2)}</div></div>'''

svc_cards = [
 card('NHS Pharmacy First', 'Treatment for sinusitis, sore throat, earache, infected insect bites, impetigo, shingles and UTIs. No GP appointment needed.', '/pharmacy-first/', 'NHS', 'cross'),
 card('Travel clinic', 'Free travel consultation, every travel vaccine, malaria tablets and expert advice for your itinerary.', '/travel-clinic-services/', 'Private', 'globe'),
 card('Yellow Fever Centre', 'Registered Yellow Fever Vaccination Centre. Certificate issued at your appointment.', '/yellow-fever/', 'Private', 'shield'),
 card('Weight management', 'A face-to-face, pharmacist-led programme with medical treatment where clinically appropriate.', '/weight-loss-clinic/', 'Private', 'scale'),
 card('Flu &amp; private vaccines', 'NHS and private flu jabs, plus MenB, shingles, pneumonia, HPV and chickenpox vaccines.', '/private-services/', 'NHS &amp; Private', 'syringe'),
]
nominate = f'''<section class="sec"><div class="wrap"><div class="split navy">
<div><div class="kick">PRESCRIPTIONS</div><h2>Nominate us and never chase a prescription again</h2><p>Choose Burnham Health Pharmacy as your nominated pharmacy and your GP will send your NHS prescriptions straight to us. We will get them ready, and we can deliver them to your door for free.</p>
<div class="btns"><a class="btn btn-m" href="/nominate-us/">How to nominate us</a><a class="btn btn-ghost" href="/repeat-prescriptions/">Repeat prescriptions</a></div></div>
<ol class="steps"><li><b>Open the NHS App</b><span>Or ask us in store, we can do it for you in a minute.</span></li><li><b>Choose “Burnham Health Pharmacy”</b><span>Under your nominated pharmacy settings.</span></li><li><b>We take it from there</b><span>Collect in store or get free delivery.</span></li></ol></div></div></section>'''

posts_sorted = None  # filled after articles

def home():
    pf = ''.join(f'<a class="cond" href="/{c["slug"]}/"><b>{c["name"]}</b><span>{c["ages"]}</span></a>' for c in CONDITIONS)
    travel = ''.join(f'<a class="chip on" href="/{v["slug"]}/">{v["short"]}</a>' for v in VACCINES)
    dchips = ''.join(f'<a class="chip" href="/{d["slug"]}/">{d["country"]}</a>' for d in DESTINATIONS)
    blog = ''.join(post_card(p) for p in posts_sorted[:3])
    faqs = [('Do I need an appointment?', 'For travel vaccinations, weight management and private vaccines, please book online or call so we can set aside time with the right clinician. For NHS Pharmacy First, walk in or book online.'),
            ('Which areas do you serve?', 'We are on Burnham High Street and see patients from Burnham, Slough, Maidenhead, Windsor, Taplow, Farnham Royal, Cippenham, Dorney and the surrounding villages.'),
            ('Are you a registered Yellow Fever Centre?', 'Yes. We are a designated Yellow Fever Vaccination Centre registered with NaTHNaC and issue your certificate at your appointment.'),
            ('Do you deliver prescriptions?', 'Yes, we offer free prescription delivery to local patients. <a href="/repeat-prescriptions/">Find out more</a>.')]
    fq, fsch = faq_html(faqs)
    body = home_hero + sec('Everything you need, on your high street', grid(svc_cards), kicker='SERVICES', intro='From free NHS treatment to specialist travel and private clinics, all with a pharmacist you can talk to.', id_='services') + f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="hajj"><div><div class="kick">HAJJ &amp; UMRAH 2027</div><h2>Going for Hajj or Umrah? Get your meningitis ACWY certificate here.</h2><p>Saudi Arabia requires the meningitis ACWY vaccine for pilgrims. We give the vaccine, issue your certificate for your visa, and advise on other vaccines and staying well in Makkah and Madinah. Families and groups welcome.</p></div><div class="btns"><a class="btn btn-m" href="/booking/">{ic('cal',18)} Book now</a><a class="btn btn-ghost" href="/hajj-umrah-vaccinations/">Hajj &amp; Umrah vaccines</a></div></div></div></section>''' + \
        f'''<section class="sec alt"><div class="wrap"><div class="pfband"><div><div class="kick dk">NHS PHARMACY FIRST</div><h2>Seven common conditions, treated without a GP appointment</h2><p class="intro">Our pharmacists can assess you and, where clinically appropriate, supply NHS treatment including antibiotics. It is free if you normally get free prescriptions.</p><a class="btn btn-g" href="/pharmacy-first/">How Pharmacy First works</a></div><div class="conds">{pf}</div></div></div></section>''' + \
        f'''<section class="sec"><div class="wrap"><div class="split navy"><div><div class="kick">TRAVEL CLINIC</div><h2>Going away? Get protected before you fly.</h2><p>Book a <b>free travel consultation</b> and our pharmacist will check your itinerary, recommend the vaccines and malaria tablets you need, and give most vaccines on the same day. Ideally book 6 to 8 weeks before you travel, but we can often help at short notice.</p><div class="btns"><a class="btn btn-m" href="/booking/">Book a free travel consultation</a><a class="btn btn-ghost" href="/travel-vaccine-checker/">Check what you need</a></div></div><div><div class="chips dark">{travel}<a class="chip on" href="/anti-malaria-tablets/">Anti-malaria tablets</a><a class="chip on" href="/hajj-umrah-vaccinations/">Hajj &amp; Umrah</a></div><p style="margin:18px 0 8px;font-weight:700">Popular destinations</p><div class="chips dark">{dchips}</div></div></div></div></section>''' + \
        nominate + reviews_block() + sec('Health advice from our pharmacists', f'<div class="grid g3">{blog}</div><p class="center"><a class="btn btn-o" href="/blogs/">All articles</a></p>', kicker='BLOG') + map_block() + fq + cta_band()
    page('/', 'Pharmacy & Travel Clinic in Burnham, near Slough | Burnham Health Pharmacy',
         'Burnham Health Pharmacy: NHS Pharmacy First, travel vaccinations and Yellow Fever Centre, weight management and private vaccinations. Serving Burnham, Slough, Maidenhead and Windsor.',
         body, schema=[fsch])

# ================= VACCINE PAGES =================
def vaccine_page(v, parent=('Travel clinic', '/travel-clinic-services/'), private=False):
    S('/' + v['slug'] + '/')
    main = f'''<h2>What is {v['name'].lower() if v['name'] not in ('HPV','COVID-19') else v['name']}{' fever' if v['name'] in ('Typhoid','Yellow Fever') and False else ''}?</h2><p>{v['intro']}</p>
<h2>Who should consider the {v['short'].replace(' vaccine','').replace(' vaccination','')} vaccine?</h2>{ul(v['who'])}
<h2>Doses and timing</h2>{ul(v['sched'])}
<h2>Possible side effects</h2><p>{v['side']}</p>
<h2>Your appointment</h2><p>Every vaccination starts with a private consultation with our pharmacist. We check your medical history, any medicines you take and {'your travel plans' if not private else 'your eligibility'}, and make sure the vaccine is right for you. Please bring any previous vaccination records.</p>
<div class="note">{ic('shield',20)}<p>Vaccines are given only where clinically appropriate, following UK guidance. Your pharmacist will confirm the right schedule for you.</p></div>'''
    nm = v['short']
    if not private:
        dests = [d for d in DESTINATIONS if v['slug'] in d['vacc'] + d['consider']]
        main = main.replace('<h2>Doses and timing</h2>', f'<h2>Where is the {nm} vaccine recommended?</h2><p>{REGIONS.get(v["slug"], "")} Requirements change, so we check the latest UK travel health advice for your exact itinerary at your appointment.</p>' + (('<p><b>Destination guides:</b> ' + ', '.join(f'<a href="/{d["slug"]}/">{d["country"]}</a>' for d in dests) + '.</p>') if dests else '') + '<h2>Doses and timing</h2>')
    main += f'''<h2>{nm} vaccine near Slough, Maidenhead and Windsor</h2><p>Burnham Health Pharmacy is on Burnham High Street, a short trip from Slough, Maidenhead, Windsor, Taplow, Farnham Royal and Cippenham. {'As a registered Yellow Fever Centre we can give all your travel vaccines in one place, often in a single appointment.' if not private else 'Appointments are usually available within the week.'} <a href="/booking/">Book online</a> or call {PHONE}.</p>'''
    extra_faq = [(f'Where can I get the {nm} vaccine near Slough, Maidenhead or Windsor?', f'At Burnham Health Pharmacy, {STREET}, {TOWN} {PC}. We are a short drive from Slough, Maidenhead and Windsor. Book online or call {PHONE}.'),
                 (f'How much does the {nm} vaccine cost?', (f'The {nm} vaccine costs {PRICE_BY_URL["/" + v["slug"] + "/"][0]} at Burnham Health Pharmacy ({PRICE_BY_URL["/" + v["slug"] + "/"][1][0].lower() + PRICE_BY_URL["/" + v["slug"] + "/"][1][1:]}). Your pharmacist will confirm the total for you at your consultation. See all our <a href="/prices/">prices</a>.' if '/' + v['slug'] + '/' in PRICE_BY_URL else 'The price is shown when you book online, and your pharmacist will confirm the total for your trip at your consultation. Call us for a quote.'))]
    if not private: extra_faq.insert(1, (f'How far in advance should I get the {nm} vaccine?', 'Ideally book 6 to 8 weeks before you travel, so there is time for any courses to finish. If you are leaving sooner, contact us, as some protection is often still possible.'))
    fq, fsch = faq_html(v['faq'] + extra_faq)
    title = v['short'] + ('' if 'vacc' in v['short'].lower() else ' vaccine')
    body = hero(('TRAVEL VACCINATION' if not private else 'PRIVATE VACCINATION') + ' · BURNHAM', esc(title) + ' in Burnham', v['meta'].split('. ')[0] + '.', ('Book ' + v['short'] + ' vaccine', '/booking/'),
                chips=(['Private consultation'] if private else ['Free travel consultation']) + ['Same-week appointments', 'Near Slough, Maidenhead &amp; Windsor']) + body_with_side(main, aside(related_posts(v['related']))) + fq + related_vaccines(v, private) + cta_band()
    sch = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": v['title'], "about": {"@type": "MedicalTherapy", "name": title}, "lastReviewed": B.REVIEWED, "reviewedBy": {"@type": "Person", "name": SUPT, "jobTitle": "Superintendent Pharmacist"}, "provider": {"@id": SITE + "/#pharmacy"}}
    page('/' + v['slug'] + '/', v['title'], v['meta'], body, schema=[sch, fsch] if fsch else [sch], crumbs=[(parent[0], parent[1]), (esc(title), None)])

def related_vaccines(v, private):
    pool = PRIVATE_VACCINES if private else VACCINES
    cards = [card(x['short'], x['meta'].split('. ')[0] + '.', '/' + x['slug'] + '/', None, 'syringe') for x in pool if x['slug'] != v['slug']][:3]
    return sec('Other vaccines' if private else 'Other travel vaccines', grid(cards), cls='alt')

for v in VACCINES: vaccine_page(v)
for v in PRIVATE_VACCINES: vaccine_page(v, parent=('Private services', '/private-services/'), private=True)

# ================= MENB (private) =================
# Facts checked 2026-12-30 against NHS.uk, GOV.UK (UKHSA) and the Bexsero SmPC. No "reviewedBy" until the pharmacist confirms.
def menb_page():
    path = '/menb-vaccine/'; S(path)
    assert PRICE_BY_URL[path][0] == '£129 per dose', 'MenB price changed: update the figures in menb_page()'
    finder = 'https://www.nhs.uk/nhs-services/vaccination-and-booking-services/find-a-pharmacy-that-offers-walkin-menb-vaccinations-for-young-people/'
    side = f'''<div class="glass pcard"><div class="gl-h">{ic('syringe',18)}<b>Private MenB vaccine</b></div><p class="pc-n">£129 <span>per dose</span></p><ul class="hrs"><li><span>Usual course</span><b>2 doses</b></li><li><span>Total for 2 doses</span><b>£258</b></li><li><span>Pharmacist consultation</span><b>Included</b></li></ul><div class="gl-a"><a href="tel:{TEL}">{ic('phone',16)} {PHONE}</a><a href="{GMAPS}" rel="noopener">{ic('pin',16)} Directions</a></div></div>'''
    main = f'''<p class="big">Meningitis B (MenB) is rare, but it can become life-threatening within hours. Vaccination is the best way to lower the risk, and you can have it privately at our pharmacy on Burnham High Street if you do not qualify for it free on the NHS.</p>
<h2>What is meningitis B?</h2><p>MenB is an infection caused by group B meningococcal bacteria. It can cause meningitis (swelling of the lining around the brain and spinal cord) and septicaemia (blood poisoning). It is now the most common cause of meningococcal disease in the UK. Around 1 in 10 people who get it die, and some survivors are left with hearing loss, brain damage or lost limbs.</p>
<h2>Who should consider a private MenB vaccine?</h2>{ul(['Teenagers and young adults who are not eligible for the free NHS vaccine','Students starting or returning to university, or living in shared accommodation','Parents of older children who were not offered MenB as babies. The NHS baby programme only began in 2015','Adults who would like protection for themselves'])}
<p>Booking for a child? Please call us first on <a href="tel:{TEL}">{PHONE}</a> so we can check their age and vaccination history.</p>
<div class="nhsbox"><h2>Check first: could you have it free on the NHS?</h2><p>We would rather you did not pay for a vaccine you can have for nothing. In England, MenB is free for:</p>{ul(['<b>Babies</b>, at 8 weeks, 12 weeks and 1 year. Missed doses can be given up to the age of 2, through your GP','<b>Anyone born between 1 September 2007 and 31 August 2008</b>','<b>First-time undergraduates who started university in autumn 2026</b>, and some residential college students, if born on or after 21 July 2001','<b>Some people with certain health conditions, or at higher risk of gonorrhoea</b>, through their GP, specialist or sexual health clinic'])}
<p>The offer for young people is temporary. First doses must be given by <b>12 February 2027</b> and second doses by <b>31 March 2027</b>. <a href="{finder}" rel="noopener">Find a pharmacy giving the free NHS MenB vaccine</a>.</p></div>
<h2>MenB vaccine price</h2><p>The private MenB vaccine costs <b>£129 per dose</b>. Most people need two doses, so a full course is usually <b>£258</b>. Your pharmacist will confirm how many doses you need before you pay for anything.</p>
<h2>Doses and timing</h2>{ul(['Usually two doses for anyone aged 2 or over, given at least one month apart. The exact gap depends on the vaccine used','Protection builds about two weeks after the second dose, so book early if you are getting ready for university','Both doses need to be the same brand. If you have already had a dose elsewhere, please bring your record','It can usually be given at the same visit as other vaccines, such as MenACWY'])}
<h2>MenB or MenACWY: what is the difference?</h2><p>They protect against different types of the same bacteria, and one does not replace the other. Many teenagers have had MenACWY at school but have never had MenB.</p>
<div class="tblw"><table class="cmp"><thead><tr><th scope="col"><span class="vh">Feature</span></th><th scope="col">MenB</th><th scope="col">MenACWY</th></tr></thead><tbody>
<tr><th scope="row">Protects against</th><td>Most group B strains</td><td>Groups A, C, W and Y</td></tr>
<tr><th scope="row">Usual course</th><td>2 doses</td><td>1 dose</td></tr>
<tr><th scope="row">Offered at school</th><td>No</td><td>Yes, around Year 9</td></tr>
<tr><th scope="row">Needed for Hajj and Umrah</th><td>No</td><td>Yes, with a certificate</td></tr>
<tr><th scope="row">Our private price</th><td>£129 per dose</td><td><a href="/meningitis-acwy-vaccine/">£60</a></td></tr></tbody></table></div>
<h2>Possible side effects</h2><p>The most common are a sore, red or swollen arm, headache, feeling sick, aching muscles or joints and feeling generally unwell. Young children often get a high temperature. These usually pass within a day or two. Serious allergic reactions are very rare, and our team is trained to treat them.</p>
<div class="note warn">{ic('heart',20)}<p><b>Know the signs of meningitis and septicaemia.</b> Symptoms include a high temperature, severe headache, stiff neck, dislike of bright light, vomiting, confusion, drowsiness, cold hands and feet, fast breathing, blotchy skin, seizures, or a rash that does not fade when you press a glass against it. <b>Do not wait for a rash. Call 999 or go to A&amp;E straight away.</b> No vaccine covers every cause, so act on symptoms even if you have been vaccinated.</p></div>
<h2>Your appointment</h2><ol class="olist"><li><b>Book online or call us.</b> Tell us it is for the MenB vaccine.</li><li><b>Talk to the pharmacist.</b> We check your medical history, allergies and past vaccines, and whether you could have it free.</li><li><b>Have your first dose,</b> if it is right for you, in our private consultation room.</li><li><b>Book your second dose</b> before you leave.</li></ol>
<h2>MenB vaccine near Slough, Maidenhead and Windsor</h2><p>We are at {STREET}, {TOWN} {PC}, a short trip from Slough, Maidenhead, Windsor, Taplow, Farnham Royal and Cippenham. <a href="/booking/">Book online</a> or call {PHONE}.</p>
<p class="sm">Sources: <a href="https://www.nhs.uk/vaccinations/menb-vaccine/" rel="noopener">NHS: MenB vaccine</a> and <a href="https://www.gov.uk/government/news/young-people-urged-to-get-free-menb-jab-as-deadline-extended" rel="noopener">GOV.UK: MenB offer for young people</a>. Written by the Burnham Health Pharmacy team, December 2026.</p>'''
    faqs = [('How much does the MenB vaccine cost privately?', 'It costs £129 per dose at Burnham Health Pharmacy. Most people need two doses, which comes to £258. See all our <a href="/prices/">prices</a>.'),
            ('Can adults have the MenB vaccine?', 'Yes, adults can have it privately if it is suitable for them. There is little research in people over 50, so your pharmacist will talk through whether it is worthwhile for you.'),
            ('I had a meningitis vaccine at school. Am I protected against MenB?', 'Probably not. The school vaccine is MenACWY, which does not cover group B. MenB is a separate vaccine.'),
            ('How long does MenB protection last?', 'Evidence suggests at least 5 years after a two-dose course in teenagers. Your pharmacist can tell you whether a booster is worth considering.'),
            ('Does the MenB vaccine protect against all meningitis?', 'No. It protects against most strains of group B only. Other bacteria and viruses also cause meningitis, so always act on symptoms.'),
            ('Can the MenB vaccine give me meningitis?', 'No. It contains no live bacteria, so it cannot cause the infection.'),
            ('Where can I get a private MenB vaccine near Slough, Maidenhead or Windsor?', f'At Burnham Health Pharmacy, {STREET}, {TOWN} {PC}. Book online or call {PHONE}.')]
    fq, fsch = faq_html(faqs, 'MenB vaccine questions')
    more = [card('Meningitis ACWY', 'For Hajj and Umrah, students and travel to the meningitis belt.', '/meningitis-acwy-vaccine/', 'Private', 'syringe'),
            card('HPV vaccine', 'For adults who missed the school programme.', '/human-papillomavirus-vaccine/', 'Private', 'syringe'),
            card('All private services', 'See every private vaccine and clinic we offer.', '/private-services/', 'Private', 'cross')]
    body = hero('PRIVATE VACCINATION · BURNHAM', 'MenB vaccine in Burnham', 'Private meningitis B vaccination for people who cannot have it free on the NHS. £129 per dose, with a pharmacist consultation included.', ('Book MenB vaccine', '/booking/'), side=side, chips=['£129 per dose', 'Pharmacist consultation', 'Near Slough, Maidenhead &amp; Windsor']) + \
        body_with_side(main, aside(related_posts(['meningitis-acwy-vaccine-uk-for-students-and-travellers-tips']))) + fq + sec('Other vaccines', grid(more), cls='alt') + cta_band('Book your MenB vaccine', 'Book online or call us and we will find a time that suits you.')
    title = 'MenB Vaccine Burnham, near Slough | Private Meningitis B £129'
    meta = 'Private MenB (meningitis B) vaccine at Burnham Health Pharmacy, near Slough, Maidenhead and Windsor. £129 per dose. Check NHS eligibility and book.'
    web = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": title, "url": SITE + path, "datePublished": "2026-12-30", "about": {"@type": "MedicalTherapy", "name": "Meningitis B (MenB) vaccine"}, "publisher": {"@id": SITE + "/#pharmacy"}}
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Private MenB (meningitis B) vaccination", "serviceType": "Vaccination", "url": SITE + path,
           "provider": {"@type": "Pharmacy", "@id": SITE + "/#pharmacy", "name": NAME, "telephone": TEL, "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": TOWN, "postalCode": PC, "addressCountry": "GB"}},
           "areaServed": ["Burnham", "Slough", "Maidenhead", "Windsor"], "offers": {"@type": "Offer", "price": "129.00", "priceCurrency": "GBP", "description": "Price per dose", "url": SITE + path}}
    page(path, title, meta, body, schema=[web, svc, fsch], crumbs=[('Private services', '/private-services/'), ('MenB vaccine', None)])
menb_page()

# ================= CONDITION PAGES =================
for c in CONDITIONS:
    S('/' + c['slug'] + '/')
    main = f'''<p class="big">{c['intro']}</p>
<h2>Symptoms</h2>{ul(c['signs'])}
<h2>How Pharmacy First works for {c['name'].lower()}</h2><p>You can walk in, book online or be referred by your GP practice or NHS 111. Our pharmacist will speak with you in our private consultation room, ask about your symptoms and medical history and, where needed, carry out a quick examination.</p><p>If treatment is clinically appropriate, we can supply it on the NHS, including antibiotics or antivirals where needed. If you normally get free prescriptions, the treatment is free. Otherwise the standard NHS prescription charge applies. If you need to see a GP, we will tell you and help arrange it.</p>
<p><b>Who is eligible:</b> {c['ages']}.</p>
<div class="note warn">{ic('heart',20)}<p><b>When to get urgent help.</b> {c['urgent']} Call NHS 111 or 999 in an emergency.</p></div>'''
    fq, fsch = faq_html([('Do I need an appointment?', 'No. You can walk in during opening hours, or book online to reduce waiting.'), ('Is it free?', 'The consultation is free. Any medicine supplied is free if you normally get free NHS prescriptions; otherwise the standard prescription charge applies.')])
    body = hero('NHS PHARMACY FIRST · ' + c['ages'].upper(), esc(c['name']) + ' treatment in Burnham', 'Assessment and, where clinically appropriate, NHS treatment from our pharmacists. No GP appointment needed.', ('Book or walk in', '/booking/'), chips=['Free NHS consultation', 'Private consultation room', 'Walk-ins welcome']) + \
        body_with_side(main, aside(related_posts((['winter-bugs-pharmacy-first-burnham-slough'] if c['slug'] in ('sinusitis', 'sore-throat', 'earache') else []) + c['related']))) + fq + sec('Other Pharmacy First conditions', '<div class="conds wide">' + ''.join(f'<a class="cond" href="/{x["slug"]}/"><b>{x["name"]}</b><span>{x["ages"]}</span></a>' for x in CONDITIONS if x is not c) + '</div>', cls='alt') + cta_band()
    sch = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": c['title'], "about": {"@type": "MedicalCondition", "name": c['name']}, "lastReviewed": B.REVIEWED, "reviewedBy": {"@type": "Person", "name": SUPT}}
    page('/' + c['slug'] + '/', c['title'], c['meta'], body, schema=[sch, fsch], crumbs=[('NHS Pharmacy First', '/pharmacy-first/'), (esc(c['name']), None)])

# ================= SERVICE PAGES =================
def simple(path, title, meta, kicker, h1, sub, main, faqs=None, crumbs=None, cta=('Book online', '/booking/'), chips=None, extra='', side_extra='', schema=None):
    S(path)
    fq, fsch = faq_html(faqs) if faqs else ('', None)
    body = hero(kicker, h1, sub, cta, chips=chips) + body_with_side(main, aside(side_extra)) + extra + fq + cta_band()
    sch = [x for x in [schema, fsch] if x]
    page(path, title, meta, body, schema=sch, crumbs=crumbs or [(h1, None)])

# Pharmacy First hub
simple('/pharmacy-first/', 'NHS Pharmacy First Burnham | Treatment Without a GP Appointment',
 'NHS Pharmacy First at Burnham Health Pharmacy: treatment for sinusitis, sore throat, earache, infected insect bites, impetigo, shingles and UTIs. Walk in or book.',
 'NHS SERVICE', 'NHS Pharmacy First in Burnham', 'Get assessed and treated for seven common conditions by our pharmacists, without waiting for a GP appointment.',
 '<p class="big">Pharmacy First is an NHS service that lets community pharmacists assess and treat seven common conditions. Where clinically appropriate, we can supply prescription-only medicines such as antibiotics and antivirals.</p>'
 '<h2>Conditions we can treat</h2><div class="conds wide">' + ''.join(f'<a class="cond" href="/{c["slug"]}/"><b>{c["name"]}</b><span>{c["ages"]}</span></a>' for c in CONDITIONS) + '</div>'
 '<h2>How it works</h2><ol class="olist"><li>Walk in, book online, or get referred by your GP surgery or NHS 111.</li><li>Speak to a pharmacist in our private consultation room.</li><li>If treatment is appropriate, we supply it there and then. If not, we advise you or refer you on.</li><li>We update your GP record so your doctor knows what was supplied.</li></ol>'
 '<h2>What does it cost?</h2><p>The consultation is free. If you normally get free NHS prescriptions, your treatment is free too. Otherwise you pay the standard NHS prescription charge.</p>'
 '<p>We can also help with minor illnesses that are not part of Pharmacy First, with advice and over-the-counter treatments.</p>',
 faqs=[('Can I just walk in?', 'Yes. Walk-ins are welcome during opening hours. Booking online can reduce your wait.'), ('Can children use Pharmacy First?', 'Yes, for some conditions. Earache is for ages 1 to 17, impetigo and infected insect bites from age 1, and sore throat from age 5.')],
 crumbs=[('NHS Pharmacy First', None)], chips=['Free NHS service', 'No GP appointment', 'Walk-ins welcome'], side_extra=related_posts(['winter-bugs-pharmacy-first-burnham-slough']))

# NHS services hub
nhs_cards = [card('Pharmacy First', 'Seven common conditions treated by our pharmacists.', '/pharmacy-first/', 'NHS', 'cross'),
 card('Flu vaccination', 'Free NHS flu jabs for eligible adults every autumn.', '/flu-vaccination/', 'NHS', 'syringe'),
 card('Blood pressure check', 'Free check for adults aged 40 and over.', '/regular-blood-pressure-testing/', 'NHS', 'heart'),
 card('Contraception', 'Start or continue the contraceptive pill without seeing your GP.', '/oral-contraception/', 'NHS', 'pill'),
 card('Emergency contraception', 'Free, confidential emergency contraception.', '/emergency-contraception/', 'NHS', 'shield'),
 card('Prescriptions &amp; delivery', 'Nominate us, order repeats and get free delivery.', '/nominate-us/', 'NHS', 'rx')]
S('/nhs-services/')
page('/nhs-services/', 'NHS Services | Burnham Health Pharmacy', 'Free NHS services at Burnham Health Pharmacy: Pharmacy First, flu jabs, blood pressure checks, contraception and prescriptions.',
     hero('NHS SERVICES', 'NHS services in Burnham', 'Free NHS care from your local pharmacy, often without a GP appointment.', chips=['Free at the point of care', 'Private consultation room']) + sec('Our NHS services', grid(nhs_cards)) + cta_band(), crumbs=[('NHS services', None)])

# Private services hub
pv_cards = [card(v['short'], v['meta'].split('. ')[0] + '.', '/' + v['slug'] + '/', 'Private', 'syringe') for v in PRIVATE_VACCINES] + [card('MenB vaccine', 'Private meningitis B vaccination, £129 per dose.', '/menb-vaccine/', 'Private', 'syringe')] + \
 [card('Weight management', 'Pharmacist-led medical weight loss.', '/weight-loss-clinic/', 'Private', 'scale'), card('Travel clinic', 'All travel vaccines and malaria tablets.', '/travel-clinic-services/', 'Private', 'globe')]
S('/private-services/')
page('/private-services/', 'Private Services & Vaccinations | Burnham Health Pharmacy', 'Private vaccinations and clinics in Burnham: MenB, shingles, pneumonia, HPV, chickenpox, flu, weight management and travel.',
     hero('PRIVATE CLINIC', 'Private services &amp; vaccinations', 'Quick access to private vaccines and clinics, with a pharmacist consultation every time.', chips=['Same-week appointments', 'Clear prices at booking']) + sec('Private services', grid(pv_cards)) + cta_band(), crumbs=[('Private services', None)])

# Travel hub
tv_cards = [card(v['short'], v['meta'].split('. ')[0] + '.', '/' + v['slug'] + '/', 'Travel', 'syringe') for v in VACCINES] + [card('Anti-malaria tablets', 'The right malaria prevention for your destination.', '/anti-malaria-tablets/', 'Travel', 'pill'), card('Hajj &amp; Umrah vaccines', 'Meningitis ACWY certificate and pilgrimage advice.', '/hajj-umrah-vaccinations/', 'Travel', 'globe')]
fq, fsch = faq_html([('How early should I book?', 'Ideally 6 to 8 weeks before you travel, as some vaccines need more than one dose. If you are leaving sooner, still get in touch, we can often help.'), ('Is the travel consultation free?', 'Yes. Your travel consultation with our pharmacist is free. You only pay for any vaccines or malaria tablets you decide to have.'), ('What happens at a travel consultation?', 'We go through your itinerary, activities and medical history, recommend the vaccines and malaria tablets you need, and give most vaccines at the same appointment.'), ('Do you provide certificates?', 'Yes. We issue yellow fever certificates (ICVP) and vaccination certificates for Hajj and Umrah and other requirements.')])
S('/travel-clinic-services/')
page('/travel-clinic-services/', 'Travel Clinic Burnham | Travel Vaccinations near Slough, Maidenhead & Windsor',
     'Travel vaccinations and malaria tablets at Burnham Health Pharmacy, a registered Yellow Fever Centre near Slough, Maidenhead and Windsor. Book a travel consultation.',
     hero('TRAVEL CLINIC · YELLOW FEVER CENTRE', 'Travel vaccinations in Burnham', 'Expert travel health advice, every travel vaccine and malaria prevention tailored to your trip. Serving Slough, Maidenhead and Windsor.', ('Book a free travel consultation', '/booking/'), chips=['Free travel consultation', 'Registered Yellow Fever Centre', 'Same-week appointments', 'Certificates issued']) +
     sec('Travel vaccines', grid(tv_cards), intro='Choose a vaccine to learn more, or book a consultation and we will recommend exactly what you need.') +
     sec('Travel vaccinations by destination', '<p><a class="btn btn-g" href="/travel-vaccine-checker/">Use our travel vaccine checker</a></p><div class="chips">' + ''.join(f'<a class="chip on" href="/{d["slug"]}/">{d["country"]}</a>' for d in DESTINATIONS) + '<a class="chip on" href="/hajj-umrah-vaccinations/">Saudi Arabia (Hajj &amp; Umrah)</a></div>', cls='') +
     sec('How your travel appointment works', '<div class="grid g3"><div class="stepc"><b>1</b><h3>Book online</h3><p>Choose a travel consultation time that suits you.</p></div><div class="stepc"><b>2</b><h3>Consultation</h3><p>We check your itinerary and health, and recommend vaccines and malaria prevention.</p></div><div class="stepc"><b>3</b><h3>Vaccinated</h3><p>Most vaccines are given the same day, with a record and any certificates you need.</p></div></div>', cls='alt') + fq + cta_band(),
     schema=[fsch], crumbs=[('Travel clinic', None)])


BMI_TOOL = (
 '<h2 id="bmi">Check your BMI</h2>'
 '<p>Body mass index (BMI) is a quick way to see whether your weight is in a healthy range for your height. Enter your details below. Nothing you type leaves your device.</p>'
 '<div class="bmi" data-bmi><form class="bmi-f" novalidate>'
 '<div class="bmi-units" role="radiogroup" aria-label="Units"><label><input type="radio" name="u" value="m" checked> <span>Metric (cm, kg)</span></label><label><input type="radio" name="u" value="i"> <span>Imperial (ft, st)</span></label></div>'
 '<div class="bmi-grid">'
 '<fieldset class="bmi-m"><legend>Height</legend><label><input type="number" name="cm" inputmode="decimal" min="100" max="250" step="0.1" placeholder="170"><span>cm</span></label></fieldset>'
 '<fieldset class="bmi-m"><legend>Weight</legend><label><input type="number" name="kg" inputmode="decimal" min="30" max="300" step="0.1" placeholder="75"><span>kg</span></label></fieldset>'
 '<fieldset class="bmi-i" hidden><legend>Height</legend><label><input type="number" name="ft" inputmode="numeric" min="3" max="8" step="1" placeholder="5"><span>ft</span></label><label><input type="number" name="in" inputmode="decimal" min="0" max="11.9" step="0.1" placeholder="7"><span>in</span></label></fieldset>'
 '<fieldset class="bmi-i" hidden><legend>Weight</legend><label><input type="number" name="st" inputmode="numeric" min="4" max="47" step="1" placeholder="11"><span>st</span></label><label><input type="number" name="lb" inputmode="decimal" min="0" max="13.9" step="0.1" placeholder="8"><span>lb</span></label></fieldset>'
 '</div>'
 '<label class="bmi-eth"><input type="checkbox" name="eth"> <span>I have a South Asian, Chinese, other Asian, Middle Eastern, Black African or African-Caribbean family background</span></label>'
 '<button class="btn btn-g" type="submit">Calculate my BMI</button>'
 '<p class="bmi-err" role="alert" hidden></p>'
 '</form>'
 '<div class="bmi-out" aria-live="polite" hidden><div class="bmi-top"><div class="bmi-num"><b></b><span>BMI</span></div><div><h3 class="bmi-band"></h3><p class="bmi-msg"></p></div></div>'
 '<div class="bmi-bar" aria-hidden="true"><i class="z1"></i><i class="z2"></i><i class="z3"></i><i class="z4"></i><i class="z5"></i><span class="bmi-pin"></span></div>'
 '<div class="bmi-scale" aria-hidden="true"><span>Underweight</span><span>Healthy</span><span>Overweight</span><span>Obese</span><span>Severe</span></div>'
 '<div class="btns"><a class="btn btn-g" href="/booking/">Book a weight management consultation</a><a class="btn btn-o" href="tel:' + TEL + '">Call ' + PHONE + '</a></div></div></div>'
 '<div class="note">' + ic('shield', 20) + '<p>This checker is for adults aged 18 and over and is general information only. It uses the NHS adult BMI ranges: under 18.5 underweight, 18.5 to 24.9 healthy, 25 to 29.9 overweight, 30 to 39.9 obese, and 40 or above severely obese. If you have a South Asian, Chinese, other Asian, Middle Eastern, Black African or African-Caribbean family background, health risks start at a lower BMI, so NICE uses 23 for overweight and 27.5 for obesity. BMI does not account for muscle, age or body shape, and it is not suitable in pregnancy or for children. Your BMI alone does not decide whether weight loss treatment is right for you: our pharmacist will measure you and assess your health at your consultation. Measuring your waist helps too: it should usually be less than half your height.</p></div>'
)

# Weight
simple('/weight-loss-clinic/', 'Weight Loss Clinic Burnham | Medical Weight Management near Slough',
 'Pharmacist-led weight management in Burnham. Face-to-face consultations, regular check-ins and medical treatment where clinically appropriate.',
 'WEIGHT MANAGEMENT', 'Weight loss clinic in Burnham', 'A supportive, face-to-face programme led by our pharmacists, with medical treatment where clinically appropriate.',
 '<p class="big">Losing weight is hard, and you do not have to do it alone. Our weight management service combines regular in-person check-ins with practical advice on food, activity and habits, and prescription treatment if it is clinically appropriate for you.</p>'
 + BMI_TOOL +
 '<h2>How the programme works</h2><ol class="olist"><li><b>Consultation.</b> We measure your weight, BMI and blood pressure, and talk through your health, medicines and goals.</li><li><b>Personal plan.</b> We agree a realistic plan, and discuss whether medical treatment such as weight loss injections is suitable.</li><li><b>Regular reviews.</b> Face-to-face check-ins to track progress, manage side effects and adjust your plan.</li></ol>'
 '<h2>Who is it for?</h2>' + ul(['Adults with a BMI of 30 or above, or 27 and above with a weight-related condition such as type 2 diabetes or high blood pressure, for medical treatment', 'Anyone who wants structured support to lose weight safely']) +
 '<div class="note">' + ic('shield', 20) + '<p>Prescription treatment is only supplied after a full assessment and where it is safe and clinically appropriate. It is not suitable for everyone.</p></div>',
 faqs=[('Is this an online service?', 'No. You see our pharmacists in person in Burnham, which means proper checks and real support.'), ('Does my BMI mean I can have weight loss injections?', 'Not on its own. BMI is one part of the picture. Whether any medical treatment is suitable depends on a full assessment of your health, medicines and history at your consultation, and some people are not suitable whatever their BMI.'), ('How much does it cost?', 'Costs depend on your plan and any treatment. We explain all costs at your first consultation.')],
 crumbs=[('Weight management', None)], chips=['Face-to-face', 'Pharmacist-led', 'Regular check-ins'], side_extra=related_posts(['how-do-weight-loss-injections-work', 'weight-loss-injection-side-effects-and-how-to-manage-them', 'weight-loss-clinic-uk-what-to-expect-at-your-first-consultation', 'medical-weight-management']))

# BP
simple('/regular-blood-pressure-testing/', 'Free Blood Pressure Check Burnham | NHS Blood Pressure Testing',
 'Free NHS blood pressure checks for adults aged 40 and over at Burnham Health Pharmacy. Walk in, no appointment needed.',
 'NHS SERVICE · AGES 40+', 'Free blood pressure checks', 'High blood pressure rarely has symptoms. A quick check in our pharmacy could protect your heart.',
 '<p class="big">High blood pressure increases your risk of heart attack and stroke, and many people do not know they have it. If you are 40 or over and have not had a check recently, we can measure it for free.</p><h2>What happens</h2><ol class="olist"><li>A short, private check in our consultation room.</li><li>We explain your reading.</li><li>If it is high, we may offer 24-hour ambulatory monitoring and share results with your GP.</li></ol>',
 faqs=[('Do I need to book?', 'No, just walk in. Booking is also available.')], crumbs=[('Blood pressure check', None)], chips=['Free on the NHS', 'Takes 10 minutes'])

# Contraception
simple('/oral-contraception/', 'Contraceptive Pill from a Pharmacy | NHS Contraception Service Burnham',
 'Start or continue the contraceptive pill at Burnham Health Pharmacy through the NHS Pharmacy Contraception Service. No GP appointment needed.',
 'NHS SERVICE', 'Contraceptive pill service', 'Start or continue your oral contraception with our pharmacists, free on the NHS.',
 '<p class="big">Through the NHS Pharmacy Contraception Service, our pharmacists can start you on the contraceptive pill or provide your ongoing supply, without a GP appointment.</p><h2>What to expect</h2>' + ul(['A private consultation about your health and preferences', 'A blood pressure check, and your height and weight', 'A supply of the pill if it is suitable, with your GP record updated']),
 faqs=[('Is it free?', 'Yes, NHS contraception is free.')], crumbs=[('Contraception', None)], chips=['Free on the NHS', 'Confidential'])
simple('/emergency-contraception/', 'Emergency Contraception Burnham | Morning After Pill',
 'Confidential emergency contraception (morning after pill) at Burnham Health Pharmacy. Free on the NHS from pharmacies in England.',
 'NHS SERVICE · CONFIDENTIAL', 'Emergency contraception', 'Fast, confidential help from our pharmacists. The sooner you take it, the better it works.',
 '<p class="big">Emergency contraception can prevent pregnancy after unprotected sex or if your usual contraception has failed. Come in and speak to a pharmacist in private. It is free from pharmacies in England.</p><h2>How soon do I need it?</h2><p>The emergency pill can be taken up to 3 or 5 days after unprotected sex depending on the type, but it is more effective the sooner it is taken. An emergency IUD, fitted by a sexual health clinic or GP, is the most effective option.</p>',
 crumbs=[('Emergency contraception', None)], chips=['Free', 'Confidential', 'No appointment'], side_extra=related_posts(['emergency-contraception-uk-what-you-need-to-know']))

# Walk-in
simple('/walk-in-services/', 'Walk-in Pharmacy Services Burnham | No Appointment Needed',
 'Walk-in services at Burnham Health Pharmacy: Pharmacy First, blood pressure checks, flu jabs in season and health advice. No appointment needed.',
 'WALK-IN', 'Walk-in services', 'Pop in during opening hours, no appointment needed.',
 '<p class="big">Many of our services are available without an appointment. Just walk in and ask at the counter.</p>' + ul(['NHS Pharmacy First consultations', 'Blood pressure checks', 'Flu vaccinations in season, when a vaccinator is available', 'Emergency contraception', 'Health advice and minor illness help']) +
 '<p>For travel vaccinations, private vaccines and weight management, please <a href="/booking/">book online</a> so we can set aside time with the right clinician.</p>', crumbs=[('Walk-in services', None)])

# Malaria, Hajj
simple('/anti-malaria-tablets/', 'Anti-Malaria Tablets Burnham | Malaria Prevention Travel Clinic',
 'Get the right anti-malaria tablets for your trip at Burnham Health Pharmacy travel clinic. Pharmacist consultation and advice. Book online.',
 'TRAVEL CLINIC', 'Anti-malaria tablets', 'Malaria is serious but preventable. We will recommend the right tablets for your destination and health.',
 '<p class="big">Malaria is spread by mosquitoes in many parts of Africa, Asia, and Central and South America. There is no vaccine for most travellers, so preventing bites and taking the right tablets is essential.</p><h2>Choosing the right tablets</h2><p>There are several options, which differ in when you start them, how often you take them, side effects and cost. Our pharmacist will recommend the most suitable one based on your destination, length of trip, medical history and other medicines.</p><h2>Bite prevention</h2>' + ul(['Use an insect repellent containing DEET', 'Cover up at dusk and dawn', 'Sleep under a treated mosquito net if your room is not screened']) + '<div class="note warn">' + ic('heart', 20) + '<p>If you develop a fever during or up to a year after travel to a malaria area, seek medical help urgently and say where you have been.</p></div>',
 crumbs=[('Travel clinic', '/travel-clinic-services/'), ('Anti-malaria tablets', None)], side_extra=related_posts(['complete-guide-to-anti-malaria-tablets', 'anti-malaria-medication-travel-safety']))
simple('/hajj-umrah-vaccinations/', 'Hajj & Umrah Vaccinations Burnham | Meningitis ACWY Certificate',
 'Hajj and Umrah vaccinations in Burnham, near Slough. Meningitis ACWY vaccine and certificate, plus travel health advice for pilgrims.',
 'TRAVEL CLINIC · PILGRIMAGE', 'Hajj &amp; Umrah vaccinations', 'Meningitis ACWY vaccination and certificate for your visa, plus advice to keep you well on pilgrimage.',
 '<p class="big">Saudi Arabia requires pilgrims to have the meningitis ACWY vaccine before Hajj or Umrah. We provide the vaccine and a certificate for your visa application.</p><h2>Recommended vaccines</h2>' + ul(['<a href="/meningitis-acwy-vaccine/">Meningitis ACWY</a> (required)', '<a href="/flu-vaccination/">Flu vaccine</a>', 'Routine boosters such as <a href="/diphtheria-tetanus-polio-dtp-vaccine/">diphtheria, tetanus and polio</a>', '<a href="/hepatitis-a-vaccine/">Hepatitis A</a> and <a href="/typhoid-vaccination/">typhoid</a> for some travellers']) + '<p>Requirements can change each season, so please check the latest Saudi rules for your trip and book at least 10 days before you travel.</p>',
 crumbs=[('Travel clinic', '/travel-clinic-services/'), ('Hajj &amp; Umrah', None)], side_extra=related_posts(['hajj-umrah-vaccines-uk-2026-guidelines']))

# Prescriptions
simple('/nominate-us/', 'Nominate Burnham Health Pharmacy | NHS Electronic Prescriptions',
 'Nominate Burnham Health Pharmacy for your NHS prescriptions. Your GP sends prescriptions straight to us. Free collection or delivery.',
 'PRESCRIPTIONS', 'Nominate us for your prescriptions', 'Your GP sends your NHS prescriptions straight to us. No paper, no chasing.',
 '<p class="big">Nominating a pharmacy means your GP surgery sends your prescriptions electronically to the pharmacy you choose. Choose Burnham Health Pharmacy and we will have your medicines ready, or deliver them to your door.</p>'
 '<h2>Three ways to nominate us</h2><ol class="olist"><li><b>In the NHS App:</b> go to Your health, then Your nominated pharmacy, and search for Burnham Health Pharmacy.</li><li><b>In store:</b> ask any of our team and we will set it up for you in a minute.</li><li><b>At your GP surgery:</b> tell reception you would like your prescriptions sent to Burnham Health Pharmacy.</li></ol>'
 '<h2>Why nominate us?</h2>' + ul(['Prescriptions ready when you arrive', 'Free local delivery', 'Text or call when your medicines are ready', 'A pharmacist who knows your medicines']) + '<p>You can change your nominated pharmacy at any time.</p>',
 faqs=[('Does it cost anything to nominate a pharmacy?', 'No. Nominating us is free and you can change it at any time.'), ('Do you deliver?', 'Yes, we offer free prescription delivery to local patients.')],
 crumbs=[('Nominate us', None)], cta=('Ask us to set it up', '/contact-us/'), chips=['Free', 'Takes 1 minute', 'Change anytime'])
simple('/repeat-prescriptions/', 'Repeat Prescriptions & Free Delivery | Burnham Health Pharmacy',
 'Order repeat prescriptions through the NHS App or your GP and collect from Burnham Health Pharmacy, or get free delivery to your door.',
 'PRESCRIPTIONS', 'Repeat prescriptions &amp; free delivery', 'Order your repeats, and collect them on the high street or have them delivered for free.',
 '<h2>How to order your repeat prescription</h2><ol class="olist"><li>Order through the NHS App, your GP surgery\'s online service, or directly with your surgery.</li><li>Make sure Burnham Health Pharmacy is your <a href="/nominate-us/">nominated pharmacy</a>.</li><li>We prepare your medicines and let you know when they are ready.</li></ol>'
 '<h2 id="delivery">Free prescription delivery</h2><p>Can\'t get to us? We offer free delivery of NHS prescriptions to local patients in Burnham and the surrounding area. Call us on ' + PHONE + ' to set it up.</p>',
 crumbs=[('Repeat prescriptions', None)], cta=('Call to set up delivery', 'tel:' + TEL), chips=['Free delivery', 'Ready when you arrive'], side_extra=related_posts(['how-to-safely-store-and-use-your-prescription-medicines']))

# About, FAQs, Contact, Privacy, Complaints, Thank-you
simple('/about-us/', 'About Us | Burnham Health Pharmacy', 'Burnham Health Pharmacy is an independent, pharmacist-led pharmacy and travel clinic on Burnham High Street, serving Burnham, Slough, Maidenhead and Windsor.',
 'ABOUT US', 'Your independent pharmacy on Burnham High Street', 'A pharmacist-led team providing NHS care, travel health and private clinics to our community.',
 f'<p class="big">Burnham Health Pharmacy is an independent community pharmacy at {STREET}, {TOWN}. We look after local families with NHS prescriptions and Pharmacy First, and run a travel clinic, registered Yellow Fever Centre, weight management service and private clinics.</p>'
 f'<figure class="shopfig"><picture><source srcset="/assets/shopfront.webp" type="image/webp"><img src="/assets/shopfront.jpg" width="1086" height="825" alt="Burnham Health Pharmacy shopfront at {STREET}, {TOWN}"></picture><figcaption>Our pharmacy at {STREET}, {TOWN}.</figcaption></figure>'
 f'<h2>Our team</h2><p>Our Superintendent Pharmacist is {SUPT} (GPhC registration <a href="https://www.pharmacyregulation.org/registers" rel="noopener">{SUPT_GPHC}</a>, which you can check on the GPhC register). Our pharmacists and trained clinicians are here to give you time, clear advice and care you can trust.</p><h2>Our promise</h2>' + ul(['Time to talk, in a private consultation room', 'Clear, honest advice and prices', 'Care that follows UK clinical guidance', 'A team that knows you by name']),
 crumbs=[('About us', None)])
allfaq = [('Do I need an appointment?', 'Travel, weight management and private vaccines are by appointment. Pharmacy First, blood pressure checks and emergency contraception are walk-in.'), ('How do I book?', 'Use our <a href="/booking/">online booking</a> to request a time, or call ' + PHONE + '.'), ('How do I cancel or change my booking?', 'Please call us on ' + PHONE + ' and we will change it for you.'), ('Do you deliver prescriptions?', 'Yes, free local delivery for NHS prescriptions.'), ('Where can I park?', 'Please call us for the latest parking advice near Burnham High Street.'), ('Are you a Yellow Fever Centre?', 'Yes, we are registered with NaTHNaC.')]
S('/faqs/'); fq, fsch = faq_html(allfaq, 'Your questions answered')
page('/faqs/', 'FAQs | Burnham Health Pharmacy', 'Answers to common questions about booking, prescriptions, delivery, travel vaccinations and NHS services at Burnham Health Pharmacy.', hero('HELP', 'Frequently asked questions', 'Quick answers about booking, prescriptions and our services.') + fq + cta_band(), schema=[fsch], crumbs=[('FAQs', None)])
S('/contact-us/')
page('/contact-us/', 'Contact Us | Burnham Health Pharmacy, 30 High Street, Burnham SL1 7JP', 'Contact Burnham Health Pharmacy: 30 High Street, Burnham SL1 7JP. Call 01628 603 170 or email us. Opening hours and directions.',
     hero('CONTACT', 'Contact us', 'Call, email or pop in. We are on Burnham High Street.', ('Book online', '/booking/')) +
     f'''<section class="sec"><div class="wrap grid g3"><a class="card" href="tel:{TEL}"><span class="ci">{ic('phone',24)}</span><h3>Call us</h3><p>{PHONE}</p></a><a class="card" href="mailto:{EMAIL}"><span class="ci">{ic('mail',24)}</span><h3>Email us</h3><p>{EMAIL}</p><p class="sm">Please do not email urgent or personal medical information.</p></a><a class="card" href="{GMAPS}" rel="noopener"><span class="ci">{ic('pin',24)}</span><h3>Visit us</h3><p>{STREET}, {TOWN}, {PC}</p></a></div></section>''' + map_block('Opening hours &amp; directions'), crumbs=[('Contact us', None)])
simple('/privacy-policy/', 'Privacy Policy | Burnham Health Pharmacy', 'How Burnham Health Pharmacy collects, uses and protects your personal information.',
 'POLICY', 'Privacy policy', 'How we look after your information.',
 f'<p>Burnham Health Pharmacy is the data controller for personal information we hold about you. We collect information to provide NHS and private healthcare services, manage appointments and meet our legal duties.</p><h2>What we collect</h2>' + ul(['Contact details you give us when you book or contact us', 'Health information needed to provide safe care', 'Records of services and medicines supplied']) +
 '<h2>Online booking</h2><p>Our online booking is provided by a third-party booking service, which processes your name, contact details and appointment on our behalf and sends your confirmation emails.</p><h2>Website and cookies</h2><p>We use Google Analytics to understand how many people visit our website and which pages are useful, so we can improve it. Google Analytics only runs if you choose <b>Accept</b> on our cookie message. It sets cookies (named _ga) that keep a random ID for up to 2 years, and it records the pages you view, roughly where you are (town or region) and the type of device you use. It does not tell us who you are, and we never send it your name, contact details or health information. We do not use advertising cookies.</p><p>If you choose <b>Reject</b>, no analytics cookies are set. You can change your choice at any time using the <a href="#" data-cookie-settings>Cookie settings</a> link at the bottom of every page. We store your choice in your browser so we do not ask again on every page. Google Maps is only loaded if you choose to show the map, and Google may set its own cookies when it loads.</p>'
 f'<h2>Your rights</h2><p>You can ask for a copy of your information, or ask us to correct it. Contact us at {EMAIL} or {PHONE}. You can also complain to the Information Commissioner\'s Office (ico.org.uk).</p><h2>Data protection registration</h2><p>Burnham Health Pharmacy is registered with the Information Commissioner\'s Office (ICO), registration number ZA849666.</p>',
 crumbs=[('Privacy policy', None)])
simple('/complaints/', 'Complaints & Feedback | Burnham Health Pharmacy', 'How to give feedback or make a complaint to Burnham Health Pharmacy.',
 'FEEDBACK', 'Complaints &amp; feedback', 'We want to hear about your experience, good or bad.',
 f'<p>If you are unhappy with any part of our service, please speak to the pharmacist on duty or contact us on {PHONE} or {EMAIL}. We aim to acknowledge complaints within 3 working days.</p><p>If you are not satisfied with our response about an NHS service, you can contact NHS England. You can also raise concerns with the General Pharmaceutical Council.</p>',
 crumbs=[('Complaints', None)])
page('/thank-you/', 'Thank You | Burnham Health Pharmacy', 'Thank you for contacting Burnham Health Pharmacy.', hero('THANK YOU', 'Thank you', 'We have received your request and will be in touch soon.', ('Back to homepage', '/')), noindex=True, crumbs=[('Thank you', None)])


# ================= DESTINATION PAGES =================
def vlink(slug): v = VBY[slug]; return f'<a href="/{slug}/">{v["short"]}</a>'
for d in DESTINATIONS:
    c = d['country']; path = '/' + d['slug'] + '/'
    main = f'<p class="big">{d["intro"]}</p><h2>Vaccines usually recommended for {c}</h2>' + ul([vlink(x) for x in d['vacc']]) + \
        f'<h2>Vaccines to consider for some travellers</h2><p>Depending on how long you are staying, where you are going and what you will be doing:</p>' + ul([vlink(x) for x in d['consider']]) + \
        f'<h2>Malaria</h2><p>{d["malaria"]} See <a href="/anti-malaria-tablets/">anti-malaria tablets</a>.</p><h2>Yellow fever certificate</h2><p>{d["yf"]}</p>' + \
        f'<h2>When to book</h2><p>Ideally 6 to 8 weeks before you fly to {c}, so any courses can be completed. Leaving sooner? Contact us anyway, as we can often still help.</p>' + \
        f'<h2>Travel clinic for {c} near Slough, Maidenhead and Windsor</h2><p>We see many travellers to {c} from Burnham, Slough, Maidenhead and Windsor. In one consultation our pharmacist checks your itinerary and health, recommends exactly what you need and gives most vaccines the same day.</p>' + \
        f'<div class="note">{ic("shield",20)}<p>This is a general guide. Advice can change and depends on your health and plans. Your pharmacist will check the latest UK travel health guidance for {c} at your appointment.</p></div>'
    fq, fsch = faq_html([(f'What vaccinations do I need for {c}?', f'Most travellers to {c} are advised to have ' + ', '.join(VBY[x]['short'] for x in d['vacc']) + '. Others may be advised depending on your trip. We confirm this at your consultation.'),
                         (f'Do I need a yellow fever certificate for {c}?', d['yf']),
                         (f'Do I need malaria tablets for {c}?', d['malaria'])])
    S(path)
    body = hero(f'TRAVEL CLINIC · {c.upper()}', f'Travel vaccinations for {c}', f'Vaccines, malaria advice and certificates for your trip to {c}, from our travel clinic in Burnham near Slough, Maidenhead and Windsor.', ('Book a free travel consultation', '/booking/'), chips=['Free travel consultation', 'Registered Yellow Fever Centre', 'Same-week appointments']) + \
        body_with_side(main, aside()) + fq + cta_band()
    page(path, f'{c} Travel Vaccinations | Travel Clinic near Slough & Maidenhead', f'Which vaccines do you need for {c}? Travel vaccinations, malaria advice and yellow fever certificates at Burnham Health Pharmacy, near Slough, Maidenhead and Windsor.', body, schema=[fsch], crumbs=[('Travel clinic', '/travel-clinic-services/'), (c, None)])

# ================= GOOGLE ADS LANDING PAGE (no medicine names, noindex) =================
ads_main = ('<section class="sec"><div class="wrap"><div class="grid g3">'
 '<div class="stepc"><b>1</b><h3>Book your appointment</h3><p>Choose a time online. Most appointments are available within the week.</p></div>'
 '<div class="stepc"><b>2</b><h3>Free travel health consultation</h3><p>Our pharmacist reviews your destinations, dates, activities and medical history, and explains what protection you need for your trip.</p></div>'
 '<div class="stepc"><b>3</b><h3>Leave prepared</h3><p>Any treatment that is clinically appropriate can usually be given at the same visit, with written records and advice to keep you well abroad.</p></div></div></div></section>'
 '<section class="sec alt"><div class="wrap twocol"><div class="prose"><h2>Why travellers choose us</h2>'
 + ul(['Pharmacist-led travel health consultations on Burnham High Street', 'Convenient for Slough, Maidenhead, Windsor, Taplow and Farnham Royal', 'Same-week and short-notice appointments', 'Advice for holidays, visiting family, business trips, pilgrimages and gap years', 'Private consultation room and friendly local team'])
 + '<h2>Before your appointment</h2><p>Have your destinations and travel dates ready, and bring any previous travel health records. Ideally book 6 to 8 weeks before you travel, but contact us even if you leave sooner.</p></div>' + aside() + '</div></section>')
fq, _ = faq_html([('How long does the appointment take?', 'Usually around 20 to 30 minutes, depending on your trip.'), ('Is the consultation free?', 'Yes. Your travel health consultation is free. You only pay for anything you choose to have, and your pharmacist explains the price first.'), ('Is this an NHS service?', 'Our travel health service is private. Some travel advice is also available from your GP.')])
page('/travel-health-appointment/', 'Travel Health Appointment Burnham | Near Slough, Maidenhead & Windsor', 'Book a pharmacist-led travel health consultation in Burnham, near Slough, Maidenhead and Windsor. Same-week appointments.',
     hero('TRAVEL HEALTH CLINIC · BURNHAM', 'Travelling soon? Book your free travel health consultation', 'A free, private consultation with our pharmacist to get you ready for your trip. Near Slough, Maidenhead and Windsor.', ('Book your free consultation', '/booking/'), chips=['Free consultation', 'Same-week appointments', 'Pharmacist-led', 'Private consultation room']) + ads_main + fq + cta_band('Book your free travel health consultation'),
     noindex=True, minimal=True)



# ================= HAJJ & UMRAH ADS LANDING PAGE (no medicine names, noindex) =================
hajj_main = ('<section class="sec"><div class="wrap"><div class="grid g3">'
 '<div class="stepc"><b>1</b><h3>Book early</h3><p>Book at least 2 to 3 weeks before you travel, so your paperwork is ready in good time for your visa.</p></div>'
 '<div class="stepc"><b>2</b><h3>Free pilgrimage health consultation</h3><p>Our pharmacist checks the current Saudi entry requirements, your health and your travel plans, and explains what you need.</p></div>'
 '<div class="stepc"><b>3</b><h3>Leave with your documents</h3><p>Anything clinically appropriate can usually be given at the same visit, with the signed health documents you need for your visa application.</p></div></div></div></section>'
 '<section class="sec alt"><div class="wrap twocol"><div class="prose"><h2>Why pilgrims choose us</h2>'
 + ul(['Pharmacist-led appointments on Burnham High Street', 'Convenient for Slough, Maidenhead, Windsor and surrounding areas', 'Same-week appointments, including for groups and families', 'Advice on staying well in the heat and crowds of Makkah and Madinah', 'Private consultation room and friendly local team'])
 + '<h2>Travelling as a group or family?</h2><p>Call us on ' + PHONE + ' and we can book back-to-back appointments so everyone is seen together.</p></div>' + aside() + '</div></section>')
fqh, _ = faq_html([('When should I book?', 'At least 2 to 3 weeks before you travel, and earlier during the busy Hajj season.'), ('What should I bring?', 'Your passport details, travel dates and any previous travel health records.'), ('Is the consultation free?', 'Yes. Your consultation with our pharmacist is free. You only pay for anything you choose to have, and the price is always explained first.')])
page('/hajj-umrah-appointment/', 'Hajj & Umrah Travel Health Appointment | Burnham, near Slough', 'Book a Hajj or Umrah travel health appointment with our pharmacist in Burnham, near Slough, Maidenhead and Windsor. Same-week appointments.',
     hero('HAJJ &amp; UMRAH 2027 · BURNHAM', 'Hajj &amp; Umrah travel health appointments', 'Get ready for your pilgrimage with a free, private consultation with our pharmacist. Near Slough, Maidenhead and Windsor.', ('Book your free consultation', '/booking/'), chips=['Free consultation', 'Same-week appointments', 'Families and groups welcome', 'Pharmacist-led']) + hajj_main + fqh + cta_band('Book your Hajj or Umrah appointment'),
     noindex=True, minimal=True)

# ================= AREA PAGES =================
AREAS = {
 'pharmacy-in-burnham': ('Burnham', 'Burnham Health Pharmacy is right on Burnham High Street, at the heart of the village. Whether you live in Burnham, Lent Rise, Hitcham or Taplow, we are your local pharmacy for NHS prescriptions, Pharmacy First and private clinics.', 'We are at 30 High Street, close to the shops and bus stops in the village centre.'),
 'pharmacy-in-maidenhead': ('Maidenhead', 'Burnham is a short drive from Maidenhead across the Thames, and many Maidenhead patients choose us for travel vaccinations, our Yellow Fever Centre, private vaccines and weight management, often with appointments sooner than elsewhere.', 'From Maidenhead, follow the A4 Bath Road east towards Slough and turn north towards Burnham village.'),
 'pharmacy-in-windsor': ('Windsor', 'Patients from Windsor and Eton visit us for travel clinic appointments, yellow fever vaccination and private vaccines. We are just north of Dorney and Eton, a short drive from Windsor.', 'From Windsor, head north through Eton and Dorney towards Burnham.'),
 'pharmacy-in-slough': ('Slough', 'Burnham sits on the western edge of Slough, so we are a convenient choice for patients in Cippenham, Britwell and across Slough who want same-week travel vaccinations, Pharmacy First or private clinics.', 'From Slough town centre, take the A4 Bath Road west and turn north into Burnham.'),
}
for slug, (town, intro, how) in AREAS.items():
    links = [('Travel vaccinations', '/travel-clinic-services/'), ('Yellow fever vaccine', '/yellow-fever/'), ('NHS Pharmacy First', '/pharmacy-first/'), ('Weight management', '/weight-loss-clinic/'), ('Flu jabs', '/flu-vaccination/')]
    cards = [card(t + ' for ' + town, 'Book online or call us. Most appointments within the week.', h, None, 'arrow' if False else 'cross') for t, h in links]
    related = {'Windsor': ['travel-vaccinations-windsor'], 'Slough': ['winter-bugs-pharmacy-first-burnham-slough', 'nhs-pharmacy-first-slough-what-your-pharmacist-can-treat', 'health-services-in-pharmacy-in-slough', 'pharmacy-slough-your-local-partner-in-health-care', 'explore-the-top-pharmacy-slough-for-family-wellness']}.get(town, [])
    tv = ''.join(f'<a class="chip on" href="/{v["slug"]}/">{v["short"]}</a>' for v in VACCINES)
    ds = ''.join(f'<a class="chip" href="/{d["slug"]}/">{d["country"]}</a>' for d in DESTINATIONS)
    main = f'<p class="big">{intro}</p><h2>Travel vaccinations for {town} travellers</h2><p>Our travel clinic offers every travel vaccine in one place, and we are a NaTHNaC registered Yellow Fever Centre, so travellers from {town} do not need to go further afield for a yellow fever certificate. Book a consultation and our pharmacist will recommend exactly what you need for your trip.</p><div class="chips">{tv}</div><h3 style="margin-top:22px">Popular destinations</h3><div class="chips">{ds}</div><h2>Other services popular with {town} patients</h2>' + grid(cards, 'g2') + f'<h2>Getting here from {town}</h2><p>{how} Find us at {STREET}, {TOWN}, {PC}.</p><p><a class="lnk" href="{GMAPS}" rel="noopener">Get directions in Google Maps {ic("arrow",16)}</a></p>'
    S('/' + slug + '/')
    body = hero(f'PHARMACY &amp; TRAVEL CLINIC NEAR {town.upper()}', f'Pharmacy and travel clinic near {town}', f'NHS and private healthcare from Burnham Health Pharmacy, a short trip from {town}.', chips=['Same-week appointments', 'Registered Yellow Fever Centre']) + body_with_side(main, aside(related_posts(related))) + reviews_block() + cta_band()
    page('/' + slug + '/', f'Travel Clinic & Pharmacy near {town} | Travel Vaccinations | Burnham Health' if town != 'Burnham' else 'Pharmacy & Travel Clinic in Burnham | Travel Vaccinations',
         f'Looking for a pharmacy or travel clinic near {town}? Burnham Health Pharmacy offers travel vaccinations, Yellow Fever Centre, Pharmacy First, private vaccines and weight management.', body, crumbs=[(f'Pharmacy near {town}', None)])

# ================= BLOG =================
def cat_of(u, t):
    s = (u + ' ' + t).lower()
    if any(k in s for k in ['weight']): return 'Weight management'
    if any(k in s for k in ['travel', 'yellow', 'typhoid', 'rabies', 'cholera', 'dengue', 'chikungunya', 'malaria', 'hajj', 'tick-borne', 'tbe', 'dtp', 'meningitis', 'hepatitis']): return 'Travel health'
    if any(k in s for k in ['flu', 'shingles', 'hpv', 'pneumonia', 'chickenpox', 'covid']): return 'Vaccinations'
    if any(k in s for k in ['contracep']): return 'Sexual health'
    if any(k in s for k in ['impetigo', 'bites', 'sore-throat', 'pharmacy-first', 'gp-visit', 'cold-vs']): return 'Pharmacy First & minor illness'
    return 'Your pharmacy'

SKIP = {'/', '/thank-you/', '/contact-us/', '/booking/', '/blogs/', '/travel-clinic-services/', '/private-services/', '/nhs-services/', '/weight-loss-clinic/', '/walk-in-services/', '/regular-blood-pressure-testing/', '/oral-contraception/', '/emergency-contraception/', '/pharmacy-in-slough/'}
import csv
redirects = []
for r in csv.DictReader(open('/mnt/project-files/website-rebuild/seo-url-map.csv')):
    if r['old_url'] and r['action'].startswith('301'): redirects.append((r['old_url'], r['new_url']))
redirects = [(a, b) for a, b in redirects if a != '/ear-wax-removal/'] + [('/ear-wax-removal/', '/private-services/')]
REDIR_FROM = {a for a, b in redirects}

posts = []
for u, x in crawl.items():
    if u in SKIP or u in SERVICE_URLS or u in REDIR_FROM or u.startswith('/category/') or x.get('s') != 200: continue
    lead_h, htmlbody = text_to_html(x['text'], x['h2'], x['t'])
    title = clean_title(x['t'])
    h1 = lead_h or title
    posts.append(dict(u=u, title=title, h1=h1, md=x['md'] or '', cat=cat_of(u, title), body=htmlbody, wc=x['wc'] or 0))
# order: longer, newer-style guides first (no reliable dates)
posts.sort(key=lambda p: -p['wc'])
# yearly refresh of evergreen articles carried over from the old site (update each January)
YEAR_FIX = {
 '/top-travel-health-tips-for-spring-and-summer-holiday/': [('In 2026, we are seeing', 'We are seeing'), ('The sun in 2026 can be', 'The sun can be'), ('2026', '2027')],
 '/travel-vaccination-checklist-for-families-travelling-abroad/': [('In 2026, global travel', 'Global travel'), ('2026', '2027')],
}
for p in posts:
    for a, b in YEAR_FIX.get(p['u'], []):
        for k in ('title', 'h1', 'md', 'body'): p[k] = p[k].replace(a, b)
# newest team-written articles first, so they show on the homepage and top of the blog
from articles import NEW_ARTICLES
posts = [dict(a) for a in sorted(NEW_ARTICLES, key=lambda a: a['date'], reverse=True)] + posts
posts_sorted = posts

def post_card(p):
    mins = max(2, round(p['wc'] / 220))
    return f'<a class="post" href="{p["u"]}"><span class="pc">{p["cat"]} · {mins} min read</span><h3>{esc(p["title"])}</h3><p>{esc(p["md"][:150])}{"…" if len(p["md"])>150 else ""}</p><span class="more">Read article {ic("arrow",16)}</span></a>'

for p in posts:
    mins = max(2, round(p['wc'] / 220))
    byline = f'Written by the {NAME} team' if p.get('team') else f'Reviewed by {SUPT}, Superintendent Pharmacist (GPhC {SUPT_GPHC})'
    rel = [q for q in posts if q['cat'] == p['cat'] and q is not p][:3]
    relh = '<div class="sbox lite"><h3>More in ' + p['cat'] + '</h3><ul class="rel">' + ''.join(f'<li><a href="{q["u"]}">{esc(q["title"])}</a></li>' for q in rel) + '</ul></div>' if rel else ''
    art = f'''<section class="ahero"><div class="wrap"><div class="kick">{p['cat'].upper()} · {mins} MIN READ</div><h1>{esc(p['h1'])}</h1><p class="lead">{esc(p['md'])}</p><div class="byline"><span class="av">{ic('check',16,'#0B1F3A')}</span>{byline}</div></div></section>
<section class="sec"><div class="wrap twocol"><article class="prose">{p['body']}<div class="note">{ic('shield',20)}<p>This article is general information and does not replace advice from a healthcare professional. If you are unwell, speak to a pharmacist, call NHS 111, or call 999 in an emergency.</p></div></article>{aside(relh)}</div></section>''' + cta_band()
    sch = {"@context": "https://schema.org", "@type": "Article", "headline": p['h1'][:110], "description": p['md'], "mainEntityOfPage": SITE + p['u'],
           "author": {"@type": "Organization", "name": NAME, "url": SITE + "/"}, "reviewedBy": {"@type": "Person", "name": SUPT, "jobTitle": "Superintendent Pharmacist"},
           "publisher": {"@type": "Organization", "name": NAME, "logo": {"@type": "ImageObject", "url": SITE + "/assets/logo.png"}}, "dateModified": B.TODAY}
    if p.get('team'):
        del sch['reviewedBy']; sch['datePublished'] = p['date']
    page(p['u'], p['title'] + ' | Burnham Health Pharmacy' if len(p['title']) < 42 else p['title'], p['md'] or p['title'], art, schema=[sch], crumbs=[('Blog', '/blogs/'), (esc(p['title'][:60]), None)], ogtype='article')

cats = sorted({p['cat'] for p in posts})
blogbody = f'''<section class="hero"><div class="wrap"><div class="kick">HEALTH ADVICE FROM OUR PHARMACISTS</div><h1>The Burnham Health blog</h1><p class="lead">Clear advice on travel health, vaccinations, NHS services and everyday wellbeing for families in Burnham, Slough, Maidenhead and Windsor.</p></div></section>
<section class="sec"><div class="wrap"><div class="filters" role="group" aria-label="Filter articles"><button type="button" class="chip on" data-cat="all" aria-pressed="true">All</button>{''.join(f'<button type="button" class="chip" data-cat="{esc(c)}" aria-pressed="false">{esc(c)}</button>' for c in cats)}</div>
<div class="grid g3" data-posts>{''.join(post_card(p).replace('<a class="post"', f'<a class="post" data-cat="{esc(p["cat"])}"') for p in posts)}</div></div></section>''' + cta_band()
S('/blogs/')
page('/blogs/', 'Health Advice Blog | Burnham Health Pharmacy', 'Health advice from Burnham Health Pharmacy: travel vaccinations, flu and shingles vaccines, Pharmacy First, weight management and more.', blogbody, crumbs=[('Blog', None)])

home()


# ================= PRICES =================
rows = ''
for grp, items in PRICES:
    rows += f'<section class="pgrp"><h2>{grp}</h2><div class="ptable">' + ''.join(f'<a class="prow" href="{h}"><span><b>{n}</b><small>{note}</small></span><span class="pp">{pr}</span></a>' for n, pr, note, h in items) + '</div></section>'
pbody = hero('PRICES', 'Our prices', 'Clear prices for our private clinics and vaccinations, and our free NHS services. Your pharmacist confirms the total for your needs before any treatment.', ('Book online', '/booking/'), chips=['No hidden fees', 'Free NHS services']) + \
    f'<section class="sec"><div class="wrap twocol"><div>{rows}<p class="sm" style="margin-top:18px">Prices are per person. Vaccines are only given after a consultation and where clinically appropriate. Prices may change; the price shown when you book applies.</p></div>{aside()}</div></section>' + cta_band()
S('/prices/')
page('/prices/', 'Prices | Travel Vaccines & Private Services | Burnham Health Pharmacy', 'Prices for travel vaccinations, yellow fever, private flu jabs, MenB, shingles vaccine and more at Burnham Health Pharmacy. Free NHS services.', pbody, crumbs=[('Prices', None)])


# ================= TRAVEL VACCINE CHECKER =================
from content import CHECKER, CHECKER_CODES
dest_by_country = {d['country']: d['slug'] for d in DESTINATIONS}
cdata = [{'n': n, 'c': c, 's': s, 'm': m, 'y': y, 'g': dest_by_country.get(n.split(' (')[0], '')} for n, c, s, m, y in CHECKER]
vlinks = ''.join(f'<a class="chip on" data-v="{k}" href="/{slug}/">{VBY[slug]["short"]}</a>' for k, slug in CHECKER_CODES.items())
glinks = ''.join(f'<a data-g="{d["slug"]}" href="/{d["slug"]}/">{d["country"]} travel guide</a>' for d in DESTINATIONS)
chk = f'''<section class="sec"><div class="wrap twocol"><div>
<div class="checker" data-checker='{esc(json.dumps(cdata))}'>
<label for="ck-country"><b>Where are you going?</b></label>
<div class="frow"><select id="ck-country"><option value="">Choose a country</option>{''.join(f'<option value="{i}">{esc(x["n"])}</option>' for i, x in enumerate(cdata))}</select></div>
<div class="ck-out" aria-live="polite"></div>
<div hidden data-vlinks>{vlinks}</div><div hidden data-glinks>{glinks}</div>
<noscript><p>Please call us on {PHONE} and we will tell you what you need.</p></noscript>
</div>
<div class="note">{ic('shield',20)}<p>This checker is a general guide based on typical UK travel health advice (such as TravelHealthPro). What you need depends on your exact itinerary, activities, how long you stay and your health. Your pharmacist always confirms your vaccines and malaria advice at your consultation. Make sure your routine UK vaccines, such as MMR, are up to date too.</p></div>
</div>{aside()}</div></section>'''
S('/travel-vaccine-checker/')
page('/travel-vaccine-checker/', 'Travel Vaccine Checker | Which Vaccines Do I Need? | Burnham Health Pharmacy',
     'Free travel vaccine checker: choose your destination to see which travel vaccinations, malaria tablets and yellow fever certificates may be recommended. Travel clinic near Slough, Maidenhead and Windsor.',
     hero('TRAVEL CLINIC · FREE TOOL', 'Travel vaccine checker', 'Pick your destination to see which vaccines and malaria protection may be recommended, then book a free consultation to confirm.', ('Book a free travel consultation', '/booking/'), chips=['Free', 'Takes 10 seconds']) + chk + cta_band(),
     crumbs=[('Travel clinic', '/travel-clinic-services/'), ('Vaccine checker', None)])

# ================= BOOKING =================
book_services = [('Travel health consultation', 'globe'), ('Weight management', 'scale'), ('Vaccination clinics', 'syringe'), ('Pharmacy First', 'cross'), ('Blood pressure check', 'heart')]
bbody = f'''<section class="hero slim"><div class="wrap"><div class="kick">ONLINE BOOKING</div><h1>Book an appointment</h1><p class="lead" data-booking-lead>Call or email us and we will book you in at a time that suits you.</p></div></section>
<section class="sec"><div class="wrap twocol">
<div><div class="bookwrap" data-booking><div class="bk-fallback"><h2>Book by phone or email</h2><p>Call us and we will book you in straight away. Or email us with the service you need and a few times that suit you, and we will reply to confirm.</p><div class="btns"><a class="btn btn-g" href="tel:{TEL}">{ic('phone',18)} Call {PHONE}</a><a class="btn btn-ghost" style="color:var(--ink,#0B1F3A);border-color:currentColor" href="mailto:{EMAIL}?subject=Appointment%20request">Email {EMAIL}</a></div></div></div>
<div class="bksvc">{''.join(f'<div>{ic(i,20)}<span>{t}</span></div>' for t,i in book_services)}</div></div>
{aside()}</div></section>'''
S('/booking/')
page('/booking/', 'Book an Appointment Online | Burnham Health Pharmacy', 'Book travel vaccinations, weight management, flu jabs and more at Burnham Health Pharmacy. Call 01628 603170 or email us.', bbody, crumbs=[('Book online', None)])

# 404
os.makedirs(OUT, exist_ok=True)
page('/404/', 'Page not found | Burnham Health Pharmacy', 'Page not found.', hero('404', 'Sorry, we cannot find that page', 'It may have moved. Try one of these instead.', ('Go to homepage', '/')) + sec('Popular pages', grid(svc_cards)), noindex=True)
shutil.move(OUT + '/404/index.html', OUT + '/404.html'); os.rmdir(OUT + '/404')

# ================= SEO files =================
import datetime
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for pth in B.PAGES:
    pr = '1.0' if pth == '/' else ('0.8' if pth in SERVICE_URLS else '0.6')
    sm.append(f'<url><loc>{SITE}{pth}</loc><lastmod>{B.TODAY}</lastmod><priority>{pr}</priority></url>')
sm.append('</urlset>')
open(OUT + '/sitemap.xml', 'w').write('\n'.join(sm))
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {SITE}/sitemap.xml\n')
red = ['# 301 redirects (Cloudflare Pages / Netlify format)']
for a, b in redirects:
    red.append(f'{a} {b} 301')
    red.append(f'{a.rstrip("/")} {b} 301')
# old WordPress paths
red += ['/sitemap_index.xml /sitemap.xml 301', '/page-sitemap.xml /sitemap.xml 301', '/post-sitemap.xml /sitemap.xml 301', '/feed/ /blogs/ 301', '/wp-admin/* / 301', '/wp-login.php / 301', '/blood-pressure-check/ /regular-blood-pressure-testing/ 301', '/reviews/ / 301']
open(OUT + '/_redirects', 'w').write('\n'.join(red) + '\n')
open(OUT + '/_headers', 'w').write('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n  Strict-Transport-Security: max-age=31536000\n/assets/*\n  Cache-Control: public, max-age=604800\n/assets/config.js\n  Cache-Control: public, max-age=300, must-revalidate\n')
print('pages', len(B.PAGES), 'posts', len(posts), 'redirects', len(redirects))

# ================= Apache / GoDaddy .htaccess =================
ht = ['# Burnham Health Pharmacy - Apache (GoDaddy cPanel) rules', 'Options -Indexes', 'DirectoryIndex index.html', 'ErrorDocument 404 /404.html', '',
      '<IfModule mod_rewrite.c>', 'RewriteEngine On',
      '# Force HTTPS and non-www', 'RewriteCond %{HTTPS} off [OR]', 'RewriteCond %{HTTP_HOST} ^www\\. [NC]', 'RewriteRule ^(.*)$ https://burnhamhealthpharmacy.co.uk/$1 [R=301,L]',
      '# Old WordPress addresses', 'RewriteRule ^wp-(admin|login\\.php|content|includes)(.*)$ / [R=301,L]', 'RewriteRule ^xmlrpc\\.php$ - [F,L]',
      'RewriteRule ^(sitemap_index|page-sitemap|post-sitemap)\\.xml$ /sitemap.xml [R=301,L]', 'RewriteRule ^feed/?$ /blogs/ [R=301,L]',
      'RewriteRule ^blood-pressure-check/?$ /regular-blood-pressure-testing/ [R=301,L]', 'RewriteRule ^reviews/?$ / [R=301,L]']
for a, b in redirects:
    ht.append(f'RewriteRule ^{re.escape(a.strip("/"))}/?$ {b} [R=301,L]')
ht += ['# Add trailing slash to page folders', 'RewriteCond %{REQUEST_FILENAME} -d', 'RewriteCond %{REQUEST_URI} !/$', 'RewriteRule ^(.*)$ /$1/ [R=301,L]', '</IfModule>', '',
       '<IfModule mod_headers.c>', 'Header always set X-Content-Type-Options "nosniff"', 'Header always set Referrer-Policy "strict-origin-when-cross-origin"', 'Header always set X-Frame-Options "SAMEORIGIN"',
       'Header always set Strict-Transport-Security "max-age=31536000"', '<FilesMatch "\\.(css|js|svg)$">', 'Header set Cache-Control "public, max-age=604800"', '</FilesMatch>', '</IfModule>',
       '<FilesMatch "\\.(md|py)$">', 'Require all denied', '</FilesMatch>']
open(OUT + '/.htaccess', 'w').write('\n'.join(ht) + '\n')
print('htaccess rules', len(redirects))
