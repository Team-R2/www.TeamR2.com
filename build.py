#!/usr/bin/env python3
"""
Team R2 static site builder.

Every page shares one header/footer, so edit SETTINGS or page content here and run:
    python build.py
It rewrites the .html files next to this script (in the site folder).
No packages needed — plain Python 3.8+.

You can also just edit the generated .html files directly; this script is a convenience.
"""
import os, html
from datetime import date

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# SETTINGS — change these, then run build.py
# ---------------------------------------------------------------------------
S = {
    "site_url": "https://www.teamr2.com",
    "company": "R2 Fabrication, LLC",
    "brand": "Team R2",
    "email": "info@TeamR2.com",
    "phone": "817.720.6060",
    "street": "804 S Blue Mound Rd",
    "city": "Saginaw", "state": "TX", "zip": "76131",
    "sqft": "56,000",
    "hours": "Mon–Fri 7:00 am – 3:30 pm",
    # Careers buttons go to the Indeed company page
    "indeed_url": "https://www.indeed.com/cmp/R2-Fabrication-1/jobs",
    # Free key from https://web3forms.com (enter info@TeamR2.com, key is emailed to you)
    "web3forms_key": "c0acb7c6-a6e5-420e-9251-f9c2636cbb62",
    "maps_link": "https://maps.google.com/?q=804+South+Blue+Mound+Road+Saginaw+TX+76131",
    "maps_embed": "https://maps.google.com/maps?q=804%20S%20Blue%20Mound%20Rd%2C%20Saginaw%2C%20TX%2076131&z=14&output=embed",
}

# (page, label) or (page, label, [sub-pages])
NAV = [
    ("manufacturing.html", "Manufacturing", [
        ("fabrication-hvac.html", "HVAC Ductwork"),
        ("general-fabrication.html", "General Fabrication"),
        ("fabrication-misc.html", "Industrial"),
        ("strut-channel.html", "Strut Channel"),
        ("equipment.html", "Shop & Equipment"),
    ]),
    ("installation-services.html", "Installation"),
    ("about.html", "About"),
    ("careers.html", "Careers"),
]
MFG_CRUMB = '<a href="manufacturing.html">Manufacturing</a> / '

def e(s): return html.escape(s, quote=True)

TEL = "".join(c for c in S["phone"] if c.isdigit())
if len(TEL) == 10: TEL = "+1" + TEL
CUR = ' aria-current="page"'

ICONS = {
    "bolt": '<svg viewBox="0 0 24 24"><path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/></svg>',
    "layers": '<svg viewBox="0 0 24 24"><path d="m12 2 10 5-10 5L2 7l10-5z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/></svg>',
    "box": '<svg viewBox="0 0 24 24"><path d="M21 8 12 3 3 8v8l9 5 9-5V8z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/></svg>',
    "ruler": '<svg viewBox="0 0 24 24"><path d="M3 17 17 3l4 4L7 21l-4-4z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/></svg>',
    "users": '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="4"/><path d="M1 21v-1a7 7 0 0 1 14 0v1"/><path d="M17 4a4 4 0 0 1 0 8M23 21v-1a7 7 0 0 0-4-6.3"/></svg>',
    "truck": '<svg viewBox="0 0 24 24"><path d="M1 4h14v12H1zM15 9h4l4 4v3h-8"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/></svg>',
    "shield": '<svg viewBox="0 0 24 24"><path d="M12 2 4 5v6c0 5 3.5 9.5 8 11 4.5-1.5 8-6 8-11V5l-8-3z"/><path d="m9 12 2 2 4-4"/></svg>',
    "clock": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
    "tool": '<svg viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L2 10l8-8 2.3 2.3a4 4 0 0 0 2.4 2z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24"><path d="M12 22s8-7.2 8-13a8 8 0 1 0-16 0c0 5.8 8 13 8 13z"/><circle cx="12" cy="9" r="3"/></svg>',
}

def nav_item(item, filename):
    href, label = item[0], e(item[1])
    cur = CUR if href == filename else ""
    if len(item) == 2:
        return f'<a href="{href}"{cur}>{label}</a>'
    subs = item[2]
    inside = ' class="in-section"' if filename in [h for h, _ in subs] else ""
    links = "".join(nav_item(sub, filename) for sub in subs)
    return (f'<div class="nav-group"><a href="{href}"{cur}{inside}>{label}</a>'
            f'<button class="sub-toggle" type="button" aria-expanded="false" aria-controls="sub-nav" aria-label="Show {label} pages"></button>'
            f'<div class="sub-nav" id="sub-nav">{links}</div></div>')

def feature(icon, title, text):
    return f'<div class="feature"><div class="ico">{ICONS[icon]}</div><div><h3>{title}</h3><p>{text}</p></div></div>'

def gallery(items):
    """items: list of (image number, alt text)"""
    out = ['<div class="gallery">']
    for n, alt in items:
        out.append(f'<a href="images/full/{n}.jpg"><img src="images/thumb/{n}.jpg" alt="{e(alt)}" loading="lazy" width="640" height="480"></a>')
    out.append('</div>')
    return "\n".join(out)

def cta_band(title="Have drawings ready to bid?", text="Send plans, a sketch, or a sample part. We’ll come back with pricing and lead time.", btn="Request a Bid", href="contact.html"):
    return f'''
<section class="cta-band">
  <div class="container">
    <div><h2>{title}</h2><p>{text}</p></div>
    <div class="btn-row"><a class="btn btn-dark" href="{href}">{btn}</a></div>
  </div>
</section>'''

def page_hero(eyebrow, title, lead, crumb, img=None, buttons=""):
    img_html = f'<img src="images/full/{img}.jpg" alt="" fetchpriority="high">' if img else ""
    cls = "page-hero has-img" if img else "page-hero"
    return f'''
<section class="{cls}">
  {img_html}
  <div class="container">
    <div class="crumbs"><a href="index.html">Home</a> / {crumb}</div>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
    {buttons}
  </div>
</section>'''

def layout(filename, title, description, body, schema=True):
    addr_line = f'{S["street"]}, {S["city"]}, {S["state"]} {S["zip"]}'
    nav_html = "\n".join(nav_item(item, filename) for item in NAV)
    phone_top = f'<a href="tel:{TEL}">{S["phone"]}</a>' if S["phone"] else ""
    phone_foot = f'<li><a href="tel:{TEL}">{S["phone"]}</a></li>' if S["phone"] else ""
    hours_foot = f'<li>{S["hours"]}</li>' if S["hours"] else ""
    canonical = S["site_url"] + "/" + ("" if filename == "index.html" else filename)
    ld = ""
    if schema:
        ld = f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"LocalBusiness","name":"{S["brand"]}",
"url":"{S["site_url"]}","email":"{S["email"]}",{('"telephone":"' + S["phone"] + '",') if S["phone"] else ""}
"image":"{S["site_url"]}/images/hero.jpg","logo":"{S["site_url"]}/images/r2-logo.png",
"address":{{"@type":"PostalAddress","streetAddress":"{S["street"]}","addressLocality":"{S["city"]}","addressRegion":"{S["state"]}","postalCode":"{S["zip"]}","addressCountry":"US"}},
"areaServed":"United States","description":"Sheet metal manufacturer: HVAC ductwork, general fabrication, industrial fabrication, and strut channel. Ductwork installation for mechanical contractors."}}
</script>'''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{S["site_url"]}/images/hero.jpg">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#17181A" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" sizes="32x32" href="images/icon-32.png">
<link rel="apple-touch-icon" href="images/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar">
  <div class="container">
    <div class="tb-left"><span>{addr_line}</span>{phone_top}</div>
    <div class="tb-right"><a href="mailto:{S["email"]}">{S["email"]}</a></div>
  </div>
</div>
<header class="site-header">
  <div class="container">
    <a class="brand" href="index.html" aria-label="{S["brand"]} home">
      <img src="images/r2-logo.png" alt="" width="46" height="46">
      <span><span class="wordmark">TEAM <span>R2</span></span><span class="sub">Sheet Metal Manufacturing</span></span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {nav_html}
      <a class="btn btn-primary" href="contact.html"{CUR if filename == "contact.html" else ""}>Request a Bid</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container">
    <div class="foot-grid">
      <div>
        <div class="foot-brand"><img src="images/r2-logo.png" alt="" width="44" height="44"><span class="wordmark">TEAM <span>R2</span></span></div>
        <p>{S["brand"]} manufactures HVAC ductwork, general sheet metal items, industrial fabrication, and strut channel in our {S["sqft"]} sq. ft. shop in North Fort Worth. We ship anywhere.</p>
      </div>
      <div>
        <h4>What we do</h4>
        <ul>
          <li><a href="fabrication-hvac.html">HVAC ductwork</a></li>
          <li><a href="general-fabrication.html">General fabrication</a></li>
          <li><a href="fabrication-misc.html">Industrial</a></li>
          <li><a href="strut-channel.html">Strut channel</a></li>
          <li><a href="equipment.html">Shop &amp; equipment</a></li>
          <li><a href="installation-services.html">Installation</a></li>
        </ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="about.html">About R2</a></li>
          <li><a href="careers.html">Careers</a></li>
          <li><a href="contact.html">Request a bid</a></li>
          <li><a href="contact.html#location">Location</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="mailto:{S["email"]}">{S["email"]}</a></li>
          {phone_foot}
          <li>{S["street"]}<br>{S["city"]}, {S["state"]} {S["zip"]}</li>
          {hours_foot}
          <li><a href="{S["maps_link"]}" target="_blank" rel="noopener">Get directions →</a></li>
          <li><a href="text-updates.html">Text with Team R2</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© <span id="year">{date.today().year}</span> {S["brand"]}. All rights reserved.</span>
      <span><a href="privacy-policy.html">Privacy Policy</a><a href="sms.html">SMS Terms &amp; Conditions</a></span>
    </div>
  </div>
</footer>
<script src="js/site.js" defer></script>{CAPTCHA_JS if 'id="quote-form"' in body else ""}
</body>
</html>
'''

