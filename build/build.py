#!/usr/bin/env python3
"""Static site generator for Pillars FinCrime Advisory.
Usage: python3 build/build.py   (writes HTML into the project root)
"""
import json, os, sys
from html import escape as esc

sys.path.insert(0, os.path.dirname(__file__))
from content import SITE, SERVICES, TESTIMONIALS, HOME_FAQ, PILLARS, QUIZ, CAPABILITIES
from content_more import MORE, NAV_ORDER

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FEATURED = SERVICES                      # the six shown in the home showcase
ALL = SERVICES + MORE
SVC = {s["slug"]: s for s in ALL}
ORDERED = [SVC[k] for k in NAV_ORDER]   # all sixteen, menu order
assert len(ORDERED) == len(ALL) == 16


def surl(p, slug=""):
    return f"{p}services/{slug}/" if slug else f"{p}services/"
GSAP = "https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5"


def e(t):
    return esc(t, quote=False)


# ---------------------------------------------------------------- shell
def head(p, title, desc, path, extra_ld=None, preload=None):
    ld = [{
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "name": SITE["name"], "url": SITE["url"], "telephone": "+1-281-825-1603", "email": SITE["email"],
        "logo": SITE["url"] + "/assets/img/logo.png", "image": SITE["url"] + "/assets/img/og.jpg",
        "description": "Operator-led financial crime compliance advisory: fractional CCO and BSA Officer, AML and BSA program development, and sponsor bank representation for fintechs and financial institutions.",
        "address": {"@type": "PostalAddress", "addressLocality": "Houston", "addressRegion": "TX", "addressCountry": "US"},
        "areaServed": {"@type": "Country", "name": "United States"},
        "founder": {"@type": "Person", "name": "Joshua Douglas", "jobTitle": "Founder & Principal", "hasCredential": "CAMS"},
        "foundingDate": "2025",
        "knowsAbout": ["Anti-Money Laundering", "Bank Secrecy Act", "KYC", "KYB", "Transaction Monitoring", "Sponsor Bank Compliance", "Fraud Risk"],
    }] + (extra_ld or [])
    canonical = SITE["url"] + path
    pre = f'<link rel="preload" as="image" href="{p}assets/img/{preload}.webp" fetchpriority="high">' if preload else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE['url']}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#112234">
<link rel="icon" type="image/png" href="{p}assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=Urbanist:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
{pre}
<link rel="stylesheet" href="{p}assets/css/site.css">
<script defer src="https://file-host.link/scripts/leads.js" data-environment="prod"></script>
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(ld if len(ld) > 1 else ld[0])}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav(p, current=""):
    items = "".join(
        f'<li><a href="{surl(p, s["slug"])}"{" aria-current=\"page\"" if current == s["slug"] else ""}><i class="ph {s["icon"]}" aria-hidden="true"></i><strong>{e(s["name"])}</strong></a></li>'
        for s in ORDERED)
    cur = lambda k: ' aria-current="page"' if current == k else ""
    svc_cur = ' aria-current="page"' if current in SVC or current == "services" else ""
    sheet_svcs = "".join(f'<li class="sheet__sub"><a href="{surl(p, s["slug"])}">{e(s["name"])}</a></li>' for s in ORDERED)
    return f"""<header class="nav" id="top">
  <div class="wrap nav__in">
    <a class="nav__logo" href="{p}" aria-label="Pillars FinCrime Advisory, home">
      <img class="logo-white" src="{p}assets/img/logo-white.png" alt="" width="660" height="215">
      <img class="logo-color" src="{p}assets/img/logo.png" alt="" width="660" height="215">
    </a>
    <ul class="nav__links">
      <li class="has-mega">
        <button class="nav__link" type="button" aria-expanded="false" aria-controls="mega" data-mega-btn{svc_cur}>Services <i class="ph ph-caret-down" aria-hidden="true"></i></button>
        <div class="mega" id="mega" data-mega>
          <div class="mega__main">
            <ul class="mega__list">{items}</ul>
            <a class="mega__all" href="{surl(p)}">View all services <i class="ph ph-arrow-right" aria-hidden="true"></i></a>
          </div>
          <div class="mega__aside">
            <img src="{p}assets/img/pillars.webp" alt="" loading="lazy">
            <p>Not sure where to start?</p>
            <small>Score your program against the five BSA/AML pillars in about two minutes.</small>
            <a class="link-arrow" href="{p}#readiness">Take the readiness check <i class="ph ph-arrow-right" aria-hidden="true"></i></a>
          </div>
        </div>
      </li>
      <li><a class="nav__link" href="{p}about/"{cur("about")}>About</a></li>
      <li><a class="nav__link" href="{p}#readiness">Readiness check</a></li>
      <li><a class="nav__link" href="{p}contact/"{cur("contact")}>Contact</a></li>
    </ul>
    <a class="nav__phone" href="{SITE['phone_href']}"><i class="ph ph-phone" aria-hidden="true"></i><span>{SITE['phone']}</span></a>
    <a class="btn btn--sm nav__cta" href="{p}contact/">{SITE['cta']}</a>
    <button class="nav__burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="sheet" data-burger><i class="ph ph-list" aria-hidden="true"></i></button>
  </div>
</header>
<div class="sheet" id="sheet" data-sheet aria-hidden="true" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="sheet__top">
    <img src="{p}assets/img/logo-white.png" alt="Pillars FinCrime Advisory" width="660" height="215">
    <button class="sheet__close" type="button" aria-label="Close menu" data-sheet-close><i class="ph ph-x" aria-hidden="true"></i></button>
  </div>
  <nav aria-label="Mobile">
    <ul>
      <li><a href="{p}">Home <i class="ph ph-arrow-right" aria-hidden="true"></i></a></li>
      <li><details class="sheet__group"><summary>Services <i class="ph ph-caret-down" aria-hidden="true"></i></summary><ul><li class="sheet__sub"><a href="{surl(p)}">All services</a></li>{sheet_svcs}</ul></details></li>
      <li><a href="{p}about/">About <i class="ph ph-arrow-right" aria-hidden="true"></i></a></li>
      <li><a href="{p}#readiness">Readiness check <i class="ph ph-arrow-right" aria-hidden="true"></i></a></li>
      <li><a href="{p}contact/">Contact <i class="ph ph-arrow-right" aria-hidden="true"></i></a></li>
    </ul>
  </nav>
  <div class="sheet__foot">
    <a class="btn btn--block" href="{p}contact/">{SITE['cta']}</a>
    <a class="btn btn--ghost-light btn--block" href="{SITE['phone_href']}"><i class="ph ph-phone" aria-hidden="true"></i> Call {SITE['phone']}</a>
  </div>
</div>
"""


