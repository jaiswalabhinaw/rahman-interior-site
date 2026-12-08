#!/usr/bin/env python3
"""Builds the Rahman Interior static site (English + Hindi, service/area/guide pages).
Run from the repo root:  python3 tools/build_site.py
"""
import html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
BASE = 'https://jaiswalabhinaw.github.io/rahman-interior-site/'
TODAY = '2026-12-08'
PHONE_TEL = '+91 95555 14520'
WA = 'https://wa.me/919555514520'
EMAIL = 'rabdul01992@gmail.com'
ADDRESS = 'Lallan Babu Ki Gali, Ganesh Ganj, Mirzapur, Uttar Pradesh 231001'
FB = 'https://www.facebook.com/share/1CaGKeeH82/'
IG = 'https://www.instagram.com/_rahmaninterior'
YT = 'https://www.youtube.com/@rahmaninterior'
YT_SHORT = 'https://youtube.com/shorts/Nvqltlf9Um4'
SAME_AS = [IG, YT, FB]

CSS_TEXT = ''

def read_css():
    with open(os.path.join(ROOT, 'style.css'), encoding='utf-8') as f:
        full = f.read()
    return full.split('\n.crumbs{')[0]

EXTRA_CSS = """
.crumbs{font-size:13px;color:var(--muted);padding:14px var(--pad) 0}
.crumbs a{color:var(--muted)}
.page-hero{background:var(--cream);padding:40px var(--pad) 36px}
.page-hero h1{font-size:40px}
.lede{color:var(--muted);font-size:18px;line-height:1.65;margin-top:14px;max-width:720px}
.btn-row{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.btn-row .btn{display:inline-block;padding:14px 22px}
.two{display:grid;gap:30px}
.card{background:#fff;border:1px solid var(--line);border-radius:6px;padding:24px}
.card h3{font-family:Georgia,serif;font-weight:400;font-size:21px;margin-bottom:8px}
.card p{color:var(--muted);font-size:15px;line-height:1.6}
.ticks{list-style:none;display:grid;gap:12px;margin-top:16px}
.ticks li{padding-left:28px;position:relative;color:#2c3530;line-height:1.55}
.ticks li:before{content:"";position:absolute;left:0;top:7px;width:12px;height:12px;border-radius:50%;background:var(--gold2)}
.faq details{border-top:1px solid var(--line);padding:18px 0}
.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{font-weight:700;cursor:pointer;font-size:17px}
.faq details p{color:var(--muted);margin-top:10px;line-height:1.65}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.chips a{background:#fff;border:1px solid var(--line);padding:10px 14px;border-radius:20px;text-decoration:none;font-size:14px}
.article{padding:40px var(--pad) 60px;max-width:820px}
.article h2{font-family:Georgia,serif;font-size:28px;margin:34px 0 12px;font-weight:400}
.article p,.article li{color:#2c3530;line-height:1.75;margin-bottom:14px;font-size:17px}
.article ol,.article ul{padding-left:22px}
.meta{font-size:13px;color:var(--muted);margin-top:10px}
.map{width:100%;height:320px;border:0;border-radius:6px;margin-top:20px}
.lang{font-size:13px;font-weight:700;text-decoration:none;border:1px solid var(--line);padding:9px 12px;border-radius:3px;margin-right:8px}
.hi{font-family:"Nirmala UI","Noto Sans Devanagari",Arial,sans-serif}
.foot-links{display:flex;flex-wrap:wrap;gap:16px;margin-top:14px}
.foot-links a{color:#d9a86a}
@media (min-width:900px){
  .page-hero{padding:60px var(--pad) 50px}
  .page-hero h1{font-size:56px}
  .two{grid-template-columns:1fr 1fr;align-items:start}
  .cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
  .cards2{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
  .map{height:380px}
  .article{margin:0 auto}
}
.cards3,.cards2{display:grid;gap:20px}
"""


EXTRA_CSS += """
:root{--shadow-1:0 1px 2px rgba(20,30,26,.06),0 10px 26px -10px rgba(20,30,26,.22);--shadow-2:0 2px 6px rgba(20,30,26,.08),0 30px 60px -20px rgba(20,30,26,.42);--gold-grad:linear-gradient(135deg,#f3dba8,#b5813f 60%,#8a5a22)}
body{background:radial-gradient(1200px 600px at 85% -10%,#f6efe2 0,transparent 60%),radial-gradient(900px 500px at -10% 35%,#e8efe9 0,transparent 55%),var(--paper);perspective:1400px}
header{background:rgba(247,243,236,.7);backdrop-filter:blur(14px) saturate(1.4);-webkit-backdrop-filter:blur(14px) saturate(1.4);box-shadow:0 12px 30px -20px rgba(20,30,26,.45);border-bottom:1px solid rgba(181,129,63,.28)}
.hero,.page-hero{position:relative;overflow:hidden;background:linear-gradient(160deg,#f8f2e7 0%,#eef3ee 100%)}
.hero::before,.page-hero::before{content:"";position:absolute;width:520px;height:520px;right:-170px;top:-140px;border-radius:50%;background:radial-gradient(circle at 30% 30%,rgba(217,168,106,.5),rgba(217,168,106,0) 65%);animation:float3d 9s ease-in-out infinite;pointer-events:none}
.hero::after{content:"";position:absolute;width:380px;height:380px;left:-140px;bottom:-160px;border-radius:50%;background:radial-gradient(circle,rgba(27,43,37,.2),rgba(27,43,37,0) 65%);animation:float3d 11s ease-in-out infinite reverse;pointer-events:none}
.hero>*,.page-hero>*{position:relative;z-index:1}
h1{text-shadow:0 1px 0 rgba(255,255,255,.7)}
.eyebrow{display:inline-flex;align-items:center;gap:10px}
.eyebrow::before{content:"";width:26px;height:1px;background:var(--gold2)}
.hero-img{transform:perspective(1400px) rotateY(-7deg) rotateX(3deg);box-shadow:var(--shadow-2);border:1px solid rgba(255,255,255,.8);transition:transform .9s cubic-bezier(.2,.7,.2,1)}
.hero-img:hover{transform:perspective(1400px) rotateY(0) rotateX(0)}
.btn{box-shadow:0 1px 0 rgba(255,255,255,.18) inset,0 12px 24px -12px rgba(27,43,37,.7);transition:transform .25s,background .25s,box-shadow .25s}
.btn:hover{box-shadow:0 1px 0 rgba(255,255,255,.18) inset,0 18px 30px -12px rgba(27,43,37,.7)}
.btn:active{transform:translateY(1px) scale(.99)}
.btn.gold{background:var(--gold-grad);border-color:transparent;color:#1b2b25;box-shadow:0 12px 26px -12px rgba(181,129,63,.9)}
.stats div{background:linear-gradient(180deg,#fff,#faf6ee);box-shadow:var(--shadow-1);transition:transform .5s,box-shadow .5s}
.stats div:hover{transform:translateY(-6px) rotateX(5deg);box-shadow:var(--shadow-2)}
.feature{background:radial-gradient(900px 500px at 92% 0%,rgba(217,168,106,.2),transparent 60%),linear-gradient(160deg,#21352d,#15241f)}
.step{background:rgba(255,255,255,.04);border-radius:6px;padding:14px 16px 14px 18px;box-shadow:inset 0 1px 0 rgba(255,255,255,.06),0 14px 30px -18px rgba(0,0,0,.6)}
.feature .ph{box-shadow:0 30px 60px -24px rgba(0,0,0,.7);transform:perspective(1400px) rotateX(4deg);transition:transform .8s}
.feature .ph:hover{transform:perspective(1400px) rotateX(0)}
.svc{transition:transform .5s cubic-bezier(.2,.7,.2,1),box-shadow .5s,background .5s;border-radius:8px}
.svc:hover{transform:translateY(-6px) rotateX(3deg);box-shadow:var(--shadow-2);background:#fff;padding-left:18px;padding-right:18px}
.svc .n{box-shadow:var(--shadow-1);background:#fff}
h2.sec::after{content:"";display:block;width:56px;height:2px;background:var(--gold-grad);margin-top:14px;border-radius:2px}
.tile{transform-style:preserve-3d;transition:transform .5s cubic-bezier(.2,.7,.2,1),box-shadow .5s;box-shadow:var(--shadow-1)}
.tile:hover{box-shadow:var(--shadow-2)}
.tile .ph{transition:transform .6s}
.tile:hover .ph{transform:scale(1.05)}
.card{box-shadow:var(--shadow-1);transition:transform .5s,box-shadow .5s;background:linear-gradient(180deg,#fff,#faf7f1)}
.card:hover{box-shadow:var(--shadow-2)}
.banner{box-shadow:var(--shadow-2);transform:perspective(1400px) rotateX(3deg)}
.chips a{box-shadow:var(--shadow-1);transition:transform .3s,box-shadow .3s}
.chips a:hover{transform:translateY(-3px);box-shadow:var(--shadow-2)}
.row{transition:background .3s}
footer{background:linear-gradient(180deg,#1b2b25,#101b17);box-shadow:inset 0 1px 0 rgba(217,168,106,.35)}
.wa-float{box-shadow:0 16px 34px -12px rgba(31,122,76,.75)}
@keyframes float3d{0%,100%{transform:translate3d(0,0,0)}50%{transform:translate3d(-10px,-22px,0)}}
@media (prefers-reduced-motion:reduce){.hero::before,.hero::after,.page-hero::before{animation:none}.hero-img,.svc,.tile,.stats div,.banner,.feature .ph{transform:none!important;transition:none}}
"""