# Spam check on the Web3Forms forms: hCaptcha through Web3Forms' free proxy
# (no hCaptcha account or keys). Turned on in the Web3Forms dashboard.
CAPTCHA_JS = '\n<script src="https://web3forms.com/client/script.js" async defer></script>'

PAGES = {}

# ---------------------------------------------------------------------------
# HOME
# ---------------------------------------------------------------------------
PAGES["index.html"] = ("Team R2 | HVAC Ductwork & Sheet Metal Manufacturer | Fort Worth, TX",
"Team R2 manufactures HVAC ductwork, general sheet metal items, industrial fabrication, and strut channel in North Texas for mechanical contractors, and ships anywhere. Ductwork installation available.",
f'''
<section class="hero">
  <div class="hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">Saginaw · North Fort Worth, TX</span>
      <h1>Ductwork and sheet metal, manufactured <em>by people who’ve done the job.</em></h1>
      <p class="lead">Team R2 is a sheet metal manufacturer based in North Texas. We build HVAC ductwork, general fabrication, and industrial work, and ship it anywhere. We can also install ductwork for contractors who don’t install their own.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="contact.html">Request a Bid</a>
        <a class="btn btn-outline" href="manufacturing.html">See what we build</a>
      </div>
    </div>
    <div class="hero-media">
      <img src="images/hero.jpg" alt="Automated duct coil line on the R2 shop floor" width="1920" height="745" fetchpriority="high">
      <div class="hero-tag"><strong>{S["sqft"]} sq. ft.</strong> fabrication shop</div>
    </div>
  </div>
</section>

<section class="proof" aria-label="At a glance">
  <div class="container">
    <div class="stat"><div class="num">{S["sqft"]}</div><div class="label">sq. ft. shop in North Fort Worth</div></div>
    <div class="stat"><div class="num">4</div><div class="label">product lines: ductwork, general, industrial, strut</div></div>
    <div class="stat"><div class="num">5</div><div class="label">metals: galvanized, Paintgrip, stainless, black iron, aluminum</div></div>
    <div class="stat"><div class="num">1/4″</div><div class="label">plate capacity for industrial work</div></div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">What we manufacture</span>
      <h2>From a single fitting to a full building’s duct.</h2>
    </div>
    <div class="grid g4">
      <a class="card" href="fabrication-hvac.html"><div class="card-img"><img src="images/thumb/15.jpg" alt="Rectangular duct sections being assembled" loading="lazy"></div><div class="card-body"><h3>HVAC ductwork</h3><p>Rectangular, spiral round, flat oval, and welded duct in any size.</p><span class="more">Details</span></div></a>
      <a class="card" href="general-fabrication.html"><div class="card-img"><img src="images/thumb/51.jpg" alt="Fabricated sheet metal panel" loading="lazy"></div><div class="card-body"><h3>General fabrication</h3><p>Drain pans, roof curbs, equipment rails, saddles, hangers, sleeves, and more.</p><span class="more">Details</span></div></a>
      <a class="card" href="fabrication-misc.html"><div class="card-img"><img src="images/thumb/01.jpg" alt="Custom stainless steel housing" loading="lazy"></div><div class="card-body"><h3>Industrial</h3><p>Welded plate work, dust collection duct, platforms, and custom builds.</p><span class="more">Details</span></div></a>
      <a class="card" href="strut-channel.html"><div class="card-img"><img src="images/thumb/34.jpg" alt="Coils of galvanized steel on the shop floor" loading="lazy"></div><div class="card-body"><h3>Strut channel</h3><p>1-5/8″ pre-galvanized strut in 12 and 14 gauge.</p><span class="more">Details</span></div></a>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Who we work with</span>
      <h2>Two ways to work with R2.</h2>
      <p class="lead">Buy the material for your own crews, or have us install the ductwork too.</p>
    </div>
    <div class="grid g2">
      <div class="card audience">
        <span class="tag">You install your own work</span>
        <h3>We manufacture, your crews install</h3>
        <ul>
          <li>Duct and fittings built to your drawings</li>
          <li>General fabrication, industrial work, and strut from the same shop</li>
          <li>No minimum order</li>
          <li>Shipped to your job anywhere, or picked up in Saginaw</li>
        </ul>
        <a class="more" href="manufacturing.html">Manufacturing</a>
      </div>
      <div class="card audience dark">
        <span class="tag">You don’t install your own duct</span>
        <h3>We manufacture and install</h3>
        <ul>
          <li>One source for the duct and the crew</li>
          <li>From two-day jobs to multi-month projects</li>
          <li>Our shop builds on demand for active jobs</li>
          <li>Crews led by experienced foremen</li>
        </ul>
        <a class="more" href="installation-services.html">Installation</a>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container split">
    <div class="split-img"><img src="images/full/32.jpg" alt="R2 fabricator running the duct coil line" loading="lazy"></div>
    <div>
      <span class="eyebrow">Why R2</span>
      <h2>A shop run by metal workers.</h2>
      <p class="lead">Our people have worked this trade as installers, shop hands, foremen, and managers. We know what your job needs before you have to ask.</p>
      <div class="grid" style="gap:22px;margin-top:26px">
        {feature("clock", "Fast turnaround", "Our own coil line, cutting tables, and spiral machines keep your order moving.")}
        {feature("box", "Any quantity", "One fitting or a full building’s duct, with no minimum order.")}
        {feature("ruler", "Specialty builds", "We can build from drawings, copy an existing part, or measure on site. We take on work other shops turn down.")}
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">How it works</span>
      <h2>From drawings to your job site</h2>
    </div>
    <ol class="steps">
      <li><h3>Send the scope</h3><p>Drawings, specs, a sketch, or a sample part.</p></li>
      <li><h3>Bid &amp; review</h3><p>We price the job and confirm lead time with you.</p></li>
      <li><h3>Fabricate</h3><p>Built in our shop from galvanized, Paintgrip, stainless, black iron, or aluminum.</p></li>
      <li><h3>Ship or pick up</h3><p>We ship to your job, wherever it is, or you pick up at our Saginaw shop.</p></li>
      <li><h3>Install</h3><p>Your crews install the duct, or ours can.</p></li>
    </ol>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head" style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;max-width:none">
      <div><span class="eyebrow">Our work</span><h2 style="margin:0">From the shop floor</h2></div>
      <a class="btn btn-outline" href="equipment.html">Tour the shop</a>
    </div>
    {gallery([("09","Shop floor with duct fabrication lines"),("13","Fabricator working a sheet metal machine"),("21","CNC plasma cutting table"),("17","Galvanized round fitting"),("36","Duct sections on the roller line"),("38","Large-diameter ring fabrication"),("60","Custom enclosure with fan array"),("59","Painted steel platform frame")])}
  </div>
</section>
{cta_band()}
''')

