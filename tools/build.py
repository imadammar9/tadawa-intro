#!/usr/bin/env python3
"""Builds the short intro deck and its hotel versions from one template.

    python3 tools/build.py --icons PATH   (PATH = @phosphor-icons/core/assets/fill)

Writes index.html (general) and one folder per hotel in HOTELS, e.g. movenpick-petra/.
To add a client, add an entry to HOTELS.
"""
import argparse, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(); ap.add_argument('--icons', required=True); 
args = ap.parse_args()

def ic(name):
    s = (pathlib.Path(args.icons) / f'{name}-fill.svg').read_text()
    return re.sub(r'<svg ', '<svg class="pi" aria-hidden="true" ', s, count=1)

def card(icon, title, text, hero=False):
    return f'<div class="card{" hero" if hero else ""}" data-a><span class="icbox">{ic(icon)}</span><h3>{title}</h3><p>{text}</p></div>'

def slide(kind, body, foot=True):
    f = '<div class="foot"><img src="{base}img/logo-%s.svg" alt="Tadawa"><span class="pg">{pg}</span></div>' % ('color' if kind == 'light' else 'white')
    return f'<section class="slide {kind}">\n{body}\n{f if foot else ""}</section>'

def head(eyebrow, title):
    return f'<p class="eyebrow" data-a>{eyebrow}</p><h2 data-a>{title}</h2>'

def node(cls, icon, name, line1, line2):
    return f'<div class="node {cls}" data-a><span class="dot">{ic(icon)}</span><div><b>{name}</b><span>{line1}</span><em>{line2}</em></div></div>'

# Road times: Jordan Tourism Board gives Amman to Petra as about 235 km, 3 hours by the Desert Highway;
# Aqaba to Petra is about 128 km, 2 hours; Amman to Aqaba is about 330 km, 4 hours.
HOTELS = {
 'petra': dict(
    name='Mövenpick Resort Petra', place='Petra',
    loc_title='A family doctor for Petra, <em>without the road to Amman</em>',
    nodes=[('', 'map-pin', 'Amman', 'Tadawa clinic', 'About 3 hours by road'),
           ('', 'map-pin', 'Al Tafileh', 'Tadawa medical center', 'Our center in the south'),
           ('you', 'device-mobile', 'Petra', 'Your team', 'A doctor in the app, 24/7'),
           ('soon', 'map-pin', 'Aqaba', 'Tadawa opening soon', 'About 2 hours by road')],
    points=[('road-horizon', 'Everyday care stays local', 'Questions, refills and follow-ups without a day on the road.'),
            ('path', 'Travel only when it counts', 'The doctor refers to the right place the first time.'),
            ('buildings', 'Closer in person, soon', 'Aqaba will be our next address in the south.')]),
 'aqaba': dict(
    name='Mövenpick Resort Aqaba', place='Aqaba',
    loc_title='A family doctor for Aqaba, <em>without the road to Amman</em>',
    nodes=[('', 'map-pin', 'Amman', 'Tadawa clinic', 'About 4 hours by road'),
           ('', 'map-pin', 'Al Tafileh', 'Tadawa medical center', 'Our center in the south'),
           ('you', 'device-mobile', 'Aqaba', 'Your team', 'A doctor in the app, 24/7'),
           ('soon', 'buildings', 'Tadawa Aqaba', 'Opening soon', 'In your own city')],
    points=[('road-horizon', 'Everyday care stays local', 'Questions, refills and follow-ups without a day on the road.'),
            ('path', 'Travel only when it counts', 'The doctor refers to the right place the first time.'),
            ('buildings', 'In person, in your city', 'Use the app today, and see us face to face when we open.')]),
}

def point(icon, title, text):
    return f'<div class="point" data-a><h3>{ic(icon)}{title}</h3><p>{text}</p></div>'