EXTRA_CSS += """
.hero-grid{display:grid;gap:34px;align-items:center}
.owner-card{margin:0 auto;width:190px;text-align:center}
.owner-card img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:50% 20%;border-radius:12px;border:4px solid #fff;box-shadow:var(--shadow-2);transform:perspective(900px) rotateY(-5deg);transition:transform .7s}
.owner-card:hover img{transform:perspective(900px) rotateY(0)}
.owner-card figcaption{font-size:13px;color:var(--muted);margin-top:12px;line-height:1.4}
.owner-card figcaption b{display:block;color:var(--green);font-family:Georgia,serif;font-size:17px;font-weight:400}
.about-wrap{background:linear-gradient(180deg,#fffdf9,#f7f2e9)}
.about{display:grid;gap:30px;align-items:start}
.about-photo{margin:0 auto}
.exp{background:var(--cream);border-left:3px solid var(--gold);padding:14px 16px;border-radius:6px;margin:20px 0;font-size:15px;color:#2c3530}
.exp em{color:#8a5a22}
.social-cards{display:grid;gap:10px;margin-top:22px}
.social-cards a{display:flex;justify-content:space-between;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);padding:14px 16px;border-radius:8px;text-decoration:none;box-shadow:var(--shadow-1);font-size:15px;transition:transform .3s,box-shadow .3s}
.social-cards a:hover{transform:translateY(-2px);box-shadow:var(--shadow-2)}
.social-cards a span:first-child{font-weight:700;color:var(--green)}
.social-cards a span:last-child{color:var(--muted);font-size:14px;overflow-wrap:anywhere;text-align:right}
@media (min-width:900px){
  .hero-grid{grid-template-columns:1fr 300px;gap:60px}
  .owner-card{width:300px;margin:0}
  .about{grid-template-columns:320px 1fr;gap:70px}
  .about-photo{width:320px;margin:0}
  .about-photo img{height:400px;aspect-ratio:auto}
}
"""

def prefix(depth):
    return '../' * depth

def head(lang, title, desc, path, depth, og_img, jsonld, alt_links=(), keywords=''):
    canon = BASE + path
    alts = ''.join(f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in alt_links)
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    kw = f'<meta name="keywords" content="{html.escape(keywords)}">' if keywords else ''
    p = prefix(depth)
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{kw}
<meta name="author" content="Rahman Interior">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="theme-color" content="#1b2b25">
<meta name="geo.region" content="IN-UP"><meta name="geo.placename" content="Mirzapur">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="Rahman Interior">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}{OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Rahman Interior logo: interior design in Mirzapur"><meta property="og:locale" content="{'hi_IN' if lang=='hi' else 'en_IN'}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}{OG_IMAGE}"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'%3E%3Crect width='10' height='10' fill='%231b2b25'/%3E%3C/svg%3E">
{ld}
<link rel="stylesheet" href="{prefix(depth)}style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(lang, depth, switch_href, switch_label, nav):
    p = prefix(depth)
    links = ''.join(f'<a href="{p}{href}">{label}</a>' for label, href in nav)
    cta = 'संपर्क करें' if lang == 'hi' else 'Get in touch'
    return f'''<header>
  <div class="bar">
    <a class="logo" href="{p}{'hi/' if lang=='hi' and depth==0 else ''}index.html">RAHMAN <span>INTERIOR</span></a>
    <div class="right">
      <a class="lang" href="{p}{switch_href}">{switch_label}</a>
      <a class="pill" href="{p}index.html#contact">{cta}</a>
      <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><i></i><i></i><i></i></button>
    </div>
  </div>
  <nav class="menu" id="menu">{links}</nav>
</header>
<main id="main">
'''

def footer(lang, depth):
    p = prefix(depth)
    if lang == 'hi':
        return f'''</main>
<footer class="hi">© रहमान इंटीरियर · मिर्ज़ापुर, उत्तर प्रदेश<br>घर, दफ़्तर और दुकानों के लिए इंटीरियर डिज़ाइन
<p class="web-line">वेबसाइट बनवाने के लिए कॉल या व्हाट्सऐप करें: <a href="tel:+918756680477">+91 87566 80477</a></p>
<div class="foot-links"><a href="{p}index.html#services">सेवाएँ</a><a href="{p}areas/mirzapur-interior-designer.html">मिर्ज़ापुर</a><a href="{p}guides/pvc-vs-gypsum-ceiling.html">गाइड</a><a href="{p}faq.html">सवाल-जवाब</a><a href="{p}index.html#contact">संपर्क</a></div></footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">व्हाट्सऐप</a>
<script src="{p}main.js"></script>
</body></html>
'''
    return f'''</main>
<footer>© Rahman Interior · Mirzapur, Uttar Pradesh<br>Interior design for homes, offices &amp; shops
<p class="web-line">Need a website for your business? Call or WhatsApp: <a href="tel:+918756680477">+91 87566 80477</a></p>
<div class="foot-links"><a href="{p}index.html#services">Services</a><a href="{p}areas/mirzapur-interior-designer.html">Mirzapur</a><a href="{p}guides/pvc-vs-gypsum-ceiling.html">Guides</a><a href="{p}faq.html">FAQ</a><a href="{p}index.html#contact">Contact</a></div></footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">WhatsApp us</a>
<script src="{p}main.js"></script>
</body></html>
'''

def crumbs(items, depth):
    p = prefix(depth)
    parts = []
    for i, (label, href) in enumerate(items):
        if href:
            parts.append(f'<a href="{p}{href}">{html.escape(label)}</a>')
        else:
            parts.append(html.escape(label))
    trail = ' › '.join(parts)
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": label, "item": BASE + (href or '')}
        for i, (label, href) in enumerate(items)]}
    return f'<nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>', bc

def faq_html(items, depth=None):
    out = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in items)
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return f'<div class="faq">{out}</div>', schema

def contact_block(lang):
    enq_en = f'''<form class="enq" id="enq" data-wa="{WA}" novalidate>
    <h3 class="enq-title">Quick enquiry</h3>
    <label>Your name<input name="name" required autocomplete="name"><span class="err"></span></label>
    <label>Phone / WhatsApp number<input type="tel" name="phone" required autocomplete="tel"><span class="err"></span></label>
    <div class="pair"><label>Project type<select name="type" required><option value="">Choose one</option><option>Home interior</option><option>Office interior</option><option>Shop or showroom</option><option>PVC or gypsum ceiling</option><option>Wall panels</option><option>Lighting design</option><option>Other</option></select><span class="err"></span></label>
    <label>Area in Mirzapur (optional)<input name="area"></label></div>
    <label>Tell us about the room or shop (optional)<textarea name="details"></textarea></label>
    <button class="btn" type="submit">Send on WhatsApp</button>
    <p class="ok">Opening WhatsApp with your message…</p>
  </form>'''
    enq_hi = f'''<form class="enq" id="enq" data-wa="{WA}" novalidate>
    <h3 class="enq-title">त्वरित पूछताछ</h3>
    <label>आपका नाम<input name="name" required autocomplete="name"><span class="err"></span></label>
    <label>फ़ोन / व्हाट्सऐप नंबर<input type="tel" name="phone" required autocomplete="tel"><span class="err"></span></label>
    <div class="pair"><label>प्रोजेक्ट का प्रकार<select name="type" required><option value="">एक चुनें</option><option>घर का इंटीरियर</option><option>ऑफ़िस इंटीरियर</option><option>दुकान या शोरूम</option><option>PVC या जिप्सम सीलिंग</option><option>वॉल पैनल</option><option>लाइटिंग डिज़ाइन</option><option>अन्य</option></select><span class="err"></span></label>
    <label>मिर्ज़ापुर में इलाका (वैकल्पिक)<input name="area"></label></div>
    <label>कमरे या दुकान के बारे में बताएँ (वैकल्पिक)<textarea name="details"></textarea></label>
    <button class="btn" type="submit">व्हाट्सऐप पर भेजें</button>
    <p class="ok">आपका संदेश लेकर व्हाट्सऐप खुल रहा है…</p>
  </form>'''
    if lang == 'hi':
        return f'''<section id="contact">
<div class="contact-grid"><div>
  <h2 class="sec hi">बताइए, आप क्या बनाना चाहते हैं।</h2>
  <p class="intro hi">घर, दफ़्तर या दुकान के प्रोजेक्ट पर बात करने के लिए फ़ोन या व्हाट्सऐप करें।</p>
  <a class="wa" href="{WA}" target="_blank" rel="noopener">व्हाट्सऐप पर संदेश भेजें</a>
  <dl style="margin-top:20px">
    <div class="row"><dt>फ़ोन</dt><dd><a href="tel:+919555514520">{PHONE_TEL}</a></dd></div>
    <div class="row"><dt>ईमेल</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
    <div class="row"><dt>पता</dt><dd>लल्लन बाबू की गली, गणेश गंज, मिर्ज़ापुर, उत्तर प्रदेश 231001</dd></div>
  </dl>
</div>{enq_hi}</div>
</section>'''
    return f'''<section id="contact">
<div class="contact-grid"><div>
  <h2 class="sec">Tell us what you're planning.</h2>
  <p class="intro">Call, WhatsApp or email Rahman Interior to discuss a home, office or shop project.</p>
  <a class="wa" href="{WA}" target="_blank" rel="noopener">Message on WhatsApp</a>
  <dl style="margin-top:20px">
    <div class="row"><dt>PHONE</dt><dd><a href="tel:+919555514520">{PHONE_TEL}</a></dd></div>
    <div class="row"><dt>EMAIL</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
    <div class="row"><dt>ADDRESS</dt><dd>{ADDRESS}</dd></div>
    <div class="row"><dt>HOURS</dt><dd>Always open, as listed on Facebook</dd></div>
  </dl>
  <a class="maps" href="https://www.google.com/maps/search/?api=1&amp;query=Lallan+Babu+Ki+Gali+Ganesh+Ganj+Mirzapur" target="_blank" rel="noopener">Open location in Google Maps →</a>
</div>{enq_en}</div>
</section>'''