# ---------------------------------------------------------------------------
# MANUFACTURING (overview). Manufacturing pages never mention installation; that belongs on the Installation page.
# ---------------------------------------------------------------------------
PAGES["manufacturing.html"] = ("Sheet Metal Manufacturing | Ductwork, General & Industrial Fabrication | Team R2",
"Team R2 manufactures HVAC ductwork, general sheet metal items, industrial fabrication, and strut channel in Saginaw / North Fort Worth, Texas, and ships anywhere.",
page_hero("Manufacturing", "What we manufacture",
  f"HVAC ductwork, general fabrication, industrial work, and strut channel, built in our {S['sqft']} sq. ft. shop in North Fort Worth and shipped anywhere.",
  "Manufacturing", img="31",
  buttons='<div class="btn-row"><a class="btn btn-primary" href="contact.html">Request a Bid</a></div>')
+ f'''
<section>
  <div class="container">
    <div class="grid g4">
      <a class="card" href="fabrication-hvac.html"><div class="card-img"><img src="images/thumb/15.jpg" alt="Rectangular duct sections being assembled" loading="lazy"></div><div class="card-body"><h3>HVAC ductwork</h3><p>Rectangular, spiral round, flat oval, and welded duct in any size.</p><span class="more">Details</span></div></a>
      <a class="card" href="general-fabrication.html"><div class="card-img"><img src="images/thumb/51.jpg" alt="Fabricated sheet metal panel" loading="lazy"></div><div class="card-body"><h3>General fabrication</h3><p>Drain pans, roof curbs, equipment rails, saddles, hangers, sleeves, and more.</p><span class="more">Details</span></div></a>
      <a class="card" href="fabrication-misc.html"><div class="card-img"><img src="images/thumb/01.jpg" alt="Custom stainless steel housing" loading="lazy"></div><div class="card-body"><h3>Industrial</h3><p>Welded plate work, dust collection duct, platforms, and custom builds.</p><span class="more">Details</span></div></a>
      <a class="card" href="strut-channel.html"><div class="card-img"><img src="images/thumb/34.jpg" alt="Coils of galvanized steel on the shop floor" loading="lazy"></div><div class="card-body"><h3>Strut channel</h3><p>1-5/8″ pre-galvanized strut in 12 and 14 gauge.</p><span class="more">Details</span></div></a>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container split">
    <div>
      <span class="eyebrow">The shop</span>
      <h2>Cut, formed, and welded in-house.</h2>
      <p>We run a coil line, CNC plasma and laser tables, spiral and flat oval machines, press brakes, and welding stations under one roof.</p>
      <ul class="checklist">
        <li>One fitting or a full building’s duct, with no minimum order</li>
        <li>Built from drawings, a sample part, or site measurements</li>
        <li>Capacity to 1/4″ plate</li>
        <li>Shipped anywhere, or picked up at our Saginaw shop</li>
      </ul>
      <a class="btn btn-outline" href="equipment.html">See the shop and equipment</a>
    </div>
    <div class="split-img"><img src="images/full/32.jpg" alt="R2 fabricator running the duct coil line" loading="lazy"></div>
  </div>
</section>
{cta_band()}
''')

# ---------------------------------------------------------------------------
# GENERAL FABRICATION
# ---------------------------------------------------------------------------
PAGES["general-fabrication.html"] = ("General Sheet Metal Fabrication | Drain Pans, Roof Curbs & More | Team R2",
"Custom drain pans, roof curbs, equipment rails, pipe and duct saddles, hangers, sleeves, housings, and filter racks, fabricated in Fort Worth in any quantity.",
page_hero("General fabrication", "General fabrication",
  "The sheet metal items a job needs besides the duct, made to your sizes in any quantity.",
  MFG_CRUMB + "General Fabrication", img="30",
  buttons='<div class="btn-row"><a class="btn btn-primary" href="contact.html?type=genfab">Request a Bid</a></div>')
+ f'''
<section>
  <div class="container">
    <div class="grid g2">
      <div class="panel">
        <h3>Job site items</h3>
        <ul class="checklist cols-2">
          <li>Drain pans</li>
          <li>Roof curbs</li>
          <li>Equipment rails</li>
          <li>Saddles</li>
          <li>Hangers</li>
          <li>Sleeves</li>
          <li>Braces and supports</li>
          <li>Roof adaptors</li>
          <li>Platform covers</li>
          <li>Burglar bars</li>
        </ul>
      </div>
      <div class="panel">
        <h3>Specialty items</h3>
        <ul class="checklist cols-2">
          <li>Housings</li>
          <li>Stainless steel filter racks</li>
          <li>Sound attenuators</li>
          <li>Battery racks</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container split">
    <div>
      <span class="eyebrow">Made to order</span>
      <h2>Don’t see it on the list?</h2>
      <p class="lead">If it’s made from sheet metal, ask us.</p>
      <div class="grid" style="gap:20px;margin-top:22px">
        {feature("ruler", "Built from drawings", "Send your drawings or specs and we’ll build to them.")}
        {feature("layers", "Copied from a sample", "Bring an existing part and we’ll reproduce it.")}
        {feature("box", "Any quantity", "One piece or a full run, with no minimum order.")}
      </div>
    </div>
    <div class="split-img"><img src="images/full/51.jpg" alt="Fabricated sheet metal panel with latches" loading="lazy"></div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Gallery</span><h2>General fabrication</h2></div>
    {gallery([("51","Fabricated panel"),("53","Custom formed collar"),("17","Round galvanized part"),("45","Curved panel"),("24","Stainless filter housing"),("48","Fan array enclosure"),("55","Bolted access panel"),("61","Press brake")])}
  </div>
</section>
{cta_band("Need something made?", "Send a sketch, a drawing, or a sample part.", "Request a Bid", "contact.html?type=genfab")}
''')

# ---------------------------------------------------------------------------
# STRUT CHANNEL ("Unistrut" is another company's brand name; do not use it here)
# ---------------------------------------------------------------------------
PAGES["strut-channel.html"] = ("Strut Channel Manufacturer | 1-5/8 in., 12 & 14 Gauge | Team R2",
"Team R2 manufactures 1-5/8 inch pre-galvanized strut channel in 12 and 14 gauge in Saginaw / North Fort Worth, Texas.",
page_hero("Strut channel", "Strut channel",
  "1-5/8″ pre-galvanized strut channel in 12 and 14 gauge, manufactured by R2.",
  MFG_CRUMB + "Strut Channel", img="34",
  buttons='<div class="btn-row"><a class="btn btn-primary" href="contact.html?type=strut">Request a price</a></div>')
+ '''
<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">What we make</span><h2>Two gauges, one profile</h2>
      <p class="lead">Tell us the gauge, length, and quantity you need, and we’ll price it with the rest of your order.</p></div>
    <div class="table-wrap">
    <table class="equip">
      <thead><tr><th>Size</th><th>Gauge</th><th>Finish</th></tr></thead>
      <tbody>
        <tr><td>1-5/8″</td><td>12 gauge</td><td>Pre-galvanized</td></tr>
        <tr><td>1-5/8″</td><td>14 gauge</td><td>Pre-galvanized</td></tr>
      </tbody>
    </table>
    </div>
  </div>
</section>
''' + cta_band("Need strut for your next job?", "Send us the gauge, lengths, and quantity.", "Request a price", "contact.html?type=strut"))

# ---------------------------------------------------------------------------
# HVAC DUCTWORK
# ---------------------------------------------------------------------------
PAGES["fabrication-hvac.html"] = ("HVAC Ductwork Fabrication | Rectangular, Spiral, Oval & Welded | Team R2",
"Rectangular, spiral round, flat oval, and welded duct and fittings in any size, including grease, flue, and fume exhaust, fabricated in Fort Worth and shipped anywhere.",
page_hero("HVAC ductwork", "HVAC ductwork",
  f"Our {S['sqft']} sq. ft. shop in North Fort Worth builds custom HVAC duct in any size and any quantity, and ships it anywhere.",
  MFG_CRUMB + "HVAC Ductwork", img="13",
  buttons='<div class="btn-row"><a class="btn btn-primary" href="contact.html">Request a Bid</a></div>')
+ f'''
<section>
  <div class="container">
    <div class="grid g2">
      <div class="panel">
        <h3>Duct, fabricated to order</h3>
        <ul class="checklist">
          <li>Rectangular duct and fittings</li>
          <li>Spiral round pipe and fittings, 4″ to 108″</li>
          <li>Flat oval spiral pipe and fittings</li>
          <li>Double wall and insulated round, oval, and rectangular duct</li>
          <li>Long seam welded pipe</li>
          <li>Grease duct and flue</li>
          <li>Fume and lab exhaust duct</li>
          <li>Perforated and PVC-coated duct</li>
        </ul>
      </div>
      <div class="panel">
        <h3>Fittings and accessories</h3>
        <ul class="checklist">
          <li>Collars, spin-ins, conical taps, and saddle taps</li>
          <li>Volume dampers and blast gates</li>
          <li>Turning vanes</li>
          <li>Flexible canvas connections</li>
          <li>End plugs and couplings</li>
          <li>TDC corners and clips</li>
          <li>S-locks, slips, and drives</li>
          <li>Angle rings</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container split">
    <div>
      <span class="eyebrow">Materials</span>
      <h2>The metal your spec calls for.</h2>
      <p>We build HVAC and exhaust duct in any size, in the gauge your project requires.</p>
      <div class="table-wrap">
      <table class="equip">
        <thead><tr><th>Metal</th><th>Gauge</th></tr></thead>
        <tbody>
          <tr><td>Galvanized steel</td><td>26 to 10 gauge</td></tr>
          <tr><td>Paintgrip / paintlock (galvanneal)</td><td>Any gauge</td></tr>
          <tr><td>Stainless steel</td><td>Any gauge</td></tr>
          <tr><td>Black iron</td><td>Any gauge</td></tr>
          <tr><td>Aluminum</td><td>Any gauge</td></tr>
        </tbody>
      </table>
      </div>
      <p style="margin-top:16px">Spiral pipe is available up to 16 gauge.</p>
    </div>
    <div class="split-img"><img src="images/full/34.jpg" alt="Coils of sheet metal staged on the shop floor" loading="lazy"></div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Before it ships</span><h2>Drawings and prefabrication</h2></div>
    <div class="grid g3">
      {feature("ruler", "Shop drawings", "We can provide shop and submittal drawings for your fabrication order.")}
      {feature("layers", "Takeoff", "Send the plans and we’ll take off the duct for your bid.")}
      {feature("box", "Prefabricated sections", "Order duct in prefabricated sections with the taps already on.")}
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container split flip">
    <div>
      <span class="eyebrow">Bid faster</span>
      <h2>What to send us</h2>
      <p>The more we have up front, the faster and tighter the number.</p>
      <ul class="checklist">
        <li>Mechanical drawings and specs, or a shop drawing set</li>
        <li>Duct types and materials (galvanized, stainless, etc.)</li>
        <li>Pressure class or construction requirements, if specified</li>
        <li>Bid due date and when you need material on site</li>
      </ul>
      <a class="btn btn-primary" href="contact.html">Start a bid request</a>
    </div>
    <div class="split-img"><img src="images/full/20.jpg" alt="Rectangular-to-round duct transition" loading="lazy"></div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Gallery</span><h2>Inside the shop</h2></div>
    {gallery([("01","Stainless housing with access doors"),("09","Duct fabrication area"),("12","Ironworker"),("14","Transition plenum"),("15","Duct assembly"),("16","Fabricated plenum"),("17","Round fitting"),("20","Rectangular-to-round transition"),("25","Duct with test port"),("27","Fabricator at machine"),("28","Roll forming line"),("31","Shop interior"),("33","Coil racks"),("36","Duct roller line"),("45","Curved duct panel"),("53","Custom transition fitting")])}
  </div>
</section>
{cta_band("Need duct for your next job?", "One fitting or a full building. Tell us what you need.")}
''')