def footer(p, show_nudge=True):
    svcs = "".join(f'<li><a href="{surl(p, s["slug"])}">{e(s["name"])}</a></li>' for s in FEATURED) + f'<li><a href="{surl(p)}">All 16 services</a></li>'
    nudge = f"""<aside class="nudge" data-nudge aria-label="Readiness check">
  <button class="nudge__x" type="button" aria-label="Dismiss"><i class="ph ph-x" aria-hidden="true"></i></button>
  <strong>Would your program pass a bank review this month?</strong>
  <p>Six questions, mapped to the five BSA/AML pillars. See your gaps in two minutes, no email needed.</p>
  <div class="btn-row"><a class="btn btn--sm" href="{p}#readiness">Take the readiness check</a></div>
</aside>""" if show_nudge else ""
    return f"""<footer class="foot">
  <div class="wrap">
    <div class="foot__grid">
      <div class="foot__brand">
        <img src="{p}assets/img/logo-white.png" alt="Pillars FinCrime Advisory" width="660" height="215" loading="lazy">
        <p>Operator-led financial crime compliance for fintechs, payments companies, sponsor banks and financial institutions.</p>
      </div>
      <div><h2>Services</h2><ul>{svcs}</ul></div>
      <div><h2>Company</h2><ul><li><a href="{p}about/">About</a></li><li><a href="{p}#readiness">Readiness check</a></li><li><a href="{p}contact/">Contact</a></li><li><a href="{p}#faq">FAQ</a></li></ul></div>
      <div><h2>Get in touch</h2><ul>
        <li><a href="{SITE['phone_href']}">{SITE['phone']}</a></li>
        <li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li>
        <li>Headquarters: {SITE['city']}</li>
        <li>Serving clients nationwide</li>
      </ul></div>
    </div>
    <div class="foot__bottom">
      <span>&copy; <span data-year>2026</span> Pillars FinCrime Advisory. All rights reserved.</span>
      <span>Founded 2025 by Joshua Douglas, CAMS</span>
    </div>
  </div>
</footer>
<div class="actionbar" aria-label="Quick actions">
  <a class="btn btn--ghost" href="{SITE['phone_href']}"><i class="ph ph-phone" aria-hidden="true"></i> Call</a>
  <a class="btn" href="{p}contact/">{SITE['cta']}</a>
</div>
{nudge}
<script src="{GSAP}/gsap.min.js" defer></script>
<script src="{GSAP}/ScrollTrigger.min.js" defer></script>
<script src="{p}assets/js/site.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- shared sections
NEEDS = ["Fractional CCO / BSA Officer", "Sponsor bank", "AML program build", "BSA / exam readiness", "KYC / KYB", "Transaction monitoring", "Remediation", "Not sure yet"]


def lead_form(form_id, title="Book a free consultation", sub="Tell us where things stand. Joshua will follow up personally to schedule your call.", preselect=None):
    return f"""<div class="form-card">
  <h3>{e(title)}</h3>
  <p>{e(sub)}</p>
  <form class="form" id="{form_id}-form" data-lead="{form_id}" data-request-type="contact" data-form-title="Book a free consultation" novalidate>
    <div class="form__row">
      <div class="field"><label for="{form_id}-name">Full name</label><input id="{form_id}-name" name="name" autocomplete="name" required><span class="err">Please enter your name.</span></div>
      <div class="field"><label for="{form_id}-email">Work email</label><input id="{form_id}-email" name="email" type="email" autocomplete="email" required><span class="err">Please enter a valid email address.</span></div>
    </div>
    <div class="form__row">
      <div class="field"><label for="{form_id}-company">Company</label><input id="{form_id}-company" name="company" autocomplete="organization" required><span class="err">Please enter your company.</span></div>
      <div class="field"><label for="{form_id}-phone">Phone <span class="opt-tag">(optional)</span></label><input id="{form_id}-phone" name="phone" type="tel" autocomplete="tel"></div>
    </div>
    <div class="form__row">
      <div class="field"><label for="{form_id}-stage">What is your current funding stage?</label>
        <select id="{form_id}-stage" name="funding_stage" aria-label="What is your current funding stage?" required>
          <option value="" disabled selected>Select one</option>
          <option>Bootstrapped / not yet funded</option>
          <option>Pre-seed</option>
          <option>Seed</option>
          <option>Series A</option>
          <option>Series B or later</option>
          <option>Established company or financial institution (not venture-backed)</option>
          <option>Other</option>
        </select><span class="err">Please choose your funding stage.</span></div>
      <div class="field"><label for="{form_id}-raised">Total funding raised to date <span class="opt-tag">(optional)</span></label>
        <select id="{form_id}-raised" name="total_funding_raised" aria-label="Total funding raised to date">
          <option value="" selected>Select one</option>
          <option>Under $500K</option>
          <option>$500K to $2M</option>
          <option>$2M to $10M</option>
          <option>$10M+</option>
          <option>Prefer not to say</option>
        </select></div>
    </div>
    <div class="field"><label for="{form_id}-msg">Anything we should know?<span class="opt-tag"> (optional)</span></label><textarea id="{form_id}-msg" name="message" placeholder="For example: launching a card program with a new sponsor bank in Q1"></textarea></div>
    <div class="form__status" role="alert"></div>
    <div class="form__foot">
      <button class="btn btn--block" type="submit">{SITE['cta']} <i class="ph ph-arrow-right" aria-hidden="true"></i></button>
      <p class="form__fine"><i class="ph ph-lock-simple" aria-hidden="true"></i>Confidential. We never share your information.</p>
    </div>
  </form>
  <div class="form__success" role="status">
    <i class="ph ph-check-circle" aria-hidden="true"></i>
    <h3>Thank you. Your request is in.</h3>
    <p>Joshua will reach out personally to schedule your free consultation. If it's urgent, call <a href="{SITE['phone_href']}">{SITE['phone']}</a>.</p>
  </div>