def cover(hotel):
    eyebrow = f'Prepared for {hotel["name"]}' if hotel else 'Company introduction · December 2026'
    title = 'A family doctor for every member of your team' if hotel else 'A digital, comprehensive healthcare solution'
    return slide('brand', f'''<div class="hb" data-peak=".55" data-s="1.4" data-tone="white" data-cover></div>
<div class="pad cover{"" if hotel else " long"}"><div class="ctext"><img class="logo-cover" data-a src="{{base}}img/logo-white.svg" alt="Tadawa">
<div><p class="eyebrow" data-a>{eyebrow}</p><h1 data-a>{title}</h1><p class="lead" data-a>Family medicine, in the app and in our clinics.</p></div></div>
<div class="phone" data-a><img src="{{base}}img/app-home.jpg" alt="Tadawa app home screen: Treat Me, Clinic visit and Remote visit"></div></div>''', False)

def about():
    st = lambda v, k, c='': f'<div class="stat" data-a><div class="v"{c}>{v}</div><div class="k">{k}</div></div>'
    n = lambda x: f' data-count="{x}" data-suf="+"'
    return slide('light', f'''<div class="pad">{head('About Tadawa', 'A <em>3 in 1</em> healthcare solution')}
<div class="grid3">{card('stethoscope', 'Primary healthcare', 'Family medicine as the first point of care.')}{card('device-mobile', 'Remote access', 'A doctor through the Tadawa app, day or night.', True)}{card('map-pin', 'Care beyond the capital', 'Bringing doctors closer to the areas that need them.')}</div>
<div class="stats">{st('15+', 'Family medicine specialists', n(15))}{st('6,000+', 'Registered users', n(6000))}{st('4,000+', 'Visits conducted', n(4000))}{st('24/7', 'Doctors on duty')}</div></div>''')

def pathway():
    arw = ic('caret-right')
    row = lambda items: arw.join(f'<span class="stop{c}">{t}</span>' for t, c in items)
    out = lambda i, t: f'<div class="out" data-a>{ic(i)}<span>{t}</span></div>'
    return slide('light', f'''<div class="pad">{head('Primary healthcare system', 'The right start <em>changes the whole pathway</em>')}
<div class="route" data-a><h3>Today</h3><div class="stops">{row([('Online search', ''), ('Specialist', ''), ('Labs and scans', ''), ('Hospital', '')])}</div></div>
<div class="route on" data-a><h3>With Tadawa</h3><div class="stops">{row([('Family doctor first', ' main'), ('Specialist, when needed', ''), ('Hospital, only if necessary', '')])}</div></div>
<div class="outs">{out('check-circle', 'The right diagnosis, earlier')}{out('minus-circle', 'Less unnecessary treatment')}{out('coins', 'Lower cost for you and your team')}</div></div>''')

def app():
    way = lambda i, t, p, h='': f'<div class="way{h}" data-a><span class="icbox">{ic(i)}</span><div><h3>{t}</h3><p>{p}</p></div></div>'
    chip = lambda t: f'<span class="chip">{t}</span>'
    return slide('light', f'''<div class="pad two"><div>{head('The Tadawa app', 'Three ways to <em>see a doctor</em>')}
<div class="ways">{way('lightning', 'Treat Me Now', 'The next available family doctor joins by video. No booking.', ' hero')}{way('video-camera', 'Remote visit', 'Book a video appointment with the doctor you choose.')}{way('first-aid-kit', 'Clinic visit', 'Book an in-person visit from the same app.')}</div>
<div class="chips" data-a>{''.join(map(chip, ['Prescriptions', 'Lab requests', 'Sick leave', 'Referrals', 'Medical records', 'Chronic care']))}</div>
<p class="note" data-a>Not for emergencies. In an emergency, call 911 or go to the nearest hospital.</p></div>
<div class="phone" data-a><img src="{{base}}img/app-health.jpg" alt="My Health in the Tadawa app: family doctor, care plan, medications and appointments"></div></div>''')

def location(h):
    return slide('light', f'''<div class="pad">{head('Your location', h['loc_title'])}
<div class="line">{''.join(node(*n) for n in h['nodes'])}</div>
<div class="points">{''.join(point(*p) for p in h['points'])}</div></div>''')