OG_IMAGE = 'og-image.png'
BUSINESS_ID = BASE + '#business'
BUSINESS = {"@type": "InteriorDesigner", "@id": BUSINESS_ID, "name": "Rahman Interior", "url": BASE, "image": BASE + OG_IMAGE,
    "telephone": PHONE_TEL, "email": EMAIL, "priceRange": "$$",
    "address": {"@type": "PostalAddress", "streetAddress": "Lallan Babu Ki Gali, Ganesh Ganj", "addressLocality": "Mirzapur",
                "addressRegion": "Uttar Pradesh", "postalCode": "231001", "addressCountry": "IN"},
    "areaServed": [{"@type": "City", "name": "Mirzapur"}, {"@type": "AdministrativeArea", "name": "Mirzapur district"}],
    "sameAs": SAME_AS}

def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)
    return path

def img(src, alt, cls='ph-img', lazy=True):
    l = ' loading="lazy"' if lazy else ''
    return f'<img class="{cls}" src="{src}" alt="{html.escape(alt)}"{l}>'

SERVICE_NAV = [("Services", "index.html#services"), ("Selected work", "index.html#work"),
               ("Areas", "areas/mirzapur-interior-designer.html"), ("Guides", "guides/pvc-vs-gypsum-ceiling.html"),
               ("FAQ", "faq.html"), ("Contact", "index.html#contact")]
HI_NAV = [("सेवाएँ", "index.html#services"), ("काम", "index.html#work"), ("मिर्ज़ापुर", "areas/mirzapur-interior-designer.html"),
          ("गाइड", "guides/pvc-vs-gypsum-ceiling.html"), ("सवाल-जवाब", "faq.html"), ("संपर्क", "index.html#contact")]

# ---------------- Services (English) ----------------

HERO_SLIDES = [
    ('home-interior-living-room-mirzapur.jpg', 'living room with warm ceiling lights and a neutral sofa'),
    ('office-reception-interior-mirzapur.jpg', 'office reception with a marble front desk and warm lighting'),
    ('pvc-ceiling-wood-tone-mirzapur.jpg', 'PVC wood-tone ceiling with spotlights'),
    ('stretch-ceiling-light-mirzapur.jpg', 'stretch ceiling with a recessed light panel'),
    ('bedroom-led-lighting-mirzapur.jpg', 'bedroom with purple and gold LED ceiling lighting'),
    ('shop-interior-marble-mirzapur.jpg', 'shop interior with a marble reception desk'),
    ('wall-panel-installation-mirzapur.jpg', 'wall panel installation'),
    ('wood-slat-feature-wall-mirzapur.jpg', 'feature wall with warm strip lighting'),
]

SERVICES = [
 dict(slug='home-interiors', name='Home Interior Design', h1='Home interior design in Mirzapur',
      short='Interior styling and finishing for bedrooms, living areas and other home spaces.',
      img='img/home-interior-living-room-mirzapur.jpg', alt='living room with warm ceiling lights and a neutral sofa',
      intro='Rahman Interior helps families in Mirzapur plan and finish their homes, from the look of a single room to the full interior. We discuss layout, finishes and lighting before any work begins, so the result matches how you actually live.',
      includes=['Bedroom and living room interior styling', 'Ceiling and wall finishes', 'Layout and furniture planning', 'Lighting plan for each room', 'On-site finishing and installation'],
      faqs=[('Do you design only bedrooms, or whole homes?', 'Both. We work on single rooms such as a bedroom or living room, and on complete homes.'),
            ('Can I see examples of your home work?', 'Yes. Our Facebook and Instagram pages show project photos and videos. Ask us on WhatsApp for examples close to your style.'),
            ('Do you handle the lighting too?', 'Yes. Lighting and ceiling details are planned together with the room design.')]),
 dict(slug='office-shop-interiors', name='Office, Shop & Mall Interiors', h1='Office, shop and mall interior design in Mirzapur',
      short='Interior design and site execution for shops, offices and commercial spaces.',
      img='img/office-reception-interior-mirzapur.jpg', alt='office reception with a marble front desk and warm lighting',
      intro='A shop or office has to look good and work well for customers and staff. Rahman Interior designs and builds commercial interiors in and around Mirzapur, from the first layout to the finished space.',
      includes=['Shop and showroom interior design', 'Office reception and cabin design', 'Mall and retail fit-out', 'Ceiling and wall panel work', 'Site execution and finishing'],
      faqs=[('Do you design shops that are already open?', 'Yes. We can refresh or re-fit an active shop, usually with a plan for working around business hours.'),
            ('Do you do the electrical lighting work?', 'We plan the lighting design and coordinate the ceiling and lighting elements. Tell us the scope when you contact us.'),
            ('Can you work on a small shop?', 'Yes. We take on small shops as well as larger spaces.')]),
 dict(slug='pvc-ceiling-wall-panels', name='PVC Ceilings & Wall Panels', kw=['PVC panel ceiling Mirzapur','wall panel design Mirzapur','PVC false ceiling Mirzapur'], h1='PVC ceilings and wall panels in Mirzapur',
      short='PVC ceiling installation and decorative wall-panel work.',
      img='img/pvc-ceiling-wood-tone-mirzapur.jpg', alt='PVC wood-tone ceiling with spotlights',
      intro='PVC ceilings and wall panels are a practical way to update a room. Rahman Interior installs them for homes and shops, including a shop ceiling and wall-panel transformation completed in three days.',
      includes=['PVC ceiling installation', 'Decorative wall-panel work', 'Ceiling lights and spotlights fitted into the design', 'Finishing around doors, windows and corners', 'Site cleaning after installation'],
      faqs=[('How long does a PVC ceiling take?', 'It depends on the size and design. A shop ceiling and wall-panel transformation has been completed in three days, as shown on our Facebook page.'),
            ('Are PVC ceilings and wall panels suitable for shops?', 'Yes. They are used in many shops and offices because they are easy to clean and fast to install.'),
            ('Can you match a wall panel to my existing décor?', 'Yes. We discuss colours, grain and finish with you before the work starts.')]),
 dict(slug='gypsum-stretch-ceilings', name='Gypsum & Stretch Ceilings', kw=['false ceiling Mirzapur','false ceiling design Mirzapur','stretch ceiling Mirzapur price guide','POP ceiling Mirzapur'], h1='Gypsum and stretch ceilings in Mirzapur',
      short='Ceiling design options including gypsum work and stretch ceilings.',
      img='img/stretch-ceiling-light-mirzapur.jpg', alt='stretch ceiling with a recessed light panel',
      intro='Gypsum and stretch ceilings give a clean, modern finish and make room for cove lighting and feature designs. Rahman Interior plans the ceiling design around your room and the lighting you want.',
      includes=['Gypsum false ceiling design', 'Stretch ceiling options', 'Cove and recessed lighting layouts', 'Feature ceilings for living rooms and bedrooms', 'Finishing and installation on site'],
      faqs=[('What is the difference between gypsum and stretch ceilings?', 'Gypsum ceilings are built on site from gypsum boards and give a smooth finish. Stretch ceilings are a stretched membrane fixed to a frame. We explain which suits your room.'),
            ('Can you add lighting to a gypsum ceiling?', 'Yes. Cove lights and recessed lights are commonly built into gypsum designs.'),
            ('Which is better for a bedroom?', 'Both work well. We recommend based on your room size, the lighting you want and how you use the space.')]),
 dict(slug='lighting-ceiling-details', name='Lighting & Ceiling Details', h1='Lighting and ceiling design in Mirzapur',
      short='Lighting elements and ceiling finishes that complement the overall interior design.',
      img='img/bedroom-led-lighting-mirzapur.jpg', alt='bedroom with purple and gold LED ceiling lighting',
      intro='Good lighting changes how a room feels. Rahman Interior plans the lighting and ceiling details together, so the light supports the design and the way you use each space.',
      includes=['LED strip and cove lighting', 'Recessed and feature light layouts', 'Ceiling finishes that match the room', 'Colour temperature suggestions', 'Installation with the ceiling work'],
      faqs=[('Can you add colour-changing LED lights?', 'Yes. We can plan colour LED strips for bedrooms and feature areas. Tell us what mood you want.'),
            ('Do you only do ceilings?', 'No. Lighting is planned with walls, furniture and the rest of the interior.'),
            ('Will the lights be warm or cool?', 'We suggest the colour temperature based on the room. Warm light suits bedrooms and living rooms; cooler light often suits offices.')]),
 dict(slug='on-site-installation', name='On-Site Interior Work', h1='On-site interior work and installation in Mirzapur',
      short='Interior finishing and installation at the project location.',
      img='img/shop-interior-marble-mirzapur.jpg', alt='shop interior with a marble reception desk',
      intro='Design only works when it is built well. Rahman Interior carries out interior finishing and installation at your location, following the plan agreed with you.',
      includes=['Site survey and measurement', 'Wall panel and ceiling installation', 'Finishing and fit-out', 'Scope, schedule and site location agreed in advance', 'Clean handover of the finished space'],
      faqs=[('Do you work outside Mirzapur city?', 'We work in Mirzapur and nearby areas. Contact us with your location and we will confirm.'),
            ('Who decides the schedule?', 'We agree the schedule with you when we confirm the scope, so the work fits your plans.'),
            ('Do you come to my site before quoting?', 'We discuss the space, work type and site location first. For a site visit, contact us to arrange it.')]),
]