# ---------------------------------------------------------------------------
# INDUSTRIAL
# ---------------------------------------------------------------------------
PAGES["fabrication-misc.html"] = ("Industrial Metal Fabrication | Welded Plate, Ironwork & Custom Builds | Team R2",
"Custom industrial fabrication with capacity to 1/4 inch plate: welded plate work, dust collector duct, platforms, handrails, hoppers, cyclones, and ovens.",
page_hero("Industrial", "Industrial fabrication",
  "Custom fabrication for the gas industry and other industrial customers, with capacity to 1/4″ plate. We take the jobs other shops turn away.",
  MFG_CRUMB + "Industrial", img="30",
  buttons='<div class="btn-row"><a class="btn btn-primary" href="contact.html?type=industrial">Talk to us about a build</a></div>')
+ f'''
<section>
  <div class="container">
    <div class="grid g2">
      <div class="panel">
        <h3>Industrial capabilities</h3>
        <ul class="checklist">
          <li>Welded plate work, with capacity to 1/4″</li>
          <li>Ironwork: structural angles, channels, and beams</li>
          <li>Ladders, stairs, platforms, and handrails</li>
          <li>Duct and connections for dust collectors</li>
        </ul>
        <p>Need heavier plate? Ask us. We can supply that too.</p>
      </div>
      <div class="panel">
        <h3>Custom builds</h3>
        <ul class="checklist">
          <li>Hoppers and cyclones</li>
          <li>Ovens (up to 6′ H × 8′ W × 30′ L)</li>
          <li>Cage ladders</li>
          <li>HEPA air cleaners</li>
          <li>Large housings and enclosures</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container split">
    <div class="split-img"><img src="images/full/54.jpg" alt="Large custom steel enclosure" loading="lazy"></div>
    <div>
      <span class="eyebrow">Specialty work</span>
      <h2>Have a project no one else will take?</h2>
      <p class="lead">Along with HVAC and industrial work, we do the specialty jobs you and your customers need.</p>
      <div class="grid" style="gap:20px;margin-top:22px">
        {feature("ruler", "Built from drawings", "Send your drawings or specs and we’ll build to them.")}
        {feature("layers", "Copied from a sample", "Bring an existing part and we’ll reproduce it.")}
        {feature("pin", "Measured on site", "We can come measure the space and build to fit.")}
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Gallery</span><h2>Industrial work</h2></div>
    {gallery([("01","Stainless housing with access doors"),("30","Industrial fabrication bay"),("22","Housing with fan array"),("24","Stainless filter housing"),("35","Air cleaner enclosure"),("37","Rooftop equipment housing"),("38","Large-diameter ring"),("46","Stainless housing interior"),("47","Fan housing"),("48","Fan array enclosure"),("51","Fabricated panel"),("52","Steel framing"),("54","Custom steel enclosure"),("55","Bolted access panel"),("58","Steel frame assembly"),("59","Painted platform frame")])}
  </div>
</section>
{cta_band("Let’s solve your fabrication problem.", "No minimum order. Built to your spec. Fast turnaround.", "Talk to Us", "contact.html?type=industrial")}
''')

# ---------------------------------------------------------------------------
# INSTALLATION
# ---------------------------------------------------------------------------
PAGES["installation-services.html"] = ("Ductwork Installation for Mechanical Contractors | Texas | Team R2",
"Ductwork installation for mechanical contractors across Texas, backed by R2's own shop. From two-day jobs to multi-month projects.",
page_hero("Installation", "Ductwork installation",
  "For mechanical contractors across Texas who don’t install their own duct. Our shop builds it and our crews install it.",
  "Installation", img="10",
  buttons='<div class="btn-row"><a class="btn btn-primary" href="contact.html?type=install">Request an install bid</a></div>')
+ f'''
<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">The R2 advantage</span><h2>Installation backed by our own shop</h2>
      <p class="lead">We run the shop and the install crew, so the ductwork we build moves on one schedule from the shop floor to your job site.</p></div>
    <div class="grid g3">
      {feature("box", "One source", "The duct and the crew come from the same company, so you have one call to make.")}
      {feature("bolt", "Faster lead times", "Our shop builds on demand for our active install jobs, so you get material sooner.")}
      {feature("truck", "Projects big and small", "Two days of work or a months-long commercial project get the same experience and urgency.")}
      {feature("users", "Experienced crews", "Our installers, foremen, and managers have worked every part of this trade.")}
      {feature("layers", "BIM coordination", "On jobs we install, we coordinate the ductwork model with the other trades and provide the submittal drawings.")}
      {feature("tool", "Prefabricated in our shop", "Sections can leave our shop with the taps already on, so there is less to do in the field.")}
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container split">
    <div class="split-img"><img src="images/full/57.jpg" alt="Installed ductwork and equipment" loading="lazy"></div>
    <div>
      <span class="eyebrow">Scope</span>
      <h2>What our crews install</h2>
      <ul class="checklist">
        <li>Every type of ductwork we fabricate: rectangular, round and oval spiral pipe, and long seam welded</li>
        <li>UL listed grease duct, flue pipe, and fume/lab exhaust systems</li>
        <li>PVC, CPVC, and FRP ductwork</li>
        <li>Underground poly duct</li>
        <li>Dust collectors and ductwork systems</li>
        <li>Specialty housings</li>
      </ul>
      <a class="btn btn-primary" href="contact.html?type=install">Tell us about your project</a>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">In the details</span><h2>What an install job can include</h2>
      <p class="lead">Every job is bid to its own drawings and specs. These are items our install scope has covered on past work.</p></div>
    <div class="grid g2">
      <div class="panel"><h3>Ductwork and accessories</h3>
        <ul class="checklist">
          <li>Lined and double wall ductwork</li>
          <li>Stainless steel duct, including welded lab exhaust and duct at humidifiers</li>
          <li>Hangers, supports, sealing, and duct labeling</li>
          <li>Insulated flexible duct to diffusers</li>
          <li>Flexible connectors and turning vanes</li>
          <li>Duct access doors</li>
        </ul></div>
      <div class="panel"><h3>Dampers, air devices, and louvers</h3>
        <ul class="checklist">
          <li>Volume dampers, with remote cable operators above hard ceilings</li>
          <li>Fire, smoke, and combination fire/smoke dampers</li>
          <li>Motor operated control dampers and backdraft dampers</li>
          <li>Grilles, registers, and diffusers, including HEPA filter diffusers</li>
          <li>Wall louvers</li>
          <li>Sound attenuators</li>
        </ul></div>
      <div class="panel"><h3>Labor for equipment you furnish</h3>
        <ul class="checklist">
          <li>VAV and fan powered terminal boxes, and air valves</li>
          <li>Fans and ducted fan coil units</li>
          <li>Duct mounted coils, humidifier manifolds, smoke detectors, and airflow stations</li>
          <li>Air handling units, set together with your crew</li>
          <li>Roof curbs located and set</li>
          <li>Removal of existing ductwork on renovations</li>
        </ul></div>
      <div class="panel"><h3>Paperwork and field support</h3>
        <ul class="checklist">
          <li>3D shop drawings and as-built drawings</li>
          <li>Submittals for the items we provide</li>
          <li>Duct pressure testing when the specs call for it</li>
          <li>A person to assist your test and balance contractor</li>
          <li>Duct wrapped for delivery and openings kept covered during construction</li>
          <li>Our own project management and field supervision</li>
        </ul></div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Gallery</span><h2>Installation projects</h2></div>
    {gallery([("02","Service walkway with ductwork"),("08","Installed equipment housing"),("18","Duct run at ceiling"),("19","Installed grille"),("23","Spiral duct at ceiling"),("39","Exposed spiral duct"),("40","Spiral duct under roof trusses"),("43","Rectangular duct installation"),("50","Exposed round duct"),("56","Installed spiral duct"),("57","Mechanical room"),("26","Installed equipment")])}
  </div>
</section>
{cta_band("Have an install project?", "Tell us the scope. We’ll help you plan it and build it faster than you expect.", "Get a Quote", "contact.html?type=install")}
''')

