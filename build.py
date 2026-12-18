"""Builds the Mize Pool Inspection website (plain HTML, no framework).

Run:  python3 build.py
Edit the content below, run again, and commit. Vercel serves the folder as-is.
"""
import hashlib
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.mizepoolinspection.com"
PHONE = "(423) 619-9310"
PHONE_RAW = "+14236199310"
EMAIL = "clmize@mizepoolinspection.com"
BOOK = "/book"  # Vercel sends this to the PoolVerse booking link (see vercel.json)
CSS_V = hashlib.md5(open(os.path.join(ROOT, "assets", "site.css"), "rb").read()).hexdigest()[:8]
HAS_SAMPLE = os.path.exists(os.path.join(ROOT, "sample-report.pdf"))
HAS_LOGO = os.path.exists(os.path.join(ROOT, "assets", "logo.png"))
AREAS = ["Chattanooga", "Hixson", "Ooltewah", "East Brainerd", "Red Bank", "East Ridge", "Soddy-Daisy", "Signal Mountain", "Lookout Mountain", "Cleveland", "North Georgia"]

NAV = [
    ("/", "Home"),
    ("/pool-inspection-services-pricing", "Pricing"),
    ("/pool-leak-investigation-pressure-testing", "Leak Testing"),
    ("/commercial-pool-safety-compliance-audits", "Commercial"),
    ("/common-pool-inspection-findings", "Real Findings"),
    ("/pool-inspection-faqs-chattanooga-pool-inspection-questions-answered", "FAQs"),
    ("/sample-report", "Sample Report"),
    ("/about-us#poolverse", "PoolVerse"),
    ("/about-us", "About"),
    ("/contact-us", "Contact"),
]

ICON = {
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/></svg>',
    "drop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.7S5 10 5 14.5a7 7 0 0 0 14 0C19 10 12 2.7 12 2.7z"/></svg>',
    "gauge": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 14l4-4"/><path d="M3.3 18a10 10 0 1 1 17.4 0"/></svg>',
    "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    "badge": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="6"/><path d="M15.5 13.5 17 22l-5-3-5 3 1.5-8.5"/></svg>',
    "scale": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18"/><path d="M5 7h14"/><path d="M5 7l-3 7a4 4 0 0 0 6 0z"/><path d="M19 7l-3 7a4 4 0 0 0 6 0z"/></svg>',
    "flask": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 2h6"/><path d="M10 2v6L4 19a2 2 0 0 0 2 3h12a2 2 0 0 0 2-3L14 8V2"/><path d="M7 15h10"/></svg>',
    "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/></svg>',
    "building": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/></svg>',
}

MARK = (
    '<img src="/assets/logo.png" alt="" width="38" height="38" style="border-radius:10px">'
    if HAS_LOGO
    else '<span class="brand-mark"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#e2b93b" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.7S5 10 5 14.5a7 7 0 0 0 14 0C19 10 12 2.7 12 2.7z"/><path d="M9 15l2 2 4-4" stroke="#fff"/></svg></span>'
)


def icon(name):
    return f'<span class="icon">{ICON[name]}</span>'


def page(path, title, desc, body, schema=None):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{escape(n)}</a>' for h, n in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    canonical = SITE + ("" if path == "/" else path)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="website">
{'<meta property="og:image" content="' + SITE + '/assets/logo.png">' if HAS_LOGO else ''}
<meta name="theme-color" content="#0c131d">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Saira+Condensed:wght@300;400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/">{MARK}<span class="brand-name">Mize Pool<small>Inspection</small></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)">Menu</button>
    <nav class="nav" id="nav">{nav}<a class="btn btn-primary btn-sm" href="{BOOK}">Book an inspection</a></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <img class="footer-logo" src="/assets/logo-full.jpg" alt="Mize Pool Inspection logo" width="190" height="161" loading="lazy">
        <p style="margin:0 0 12px">Independent pool and spa inspections for Chattanooga homebuyers, homeowners and agents. Certified Pool Inspector (CPI) and Certified Pool &amp; Spa Operator (CPO). We never sell repairs.</p>
        <p style="margin:0"><a href="tel:{PHONE_RAW}">{PHONE}</a> · call or text<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
          <li><a href="/pool-inspection-services-pricing">Pool inspection packages</a></li>
          <li><a href="/pool-leak-investigation-pressure-testing">Leak investigation &amp; pressure testing</a></li>
          <li><a href="/commercial-pool-safety-compliance-audits">Commercial safety audits</a></li>
          <li><a href="/sample-report">Sample report</a></li>
        </ul>
      </div>
      <div>
        <h4>More</h4>
        <ul>
          <li><a href="/common-pool-inspection-findings">Real inspection findings</a></li>
          <li><a href="/pool-inspection-faqs-chattanooga-pool-inspection-questions-answered">FAQs</a></li>
          <li><a href="/about-us">About Courtney</a></li>
          <li><a href="/contact-us">Contact</a></li>
        </ul>
      </div>
    </div>
    <div class="legal"><span>© <span id="yr"></span> Mize Pool Inspection · Chattanooga, Tennessee</span><span>Serving {", ".join(AREAS[:6])} and nearby.</span></div>
  </div>