def service_page(s):
    path = f"services/{s['slug']}.html"
    title = f"{s['h1']} | Rahman Interior"
    desc = f"{s['short']} {s['name']} by Rahman Interior in Mirzapur, Uttar Pradesh. Call {PHONE_TEL}."
    cr, bc = crumbs([("Home", "index.html"), ("Services", "index.html#services"), (s['name'], None)], 1)
    fq, fs = faq_html(s['faqs'])
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": s['name'], "serviceType": s['name'],
                  "description": s['short'], "provider": {"@id": BUSINESS_ID},
                  "areaServed": {"@type": "City", "name": "Mirzapur"},
                  "url": BASE + path}
    related = ''.join(f'<a href="{t["slug"]}.html">{html.escape(t["name"])}</a>' for t in SERVICES if t['slug'] != s['slug'])
    body = f'''{header('en', 1, 'hi/index.html', 'हिन्दी', SERVICE_NAV)}
{cr}
<section class="page-hero">
  <div class="eyebrow">Rahman Interior · Mirzapur</div>
  <h1>{html.escape(s['h1'])}</h1>
  <p class="lede">{html.escape(s['intro'])}</p>
  <div class="btn-row"><a class="btn" href="../index.html#contact">Discuss your project</a><a class="btn line" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div>
</section>
<section>
  <div class="two">
    <div>{img('../' + s['img'], s['alt'], cls='ph-img', lazy=False).replace('<img ', '<img style="height:360px;border-radius:6px" ')}</div>
    <div>
      <h2 class="sec">What's included</h2>
      <ul class="ticks">{''.join(f'<li>{html.escape(x)}</li>' for x in s['includes'])}</ul>
    </div>
  </div>
</section>
<section class="work">
  <div class="eyebrow g">How the work runs</div>
  <h2 class="sec">Plan. Confirm. Build.</h2>
  <div class="cards3" style="margin-top:20px">
    <div class="card"><h3>1 · Plan</h3><p>Tell us about the space, the type of work and the site location.</p></div>
    <div class="card"><h3>2 · Confirm</h3><p>We review your requirements and confirm scope, materials, timeline and pricing with you.</p></div>
    <div class="card"><h3>3 · Build</h3><p>We carry out the work on site and hand over the finished space.</p></div>
  </div>
</section>
<section>
  <div class="eyebrow g">Questions</div>
  <h2 class="sec">{html.escape(s['name'])}: common questions</h2>
  {fq}
</section>
<section>
  <h2 class="sec">Other services</h2>
  <div class="chips">{related}<a href="../faq.html">All questions</a></div>
</section>
{contact_block('en')}
{footer('en', 1)}'''
    jsonld = [BUSINESS, svc_schema, bc, fs]
    head_txt = head('en', title, desc, path, 1, 'img/' + s['img'].split('/')[-1] if False else s['img'], jsonld,
                    alt_links=[('en-IN', BASE + path)], keywords=f"{s['name']} Mirzapur, {s['h1']}, interior designer Mirzapur, " + ', '.join(s.get('kw', [])))
    return write(path, head_txt + body)

# ---------------- Areas ----------------
AREAS = [
 dict(slug='mirzapur-interior-designer', name='Mirzapur', h1='Interior designer in Mirzapur, Uttar Pradesh',
      desc='Rahman Interior designs and builds homes, offices and shops across Mirzapur city and nearby areas.',
      intro='Rahman Interior is based in Mirzapur and works on homes, offices and shops across the city and nearby areas. From ceiling and wall finishes to lighting and on-site fit-out, we handle the full interior.',
      points=['Home and family interiors', 'Office, shop and mall fit-outs', 'PVC ceilings and wall panels', 'Gypsum and stretch ceilings', 'Lighting and ceiling design', 'On-site installation']),
 dict(slug='ganesh-ganj-interior-designer', name='Ganesh Ganj, Mirzapur', h1='Interior designer in Ganesh Ganj, Mirzapur',
      desc='Interior design and on-site fit-out in Ganesh Ganj, Mirzapur, from Rahman Interior at Lallan Babu Ki Gali.',
      intro='Our studio is in Lallan Babu Ki Gali, Ganesh Ganj, Mirzapur. If you are in Ganesh Ganj or nearby, you can visit us, call or send a WhatsApp message to plan your home, office or shop.',
      points=['Visit us at Lallan Babu Ki Gali', 'Quick WhatsApp replies', 'Home, office and shop interiors', 'PVC and gypsum ceiling work', 'Lighting and wall finishes', 'Site visits arranged on request']),
]

def area_page(a):
    path = f"areas/{a['slug']}.html"
    title = f"{a['h1']} | Rahman Interior"
    cr, bc = crumbs([("Home", "index.html"), ("Areas", None), (a['name'], None)], 1)
    fq, fs = faq_html([
        (f"Do you work in {a['name']}?", f"Yes. Rahman Interior works in {a['name']} and nearby areas. Call {PHONE_TEL} to confirm your location."),
        ("Do you offer a site visit?", "Yes. Contact us to arrange a site visit before we confirm the scope and pricing."),
        ("How do I start?", "Call, WhatsApp or email us with your space, the type of work and your location. We will get back to you to plan the next step.")])
    map_src = 'https://www.google.com/maps?q=Lallan+Babu+Ki+Gali+Ganesh+Ganj+Mirzapur&output=embed'
    body = f'''{header('en', 1, 'hi/index.html', 'हिन्दी', SERVICE_NAV)}
{cr}
<section class="page-hero">
  <div class="eyebrow">Rahman Interior · Areas we serve</div>
  <h1>{html.escape(a['h1'])}</h1>
  <p class="lede">{html.escape(a['intro'])}</p>
  <div class="btn-row"><a class="btn" href="../index.html#contact">Discuss your project</a><a class="btn line" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div>
</section>
<section>
  <h2 class="sec">What we do in {html.escape(a['name'])}</h2>
  <ul class="ticks">{''.join(f'<li>{html.escape(p)}</li>' for p in a['points'])}</ul>
  <div class="chips">{''.join(f'<a href="../services/{s["slug"]}.html">{html.escape(s["name"])}</a>' for s in SERVICES)}</div>
</section>
<section>
  <h2 class="sec">Find us</h2>
  <p class="intro">{html.escape(ADDRESS)}</p>
  <iframe class="map" title="Map of Rahman Interior, Mirzapur" src="{map_src}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</section>
<section>
  <h2 class="sec">Questions</h2>
  {fq}
</section>
{contact_block('en')}
{footer('en', 1)}'''
    local = {"@context": "https://schema.org", "@type": "InteriorDesigner", "@id": BASE + path + "#local",
             "name": f"Rahman Interior - {a['name']}", "url": BASE + path, "telephone": PHONE_TEL,
             "address": BUSINESS["address"], "parentOrganization": {"@id": BUSINESS_ID},
             "areaServed": {"@type": "City", "name": "Mirzapur"}}
    head_txt = head('en', title, a['desc'], path, 1, 'hero.jpg', [BUSINESS, local, bc, fs],
                    alt_links=[('en-IN', BASE + path)], keywords=f"interior designer {a['name']}, interior design Mirzapur, home interior Mirzapur, office interior Mirzapur, shop interior Mirzapur")
    return write(path, head_txt + body)