</div>"""


def contact_section(p, form_id, h2="Ready to strengthen your financial crime program?", lede=None, preselect=None, sid="contact"):
    lede = lede or "Whether you're launching a new product, preparing for a regulatory review or scaling your program, start with a free consultation with Joshua Douglas."
    return f"""<section class="contact section" id="{sid}" aria-labelledby="{sid}-h">
  <div class="contact__bg"><img src="{p}assets/img/hero.webp" alt="" loading="lazy"></div>
  <div class="wrap contact__grid">
    <div class="on-navy" data-reveal>
      <h2 class="h-1" id="{sid}-h">{e(h2)}</h2>
      <p class="lede" style="margin-top:20px">{e(lede)}</p>
      <ol class="next-steps">
        <li><span><b>Tell us where things stand.</b> Two minutes, no obligation.</span></li>
        <li><span><b>Free consultation with Joshua.</b> Your program, your gaps and your priorities.</span></li>
        <li><span><b>A clear plan.</b> Scope, engagement model and start date. Most engagements begin within days.</span></li>
      </ol>
      <div class="direct">
        <a href="{SITE['phone_href']}"><i class="ph ph-phone" aria-hidden="true"></i><span><small>Call Joshua directly</small><strong>{SITE['phone']}</strong></span></a>
        <a href="mailto:{SITE['email']}"><i class="ph ph-envelope-simple" aria-hidden="true"></i><span><small>Email</small><strong>{SITE['email']}</strong></span></a>
        <div><i class="ph ph-map-pin" aria-hidden="true"></i><span><small>Headquarters</small><strong>Houston, Texas. Serving clients nationwide.</strong></span></div>
      </div>
    </div>
    <div data-reveal style="--i:2">{lead_form(form_id, preselect=preselect)}</div>
  </div>
</section>"""


def testimonials(bg="section--white"):
    def card(q, name, role, ini, hidden=False):
        return f"""<figure class="qcard"{' aria-hidden="true"' if hidden else ''}>
      <i class="ph ph-quotes" aria-hidden="true"></i>
      <blockquote>&ldquo;{e(q)}&rdquo;</blockquote>
      <figcaption><span class="avatar" aria-hidden="true">{e(ini)}</span><span><strong>{e(name)}</strong><span>{e(role)}</span></span></figcaption>
    </figure>"""
    real = "".join(card(*t) for t in TESTIMONIALS)
    echo = "".join(card(*t, hidden=True) for t in TESTIMONIALS)
    # Seamless loop: two identical halves, each wider than any screen; the track slides by exactly one half.
    return f"""<section class="section {bg}" aria-labelledby="t-h">
  <div class="wrap">
    <div class="head" data-reveal><h2 class="h-1" id="t-h">Built for the challenges fintechs actually face</h2>
    <p class="lede">From first-time builds to remediation and bank partner readiness, here's what clients say about working with Pillars.</p></div>
  </div>
  <div class="quotes" data-reveal role="region" aria-label="Client testimonials" tabindex="0">
    <div class="quotes__track">
      <div class="quotes__set">{real}{echo}</div>
      <div class="quotes__set" aria-hidden="true">{echo}{echo}</div>
    </div>
  </div>
</section>"""


def faq_section(p, items, h2="Frequently asked questions", bg="section--stone", sid="faq"):
    rows = "".join(f'<details><summary>{e(q)}<span class="pm" aria-hidden="true"><i class="ph ph-plus"></i></span></summary><div class="ans"><p>{e(a)}</p></div></details>' for q, a in items)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    html = f"""<section class="section {bg}" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap faq">
    <div class="faq__intro" data-reveal>
      <h2 class="h-1" id="{sid}-h">{e(h2)}</h2>
      <p class="lede" style="margin-top:18px">Still have a question? Ask Joshua directly. The first call is free.</p>
      <div class="btn-row"><a class="btn" href="{p}contact/">{SITE['cta']}</a><a class="btn btn--ghost" href="{SITE['phone_href']}"><i class="ph ph-phone" aria-hidden="true"></i> {SITE['phone']}</a></div>
    </div>
    <div class="faq__list" data-reveal style="--i:2">{rows}</div>
  </div>
</section>"""
    return html, ld


def pillars_section(p):
    cols = "".join(f"""<div class="col">
        <div class="col__cap"></div>
        <div class="col__shaft">
          <span class="col__num" aria-hidden="true">{n}</span>
          <h3><span class="sr-only">Pillar {n}: </span>{e(t)}</h3>
          <p>{e(d)}</p>
          <p class="col__how"><b>How we build it</b>{e(h)}</p>
        </div>
        <div class="col__base"></div>
      </div>""" for n, t, d, h in PILLARS)
    return f"""<section class="pillars section" id="pillars" aria-labelledby="pillars-h">
  <div class="pillars__bg"><img src="{p}assets/img/pillars.webp" alt="" loading="lazy"></div>
  <div class="wrap">
    <div class="head head--center on-navy" data-reveal>
      <h2 class="h-1" id="pillars-h">Regulators examine five pillars. <span class="accent">We build and run all five.</span></h2>
      <p class="lede">Every BSA/AML program is measured against the same five requirements. Our name comes from them, and every engagement is designed to leave all five standing.</p>
    </div>
    <div class="temple">
      <div class="temple__pediment" aria-hidden="true"></div>
      <div class="temple__beam"><p>Your BSA / AML program</p><span>Examined under the Bank Secrecy Act and the FFIEC BSA/AML Examination Manual</span></div>
      <div class="temple__cols">{cols}</div>
      <div class="temple__plinth" aria-hidden="true"></div><div class="temple__plinth" aria-hidden="true"></div>
    </div>
    <div class="pillars__cta" data-reveal>
      <p>Most findings trace back to one weak pillar. Find yours before an examiner or your sponsor bank does.</p>
      <div class="btn-row"><a class="btn" href="{p}#readiness">Check my five pillars <i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
    </div>
  </div>
</section>"""


def related(p, slugs):
    cards = "".join(f'<a class="rel" href="{surl(p, s)}"><img src="{p}assets/img/{SVC[s]["img"]}.webp" alt="" loading="lazy"><strong>{e(SVC[s]["name"])}</strong><span>{e(SVC[s]["short"])} <i class="ph ph-arrow-right" aria-hidden="true"></i></span></a>' for s in slugs)
    return f"""<section class="section--tight section section--white" aria-labelledby="rel-h">
  <div class="wrap"><h2 class="h-2" id="rel-h" data-reveal>Related services</h2><div class="related" data-reveal>{cards}</div></div>
