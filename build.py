"""Builds the Mize Pool Inspection website (plain HTML, no framework).

Run:  python3 build.py
Edit the content below, run again, and commit. Vercel serves the folder as-is.
"""
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.mizepoolinspection.com"
PHONE = "(423) 619-9310"
PHONE_RAW = "+14236199310"
EMAIL = "clmize@mizepoolinspection.com"
BOOK = "/book"  # Vercel sends this to the PoolVerse booking link (see vercel.json)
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
<link rel="icon" href="{'/assets/favicon.png' if HAS_LOGO else '/assets/favicon.svg'}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Saira+Condensed:wght@300;400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/site.css">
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
          <li><a href="/common-pool-inspection-findings">Common findings</a></li>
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

faqs = [
    ("What's included in a pool inspection?", "The pool's structure and surface, visible mechanical systems, plumbing and circulation, safety items, and how the system performs. You get a digital report with photos, findings and recommendations."),
    ("Why do homebuyers need a pool inspection?", "A general home inspection usually doesn't cover the pool in depth. A pool inspection catches leaks, structural problems, unsafe or outdated equipment and maintenance issues before closing, while you can still negotiate."),
    ("How long does it take?", "Most inspections take 60 to 120 minutes. Larger pools, pools with spas and more complex systems take longer."),
    ("Can you inspect a pool that isn't running?", "Yes. Structure, surface, equipment, plumbing layout and safety features can still be checked, though some circulation and function tests may be limited."),
    ("Do you test the water?", "Yes. A full water chemistry panel with treatment recommendations is included in the Comprehensive package."),
    ("Do you check for leaks?", "Yes. The Advanced and Comprehensive packages include water loss monitoring, and a full leak investigation with dye testing and pressure testing is available."),
    ("How fast do I get my report?", "Within one business day after the inspection is complete and the invoice is paid."),
    ("What areas do you serve?", "Chattanooga and nearby, including " + ", ".join(AREAS[1:]) + "."),
    ("Are you certified?", "Yes. Certified Pool Inspector (CPI) and Certified Pool & Spa Operator (CPO), with more than 13 years in the pool industry."),
    ("Do you do repairs?", "No, and that's on purpose. We're independent, so our findings are never a sales pitch."),
]

findings = [
    ("Cracked main drain cover", "Weakens suction protection. Should be replaced right away."),
    ("Exposed electrical conduit", "Leaves wiring unprotected. Needs a qualified electrician."),
    ("Cracked skimmer housing", "Lets water escape behind the shell, a common source of water loss."),
    ("Cracked filter housing", "Can leak or fail under pressure. Often needs replacement."),
    ("Leaking pump housing", "Wastes water and lowers system efficiency."),
    ("Damaged ladder step", "A trip and fall hazard getting in or out."),
    ("Rusted diving board hardware", "Can weaken the board's supports. Needs a safety check."),
    ("Low water level", "Hurts skimmer performance and can point to a leak."),
    ("Liner pulling from the track", "Vinyl liners can come loose from the coping over time."),
    ("Cracked pump union", "A common leak point at the equipment pad."),
    ("Tile line grout failure", "Lets water behind the structure and adds to water loss."),
    ("Structural crack in the shell", "Can cause water loss and may signal movement."),
    ("Swollen pressure-side plumbing", "Usually from a pump running dry and overheating."),
    ("Depression in the liner floor", "May mean washout or settling under the liner."),
    ("Leaking pump adapter", "Often a loose fitting, failed seal or old thread sealant."),
    ("Deck settlement", "Separation that points to ground movement under the deck."),
]

def finding_card(i, t, d):
    img = next((f"/assets/findings/{i:02d}.{e}" for e in ("jpg", "jpeg", "png", "webp") if os.path.exists(os.path.join(ROOT, "assets", "findings", f"{i:02d}.{e}"))), None)
    pic = f'<img src="{img}" alt="{escape(t)}" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;margin-bottom:14px">' if img else ""
    return f'<div class="card">{pic}<h3 style="margin-top:0">{escape(t)}</h3><p>{escape(d)}</p></div>'