# ---------------------------------------------------------------------------
# EQUIPMENT
# ---------------------------------------------------------------------------
PAGES["equipment.html"] = ("Shop & Equipment | Team R2 | Saginaw, TX",
f"Inside R2's {S['sqft']} sq. ft. fabrication shop in North Fort Worth: coil line, CNC plasma and laser cutting, two spiral machines, shears, press brakes, and more.",
page_hero("Shop & equipment", "Our shop",
  f"{S['sqft']} sq. ft. in Saginaw, set up to build the full range of HVAC and industrial sheet metal.",
  MFG_CRUMB + "Shop &amp; Equipment", img="31")
+ f'''
<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Equipment</span><h2>What’s on the floor</h2>
      <p class="lead">Contractors ask what we run before they send work. Here’s the short list.</p></div>
    <!-- CONFIRM each row (machine type, count, and capacity) before publishing. Add a "Capacity" column when numbers are known. -->
    <div class="table-wrap">
    <table class="equip">
      <thead><tr><th>Equipment</th><th>What it does for your job</th></tr></thead>
      <tbody>
        <tr><td>Automated coil line</td><td>Uncoils, flattens, notches, and cuts sheet for rectangular duct straight from the coil.</td></tr>
        <tr><td>CNC plasma cutting tables (2)</td><td>Cuts fittings, transitions, and heavier-gauge parts from nested layouts.</td></tr>
        <tr><td>CNC laser cutting table</td><td>Clean, precise cuts for detailed parts, stainless, and specialty work.</td></tr>
        <tr><td>Spiral pipe machines (2)</td><td>Two machines forming spiral round pipe in-house, so round duct doesn’t wait in line.</td></tr>
        <tr><td>Flat oval machine</td><td>Forms flat oval pipe in-house.</td></tr>
        <tr><td>Roll formers / lockformers / turning machines</td><td>Form Pittsburgh locks, seams, and connectors, and form round fittings.</td></tr>
        <tr><td>Power shears (2)</td><td>Cut sheet and plate up to 1/4″ thick.</td></tr>
        <tr><td>CNC press brakes (2)</td><td>Bend panels, angles, and heavy-gauge parts.</td></tr>
        <tr><td>Ironworker</td><td>Punches, notches, and cuts angle, flat bar, and channel for supports and structural work.</td></tr>
        <tr><td>Spot, MIG/TIG, and laser welding</td><td>Welds galvanized, carbon, stainless, and aluminum, including long seam welded pipe and grease duct.</td></tr>
        <tr><td>Forklifts and shipping dock</td><td>Stage and load orders for delivery or will-call pickup.</td></tr>
        <tr><td>Power rolls</td><td>Roll light gauge up to 3/16″ plate, up to 8 ft wide.</td></tr>
        <tr><td>Overhead crane</td><td>Handles heavy pieces for industrial work.</td></tr>
      </tbody>
    </table>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="grid g3">
      <div class="card"><div class="card-img"><img src="images/thumb/21.jpg" alt="CNC plasma cutting table" loading="lazy"></div><div class="card-body"><h3>Cutting</h3><p>CNC plasma and laser tables, shears, and the coil line handle everything from light-gauge duct to 1/4″ plate.</p></div></div>
      <div class="card"><div class="card-img"><img src="images/thumb/41.jpg" alt="Spiral pipe machine" loading="lazy"></div><div class="card-body"><h3>Forming</h3><p>Two spiral machines, roll formers, and press brakes for round, oval, and rectangular work.</p></div></div>
      <div class="card"><div class="card-img"><img src="images/thumb/13.jpg" alt="Fabricator at spot welder" loading="lazy"></div><div class="card-body"><h3>Assembly &amp; welding</h3><p>Spot, MIG, and TIG welding for duct, housings, and industrial builds.</p></div></div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Gallery</span><h2>Around the shop</h2></div>
    {gallery([("31","Main shop bay"),("09","Duct lines"),("32","Coil line"),("33","Coil racks"),("34","Coil storage"),("21","CNC plasma"),("41","Spiral pipe machine"),("28","Roll former"),("12","Ironworker"),("13","Spot welder"),("27","Fabricator at work"),("49","Power shear"),("62","Power shear"),("61","Press brake"),("06","Loading dock and staging"),("03","Shop exterior")])}
  </div>
</section>
{cta_band("Want to see it in person?", "Contractors are welcome to visit the shop. Let us know when you’d like to come by.", "Schedule a visit", "contact.html?type=general")}
''')

# ---------------------------------------------------------------------------
# ABOUT
# ---------------------------------------------------------------------------
PAGES["about.html"] = ("About Team R2 | Fort Worth, TX",
"Team R2 is a sheet metal manufacturer in Saginaw, Texas, and installs ductwork for mechanical contractors. Our team has worked every job in the trade.",
page_hero("About R2", "Built on decades in the trade.",
  "Team R2 is a manufacturer first: HVAC ductwork, general fabrication, and industrial work. We also install ductwork for mechanical contractors.",
  "About", img="36")
+ f'''
<section>
  <div class="container split">
    <div>
      <span class="eyebrow">Our story</span>
      <h2>A shop run by people who know the trade.</h2>
      <p>Team R2 gives our partners one source for fabricated ductwork, industrial items, and specialty needs. Metal workers who have been in the trade for decades run and manage our shop.</p>
      <p>From the shop floor to upper management, we’ve worked as installers, shop hands, shop foremen, and managers. We understand the business and what it takes to give you and your customers first-class products and service.</p>
      <p>Every day we build items for the HVAC industry, for industrial applications, and for specific products inside and outside HVAC. If you have a product that needs to be fabricated, we want to work with you.</p>
      <!-- IDEA: add founding year and a short founder/leadership note here -->
    </div>
    <div class="split-img"><img src="images/full/03.jpg" alt="Team R2 facility in Saginaw, Texas" loading="lazy"></div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">What you can expect</span><h2>How we work</h2></div>
    <div class="grid g2">
      {feature("users", "Trade experience at every level", "The people quoting and managing your job have done the work themselves.")}
      {feature("clock", "Speed", "We cut, form, and weld in our own shop, so lead times stay short.")}
      {feature("box", "No minimums", "One fitting or a full building. We treat both the same.")}
      {feature("tool", "Specialty capability", "Drawings, samples, or site measurements, we can build it.")}
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Safety &amp; standards</span><h2>Built right, built safe</h2>
      <p class="lead">Our duct is built to the construction standards your project specifies, and our crews work safely in the shop and on site.</p></div>
    <div class="grid g3">
      {feature("shield", "Safety first", "Safety training for our shop and field crews. Ask us for our safety documentation for your prequalification file.")}
      {feature("ruler", "Built to spec", "Gauge, reinforcement, and seams built to your project’s specified construction standard.")}
      {feature("truck", "Based in North Texas, shipping anywhere", "Our shop is in Saginaw. We work across Texas, including Dallas–Fort Worth, Austin, Houston, San Antonio, and Texarkana, and ship ductwork as far as California, Arizona, and Chicago.")}
    </div>
  </div>
</section>
{cta_band("Got a project for us?", "A standard ductwork order or a specialty build nobody else will attempt, let’s talk.", "Get in Touch")}
''')