</section>"""


# ---------------------------------------------------------------- pages
def page_home():
    p = ""
    tabs, panels = [], []
    for i, s in enumerate(FEATURED):
        sel = "true" if i == 0 else "false"
        tabs.append(f'<button class="svc__tab" role="tab" id="tab-{s["slug"]}" aria-controls="panel-{s["slug"]}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}"><span><strong>{e(s["name"])}</strong><small>{e(s["short"])}</small></span><i class="ph ph-arrow-right" aria-hidden="true"></i></button>')
        ticks = "".join(f'<li><i class="ph ph-check-circle" aria-hidden="true"></i><span>{e(t)}</span></li>' for t in s["home_ticks"])
        panels.append(f"""<div class="svc__panel" role="tabpanel" id="panel-{s['slug']}" aria-labelledby="tab-{s['slug']}"{'' if i == 0 else ' hidden'}>
          <div class="svc__img"><img src="assets/img/{s['img']}.webp" alt="{esc(s['img_alt'])}" loading="lazy" width="1400" height="1050"></div>
          <div class="svc__body">
            <h3>{e(s['name'])}</h3>
            <p>{e(s['home_text'])}</p>
            <ul class="ticks ticks--3">{ticks}</ul>
            <div><a class="link-arrow" href="services/{s['slug']}/">Explore {e(s['name'])} <i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
          </div>
        </div>""")
    caps = "".join(f'<span><i class="ph {ic}" aria-hidden="true"></i>{e(t)}</span>' for ic, t in CAPABILITIES)
    quiz_steps = "".join(f"""<div class="quiz__step" data-q="{esc(pl)}" hidden>
        <span class="quiz__pillar"><i class="ph ph-columns" aria-hidden="true"></i>{e(pl)}</span>
        <p class="quiz__q" id="q{i}">{e(q)}</p>
        <p class="quiz__help">{e(h)}</p>
        <div class="quiz__opts" role="group" aria-labelledby="q{i}">
          <button class="opt" type="button" data-v="2" aria-pressed="false"><span class="dot"></span>Yes, fully</button>
          <button class="opt" type="button" data-v="1" aria-pressed="false"><span class="dot"></span>Partly, or it's out of date</button>
          <button class="opt" type="button" data-v="0" aria-pressed="false"><span class="dot"></span>No, or not sure</button>
        </div>
      </div>""" for i, (pl, q, h) in enumerate(QUIZ))
    faq_html, faq_ld = faq_section(p, HOME_FAQ, bg="section--white")

    body = f"""{nav(p)}
<main id="main">
<section class="hero" aria-labelledby="hero-h">
  <div class="hero__media">
    <img src="assets/img/hero-frame.webp" srcset="assets/img/hero-frame-sm.webp 960w, assets/img/hero-frame.webp 1920w" sizes="100vw" alt="Limestone colonnade of a historic bank building at sunrise" width="1920" height="1080" fetchpriority="high">
    <video class="hero__video" autoplay muted loop playsinline preload="auto" poster="assets/img/hero-frame.webp" aria-hidden="true" tabindex="-1" data-hero-video><source src="assets/video/hero.mp4" type="video/mp4"></video>
  </div>
  <div class="wrap hero__in">
    <div class="hero__copy" data-hero>
      <h1 id="hero-h">Fractional CCO &amp; BSA leadership that <em>holds up under scrutiny.</em></h1>
      <p class="hero__sub">Operator-led AML, BSA and sponsor bank compliance for fintechs, payments companies and financial institutions.</p>
      <div class="btn-row">
        <a class="btn" href="contact/">{SITE['cta']} <i class="ph ph-arrow-right" aria-hidden="true"></i></a>
        <a class="btn btn--ghost-light" href="#readiness">Take the 2-minute readiness check</a>
      </div>
      <div class="badge"><img src="assets/img/mark-white.png" alt="" width="180" height="204"><span><strong>CAMS Certified</strong><span>12+ years in financial crime compliance</span></span></div>
    </div>
  </div>
</section>

<section class="proof" aria-label="Credentials">
  <div class="wrap proof__grid">
    <div class="proof__item"><i class="ph ph-seal-check" aria-hidden="true"></i><div><strong>CAMS Certified</strong><span>Certified Anti-Money Laundering Specialist leading every engagement</span></div></div>
    <div class="proof__item"><i class="ph ph-clock-counter-clockwise" aria-hidden="true"></i><div><strong>12+ years in financial crime</strong><span>And nearly 20 years across financial services</span></div></div>
    <div class="proof__item"><i class="ph ph-bank" aria-hidden="true"></i><div><strong>Sponsor bank ready</strong><span>Programs built to pass bank partner due diligence</span></div></div>
    <div class="proof__item"><i class="ph ph-map-pin" aria-hidden="true"></i><div><strong>Houston headquarters</strong><span>Remote and on-site engagements nationwide</span></div></div>
  </div>
</section>
<div class="marquee" aria-label="Capabilities">
  <div class="marquee__track"><div class="marquee__group">{caps}</div><div class="marquee__group" aria-hidden="true">{caps}</div></div>
</div>

<section class="section" id="services" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="head" data-reveal>
      <h2 class="h-1" id="svc-h">Your entire financial crime program, owned by one accountable expert.</h2>
      <p class="lede">From a named CCO in the seat to a single program build. Choose the help you need, at the level of commitment that fits.</p>
    </div>
    <div class="svc" data-tabs>
      <div class="svc__tabs" role="tablist" aria-label="Services" aria-orientation="vertical">{''.join(tabs)}</div>
      <div class="svc__panels">{''.join(panels)}</div>
    </div>
    <div class="svc__more" data-reveal><p>Plus fraud risk, board advisory, audit readiness, risk assessment, transaction monitoring, KYC/KYB, governance, QA, payments compliance and compliance tool selection.</p><a class="btn btn--ghost" href="services/">View all 16 services <i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
  </div>
</section>

{pillars_section(p)}

<section class="section section--stone" id="engagements" aria-labelledby="eng-h">
  <div class="wrap">
    <div class="head head--center" data-reveal>
      <h2 class="h-1" id="eng-h">Flexible engagement models for where you are today</h2>
      <p class="lede">Monthly, project-based or interim. Every engagement is led directly by Joshua Douglas, and scope moves up or down as your business changes.</p>
    </div>
    <div class="models">
      <article class="model" data-reveal>
        <span class="model__icon"><i class="ph ph-clipboard-text" aria-hidden="true"></i></span>
        <h3>Project advisory</h3>
        <p>A defined scope with a clear finish line.</p>
        <ul class="ticks"><li><i class="ph ph-check" aria-hidden="true"></i><span>Program builds, risk assessments and policy rewrites</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Exam and sponsor bank review preparation</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Transaction monitoring and KYC/KYB redesign</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Remediation plans for regulator or bank findings</span></li></ul>
        <p class="model__fit"><b>Ideal for:</b> a product launch, an upcoming exam, or a flagged program.</p>
        <a class="btn btn--ghost btn--block" href="contact/">{SITE['cta']}</a>
      </article>
      <article class="model model--feature" data-reveal style="--i:1">
        <span class="model__flag">Core engagement</span>
        <span class="model__icon"><i class="ph ph-identification-badge" aria-hidden="true"></i></span>
        <h3>Fractional CCO / BSA Officer</h3>
        <p>A named compliance executive in the seat, on a monthly basis.</p>
        <ul class="ticks"><li><i class="ph ph-check" aria-hidden="true"></i><span>Designated CCO or BSA Officer for your program</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Owns filings, escalations and reporting</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Represents you to your sponsor bank and examiners</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Hours scale up or down as you grow</span></li></ul>
        <p class="model__fit"><b>Ideal for:</b> fintechs and payments companies that need senior leadership before a full-time hire makes sense.</p>
        <a class="btn btn--light btn--block" href="contact/">{SITE['cta']}</a>
      </article>
      <article class="model" data-reveal style="--i:2">
        <span class="model__icon"><i class="ph ph-arrows-left-right" aria-hidden="true"></i></span>
        <h3>Interim coverage</h3>
        <p>Qualified leadership through a transition.</p>
        <ul class="ticks"><li><i class="ph ph-check" aria-hidden="true"></i><span>Typically starts within days of a discovery call</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Keeps filings and bank obligations on track</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Stabilizes and documents the program</span></li><li><i class="ph ph-check" aria-hidden="true"></i><span>Clean handover when your permanent leader starts</span></li></ul>
        <p class="model__fit"><b>Ideal for:</b> losing a compliance leader or covering a gap quickly.</p>
        <a class="btn btn--ghost btn--block" href="contact/">{SITE['cta']}</a>
      </article>
    </div>
  </div>