# ---------- Home ----------
why = [
    ("badge", "Certified and experienced", "Certified Pool Inspector (CPI) and Certified Pool & Spa Operator (CPO), with more than 13 years working on pools."),
    ("scale", "Truly independent", "We don't sell repairs or equipment, so nothing in your report is there to sell you something."),
    ("camera", "Clear photo reports", "Every finding is photographed and rated, with a plain-English summary you and your agent can act on."),
    ("clock", "Built for closing dates", "Evening and weekend appointments, and your report within one business day."),
]
covers = [
    ("home", "Structure & surfaces", "Shell, plaster or liner, tile line, coping and deck."),
    ("gauge", "Equipment", "Pumps, filters, heaters, automation and valves."),
    ("drop", "Plumbing & circulation", "Visible lines, flow, suction and leak signs."),
    ("shield", "Safety", "Drain covers, barriers, ladders, rails, covers and alarms."),
    ("flask", "Water chemistry", "Full lab-style panel in the Comprehensive package."),
    ("tag", "Spa systems", "Spa shell, jets, heater and controls when present."),
    ("badge", "Electrical bonding", "Visual check of bonding and grounding at the equipment and pool."),
    ("scale", "Safety compliance", "Barriers, gates and anti-entrapment items against current standards."),
]
home = f"""
<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow">Chattanooga, TN · CPI &amp; CPO certified</span>
      <h1>Know exactly what you're buying <span class="g">before you close.</span></h1>
      <p class="lead">Independent pool and spa inspections for homebuyers, homeowners and real estate agents across Chattanooga and North Georgia.</p>
      <div class="ctas"><a class="btn btn-gold" href="{BOOK}">Book an inspection</a><a class="btn btn-ghost" href="/pool-inspection-services-pricing">See packages &amp; pricing</a></div>
      <div class="trust"><span>✓ 13+ years in the pool industry</span><span>✓ No repair upsells</span><span>✓ Report in 1 business day</span></div>
    </div>
    <div class="hero-card">
      <h3>Every inspection includes</h3>
      <ul>
        <li>✓ Structure, surface, deck and tile</li>
        <li>✓ Pump, filter, heater and automation</li>
        <li>✓ Safety and drain cover check</li>
        <li>✓ Photo report with a clear summary</li>
      </ul>
      <p style="margin:16px 0 0;font-size:14px;color:#cbd5e1">Packages from <strong style="color:#21e3da">$275</strong></p>
    </div>
  </div>
  <svg class="wave" viewBox="0 0 1440 60" preserveAspectRatio="none"><path d="M0 30 C240 60 480 0 720 25 C960 50 1200 10 1440 30 L1440 60 L0 60Z" fill="#fff"/></svg>
</section>

<section>
  <div class="wrap">
    <div class="section-head"><span class="eyebrow" style="color:var(--blue)">Why Mize</span><h2>An inspector who only works for you</h2><p class="sub">A pool can be one of the most expensive things to repair on a property. You deserve an honest look from someone with nothing to sell.</p></div>
    <div class="grid g4">{"".join(f'<div class="card">{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)}</div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">Packages</span><h2>Simple, upfront pricing</h2><p class="sub">Pick the depth you need. Leak investigation and pressure testing are available as add-ons.</p></div>
    {plans_html()}
    <p class="note" style="text-align:center;margin-top:20px">Need underground plumbing checked? <a href="/pool-leak-investigation-pressure-testing">See leak investigation &amp; pressure testing</a>.</p>
  </div>
</section>

<section>
  <div class="wrap split">
    <div>
      <span class="eyebrow" style="color:var(--blue)">What we check</span>
      <h2>A top-to-bottom look at the pool</h2>
      <div class="grid g2" style="margin-top:20px">{"".join(f'<div>{icon(i)}<h3 style="margin:10px 0 4px;font-size:16px">{t}</h3><p class="note" style="margin:0">{d}</p></div>' for i, t, d in covers)}</div>
    </div>
    <div>{REPORT_MOCK}<p class="note" style="text-align:center;margin-top:12px"><a href="/sample-report">See a real sample report →</a></p></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">How it works</span><h2>Booked in minutes, reported in a day</h2></div>
    <div class="steps">
      <div class="step"><h3>Book online</h3><p>Pick your package and a day that fits your inspection period.</p></div>
      <div class="step"><h3>We inspect</h3><p>Most inspections take 60–120 minutes. You or your agent are welcome to be there.</p></div>
      <div class="step"><h3>Get your report</h3><p>A photo report with ratings and a clear summary, within one business day.</p></div>
      <div class="step"><h3>Negotiate with confidence</h3><p>Use real findings to ask for repairs or credits before closing.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap split">
    <div>
      <span class="eyebrow" style="color:var(--blue)">For real estate agents</span>
      <h2>A pool inspector your buyers can count on</h2>
      <ul class="list">
        <li>Fast scheduling that fits inspection deadlines, including evenings and weekends</li>
        <li>Easy-to-read photo reports you can share with the other side</li>
        <li>Independent findings, never a repair sales pitch</li>
        <li>Covering Hamilton County and the surrounding area</li>
      </ul>
      <p style="margin-top:20px"><a class="btn btn-primary" href="{BOOK}">Book for your client</a></p>
    </div>
    <div class="card">
      <h3 style="margin-top:0">Areas we serve</h3>
      <div>{"".join(f'<span class="pill">{a}</span>' for a in AREAS)}</div>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">Real inspection findings</span><h2>What we find on Chattanooga pools</h2><p class="sub">Actual problems from our inspections, and why they matter to a buyer.</p></div>
    <div class="grid g3">{"".join(finding_card(i, t, d) for i, (t, d) in list(enumerate(findings, 1))[:6])}</div>
    <p style="text-align:center;margin-top:24px"><a class="btn btn-line" href="/common-pool-inspection-findings">See all 16 findings</a></p>
  </div>
</section>
<section>
  <div class="wrap" style="max-width:820px">
    <div class="section-head center"><span class="eyebrow" style="color:var(--blue)">FAQs</span><h2>Common questions</h2></div>
    {"".join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in faqs[:5])}
    <p style="text-align:center;margin-top:24px"><a class="btn btn-line" href="/pool-inspection-faqs-chattanooga-pool-inspection-questions-answered">See all FAQs</a></p>
  </div>
</section>
{CTA}
"""
page("/", "Pool Inspection Chattanooga TN | Mize Pool Inspection", "Independent pool and spa inspections in Chattanooga, TN for homebuyers, homeowners and agents. CPI & CPO certified, 13+ years experience, photo reports in one business day.", home, BUSINESS)