# ---------------------------------------------------------------------------
# CAREERS
# ---------------------------------------------------------------------------
PAGES["careers.html"] = ("Careers | Sheet Metal & HVAC Jobs in Fort Worth | Team R2",
"Join Team R2. We hire sheet metal fabricators, installers, welders, and shop staff in Saginaw / North Fort Worth. See open jobs on Indeed.",
page_hero("Careers", "Build with R2.",
  "We’re a shop run by tradespeople, and we’re always looking for good people who want to build.",
  "Careers", img="61",
  buttons=f'<div class="btn-row"><a class="btn btn-primary" href="{S["indeed_url"]}" target="_blank" rel="noopener">See open jobs on Indeed</a></div>')
+ f'''
<section>
  <div class="container split">
    <div>
      <span class="eyebrow">Why work here</span>
      <h2>Learn from people who’ve done the job.</h2>
      <p>Our leaders came up through the trade as installers, shop hands, foremen, and managers. If you want to learn sheet metal the right way, or you already know it and want a shop that respects that, we want to hear from you.</p>
      <div class="grid" style="gap:20px;margin-top:22px">
        {feature("tool", "Real fabrication work", "HVAC duct, industrial builds, and specialty jobs keep the work varied.")}
        {feature("users", "Room to grow", "Move from helper to fabricator, installer to foreman.")}
        {feature("pin", "Location", f"{S['street']}, {S['city']}, {S['state']}, in North Fort Worth.")}
      </div>
    </div>
    <div class="split-img"><img src="images/full/27.jpg" alt="R2 team member at work in the shop" loading="lazy"></div>
  </div>
</section>

<section class="section-alt">
  <div class="container center" style="max-width:760px;text-align:center">
    <span class="eyebrow">Open positions</span>
    <h2>Current openings are posted on Indeed.</h2>
    <p class="lead center">We post every open job on Indeed, where you can read the details and apply.</p>
    <!-- IDEA: typical roles to mention once confirmed: sheet metal fabricator, HVAC duct installer, welder, apprentice/helper, CAD detailer, driver -->
    <div class="btn-row" style="justify-content:center;margin-top:10px">
      <a class="btn btn-primary" href="{S["indeed_url"]}" target="_blank" rel="noopener">View jobs on Indeed</a>
      <a class="btn btn-outline" href="contact.html?type=careers">Ask about a job</a>
    </div>
  </div>
</section>
''')

# ---------------------------------------------------------------------------
# CONTACT / QUOTE
# ---------------------------------------------------------------------------
PAGES["contact.html"] = ("Request a Bid | Contact Team R2 | Saginaw, TX",
"Request a bid for HVAC ductwork, general fabrication, industrial fabrication, strut channel, or ductwork installation. Send your project details and drawings link to Team R2.",
page_hero("Contact", "Request a bid",
  "Tell us about your project. The more detail you send, the faster we can price it. For quick questions, email us directly.",
  "Contact")
+ f'''
<section>
  <div class="container contact-grid">
    <div class="panel">
      <form id="quote-form" action="https://api.web3forms.com/submit" method="POST">
        <input type="hidden" name="access_key" value="{S["web3forms_key"]}">
        <input type="hidden" name="from_name" value="TeamR2.com website">
        <input type="hidden" name="subject" value="Website inquiry">
        <input type="hidden" name="redirect" value="{S["site_url"]}/thanks.html">
        <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">

        <div class="form-grid">
          <div class="full">
            <label for="request_type">What can we help with? <span class="req">*</span></label>
            <select id="request_type" name="request_type" required>
              <option data-key="fab" value="Bid request: HVAC ductwork">Bid request: HVAC ductwork</option>
              <option data-key="genfab" value="Bid request: general fabrication">Bid request: general fabrication</option>
              <option data-key="industrial" value="Bid request: industrial fabrication">Bid request: industrial fabrication</option>
              <option data-key="strut" value="Price request: strut channel">Price request: strut channel</option>
              <option data-key="fabinstall" value="Bid request: ductwork + installation">Bid request: ductwork + installation</option>
              <option data-key="install" value="Installation only">Installation only</option>
              <option data-key="pickup" value="Order for pickup">Order for pickup</option>
              <option data-key="general" value="General question">General question</option>
              <option data-key="careers" value="Careers question">Careers question</option>
            </select>
          </div>

          <h3 class="form-section">Your info</h3>
          <div><label for="name">Name <span class="req">*</span></label><input id="name" name="name" type="text" autocomplete="name" required></div>
          <div><label for="company">Company <span class="req">*</span></label><input id="company" name="company" type="text" autocomplete="organization" required></div>
          <div><label for="email">Email <span class="req">*</span></label><input id="email" name="email" type="email" autocomplete="email" required></div>
          <div><label for="phone">Phone <span class="req">*</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" required></div>
          <div class="full">
            <label for="role">You are a…</label>
            <select id="role" name="role">
              <option value="">Select one</option>
              <option>Mechanical contractor</option>
              <option>General contractor</option>
              <option>Building owner / facility</option>
              <option>Industrial / manufacturer</option>
              <option>Other</option>
            </select>
          </div>

          <h3 class="form-section">Project <span class="hint">(skip for general questions)</span></h3>
          <div><label for="project_name">Project name</label><input id="project_name" name="project_name" type="text"></div>
          <div><label for="project_city">Project city and state</label><input id="project_city" name="project_city" type="text" placeholder="City, state"></div>
          <div><label for="bid_date">Bid due date</label><input id="bid_date" name="bid_date" type="date"></div>
          <div><label for="need_by">Material needed on site by</label><input id="need_by" name="need_by" type="date"></div>
          <fieldset class="full">
            <legend>Duct / item types</legend>
            <div class="checks">
              <label><input type="checkbox" name="duct_types[]" value="Rectangular"> Rectangular</label>
              <label><input type="checkbox" name="duct_types[]" value="Spiral round"> Spiral round</label>
              <label><input type="checkbox" name="duct_types[]" value="Flat oval"> Flat oval</label>
              <label><input type="checkbox" name="duct_types[]" value="Snap lock"> Snap lock</label>
              <label><input type="checkbox" name="duct_types[]" value="Double wall / insulated"> Double wall / insulated</label>
              <label><input type="checkbox" name="duct_types[]" value="Fittings and accessories"> Fittings and accessories</label>
              <label><input type="checkbox" name="duct_types[]" value="Welded / grease"> Welded / grease</label>
              <label><input type="checkbox" name="duct_types[]" value="Flue / fume / lab exhaust"> Flue / fume / lab exhaust</label>
              <label><input type="checkbox" name="duct_types[]" value="General fabrication"> General fabrication</label>
              <label><input type="checkbox" name="duct_types[]" value="Industrial"> Industrial</label>
              <label><input type="checkbox" name="duct_types[]" value="Strut channel"> Strut channel</label>
            </div>
          </fieldset>
          <fieldset class="full">
            <legend>Materials</legend>
            <div class="checks">
              <label><input type="checkbox" name="materials[]" value="Galvanized"> Galvanized</label>
              <label><input type="checkbox" name="materials[]" value="Stainless"> Stainless</label>
              <label><input type="checkbox" name="materials[]" value="Aluminum"> Aluminum</label>
              <label><input type="checkbox" name="materials[]" value="Black iron"> Black iron</label>
              <label><input type="checkbox" name="materials[]" value="Paintgrip"> Paintgrip</label>
              <label><input type="checkbox" name="materials[]" value="Not sure"> Not sure</label>
            </div>
          </fieldset>
          <div class="full">
            <label for="plans_link">Link to drawings / specs <span class="hint">(Dropbox, Google Drive, OneDrive, Box, plan room…)</span></label>
            <input id="plans_link" name="plans_link" type="text" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="e.g. dropbox.com/… or drive.google.com/…">
          </div>
          <div class="full">
            <label for="message">Tell us about the job <span class="req">*</span></label>
            <textarea id="message" name="message" required placeholder="Scope, quantities, sizes, anything special. For pickup orders, list items and when you’ll pick up."></textarea>
          </div>
          <div class="full">
            <label for="heard">How did you hear about us?</label>
            <input id="heard" name="heard" type="text">
          </div>
          <div class="full">
            <input type="hidden" name="sms_consent_text_version" value="contact.html 2026-11-15">
            <label class="consent"><input type="checkbox" name="sms_consent" value="Yes - agreed to Team R2 texts">
              <span>Optional: By checking this box, you agree to receive SMS messages from Team R2, including 1:1 texts with Team R2 employees about your orders, pickups, deliveries and job schedules, and links to your shipments and production batches. Msg frequency varies. Msg &amp; data rates may apply. Reply HELP for help, STOP to opt out. Consent is not a condition of purchase. View our <a href="privacy-policy.html">Privacy Policy</a> and <a href="sms.html">Terms &amp; Conditions</a>.</span></label>
          </div>
          <div class="full">
            <div class="h-captcha" data-captcha="true"></div>
            <button class="btn btn-primary" type="submit">Send request</button>
            <div id="form-status" class="form-status" role="status" aria-live="polite"></div>
          </div>
        </div>
      </form>
    </div>

    <aside>
      <div class="panel" style="margin-bottom:24px">
        <div class="info-block"><h3>Email</h3><p><a href="mailto:{S["email"]}">{S["email"]}</a></p></div>
        {f'<div class="info-block"><h3>Phone</h3><p><a href="tel:{TEL}">{S["phone"]}</a></p></div>' if S["phone"] else ""}
        <div class="info-block"><h3>Shop &amp; pickup</h3><p>{S["street"]}<br>{S["city"]}, {S["state"]} {S["zip"]}</p></div>
        {f'<div class="info-block"><h3>Hours</h3><p>{S["hours"]}</p></div>' if S["hours"] else ""}
        <div class="info-block"><h3>Careers</h3><p><a href="careers.html">See open positions →</a></p></div>
        <div class="info-block"><h3>Text with Team R2</h3><p><a href="text-updates.html">Sign up to text with our team →</a></p></div>
      </div>
      <div id="location">
        <iframe class="map" src="{S["maps_embed"]}" title="Map to Team R2" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
        <p style="margin-top:10px"><a href="{S["maps_link"]}" target="_blank" rel="noopener">Open in Google Maps →</a></p>
      </div>
    </aside>
  </div>
</section>
''')