</footer>
<div class="callbar"><a class="btn btn-line" href="tel:{PHONE_RAW}">Call / Text</a><a class="btn btn-primary" href="{BOOK}">Book now</a></div>
<script>document.getElementById('yr').textContent=new Date().getFullYear()</script>
</body>
</html>
"""
    out = os.path.join(ROOT, "index.html") if path == "/" else os.path.join(ROOT, path.strip("/") + ".html")
    with open(out, "w") as f:
        f.write(html)


BUSINESS = {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "name": "Mize Pool Inspection",
    "url": SITE,
    "telephone": PHONE_RAW,
    "email": EMAIL,
    "address": {"@type": "PostalAddress", "addressLocality": "Chattanooga", "addressRegion": "TN", "addressCountry": "US"},
    "areaServed": AREAS,
    "description": "Independent pool and spa inspections, leak investigation and pressure testing in Chattanooga, TN. CPI and CPO certified.",
    "priceRange": "$275–$475",
}

PLANS = [
    {
        "name": "Essential",
        "price": 275,
        "for": "A full condition check for most home sales.",
        "items": [
            "Pool surface, shell and structure",
            "Deck, coping and tile",
            "Pumps, filters, heaters, automation and valves",
            "Visible plumbing, flow and suction",
            "Safety: ladders, rails, covers, barriers, alarms",
            "Skimmers, drains and visible leak signs",
            "Photo report with findings and a clear summary",
        ],
    },
    {
        "name": "Advanced",
        "price": 400,
        "featured": True,
        "for": "When you want to know if the pool is losing water.",
        "items": [
            "+ Everything in Essential",
            "Digital water loss monitoring over time",
            "Exact water loss measured against evaporation",
            "Pump on / pump off testing: structure vs. plumbing",
            "Leak indicators documented in the report",
        ],
    },
    {
        "name": "Comprehensive",
        "price": 475,
        "for": "The complete picture before you buy.",
        "items": [
            "+ Everything in Advanced",
            "Equipment identified and labeled",
            "Plumbing lines identified (where visible)",
            "Full water chemistry: chlorine, pH, alkalinity, calcium, CYA, phosphates, metals",
            "Treatment recommendations",
            "Detailed leak activity summary",
        ],
    },
]


def plans_html():
    cards = []
    for p in PLANS:
        items = "".join(f'<li class="plus">{escape(i[2:])}</li>' if i.startswith("+ ") else f"<li>{escape(i)}</li>" for i in p["items"])
        cards.append(
            f"""<div class="plan{' featured' if p.get('featured') else ''}">{'<span class="tag">Most popular</span>' if p.get('featured') else ''}
<h3>{p['name']} Pool Inspection</h3><div class="price">${p['price']}</div><p class="for">{escape(p['for'])}</p>
<ul class="checks">{items}</ul><a class="btn {'btn-primary' if p.get('featured') else 'btn-line'}" href="{BOOK}">Book {p['name']}</a></div>"""
        )
    return f'<div class="plans">{"".join(cards)}</div>'


CTA = f"""<section><div class="wrap"><div class="cta-band"><div><h2>Under contract on a home with a pool?</h2><p>Book in two minutes. Evening and weekend appointments available.</p></div>
<div class="ctas"><a class="btn btn-gold" href="{BOOK}">Book an inspection</a><a class="btn btn-ghost" href="tel:{PHONE_RAW}">Call or text {PHONE}</a></div></div></div></section>"""

REPORT_MOCK = """<div class="report" aria-hidden="true">
  <div class="report-top"><strong>Pool &amp; Spa Inspection Report</strong><span>Photos · Ratings · Summary</span></div>
  <div class="report-body">
    <div class="row"><span>Pool shell &amp; surface</span><span class="badge b-ok">Satisfactory</span></div>
    <div class="row"><span>Skimmer housing</span><span class="badge b-warn">Needs attention</span></div>
    <div class="row"><span>Main drain cover</span><span class="badge b-bad">Unsatisfactory</span></div>
    <div class="row"><span>Pump &amp; filter</span><span class="badge b-ok">Satisfactory</span></div>
    <div class="row"><span>Water loss (24 hr)</span><span class="badge b-warn">Above evaporation</span></div>
  </div>