# ---------- Pricing ----------
pricing = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Packages &amp; pricing</span><h1>Pool inspection packages</h1><p>Every package includes a detailed digital report with photos. Evening and weekend appointments available.</p></div></section>
<section><div class="wrap">{plans_html()}</div></section>
<section class="alt"><div class="wrap">
  <div class="section-head"><h2>Add-ons and other services</h2></div>
  <div class="grid g3">
    <div class="card">{icon('drop')}<h3>Leak investigation add-on</h3><p>$150 with the Advanced or Comprehensive package. $300 on its own.</p><p style="margin-top:12px"><a href="/pool-leak-investigation-pressure-testing">Details →</a></p></div>
    <div class="card">{icon('gauge')}<h3>Underground pressure testing</h3><p>Priced by how the system is plumbed and how accessible it is. Call or text for a quote.</p><p style="margin-top:12px"><a href="/pool-leak-investigation-pressure-testing">Details →</a></p></div>
    <div class="card">{icon('building')}<h3>Commercial safety audits</h3><p>HOAs, apartments, hotels and gyms. Starting at $500 for a single pool.</p><p style="margin-top:12px"><a href="/commercial-pool-safety-compliance-audits">Details →</a></p></div>
  </div>
</div></section>
{CTA}
"""
page("/pool-inspection-services-pricing", "Pool Inspection Pricing Chattanooga | Mize Pool Inspection", "Essential ($275), Advanced ($400) and Comprehensive ($475) pool inspections in Chattanooga, TN. Leak investigation and pressure testing add-ons.", pricing)

# ---------- Leak ----------
leak = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Leak investigation &amp; pressure testing</span><h1>Find out where the water is going</h1><p>A non-invasive investigation to confirm water loss and pinpoint the likely source, so you know what to fix before you spend money.</p></div></section>
<section><div class="wrap split">
  <div>
    <h2>How we investigate</h2>
    <div class="steps" style="grid-template-columns:1fr;gap:18px">
      <div class="step"><h3>Visual and structural check</h3><p>Shell, tile line, cracks, steps, seams, fittings and every visible penetration.</p></div>
      <div class="step"><h3>Water loss monitoring and dye testing</h3><p>Digital monitoring with the system on and off to compare loss against evaporation, plus dye at skimmers, returns, light niches and the tile line.</p></div>
      <div class="step"><h3>Plumbing evaluation, if needed</h3><p>Pressure testing isolates underground lines to confirm or rule out a plumbing leak.</p></div>
    </div>
  </div>
  <div class="card">
    <h3 style="margin-top:0">Pricing</h3>
    <ul class="checks"><li>Standalone leak investigation: <strong>$300</strong></li><li>Add-on to Advanced or Comprehensive: <strong>$150</strong></li><li>Pressure testing: <strong>quoted</strong> by system layout and access</li><li>Photo report with clear next steps</li></ul>
    <p class="note">We diagnose, we don't repair. You get an honest answer and can choose who fixes it.</p>
    <a class="btn btn-primary" href="{BOOK}" style="margin-top:12px">Book a leak investigation</a>
  </div>
</div></section>
{CTA}
"""
page("/pool-leak-investigation-pressure-testing", "Pool Leak Detection & Pressure Testing Chattanooga | Mize Pool Inspection", "Non-invasive pool leak investigation and underground plumbing pressure testing in Chattanooga, TN. Water loss monitoring, dye testing and photo reports.", leak)

