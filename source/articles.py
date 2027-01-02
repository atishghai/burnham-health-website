# -*- coding: utf-8 -*-
# New articles written after launch (not from the old WordPress crawl).
# team=True: written by the pharmacy team. These are NOT labelled as pharmacist-reviewed
# (no reviewedBy in schema, no "Reviewed by" byline) unless the superintendent reviews them.
import re

NEW_ARTICLES = [
dict(
 u='/winter-bugs-pharmacy-first-burnham-slough/',
 date='2027-01-02',
 title='Winter Bugs: What Pharmacy First Can Treat in Burnham & Slough',
 h1='Winter bugs: what your pharmacist can treat under NHS Pharmacy First',
 md='Sore throat, sinusitis or earache this winter? See what NHS Pharmacy First can treat in Burnham near Slough, who is eligible, and when to get urgent help.',
 cat='Pharmacy First & minor illness',
 body='''
<p>January and February are the busiest months of the year for coughs, colds, flu and stomach bugs. GP surgeries are under the most pressure at the same time, so it helps to know what your local pharmacy can deal with. At Burnham Health Pharmacy, on Burnham High Street near Slough, our pharmacists can assess and treat a number of common winter problems without a GP appointment.</p>

<h2>Which bugs are going round in winter?</h2>
<p>Most winter illnesses are caused by viruses. The common ones are colds, flu, COVID-19, RSV (which causes colds in adults but can make babies and older people more unwell) and norovirus, the winter vomiting bug. Bacterial infections such as some sore throats, sinus infections and ear infections also rise after a cold.</p>
<p>Antibiotics do not work against viruses. For most colds, coughs and flu-like illnesses, rest, fluids and simple pain relief are the right treatment, and a pharmacist can help you choose what is suitable for you or your child.</p>

<h2>What is NHS Pharmacy First?</h2>
<p><a href="/pharmacy-first/">NHS Pharmacy First</a> lets pharmacists in England assess and, where clinically appropriate, treat seven common conditions. This can include prescription-only medicines such as antibiotics or antivirals, without you needing to see a GP first.</p>
<ul>
<li><a href="/sinusitis/">Sinusitis</a>: ages 12 and over</li>
<li><a href="/sore-throat/">Sore throat</a>: ages 5 and over</li>
<li><a href="/earache/">Earache</a> (acute middle ear infection): ages 1 to 17</li>
<li><a href="/infected-skin-bites/">Infected insect bites</a>: ages 1 and over</li>
<li><a href="/impetigo/">Impetigo</a>: ages 1 and over</li>
<li><a href="/shingles/">Shingles</a>: ages 18 and over</li>
<li><a href="/uncomplicated-utis/">Urinary tract infections (UTIs)</a>: women aged 16 to 64</li>
</ul>
<p>Three of these are especially common in winter: sore throats, sinusitis and earache, which often follow a cold.</p>

<h2>Sore throat</h2>
<p>Most sore throats are viral and get better on their own within about a week. Our pharmacist will ask about your symptoms, such as fever, pus on the tonsils and how quickly it started, to work out whether a bacterial infection is likely. If it is, we can supply antibiotics under Pharmacy First. If not, we will recommend things that ease the pain, such as lozenges, throat sprays or paracetamol.</p>

<h2>Sinusitis</h2>
<p>Sinusitis causes a blocked or runny nose, pain or pressure around the cheeks, eyes or forehead, and sometimes a reduced sense of smell. It usually clears up within two to three weeks. We can recommend treatments to ease symptoms and, where clinically appropriate, supply a nasal spray or antibiotics if symptoms are severe or are not improving.</p>

<h2>Earache in children</h2>
<p>Ear infections are very common in young children, especially after a cold. Many get better within three days without antibiotics. For children aged 1 to 17, our pharmacist can look in the ear with an otoscope and decide whether treatment is needed, such as pain-relieving ear drops or, where appropriate, antibiotics.</p>

<h2>Other winter illnesses we can help with</h2>
<p>Outside Pharmacy First, you can still ask us for free advice and over-the-counter treatment for:</p>
<ul>
<li><b>Colds and coughs</b>: decongestants, cough remedies and pain relief that are safe with your other medicines.</li>
<li><b>Flu-like illness</b>: rest, fluids and paracetamol or ibuprofen where suitable. Tell us if you are pregnant, over 65 or have a long-term condition, because you may need extra care.</li>
<li><b>Norovirus (vomiting and diarrhoea)</b>: drink plenty of fluids, use oral rehydration sachets if needed, and stay off work or school until 48 hours after your symptoms have stopped. Wash your hands with soap and water, as alcohol gel does not kill norovirus.</li>
<li><b>Dry, chapped skin and cold sores</b>, which flare up in cold weather.</li>
</ul>

<h2>Is it too late for a flu jab?</h2>
<p>No. The NHS flu vaccine programme runs through the winter, and the vaccine takes about two weeks to work. If you are eligible, for example if you are 65 or over, pregnant or have certain long-term health conditions, you can get a <a href="/flu-vaccination/">free NHS flu jab</a> with us. See <a href="/who-is-eligible-for-nhs-flu-vaccine/">who is eligible for the NHS flu vaccine</a>. If you are not eligible, we offer a private flu jab.</p>

<h2>How to use Pharmacy First at Burnham Health Pharmacy</h2>
<ol class="olist">
<li>Walk in during opening hours, <a href="/booking/">book online</a>, or ask your GP surgery or NHS 111 to refer you.</li>
<li>Speak to a pharmacist in our private consultation room.</li>
<li>If treatment is appropriate, we supply it there and then. If you need to see a GP or go to urgent care, we will tell you and help arrange it.</li>
</ol>
<p>The consultation is free. Medicines are free if you usually get free NHS prescriptions; otherwise the standard prescription charge applies. We see patients from Burnham, <a href="/pharmacy-in-slough/">Slough</a>, Cippenham, Taplow, Farnham Royal, Dorney and <a href="/pharmacy-in-maidenhead/">Maidenhead</a>.</p>

<h2>When to get urgent help</h2>
<p>Do not wait to see a pharmacist if you or your child:</p>
<ul>
<li>has difficulty breathing, chest pain, or blue or grey lips or skin</li>
<li>is confused, very drowsy or hard to wake</li>
<li>has a rash that does not fade when a glass is pressed against it, or a stiff neck with a high temperature</li>
<li>is a baby under 3 months with a temperature of 38°C or higher</li>
<li>shows signs of dehydration, such as very little urine, or cannot keep fluids down</li>
</ul>
<p>Call 999 or go to A&amp;E in an emergency. For urgent advice, call NHS 111 or use 111.nhs.uk.</p>
'''),
]

for a in NEW_ARTICLES:
    a['team'] = True
    a['wc'] = len(re.sub(r'<[^>]+>', ' ', a['body']).split())

NEW_BY_URL = {a['u']: a for a in NEW_ARTICLES}