</section>

<section class="section section--white" id="founder" aria-labelledby="founder-h" data-nudge-trigger>
  <div class="wrap founder">
    <div class="founder__media" data-reveal>
      <div class="frame"><img src="assets/img/aml.webp" alt="Policy binder, pen and glasses on a compliance officer's desk" loading="lazy" width="1400" height="1050"></div>
      <!-- TODO(client): add a professional headshot of Joshua Douglas as assets/img/joshua.webp and swap it into the avatar below. -->
      <div class="founder__card"><span class="avatar" aria-hidden="true">JD</span><span><strong>Joshua Douglas</strong><span>Founder &amp; Principal, CAMS</span></span></div>
    </div>
    <div data-reveal style="--i:2">
      <h2 class="h-2" id="founder-h">Operator-led. Never a slide deck and a goodbye.</h2>
      <p class="quote-xl" style="margin-top:24px">Joshua Douglas has filed SARs under pressure, sat across the table from examiners and rebuilt programs that weren't working. He's the person who owns your program.</p>
      <p class="lede" style="margin-top:22px">Pillars was founded to help financial institutions grow safely, with financial crime programs that work in practice: balancing innovation, efficiency and regulatory compliance.</p>
      <div class="creds">
        <div><strong>CAMS</strong><span>Certified Anti-Money Laundering Specialist</span></div>
        <div><strong>12+ years</strong><span>In financial crime compliance</span></div>
        <div><strong>Nearly 20 years</strong><span>Across financial services</span></div>
        <div><strong>Houston, TX</strong><span>Serving clients nationwide</span></div>
      </div>
      <div class="btn-row" style="margin-top:32px"><a class="btn" href="contact/">{SITE['cta']}</a><a class="link-arrow" href="about/" style="align-self:center">More about Pillars <i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
    </div>
  </div>
</section>

<section class="section section--stone" id="readiness" aria-labelledby="rd-h">
  <div class="wrap check">
    <div class="check__intro" data-reveal>
      <h2 class="h-1" id="rd-h">Will your program hold up at the next exam?</h2>
      <p class="lede" style="margin-top:20px">Six questions mapped to the five BSA/AML pillars and your sponsor bank obligations. See where you stand in about two minutes.</p>
      <ul class="ticks">
        <li><i class="ph ph-check-circle" aria-hidden="true"></i><span>Instant result, no email required</span></li>
        <li><i class="ph ph-check-circle" aria-hidden="true"></i><span>Shows which pillars need attention first</span></li>
        <li><i class="ph ph-check-circle" aria-hidden="true"></i><span>Optional free consultation to walk through it</span></li>
      </ul>
    </div>
    <div class="quiz" data-quiz data-reveal style="--i:2" aria-live="polite">
      <div class="quiz__bar"><span data-quiz-count>Question 1 of 6</span><div class="quiz__track" aria-hidden="true"><div class="quiz__fill"></div></div></div>
      {quiz_steps}
      <div class="quiz__step" hidden>
        <div class="result__score" tabindex="-1"><b data-score>0</b><span>of 6 areas fully in place</span></div>
        <div class="result__meter" aria-hidden="true"></div>
        <div data-tier="strong" hidden><p class="quiz__q">A solid foundation.</p><p class="quiz__help" style="margin-top:8px">Your program has the structure examiners look for. An independent review can confirm it before your next exam or bank review.</p></div>
        <div data-tier="gaps" hidden><p class="quiz__q">Gaps worth closing before someone else finds them.</p><p class="quiz__help" style="margin-top:8px">These are the areas most often cited in exam findings and sponsor bank reviews. A focused plan can close them quickly.</p></div>
        <div data-tier="exposed" hidden><p class="quiz__q">Significant exposure.</p><p class="quiz__help" style="margin-top:8px">Several pillars need attention. Talk to someone who has rebuilt programs under pressure before an exam or bank review forces the issue.</p></div>
        <div class="result__gaps" aria-label="Your areas"></div>
        <div class="form-card" style="padding:0;box-shadow:none">
          <form class="form" id="readiness-form" data-lead="readiness" data-request-type="contact" data-form-title="Readiness check" novalidate style="margin-top:6px">
            <input type="hidden" name="readiness_result" aria-label="Readiness check result" value="">
            <div class="form__row">
              <div class="field"><label for="rd-name">Full name</label><input id="rd-name" name="name" autocomplete="name" required><span class="err">Please enter your name.</span></div>
              <div class="field"><label for="rd-email">Work email</label><input id="rd-email" name="email" type="email" autocomplete="email" required><span class="err">Please enter a valid email address.</span></div>
            </div>
            <div class="field"><label for="rd-company">Company</label><input id="rd-company" name="company" autocomplete="organization" required><span class="err">Please enter your company.</span></div>
                    <div class="form__status" role="alert"></div>
            <button class="btn btn--block" type="submit">Review my results with Joshua <i class="ph ph-arrow-right" aria-hidden="true"></i></button>
          </form>
          <div class="form__success" role="status"><i class="ph ph-check-circle" aria-hidden="true"></i><h3>Thank you. Your results are on their way to Joshua.</h3><p>He'll reach out personally to schedule your free consultation.</p></div>
        </div>
      </div>
      <div class="quiz__nav"><button class="quiz__back" type="button" data-quiz-back><i class="ph ph-arrow-left" aria-hidden="true"></i> Back</button><button class="quiz__back quiz__restart" type="button" data-quiz-restart hidden>Start over</button></div>
    </div>
  </div>