def reach():
    ns = [('', 'map-pin', 'Amman', 'Primary care clinic', 'Open'), ('', 'map-pin', 'Al Tafileh', 'Medical center', 'Open'), ('', 'map-pin', 'Irbid', 'Partner clinic', 'Open'), ('soon', 'map-pin', 'Aqaba', 'Our next launch', 'Opening soon')]
    return slide('light', f'''<div class="pad">{head('Where we are', 'Care that reaches <em>underserved areas</em>')}
<div class="line">{''.join(node(*n) for n in ns)}</div>
<div class="points">{point('heart', 'Care where it is missing', 'A family doctor for places with few of them.')}{point('stethoscope', 'A path to specialists', 'Referral to specialized care when it is needed.')}{point('road-horizon', 'Less travel, lower cost', 'No long journey to the city for everyday care.')}</div></div>''')

def team(h):
    b = lambda i, t, p: f'<div class="ben" data-a>{ic(i)}<div><h3>{t}</h3><p>{p}</p></div></div>'
    return slide('dark', f'''<div class="pad">{head('Your team', 'Made for a hotel <em>that never closes</em>')}
<div class="bens">{b('moon-stars', 'Front office and night shift', 'A doctor is on duty at 3 a.m., exactly as your team is.')}{b('cooking-pot', 'Kitchen, housekeeping and service', 'A consultation takes minutes on site, not half a day away from the shift.')}{b('users-three', 'Families', 'Parents can get answers for a sick child from work, wherever the family lives.')}{b('heartbeat', 'Chronic conditions', 'Blood pressure, diabetes and refills followed up by the same family doctor.')}{b('calendar-check', 'Heads of department', 'Fewer gaps on the roster, which matters most in high season.')}{b('shield-check', 'HR and management', 'Sick leave issued after a real consultation, and less pressure on the insurance plan.')}</div></div>''')

def start(h):
    steps = [('Introduce', 'A short session with HR and the heads of department.'),
             ('Register', 'We help employees download the app and add their insurance.'),
             ('Tadawa first', 'Staff start with a Tadawa doctor. Current insurance access stays open.'),
             ('Primary healthcare system', 'The family doctor becomes the first point of contact and refers when needed.')]
    s = ''.join(f'<div class="stepc{" hero" if i == 4 else ""}" data-a><span class="n">{i}</span><h3>{t}</h3><p>{p}</p></div>' for i, (t, p) in enumerate(steps, 1))
    where = h['name'] if h else 'your company'
    return slide('light', f'''<div class="pad">{head('How we start', f'Four steps <em>with {where}</em>')}
<div class="steps4">{s}</div><div class="tip" data-a>{ic('info')}<span>Cover depends on your insurance plan. We review it with you first.</span></div></div>''')

def thanks():
    return slide('dark', '''<div class="hb" data-peak=".5" data-s="1.2" data-tone="dark" data-end></div>
<div class="pad end"><div><img class="logo-cover" src="{base}img/logo-white.svg" alt="Tadawa" data-a><h2 data-a>Your personal doctor, <em>wherever you are!</em></h2>
<p class="contact" data-a><b>Imad Ammar</b><br>Business Development Manager<br><a href="mailto:imad.ammar@tadawa.com">imad.ammar@tadawa.com</a><br><a href="tel:+962793113991">+962 79 311 3991</a></p></div>
<div class="qr" data-a><img src="{base}img/qr-app.png" alt="QR code to download the Tadawa app"><b>Download the Tadawa app</b><span>App Store · Google Play</span></div></div>''', False)

def page(slides, base, title, desc):
    t = (ROOT / 'tools/template.html').read_text()
    body = '\n\n'.join(s.replace('{pg}', f'{i:02d}') for i, s in enumerate(slides, 1))
    return t.replace('{{SLIDES}}', body).replace('{{TITLE}}', title).replace('{{DESC}}', desc).replace('{base}', base)

(ROOT / 'index.html').write_text(page([cover(None), about(), pathway(), app(), reach(), start(None), thanks()], '',
    'Tadawa Introduction', 'Connecting people to their family doctor, in the app and in our clinics.'))
for key, h in HOTELS.items():
    out = ROOT / f'movenpick-{key}'; out.mkdir(exist_ok=True)
    (out / 'index.html').write_text(page([cover(h), about(), pathway(), app(), location(h), team(h), start(h), thanks()], '../',
        f'Tadawa for {h["name"]}', 'A family doctor for every member of your team, in the app and in our clinics.'))
