"""
build_haditech_site_v2.py
Complete Haditech Pte Ltd Singapore Website Generator
Builds index.html, about.html, services.html, courses.html, industries.html, contact.html
"""
import os
import json
import html
import urllib.parse

TARGET = r"c:\Users\Acer\Music\Singapore-Audit-Website-Redesign"
DATA_PATH = os.path.join(TARGET, "data", "haditech_complete_dataset.json")

with open(DATA_PATH, "r", encoding="utf-8") as f:
    DATA = json.load(f)

ACADEMIC = DATA.get("academic_diploma_courses", [])
MOM = DATA.get("mom_safety_courses", [])

WA_BASE = "https://wa.me/6597301013"
WA_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2m.01 1.67c4.54 0 8.24 3.7 8.24 8.24 0 2.2-.86 4.27-2.42 5.82a8.19 8.19 0 0 1-5.82 2.42c-1.46 0-2.89-.39-4.14-1.13l-.3-.18-3.08.81.82-3-.2-.31a8.15 8.15 0 0 1-1.25-4.43c0-4.54 3.7-8.24 8.24-8.24m4.57 11.66c-.25-.13-1.47-.72-1.7-.81-.23-.08-.39-.13-.56.13-.17.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.13-1.06-.39-2.02-1.24-.75-.67-1.26-1.5-1.4-1.75-.15-.25-.02-.39.11-.51.11-.11.25-.29.38-.44.13-.14.17-.25.25-.42.08-.17.04-.31-.02-.44-.06-.13-.56-1.35-.77-1.85-.2-.49-.4-.42-.56-.43h-.48c-.17 0-.44.06-.67.31-.23.25-.88.86-.88 2.1s.9 2.43 1.03 2.6c.13.17 1.77 2.7 4.29 3.78.6.26 1.07.41 1.43.53.6.19 1.15.16 1.58.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.07.15-1.18-.06-.12-.22-.19-.47-.32"/></svg>'
PIN_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px;display:inline-block;"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>'
MAIL_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px;display:inline-block;"><rect x="2" y="4" width="20" height="16" rx="2"></rect><path d="m22 7-10 6L2 7"></path></svg>'
PHONE_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px;display:inline-block;"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.11 10.78 19.79 19.79 0 0 1 1.07 2.18 2 2 0 0 1 3.04 0h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.09 7.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 21 16.92z"></path></svg>'
CLOCK_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px;display:inline-block;"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>'
CHECK_SVG = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#2455D6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-3px;display:inline-block;flex-shrink:0;margin-right:8px;margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>'

def wa_link(message):
    return f"{WA_BASE}?text={urllib.parse.quote(message)}"

def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Haditech Pte Ltd Singapore</title>
  <meta name="description" content="{desc}">
  <link rel="icon" href="assets/images/haditech-icon.png?v=20261130">
  <link rel="stylesheet" href="css/style.css">
  <link rel="stylesheet" href="css/responsive-fixes.css">
  <link rel="stylesheet" href="css/haditech-patch.css">
</head>
<body>"""

def navbar(active):
    pages = [
        ("index.html", "Home", active == "home"),
        ("about.html", "About Us", active == "about"),
        ("services.html", "Our Services", active == "services"),
        ("courses.html", "Courses", active == "courses"),
        ("industries.html", "Industries", active == "industries"),
        ("contact.html", "Contact", active == "contact"),
    ]
    links = ""
    for href, label, is_active in pages:
        cls = ' class="nav-link active"' if is_active else ' class="nav-link"'
        if label == "Our Services":
            links += f"""        <div class="nav-item-dropdown">
          <div class="nav-link-wrap">
            <a href="{href}"{cls}>{label}</a>
            <button type="button" class="dropdown-toggle-btn" aria-label="Toggle services" aria-expanded="false">
              <span class="dropdown-arrow"><svg class="dropdown-arrow-icon" width="9" height="6" viewBox="0 0 9 6" fill="currentColor"><path d="M0.8 1.2C0.5 0.7 0.9 0 1.5 0H7.5C8.1 0 8.5 0.7 8.2 1.2L4.7 5.4C4.3 5.8 3.7 5.8 3.3 5.4L0.8 1.2Z"/></svg></span>
            </button>
          </div>
          <div class="nav-sub-menu">
            <div class="sub-menu-header">Business Solutions</div>
            <a href="services.html#digital-marketing" class="sub-nav-link">Digital Marketing &amp; SEO</a>
            <a href="services.html#business-consultancy" class="sub-nav-link">Business Management Consultancy</a>
            <a href="services.html#it-solutions" class="sub-nav-link">IT &amp; Digital Solutions</a>
            <a href="services.html#professional-training" class="sub-nav-link">Professional Training</a>
            <div class="sub-menu-header" style="margin-top:6px;padding-top:6px;border-top:1px solid #E2E8F0;">Training Programmes</div>
            <a href="courses.html" class="sub-nav-link">Academic Diplomas (47)</a>
            <a href="courses.html#mom-safety" class="sub-nav-link">MOM Safety Courses (24)</a>
          </div>
        </div>\n"""
        else:
            links += f'        <a href="{href}"{cls}>{label}</a>\n'
    return f"""  <header class="header-nav" id="site-header">
    <div class="container nav-wrap">
      <a href="index.html" class="brand-link">
        <img src="assets/images/haditech-logo.png?v=20261130" alt="Haditech Pte Ltd" class="brand-logo-img">
        <div class="brand-titles">
          <span class="brand-primary">Haditech</span>
          <span class="brand-secondary">Pte Ltd &mdash; Singapore</span>
        </div>
      </a>
      <nav class="nav-menu" aria-label="Main navigation">
{links}      </nav>
      <div class="nav-cta"><a href="contact.html" class="btn btn-sm">Contact Us</a></div>
      <button class="nav-mobile-toggle" id="mobile-toggle" aria-label="Open menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>"""

def subpage_hero(tag, title, lead, pid):
    return f"""  <section class="hero-subpage" id="hero-{pid}">
    <div class="container">
      <div class="hero-subpage-content">
        <span class="hero-tag">{tag}</span>
        <h1 class="hero-subpage-title">{title}</h1>
        <p class="hero-subpage-lead">{lead}</p>
      </div>
    </div>
    <div class="hero-waves-wrap" aria-hidden="true">
      <svg class="hero-waves-svg" viewBox="0 0 1440 140" preserveAspectRatio="none" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="cyanG1-{pid}" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#00d2ff" stop-opacity="0.65"/>
            <stop offset="30%" stop-color="#0095ff" stop-opacity="0.42"/>
            <stop offset="70%" stop-color="#00b4d8" stop-opacity="0.52"/>
            <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.70"/>
          </linearGradient>
          <linearGradient id="cyanG2-{pid}" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#0099ff" stop-opacity="0.35"/>
            <stop offset="45%" stop-color="#00c8ff" stop-opacity="0.22"/>
            <stop offset="100%" stop-color="#0072ee" stop-opacity="0.40"/>
          </linearGradient>
          <linearGradient id="baseG-{pid}" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#003896" stop-opacity="0.30"/>
            <stop offset="100%" stop-color="#01266b" stop-opacity="0.85"/>
          </linearGradient>
          <linearGradient id="crestG-{pid}" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
            <stop offset="100%" stop-color="#ffffff" stop-opacity="0.98"/>
          </linearGradient>
          <filter id="gf-{pid}" x="-5%" y="-30%" width="110%" height="180%">
            <feGaussianBlur stdDeviation="2.5" result="blur"/>
            <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
          </filter>
        </defs>
        <path d="M 0,38 C 220,68 440,110 635,126 C 850,130 1150,82 1440,48 L 1440,92 C 1150,122 850,140 635,140 C 440,140 220,122 0,105 Z" fill="url(#cyanG2-{pid})"/>
        <path d="M 0,55 C 200,80 420,115 635,130 C 840,130 1150,75 1440,38 L 1440,82 C 1150,115 840,140 635,140 C 400,140 200,120 0,98 Z" fill="url(#cyanG1-{pid})"/>
        <path d="M 0,98 C 200,118 420,134 635,134 C 840,134 1150,118 1440,92 L 1440,140 L 0,140 Z" fill="url(#baseG-{pid})"/>
        <path d="M 0,98 C 200,100 420,130 635,130 C 840,130 1150,68 1440,36" fill="none" stroke="url(#crestG-{pid})" stroke-width="2.5" filter="url(#gf-{pid})" stroke-linecap="round"/>
      </svg>
    </div>
  </section>"""

def footer():
    return f"""  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <div class="footer-brand">
            <img src="assets/images/haditech-logo.png?v=20261130" alt="Haditech Pte Ltd" class="footer-logo">
            <div>
              <div style="font-family:var(--font-serif);font-size:1.1rem;font-weight:700;color:#fff;">Haditech</div>
              <div style="font-size:0.72rem;text-transform:uppercase;letter-spacing:0.06em;color:rgba(255,255,255,0.65);">Pte Ltd Singapore</div>
            </div>
          </div>
          <p class="footer-about-text">Haditech Pte Ltd is a Singapore-incorporated business management consultancy providing digital marketing, IT solutions, and professional training programmes.</p>
        </div>
        <div class="footer-col">
          <h4 class="footer-col-title">Navigation</h4>
          <ul class="footer-links-list">
            <li><a href="index.html">Home</a></li>
            <li><a href="about.html">About Us</a></li>
            <li><a href="services.html">Our Services</a></li>
            <li><a href="courses.html">Academic Diplomas</a></li>
            <li><a href="courses.html#mom-safety">MOM Safety Courses</a></li>
            <li><a href="industries.html">Industries</a></li>
            <li><a href="contact.html">Contact Us</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4 class="footer-col-title">Our Services</h4>
          <ul class="footer-links-list">
            <li><a href="services.html#digital-marketing">Digital Marketing &amp; SEO</a></li>
            <li><a href="services.html#business-consultancy">Business Management Consultancy</a></li>
            <li><a href="services.html#it-solutions">IT &amp; Digital Solutions</a></li>
            <li><a href="courses.html">Academic Programmes (47)</a></li>
            <li><a href="courses.html#mom-safety">MOM Safety Courses (24)</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4 class="footer-col-title">Singapore Office</h4>
          <div class="footer-contact-list">
            <div class="footer-contact-entry"><span class="icon">{PIN_SVG}</span><div>5037 Ang Mo Kio Industrial Park 2, #01-391, Singapore 569540</div></div>
            <div class="footer-contact-entry"><span class="icon">{MAIL_SVG}</span><div><a href="mailto:haditechgroup@gmail.com" style="color:inherit;">haditechgroup@gmail.com</a></div></div>
            <div class="footer-contact-entry"><span class="icon">{PHONE_SVG}</span><div><a href="tel:+6597301013" class="tabular-nums" style="color:inherit;">+65 97301013</a></div></div>
            <div class="footer-contact-entry"><span class="icon">{CLOCK_SVG}</span><div>Mon &ndash; Fri &bull; 9:00 am &ndash; 6:00 pm (SGT)</div></div>
            <div style="margin-top:12px;">
              <a href="{WA_BASE}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta">
                {WA_SVG}<span>Chat on WhatsApp</span>
              </a>
            </div>
          </div>
        </div>
      </div>
      <div class="footer-bottom">
        <div>&copy; 2026 Haditech Pte Ltd. All rights reserved.</div>
        <div><a href="about.html">About</a> &bull; <a href="services.html">Services</a> &bull; <a href="courses.html">Courses</a> &bull; <a href="industries.html">Industries</a> &bull; <a href="contact.html">Contact</a></div>
      </div>
    </div>
  </footer>
  <script src="js/main.js"></script>
</body>
</html>"""