# ---------------------------------------------------------------------------
# THANKS / 404 / LOCATION redirect
# ---------------------------------------------------------------------------
PAGES["thanks.html"] = ("Thank You | Team R2", "Thanks for contacting Team R2.",
page_hero("Message sent", "Thank you.", "We got your request and will get back to you shortly.", "Thanks",
  buttons='<div class="btn-row"><a class="btn btn-primary" href="index.html">Back to home</a></div>'))

PAGES["404.html"] = ("Page Not Found | Team R2", "Page not found.",
page_hero("404", "We can’t find that page.", "It may have moved when we rebuilt the site.", "Not found",
  buttons='<div class="btn-row"><a class="btn btn-primary" href="index.html">Home</a><a class="btn btn-outline" href="contact.html">Contact us</a></div>'))

# ---------------------------------------------------------------------------
# PRIVACY + SMS (based on the policies on the current live site — have them reviewed)
# ---------------------------------------------------------------------------
PAGES["privacy-policy.html"] = ("Privacy Policy | Team R2", "Privacy policy for www.TeamR2.com and Team R2 Text Messaging, the Team R2 text message (SMS) program.",
page_hero("Legal", "Privacy Policy", "Effective date: November 15, 2026", "Privacy Policy") + f'''
<section><div class="container prose">
<p>Team R2 (“R2,” “we,” “us”) respects the privacy of every individual who interacts with our services, including visitors to www.TeamR2.com and participants in our text message (SMS) program. By providing personal information or opting in to messages, you agree to this policy.</p>
<h2>Information we collect</h2>
<ul><li>Contact details such as name, company, phone number, email, and address</li><li>Project, order, and business information</li><li>Service and transaction records</li><li>Records of communications with us</li><li>Device and usage data collected through cookies</li><li>Records of text message consent, including the date, the phone number, and how consent was given</li></ul>
<h2>How we collect it</h2>
<p>Directly from you, through our website forms, through text message interactions, automatically through website cookies, from third-party sources, and from orders placed in person or by phone.</p>
<h2>Text messages (SMS)</h2>
<p>If you opt in to <strong>Team R2 Text Messaging</strong>, the Team R2 employees handling your order, such as your estimator, salesperson, or shop and delivery coordinator, text with you 1:1 from their Team R2 business phone numbers about your orders, bids, pickups, deliveries, and job schedules, and answer your questions. Texts may include links to your shipments and production batches on our customer portal at https://customers.teamr2.com. We never use link shorteners. We do not send marketing, promotional, or automated text messages. Message frequency varies with your order and your questions. Message and data rates may apply. Reply <strong>STOP</strong> at any time to opt out; you will receive one final confirmation message and no further texts. Reply <strong>HELP</strong> for help, call <a href="tel:{TEL}">{S["phone"]}</a>, or email <a href="mailto:{S["email"]}">{S["email"]}</a>. Consent to receive text messages is not a condition of purchase. Team R2 employees who opt in also receive work-related text messages, such as schedule changes and shop notices, under the same terms. Full details are in our <a href="sms.html">SMS Terms &amp; Conditions</a>.</p>
<h2>How we use information</h2>
<p>To provide our services, communicate about orders and deliveries, process transactions, send text messages you opted in to, respond to inquiries, and comply with legal obligations.</p>
<h2>Sharing</h2>
<p>We do not sell, rent, or trade your personal information. We share it only with service providers who help us operate our business (such as our website form and text messaging providers), when required by law, or as part of a business transfer. <strong>Mobile opt-in information won’t be shared with third parties for marketing purposes. Mobile phone numbers and text message opt-in data will not be shared with or sold to third parties or affiliates for marketing or promotional purposes.</strong> Text messaging originator opt-in data and consent will not be shared with any third parties, excluding aggregators and providers of the text messaging services, who use it only to deliver our messages.</p>
<h2>Security and retention</h2>
<p>We use reasonable safeguards to protect your information, but no method of electronic transmission or storage is completely secure. We keep information only as long as needed for the purposes above, and we keep records of text message consent and opt-outs for as long as needed to show compliance.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you may request access to, correction of, or deletion of your personal information by contacting us. You can stop text messages at any time by replying STOP.</p>
<h2>Changes</h2>
<p>We may update this policy. The current version is always at <a href="privacy-policy.html">www.teamr2.com/privacy-policy.html</a>.</p>
<h2>Contact</h2>
<p>Email: <a href="mailto:{S["email"]}">{S["email"]}</a><br>Phone: <a href="tel:{TEL}">{S["phone"]}</a><br>Team R2, {S["street"]}, {S["city"]}, {S["state"]} {S["zip"]}</p>
</div></section>''')

PAGES["sms.html"] = ("SMS Terms & Conditions | Team R2", "Terms and conditions for Team R2 Text Messaging: 1:1 texts with Team R2 employees about your orders, bids, pickups, deliveries, and job schedules. What we send, how often, how to opt in, and how to stop.",
page_hero("Legal", "SMS Terms &amp; Conditions", "Team R2 Text Messaging, the text message program of Team R2", "SMS Terms &amp; Conditions") + f'''
<section><div class="container prose">
<p class="hint">Last updated: November 15, 2026</p>
<h2>Program description</h2>
<p>Team R2 Text Messaging is 1:1 texting between you and the Team R2 employees handling your order, such as your estimator, salesperson, or shop and delivery coordinator. They text from their Team R2 business phone numbers (Microsoft Teams) about your orders, bids, pickups, deliveries, and job schedules, and answer your questions. Texts may include links to your shipments and production batches on our customer portal at https://customers.teamr2.com. We never use link shorteners. We do not send marketing, promotional, bulk, or automated text messages under this program.</p>
<ul>
<li>The first text you get from a Team R2 employee’s number confirms that you are opted in to texts from Team R2, that message frequency varies and message and data rates may apply, and that you can reply HELP for help or STOP to opt out.</li>
<li>Reply <strong>STOP</strong> to a Team R2 employee’s number to stop texts from that number. Reply <strong>START</strong> to that number to receive them again.</li>
</ul>
<h2>How to opt in</h2>
<p>You can opt in to Team R2 texts in any of these ways:</p>
<ul>
<li><strong>Online:</strong> sign up at <a href="text-updates.html">www.teamr2.com/text-updates.html</a>, or check the text messaging box on our <a href="contact.html">bid request / pickup order form</a>.</li>
<li><strong>In person or by phone:</strong> when you place an order at our shop or call {S["phone"]}, tell us you want to text with our team. Our staff will go over the program details with you (message types, frequency, that message and data rates may apply, and how to stop), record your consent on the order, and may ask you to sign our <a href="text-consent-form.html">text message consent form</a>.</li>
<li><strong>By text:</strong> text a Team R2 employee’s business number, or reply START to it. You will get the confirmation message described above, and that employee can then text you about your order under these terms.</li>
</ul>
<p>Consent given in any of these ways covers texts from the Team R2 employees handling your order. Consent to receive text messages is not a condition of purchase, and you can opt out at any time.</p>
<h2>Message frequency</h2>
<p>Message frequency varies with your order and your questions. Message and data rates may apply.</p>
<h2>How to opt out</h2>
<p>Reply <strong>STOP</strong> to any message to cancel. You will receive one confirmation message, and no further messages will be sent from that number. To stop texts from every Team R2 number at once, call <a href="tel:{TEL}">{S["phone"]}</a> or email <a href="mailto:{S["email"]}">{S["email"]}</a>. To receive texts again, reply START or opt in again using one of the methods above.</p>
<h2>Help</h2>
<p>Reply <strong>HELP</strong> to any message, call <a href="tel:{TEL}">{S["phone"]}</a> ({S["hours"]}), or email <a href="mailto:{S["email"]}">{S["email"]}</a>.</p>
<h2>Team R2 employees</h2>
<p>Team R2 also sends work-related text messages to employees and crew members who opt in, such as schedule and shift changes, job-site and shop notices, and safety alerts. Team members opt in by giving the office their mobile number and signing Team R2’s <a href="text-consent-form.html">text message consent form</a>. Message frequency varies with the work schedule. Message and data rates may apply. Reply STOP at any time to stop, or HELP for help.</p>
<h2>Carriers</h2>
<p>Carriers are not liable for delayed or undelivered messages.</p>
<h2>Privacy</h2>
<p>We will not share your mobile number or text message opt-in information with third parties or affiliates for marketing or promotional purposes. Text messaging originator opt-in data and consent will not be shared with any third parties, excluding aggregators and providers of the text messaging services. See our <a href="privacy-policy.html">Privacy Policy</a>.</p>
<h2>Changes to these terms</h2>
<p>We may update these terms from time to time. The current version is always at <a href="sms.html">www.teamr2.com/sms.html</a>.</p>
<h2>Contact</h2>
<p>Team R2, {S["street"]}, {S["city"]}, {S["state"]} {S["zip"]} · <a href="tel:{TEL}">{S["phone"]}</a> · <a href="mailto:{S["email"]}">{S["email"]}</a>. Team R2 is the trade name of {S["company"]}.</p>
</div></section>''')