</section>

{testimonials()}
{faq_html}
{contact_section(p, "home")}
</main>
"""
    return head(p, "Pillars FinCrime Advisory | Fractional CCO, BSA & AML Compliance Consulting",
                "Fractional CCO and BSA Officer leadership, AML program development and sponsor bank representation for fintechs and financial institutions. Led by Joshua Douglas, CAMS, 12+ years in financial crime.",
                "/", [faq_ld], preload="hero-frame") + body + footer(p)


def page_service(s):
    p = "../../"
    bento = []
    for i, (ic, t, d) in enumerate(s["covers"]):
        if i == 0:
            bento.append(f'<article class="tile tile--photo" data-reveal><img src="{p}assets/img/{s["img"]}.webp" alt="" loading="lazy"><i class="ph {ic} ic" aria-hidden="true"></i><h3>{e(t)}</h3><p>{e(d)}</p></article>')
        else:
            cls = " tile--navy" if i == 3 else (" tile--teal" if i == 5 else "")
            bento.append(f'<article class="tile{cls}" data-reveal style="--i:{i}"><i class="ph {ic} ic" aria-hidden="true"></i><h3>{e(t)}</h3><p>{e(d)}</p></article>')
    incl = "".join(f'<div class="inc" data-reveal style="--i:{i}"><i class="ph {ic}" aria-hidden="true"></i><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>' for i, (ic, t, d) in enumerate(s["incl"]))
    facts = "".join(f'<div><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in s["facts"])
    paras = "".join(f"<p>{e(x)}</p>" for x in s["expert_paras"])
    why = "".join(f'<div class="why__item" data-reveal style="--i:{i}"><i class="ph {ic}" aria-hidden="true"></i><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (ic, t, d) in enumerate(s["why"]))
    faq_html, faq_ld = faq_section(p, s["faq"])
    preselect = {"fractional-cco-bsa-officer": "Fractional CCO / BSA Officer", "sponsor-bank-representation": "Sponsor bank", "aml-program-development": "AML program build", "bank-secrecy-act-bsa-advisory": "BSA / exam readiness", "fractional-services": "Fractional CCO / BSA Officer",
                 "transaction-monitoring-optimization": "Transaction monitoring", "kyc-kyb-program-design": "KYC / KYB", "audit-readiness": "BSA / exam readiness", "quality-assurance": "BSA / exam readiness"}.get(s["slug"])
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE["url"] + "/"},
        {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE["url"] + "/services"},
        {"@type": "ListItem", "position": 3, "name": s["name"], "item": f'{SITE["url"]}/services/{s["slug"]}'}]}
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["desc"], "provider": {"@type": "ProfessionalService", "name": SITE["name"], "url": SITE["url"]}, "areaServed": "United States"}
    body = f"""{nav(p, s['slug'])}
<main id="main">
<section class="phero" aria-labelledby="ph-h">
  <div class="phero__media"><img src="{p}assets/img/{s['img']}.webp" alt="" width="1400" height="1050" fetchpriority="high"></div>
  <div class="wrap phero__in">
    <div class="phero__copy" data-hero>
      <ol class="crumbs" aria-label="Breadcrumb"><li><a href="{p}">Home</a></li><li aria-hidden="true"><i class="ph ph-caret-right"></i></li><li><a href="{surl(p)}">Services</a></li><li aria-hidden="true"><i class="ph ph-caret-right"></i></li><li aria-current="page">{e(s['name'])}</li></ol>
      <h1 id="ph-h">{e(s['h1'])}</h1>
      <p class="lede">{e(s['lede'])}</p>
      <div class="btn-row"><a class="btn" href="#contact">{SITE['cta']} <i class="ph ph-arrow-right" aria-hidden="true"></i></a><a class="btn btn--ghost-light" href="{SITE['phone_href']}"><i class="ph ph-phone" aria-hidden="true"></i> Call {SITE['phone']}</a></div>
    </div>
  </div>
</section>
<section class="proof" aria-label="Credentials">
  <div class="wrap proof__grid">
    <div class="proof__item"><i class="ph ph-seal-check" aria-hidden="true"></i><div><strong>CAMS Certified</strong><span>Certified Anti-Money Laundering Specialist</span></div></div>
    <div class="proof__item"><i class="ph ph-clock-counter-clockwise" aria-hidden="true"></i><div><strong>12+ years</strong><span>In financial crime compliance</span></div></div>
    <div class="proof__item"><i class="ph ph-users" aria-hidden="true"></i><div><strong>Founder-led</strong><span>Joshua Douglas leads every engagement</span></div></div>
    <div class="proof__item"><i class="ph ph-lightning" aria-hidden="true"></i><div><strong>Starts within days</strong><span>After a free discovery call</span></div></div>
  </div>
</section>

<section class="section" aria-labelledby="cov-h">
  <div class="wrap">
    <div class="head" data-reveal><h2 class="h-1" id="cov-h">{e(s['covers_h2'])}</h2><p class="lede">{e(s['covers_lede'])}</p></div>
    <div class="bento">{''.join(bento)}</div>
  </div>
</section>

<section class="section section--white" aria-labelledby="sp-h">
  <div class="wrap split">
    <div data-reveal>
      <h2 class="h-1" id="sp-h">{e(s['split_h2'])}</h2>
      <p class="lede" style="margin-top:22px">{e(s['split_text'])}</p>
      <div class="btn-row"><a class="btn" href="#contact">{SITE['cta']}</a></div>
    </div>
    <div class="split__media" data-reveal style="--i:2"><img src="{p}assets/img/{s['split_img']}.webp" alt="{esc(s['split_alt'])}" loading="lazy" width="1400" height="1050"></div>
  </div>
</section>

<section class="section" aria-labelledby="inc-h">
  <div class="wrap">
    <div class="head" data-reveal><h2 class="h-1" id="inc-h">{e(s['incl_h2'])}</h2><p class="lede">{e(s['incl_lede'])}</p></div>
    <div class="included">{incl}</div>
  </div>
</section>

<section class="section section--navy" aria-labelledby="ex-h">
  <div class="wrap expert">
    <div class="expert__body" data-reveal>
      <h2 class="h-1" id="ex-h" style="color:#fff">{e(s['expert_h2'])}</h2>
      {paras}
      <div class="btn-row"><a class="btn btn--light" href="#contact">{SITE['cta']}</a></div>
    </div>
    <div class="facts" data-reveal style="--i:2">{facts}</div>
  </div>
</section>