# ============================================================
# 1. HOMEPAGE (index.html)
# Order: Header -> Two-Col Hero -> Core Services -> Statistics -> Workforce Upskilling -> Industries -> 3-Step Approach -> MOM Highlight -> Footer
# ============================================================
def build_index():
    content = f"""{head("Empowering Businesses Through Digital Innovation", "Haditech Pte Ltd — Singapore's business management consultancy, digital marketing, IT solutions and professional training provider.")}
{navbar("home")}

  <!-- 2. TWO-COLUMN HERO SECTION: Turn Digital Opportunities Into Business Momentum -->
  <section class="hero-two-col">
    <div class="container">
      <div class="split-layout">
        <div class="split-text">
          <span class="section-badge" style="align-self:flex-start;">YOUR TRUSTED PARTNER &bull; SINGAPORE</span>
          <h1 class="hero-h1">Turn Digital Opportunities Into Business Momentum</h1>
          <div style="width:48px;height:3px;background:var(--color-primary);border-radius:2px;margin:8px 0 22px;"></div>
          <p style="font-size:1.06rem;color:var(--color-main-text);margin-bottom:14px;line-height:1.75;">
            Haditech Pte Ltd is a Singapore-incorporated company providing practical business and digital solutions that support our clients&apos; growth, operational efficiency and long-term development.
          </p>
          <p style="color:var(--color-secondary-text);margin-bottom:28px;line-height:1.75;">
            Whether strengthening your digital visibility, modernising internal workflows, or upskilling your workforce through accredited academic and safety programmes &mdash; we work collaboratively to deliver measurable outcomes tailored to Singapore&apos;s commercial landscape.
          </p>
          <div style="display:flex;gap:14px;flex-wrap:wrap;">
            <a href="about.html" class="btn btn-royal">About Haditech &rarr;</a>
            <a href="contact.html" class="btn btn-outline-royal">Schedule Consultation</a>
          </div>
        </div>
        <div class="split-visual">
          <div class="split-image-frame">
            <img src="assets/images/hero-momentum.jpg" alt="Haditech Pte Ltd Singapore corporate consulting and digital strategy session" style="object-position:center center;">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 4. OUR CORE SERVICE OFFERINGS -->
  <section class="section bg-white">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">COMPREHENSIVE CAPABILITIES</span>
        <h2 class="section-title">Our Core Service Offerings</h2>
        <p class="section-lead" style="margin:0 auto;">
          Tailored business advisory, digital acceleration, and workforce capability programmes designed for Singapore enterprises.
        </p>
      </div>

      <div class="card-grid-3">
        <div class="feature-card">
          <div class="feature-card-media">
            <img src="assets/images/service-marketing.jpg" alt="Digital Marketing and SEO Analytics">
            <span class="feature-card-badge">Growth &amp; Acquisition</span>
          </div>
          <h3 class="feature-card-title">Digital Marketing &amp; Advertising</h3>
          <p class="feature-card-desc">
            SEO, social media marketing, targeted online advertising campaigns, brand visibility and inbound lead generation to maximize customer acquisition.
          </p>
          <div class="feature-card-footer">
            <span style="font-size:0.82rem;color:var(--color-secondary-text);font-weight:600;">Online Visibility</span>
            <a href="services.html#digital-marketing" class="btn-card-action">Explore &rarr;</a>
          </div>
        </div>

        <div class="feature-card" style="border-color:var(--color-primary);box-shadow:var(--shadow-hover);">
          <div class="feature-card-media">
            <img src="assets/images/service-consultancy.jpg" alt="Business Management Consultancy Team">
            <span class="feature-card-badge" style="background:var(--color-primary);">Strategy &amp; Efficiency</span>
          </div>
          <h3 class="feature-card-title">Business Management Consultancy</h3>
          <p class="feature-card-desc">
            Strategic business planning, process improvement, operational efficiency, business development guidance and digital transformation frameworks.
          </p>
          <div class="feature-card-footer">
            <span style="font-size:0.82rem;color:var(--color-primary);font-weight:600;">Advisory Solutions</span>
            <a href="services.html#business-consultancy" class="btn-card-action">Explore &rarr;</a>
          </div>
        </div>

        <div class="feature-card">
          <div class="feature-card-media">
            <img src="assets/images/service-it.jpg" alt="IT Solutions and Software Development">
            <span class="feature-card-badge">Technology</span>
          </div>
          <h3 class="feature-card-title">IT &amp; Digital Solutions</h3>
          <p class="feature-card-desc">
            Corporate website design and development, digital business tools, IT support, and technology workflow modernisation for businesses.
          </p>
          <div class="feature-card-footer">
            <span style="font-size:0.82rem;color:var(--color-secondary-text);font-weight:600;">Digital Infrastructure</span>
            <a href="services.html#it-solutions" class="btn-card-action">Explore &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 5. STATISTICS SECTION (3 Equal Cards) -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="card-grid-3" style="gap:24px;">
        <div class="stat-card">
          <div>
            <div class="stat-card-num">47+</div>
            <div class="stat-card-title">Academic Diplomas</div>
            <div class="stat-card-sub">Engineering, IT, Business &amp; Healthcare</div>
          </div>
          <a href="courses.html" class="btn btn-sm">View Courses &rarr;</a>
        </div>
        <div class="stat-card stat-card-featured">
          <div>
            <div class="stat-card-num">24</div>
            <div class="stat-card-title">Singapore MOM Courses</div>
            <div class="stat-card-sub">Workplace Safety &amp; Health Certifications</div>
          </div>
          <a href="courses.html#mom-safety" class="btn btn-sm">View Safety Courses &rarr;</a>
        </div>
        <div class="stat-card">
          <div>
            <div class="stat-card-num">4</div>
            <div class="stat-card-title">Core Business Services</div>
            <div class="stat-card-sub">Marketing, Consultancy, IT &amp; Training</div>
          </div>
          <a href="services.html" class="btn btn-sm">View Services &rarr;</a>
        </div>
      </div>

      <!-- 6. WORKFORCE UPSKILLING PROMOTIONAL PANEL -->
      <div style="margin-top:36px;">
        <div class="feature-card training-banner-card" style="display:grid;grid-template-columns:1.3fr 0.9fr 1fr;gap:32px;align-items:center;padding:34px 38px;border-color:var(--color-soft-blue);">
          <div>
            <span class="section-badge" style="margin-bottom:12px;">WORKFORCE UPSKILLING</span>
            <h3 style="font-family:var(--font-serif);font-size:1.6rem;color:var(--color-deep-navy);margin-bottom:10px;">Professional Training &amp; Safety</h3>
            <p style="color:var(--color-secondary-text);line-height:1.7;margin:0;">
              47 academic diploma programmes across engineering, IT, business and healthcare, alongside 24 Singapore MOM workplace safety certifications.
            </p>
          </div>
          <div style="display:flex;justify-content:center;gap:28px;">
            <div style="text-align:center;">
              <div class="stat-number" style="font-size:2.35rem;font-weight:800;color:var(--color-primary);line-height:1.1;">47</div>
              <div style="font-size:0.78rem;font-weight:700;color:var(--color-secondary-text);text-transform:uppercase;letter-spacing:0.06em;margin-top:6px;">Academic<br>Diplomas</div>
            </div>
            <div style="width:1px;background:var(--color-border);"></div>
            <div style="text-align:center;">
              <div class="stat-number" style="font-size:2.35rem;font-weight:800;color:var(--color-primary);line-height:1.1;">24</div>
              <div style="font-size:0.78rem;font-weight:700;color:var(--color-secondary-text);text-transform:uppercase;letter-spacing:0.06em;margin-top:6px;">MOM Safety<br>Courses</div>
            </div>
          </div>
          <div style="display:flex;flex-direction:column;gap:10px;align-items:flex-end;">
            <a href="courses.html" class="btn btn-royal" style="width:100%;max-width:240px;">Browse All 71 Courses &rarr;</a>
            <a href="{wa_link('Hi Haditech, I would like to enquire about training programmes')}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta" style="width:100%;max-width:240px;">
              {WA_SVG}<span>Enquire via WhatsApp</span>
            </a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 7A. INDUSTRIES & SOLUTIONS -->
  <section class="section bg-white">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">SECTORS WE SERVE</span>
        <h2 class="section-title">Industries &amp; Solutions</h2>
        <p class="section-lead" style="margin:0 auto;">
          Every sector has distinct operational constraints. We adapt our solutions to fit your commercial landscape.
        </p>
      </div>

      <div class="card-grid-4" style="gap:24px;">
        <div class="industry-card">
          <div class="industry-card-media">
            <img src="assets/images/industry-sme.jpg" alt="Small and Medium-Sized Businesses in Singapore">
          </div>
          <span class="section-badge" style="font-size:0.7rem;padding:4px 10px;align-self:flex-start;margin-bottom:10px;">SMEs</span>
          <h4 style="font-family:var(--font-serif);font-size:1.1rem;font-weight:700;color:var(--color-deep-navy);margin-bottom:8px;">Small &amp; Medium Businesses</h4>
          <p style="font-size:0.88rem;color:var(--color-secondary-text);line-height:1.6;margin-bottom:16px;flex-grow:1;">Practical digital and operational solutions supporting business development and efficiency.</p>
          <a href="industries.html" class="btn-card-action">Learn More &rarr;</a>
        </div>

        <div class="industry-card">
          <div class="industry-card-media">
            <img src="assets/images/industry-startup.jpg" alt="Startups and Entrepreneurs planning digital strategy">
          </div>
          <span class="section-badge" style="font-size:0.7rem;padding:4px 10px;align-self:flex-start;margin-bottom:10px;">Startups</span>
          <h4 style="font-family:var(--font-serif);font-size:1.1rem;font-weight:700;color:var(--color-deep-navy);margin-bottom:8px;">Startups &amp; Entrepreneurs</h4>
          <p style="font-size:0.88rem;color:var(--color-secondary-text);line-height:1.6;margin-bottom:16px;flex-grow:1;">Digital foundations and strategic support to establish early market presence and brand growth.</p>
          <a href="industries.html" class="btn-card-action">Learn More &rarr;</a>
        </div>

        <div class="industry-card">
          <div class="industry-card-media">
            <img src="assets/images/industry-corporate.jpg" alt="Corporate and Professional Services consultation">
          </div>
          <span class="section-badge" style="font-size:0.7rem;padding:4px 10px;align-self:flex-start;margin-bottom:10px;">Corporate</span>
          <h4 style="font-family:var(--font-serif);font-size:1.1rem;font-weight:700;color:var(--color-deep-navy);margin-bottom:8px;">Corporate &amp; Professional</h4>
          <p style="font-size:0.88rem;color:var(--color-secondary-text);line-height:1.6;margin-bottom:16px;flex-grow:1;">Digital marketing and technology solutions aligned with organisational goals and authority.</p>
          <a href="industries.html" class="btn-card-action">Learn More &rarr;</a>
        </div>

        <div class="industry-card">
          <div class="industry-card-media">
            <img src="assets/images/industry-retail.jpg" alt="Retail and Trading Businesses operations">
          </div>
          <span class="section-badge" style="font-size:0.7rem;padding:4px 10px;align-self:flex-start;margin-bottom:10px;">Retail &amp; Trading</span>
          <h4 style="font-family:var(--font-serif);font-size:1.1rem;font-weight:700;color:var(--color-deep-navy);margin-bottom:8px;">Retail &amp; Trading</h4>
          <p style="font-size:0.88rem;color:var(--color-secondary-text);line-height:1.6;margin-bottom:16px;flex-grow:1;">Digital visibility, web solutions, and workflow improvements for commercial efficiency.</p>
          <a href="industries.html" class="btn-card-action">Learn More &rarr;</a>
        </div>
      </div>
    </div>
  </section>

  <!-- 7B. 3-STEP ENGAGEMENT APPROACH -->
  <section class="section bg-light-blue">
    <div class="container">
      <div style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">STRUCTURED METHODOLOGY</span>
        <h2 class="section-title">How We Work With You</h2>
        <p class="section-lead" style="margin:0 auto;">Our straightforward 3-step consulting framework ensures your objectives translate into practical, high-impact results.</p>
      </div>
      <div class="card-grid-3" style="gap:28px;">
        <div class="feature-card" style="padding:32px 28px;">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:16px;">Step 01</span>
          <h3 style="font-family:var(--font-serif);font-size:1.25rem;color:var(--color-deep-navy);margin-bottom:12px;">Understand Your Objectives</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">We discuss your commercial goals, challenges and priorities to establish a clear understanding of your requirements.</p>
        </div>
        <div class="feature-card" style="padding:32px 28px;border-color:var(--color-primary);box-shadow:var(--shadow-hover);">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:16px;">Step 02</span>
          <h3 style="font-family:var(--font-serif);font-size:1.25rem;color:var(--color-deep-navy);margin-bottom:12px;">Identify Opportunities</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">We explore suitable digital, business and technology opportunities to address bottlenecks and unlock operational efficiency.</p>
        </div>
        <div class="feature-card" style="padding:32px 28px;">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:16px;">Step 03</span>
          <h3 style="font-family:var(--font-serif);font-size:1.25rem;color:var(--color-deep-navy);margin-bottom:12px;">Recommend Solutions</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">We deliver actionable services and practical tools tightly aligned with your timeline, budget and internal capabilities.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- 7C. WORKPLACE SAFETY & HEALTH HIGHLIGHT (Dark Navy) -->
  <section class="section bg-navy">
    <div class="container">
      <div class="split-layout split-reverse" style="margin-bottom:0;">
        <div class="split-visual">
          <div class="split-image-frame" style="border-color:rgba(255,255,255,0.18);">
            <img src="assets/images/service-training.jpg" alt="Workplace Safety and Health Training in Singapore">
          </div>
        </div>
        <div class="split-text">
          <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:14px;">
            <span style="background:#FFFFFF;padding:5px 12px;border-radius:8px;display:inline-flex;align-items:center;">
              <img src="assets/images/haditech-logo.png?v=20261130" alt="Hadi Innovating" style="height:28px;width:auto;object-fit:contain;">
            </span>
            <span class="section-badge" style="margin-bottom:0;background:rgba(255,255,255,0.12);color:#DCE8FF;border-color:rgba(255,255,255,0.22);">WORKPLACE SAFETY &amp; HEALTH</span>
          </div>
          <h2 class="section-title" style="color:#FFFFFF;">Singapore MOM Safety Certifications</h2>
          <div style="width:40px;height:3px;background:#3567E8;border-radius:2px;margin:16px 0 24px;"></div>
          <p style="font-size:1.05rem;color:rgba(255,255,255,0.88);margin-bottom:20px;line-height:1.75;">
            Haditech lists all 24 Singapore Ministry of Manpower (MOM) workplace safety certification and recertification courses for construction, shipyard, metalworking, and industrial sectors.
          </p>
          <div style="background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.16);border-radius:var(--radius-md);padding:20px;margin-bottom:24px;">
            <div style="font-weight:700;color:#93C5FD;margin-bottom:8px;font-size:0.78rem;text-transform:uppercase;letter-spacing:0.08em;">Enrolment &amp; Course Enquiries</div>
            <div style="font-size:1.05rem;font-weight:700;color:#FFFFFF;margin-bottom:4px;">24 WSH &amp; Safety Programmes</div>
            <div class="tabular-nums" style="font-size:0.9rem;color:rgba(255,255,255,0.82);">
              Singapore &bull; Direct Line &amp; WhatsApp: <strong>+65 97301013</strong>
            </div>
          </div>
          <div style="display:flex;gap:14px;flex-wrap:wrap;">
            <a href="courses.html#mom-safety" class="btn btn-royal">View All MOM Courses &rarr;</a>
            <a href="{wa_link('Hi Haditech, I would like to enquire about Singapore MOM Safety Courses')}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta">
              {WA_SVG}<span>Enquire on WhatsApp</span>
            </a>
          </div>
        </div>
      </div>
    </div>
  </section>

{footer()}"""
    with open(os.path.join(TARGET, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built index.html")

# ============================================================
# 2. ABOUT PAGE (about.html)
# ============================================================
def build_about():
    content = f"""{head("About Us & Corporate Profile", "Haditech Pte Ltd Singapore — our mission, vision, corporate principles and 3-step engagement approach.")}
{navbar("about")}
{subpage_hero("CORPORATE PROFILE &bull; SINGAPORE ENTERPRISE", "About Haditech Pte Ltd", "A Singapore-incorporated consultancy delivering practical business advisory, digital acceleration, and workforce capability programmes.", "about")}

  <!-- YOUR VISION, OUR SOLUTIONS (Clean two-column, no empty white box) -->
  <section class="section bg-white">
    <div class="container">
      <div class="split-layout" style="margin-bottom:0;align-items:center;">
        <div class="split-text">
          <span class="section-badge" style="align-self:flex-start;">YOUR TRUSTED PARTNER</span>
          <h2 class="section-title">Your Vision, Our Solutions</h2>
          <div style="width:40px;height:3px;background:var(--color-primary);border-radius:2px;margin:16px 0 24px;"></div>
          <p style="font-size:1.05rem;color:var(--color-main-text);margin-bottom:16px;line-height:1.75;">
            Haditech Pte Ltd is a business management and technology consultancy incorporated in Singapore. We specialise in empowering organisations to navigate digital disruption, streamline internal operations, and unlock new commercial opportunities.
          </p>
          <p style="color:var(--color-secondary-text);margin-bottom:16px;line-height:1.75;">
            Our multidisciplinary capabilities span digital marketing, web infrastructure, strategic management advisory, and an extensive portfolio of academic diplomas and Ministry of Manpower (MOM) safety courses.
          </p>
          <p style="color:var(--color-secondary-text);margin-bottom:28px;line-height:1.75;">
            By combining deep commercial insight with technological execution, we assist clients from emerging startups to established corporate enterprises in achieving sustainable momentum.
          </p>
          <div style="display:flex;gap:14px;flex-wrap:wrap;">
            <a href="services.html" class="btn btn-royal">Explore Our Services &rarr;</a>
            <a href="contact.html" class="btn btn-outline-royal">Contact Our Team</a>
          </div>
        </div>
        <div class="split-visual">
          <div class="split-image-frame" style="min-height:380px;aspect-ratio:4/3;">
            <img src="assets/images/about-vision.jpg" alt="Haditech Pte Ltd executive consulting and corporate strategy" style="object-position:center center;">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- MISSION & VISION (Equal cards, identical badge styling) -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">GUIDING PURPOSE</span>
        <h2 class="section-title">Mission &amp; Vision</h2>
      </div>
      <div class="card-grid-2" style="max-width:960px;margin:0 auto;gap:32px;align-items:stretch;">
        <div class="feature-card" style="padding:36px;height:100%;">
          <span class="section-badge" style="align-self:flex-start;margin-bottom:16px;">CORPORATE MISSION</span>
          <h3 style="font-family:var(--font-serif);font-size:1.6rem;color:var(--color-deep-navy);margin-bottom:16px;">Our Mission</h3>
          <p style="color:var(--color-secondary-text);font-size:1.03rem;line-height:1.75;margin:0;">
            To provide practical business and digital solutions that support our clients&apos; growth, operational efficiency and long-term development.
          </p>
        </div>
        <div class="feature-card" style="padding:36px;height:100%;">
          <span class="section-badge" style="align-self:flex-start;margin-bottom:16px;">STRATEGIC VISION</span>
          <h3 style="font-family:var(--font-serif);font-size:1.6rem;color:var(--color-deep-navy);margin-bottom:16px;">Our Vision</h3>
          <p style="color:var(--color-secondary-text);font-size:1.03rem;line-height:1.75;margin:0;">
            To be a trusted business partner for organisations seeking to improve their operations, strengthen their digital presence and embrace new business opportunities.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- OUR CORE PRINCIPLES (Uniform 4-card grid, crisp left-aligned text) -->
  <section class="section bg-white">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">WHAT DRIVES US</span>
        <h2 class="section-title">Our Core Principles</h2>
        <p class="section-lead" style="margin:0 auto;">The foundational principles underpinning our client partnerships, professional advisory, and daily conduct.</p>
      </div>
      <div class="card-grid-4" style="gap:24px;">
        <div class="feature-card" style="padding:28px 24px;height:100%;">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:14px;font-size:0.72rem;padding:4px 12px;">01 &bull; Focus</span>
          <h3 class="feature-card-title" style="font-size:1.2rem;">Client Focus</h3>
          <p class="feature-card-desc">Understanding business requirements before recommending solutions that align with each client&apos;s objectives.</p>
          <div class="feature-card-footer"><span style="font-size:0.82rem;color:var(--color-primary);font-weight:600;">Client-Centred Advisory</span></div>
        </div>
        <div class="feature-card" style="padding:28px 24px;height:100%;">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:14px;font-size:0.72rem;padding:4px 12px;">02 &bull; Growth</span>
          <h3 class="feature-card-title" style="font-size:1.2rem;">Innovation</h3>
          <p class="feature-card-desc">Exploring relevant digital tools, methods and opportunities that can support sustainable business development.</p>
          <div class="feature-card-footer"><span style="font-size:0.82rem;color:var(--color-primary);font-weight:600;">Digital Acceleration</span></div>
        </div>
        <div class="feature-card" style="padding:28px 24px;height:100%;">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:14px;font-size:0.72rem;padding:4px 12px;">03 &bull; Trust</span>
          <h3 class="feature-card-title" style="font-size:1.2rem;">Integrity</h3>
          <p class="feature-card-desc">Maintaining clear communication, professional conduct and transparent working relationships at every stage.</p>
          <div class="feature-card-footer"><span style="font-size:0.82rem;color:var(--color-primary);font-weight:600;">Transparent Partnership</span></div>
        </div>
        <div class="feature-card" style="padding:28px 24px;height:100%;">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:14px;font-size:0.72rem;padding:4px 12px;">04 &bull; Quality</span>
          <h3 class="feature-card-title" style="font-size:1.2rem;">Continuous Improvement</h3>
          <p class="feature-card-desc">Encouraging practical improvements in business processes, operational efficiency and digital capabilities.</p>
          <div class="feature-card-footer"><span style="font-size:0.82rem;color:var(--color-primary);font-weight:600;">Ongoing Optimisation</span></div>
        </div>
      </div>
    </div>
  </section>

  <!-- 3-STEP ENGAGEMENT APPROACH -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">OUR METHODOLOGY</span>
        <h2 class="section-title">3-Step Engagement Approach</h2>
        <p class="section-lead" style="margin:0 auto;">A straightforward consulting framework ensuring your objectives translate into practical, measurable outcomes.</p>
      </div>
      <div class="card-grid-3" style="gap:28px;">
        <div class="feature-card" style="padding:32px 28px;">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:16px;">Step 01</span>
          <h3 style="font-family:var(--font-serif);font-size:1.25rem;color:var(--color-deep-navy);margin-bottom:12px;">Understand Your Objectives</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">Discuss your business goals, challenges and priorities to establish a clear understanding of your requirements.</p>
        </div>
        <div class="feature-card" style="padding:32px 28px;border-color:var(--color-primary);box-shadow:var(--shadow-hover);">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:16px;">Step 02</span>
          <h3 style="font-family:var(--font-serif);font-size:1.25rem;color:var(--color-deep-navy);margin-bottom:12px;">Identify Opportunities</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">Explore suitable digital, business and technology opportunities based on your operational requirements.</p>
        </div>
        <div class="feature-card" style="padding:32px 28px;">
          <span class="section-badge tabular-nums" style="align-self:flex-start;margin-bottom:16px;">Step 03</span>
          <h3 style="font-family:var(--font-serif);font-size:1.25rem;color:var(--color-deep-navy);margin-bottom:12px;">Recommend Solutions</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">Identify relevant services and practical solutions aligned with your needs, priorities and resources.</p>
        </div>
      </div>
    </div>
  </section>

{footer()}"""
    with open(os.path.join(TARGET, "about.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built about.html")

# ============================================================
# 3. SERVICES PAGE (services.html)
# ============================================================
def build_services():
    services = [
        {
            "id": "digital-marketing", "img": "service-marketing.jpg", "alt": "Digital marketing analytics and SEO strategy",
            "badge": "GROWTH &amp; VISIBILITY", "title": "Digital Marketing &amp; Advertising",
            "select_val": "Digital Marketing & Advertising",
            "desc": "Strengthen online visibility and connect with target audiences across digital channels through strategic, data-driven campaigns.",
            "items": [
                "<strong>Search Engine Optimisation (SEO):</strong> On-page, technical, and organic ranking optimisation.",
                "<strong>Social Media Marketing:</strong> Multi-platform brand positioning, content, and audience engagement.",
                "<strong>Online Advertising Campaigns:</strong> Paid advertising &mdash; PPC, Google Ads, display, and remarketing.",
                "<strong>Brand Visibility &amp; Lead Generation:</strong> Conversion strategy and inbound acquisition."
            ],
            "cta_text": "Enquire About Digital Marketing", "reverse": False
        },
        {
            "id": "business-consultancy", "img": "service-consultancy.jpg", "alt": "Business management consultancy workshop",
            "badge": "STRATEGY &amp; PROCESS", "title": "Business Management Consultancy",
            "select_val": "Business Management Consultancy",
            "desc": "Practical approaches to business planning, operational restructuring, and digital transformation for sustained enterprise growth.",
            "items": [
                "<strong>Business Strategy Support:</strong> Commercial planning, market readiness, and development roadmaps.",
                "<strong>Process &amp; Workflow Improvement:</strong> Removing bottlenecks and streamlining operational throughput.",
                "<strong>Operational Efficiency Recommendations:</strong> Resource utilisation and performance optimisation.",
                "<strong>Business Development Guidance:</strong> Market penetration, expansion strategies, and opportunity assessment.",
                "<strong>Digital Transformation Guidance:</strong> Structured adoption of modern enterprise technology."
            ],
            "cta_text": "Enquire About Consultancy", "reverse": True
        },
        {
            "id": "it-solutions", "img": "service-it.jpg", "alt": "Software engineering and enterprise IT solutions",
            "badge": "TECHNOLOGY &amp; INFRASTRUCTURE", "title": "IT &amp; Digital Solutions",
            "select_val": "IT & Digital Solutions",
            "desc": "Practical technology solutions tailored to your operational scale &mdash; bridging manual processes with reliable digital execution.",
            "items": [
                "<strong>Website Design &amp; Development:</strong> Fast, mobile-responsive corporate sites, portals, and landing pages.",
                "<strong>Digital Business Solutions &amp; Tools:</strong> Custom web applications and digital workflow automation.",
                "<strong>IT Support &amp; Technical Services:</strong> System maintenance, troubleshooting, and stability management.",
                "<strong>Technology &amp; Workflow Modernisation:</strong> Modernising legacy documentation and operations."
            ],
            "cta_text": "Enquire About IT Solutions", "reverse": False
        },
        {
            "id": "professional-training", "img": "service-training.jpg", "alt": "Professional corporate training and workplace safety instruction",
            "badge": "WORKFORCE DEVELOPMENT", "title": "Professional Training &amp; Safety",
            "select_val": "Academic Diploma Programmes",
            "desc": "Developing human capital through 47 academic diploma programmes and 24 Singapore MOM workplace safety certifications.",
            "items": [
                "<strong>Academic Diploma Programmes (47):</strong> Business, Engineering, IT, Facilities, Healthcare, and Hospitality.",
                "<strong>MOM Safety Certifications (24):</strong> CSOC, OPSOC, SSIC, Confined Space, Work at Height, Scaffolding, Lifting, Forklift.",
                "<strong>Direct Enrolment Support:</strong> Guidance on programme selection via WhatsApp (+65 97301013) or online enquiry."
            ],
            "cta_text": "Enquire About Training", "reverse": True
        },
    ]

    service_html = ""
    for i, s in enumerate(services):
        bg = "bg-white" if i % 2 == 0 else "bg-light-blue"
        rev = " split-reverse" if s["reverse"] else ""
        items_html = "".join(f'<li style="display:flex;align-items:flex-start;margin-bottom:10px;color:var(--color-secondary-text);font-size:0.97rem;line-height:1.6;">{CHECK_SVG}<span>{item}</span></li>' for item in s["items"])
        wa_href = wa_link(f"Hello Haditech Team, I would like to enquire about {s['select_val']}.")
        contact_href = f"contact.html?service={urllib.parse.quote(s['select_val'])}"
        extra_btn = '<a href="courses.html" class="btn btn-outline-royal">Browse 71 Courses</a>' if s["id"] == "professional-training" else f'<a href="{contact_href}" class="btn btn-outline-royal">Online Enquiry</a>'
        service_html += f"""
  <section class="section {bg}" id="{s["id"]}">
    <div class="container">
      <div class="split-layout{rev}" style="margin-bottom:0;align-items:center;">
        <div class="split-text">
          <span class="section-badge" style="align-self:flex-start;">{s["badge"]}</span>
          <h2 class="section-title">{s["title"]}</h2>
          <div style="width:40px;height:3px;background:var(--color-primary);border-radius:2px;margin:16px 0 22px;"></div>
          <p style="font-size:1.05rem;color:var(--color-main-text);margin-bottom:20px;line-height:1.75;">{s["desc"]}</p>
          <ul style="list-style:none;padding:0;margin:0 0 28px;">
            {items_html}
          </ul>
          <div style="display:flex;gap:14px;flex-wrap:wrap;">
            <a href="{wa_href}" target="_blank" rel="noopener noreferrer" class="btn btn-royal">{s["cta_text"]} &rarr;</a>
            {extra_btn}
          </div>
        </div>
        <div class="split-visual">
          <div class="split-image-frame" style="min-height:360px;aspect-ratio:4/3;">
            <img src="assets/images/{s["img"]}" alt="{s["alt"]}" style="object-position:center center;">
          </div>
        </div>
      </div>
    </div>
  </section>"""

    content = f"""{head("Our Services & Capabilities", "Haditech Pte Ltd services: Digital Marketing, Business Management Consultancy, IT Solutions, and Professional Training in Singapore.")}
{navbar("services")}
{subpage_hero("SOLUTIONS &bull; CONSULTING &bull; EXECUTION", "Our Core Business Services", "Four integrated service pillars delivering business advisory, digital acceleration, and workforce capability for Singapore enterprises.", "services")}
{service_html}
{footer()}"""
    with open(os.path.join(TARGET, "services.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built services.html")

# ============================================================
# 4. COURSES PAGE (courses.html) — 71 enriched programme cards + Detail Modal
# ============================================================
def enrich_academic_course(name, category):
    n = name.lower()
    if "construction project management" in n:
        return (
            f"Focuses on project planning, scheduling, cost estimation, contract administration, and site coordination for building and infrastructure works.",
            ["Construction planning & project scheduling", "Contract management & cost control", "Site safety, quality & stakeholder coordination"],
            "Site supervisors, project coordinators, and built-environment professionals.",
            "Supports progression in Singapore's construction and built-environment sector. Career pathways and SkillsFuture resources can be explored via <a href='https://www.myskillsfuture.gov.sg' target='_blank' rel='noopener noreferrer' style='color:#2455D6;text-decoration:underline;'>MySkillsFuture</a>."
        )
    if "logistics and supply chain" in n:
        return (
            f"Covers end-to-end supply chain operations, inventory management, procurement, freight forwarding, and warehouse distribution.",
            ["Inventory & warehouse operations", "Procurement & vendor coordination", "Freight, trade compliance & logistics planning"],
            "Logistics coordinators, warehouse executives, and supply chain staff.",
            "Aligned with Singapore's hub role in regional trade, maritime logistics, and distribution management."
        )
    if "admin and management" in n:
        return (
            f"Develops core capabilities in office administration, business communication, records governance, and operational team support.",
            ["Office & executive administration", "Organisational communication & reporting", "Workflow coordination & resource scheduling"],
            "Administrative executives, office coordinators, and aspiring team leads.",
            "Provides foundational administrative and supervisory skills applicable across SMEs and corporate offices in Singapore."
        )
    if "business management" in n or category == "Management" or "management" in n and "facility" not in n and "hospitality" not in n and "energy" not in n:
        return (
            f"Equips learners with practical frameworks in organisational management, financial literacy, marketing principles, and operational leadership.",
            ["Strategic business planning & operations", "Financial & accounting fundamentals", "People management & business communication"],
            "Working professionals, supervisors, entrepreneurs, and aspiring managers.",
            "Designed to strengthen day-to-day managerial decision-making across Singapore SMEs and corporate enterprises."
        )
    if "software systems" in n:
        return (
            f"Focuses on software engineering lifecycles, application architecture, database design, and modern web or enterprise software development.",
            ["Software design & application development", "Database modelling & system integration", "Testing, debugging & deployment workflows"],
            "Aspiring software developers, IT support staff, and technical analysts.",
            "Supports technical capability building for Singapore's Infocomm and digital technology workforce."
        )
    if "computer science" in n or "computer engineering" in n:
        return (
            f"Covers core computing principles including programming, data structures, computer systems architecture, networking, and troubleshooting.",
            ["Programming & algorithmic problem-solving", "Computer hardware, OS & network fundamentals", "Systems analysis & technical documentation"],
            "IT technicians, junior developers, and engineering support personnel.",
            "Builds foundational computing and systems knowledge applicable across Singapore's technology and digital services sectors."
        )
    if "quantity surveying" in n:
        return (
            f"Focuses on construction measurement, cost estimation, tendering procedures, procurement documentation, and contract valuation.",
            ["Measurement & taking-off quantities", "Cost estimation & tender preparation", "Contract administration & progress claims"],
            "Assistant quantity surveyors, estimators, and construction commercial staff.",
            "Relevant to cost and commercial management roles across Singapore's construction and engineering projects."
        )
    if "civil engineering" in n:
        return (
            f"Covers structural principles, construction materials, surveying, geotechnical basics, and civil infrastructure site practices.",
            ["Structural & construction materials fundamentals", "Site surveying & technical drawing interpretation", "Civil works supervision & quality practices"],
            "Technical officers, site engineers-in-training, and civil works personnel.",
            "Supports technical progression in Singapore's civil, structural, and infrastructure development industries."
        )
    if "electrical and electronics" in n:
        return (
            f"Combines electrical power principles with electronic circuits, instrumentation, control systems, and fault diagnostics.",
            ["Electrical circuits & power distribution", "Electronics, sensors & control systems", "Testing, diagnostics & safety compliance"],
            "Electrical/electronics technicians, maintenance specialists, and engineering staff.",
            "Applicable across Singapore's manufacturing, building services, and industrial automation sectors."
        )
    if "electrical engineering" in n:
        return (
            f"Focuses on electrical installation principles, power systems, circuit analysis, switchgear maintenance, and electrical safety.",
            ["Power distribution & circuit analysis", "Electrical installation & maintenance", "Fault finding & workplace electrical safety"],
            "Electrical technicians, site maintenance teams, and technical supervisors.",
            "Supports technical competencies for building electrical systems and industrial power operations in Singapore."
        )
    if "mechanical and electrical" in n or "m&e" in n or "m & e" in n:
        extra = " with emphasis on energy efficiency and building energy management" if "energy" in n else ""
        return (
            f"Integrates mechanical HVAC, plumbing, and electrical building services systems{extra} for commercial and industrial facilities.",
            ["Integrated M&E building systems", "Preventive maintenance & troubleshooting", "Energy efficiency & system optimisation" if "energy" in n else "M&E drawings & site coordination"],
            "M&E technicians, building coordinators, and facilities engineering staff.",
            "Directly relevant to Singapore's built-environment, Green Mark, and commercial building maintenance operations."
        )
    if "mechanical engineering" in n:
        return (
            f"Covers engineering mechanics, thermodynamics, manufacturing processes, CAD interpretation, and mechanical maintenance.",
            ["Engineering mechanics & materials", "Mechanical systems & maintenance practices", "Technical drawing & workshop safety"],
            "Mechanical technicians, plant maintenance staff, and engineering assistants.",
            "Supports roles in precision engineering, industrial manufacturing, and equipment maintenance in Singapore."
        )
    if "marine" in n:
        return (
            f"Addresses marine engineering systems, vessel propulsion basics, auxiliary machinery, hull maintenance, and shipyard technical operations.",
            ["Marine propulsion & auxiliary systems", "Shipyard & vessel maintenance practices", "Marine safety & operational procedures"],
            "Marine technicians, shipyard supervisors, and offshore engineering staff.",
            "Aligned with Singapore's maritime, ship-repair, and offshore marine engineering industry."
        )
    if "facility" in n or "facilities" in n:
        return (
            f"Focuses on building operations, preventive maintenance planning, vendor management, M&E coordination, and workplace safety.",
            ["Building maintenance & asset lifecycle", "Vendor & service contract management", "Workplace safety & operational continuity"],
            "Facilities executives, property officers, and building maintenance supervisors.",
            "Supports operational management across commercial buildings, industrial estates, and residential developments in Singapore."
        )
    if "air conditioning" in n:
        return (
            f"Provides practical knowledge in refrigeration cycles, HVAC installation, airflow balancing, fault diagnosis, and preventive servicing.",
            ["HVAC & refrigeration system principles", "Installation, servicing & fault diagnostics", "Energy-efficient cooling maintenance"],
            "HVAC technicians, air-conditioning service specialists, and maintenance teams.",
            "Supports hands-on technical servicing across Singapore's residential, commercial, and industrial cooling infrastructure."
        )
    if "care giving" in n or "caregiving" in n:
        return (
            f"Prepares learners in person-centred eldercare, daily living assistance, mobility support, basic vital-sign monitoring, and infection control.",
            ["Personal care & mobility assistance", "Basic health monitoring & nutrition support", "Elderly communication & safety practices"],
            "Caregivers, nursing aides, and community care support workers.",
            "Relevant to Singapore's growing eldercare, home-care, and community healthcare support sector."
        )
    if "health care science" in n:
        return (
            f"Covers human anatomy and physiology basics, healthcare ethics, clinical support workflows, patient safety, and infection prevention.",
            ["Anatomy, physiology & health fundamentals", "Patient care support & clinical hygiene", "Healthcare communication & documentation"],
            "Healthcare assistants, clinic coordinators, and allied health support staff.",
            "Supports foundational knowledge for non-licensed healthcare support and clinical administration roles in Singapore."
        )
    if "hospitality" in n or "tourism" in n:
        return (
            f"Focuses on guest service excellence, front-office and F&B operations, service quality management, and international tourism standards.",
            ["Guest relations & service excellence", "Hotel, F&B & front-office operations", "Hospitality supervision & event coordination"],
            "Hospitality executives, customer service leads, and tourism industry staff.",
            "Tailored for Singapore's hospitality, MICE, hotel, and food & beverage service sectors."
        )
    return (
        f"Structured vocational and professional diploma programme covering foundational theory and applied workplace competencies in {category}.",
        ["Core domain concepts & terminology", "Applied workplace problem-solving", "Operational & supervisory readiness"],
        "Working adults and learners seeking structured capability development.",
        "Offered as a private training enquiry through Haditech; confirm exact syllabus and schedule via WhatsApp."
    )

def enrich_mom_course(name, code, domain):
    n = name.lower()
    mom_ref = "Regulated under Singapore Ministry of Manpower (MOM) / WSQ Workplace Safety and Health (WSH) guidelines. Employers can verify WSH training records via <a href='https://www.mom.gov.sg/workplace-safety-and-health/training' target='_blank' rel='noopener noreferrer' style='color:#2455D6;text-decoration:underline;'>MOM WSH Training</a>."
    if "construction sites" in n or "csoc" in code.lower():
        return (
            "Mandatory safety orientation for workers performing manual work on construction sites, covering hazard recognition and safe work procedures.",
            ["Construction site hazard identification", "Personal Protective Equipment (PPE) & safe practices", "Emergency response & WSH responsibilities"],
            "All workers performing manual work in building and engineering construction worksites.",
            f"{mom_ref} Workers with 6 years or less experience renew every 2 years; over 6 years renew every 4 years."
        )
    if "process plant" in n or "opsoc" in code.lower():
        return (
            "Essential safety orientation for workers in oil, petrochemical, chemical, and process plants covering hazardous substances and permit-to-work systems.",
            ["Process plant hazards & chemical safety", "Permit-to-work & lockout/tagout awareness", "Fire prevention & emergency evacuation"],
            "Contractors and workers entering Singapore oil, petrochemical, and process plants.",
            mom_ref
        )
    if "shipyard" in n:
        return (
            "Industry-specific safety instruction for marine and shipyard trades, addressing hot-work, painting, vessel access, and marine hazards.",
            ["Shipyard trade-specific hazard controls", "Fire, explosion & confined space awareness", "Safe work procedures in marine environments"],
            "Marine workers, welders, painters, and general trade personnel in shipyards.",
            mom_ref
        )
    if "metal work" in n or "metalworking" in n:
        return (
            "Equips metalworking personnel with essential safety knowledge on machine guarding, handling sharp materials, noise, and workshop hazards.",
            ["Machine guarding & mechanical hazards", "Material handling & PPE selection", "Workshop emergency & fire response"],
            "Operators, machinists, and workers in metalworking and fabrication factories.",
            mom_ref
        )
    if "confined space" in n and "supervise" in n:
        return (
            "Trains supervisors to assess confined space risks, verify gas testing, enforce entry permits, and oversee rescue readiness.",
            ["Confined space risk assessment & permits", "Atmospheric gas monitoring verification", "Emergency & rescue supervision"],
            "Confined space safety assessors, site supervisors, and project engineers.",
            mom_ref
        )
    if "confined space" in n:
        return (
            "Prepares entrants and attendants to work safely inside manholes, tanks, and enclosed spaces, including atmospheric hazards and rescue protocols.",
            ["Confined space hazards & atmospheric testing", "Entry permit compliance & attendant duties", "Emergency rescue & breathing apparatus awareness"],
            "Workers and attendants performing duties in confined spaces.",
            mom_ref
        )
    if "formwork" in n and "supervise" in n:
        return (
            "Equips supervisors to inspect formwork structures, verify design compliance, and prevent collapse hazards during concrete casting.",
            ["Formwork inspection & structural stability", "Safe erection & dismantling supervision", "WSH legal duties for formwork works"],
            "Site supervisors, foremen, and WSH coordinators overseeing formwork.",
            mom_ref
        )
    if "formwork" in n:
        return (
            "Covers safe erection, alteration, and dismantling of formwork systems, fall prevention, and material handling on construction sites.",
            ["Safe formwork assembly & dismantling", "Fall protection & edge barricades", "Hazard spotting during concreting"],
            "Construction workers involved in formwork installation and stripping.",
            mom_ref
        )
    if "work at height" in n and "manage" in n:
        return (
            "Designed for managers and supervisors to establish Fall Prevention Plans, evaluate height risks, and audit height-work controls.",
            ["Developing Fall Prevention Plans (FPP)", "Hierarchy of fall-arrest & restraint controls", "Inspecting anchors, lifelines & permits"],
            "Managers, WSH officers, and supervisors overseeing work at height.",
            mom_ref
        )
    if "work at height" in n:
        return (
            "Practical training on fall hazards, proper harness fitting, lanyard anchorage, and safe ladder/platform usage when working at height.",
            ["Fall hazard assessment at height", "Harness inspection & anchor selection", "Emergency suspension trauma awareness"],
            "Workers performing tasks at height across construction, maintenance, and logistics.",
            mom_ref
        )
    if "scaffold" in n and "supervise" in n:
        return (
            "Trains scaffold supervisors to plan scaffold layouts, inspect structural integrity, and authorise safe scaffold use before handover.",
            ["Scaffold design & load verification", "Inspection tagging & defect identification", "Supervising safe erection & dismantling"],
            "Scaffold supervisors, site engineers, and WSH personnel.",
            mom_ref
        )
    if "scaffold" in n:
        return (
            "Hands-on competencies for metal scaffold erectors covering tube-and-coupler or modular systems, bracing, ties, and fall protection.",
            ["Metal scaffold erection & dismantling", "Bracing, tie-ins & foundation checks", "Safe handling of scaffold components"],
            "Scaffold erectors working on construction and industrial sites.",
            mom_ref
        )
    if "lifting" in n or "rigger" in n:
        return (
            "Covers safe slinging, load weight estimation, crane hand signals, lifting gear inspection, and coordination during mechanical lifting operations.",
            ["Rigging gear inspection & sling angles", "Standard crane hand & radio signals", "Lifting plan & exclusion zone control"],
            "Riggers, signalmen, and lifting supervisors on worksites and yards.",
            mom_ref
        )
    if "recertification" in n:
        return (
            "Refresher assessment and safety update required to renew existing MOM-recognised worker safety orientation certification.",
            ["Updated WSH regulations & incident lessons", "Hazard control & PPE refresher", "Competency assessment for card renewal"],
            "Existing certified workers due for MOM safety orientation recertification.",
            mom_ref
        )
    if "bcss" in code.lower() or "construction industry" in n:
        return (
            "Supervisory WSH qualification (WSQ Supervise Construction Work for WSH) enabling supervisors to manage site risks and enforce safety compliance.",
            ["Construction WSH risk management", "Site safety inspections & permit control", "Incident investigation & toolbox briefings"],
            "Site supervisors, foremen, site engineers, and WSH coordinators.",
            f"{mom_ref} Graduates are generally exempted from the basic worker CSOC for construction."
        )
    if "swshpp" in code.lower() or "chemical, process" in n:
        return (
            "Supervisory safety management for chemical, process, pharmaceutical, and laboratory environments covering hazardous materials and process risks.",
            ["Process hazard & chemical risk management", "Permit-to-work & emergency planning", "Laboratory & plant safety compliance"],
            "Supervisors, engineers, and safety coordinators in process and lab industries.",
            mom_ref
        )
    if "forklift" in n or "scissor lift" in n:
        return (
            "Equipment-specific operator safety training covering pre-operation checks, load stability, blind-spot navigation, and safe manoeuvring.",
            ["Pre-use inspection & stability triangle", "Safe load handling & elevation control", "Pedestrian awareness & emergency lowering"],
            "Warehouse operators, logistics staff, and construction equipment users.",
            mom_ref
        )
    return (
        f"Singapore workplace safety and health training in {domain}, focusing on hazard identification, safe work procedures, and regulatory compliance.",
        ["Workplace hazard identification", "Safe work procedures & PPE", "Regulatory compliance & emergency readiness"],
        "Industry workers, operators, and site supervisors.",
        mom_ref
    )

def build_courses():
    cards_html = ""

    for c in ACADEMIC:
        cid = c.get("id", 0)
        name = c.get("name", "")
        cat = c.get("category", "Academic")
        overview, skills, audience, context = enrich_academic_course(name, cat)
        wa_msg = f"Hello Haditech Team, I would like to enquire about the {name}. Could you please provide the programme details, eligibility and enrolment information?"
        wa_url = wa_link(wa_msg)
        highlights_li = "".join(f"<li>{html.escape(s)}</li>" for s in skills[:3])
        skills_attr = html.escape("|".join(skills))
        keywords = html.escape(f"{name} {cat} {' '.join(skills)} {audience}")

        cards_html += f"""
        <div class="course-card" data-category="academic" data-keywords="{keywords}"
             data-title="{html.escape(name)}"
             data-badge="Academic Diploma &bull; {html.escape(cat)}"
             data-meta="Field: {html.escape(cat)} &bull; Programme #{cid:02d}"
             data-overview="{html.escape(overview)}"
             data-skills="{skills_attr}"
             data-audience="{html.escape(audience)}"
             data-context="{html.escape(context)}"
             data-wa="{wa_url}">
          <div>
            <span class="section-badge" style="font-size:0.68rem;padding:4px 10px;margin-bottom:10px;">Academic Diploma</span>
            <h3 style="font-family:var(--font-serif);font-size:1.08rem;color:var(--color-deep-navy);margin-bottom:6px;line-height:1.35;">{html.escape(name)}</h3>
            <div style="font-size:0.78rem;font-weight:600;color:var(--color-primary);margin-bottom:10px;">{html.escape(cat)} &bull; Programme #{cid:02d}</div>
            <p style="font-size:0.86rem;color:var(--color-secondary-text);line-height:1.55;margin-bottom:8px;">{html.escape(overview)}</p>
            <ul class="course-highlights">{highlights_li}</ul>
            <div style="font-size:0.78rem;color:var(--color-secondary-text);margin-bottom:12px;"><strong>Audience:</strong> {html.escape(audience)}</div>
          </div>
          <div class="course-actions-row">
            <button type="button" class="btn btn-outline-royal btn-details btn-course-details">View Details</button>
            <a href="{wa_url}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta">{WA_SVG}<span>WhatsApp</span></a>
          </div>
        </div>"""

    for m in MOM:
        mid = m.get("id", 0)
        name = m.get("name", "")
        code = m.get("code", "")
        domain = m.get("domain", "Safety Certification")
        display = f"{name} ({code})" if code else name
        overview, skills, audience, context = enrich_mom_course(name, code, domain)
        wa_msg = f"Hello Haditech Team, I would like to enquire about the {display}. Could you please provide the programme details, eligibility and enrolment information?"
        wa_url = wa_link(wa_msg)
        highlights_li = "".join(f"<li>{html.escape(s)}</li>" for s in skills[:3])
        skills_attr = html.escape("|".join(skills))
        keywords = html.escape(f"{display} {domain} MOM WSH safety {' '.join(skills)} {audience}")

        cards_html += f"""
        <div class="course-card" data-category="mom" data-keywords="{keywords}"
             data-title="{html.escape(display)}"
             data-badge="Singapore MOM Safety &bull; {html.escape(domain)}"
             data-meta="Domain: {html.escape(domain)} &bull; MOM Safety #{mid:02d}"
             data-overview="{html.escape(overview)}"
             data-skills="{skills_attr}"
             data-audience="{html.escape(audience)}"
             data-context="{html.escape(context)}"
             data-wa="{wa_url}">
          <div>
            <span class="section-badge" style="font-size:0.68rem;padding:4px 10px;margin-bottom:10px;background:#FEF3C7;color:#B45309;border-color:#FDE68A;">MOM Safety Course</span>
            <h3 style="font-family:var(--font-serif);font-size:1.08rem;color:var(--color-deep-navy);margin-bottom:6px;line-height:1.35;">{html.escape(display)}</h3>
            <div style="font-size:0.78rem;font-weight:600;color:#B45309;margin-bottom:10px;">{html.escape(domain)} &bull; Singapore MOM #{mid:02d}</div>
            <p style="font-size:0.86rem;color:var(--color-secondary-text);line-height:1.55;margin-bottom:8px;">{html.escape(overview)}</p>
            <ul class="course-highlights">{highlights_li}</ul>
            <div style="font-size:0.78rem;color:var(--color-secondary-text);margin-bottom:12px;"><strong>Audience:</strong> {html.escape(audience)}</div>
          </div>
          <div class="course-actions-row">
            <button type="button" class="btn btn-outline-royal btn-details btn-course-details">View Details</button>
            <a href="{wa_url}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta">{WA_SVG}<span>WhatsApp</span></a>
          </div>
        </div>"""

    content = f"""{head("Academic Diplomas & Singapore MOM Safety Courses", "Browse 47 Academic Diplomas and 24 Singapore MOM Workplace Safety courses offered through Haditech Pte Ltd.")}
{navbar("courses")}
{subpage_hero("ACADEMIC DIPLOMAS &bull; SINGAPORE MOM SAFETY CERTIFICATIONS", "Training Programmes &amp; Courses", "Explore 47 academic diploma programmes and 24 Ministry of Manpower workplace safety and health certifications. View syllabus highlights and enquire directly via WhatsApp.", "courses")}

  <section class="section bg-light-blue" id="course-directory">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:36px;">
        <span class="section-badge">INTERACTIVE DIRECTORY &bull; 71 PROGRAMMES</span>
        <h2 class="section-title">Explore Courses &amp; Certifications</h2>
        <p class="section-lead" style="margin:0 auto;">Filter by category or search by title, skill, or safety code to review programme highlights and enquire directly.</p>
      </div>

      <!-- Filter Bar -->
      <div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-bottom:24px;">
        <button type="button" class="course-filter-btn active" data-category="all">All Programmes (71)</button>
        <button type="button" class="course-filter-btn" data-category="academic">Academic Diplomas (47)</button>
        <button type="button" class="course-filter-btn" data-category="mom">Singapore MOM Safety (24)</button>
      </div>

      <!-- Search Box -->
      <div style="max-width:560px;margin:0 auto 20px;position:relative;">
        <span style="position:absolute;left:18px;top:50%;transform:translateY(-50%);color:#68738A;">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        </span>
        <input type="text" id="courseSearchInput" placeholder="Search by course title, field, skill, or code (e.g. CSOC, Civil, Logistics)..." aria-label="Search courses" style="width:100%;padding:14px 20px 14px 46px;border-radius:9999px;border:1px solid #CBD5E1;background:#FFFFFF;font-size:15px;outline:none;box-shadow:0 4px 16px rgba(11,27,69,.05);font-family:var(--font-sans);">
      </div>

      <div style="text-align:center;margin-bottom:32px;">
        <span id="courseResultCount" class="tabular-nums" style="font-size:14px;font-weight:700;color:var(--color-deep-navy);">71 programmes found</span>
      </div>

      <!-- Course Cards Grid -->
      <div class="card-grid-3" id="courseGrid" style="grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:24px;">
        {cards_html}
      </div>

      <div style="margin-top:40px;text-align:center;font-size:0.84rem;color:var(--color-secondary-text);max-width:780px;margin-left:auto;margin-right:auto;line-height:1.6;">
        <strong>Programme Note:</strong> Course durations, entry criteria, schedules, and applicable Singapore WSH / SkillsFuture eligibility are confirmed directly during enquiry. Official Singapore WSH training records can be verified via <a href="https://www.mom.gov.sg/workplace-safety-and-health/training" target="_blank" rel="noopener noreferrer" style="color:var(--color-primary);text-decoration:underline;">MOM Singapore</a> and <a href="https://www.myskillsfuture.gov.sg" target="_blank" rel="noopener noreferrer" style="color:var(--color-primary);text-decoration:underline;">MySkillsFuture</a>.
      </div>
    </div>
  </section>

  <!-- COURSE DETAIL MODAL -->
  <div class="course-modal-backdrop" id="courseDetailModal" role="dialog" aria-modal="true" aria-labelledby="modalCourseTitle">
    <div class="course-modal-box">
      <button type="button" class="course-modal-close" aria-label="Close programme details">&times;</button>
      <span class="section-badge" id="modalCourseBadge" style="margin-bottom:12px;">Programme</span>
      <h2 id="modalCourseTitle" style="font-family:var(--font-serif);font-size:1.55rem;color:var(--color-deep-navy);margin-bottom:6px;"></h2>
      <div id="modalCourseMeta" class="tabular-nums" style="font-size:0.84rem;font-weight:600;color:var(--color-primary);margin-bottom:18px;"></div>
      <p id="modalCourseOverview" style="font-size:0.98rem;color:var(--color-main-text);line-height:1.7;margin-bottom:18px;"></p>

      <div style="background:var(--color-light-blue);border-radius:var(--radius-md);padding:18px 20px;margin-bottom:18px;">
        <div style="font-size:0.78rem;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;color:var(--color-deep-navy);margin-bottom:8px;">Key Learning Areas</div>
        <ul id="modalCourseSkills" class="course-highlights" style="margin:0;"></ul>
      </div>

      <div style="font-size:0.9rem;color:var(--color-main-text);margin-bottom:10px;">
        <strong>Intended Audience:</strong> <span id="modalCourseAudience" style="color:var(--color-secondary-text);"></span>
      </div>
      <div style="font-size:0.86rem;color:var(--color-secondary-text);line-height:1.6;margin-bottom:24px;">
        <strong>Singapore Industry Context:</strong> <span id="modalCourseContext"></span>
      </div>

      <div style="display:flex;gap:12px;flex-wrap:wrap;">
        <a id="modalCourseWaBtn" href="{WA_BASE}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta" style="flex:1;justify-content:center;">
          {WA_SVG}<span>Enquire via WhatsApp</span>
        </a>
        <a href="contact.html" class="btn btn-outline-royal" style="flex:1;">Online Enquiry Form</a>
      </div>
    </div>
  </div>

{footer()}"""
    with open(os.path.join(TARGET, "courses.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built courses.html (71 enriched programmes + modal)")

# ============================================================
# 5. INDUSTRIES PAGE (industries.html)
# ============================================================
def build_industries():
    sectors = [
        {
            "badge": "Sector 01",
            "title": "Small &amp; Medium-Sized Businesses (SMEs)",
            "img": "industry-sme.jpg",
            "alt": "Small and medium business team collaborating in Singapore",
            "desc": "Practical digital and operational solutions helping SMEs streamline workflows, strengthen online visibility, and improve business efficiency aligned with available resources.",
            "service": "Business Management Consultancy"
        },
        {
            "badge": "Sector 02",
            "title": "Startups &amp; Entrepreneurs",
            "img": "industry-startup.jpg",
            "alt": "Startup founders planning business strategy and branding",
            "desc": "Business foundations, digital readiness, corporate web infrastructure, and brand positioning to establish early market presence and capture growth opportunities.",
            "service": "Digital Marketing & Advertising"
        },
        {
            "badge": "Sector 03",
            "title": "Corporate &amp; Professional Services",
            "img": "industry-corporate.jpg",
            "alt": "Corporate executives in a modern consulting meeting",
            "desc": "Technology adoption, organisational process optimisation, business consulting, and digital transformation aligned with corporate governance and client authority.",
            "service": "IT & Digital Solutions"
        },
        {
            "badge": "Sector 04",
            "title": "Retail &amp; Trading Businesses",
            "img": "industry-retail.jpg",
            "alt": "Commercial retail, trading, and warehouse logistics operations",
            "desc": "Digital visibility, modern business web solutions, and workflow improvement to connect commercial offerings effectively and boost operational efficiency.",
            "service": "Multiple Services / General Enquiry"
        },
    ]

    cards = ""
    for s in sectors:
        href = f"contact.html?service={urllib.parse.quote(s['service'])}"
        cards += f"""
        <div class="industry-card">
          <div class="industry-card-media">
            <img src="assets/images/{s['img']}" alt="{s['alt']}">
          </div>
          <span class="section-badge tabular-nums" style="font-size:0.7rem;padding:4px 12px;align-self:flex-start;margin-bottom:12px;">{s['badge']}</span>
          <h3 class="feature-card-title" style="font-size:1.15rem;margin-bottom:10px;">{s['title']}</h3>
          <p class="feature-card-desc" style="font-size:0.9rem;margin-bottom:18px;">{s['desc']}</p>
          <div class="feature-card-footer">
            <a href="{href}" class="btn-card-action">Discuss Solutions &rarr;</a>
          </div>
        </div>"""

    content = f"""{head("Industries & Solutions", "Haditech Pte Ltd serves SMEs, Startups, Corporate firms, and Retail & Trading businesses in Singapore.")}
{navbar("industries")}
{subpage_hero("TARGET SECTORS &bull; TAILORED ADVISORY", "Industries &amp; Solutions", "Sector-specific digital capabilities and business advisory designed for organisations navigating the Singapore marketplace.", "industries")}

  <!-- WHO WE SUPPORT (4 real industry photographs) -->
  <section class="section bg-white">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">SECTORS WE SERVE</span>
        <h2 class="section-title">Who We Support</h2>
        <p class="section-lead" style="margin:0 auto;">Every industry encounters distinct operational constraints. We adapt our solutions to fit your commercial landscape and regulatory environment.</p>
      </div>
      <div class="card-grid-4" style="gap:24px;">
        {cards}
      </div>
    </div>
  </section>

  <!-- BUILT FOR SINGAPORE'S COMPETITIVE MARKET (Solid royal blue VALUE CREATION badge + Singapore skyline photo) -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="split-layout split-reverse" style="margin-bottom:0;align-items:center;">
        <div class="split-visual">
          <div class="split-image-frame" style="min-height:380px;aspect-ratio:4/3;">
            <img src="assets/images/singapore-market.jpg" alt="Singapore central business district and modern corporate environment" style="object-position:center center;">
          </div>
        </div>
        <div class="split-text">
          <span class="badge-solid-royal" style="align-self:flex-start;">VALUE CREATION</span>
          <h2 class="section-title">Built for Singapore&apos;s Competitive Market</h2>
          <div style="width:40px;height:3px;background:var(--color-primary);border-radius:2px;margin:16px 0 22px;"></div>
          <p style="font-size:1.05rem;color:var(--color-main-text);margin-bottom:16px;line-height:1.75;">
            Operating successfully in Singapore requires agility, technological adaptability, and alignment with statutory benchmarks across each sector.
          </p>
          <p style="color:var(--color-secondary-text);margin-bottom:26px;line-height:1.75;">
            Haditech bridges the gap between high-level business strategy and on-the-ground digital execution, ensuring investments in marketing, technology, and staff capability deliver practical operational returns.
          </p>
          <div style="display:flex;gap:14px;flex-wrap:wrap;">
            <a href="contact.html" class="btn btn-royal">Book a Strategy Session &rarr;</a>
            <a href="{wa_link('Hi Haditech, I would like to discuss business solutions for our company')}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta">{WA_SVG}<span>WhatsApp Us</span></a>
          </div>
        </div>
      </div>
    </div>
  </section>

{footer()}"""
    with open(os.path.join(TARGET, "industries.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built industries.html")

# ============================================================
# 6. CONTACT PAGE (contact.html)
# ============================================================
def build_contact():
    content = f"""{head("Contact Us & Singapore Office", "Get in touch with Haditech Pte Ltd in Singapore via WhatsApp +65 97301013 or our online enquiry form.")}
{navbar("contact")}
{subpage_hero("CONNECT &bull; CONSULT &bull; COLLABORATE", "Contact &amp; Plan Your Engagement", "We would be glad to discuss your business requirements. Reach out directly via WhatsApp or complete the online enquiry form below.", "contact")}

  <section class="section bg-white">
    <div class="container">
      <div class="card-grid-2" style="gap:52px;align-items:start;">

        <!-- LEFT COLUMN: Contact Info Cards -->
        <div>
          <span class="section-badge" style="margin-bottom:14px;">DIRECT COMMUNICATION</span>
          <h2 class="section-title" style="margin-bottom:10px;">Get in Touch</h2>
          <p style="color:var(--color-secondary-text);font-size:1rem;line-height:1.7;margin-bottom:28px;">
            Our advisory team is available to speak with you, discuss your business requirements, and provide consultancy guidance.
          </p>

          <div style="display:flex;flex-direction:column;gap:16px;margin-bottom:24px;">
            <!-- Card 1: Direct Line & WhatsApp -->
            <div class="contact-info-card whatsapp-accent">
              <div class="contact-icon-circle whatsapp">{WA_SVG}</div>
              <div>
                <div class="contact-card-label">Direct Line &amp; WhatsApp</div>
                <div class="contact-card-value">
                  <a href="tel:+6597301013" style="color:var(--color-deep-navy);font-weight:700;">+65 97301013</a>
                </div>
                <div class="contact-card-meta" style="color:#15803D;font-weight:600;">Available on WhatsApp &bull; Prompt Business Response</div>
              </div>
            </div>

            <!-- Card 2: Business Enquiries & Support -->
            <div class="contact-info-card">
              <div class="contact-icon-circle">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg>
              </div>
              <div>
                <div class="contact-card-label">Business Enquiries &amp; Support</div>
                <div class="contact-card-value">Haditech Pte Ltd Singapore</div>
                <div class="contact-card-meta">Official Website: <a href="https://haditechgroup.com" target="_blank" rel="noopener noreferrer" style="color:var(--color-primary);font-weight:600;">haditechgroup.com</a></div>
              </div>
            </div>

            <!-- Card 3: Singapore Office -->
            <div class="contact-info-card">
              <div class="contact-icon-circle">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>
              </div>
              <div>
                <div class="contact-card-label">Singapore Office</div>
                <div class="contact-card-value">5037 Ang Mo Kio Industrial Park 2, #01-391, Singapore 569540</div>
                <div class="contact-card-meta">{CLOCK_SVG} Operating Hours: Mon &ndash; Fri, 9:00 am &ndash; 6:00 pm (SGT)</div>
              </div>
            </div>
          </div>

          <a href="{WA_BASE}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta" style="font-size:0.98rem;padding:13px 24px;">
            {WA_SVG}<span>Chat on WhatsApp Now</span>
          </a>
        </div>

        <!-- RIGHT COLUMN: Online Enquiry Form -->
        <div class="feature-card" style="padding:36px;">
          <span class="section-badge" style="align-self:flex-start;margin-bottom:14px;">ONLINE ENQUIRY</span>
          <h3 style="font-family:var(--font-serif);font-size:1.6rem;color:var(--color-deep-navy);margin-bottom:8px;">Send an Enquiry</h3>
          <p style="color:var(--color-secondary-text);font-size:0.94rem;line-height:1.65;margin-bottom:24px;">
            Complete your requirements below and submit directly to our Singapore advisory team via WhatsApp.
          </p>

          <form id="haditechContactForm" novalidate>
            <div class="card-grid-2" style="gap:16px;margin-bottom:16px;">
              <div>
                <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Full Name *</label>
                <input type="text" name="name" required placeholder="Your full name" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;font-family:var(--font-sans);">
              </div>
              <div>
                <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Company Name</label>
                <input type="text" name="company" placeholder="Company Pte Ltd" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;font-family:var(--font-sans);">
              </div>
            </div>
            <div class="card-grid-2" style="gap:16px;margin-bottom:16px;">
              <div>
                <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Email Address *</label>
                <input type="email" name="email" required placeholder="name@company.com" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;font-family:var(--font-sans);">
              </div>
              <div>
                <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Phone / WhatsApp</label>
                <input type="tel" name="phone" placeholder="+65 ..." style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;font-family:var(--font-sans);">
              </div>
            </div>
            <div class="card-grid-2" style="gap:16px;margin-bottom:16px;">
              <div>
                <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Service of Interest</label>
                <select name="service" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;background:#fff;font-family:var(--font-sans);">
                  <option value="Digital Marketing & Advertising">Digital Marketing &amp; Advertising</option>
                  <option value="Business Management Consultancy">Business Management Consultancy</option>
                  <option value="IT & Digital Solutions">IT &amp; Digital Solutions</option>
                  <option value="Academic Diploma Programmes">Academic Diploma Programmes</option>
                  <option value="Singapore MOM Safety Courses">Singapore MOM Safety Courses</option>
                  <option value="Multiple Services / General Enquiry">Multiple Services / General Enquiry</option>
                </select>
              </div>
              <div>
                <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Enquiry Category</label>
                <select name="inquiry_type" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;background:#fff;font-family:var(--font-sans);">
                  <option>New Client Enquiry</option>
                  <option>Course Enrolment</option>
                  <option>Corporate Training</option>
                  <option>Existing Client Support</option>
                  <option>Partnership / Collaboration</option>
                </select>
              </div>
            </div>
            <div style="margin-bottom:22px;">
              <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Message / Business Requirements *</label>
              <textarea name="message" rows="4" required placeholder="Share your business objectives, project timeline, or course questions..." style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;resize:vertical;font-family:var(--font-sans);"></textarea>
            </div>
            <button type="submit" class="btn btn-royal" style="width:100%;padding:14px;font-size:15px;">
              Submit Enquiry via WhatsApp &rarr;
            </button>
            <div class="tabular-nums" style="text-align:center;margin-top:12px;font-size:13px;color:var(--color-secondary-text);">
              Direct Line: <a href="tel:+6597301013" style="color:var(--color-primary);font-weight:700;">+65 97301013</a>
            </div>
            <div id="formStatusMsg"></div>
          </form>
        </div>

      </div>
    </div>
  </section>

{footer()}"""
    with open(os.path.join(TARGET, "contact.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built contact.html")

if __name__ == "__main__":
    build_index()
    build_about()
    build_services()
    build_courses()
    build_industries()
    build_contact()
    print("ALL 6 PAGES GENERATED SUCCESSFULLY!")