# ---------------- Guides ----------------
GUIDES = [

 dict(slug='false-ceiling-designs-small-room', title='False ceiling designs for small rooms in Mirzapur',
      desc='Simple false ceiling ideas for small rooms and flats in Mirzapur, and how to keep a small room looking open.',
      sections=[
        ('Keep the design simple', ['In a small room, a plain border with a single recessed light line looks cleaner than many layers.', 'Light colours on the ceiling make the room feel taller.']),
        ('Choose the right material', ['PVC and gypsum are the two common options for false ceilings in Mirzapur. Read our guide comparing them to choose.', 'A stretch ceiling gives a smooth, seamless look.']),
        ('Add light, not clutter', ['Cove or LED strip lighting along the edge makes a small room feel larger.', 'Use warm light in bedrooms and brighter light in kitchens and study areas.']),
        ('Plan before you build', ['Measure the room height first, so the ceiling does not make the room feel low.', 'Ask for a site visit to check the design against the space.'])]),
 dict(slug='wall-panel-ideas-shop', title='Wall panel ideas for shops and showrooms in Mirzapur',
      desc='Wall panel ideas for shops and showrooms in Mirzapur: choosing finishes, colours and layouts that suit a retail space.',
      sections=[
        ('Start with the brand', ['Pick a colour and grain that matches your shop name and products.', 'Keep a consistent finish across the main display wall.']),
        ('Use panels to guide customers', ['A feature wall behind the counter draws the eye.', 'Panels in a different colour can mark the entrance or the billing area.']),
        ('Think about cleaning and wear', ['PVC wall panels are easy to clean and suit busy shop floors.', 'Choose a finish that does not show fingerprints in high-touch areas.']),
        ('Combine panels with lighting', ['Spotlights on the panels bring out texture and colour.', 'Plan the lighting with the wall design, not after it.'])]),
 dict(slug='pvc-vs-gypsum-ceiling', title='PVC ceiling or gypsum ceiling: which is right for your room?',
      desc='A plain-language guide to choosing between PVC and gypsum ceilings for homes and shops in Mirzapur.',
      sections=[
        ('What each ceiling is', ['A PVC ceiling uses panels made from PVC, often in wood-tone or plain finishes. It is light, quick to fit and easy to clean.',
                                  'A gypsum ceiling is built on site from gypsum boards on a metal frame. It gives a smooth finish and makes room for cove lights and layered designs.']),
        ('Where PVC works well', ['Shops, offices and rooms where speed and cleaning matter.', 'Spaces with a wood-tone or panel look.', 'Quick updates where the existing ceiling is in good shape.']),
        ('Where gypsum works well', ['Living rooms and bedrooms with cove lighting or feature ceilings.', 'Designs with curves, layers and recessed lights.', 'Rooms where a smooth, painted finish suits the décor.']),
        ('How to decide', ['Think about the room: a shop, a bedroom and a kitchen have different needs.', 'Decide how much you want to change the look and the lighting.', 'Ask for a site visit so the choice fits your room and budget.'])]),
 dict(slug='plan-shop-interior-5-steps', title='How to plan a shop interior in 5 steps',
      desc='Five practical steps to plan a shop or showroom interior in Mirzapur, from layout to on-site fit-out.',
      sections=[
        ('1. Define how customers move', ['Sketch the entrance, the walkway and the billing or reception point.', 'Note where customers stop, look and buy.']),
        ('2. Plan the lighting and ceiling', ['Choose a ceiling type that suits the shop: PVC for quick, clean updates; gypsum for layered designs.', 'Place lights over displays and the counter.']),
        ('3. Choose wall finishes', ['Wall panels can make a shop feel fresh and are fast to install.', 'Keep the colour and grain consistent with your brand.']),
        ('4. Set the schedule', ['Agree the work plan so the shop can stay open where possible.', 'Confirm the scope, materials and timeline before work starts.']),
        ('5. Finish and check', ['Check lighting, panel joints and the final layout on site.', 'Clean the space and review it with the owner before handover.'])]),
]

def guide_page(g):
    path = f"guides/{g['slug']}.html"
    title = f"{g['title']} | Rahman Interior"
    cr, bc = crumbs([("Home", "index.html"), ("Guides", None), (g['title'], None)], 1)
    secs = ''.join(f'<h2>{html.escape(h)}</h2>' + ''.join(f'<p>{html.escape(p)}</p>' for p in ps) for h, ps in g['sections'])
    art = {"@context": "https://schema.org", "@type": "Article", "headline": g['title'], "description": g['desc'],
           "author": {"@type": "Organization", "name": "Rahman Interior"}, "publisher": {"@id": BUSINESS_ID},
           "datePublished": TODAY, "dateModified": TODAY, "mainEntityOfPage": BASE + path,
           "image": BASE + "hero.jpg"}
    body = f'''{header('en', 1, 'hi/index.html', 'हिन्दी', SERVICE_NAV)}
{cr}
<article class="article">
  <h1>{html.escape(g['title'])}</h1>
  <p class="meta">By Rahman Interior · Mirzapur · Updated {TODAY}</p>
  <p>{html.escape(g['desc'])}</p>
  {secs}
  <h2>Ready to plan your space?</h2>
  <p>Call, WhatsApp or email Rahman Interior and tell us about your room or shop. We will confirm the scope with you first.</p>
  <div class="btn-row"><a class="btn" href="../index.html#contact">Contact us</a><a class="btn line" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div>
</article>
{footer('en', 1)}'''
    head_txt = head('en', title, g['desc'], path, 1, 'hero.jpg', [BUSINESS, art, bc],
                    alt_links=[('en-IN', BASE + path)], keywords=f"interior design guide Mirzapur, {g['title']}")
    return write(path, head_txt + body)

# ---------------- FAQ ----------------
FAQ = [
 ("Do you work outside Mirzapur?", "We work in Mirzapur and nearby areas. Contact us with your location and we will confirm."),
 ("How do I start a project?", "Share the space, the type of work and the site location. We review your requirements and confirm the scope, materials, timeline and pricing with you."),
 ("Do you do PVC ceilings and wall panels?", "Yes. PVC ceiling installation and decorative wall-panel work are part of our services."),
 ("Do you install stretch and gypsum ceilings?", "Yes. We offer gypsum ceiling design and stretch ceiling options, based on your brief."),
 ("Do you design shops and offices?", "Yes. We design and build interiors for shops, offices and malls."),
 ("Do you work on site?", "Yes. We carry out interior finishing and installation at your location, on the agreed schedule."),
 ("Can you quote a price?", "Pricing depends on the space and the work. We confirm pricing with you after we review your requirements."),
 ("How can I contact Rahman Interior?", f"Call or WhatsApp {PHONE_TEL}, or email {EMAIL}. The studio is at {ADDRESS}."),
]

def faq_page():
    path = 'faq.html'
    title = 'Interior design FAQ, Mirzapur | Rahman Interior'
    desc = 'Answers to common questions about interior design, PVC ceilings, wall panels, gypsum ceilings and on-site work from Rahman Interior in Mirzapur.'
    cr, bc = crumbs([("Home", "index.html"), ("FAQ", None)], 0)
    fq, fs = faq_html(FAQ)
    body = f'''{header('en', 0, 'hi/index.html', 'हिन्दी', SERVICE_NAV)}
{cr}
<section class="page-hero">
  <div class="eyebrow">Rahman Interior</div>
  <h1>Frequently asked questions</h1>
  <p class="lede">Answers to the questions people ask us most about interior design, ceilings, wall panels and on-site work in Mirzapur.</p>
</section>
<section>{fq}</section>
{contact_block('en')}
{footer('en', 0)}'''
    head_txt = head('en', title, desc, path, 0, 'hero.jpg', [BUSINESS, bc, fs],
                    alt_links=[('en-IN', BASE + path)], keywords='interior design FAQ Mirzapur, PVC ceiling questions, gypsum ceiling questions')
    return write(path, head_txt + body)