<section class="section section--white" aria-labelledby="pr-h">
  <div class="wrap">
    <div class="head" data-reveal><h2 class="h-1" id="pr-h">How working with Pillars starts</h2><p class="lede">A short, direct path from first call to a program you can stand behind.</p></div>
    <div class="process">
      <div class="step" data-reveal><span class="step__n"><i class="ph ph-phone-call" aria-hidden="true"></i></span><h3>Free discovery call</h3><p>Your program, regulatory environment, bank partner and immediate priorities.</p></div>
      <div class="step" data-reveal style="--i:1"><span class="step__n"><i class="ph ph-magnifying-glass" aria-hidden="true"></i></span><h3>Gap assessment</h3><p>What's in place, what's missing, and what an examiner or bank would flag first.</p></div>
      <div class="step" data-reveal style="--i:2"><span class="step__n"><i class="ph ph-hammer" aria-hidden="true"></i></span><h3>Build or take ownership</h3><p>We fix what needs fixing, or step into the seat and run the program with your team.</p></div>
      <div class="step" data-reveal style="--i:3"><span class="step__n"><i class="ph ph-arrows-clockwise" aria-hidden="true"></i></span><h3>Stay exam-ready</h3><p>Ongoing testing, updates and representation as your business and the rules change.</p></div>
    </div>
  </div>
</section>

{testimonials("section--stone")}

<section class="section section--white" aria-labelledby="why-h">
  <div class="wrap"><h2 class="h-1" id="why-h" data-reveal style="max-width:820px">{e(s['why_h2'])}</h2><div class="why">{why}</div></div>
</section>

{faq_html}
{related(p, s['related'])}
{contact_section(p, s['slug'], preselect=preselect)}
</main>
"""
    return head(p, s["title"], s["desc"], "/services/" + s["slug"], [faq_ld, crumbs_ld, svc_ld], preload=None) + body + footer(p)


def page_services_index():
    p = "../"
    cards = "".join(
        f'<a class="rel" href="{surl(p, s["slug"])}" data-reveal style="--i:{i % 4}"><img src="{p}assets/img/{s["img"]}.webp" alt="" loading="lazy"><i class="ph {s["icon"]} rel__ic" aria-hidden="true"></i><strong>{e(s["name"])}</strong><span>{e(s["short"])} <i class="ph ph-arrow-right" aria-hidden="true"></i></span></a>'
        for i, s in enumerate(ORDERED))
    ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": s["name"], "url": f'{SITE["url"]}/services/{s["slug"]}'} for i, s in enumerate(ORDERED)]}
    body = f"""{nav(p, 'services')}
<main id="main">
<section class="phero" aria-labelledby="ph-h">
  <div class="phero__media"><img src="{p}assets/img/pillars.webp" alt="" width="1400" height="1203" fetchpriority="high"></div>
  <div class="wrap phero__in">
    <div class="phero__copy" data-hero>
      <ol class="crumbs" aria-label="Breadcrumb"><li><a href="{p}">Home</a></li><li aria-hidden="true"><i class="ph ph-caret-right"></i></li><li aria-current="page">Services</li></ol>
      <h1 id="ph-h">Financial crime compliance services</h1>
      <p class="lede">Sixteen ways to engage Pillars, from a named CCO in the seat to a single risk assessment. Every engagement is led directly by Joshua Douglas, CAMS.</p>
      <div class="btn-row"><a class="btn" href="#contact">{SITE['cta']} <i class="ph ph-arrow-right" aria-hidden="true"></i></a><a class="btn btn--ghost-light" href="{SITE['phone_href']}"><i class="ph ph-phone" aria-hidden="true"></i> Call {SITE['phone']}</a></div>
    </div>
  </div>
</section>
<section class="section" aria-labelledby="all-h">
  <div class="wrap">
    <div class="head" data-reveal><h2 class="h-1" id="all-h">Every service, one accountable expert</h2><p class="lede">Choose a service to see what it covers, what's included and how engagements start.</p></div>
    <div class="svc-grid">{cards}</div>
  </div>
</section>
{pillars_section(p)}
{contact_section(p, "services")}
</main>
"""
    return head(p, "Financial Crime Compliance Services | Pillars FinCrime Advisory",
                "All Pillars FinCrime Advisory services: fractional CCO and BSA Officer, AML and BSA programs, sponsor bank representation, fraud risk, KYC/KYB, transaction monitoring, audit readiness and more.",
                "/services", [ld]) + body + footer(p)


def page_about():
    p = "../"
    body = f"""{nav(p, 'about')}
<main id="main">
<section class="phero" aria-labelledby="ph-h">
  <div class="phero__media"><img src="{p}assets/img/skyline.webp" alt="" width="2000" height="1125" fetchpriority="high"></div>
  <div class="wrap phero__in">
    <div class="phero__copy" data-hero>
      <ol class="crumbs" aria-label="Breadcrumb"><li><a href="{p}">Home</a></li><li aria-hidden="true"><i class="ph ph-caret-right"></i></li><li aria-current="page">About</li></ol>
      <h1 id="ph-h">Financial crime consulting built for fintech and financial services</h1>
      <p class="lede">Pillars helps fintechs, payments companies and financial institutions build modern, scalable compliance programs. Founded by Joshua Douglas, with over 12 years in financial crime and nearly 20 across financial services.</p>
      <div class="btn-row"><a class="btn" href="#contact">{SITE['cta']} <i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
    </div>
  </div>
</section>

<section class="section section--white" aria-labelledby="st-h">
  <div class="wrap split">
    <div data-reveal>
      <h2 class="h-1" id="st-h">Bridging the gap between innovation and compliance</h2>
      <p class="lede" style="margin-top:22px">Pillars FinCrime Advisory was founded in 2025 by Joshua Douglas with one mission: help financial institutions grow safely by building financial crime programs that actually work.</p>
      <p class="muted" style="margin-top:18px">Today we provide end-to-end financial crime solutions, from policy development and risk assessments to fraud strategy, KYC/KYB design and transaction monitoring optimization. Our hands-on, operator-led approach helps clients navigate growth, regulatory scrutiny and evolving financial crime risk with confidence.</p>
    </div>
    <div class="split__media" data-reveal style="--i:2"><img src="{p}assets/img/fractional.webp" alt="Team collaborating in an office at dusk" loading="lazy" width="1400" height="1050"></div>
  </div>
</section>