</div>"""


# ================= Content (Courtney's own wording from the original site) =================
IMG = "/assets/img/"


def photo(src, alt, ratio="4/3", extra=""):
    return f'<img class="photo" src="{src}" alt="{escape(alt)}" loading="lazy" style="aspect-ratio:{ratio};{extra}">'


faqs = [
    ("What is included in a pool inspection?", "Our Comprehensive pool inspection evaluates the pool structure, surface condition and all visible mechanical systems. That includes the pump, filter, heater, plumbing, electrical bonding, deck condition, coping, circulation and safety features. We also assess water clarity and system performance to make sure the pool is operating safely and properly. Every inspection includes a detailed digital report with photos, findings and clear recommendations."),
    ("Why do homebuyers need a pool inspection?", "A pool may look great during a showing, but hidden issues can cost thousands. A professional inspection helps homebuyers uncover leaks, structural concerns, unsafe equipment, outdated systems and improperly maintained water before closing. It protects buyers from unexpected expenses and gives them confidence in the true condition of the pool. For real estate agents, it makes sure clients fully understand what they're purchasing before committing."),
    ("How long does a pool inspection take?", "Most pool inspections take 60 to 120 minutes, depending on the pool's size, complexity, equipment setup and the package selected. Larger pools or pools with spas may require additional time."),
    ("Can you inspect a pool if the system is not running?", "Yes. We can still evaluate the pool structure, surface condition, visible equipment, plumbing layout and safety features. However, system performance, circulation and certain functional testing may be limited if the pool isn't operational at the time of inspection."),
    ("Do you test the pool water?", "Yes. Professional water chemistry analysis is included in our Comprehensive Inspection package. We test key chemical levels to identify sanitation issues, pH imbalance, scaling risk or unsafe water conditions that could affect swimmers or equipment health. Clear treatment recommendations are provided when needed."),
    ("Do you check for leaks?", "Yes. We offer pool leak investigation services designed to determine whether a pool may be losing water and identify potential leak sources. Our process includes digital water loss monitoring and dye testing of common structural leak locations, such as skimmers, return fittings, light niches, tile lines and other pool penetrations where a significant percentage of leaks occur. If findings suggest the issue may be within the plumbing system, additional testing such as pressure testing can be performed to isolate and confirm potential underground leaks."),
    ("What areas do you service?", "We proudly provide professional pool inspection services throughout Chattanooga, Hixson, Ooltewah, East Brainerd, Red Bank, Soddy-Daisy, Signal Mountain, Lookout Mountain, East Ridge, Cleveland and North Georgia."),
    ("How fast will I receive my pool inspection report?", "As soon as your invoice is paid. Your detailed digital report unlocks automatically the moment payment goes through. No waiting on an email, no delays."),
    ("How do I schedule a pool inspection?", "Scheduling is simple. You can book directly through our website, call, or send a text message for fast communication. Email inquiries are also welcome. We provide prompt scheduling, clear communication and dependable service for homeowners, buyers, sellers and real estate professionals throughout the Chattanooga area."),
    ("Are you certified?", "Yes. Our inspectors are CPI (Certified Pool Inspector) and CPO (Certified Pool & Spa Operator) certified and bring over 13 years of professional pool industry experience to every pool inspection."),
]

findings = [
    ("Cracked Main Drain Cover", "Main drain covers help protect swimmers from suction hazards. Cracks or damage can weaken the cover, and it should be replaced to maintain proper pool safety."),
    ("Exposed Electrical Conduit", "Damaged or disconnected conduit can leave electrical wiring unprotected and should be repaired by a qualified professional."),
    ("Cracked Skimmer Housing", "Cracks in the skimmer housing can allow water to leak behind the pool shell and may lead to structural water loss."),
    ("Cracked Pool Filter Housing", "Cracked filter housings can leak under pressure and may require replacement to maintain proper filtration and system operation."),
    ("Leaking Pump Housing", "Pump housings can develop cracks that cause water leaks and reduce system efficiency."),
    ("Damaged Ladder Step", "Damaged ladder steps may create safety hazards for swimmers entering or exiting the pool."),
    ("Diving Board Rust", "Rusted or deteriorated mounting hardware can weaken diving board supports and should be evaluated for safety."),
    ("Low Water", "Low water levels can affect skimmer performance and may indicate a possible leak."),
    ("Pool Liner Pulling from Track", "Vinyl liners can pull away from the coping track over time and may require resetting to prevent further liner slippage."),
    ("Cracked Pump Union", "Cracked plumbing unions can cause water leaks at the equipment pad and should be replaced to maintain proper system operation."),
    ("Tile Line Grout Failure", "Deteriorated grout at the tile line can allow water intrusion behind the pool structure and may contribute to water loss."),
    ("Structural Pool Crack", "Structural cracks in the pool shell can allow water loss and may indicate movement or deterioration that requires professional evaluation."),
    ("Swollen Pressure-Side Plumbing", "Swollen plumbing caused by a pump running dry and overheating."),
    ("Liner Floor Depression", "A visible depression in the pool floor beneath the liner. May indicate underlying washout, settling or material displacement."),
    ("Pump Adapter Leak", "May indicate a loose fitting, failed seal or deteriorated thread sealant."),
    ("Deck Settlement", "Visible separation that indicates ground movement, settling or shifting beneath the deck."),
]


def finding_card(i, t, d):
    return f'<div class="card finding">{photo(f"/assets/findings/{i:02d}.jpg", t, "1/1")}<h3>{escape(t)}</h3><p>{escape(d)}</p></div>'


def faq_list(items):
    return "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in items)


AREA_PILLS = "".join(f'<span class="pill">{a}</span>' for a in AREAS)


REVIEWS = [
    ("Grant O.", "5 months ago", "Had Mize do an inspection for a home I am purchasing - they were very easy to work with, gave a detailed report quickly. Definitely would call them back."),
    ("Lisa T.", "9 months ago", "Courtney was quick to respond to messages. We were very pleased with her pool inspection. She immediately sent the report! I would recommend Mize Pool for any pool concerns and inspections!"),
]
REVIEWS_HTML = f"""<section class="reviews"><div class="wrap">
  <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">Reviews</span><h2>What clients say</h2></div>
  <div class="grid g2">{"".join(f'<figure class="card review"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{escape(t)}”</blockquote><figcaption><strong>{escape(n)}</strong> · Google review · {escape(w)}</figcaption></figure>' for n, w, t in REVIEWS)}</div>
</div></section>"""

# ---------- Home ----------
home = f"""
<section class="hero hero-photo" style="--bg:url('{IMG}pool-hero.jpg')">
  <div class="wrap">
    <div>
      <span class="eyebrow">Chattanooga, TN · CPI &amp; CPO certified</span>
      <h1>Pool &amp; Spa Inspections <span class="g">in Chattanooga, TN</span></h1>
      <p class="lead">Professional pool and spa inspections for homebuyers, homeowners and real estate professionals. Helping Chattanooga buyers avoid costly pool surprises.</p>
      <div class="ctas"><a class="btn btn-gold" href="{BOOK}">Schedule your pool inspection</a><a class="btn btn-ghost" href="tel:{PHONE_RAW}">Call or text {PHONE}</a></div>
      <div class="trust"><span>✓ 13+ years hands-on experience</span><span>✓ Independent: no repair upsells</span><span>✓ Evening &amp; weekend appointments</span></div>
    </div>
    <div class="hero-card">
      <h3>Every inspection includes</h3>
      <ul>
        <li>✓ Detailed digital report with photos</li>
        <li>✓ Report unlocks instantly when you pay</li>
        <li>✓ Structure, surface, deck and tile</li>
        <li>✓ Pumps, filters, heaters and automation</li>
        <li>✓ Safety, bonding and drain covers</li>
      </ul>
      <p style="margin:16px 0 0;font-size:14px;color:#cbd5e1">Packages from <strong style="color:#21e3da">$275</strong> · <a href="/pool-inspection-services-pricing" style="color:#fff">See pricing</a></p>
    </div>
  </div>
</section>