# ---------------- Home (English) ----------------
TILES = [
 ('ceiling', 'Stretch ceiling & light', 'Ceiling detail', 'img/stretch-ceiling-light-mirzapur.jpg', 'stretch ceiling with recessed light', False),
 ('home', 'Bedroom & lighting', 'Home interior', 'img/bedroom-led-lighting-mirzapur.jpg', 'bedroom with LED ceiling lighting', False),
 ('site', 'Interior installation', 'Site work', 'img/wall-panel-installation-mirzapur.jpg', 'wall panel installation', False),
 ('site', 'Interior project', 'Site work', 'img/shop-interior-marble-mirzapur.jpg', 'shop interior with marble desk', False),
 ('ceiling', 'PVC ceiling & lights', 'Ceiling work', 'img/pvc-ceiling-wood-tone-mirzapur.jpg', 'PVC ceiling with spotlights', True),
]

def home_page(lang='en'):
    hi = lang == 'hi'
    path = 'hi/index.html' if hi else 'index.html'
    depth = 1 if hi else 0
    if hi:
        title = 'रहमान इंटीरियर | मिर्ज़ापुर में इंटीरियर डिज़ाइन'
        desc = 'मिर्ज़ापुर, उत्तर प्रदेश में घर, दफ़्तर और दुकान के इंटीरियर डिज़ाइन, PVC सीलिंग, वॉल पैनल, जिप्सम और स्ट्रेच सीलिंग, लाइटिंग और साइट पर फ़िट-आउट।'
        h1 = 'ऐसी जगह जो आपकी लगे।'
        lead = 'मिर्ज़ापुर और आसपास के घर, दफ़्तर और दुकानों के लिए इंटीरियर डिज़ाइन और साइट पर फ़िट-आउट — सीलिंग और दीवार की फ़िनिश से लेकर लाइटिंग तक।'
        eyebrow = 'इंटीरियर डिज़ाइन · मिर्ज़ापुर, उत्तर प्रदेश'
        cta1, cta2 = 'अपने प्रोजेक्ट पर बात करें', 'काम देखें'
        svc_title = 'हम क्या करते हैं'
        svc_names = [('घर का इंटीरियर', 'home-interiors'), ('ऑफ़िस, दुकान और मॉल', 'office-shop-interiors'), ('PVC सीलिंग और वॉल पैनल', 'pvc-ceiling-wall-panels'), ('जिप्सम और स्ट्रेच सीलिंग', 'gypsum-stretch-ceilings'), ('लाइटिंग और सीलिंग डिज़ाइन', 'lighting-ceiling-details'), ('साइट पर इंटीरियर काम', 'on-site-installation')]
        work_title = 'चुनिंदा काम'
        steps = [('1 · योजना', 'कमरे या दुकान के बारे में बताएँ।'), ('2 · पुष्टि', 'दायरा, सामान, समय और कीमत आपके साथ तय करें।'), ('3 · निर्माण', 'साइट पर काम करके जगह तैयार करें।')]
        area_title = 'कहाँ सेवा देते हैं'
        faq_title = 'अक्सर पूछे जाने वाले सवाल'
        nav = HI_NAV
        switch = ('index.html', 'English')
        sch = dict(BUSINESS)
        sch['description'] = desc
        sch['inLanguage'] = 'hi-IN'
        jsonld = [sch]
        alts = [('hi-IN', BASE + 'hi/'), ('en-IN', BASE)]
        kw = 'इंटीरियर डिज़ाइन मिर्ज़ापुर, घर का इंटीरियर, PVC सीलिंग मिर्ज़ापुर, वॉल पैनल मिर्ज़ापुर, interior designer Mirzapur'
    else:
        title = 'Rahman Interior | Interior Designer in Mirzapur, Uttar Pradesh'
        desc = 'Rahman Interior in Mirzapur, Uttar Pradesh: home, office and shop interior design, PVC ceilings and wall panels, gypsum and stretch ceilings, lighting and on-site fit-out. Call +91 95555 14520.'
        h1 = 'Spaces made to feel like yours.'
        lead = 'Interior design and on-site fit-out work for homes, offices and shops in Mirzapur and nearby areas — from ceiling and wall finishes to lighting details.'
        eyebrow = 'Interior design · Mirzapur, Uttar Pradesh'
        cta1, cta2 = 'Discuss your project', 'Explore the work'
        svc_title = 'What we do'
        svc_names = [(s['name'], s['slug']) for s in SERVICES]
        work_title = 'Selected work'
        steps = [('1 · Plan', 'Discuss the space, work type and site location directly with Rahman Interior.'), ('2 · Confirm', 'Review requirements and confirm scope, materials, timeline and pricing with you.'), ('3 · Build', 'On-site finishing and installation at your location, on the agreed schedule.')]
        area_title = 'Where we work'
        faq_title = 'Common questions'
        nav = SERVICE_NAV
        switch = ('hi/index.html', 'हिन्दी')
        jsonld = [BUSINESS, {"@context": "https://schema.org", "@type": "Person", "name": "Rahman", "jobTitle": "Interior Designer", "worksFor": {"@id": BUSINESS_ID}, "image": BASE + "hero.jpg", "sameAs": SAME_AS, "knowsAbout": ["Interior design", "PVC ceilings", "Gypsum and stretch ceilings", "Lighting design", "Shop and office interiors"]}, {"@context": "https://schema.org", "@type": "WebSite", "name": "Rahman Interior", "url": BASE, "inLanguage": "en-IN"}]
        alts = [('en-IN', BASE), ('hi-IN', BASE + 'hi/')]
        kw = 'interior designer Mirzapur, interior design Mirzapur, PVC ceiling Mirzapur, wall panels Mirzapur, stretch ceiling Mirzapur, gypsum ceiling Mirzapur, shop interior Mirzapur, office interior Uttar Pradesh, home interior Mirzapur, LED ceiling lights'
    prefix_ = '../' if depth else ''
    owner_img = f'<img src="{prefix_}hero.jpg" alt="Rahman, owner of Rahman Interior, interior designer in Mirzapur" width="400" height="500" fetchpriority="high">'
    owner_name = 'रहमान' if hi else 'Rahman'
    hero_slides = ''.join('<img src="%simg/%s" alt="%s" width="800" height="1000"%s%s>' % (prefix_, f, html.escape(al), ' class="on"' if i == 0 else '', '' if i == 0 else ' loading="lazy"') for i, (f, al) in enumerate(HERO_SLIDES))
    owner_role = 'मालिक, रहमान इंटीरियर' if hi else 'Owner, Rahman Interior'
    if hi:
        about = f'''<section id="about" class="about-wrap">
  <div class="about">
    <figure class="owner-card about-photo">{owner_img}<figcaption><b>रहमान</b>मालिक, रहमान इंटीरियर</figcaption></figure>
    <div>
      <div class="eyebrow g">मालिक से मिलें</div>
      <h2 class="sec hi">रहमान, मिर्ज़ापुर में इंटीरियर डिज़ाइनर</h2>
      <p class="intro hi">रहमान घर, दफ़्तर, मॉल और दुकानों के इंटीरियर डिज़ाइन और निर्माण का काम करते हैं। साइट पर खुद काम करते हैं — सीलिंग और दीवार की फ़िनिश से लेकर लाइटिंग तक। हर जगह की योजना काम शुरू करने से पहले आपके साथ तय की जाती है।</p>
      <div class="exp hi"><b>15 वर्ष</b> का अनुभव: खाड़ी देशों (Gulf) और भारत में इंटीरियर काम, जिसमें साइट पर फ़िट-आउट, PVC और जिप्सम सीलिंग, और लाइटिंग डिज़ाइन शामिल हैं।</div>
      <div class="chips"><a href="{prefix_}services/home-interiors.html">घर का इंटीरियर</a><a href="{prefix_}services/office-shop-interiors.html">ऑफ़िस और दुकान</a><a href="{prefix_}services/pvc-ceiling-wall-panels.html">PVC सीलिंग</a><a href="{prefix_}services/gypsum-stretch-ceilings.html">जिप्सम और स्ट्रेच सीलिंग</a><a href="{prefix_}services/lighting-ceiling-details.html">लाइटिंग</a><a href="{prefix_}services/on-site-installation.html">साइट पर काम</a></div>
      <div class="social-cards">
        <a href="{WA}" target="_blank" rel="noopener"><span>व्हाट्सऐप</span><span>{PHONE_TEL}</span></a>
        <a href="{IG}" target="_blank" rel="noopener"><span>Instagram</span><span>@_rahmaninterior</span></a>
        <a href="{YT}" target="_blank" rel="noopener"><span>YouTube</span><span>@rahmaninterior</span></a>
        <a href="{FB}" target="_blank" rel="noopener"><span>Facebook</span><span>पेज देखें</span></a>
        <a href="mailto:{EMAIL}"><span>ईमेल</span><span>{EMAIL}</span></a>
      </div>
    </div>
  </div>
</section>'''
    else:
        about = f'''<section id="about" class="about-wrap">
  <div class="about">
    <figure class="owner-card about-photo">{owner_img}<figcaption><b>Rahman</b>Owner, Rahman Interior</figcaption></figure>
    <div>
      <div class="eyebrow g">Meet the owner</div>
      <h2 class="sec">Rahman, interior designer in Mirzapur</h2>
      <p class="intro">Rahman designs and builds interiors for homes, offices, malls and shops. He works hands-on on site, from ceiling and wall finishes to lighting, and plans each space with the client before work starts.</p>
      <div class="exp"><b>15 years</b> of experience: interior work in the Gulf countries and India, including on-site fit-out, PVC and gypsum ceilings, and lighting design.</div>
      <div class="chips"><a href="{prefix_}services/home-interiors.html">Home interiors</a><a href="{prefix_}services/office-shop-interiors.html">Office &amp; shop</a><a href="{prefix_}services/pvc-ceiling-wall-panels.html">PVC ceilings &amp; panels</a><a href="{prefix_}services/gypsum-stretch-ceilings.html">Gypsum &amp; stretch ceilings</a><a href="{prefix_}services/lighting-ceiling-details.html">Lighting design</a><a href="{prefix_}services/on-site-installation.html">On-site work</a></div>
      <div class="social-cards">
        <a href="{WA}" target="_blank" rel="noopener"><span>WhatsApp</span><span>{PHONE_TEL}</span></a>
        <a href="{IG}" target="_blank" rel="noopener"><span>Instagram</span><span>@_rahmaninterior</span></a>
        <a href="{YT}" target="_blank" rel="noopener"><span>YouTube</span><span>@rahmaninterior</span></a>
        <a href="{FB}" target="_blank" rel="noopener"><span>Facebook</span><span>Business page</span></a>
        <a href="mailto:{EMAIL}"><span>Email</span><span>{EMAIL}</span></a>
      </div>
    </div>
  </div>
</section>'''
    hdr = header(lang, depth, switch[0] if not depth else '../' + switch[0].replace('hi/', ''), switch[1], nav)
    # simplify: switch link relative to this page
    if not hi:
        hdr = header(lang, 0, 'hi/index.html', 'हिन्दी', nav)
    else:
        hdr = header(lang, 1, 'index.html', 'English', nav)
    svc_cards = ''.join(f'<a class="svc reveal" href="{prefix_}services/{slug}.html" style="display:block;text-decoration:none;color:inherit"><div class="n">0{i+1}</div><h3>{html.escape(n)}</h3><p>{html.escape(next((s["short"] for s in SERVICES if s["slug"]==slug), ""))}</p></a>' for i, (n, slug) in enumerate(svc_names))
    if hi:
        svc_cards = ''.join(f'<a class="svc reveal" href="{prefix_}services/{slug}.html" style="display:block;text-decoration:none;color:inherit"><div class="n">0{i+1}</div><h3 class="hi">{html.escape(n)}</h3></a>' for i, (n, slug) in enumerate(svc_names))
    tiles = ''.join(f'<a class="tile{" wide" if w else ""}" href="{prefix_}services/{ {"ceiling":"gypsum-stretch-ceilings","home":"home-interiors","site":"on-site-installation"}[f] }.html" style="display:block;text-decoration:none"><div class="ph">{img(prefix_ + src, alt)}</div><div class="cap"><span class="tag">{html.escape(tag)}</span><span class="t">{html.escape(t)}</span></div></a>' for f, t, tag, src, alt, w in TILES)
    area_links = ''.join(f'<a href="{prefix_}areas/{a["slug"]}.html">{html.escape(a["name"])}</a>' for a in AREAS)
    guide_links = ''.join(f'<a href="{prefix_}guides/{g["slug"]}.html">{html.escape(g["title"])}</a>' for g in GUIDES)
    step_cards = ''.join(f'<div class="step reveal"><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>' for a, b in steps)
    fq, fs = faq_html(FAQ[:4])
    body = f'''{hdr}
<style>{HERO_CSS}</style>
<div class="hero">
<div class="hero-grid"><div>
  <div class="eyebrow">{html.escape(eyebrow)}</div>
  <h1>{html.escape(h1)}</h1>
  <p class="lead">{html.escape(lead)}</p>
  <div class="btns"><a class="btn" href="{prefix_}#contact">{html.escape(cta1)}</a><a class="btn line" href="{prefix_}#work">{html.escape(cta2)}</a><a class="btn gold" href="{YT_SHORT}" target="_blank" rel="noopener">{'यूट्यूब शॉर्ट देखें' if hi else 'Watch our YouTube short'}</a></div>
  <div class="stats reveal">
    <div><b>{'घर' if hi else 'Homes'}</b>{'इंटीरियर और फ़िनिश' if hi else 'interiors and finishing'}</div>
    <div><b>{'दुकान' if hi else 'Shops'}</b>{'और दफ़्तर का फ़िट-आउट' if hi else 'and offices fit-out'}</div>
    <div><b>{'साइट पर' if hi else 'On-site'}</b>{'इंस्टॉलेशन काम' if hi else 'installation work'}</div>
  </div>
</div>

<div class="hero-side">
<div class="follow">
  <span>{'हमारा असली काम देखने के लिए हमें फ़ॉलो करें' if hi else 'Follow us to see our real work'}</span>
  <div class="follow-icons">
    <a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/></svg></a>
    <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg></a>
    <a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22.5 6.4a2.8 2.8 0 0 0-2-2C18.9 4 12 4 12 4s-6.9 0-8.5.4a2.8 2.8 0 0 0-2 2A29 29 0 0 0 1 11.8a29 29 0 0 0 .5 5.4 2.8 2.8 0 0 0 2 2c1.6.4 8.5.4 8.5.4s6.9 0 8.5-.4a2.8 2.8 0 0 0 2-2 29 29 0 0 0 .5-5.4 29 29 0 0 0-.5-5.4z"/><polygon points="9.8 15 15.6 11.8 9.8 8.6 9.8 15"/></svg></a>
  </div>
</div>
<div class="hero-slides" role="region" aria-label="{'हाल के प्रोजेक्ट' if hi else 'Recent projects'}">{hero_slides}</div>
</div>
</div>
</div>

<div class="feature">
  <div class="ph">{img(prefix_ + 'img/wood-slat-feature-wall-mirzapur.jpg', 'feature wall with warm strip lighting')}</div>
  <div class="eyebrow">{'हाल का प्रोजेक्ट' if hi else 'Recent project'}</div>
  <h2 class="reveal">{'बेयर छत से 3 दिन में डिज़ाइनर सीलिंग तक।' if hi else 'From bare roof to designer ceiling in 3 days.'}</h2>
  <p class="reveal">{'PVC सीलिंग और वॉल पैनल वाला दुकान का प्रोजेक्ट। फ़ेसबुक पर पूरा बदलाव देखें।' if hi else 'A shop project featuring PVC ceiling and wall panels. Watch the site transformation on Facebook.'}</p>
  <a class="btn gold reveal" href="{YT_SHORT}" target="_blank" rel="noopener">{'वीडियो देखें' if hi else 'Watch project reel'}</a>
  <div style="margin-top:40px" class="eyebrow" id="process">{'काम कैसे शुरू होता है' if hi else 'How the work starts'}</div>
  <h2>{'योजना। पुष्टि। निर्माण।' if hi else 'Plan. Confirm. Build.'}</h2>
  <div class="steps">{step_cards}</div>
  <p style="margin-top:20px"><a class="maps" style="border-color:#d9a86a;color:#f0c58c;margin-top:0;display:inline-block;padding:12px 16px" href="{FB}" target="_blank" rel="noopener">{'फ़ेसबुक पर और काम देखें →' if hi else 'Visit the Facebook page for more work →'}</a></p>
</div>

{about}
<section id="services">
  <div class="eyebrow g">{'हमारी सेवाएँ' if hi else 'Services'}</div>
  <h2 class="sec{' hi' if hi else ''}">{'घर, दफ़्तर और दुकान के लिए इंटीरियर।' if hi else 'Interiors for living and working.'}</h2>
  <p class="intro{' hi' if hi else ''}">{'मिर्ज़ापुर और आसपास के घर, दफ़्तर और दुकानों के लिए योजना से लेकर साइट पर काम तक।' if hi else 'From planning the look of a room to carrying out interior finishing on site, Rahman Interior works on residential and commercial spaces in and around Mirzapur.'}</p>
  <div class="ph banner">{img(prefix_ + 'img/home-interior-living-room-mirzapur.jpg', 'living room with warm ceiling lights')}</div>
  {svc_cards}
</section>

<section class="work" id="work">
  <div class="eyebrow g">{'चुनिंदा काम' if hi else 'Selected work'}</div>
  <h2 class="sec{' hi' if hi else ''}">{'विचार, ब्योरे, बदलाव।' if hi else 'Ideas, details, transformation.'}</h2>
  <p class="intro">{'नीचे दिए गए काम पर क्लिक करके संबंधित सेवा देखें।' if hi else 'Tap any work below to see the matching service.'}</p>
  <div class="grid">{tiles}</div>
  <p style="margin-top:28px"><a class="btn gold" style="display:inline-block;width:auto" href="{IG}" target="_blank" rel="noopener">{'इंस्टाग्राम पर और काम देखें' if hi else 'See more work on Instagram'}</a></p>
</section>

<section>
  <div class="eyebrow g">{html.escape(area_title)}</div>
  <h2 class="sec{' hi' if hi else ''}">{'मिर्ज़ापुर और आसपास।' if hi else 'Mirzapur and nearby.'}</h2>
  <div class="chips">{area_links}</div>
</section>

<section class="work">
  <div class="eyebrow g">{'गाइड' if hi else 'Guides'}</div>
  <h2 class="sec{' hi' if hi else ''}">{'फ़ैसला लेने में मदद।' if hi else 'Plan with confidence.'}</h2>
  <div class="chips">{guide_links}</div>
</section>

<section>
  <div class="eyebrow g">{html.escape(faq_title)}</div>
  <h2 class="sec{' hi' if hi else ''}">{'सवाल-जवाब' if hi else 'Frequently asked questions'}</h2>
  {fq}
  <p style="margin-top:18px"><a href="{prefix_}faq.html">{'सभी सवाल देखें →' if hi else 'See all questions →'}</a></p>
</section>

{contact_block(lang)}
{footer(lang, depth)}'''
    head_txt = head(lang if hi else 'en', title, desc, path, depth, 'hero.jpg', jsonld, alt_links=alts, keywords=kw)
    return write(path, head_txt + body)