<section class="section section--navy" aria-labelledby="mv-h">
  <div class="wrap">
    <div class="head" data-reveal><h2 class="h-1" id="mv-h" style="color:#fff">Built on operator-led expertise</h2><p class="lede">Hands-on financial crime experience combined with strategic insight, applied to every engagement.</p></div>
    <div class="mv" data-reveal>
      <div><h3>Mission</h3><p>To help financial institutions grow safely by building financial crime programs that actually work, balancing innovation, efficiency and regulatory compliance.</p></div>
      <div><h3>Vision</h3><p>To be the trusted partner for fintechs, payments companies and financial institutions navigating growth, regulatory scrutiny and evolving financial crime risk.</p></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="val-h">
  <div class="wrap">
    <div class="head" data-reveal><h2 class="h-1" id="val-h">Our core principles</h2><p class="lede">The commitments that guide every engagement and partnership.</p></div>
    <div class="values">
      <div class="value" data-reveal><i class="ph ph-briefcase" aria-hidden="true"></i><h3>Operator-led expertise</h3><p>Hands-on experience from Joshua Douglas: over 12 years in financial crime and nearly 20 across financial services.</p></div>
      <div class="value" data-reveal style="--i:1"><i class="ph ph-chart-line-up" aria-hidden="true"></i><h3>Practical solutions</h3><p>A data-driven, pragmatic approach designed to scale with your business, reducing operational friction while improving detection quality.</p></div>
      <div class="value" data-reveal style="--i:2"><i class="ph ph-shield-check" aria-hidden="true"></i><h3>Regulatory confidence</h3><p>Moving forward with confidence, whether you're launching a product, remediating a program or preparing for regulatory review.</p></div>
      <div class="value" data-reveal style="--i:3"><i class="ph ph-handshake" aria-hidden="true"></i><h3>Trusted partnership</h3><p>Programs aligned with regulatory and bank partner expectations, from policy development to audit readiness.</p></div>
    </div>
  </div>
</section>

<section class="section section--white" aria-labelledby="ap-h">
  <div class="wrap split">
    <div class="split__media" data-reveal><img src="{p}assets/img/bsa.webp" alt="Analyst reviewing transaction monitoring dashboards" loading="lazy" width="1400" height="1050"></div>
    <div data-reveal style="--i:2">
      <h2 class="h-1" id="ap-h">A practical, data-driven approach</h2>
      <p class="lede" style="margin-top:22px">We specialize in strengthening transaction monitoring frameworks, tuning rules and thresholds, enhancing investigative workflows, and making sure alerts translate into meaningful risk insight rather than noise.</p>
      <ul class="ticks" style="margin-top:26px">
        <li><i class="ph ph-check-circle" aria-hidden="true"></i><span>Full lifecycle support, from policy to audit readiness</span></li>
        <li><i class="ph ph-check-circle" aria-hidden="true"></i><span>Better detection quality with less operational friction</span></li>
        <li><i class="ph ph-check-circle" aria-hidden="true"></i><span>Programs aligned with regulator and bank partner expectations</span></li>
      </ul>
      <div class="btn-row"><a class="btn" href="#contact">{SITE['cta']}</a></div>
    </div>
  </div>
</section>

{pillars_section(p)}
{testimonials("section--stone")}
{contact_section(p, "about")}
</main>
"""
    return head(p, "About Pillars FinCrime Advisory | Financial Crime Compliance Experts",
                "Operator-led financial crime consulting founded by Joshua Douglas. 12+ years of AML/BSA expertise serving fintechs and financial institutions nationwide from Houston, Texas.",
                "/about") + body + footer(p)


def page_contact():
    p = "../"
    faq_html, faq_ld = faq_section(p, HOME_FAQ[:4], bg="section--white")
    body = f"""{nav(p, 'contact')}
<main id="main">
<section class="phero" aria-labelledby="ph-h">
  <div class="phero__media"><img src="{p}assets/img/skyline.webp" alt="" width="2000" height="1125" fetchpriority="high"></div>
  <div class="wrap phero__in">
    <div class="phero__copy" data-hero>
      <ol class="crumbs" aria-label="Breadcrumb"><li><a href="{p}">Home</a></li><li aria-hidden="true"><i class="ph ph-caret-right"></i></li><li aria-current="page">Contact</li></ol>
      <h1 id="ph-h">Talk to Joshua about your compliance program</h1>
      <p class="lede">Launching a product, preparing for an exam, or onboarding a sponsor bank? Book a free consultation, or call directly.</p>
      <div class="btn-row"><a class="btn" href="#book">Book a free consultation <i class="ph ph-arrow-down" aria-hidden="true"></i></a><a class="btn btn--ghost-light" href="{SITE['phone_href']}"><i class="ph ph-phone" aria-hidden="true"></i> Call {SITE['phone']}</a></div>
    </div>
  </div>
</section>
{contact_section(p, "contact", h2="Start with a free consultation", sid="book")}
<section class="section section--stone" aria-labelledby="rt-h">
  <div class="wrap split">
    <div data-reveal>
      <h2 class="h-1" id="rt-h">Not ready to talk yet?</h2>
      <p class="lede" style="margin-top:20px">Score your program against the five BSA/AML pillars in about two minutes. No email required, and your result comes with you if you decide to book.</p>
      <div class="btn-row"><a class="btn" href="{p}#readiness">Take the readiness check <i class="ph ph-arrow-right" aria-hidden="true"></i></a></div>
    </div>
    <div class="split__media" data-reveal style="--i:2"><img src="{p}assets/img/pillars.webp" alt="Limestone columns of a bank portico lit by late sun" loading="lazy" width="1400" height="1203"></div>
  </div>
</section>
{faq_html}
</main>
"""
    return head(p, "Contact Pillars FinCrime Advisory | Book a Free Consultation",
                "Book a free consultation with Joshua Douglas, CAMS. Fractional CCO, BSA Officer, AML program development and sponsor bank representation. Call 281-825-1603.",
                "/contact", [faq_ld]) + body + footer(p, show_nudge=False)


def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    bad = [c for c in ("—", "–") if c in html]
    print(("WARN dash " if bad else "ok  ") + rel)


if __name__ == "__main__":
    write("index.html", page_home())
    write("about/index.html", page_about())
    write("contact/index.html", page_contact())
    write("services/index.html", page_services_index())
    for s in ALL:
        write(f"services/{s['slug']}/index.html", page_service(s))
    urls = ["/", "/about", "/contact", "/services"] + ["/services/" + s["slug"] for s in ORDERED]
    redirects = [{"source": "/" + s["slug"], "destination": "/services/" + s["slug"], "permanent": True} for s in ORDERED]
    vj = os.path.join(ROOT, "vercel.json")
    cfg = json.load(open(vj))
    cfg["redirects"] = redirects
    with open(vj, "w") as f:
        json.dump(cfg, f, indent=2)
        f.write("\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE['url']}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE['url']}/sitemap.xml\n")
    print("sitemap.xml, robots.txt")