{REVIEWS_HTML}
<section>
  <div class="wrap split">
    <div>
      <span class="eyebrow" style="color:var(--blue)">Buying a home with a pool?</span>
      <h2>Know the pool's true condition before you close</h2>
      <p class="sub">We help you understand the pool's true condition, safety and equipment operation <strong>before you close</strong>, so you can make informed decisions and move forward with confidence.</p>
      <p class="sub" style="margin-top:14px">At Mize Pool Inspection, we provide thorough, structured evaluations of residential pools and spas. Every inspection follows nationally recognized CPI standards and includes a detailed report with photos. We focus on structural condition, safety components, equipment operation and overall system performance, not just what's visible on the surface.</p>
      <ul class="checks" style="margin-top:18px"><li>Homebuyers</li><li>Homeowners</li><li>Real estate professionals</li></ul>
    </div>
    <div>{photo(IMG + "pool-essential.jpg", "Backyard pool and spa in the Chattanooga area")}</div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">Packages</span><h2>Clear, straightforward pricing</h2><p class="sub">Residential pool inspections range from $275 to $475, depending on the level of inspection. All include a detailed digital report with photos and clear explanations.</p></div>
    {plans_html()}
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">Services</span><h2>Pool inspections &amp; leak investigations</h2><p class="sub">Comprehensive pool inspections, plus specialized evaluations when more detailed analysis is needed.</p></div>
    <div class="grid g3">
      <div class="card svc">{photo(IMG + "leak-meter.jpg", "Digital water loss monitoring equipment on a pool deck", "1/1")}<h3>Pool Leak Investigation</h3><p>Determines if a pool is losing water and identifies potential structural leak sources using water loss monitoring, visual inspection and dye testing. If findings point to the plumbing, pressure testing can isolate and confirm the affected line.</p><p style="margin-top:12px"><a href="/pool-leak-investigation-pressure-testing">Leak investigation →</a></p></div>
      <div class="card svc">{photo(IMG + "equipment-pad.jpg", "Pool equipment pad with pumps, filter and heater", "1/1")}<h3>Equipment Identification &amp; Labeling</h3><p><strong>Included in Comprehensive inspections.</strong> Clear identification and labeling of visible pool equipment and plumbing lines to improve system understanding, safety and future service efficiency.</p></div>
      <div class="card svc">{photo(IMG + "water-test.jpg", "Pool water chemistry test kit", "1/1")}<h3>Water Chemistry Evaluation</h3><p><strong>Included in Comprehensive inspections.</strong> On-site water testing with detailed chemical balance reporting and personalized treatment recommendations for safety, performance and equipment longevity.</p></div>
    </div>
  </div>
</section>

<section class="dark">
  <div class="wrap">
    <div class="section-head center"><span class="eyebrow">What's included</span><h2>A complete evaluation of structure, systems and safety</h2></div>
    <div class="grid g4">
      <div class="incl"><h3>Structure &amp; Surface</h3><ul><li>Pool structure and surface condition</li><li>Decking, coping, tile and skimmers</li></ul></div>
      <div class="incl"><h3>Equipment &amp; Systems</h3><ul><li>Pumps, filters, heaters and automation</li><li>Plumbing and circulation review</li></ul></div>
      <div class="incl"><h3>Safety &amp; Electrical</h3><ul><li>Electrical bonding and grounding checks</li><li>Safety compliance review</li></ul></div>
      <div class="incl"><h3>Additional</h3><ul><li>Spa system evaluation (if applicable)</li><li>Detailed digital report with photos</li></ul></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap split">
    <div>{photo("/assets/courtney.jpg", "Courtney Mize, owner and lead inspector", "4/5", "object-position:top")}</div>
    <div>
      <span class="eyebrow" style="color:var(--blue)">Why choose us</span>
      <h2>Independent, certified and built for your timeline</h2>
      <p class="sub">With over 13 years of hands-on pool industry experience, Mize Pool Inspection brings practical, real-world knowledge to every inspection. CPI and CPO certified, we inspect to nationally recognized standards.</p>
      <p class="sub" style="margin-top:12px"><strong>We do not offer repair services, which means every inspection is completely independent and unbiased.</strong></p>
      <ul class="checks" style="margin-top:16px">
        <li>13 years pool industry experience</li>
        <li>CPI &amp; CPO certified</li>
        <li>Independent, unbiased inspections</li>
        <li>Evening &amp; weekend appointments available</li>
      </ul>
      <p style="margin-top:18px"><a class="btn btn-line" href="/about-us">Meet the lead inspector</a></p>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">Real inspection findings</span><h2>What we find on Chattanooga pools</h2><p class="sub">Based on real inspections performed in the Chattanooga area.</p></div>
    <div class="grid g3">{"".join(finding_card(i, t, d) for i, (t, d) in list(enumerate(findings, 1))[:6])}</div>
    <p style="text-align:center;margin-top:24px"><a class="btn btn-line" href="/common-pool-inspection-findings">See all 16 findings</a></p>
  </div>
</section>

<section>
  <div class="wrap split">
    <div>
      <span class="eyebrow" style="color:var(--blue)">For real estate agents</span>
      <h2>Pool inspections for agents &amp; homebuyers in Chattanooga</h2>
      <p class="sub">Mize Pool Inspection provides professional pool and spa inspections designed specifically for real estate transactions. We work with homebuyers, sellers and agents to evaluate pool condition, safety and equipment operation before closing.</p>
      <ul class="checks" style="margin-top:16px">
        <li>Flexible scheduling, including weekends &amp; evenings</li>
        <li>Clear, photo-documented digital reports</li>
        <li>Independent inspections (no repair sales)</li>
        <li>Fast turnaround: report unlocks the moment the invoice is paid</li>
        <li>Service throughout Hamilton County and surrounding areas</li>
      </ul>
      <p class="note">Built to support your timeline and keep transactions moving forward.</p>
      <p style="margin-top:16px"><a class="btn btn-primary" href="{BOOK}">Book for your client</a></p>
    </div>
    <div>{photo(IMG + "for-sale.jpg", "Home for sale sign", "4/3")}</div>
  </div>
</section>