# ---------------------------------------------------------------------------
# TEXT UPDATES sign-up (the public SMS opt-in page Twilio reviewers are sent to)
# ---------------------------------------------------------------------------
PAGES["text-updates.html"] = ("Text with Team R2 | Sign Up | Team R2",
"Sign up to text with your Team R2 estimator, salesperson, or shop and delivery coordinator about your orders, pickups, deliveries, and job schedules.",
page_hero("Text messaging", "Text with the Team R2 team handling your order.",
  "Sign up to text with your Team R2 estimator, salesperson, or shop and delivery coordinator about your orders, pickups, deliveries, and job schedules.",
  "Text with Team R2")
+ f'''
<section>
  <div class="container contact-grid">
    <div class="panel">
      <form id="quote-form" action="https://api.web3forms.com/submit" method="POST" data-success="Thanks — you’re signed up to text with Team R2.">
        <input type="hidden" name="access_key" value="{S["web3forms_key"]}">
        <input type="hidden" name="from_name" value="TeamR2.com website">
        <input type="hidden" name="subject" value="SMS opt-in">
        <input type="hidden" name="request_type" value="SMS opt-in">
        <input type="hidden" name="redirect" value="{S["site_url"]}/thanks.html">
        <input type="hidden" name="sms_consent_text_version" value="text-updates.html 2026-11-15">
        <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="form-grid">
          <h3 class="form-section">Your info</h3>
          <div><label for="name">Name <span class="req">*</span></label><input id="name" name="name" type="text" autocomplete="name" required></div>
          <div><label for="company">Company</label><input id="company" name="company" type="text" autocomplete="organization"></div>
          <div><label for="phone">Mobile number <span class="req">*</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" required placeholder="817-555-0100"></div>
          <div><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email"></div>
          <div class="full"><label for="order_ref">Order, PO, or job name <span class="hint">(optional, helps us match your number to your order)</span></label><input id="order_ref" name="order_ref" type="text"></div>
          <div class="full">
            <label class="consent"><input type="checkbox" name="sms_consent" value="Yes - agreed to Team R2 texts" required>
              <span>By checking this box, you agree to receive SMS messages from Team R2, including 1:1 texts with Team R2 employees about your orders, pickups, deliveries and job schedules, and links to your shipments and production batches. Msg frequency varies. Msg &amp; data rates may apply. Reply HELP for help, STOP to opt out. Consent is not a condition of purchase. View our <a href="privacy-policy.html">Privacy Policy</a> and <a href="sms.html">Terms &amp; Conditions</a>.</span></label>
          </div>
          <div class="full">
            <div class="h-captcha" data-captcha="true"></div>
            <button class="btn btn-primary" type="submit">Sign me up</button>
            <div id="form-status" class="form-status" role="status" aria-live="polite"></div>
          </div>
        </div>
      </form>
    </div>
    <aside>
      <div class="panel">
        <div class="info-block"><h3>What you’ll get</h3><p>1:1 texts with the Team R2 employee handling your order about your order, pickup, delivery, schedule changes, and your questions. Texts may link to your shipments and production batches on customers.teamr2.com. No marketing or automated messages.</p></div>
        <div class="info-block"><h3>How often</h3><p>Message frequency varies with your order and your questions. Message and data rates may apply.</p></div>
        <div class="info-block"><h3>How to stop</h3><p>Reply <strong>STOP</strong> to any message. Reply <strong>HELP</strong>, call <a href="tel:{TEL}">{S["phone"]}</a>, or email <a href="mailto:{S["email"]}">{S["email"]}</a> for help.</p></div>
        <div class="info-block"><h3>Rather sign up in person?</h3><p>Tell us when you place your order at the shop or by phone. Our <a href="text-consent-form.html">consent form</a> has the same terms.</p></div>
      </div>
    </aside>
  </div>
</section>
''')

# ---------------------------------------------------------------------------
# TEXT MESSAGE CONSENT FORM (printable; for counter sign-ups and R2 team members)
# ---------------------------------------------------------------------------
PAGES["text-consent-form.html"] = ("Text Message Consent Form | Team R2",
"Printable consent form for Team R2 Text Messaging (customers) and work-related text messages (R2 team members).",
page_hero("Legal", "Text Message Consent Form",
  "For customers who sign up at the shop or by phone, and for R2 team members. Print it, fill it out, and keep it with the order or the personnel file.",
  "Text message consent form",
  buttons='<div class="btn-row no-print"><button class="btn btn-primary" type="button" onclick="window.print()">Print this form</button></div>')
+ f'''
<section><div class="container prose print-form">
<p><strong>Team R2</strong><br>{S["street"]}, {S["city"]}, {S["state"]} {S["zip"]} · {S["phone"]} · {S["email"]}</p>
<h2>1. Who is signing up</h2>
<p class="fill">Name: ______________________________________ &nbsp; Company (customers): ______________________________</p>
<p class="fill">Mobile number: ______________________________ &nbsp; Order / PO / job (optional): ______________________</p>
<h2>2. What you are agreeing to (check one)</h2>
<p class="fill">☐ &nbsp;<strong>Customer:</strong> I agree to receive SMS messages from Team R2 at the mobile number above, including 1:1 texts with Team R2 employees about my orders, pickups, deliveries and job schedules, and links to my shipments and production batches. Message frequency varies.</p>
<p class="fill">☐ &nbsp;<strong>Team R2 employee:</strong> I agree to receive work-related SMS messages from Team R2 at the mobile number above, such as schedule and shift changes, job-site and shop notices, and safety alerts. Message frequency varies with the work schedule.</p>
<p>Message and data rates may apply. Reply STOP to any message to cancel; you will receive one confirmation message and nothing further. Reply HELP, call {S["phone"]}, or email {S["email"]} for help. Consent is not a condition of purchase. We will not share your mobile number or opt-in information with third parties or affiliates for marketing or promotional purposes. Full terms: www.teamr2.com/sms.html &nbsp;·&nbsp; Privacy Policy: www.teamr2.com/privacy-policy.html</p>
<h2>3. Signature</h2>
<p class="fill">Signature: _________________________________________ &nbsp; Date: ________________</p>
<p class="fill">R2 staff member who received this consent (print name): ______________________________</p>
</div></section>
''')

# old location page → send people to the contact page's map
LOCATION_REDIRECT = '''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="0; url=contact.html#location"><link rel="canonical" href="%s/contact.html">
<title>Location | Team R2</title></head><body><p><a href="contact.html#location">Our location has moved to the Contact page.</a></p></body></html>
''' % S["site_url"]

# The first Teams SMS campaign submission used /Terms.html and /Privacy.html; send those to the real pages
REDIRECTS = {"Terms.html": ("sms.html", "SMS Terms &amp; Conditions"),
             "Privacy.html": ("privacy-policy.html", "Privacy Policy")}
REDIRECT_PAGE = '''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="0; url=%(to)s"><link rel="canonical" href="%(site)s/%(to)s">
<title>%(title)s | Team R2</title></head><body><p><a href="%(to)s">%(title)s has moved here.</a></p></body></html>
'''

def main():
    for fn, (to, title) in REDIRECTS.items():
        with open(os.path.join(OUT, fn), "w", encoding="utf-8", newline="\n") as f:
            f.write(REDIRECT_PAGE % {"to": to, "title": title, "site": S["site_url"]})
    for fn, (title, desc, body) in PAGES.items():
        with open(os.path.join(OUT, fn), "w", encoding="utf-8", newline="\n") as f:
            f.write(layout(fn, title, desc, body, schema=(fn == "index.html")))
    with open(os.path.join(OUT, "location.html"), "w", encoding="utf-8") as f:
        f.write(LOCATION_REDIRECT)
    urls = [p for p in PAGES if p not in ("thanks.html", "404.html")]
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for p in urls:
            loc = S["site_url"] + "/" + ("" if p == "index.html" else p)
            f.write(f"  <url><loc>{loc}</loc><lastmod>{date.today().isoformat()}</lastmod></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {S['site_url']}/sitemap.xml\n")
    print("Built", len(PAGES) + 1, "pages into", OUT)

if __name__ == "__main__":
    main()