# ---------------- Sitemap & robots ----------------
def sitemap(paths):
    urls = ''.join(f'  <url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>{"1.0" if p=="index.html" else "0.8"}</priority></url>\n' for p in paths)
    txt = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n'
    return write('sitemap.xml', txt.replace('index.html</loc>', '</loc>').replace(BASE+'index.html', BASE))

HERO_CSS = """
.web-line{text-align:center;font-size:14px;color:var(--muted);margin:0 0 14px}
.web-line a{color:#fff;font-weight:700;font-size:16px;text-decoration:none;animation:webBlink 1.2s steps(2,start) infinite}
@keyframes webBlink{to{visibility:hidden}}
@media (prefers-reduced-motion:reduce){.web-line a{animation:none}}
.contact-grid{display:grid;gap:44px;align-items:stretch}
.contact-grid>div:first-child{display:flex;flex-direction:column}
.contact-grid .maps{display:flex;align-items:center;justify-content:center;height:52px;margin:auto 0 22px;box-sizing:border-box}
.enq{display:flex;flex-direction:column;gap:12px}
.enq .btn{margin-top:auto;height:52px;display:flex;align-items:center;justify-content:center}
@media (min-width:700px){.contact-grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px}}
.enq{margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px 24px 21px;box-shadow:var(--shadow-2)}
.enq-title{font-family:Georgia,serif;font-weight:400;font-size:26px;color:var(--green);margin-bottom:6px}
.enq-sub{font-size:14px;color:var(--muted);margin-bottom:12px}
.enq label{display:block;font-size:13px;color:var(--muted);margin-bottom:10px}
.enq input,.enq select,.enq textarea{display:block;width:100%;margin-top:6px;padding:12px 14px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:15px;color:var(--ink);background:#fffdf9}
.enq textarea{min-height:58px;resize:vertical}
.enq .pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.enq .pair label{min-width:0}
.enq .err{display:block;color:#b03a2e;font-size:12px;min-height:16px;margin-top:4px}
.enq .btn{width:100%;margin-top:auto;cursor:pointer;border:0}
.enq .ok{display:none;color:var(--green);font-size:14px;margin-top:12px}
.enq .ok.show{display:block}
.hero-grid{display:grid;gap:34px;align-items:center}
@media (min-width:900px){.hero-grid{grid-template-columns:1fr 300px;gap:60px}}
.hero-side{width:100%;max-width:300px;margin:0 auto}
.follow{display:flex;flex-direction:column;align-items:center;gap:12px;margin-bottom:18px;text-align:center}
.follow span{font-size:14px;color:var(--green);font-family:Georgia,serif;font-style:italic;letter-spacing:.2px}
.follow-icons{display:flex;gap:12px}
.follow-icons a{width:42px;height:42px;border-radius:50%;display:grid;place-items:center;background:var(--green);color:#f0c58c;box-shadow:0 8px 18px rgba(27,43,37,.25);transition:transform .3s,background .3s}
.follow-icons a:hover{transform:translateY(-3px);background:#243a32}
.follow-icons svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.follow-icons a[aria-label="Facebook"] svg{fill:currentColor;stroke:none}
.hero-slides{position:relative;width:260px;max-width:100%;margin:0 auto;aspect-ratio:4/5;border-radius:14px;overflow:hidden;border:4px solid #fff;box-shadow:var(--shadow-2);transform:perspective(1200px) rotateY(-6deg);transition:transform .9s}
.hero-slides:hover{transform:perspective(1200px) rotateY(0)}
.hero-slides img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity 1.2s ease}
.hero-slides img.on{opacity:1}
.slide-cap{position:absolute;left:10px;right:10px;bottom:10px;padding:6px 10px;border-radius:8px;background:rgba(255,253,249,.92);font-size:12px;color:var(--green);text-align:center;z-index:2}
@media (min-width:900px){.hero-slides{width:300px}}
"""