<section class="alt">
  <div class="wrap" style="max-width:820px">
    <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">FAQs</span><h2>Common questions</h2></div>
    {faq_list(faqs[:5])}
    <p style="text-align:center;margin-top:24px"><a class="btn btn-line" href="/pool-inspection-faqs-chattanooga-pool-inspection-questions-answered">See all FAQs</a></p>
  </div>
</section>

<section>
  <div class="wrap" style="text-align:center">
    <h2>Serving Chattanooga and surrounding areas</h2>
    <div style="margin-top:14px">{AREA_PILLS}</div>
  </div>
</section>
{CTA}
"""
page("/", "Pool Inspection Chattanooga TN | Mize Pool Inspection", "Professional pool and spa inspections in Chattanooga, TN for homebuyers, homeowners and agents. CPI & CPO certified, 13+ years experience, photo reports that unlock the moment you pay.", home, BUSINESS)

# ---------- Pricing ----------
pkg = [
    ("Essential Pool Inspection", 275, "pool-essential.jpg", "A detailed visual evaluation of your pool's structure, equipment and safety systems.",
     "Ideal for homeowners and buyers who want a clear understanding of overall condition and functionality.",
     [("Pool Surface & Structure Inspection", "Visible condition of finish, shell and structural components."), ("Deck, Coping & Tile Evaluation", "Safety, stability and visible wear."), ("Equipment System Check", "Pumps, filters, heaters, automation systems, valves and overall system layout."), ("Plumbing & Circulation Review", "Visible flow, suction and potential problem areas."), ("Safety Components", "Ladders, handrails, covers, barriers and alarms."), ("Skimmer & Drain Assessment", "Visible condition and operation."), ("Visible Leak Indicators", "Signs of water loss or equipment leaks.")]),
    ("Advanced Pool Inspection", 400, "pool-advanced.jpg", "Includes everything in the Essential Inspection, plus advanced non-invasive leak assessment testing for deeper insight.",
     "Recommended for buyers who want added confidence before closing.",
     [("Digital Water Loss Monitoring", "Tracks and measures water loss over time."), ("Precise Measurement of Water Loss", "Helps determine if a leak is likely present."), ("Pump On / Pump Off Testing", "Helps tell structural loss from plumbing-related loss."), ("Documented Leak Indicators", "Clear findings included in your inspection report.")]),
    ("Comprehensive Pool Inspection", 475, "pool-comprehensive.jpg", "Includes everything in the Essential and Advanced Inspections, plus expanded system verification and water chemistry analysis for the most complete understanding of your pool before closing.",
     "Best for buyers who want the highest level of clarity and confidence.",
     [("Everything in Essential & Advanced", ""), ("Equipment Identification & System Labeling", "Where accessible."), ("Plumbing Line Identification", "Where visible."), ("Full Water Chemistry Analysis", "Free chlorine, pH, total alkalinity, calcium hardness, cyanuric acid, phosphates and metals."), ("Clear Treatment Recommendations", "Based on test results."), ("Detailed Leak Activity Summary", "Included in your report.")]),
]
pkg_html = ""
for i, (name, price, img, lead, ideal, items) in enumerate(pkg):
    lis = "".join(f"<li><strong>{escape(t)}</strong>{(' – ' + escape(d)) if d else ''}</li>" for t, d in items)
    text = f"""<div><span class="eyebrow" style="color:var(--blue)">${price}</span><h2 style="margin-top:6px">{name}</h2><p class="sub">{escape(lead)}</p>
<h3 style="margin:20px 0 10px;font-size:17px">What's included</h3><ul class="checks">{lis}</ul>
{'<h3 style="margin:20px 0 10px;font-size:17px">What you receive</h3><ul class="checks"><li>A clear, photo-based digital inspection report</li><li>Documented findings with straightforward explanations</li><li>Summary of overall condition, equipment performance and safety observations</li></ul>' if i == 0 else ''}
<p class="note" style="margin-top:14px"><strong>{escape(ideal)}</strong></p><p style="margin-top:14px"><a class="btn btn-primary" href="{BOOK}">Book {name.split()[0]}</a></p></div>"""
    pic = f"<div>{photo(IMG + img, name)}</div>"
    pkg_html += f'<section class="{"alt" if i % 2 else ""}"><div class="wrap split{" flip" if i % 2 else ""}">{text}{pic}</div></section>'

pricing = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Chattanooga, TN</span><h1>Pool Inspection Pricing &amp; Packages</h1><p>Mize Pool Inspection offers clear, straightforward pricing with professional inspection options. Residential pool inspections range from $275 to $475, depending on the level selected. All inspections include a detailed digital report with photos and clear explanations.</p></div></section>
<section><div class="wrap">{plans_html()}</div></section>
{pkg_html}
<section class="dark"><div class="wrap">
  <div class="section-head"><h2>Add-ons and other services</h2></div>
  <div class="grid g3">
    <div class="incl"><h3>Leak investigation</h3><p>$150 added to Advanced or Comprehensive. $300 on its own.</p><p><a href="/pool-leak-investigation-pressure-testing" style="color:#21e3da">Details →</a></p></div>
    <div class="incl"><h3>Underground pressure testing</h3><p>Sold separately and priced by how the system is plumbed and accessed. Call or text for a quote.</p></div>
    <div class="incl"><h3>Commercial safety audits</h3><p>HOAs, apartments, hotels and gyms. Starting at $500 per body of water.</p><p><a href="/commercial-pool-safety-compliance-audits" style="color:#21e3da">Details →</a></p></div>
  </div>
</div></section>
{CTA}
"""
page("/pool-inspection-services-pricing", "Pool Inspection Pricing Chattanooga | Mize Pool Inspection", "Essential ($275), Advanced ($400) and Comprehensive ($475) pool inspections in Chattanooga, TN. Leak investigation and pressure testing available.", pricing)