# ---------- Commercial ----------
commercial = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Commercial</span><h1>Pool safety &amp; compliance audits</h1><p>For HOAs, apartment communities, hotels, fitness centers and property managers getting ready for health department inspections.</p></div></section>
<section><div class="wrap split">
  <div>
    <h2>What we check</h2>
    <ul class="checks">
      <li>VGB Act compliance: anti-entrapment drain covers and SVRS where required</li>
      <li>Life safety: life rings, shepherd's hooks, signage and posted rules</li>
      <li>Circulation: pumps, filters, heaters, plumbing, valves and automation</li>
      <li>Electrical and bonding: visual review of accessible connections</li>
      <li>Optional digital leak screening</li>
    </ul>
    <p class="note">The audit is a visual evaluation at the time of inspection. It doesn't replace a health department inspection, and the local health authority makes the final compliance call.</p>
  </div>
  <div class="card">
    <h3 style="margin-top:0">Pricing</h3>
    <ul class="checks"><li>Single pool: <strong>from $500</strong>, by size and complexity</li><li>Multi-pool facilities: <strong>custom quote</strong></li><li>Leak diagnostic add-on: <strong>$650</strong></li></ul>
    <p class="note">Payment is due after the on-site audit. Your photo report is delivered once payment is received.</p>
    <a class="btn btn-primary" href="tel:{PHONE_RAW}" style="margin-top:12px">Call or text for a quote</a>
  </div>
</div></section>
{CTA}
"""
page("/commercial-pool-safety-compliance-audits", "Commercial Pool Safety Audits Chattanooga | Mize Pool Inspection", "Commercial pool safety and VGB compliance audits for HOAs, apartments, hotels and gyms in Chattanooga, TN.", commercial)

# ---------- Sample report ----------
sample_body = (
    f"""<object class="embed" data="/sample-report.pdf#view=FitH" type="application/pdf"><p>Your browser can't show the PDF here. <a href="/sample-report.pdf">Open the sample report</a>.</p></object>
<p style="text-align:center;margin-top:16px"><a class="btn btn-line" href="/sample-report.pdf" target="_blank" rel="noopener">Open or download the PDF</a></p>"""
    if HAS_SAMPLE
    else f"""<div class="split"><div>{REPORT_MOCK}</div><div><h2>Want to see a full report?</h2><p class="sub">Call, text or email and we'll send you a complete sample report from a real inspection, with personal details removed.</p><p style="margin-top:16px"><a class="btn btn-primary" href="mailto:{EMAIL}?subject=Sample%20pool%20inspection%20report">Email me a sample</a></p></div></div>"""
)
sample = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Sample report</span><h1>See what you'll get</h1><p>Every finding photographed and rated, with a plain-English summary up front. Delivered within one business day.</p></div></section>
<section><div class="wrap">{sample_body}</div></section>
{CTA}
"""
page("/sample-report", "Sample Pool Inspection Report | Mize Pool Inspection", "See a sample Mize Pool Inspection report: photos, ratings for every component and a clear summary.", sample)

# ---------- About ----------
HAS_ME = os.path.exists(os.path.join(ROOT, "assets", "courtney.jpg"))
ABOUT_PIC = ('<img src="/assets/courtney.jpg" alt="Courtney Mize, owner of Mize Pool Inspection" style="border-radius:16px;width:100%;aspect-ratio:4/5;object-fit:cover">' if HAS_ME else '<img src="/assets/logo-full.jpg" alt="Mize Pool Inspection logo" style="border-radius:16px">')
about = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Our story</span><h1>Hi, I'm Courtney Mize.</h1><p>Owner and lead inspector of Mize Pool Inspection, a locally owned company in Chattanooga, Tennessee.</p></div></section>
<section><div class="wrap split">
  <div>
    <h2>Why I started Mize Pool Inspection</h2>
    <p class="sub">I've spent about 13 years in the pool industry. I started out cleaning and maintaining pools, moved into repairs and equipment, and eventually managed service operations. Along the way I saw the same thing happen over and over: people bought homes with pools without anyone taking a real, independent look at them first.</p>
    <p class="sub" style="margin-top:14px">Most pool professionals focus on service or construction. A general home inspection usually gives the pool a quick glance at best. When a house is under contract and the clock is running, buyers had nowhere to turn for an honest, detailed answer about the pool. That's the gap I built this company to fill.</p>
    <p class="sub" style="margin-top:14px">So I made it simple: I inspect, I document everything with photos, and I explain it in plain language. I don't do repairs and I don't sell service plans, so nothing in your report is there to make me money later. You get the truth about the pool and the confidence to make your decision.</p>
    <h3 style="margin-top:28px">What you can count on</h3>
    <ul class="checks">
      <li>Detailed digital reports with photos of every finding</li>
      <li>Evening and weekend appointments</li>
      <li>Fast turnaround that fits real estate deadlines</li>
      <li>No repair sales and no service upsells, ever</li>
    </ul>
  </div>
  <div class="grid">
    {ABOUT_PIC}
    <div class="card">{icon('badge')}<h3>Certified Pool Inspector (CPI)</h3><p>Certified through the Pool &amp; Hot Tub Alliance (PHTA).</p></div>
    <div class="card">{icon('shield')}<h3>Certified Pool &amp; Spa Operator (CPO)</h3><p>Trained in water chemistry, circulation and pool safety.</p></div>
    <div class="card">{icon('home')}<h3>13 years in the pool industry</h3><p>Cleaning, maintenance, repairs and management.</p></div>
  </div>
</div></section>
<section class="alt"><div class="wrap"><h2>Proudly serving</h2><div>{"".join(f'<span class="pill">{a}</span>' for a in AREAS)}</div></div></section>
{CTA}
"""
page("/about-us", "About Courtney Mize | Mize Pool Inspection", "Courtney Mize is a CPI and CPO certified pool inspector in Chattanooga with 13+ years in the pool industry.", about)