def main():
    global CSS_TEXT

    CSS_TEXT = read_css() + EXTRA_CSS + HERO_CSS
    write('style.css', CSS_TEXT)
    out = []
    out.append(home_page('en'))
    out.append(home_page('hi'))
    for s in SERVICES: out.append(service_page(s))
    for a in AREAS: out.append(area_page(a))
    for g in GUIDES: out.append(guide_page(g))
    out.append(faq_page())
    paths = ['index.html', 'hi/index.html', 'faq.html'] + [f"services/{s['slug']}.html" for s in SERVICES] + [f"areas/{a['slug']}.html" for a in AREAS] + [f"guides/{g['slug']}.html" for g in GUIDES]
    urls = []
    for p in paths:
        urls.append(p)
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for p in paths:
        loc = BASE + ('' if p == 'index.html' else p)
        alt = ''
        if p == 'index.html':
            alt = f'    <xhtml:link rel="alternate" hreflang="hi-IN" href="{BASE}hi/"/>\n'
        if p == 'hi/index.html':
            alt = f'    <xhtml:link rel="alternate" hreflang="en-IN" href="{BASE}"/>\n'
        sm += f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>\n{alt}  </url>\n'
    sm += '</urlset>\n'
    write('sitemap.xml', sm)
    write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
    write('main.js', MAIN_JS)
    print('built', len(paths), 'pages')

MAIN_JS = r"""(function(){
  const slides=[...document.querySelectorAll('.hero-slides img')];
  if(slides.length>1){let k=0;setInterval(()=>{slides[k].classList.remove('on');k=(k+1)%slides.length;slides[k].classList.add('on');},4000);}
  const burger=document.querySelector('.burger'),menu=document.getElementById('menu');
  if(burger&&menu){
    burger.addEventListener('click',()=>{const o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o);});
    menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{menu.classList.remove('open');burger.setAttribute('aria-expanded','false');}));
  }
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.15});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
  const tt=document.getElementById('totop');
  if(tt){addEventListener('scroll',()=>tt.classList.toggle('show',scrollY>600),{passive:true});tt.addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));}
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches && matchMedia('(pointer: fine)').matches){
    document.querySelectorAll('.tile,.card').forEach(el=>{
      el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect();const x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;el.style.transform=`perspective(900px) rotateX(${(-y*8).toFixed(2)}deg) rotateY(${(x*8).toFixed(2)}deg) translateZ(6px)`;});
      el.addEventListener('pointerleave',()=>{el.style.transform='';});
    });
  }
  const form=document.getElementById('enq');
  if(form){form.addEventListener('submit',e=>{
    e.preventDefault();let ok=true;
    form.querySelectorAll('[required]').forEach(f=>{
      const err=f.parentElement.querySelector('.err');const v=f.value.trim();let msg='';
      if(!v)msg='This field is required.';
      else if(f.type==='tel'&&!/^\+?[0-9 ()-]{7,}$/.test(v))msg='Enter a valid phone number.';
      if(err)err.textContent=msg;if(msg)ok=false;
    });
    if(ok){const g=k=>form.elements[k]?form.elements[k].value.trim():'';const msg='Hello Rahman Interior, I am '+g('name')+' ('+g('phone')+').\nProject: '+g('type')+(g('area')?'\nArea: '+g('area'):'')+(g('details')?'\nDetails: '+g('details'):'');form.querySelector('.ok').classList.add('show');window.open(form.dataset.wa+'?text='+encodeURIComponent(msg),'_blank','noopener');}
  });}
})();
"""

if __name__ == '__main__':
    main()