# ---------- Leak ----------
leak = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Specialized service</span><h1>Pool Leak Investigation &amp; Pressure Testing</h1><p>Designed to determine if a pool is losing water and identify potential structural leak sources using water loss monitoring, visual inspection and dye testing.</p></div></section>
<section><div class="wrap split">
  <div>
    <h2>How we investigate</h2>
    <div class="steps" style="grid-template-columns:1fr;gap:18px;margin-top:16px">
      <div class="step"><h3>Digital water loss monitoring</h3><p>Precise measurement with the pump on and off, compared against normal evaporation.</p></div>
      <div class="step"><h3>Visual inspection &amp; dye testing</h3><p>Skimmers, return fittings, light niches, tile lines and other pool penetrations, where a significant percentage of leaks occur.</p></div>
      <div class="step"><h3>Pressure testing, if needed</h3><p>If findings suggest the issue may be within the plumbing system, pressure testing helps isolate and confirm the affected line.</p></div>
    </div>
  </div>
  <div>{photo(IMG + "leak-meter.jpg", "Digital water loss monitoring equipment", "1/1")}</div>
</div></section>
<section class="alt"><div class="wrap split">
  <div class="card">
    <h3 style="margin-top:0">Pricing</h3>
    <ul class="checks"><li>Standalone leak investigation: <strong>$300</strong></li><li>Added to Advanced or Comprehensive: <strong>$150</strong></li><li>Underground pressure testing: <strong>sold separately</strong>, quoted by system layout and access</li><li>Photo report with clear next steps</li></ul>
    <p class="note">We diagnose, we don't repair. You get an honest answer and choose who fixes it.</p>
    <a class="btn btn-primary" href="{BOOK}" style="margin-top:12px">Book a leak investigation</a>
  </div>
  <div><h2>Not sure if you have a leak?</h2><p class="sub">Low water, a skimmer gulping air, or adding water every week are all signs worth checking. Call or text and we'll help you pick the right test.</p><p style="margin-top:16px"><a class="btn btn-line" href="tel:{PHONE_RAW}">Call or text {PHONE}</a></p></div>
</div></section>
{CTA}
"""
page("/pool-leak-investigation-pressure-testing", "Pool Leak Detection & Pressure Testing Chattanooga | Mize Pool Inspection", "Pool leak investigation and underground plumbing pressure testing in Chattanooga, TN. Water loss monitoring, dye testing and photo reports.", leak)

# ---------- Commercial ----------
commercial = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">For HOAs, apartment communities &amp; hospitality facilities</span><h1>Commercial Pool Safety &amp; Compliance Audits</h1><p>In the commercial pool environment, a failed health department inspection can lead to pool closures, liability concerns and costly delays.</p></div></section>
<section><div class="wrap split">
  <div>
    <p class="sub">At Mize Pool Inspection, we provide professional Commercial Pool Safety &amp; Compliance Audits designed to help facilities identify safety risks, operational concerns and visible compliance issues before health department inspections or peak operating season.</p>
    <p class="sub" style="margin-top:14px">These audits give property managers an independent evaluation of pool safety systems, equipment condition and visible compliance factors so potential issues can be addressed proactively.</p>
    <p class="sub" style="margin-top:14px"><strong>Performed by a CPI-certified inspector with extensive pool industry and safety experience.</strong></p>
    <p style="margin-top:18px"><a class="btn btn-primary" href="tel:{PHONE_RAW}">Schedule a commercial pool audit</a></p>
  </div>
  <div>{photo(IMG + "pool-comprehensive.jpg", "Pool with spa and water features", "4/3")}</div>
</div></section>
<section class="alt"><div class="wrap">
  <div class="section-head"><h2>Our commercial audit process includes</h2><p class="sub">A structured evaluation designed to identify safety risks, compliance concerns and operational issues.</p></div>
  <div class="grid g3">
    <div class="card">{icon('shield')}<h3>VGB Act Compliance</h3><p>Verification of anti-entrapment drain covers and review of Safety Vacuum Release Systems (SVRS), where applicable.</p></div>
    <div class="card">{icon('badge')}<h3>Life Safety Equipment</h3><p>Required safety equipment, including life rings, shepherd's hooks, safety signage and posted pool rules.</p></div>
    <div class="card">{icon('gauge')}<h3>Mechanical System Observations</h3><p>Visible circulation components, including pumps, filters, heaters, plumbing, valves and automation systems.</p></div>
    <div class="card">{icon('drop')}<h3>Digital Leak Screening (optional add-on)</h3><p>Non-invasive screening used to confirm possible structural water loss within the pool vessel.</p></div>
    <div class="card">{icon('scale')}<h3>Electrical &amp; Bonding Observations</h3><p>Visual review of accessible bonding connections and potential electrical safety concerns around equipment areas.</p></div>
    <div class="card">{icon('camera')}<h3>Digital Report</h3><p>Digital findings and recommendations are provided following the audit.</p></div>
  </div>
</div></section>
<section class="dark"><div class="wrap split">
  <div>
    <h2>Commercial pricing</h2>
    <p>All audits are performed by a Certified Pool Inspector (CPI) and Certified Pool &amp; Spa Operator (CPO) with over 13 years of professional experience. Each audit includes a detailed digital inspection report with photos and clearly documented findings.</p>
    <ul class="checks light" style="margin-top:16px">
      <li><strong>Single body of water:</strong> starting at $500 (varies by pool size, facility complexity and accessibility)</li>
      <li><strong>Multi-pool facilities:</strong> custom quote required</li>
      <li><strong>Commercial leak diagnostic (optional add-on):</strong> $650, non-invasive leak screening to identify potential water loss</li>
    </ul>
  </div>
  <div class="incl">
    <h3>Payment terms</h3>
    <p>Payment is due upon completion of the on-site audit. Final inspection reports and documentation are delivered once payment is received.</p>
    <p style="margin-top:12px"><strong>Ideal for HOAs, apartment communities, hotels, fitness centers and property managers preparing for health department inspections.</strong></p>
  </div>
</div></section>
<section><div class="wrap" style="max-width:820px">
  <h2>Disclaimer</h2>
  <p class="sub">Mize Pool Inspection provides an independent visual evaluation of pool and facility conditions at the time of the inspection. This service does not replace health department inspections or constitute government certification. Final regulatory compliance is determined by local health authorities and ongoing facility maintenance.</p>
</div></section>
{CTA}
"""
page("/commercial-pool-safety-compliance-audits", "Commercial Pool Safety Audits Chattanooga | Mize Pool Inspection", "Commercial pool safety and VGB compliance audits for HOAs, apartments, hotels and gyms in Chattanooga, TN. From $500 per body of water.", commercial)