# ---------- Contact ----------
contact = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Contact</span><h1>Let's get your inspection on the calendar</h1><p>Book online in two minutes, or reach out directly. Evening and weekend appointments available.</p></div></section>
<section><div class="wrap grid g3">
  <div class="card">{icon('clock')}<h3>Book online</h3><p>Pick your package and preferred day.</p><p style="margin-top:14px"><a class="btn btn-primary btn-sm" href="{BOOK}">Book now</a></p></div>
  <div class="card">{icon('drop')}<h3>Call or text</h3><p><a href="tel:{PHONE_RAW}">{PHONE}</a></p><p style="margin-top:14px"><a class="btn btn-line btn-sm" href="sms:{PHONE_RAW}">Send a text</a></p></div>
  <div class="card">{icon('tag')}<h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
</div></section>
<section class="alt"><div class="wrap"><h2>Areas we serve</h2><div>{"".join(f'<span class="pill">{a}</span>' for a in AREAS)}</div></div></section>
"""
page("/contact-us", "Contact | Mize Pool Inspection Chattanooga", "Book a pool inspection in Chattanooga, TN. Call or text (423) 619-9310.", contact)

# ---------- FAQs ----------
faq_schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
faq = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">FAQs</span><h1>Pool inspection questions, answered</h1></div></section>
<section><div class="wrap" style="max-width:820px">{"".join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in faqs)}</div></section>
{CTA}
"""
page("/pool-inspection-faqs-chattanooga-pool-inspection-questions-answered", "Pool Inspection FAQs Chattanooga | Mize Pool Inspection", "Answers about pool inspections in Chattanooga: what's included, how long it takes, leak checks, water testing and reports.", faq, faq_schema)

# ---------- Findings ----------
find = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Common findings</span><h1>What we find most often</h1><p>Real issues we see on Chattanooga-area pools, and why they matter to a buyer.</p></div></section>
<section><div class="wrap grid g3">{"".join(finding_card(i, t, d) for i, (t, d) in enumerate(findings, 1))}</div></section>
{CTA}
"""
page("/common-pool-inspection-findings", "Common Pool Inspection Findings | Mize Pool Inspection", "The most common problems found during pool inspections in the Chattanooga area and why they matter.", find)

# ---------- SEO files ----------
paths = ["/"] + [h for h, _ in NAV if h != "/"] + ["/pool-inspection-faqs-chattanooga-pool-inspection-questions-answered", "/common-pool-inspection-findings"]
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in dict.fromkeys(paths):
        f.write(f"  <url><loc>{SITE}{'' if p == '/' else p}</loc></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("Built", len(set(paths)), "pages. Sample report:", HAS_SAMPLE, "Logo:", HAS_LOGO)