# ---------- Sample report ----------
sample_body = (
    f"""<object class="embed" data="/sample-report.pdf?v=4#view=FitH" type="application/pdf"><p>Your browser can't show the PDF here. <a href="/sample-report.pdf">Open the sample report</a>.</p></object>
<p style="text-align:center;margin-top:16px"><a class="btn btn-line" href="/sample-report.pdf" target="_blank" rel="noopener">Open or download the PDF</a></p>"""
    if HAS_SAMPLE
    else f"""<div class="split"><div>{REPORT_MOCK}</div><div><h2>Want to see a full report?</h2><p class="sub">Call, text or email and we'll send you a complete sample report.</p></div></div>"""
)
sample = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Sample report</span><h1>See what you'll get</h1><p>Every finding photographed and rated, with a plain-English summary up front. Your report unlocks automatically the moment you pay, built with PoolVerse, the inspection software Courtney created.</p></div></section>
<section><div class="wrap">{sample_body}</div></section>
{CTA}
"""
page("/sample-report", "Sample Pool Inspection Report | Mize Pool Inspection", "See a sample Mize Pool Inspection report: photos, ratings for every component and a clear summary.", sample)

# ---------- About ----------
about = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Trusted. Certified. Independent.</span><h1>About Mize Pool Inspection</h1><p>Providing clear, detailed pool and spa inspections throughout Chattanooga and surrounding areas.</p></div></section>
<section><div class="wrap split">
  <div>
    <p class="sub">Mize Pool Inspection is a locally owned company serving homebuyers, homeowners and real estate professionals with straightforward, unbiased pool and spa inspections.</p>
    <p class="sub" style="margin-top:14px">With over 13 years of hands-on pool industry experience, we understand how pool systems truly operate. Each inspection is performed with a thorough, practical approach and includes an easy-to-read digital report with photos and clear explanations.</p>
    <p class="sub" style="margin-top:14px"><strong>Our mission is simple:</strong> to give you a clear understanding of the pool so you can move forward with confidence.</p>
  </div>
  <div>{photo("/assets/courtney.jpg", "Courtney Mize, owner and lead inspector of Mize Pool Inspection", "4/5", "object-position:top")}</div>
</div></section>
<section class="alt"><div class="wrap" style="max-width:860px">
  <span class="eyebrow" style="color:var(--blue)">Meet the lead inspector</span>
  <h2>Hello, I'm Courtney Mize.</h2>
  <p class="sub">I'm the owner of Mize Pool Inspection. With over 13 years of hands-on experience in the pool industry, from routine cleaning to pool maintenance to management, I bring real-world knowledge that goes beyond a basic visual inspection.</p>
  <p class="sub" style="margin-top:14px">As a <strong>Certified Pool Inspector (CPI)</strong> through the Pool &amp; Hot Tub Alliance and a <strong>Certified Pool &amp; Spa Operator (CPO)</strong>, I perform inspections using nationally recognized standards for pool operation, equipment and overall condition.</p>
  <p class="sub" style="margin-top:14px">Over the years I've seen how small, often overlooked issues can impact a pool's performance and long-term reliability. I recognized a gap in the industry: many pool professionals focus solely on service or construction, but truly independent inspections by someone with real-world pool expertise are often missing, especially during real estate transactions.</p>
  <p class="sub" style="margin-top:14px">I'm passionate about filling that gap by offering detailed, unbiased swimming pool inspections that give homeowners, buyers and sellers complete peace of mind. My goal is simple: identify potential concerns early, protect your investment and give you confidence moving forward.</p>
  <p class="sub" style="margin-top:14px">Whether you're buying a home with a pool, maintaining your current one or preparing to sell, I'm here to deliver a professional, reliable service you can trust.</p>
</div></section>
<section class="dark"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Professional credentials</span><h2>Certified through the Pool &amp; Hot Tub Alliance</h2><p>Trained to follow nationally recognized inspection standards, and backed by over 13 years of hands-on pool experience.</p></div>
  <div class="grid g2">
    <figure class="cert">{photo(IMG + "cert-cpi.jpg", "CPI Certified Pool Inspector certificate for Courtney Mize", "16/9", "object-fit:contain;background:#fff")}<figcaption><strong>CPI</strong> · Certified Pool Inspector</figcaption></figure>
    <figure class="cert">{photo(IMG + "cert-cpo.jpg", "Certified Pool & Spa Operator certificate for Courtney Mize", "16/9", "object-fit:contain;background:#fff")}<figcaption><strong>CPO</strong> · Certified Pool &amp; Spa Operator</figcaption></figure>
  </div>
</div></section>
<section class="pv" id="poolverse"><div class="wrap split">
  <div>
    <span class="eyebrow" style="color:var(--blue)">Introducing</span>
    <div class="pv-brand"><img src="/assets/img/poolverse-logo.png" alt="PoolVerse logo" width="76" height="76"><div><strong>PoolVerse</strong><span>Pool inspection software, built by Courtney Mize</span></div></div>
    <h2>The software is mine. The expertise behind it is too.</h2>
    <p class="sub">Software doesn't inspect a pool. Experience does. I built <strong>PoolVerse</strong> to capture the way I inspect after 13 years of cleaning, repairing and managing pools: what to check, in what order, and what a problem really means for the buyer.</p>
    <p class="sub" style="margin-top:12px">I'm the one on site with my hands on the equipment, running the leak tests and making the calls. PoolVerse lets me deliver it clearly and fast:</p>
    <ul class="checks" style="margin-top:14px">
      <li>Every finding photographed, rated and explained in plain English</li>
      <li>Equipment identified with age and expected lifespan</li>
      <li>Leak test results and water chemistry in one report</li>
      <li>Your report unlocks automatically the moment you pay</li>
    </ul>
    <p style="margin-top:18px"><a class="btn btn-primary" href="/sample-report">See a sample report</a> <a class="btn btn-line" href="https://www.poolversepro.com" target="_blank" rel="noopener">Visit PoolVerse</a></p>
  </div>
  <div>{REPORT_MOCK}</div>
</div></section>
<section><div class="wrap split">
  <div>
    <h2>Our mission</h2>
    <p class="sub">At Mize Pool Inspection, our mission is simple: provide clear, independent pool inspections that help buyers, homeowners and real estate professionals make confident, informed decisions.</p>
    <p class="sub" style="margin-top:14px">Every inspection is performed with attention to safety, system functionality and long-term performance, giving you a clear understanding of the pool and what to expect.</p>
  </div>
  <div class="card">
    <h3 style="margin-top:0">Why choose Mize Pool Inspection</h3>
    <ul class="checks">
      <li>Independent third-party inspections (no repair sales or service upsells)</li>
      <li>Detailed, photo-documented digital reports</li>
      <li>Flexible scheduling, including evenings &amp; weekends</li>
      <li>Fast turnaround times to support real estate timelines</li>
      <li>13+ years of hands-on pool industry experience</li>
      <li>Serving Chattanooga, Hamilton County and surrounding communities</li>
    </ul>
  </div>
</div></section>
{CTA}
"""
page("/about-us", "About Courtney Mize | Mize Pool Inspection", "Courtney Mize is a CPI and CPO certified pool inspector in Chattanooga with 13+ years in the pool industry. Independent, unbiased pool inspections.", about)

# ---------- Contact ----------
contact = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Contact</span><h1>Schedule your Mize Pool Inspection today</h1><p>Book online, call or text for fast communication. Email inquiries are also welcome. Evening and weekend appointments available.</p></div></section>
<section><div class="wrap grid g3">
  <div class="card">{icon('clock')}<h3>Book online</h3><p>Pick your package and preferred day.</p><p style="margin-top:14px"><a class="btn btn-primary btn-sm" href="{BOOK}">Book now</a></p></div>
  <div class="card">{icon('drop')}<h3>Call or text</h3><p><a href="tel:{PHONE_RAW}">{PHONE}</a></p><p style="margin-top:14px"><a class="btn btn-line btn-sm" href="sms:{PHONE_RAW}">Send a text</a></p></div>
  <div class="card">{icon('tag')}<h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
</div></section>
<section class="alt"><div class="wrap"><h2>Areas we serve</h2><div>{AREA_PILLS}</div></div></section>
"""
page("/contact-us", "Contact | Mize Pool Inspection Chattanooga", "Schedule a pool inspection in Chattanooga, TN. Call or text (423) 619-9310 or email clmize@mizepoolinspection.com.", contact)

# ---------- FAQs ----------
faq_schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
faq = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">FAQs</span><h1>Chattanooga Pool Inspection FAQs</h1><p>Clear, straightforward answers to the most common questions about pool inspections in Chattanooga, TN. Whether you're buying, selling or representing a client, our goal is clarity and confidence throughout the inspection process.</p></div></section>
<section><div class="wrap split" style="align-items:start">
  <div>{faq_list(faqs)}</div>
  <div class="card" style="text-align:center"><img src="{IMG}badge-cpo.png" alt="Certified Pool & Spa Operator badge" width="200" height="200" style="margin:0 auto 12px"><h3>Are you certified?</h3><p>Yes. CPI (Certified Pool Inspector) and CPO (Certified Pool &amp; Spa Operator), with over 13 years of professional pool industry experience.</p><p style="margin-top:16px"><a class="btn btn-primary" href="{BOOK}">Book an inspection</a></p></div>
</div></section>
{CTA}
"""
page("/pool-inspection-faqs-chattanooga-pool-inspection-questions-answered", "Pool Inspection FAQs Chattanooga | Mize Pool Inspection", "Answers about pool inspections in Chattanooga: what's included, how long it takes, leak checks, water testing and reports.", faq, faq_schema)

# ---------- Findings ----------
find = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Based on real inspections in the Chattanooga area</span><h1>Common Pool Inspection Findings</h1><p>Swimming pools contain many mechanical, structural and safety components. During professional pool inspections, a variety of issues may be found that can affect safety, performance or long-term reliability.</p></div></section>
<section><div class="wrap grid g3">{"".join(finding_card(i, t, d) for i, (t, d) in enumerate(findings, 1))}</div></section>
<section class="dark"><div class="wrap" style="max-width:820px">
  <h2>Why a pool inspection matters</h2>
  <p>Issues like the ones shown above are often not obvious to homeowners or buyers during a walkthrough. A professional pool inspection helps identify hidden safety concerns, equipment problems and potential water loss before they turn into costly repairs.</p>
</div></section>
{CTA}
"""
page("/common-pool-inspection-findings", "Common Pool Inspection Findings | Mize Pool Inspection", "Real problems found during pool inspections in the Chattanooga area, with photos: drain covers, leaks, cracked equipment, liners, grout and more.", find)

# ---------- SEO files ----------
paths = ["/"] + [h for h, _ in NAV if h != "/" and "#" not in h]
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in dict.fromkeys(paths):
        f.write(f"  <url><loc>{SITE}{'' if p == '/' else p}</loc></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("Built", len(set(paths)), "pages. Sample report:", HAS_SAMPLE, "Logo:", HAS_LOGO)
