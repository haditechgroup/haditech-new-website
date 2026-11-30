"""
build_all_pages.py
Generates about.html, services.html, courses.html, industries.html, contact.html
using the exact same HTML class structure as the Church Website redesign.
"""
import os, json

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
</head>
<body>"""

def navbar(active):
    pages = [
        ("index.html", "Home", active=="home"),
        ("about.html", "About Us", active=="about"),
        ("services.html", "Our Services", active=="services"),
        ("courses.html", "Courses", active=="courses"),
        ("industries.html", "Industries", active=="industries"),
        ("contact.html", "Contact", active=="contact"),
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
        <img src="assets/images/haditech-icon.png?v=20261130" alt="Haditech" class="brand-logo-img">
        <div class="brand-titles">
          <span class="brand-primary">Haditech</span>
          <span class="brand-secondary">Pte Ltd &mdash; Singapore</span>
        </div>
      </a>
      <nav class="nav-menu" aria-label="Main navigation">
{links}      </nav>
      <div class="nav-cta"><a href="contact.html" class="btn btn-sm">Get in Touch</a></div>
      <button class="nav-mobile-toggle" id="mobile-toggle" aria-label="Open menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>"""

def subpage_hero(tag, title, lead, pid):
    return f"""  <!-- SUBPAGE HERO — royal blue radial gradient identical to reference Events/Contact pages -->
  <section class="hero-subpage" id="hero-{pid}">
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
            <img src="assets/images/haditech-icon.png?v=20261130" alt="Haditech" class="footer-logo">
            <div>
              <div style="font-family:var(--font-serif);font-size:1.1rem;font-weight:700;color:#fff;">Haditech</div>
              <div style="font-size:0.72rem;text-transform:uppercase;letter-spacing:0.06em;color:rgba(255,255,255,0.6);">Pte Ltd Singapore</div>
            </div>
          </div>
          <p class="footer-about-text">Singapore-incorporated business management consultancy providing digital marketing, IT solutions, and professional training programmes.</p>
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
            <div class="footer-contact-entry"><span class="icon">{PHONE_SVG}</span><div><a href="tel:+6597301013" style="color:inherit;">+65 97301013</a></div></div>
            <div class="footer-contact-entry"><span class="icon">{CLOCK_SVG}</span><div>Mon &ndash; Fri &bull; 9 am &ndash; 6 pm SGT</div></div>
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
        <div><a href="about.html">About</a> &bull; <a href="services.html">Services</a> &bull; <a href="courses.html">Courses</a> &bull; <a href="contact.html">Contact</a></div>
      </div>
    </div>
  </footer>
  <script src="js/main.js"></script>
</body>
</html>"""

# ============================================================
# ABOUT PAGE
# ============================================================
def build_about():
    content = f"""{head("About Us & Corporate Profile","Haditech Pte Ltd Singapore — our mission, vision, corporate values and 3-step engagement approach.")}
{navbar("about")}
{subpage_hero("CORPORATE PROFILE &bull; SINGAPORE ENTERPRISE","About Haditech Pte Ltd","A Singapore-incorporated consultancy delivering practical business advisory, digital acceleration, and workforce capability programmes.","about")}

  <!-- CORPORATE OVERVIEW SPLIT -->
  <section class="section bg-white">
    <div class="container">
      <div class="split-layout">
        <div class="split-text">
          <span class="section-badge">YOUR TRUSTED PARTNER</span>
          <h2 class="section-title">Your Vision, Our Solutions</h2>
          <div style="width:40px;height:3px;background:var(--color-primary);border-radius:2px;margin:16px 0 24px;"></div>
          <p style="font-size:1.05rem;color:var(--color-main-text);margin-bottom:16px;line-height:1.75;">
            Haditech Pte Ltd is a business management and technology consultancy incorporated in Singapore. We specialise in empowering organisations to navigate digital disruption, streamline internal operations, and unlock new commercial opportunities.
          </p>
          <p style="color:var(--color-secondary-text);margin-bottom:16px;line-height:1.75;">
            Our multidisciplinary capabilities span digital marketing, web infrastructure, strategic management advisory, and an extensive portfolio of academic diplomas and Ministry of Manpower (MOM) safety certifications.
          </p>
          <p style="color:var(--color-secondary-text);margin-bottom:28px;line-height:1.75;">
            By combining deep commercial insight with technological execution, we assist clients from emerging startups to established corporate enterprises in achieving sustainable momentum.
          </p>
          <a href="services.html" class="btn btn-royal">Explore Our Services &rarr;</a>
        </div>
        <div class="split-visual">
          <div class="split-image-frame">
            <img src="assets/images/about-office.jpg" alt="Haditech Singapore Team Meeting">
          </div>
          <div class="split-badge-overlay">
            <div style="font-family:var(--font-serif);font-size:1rem;font-weight:700;color:#fff;margin-bottom:6px;">Singapore Corporate Registration</div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
              <span style="background:rgba(255,255,255,0.15);color:#fff;padding:3px 10px;border-radius:6px;font-size:12px;">{PIN_SVG} Singapore</span>
              <span style="background:rgba(255,255,255,0.15);color:#fff;padding:3px 10px;border-radius:6px;font-size:12px;">+65 97301013</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- MISSION & VISION -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">GUIDING PURPOSE</span>
        <h2 class="section-title">Mission &amp; Vision</h2>
      </div>
      <div class="card-grid-2" style="max-width:960px;margin:0 auto;gap:32px;">
        <div class="feature-card" style="padding:36px;">
          <span class="section-badge" style="margin-bottom:16px;">Corporate Mission</span>
          <h3 style="font-family:var(--font-serif);font-size:1.6rem;color:var(--color-deep-navy);margin-bottom:16px;">Our Mission</h3>
          <p style="color:var(--color-secondary-text);font-size:1.05rem;line-height:1.75;margin:0;">
            To provide practical business and digital solutions that support our clients&apos; growth, operational efficiency and long-term development.
          </p>
        </div>
        <div class="feature-card" style="padding:36px;border-color:var(--color-primary);box-shadow:var(--shadow-hover);">
          <span class="section-badge" style="background:var(--color-primary);color:#fff;border-color:var(--color-primary);margin-bottom:16px;">Strategic Vision</span>
          <h3 style="font-family:var(--font-serif);font-size:1.6rem;color:var(--color-deep-navy);margin-bottom:16px;">Our Vision</h3>
          <p style="color:var(--color-secondary-text);font-size:1.05rem;line-height:1.75;margin:0;">
            To be a trusted business partner for organisations seeking to improve their operations, strengthen their digital presence and embrace new business opportunities.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- CORE VALUES — 4 cards matching reference ministries grid -->
  <section class="section bg-white">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">WHAT DRIVES US</span>
        <h2 class="section-title">Our Core Principles</h2>
        <p class="section-lead" style="margin:0 auto;">The foundational principles underpinning our client partnerships, professional advisory, and daily conduct.</p>
      </div>
      <div class="card-grid-3" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:28px;">
        <div class="feature-card">
          <div style="width:48px;height:48px;border-radius:12px;background:var(--color-light-blue);color:var(--color-primary);display:flex;align-items:center;justify-content:center;margin-bottom:20px;font-weight:700;font-size:0.85rem;font-family:var(--font-sans);">01</div>
          <h3 class="feature-card-title">Client Focus</h3>
          <p class="feature-card-desc">Understanding business requirements deeply before recommending solutions that precisely align with each client&apos;s strategic objectives.</p>
          <div class="feature-card-footer"><span style="font-size:0.82rem;color:var(--color-secondary-text);">Client-Centred Advisory</span></div>
        </div>
        <div class="feature-card">
          <div style="width:48px;height:48px;border-radius:12px;background:var(--color-light-blue);color:var(--color-primary);display:flex;align-items:center;justify-content:center;margin-bottom:20px;font-weight:700;font-size:0.85rem;font-family:var(--font-sans);">02</div>
          <h3 class="feature-card-title">Innovation</h3>
          <p class="feature-card-desc">Actively exploring relevant digital tools, progressive methods, and emerging opportunities that deliver measurable momentum to business growth.</p>
          <div class="feature-card-footer"><span style="font-size:0.82rem;color:var(--color-secondary-text);">Digital Acceleration</span></div>
        </div>
        <div class="feature-card">
          <div style="width:48px;height:48px;border-radius:12px;background:var(--color-light-blue);color:var(--color-primary);display:flex;align-items:center;justify-content:center;margin-bottom:20px;font-weight:700;font-size:0.85rem;font-family:var(--font-sans);">03</div>
          <h3 class="feature-card-title">Integrity</h3>
          <p class="feature-card-desc">Maintaining clear communication, ethical professional conduct, and open working relationships at every step of collaboration.</p>
          <div class="feature-card-footer"><span style="font-size:0.82rem;color:var(--color-secondary-text);">Transparent Partnership</span></div>
        </div>
        <div class="feature-card">
          <div style="width:48px;height:48px;border-radius:12px;background:var(--color-light-blue);color:var(--color-primary);display:flex;align-items:center;justify-content:center;margin-bottom:20px;font-weight:700;font-size:0.85rem;font-family:var(--font-sans);">04</div>
          <h3 class="feature-card-title">Continuous Improvement</h3>
          <p class="feature-card-desc">Encouraging sustained, practical refinements in business processes, operational efficiency, and digital capabilities over time.</p>
          <div class="feature-card-footer"><span style="font-size:0.82rem;color:var(--color-secondary-text);">Ongoing Optimisation</span></div>
        </div>
      </div>
    </div>
  </section>

  <!-- 3-STEP APPROACH — matches reference's approach section -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">OUR METHODOLOGY</span>
        <h2 class="section-title">3-Step Engagement Approach</h2>
        <p class="section-lead" style="margin:0 auto;">A straightforward consulting framework ensuring your objectives translate into practical, measurable outcomes.</p>
      </div>
      <div class="card-grid-3">
        <div class="feature-card" style="text-align:center;padding:36px 28px;">
          <div style="width:60px;height:60px;border-radius:50%;background:var(--color-light-blue);border:2px solid var(--color-primary);color:var(--color-primary);font-size:1.3rem;font-weight:700;font-family:var(--font-serif);display:flex;align-items:center;justify-content:center;margin:0 auto 20px;">01</div>
          <h3 style="font-family:var(--font-serif);font-size:1.3rem;color:var(--color-main-text);margin-bottom:12px;">Understand Your Objectives</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;">Discuss your commercial goals, operational challenges, and business priorities to establish a clear shared understanding.</p>
        </div>
        <div class="feature-card" style="text-align:center;padding:36px 28px;border-color:var(--color-primary);box-shadow:var(--shadow-hover);">
          <div style="width:60px;height:60px;border-radius:50%;background:var(--color-primary);color:#fff;font-size:1.3rem;font-weight:700;font-family:var(--font-serif);display:flex;align-items:center;justify-content:center;margin:0 auto 20px;">02</div>
          <h3 style="font-family:var(--font-serif);font-size:1.3rem;color:var(--color-main-text);margin-bottom:12px;">Identify Opportunities</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;">Explore suitable digital, business, and technology opportunities aligned with your requirements and competitive landscape.</p>
        </div>
        <div class="feature-card" style="text-align:center;padding:36px 28px;">
          <div style="width:60px;height:60px;border-radius:50%;background:var(--color-light-blue);border:2px solid var(--color-primary);color:var(--color-primary);font-size:1.3rem;font-weight:700;font-family:var(--font-serif);display:flex;align-items:center;justify-content:center;margin:0 auto 20px;">03</div>
          <h3 style="font-family:var(--font-serif);font-size:1.3rem;color:var(--color-main-text);margin-bottom:12px;">Recommend Solutions</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;">Identify and deliver relevant services and practical solutions aligned with your needs, priorities, and available resources.</p>
        </div>
      </div>
    </div>
  </section>

{footer()}"""
    with open(os.path.join(TARGET, "about.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built about.html")

# ============================================================
# SERVICES PAGE
# ============================================================
def build_services():
    services = [
        {
            "id":"digital-marketing","img":"service-marketing.jpg","alt":"Digital Marketing",
            "badge":"Pillar 01 &bull; Growth &amp; Visibility","title":"Digital Marketing &amp; Advertising",
            "desc":"Strengthen online visibility and connect with target audiences across digital channels through strategic, data-driven campaigns.",
            "items":["<strong>Search Engine Optimisation (SEO):</strong> On-page, technical, and organic ranking optimisation.","<strong>Social Media Marketing:</strong> Multi-platform brand positioning, content, and audience engagement.","<strong>Online Advertising Campaigns:</strong> Paid advertising &mdash; PPC, Google Ads, display, and remarketing.","<strong>Brand Visibility &amp; Lead Generation:</strong> Conversion strategy, inbound acquisition, and CRO."],
            "cta_text":"Enquire about Digital Marketing","reverse":False
        },
        {
            "id":"business-consultancy","img":"service-consultancy.jpg","alt":"Business Consultancy",
            "badge":"Pillar 02 &bull; Strategy &amp; Process","title":"Business Management Consultancy",
            "desc":"Practical approaches to business planning, operational restructuring, and digital transformation for sustained enterprise growth.",
            "items":["<strong>Business Strategy Support:</strong> Commercial planning, market readiness, and development roadmaps.","<strong>Process &amp; Workflow Improvement:</strong> Removing bottlenecks and streamlining operational throughput.","<strong>Operational Efficiency Recommendations:</strong> Resource utilisation and performance optimisation.","<strong>Business Development Guidance:</strong> Market penetration, expansion strategies, and opportunity assessment.","<strong>Digital Transformation Guidance:</strong> Structured adoption of modern enterprise technology."],
            "cta_text":"Enquire about Consultancy","reverse":True
        },
        {
            "id":"it-solutions","img":"service-it.jpg","alt":"IT & Digital Solutions",
            "badge":"Pillar 03 &bull; Technology &amp; Infrastructure","title":"IT &amp; Digital Solutions",
            "desc":"Practical technology solutions tailored to your operational scale &mdash; bridging manual processes with digital execution.",
            "items":["<strong>Website Design &amp; Development:</strong> Fast, mobile-responsive corporate sites, portals, and landing pages.","<strong>Digital Business Solutions &amp; Tools:</strong> Custom web applications and digital workflow automation.","<strong>IT Support &amp; Technical Services:</strong> System maintenance, troubleshooting, and stability management.","<strong>Technology &amp; Workflow Modernisation:</strong> Modernising legacy documentation and operations."],
            "cta_text":"Enquire about IT Solutions","reverse":False
        },
        {
            "id":"professional-training","img":"hero-digital.jpg","alt":"Professional Training",
            "badge":"Pillar 04 &bull; Human Capital","title":"Professional Training &amp; Safety",
            "desc":"Developing human capital through accredited academic diploma programmes and mandatory Singapore MOM workplace safety certifications.",
            "items":["<strong>Higher &amp; Advanced Diplomas (47 Programmes):</strong> Business, Engineering, IT, Healthcare, and Hospitality.","<strong>MOM Safety Certifications (24 Courses):</strong> CSOC, OPSOC, Confined Space, Work at Height, Scaffolding, Lifting Operations, Forklift.","<strong>Enrolment:</strong> Direct WhatsApp enquiry to +65 97301013."],
            "cta_text":"Browse All Courses","reverse":True
        },
    ]
    service_html = ""
    for i, s in enumerate(services):
        bg = "bg-white" if i % 2 == 0 else "bg-light-blue"
        rev = " split-reverse" if s["reverse"] else ""
        items_html = "".join(f'<li style="display:flex;align-items:flex-start;margin-bottom:10px;color:var(--color-secondary-text);font-size:0.97rem;">{CHECK_SVG}<span>{item}</span></li>' for item in s["items"])
        wa_msg = s["cta_text"].replace(" ","_")
        service_html += f"""
  <section class="section {bg}" id="{s["id"]}">
    <div class="container">
      <div class="split-layout{rev}">
        <div class="split-text">
          <div style="font-family:var(--font-serif);font-size:2.2rem;font-weight:700;color:#CBD5E1;line-height:1;margin-bottom:8px;">{i+1:02d}</div>
          <span class="section-badge">{s["badge"]}</span>
          <h2 class="section-title">{s["title"]}</h2>
          <div style="width:40px;height:3px;background:var(--color-primary);border-radius:2px;margin:16px 0 24px;"></div>
          <p style="font-size:1.05rem;color:var(--color-main-text);margin-bottom:20px;line-height:1.75;">{s["desc"]}</p>
          <ul style="list-style:none;padding:0;margin:0 0 28px;">
            {items_html}
          </ul>
          <div style="display:flex;gap:14px;flex-wrap:wrap;">
            <a href="{WA_BASE}?text=Hi%20Haditech,%20I%20would%20like%20to%20enquire%20about%20{wa_msg}" target="_blank" rel="noopener noreferrer" class="btn btn-royal">{s["cta_text"]} &rarr;</a>
            <a href="contact.html" class="btn" style="background:var(--color-light-blue);color:var(--color-primary);border-color:var(--color-soft-blue);box-shadow:none;">Online Enquiry</a>
          </div>
        </div>
        <div class="split-visual">
          <div class="split-image-frame">
            <img src="assets/images/{s["img"]}" alt="{s["alt"]}">
          </div>
        </div>
      </div>
    </div>
  </section>"""

    content = f"""{head("Our Services & Capabilities","Haditech Pte Ltd services: Digital Marketing, Business Management Consultancy, IT Solutions, and Professional Training in Singapore.")}
{navbar("services")}
{subpage_hero("SOLUTIONS &bull; CONSULTING &bull; EXECUTION","Our Core Business Services","Four integrated service pillars delivering business advisory, digital acceleration, and workforce capability for Singapore enterprises.","services")}
{service_html}
{footer()}"""
    with open(os.path.join(TARGET, "services.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built services.html")

# ============================================================
# COURSES PAGE
# ============================================================
def build_courses():
    academic_cards = ""
    for c in ACADEMIC:
        name = c.get("name","")
        cat = c.get("category","Academic")
        cid = c.get("id",0)
        wa = f"{WA_BASE}?text=Hi%20Haditech,%20I%20want%20to%20enquire%20about:%20{name.replace(' ','%20')}"
        academic_cards += f"""
        <div class="feature-card course-card" data-category="academic" style="padding:22px;">
          <div>
            <span class="section-badge" style="font-size:0.68rem;padding:3px 10px;margin-bottom:10px;background:#EEF4FF;color:#2455D6;border-color:#DCE8FF;">Academic Diploma</span>
            <h4 style="font-family:var(--font-serif);font-size:1.05rem;color:var(--color-deep-navy);margin-bottom:8px;line-height:1.4;">{name}</h4>
            <p style="font-size:0.82rem;color:var(--color-secondary-text);margin-bottom:16px;">{cat} &bull; Programme #{cid:02d}</p>
          </div>
          <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta" style="font-size:0.82rem;padding:9px 14px;">
            {WA_SVG}<span>Enquire via WhatsApp</span>
          </a>
        </div>"""

    mom_cards = ""
    for m in MOM:
        name = m.get("name","")
        code = m.get("code","")
        domain = m.get("domain","Safety")
        mid = m.get("id",0)
        display = f"{name} ({code})" if code else name
        wa = f"{WA_BASE}?text=Hi%20Haditech,%20I%20want%20to%20enquire%20about%20MOM%20Safety%20Course:%20{name.replace(' ','%20')}"
        mom_cards += f"""
        <div class="feature-card course-card" data-category="mom" style="padding:22px;">
          <div>
            <span class="section-badge" style="font-size:0.68rem;padding:3px 10px;margin-bottom:10px;background:#FEF3C7;color:#B45309;border-color:#FDE68A;">MOM Safety Course</span>
            <h4 style="font-family:var(--font-serif);font-size:1.05rem;color:var(--color-deep-navy);margin-bottom:8px;line-height:1.4;">{display}</h4>
            <p style="font-size:0.82rem;color:var(--color-secondary-text);margin-bottom:16px;">{domain} &bull; Singapore MOM #{mid:02d}</p>
          </div>
          <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta" style="font-size:0.82rem;padding:9px 14px;">
            {WA_SVG}<span>Enquire via WhatsApp</span>
          </a>
        </div>"""

    content = f"""{head("Academic Diplomas & Singapore MOM Safety Courses","Browse 47 accredited Academic Diplomas and 24 Singapore MOM Workplace Safety certifications by Haditech Pte Ltd.")}
{navbar("courses")}
{subpage_hero("ACADEMIC DIPLOMAS &bull; SINGAPORE MOM SAFETY CERTIFICATIONS","Training Programmes &amp; Courses","47 accredited academic diploma programmes and 24 Ministry of Manpower workplace safety and health certifications. Enquire directly via WhatsApp.","courses")}

  <section class="section bg-white" id="course-directory">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:36px;">
        <span class="section-badge">INTERACTIVE DIRECTORY &bull; 71 PROGRAMMES</span>
        <h2 class="section-title">Explore Courses &amp; Certifications</h2>
        <p class="section-lead" style="margin:0 auto;">Filter by category or search by name to find the right diploma or regulatory safety certification.</p>
      </div>

      <!-- Filter Bar (same style as reference nav pills) -->
      <div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-bottom:28px;">
        <button type="button" class="course-filter-btn active" data-category="all" style="padding:10px 20px;border-radius:9999px;border:1px solid #E2E8F0;background:#2455D6;color:#fff;font-size:14px;font-weight:600;cursor:pointer;">All Programmes (71)</button>
        <button type="button" class="course-filter-btn" data-category="academic" style="padding:10px 20px;border-radius:9999px;border:1px solid #E2E8F0;background:#fff;color:#252B3A;font-size:14px;font-weight:600;cursor:pointer;">Academic Diplomas (47)</button>
        <button type="button" class="course-filter-btn" data-category="mom" style="padding:10px 20px;border-radius:9999px;border:1px solid #E2E8F0;background:#fff;color:#252B3A;font-size:14px;font-weight:600;cursor:pointer;">Singapore MOM Safety (24)</button>
      </div>

      <!-- Search Box -->
      <div style="max-width:520px;margin:0 auto 28px;position:relative;">
        <span style="position:absolute;left:18px;top:50%;transform:translateY(-50%);color:#68738A;">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        </span>
        <input type="text" id="courseSearchInput" placeholder="Search by name, domain, or code (e.g. CSOC, Civil, Management)..." aria-label="Search courses" style="width:100%;padding:14px 20px 14px 46px;border-radius:9999px;border:1px solid #E2E8F0;font-size:15px;outline:none;box-shadow:0 4px 16px rgba(0,0,0,.04);font-family:var(--font-sans);">
      </div>

      <div style="text-align:center;margin-bottom:28px;">
        <span id="courseResultCount" style="font-size:14px;font-weight:600;color:var(--color-secondary-text);">71 programmes found</span>
      </div>

      <!-- Course Cards Grid -->
      <div class="card-grid-3" id="courseGrid" style="grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:24px;">
        {academic_cards}
        {mom_cards}
      </div>
    </div>
  </section>

{footer()}"""
    with open(os.path.join(TARGET, "courses.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built courses.html")

# ============================================================
# INDUSTRIES PAGE
# ============================================================
def build_industries():
    industries = DATA.get("industries_supported", [])
    sectors_html = ""
    icons = [
        '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/></svg>',
        '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>',
        '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
        '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>',
    ]
    labels = ["Small &amp; Medium Businesses (SMEs)","Startups &amp; Entrepreneurs","Corporate &amp; Professional Services","B2B &amp; Trading Businesses"]
    for i, ind in enumerate(industries[:4]):
        icon = icons[i] if i < len(icons) else icons[0]
        name = ind.get("name", labels[i])
        focus = ind.get("focus","")
        highlight = ' border-color:var(--color-primary);box-shadow:var(--shadow-hover);' if i == 0 else ''
        sectors_html += f"""
        <div class="feature-card" style="padding:28px;{highlight}">
          <div class="feature-card-media" style="height:auto;border-radius:12px;background:var(--color-light-blue);display:flex;align-items:center;justify-content:center;padding:20px;margin-bottom:20px;color:var(--color-primary);">
            {icon}
          </div>
          <span class="section-badge" style="font-size:0.68rem;padding:3px 10px;margin-bottom:12px;">Sector {i+1:02d}</span>
          <h3 class="feature-card-title">{name}</h3>
          <p class="feature-card-desc">{focus}</p>
          <div class="feature-card-footer">
            <a href="contact.html" class="btn-card-action">Discuss Solutions &rarr;</a>
          </div>
        </div>"""

    content = f"""{head("Industries & Solutions","Haditech Pte Ltd serves SMEs, Startups, Corporate firms, and B2B trading businesses in Singapore with tailored digital and business solutions.")}
{navbar("industries")}
{subpage_hero("TARGET SECTORS &bull; TAILORED ADVISORY","Industries &amp; Solutions","Sector-specific digital capabilities and business advisory designed for organisations navigating the Singapore marketplace.","industries")}

  <section class="section bg-white">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">SECTORS WE SERVE</span>
        <h2 class="section-title">Who We Support</h2>
        <p class="section-lead" style="margin:0 auto;">Every industry encounters distinct operational constraints. We adapt our solutions to fit your commercial landscape and regulatory environment.</p>
      </div>
      <div class="card-grid-3" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:28px;">
        {sectors_html}
      </div>
    </div>
  </section>

  <section class="section bg-light-blue">
    <div class="container">
      <div class="split-layout split-reverse" style="margin-bottom:0;">
        <div class="split-visual">
          <div class="split-image-frame">
            <img src="assets/images/hero-strategy.jpg" alt="Singapore Business Strategy">
          </div>
        </div>
        <div class="split-text">
          <span class="section-badge">VALUE CREATION</span>
          <h2 class="section-title">Built for Singapore&apos;s Competitive Market</h2>
          <div style="width:40px;height:3px;background:var(--color-primary);border-radius:2px;margin:16px 0 24px;"></div>
          <p style="font-size:1.05rem;color:var(--color-main-text);margin-bottom:16px;line-height:1.75;">
            Operating successfully in Singapore requires agility, technological adaptability, and compliance with statutory benchmarks across each sector.
          </p>
          <p style="color:var(--color-secondary-text);margin-bottom:16px;line-height:1.75;">
            Haditech bridges the gap between high-level business strategy and on-the-ground digital execution, ensuring investments in marketing, technology, and staff capability yield measurable returns.
          </p>
          <div style="margin-top:28px;display:flex;gap:14px;flex-wrap:wrap;">
            <a href="contact.html" class="btn btn-royal">Book a Strategy Session &rarr;</a>
            <a href="{WA_BASE}?text=Hi%20Haditech,%20I%20would%20like%20to%20discuss%20business%20solutions" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta">{WA_SVG}<span>WhatsApp Us</span></a>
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
# CONTACT PAGE — mirrors church contact page layout exactly
# ============================================================
def build_contact():
    content = f"""{head("Contact Us & Singapore Office","Get in touch with Haditech Pte Ltd in Singapore via WhatsApp +65 97301013 or our online enquiry form.")}
{navbar("contact")}
{subpage_hero("CONNECT &bull; CONSULT &bull; COLLABORATE","Contact &amp; Plan Your Engagement","We would be glad to discuss your business requirements. Reach out directly via WhatsApp or complete the online enquiry form below.","contact")}

  <section class="section bg-white">
    <div class="container">
      <div class="card-grid-2" style="gap:60px;align-items:start;">

        <!-- LEFT COLUMN: Contact Info (mirrors reference's left panel) -->
        <div>
          <span class="section-badge" style="margin-bottom:16px;">DIRECT COMMUNICATION</span>
          <h2 class="section-title" style="margin-bottom:8px;">Get in Touch</h2>
          <p style="color:var(--color-secondary-text);font-size:1rem;line-height:1.7;margin-bottom:32px;">
            Our advisory team is available to speak with you, discuss your business requirements, and provide consultancy guidance.
          </p>

          <!-- WhatsApp Contact Card -->
          <div class="feature-card" style="padding:22px 24px;margin-bottom:16px;display:flex;gap:16px;align-items:center;">
            <div style="width:52px;height:52px;border-radius:50%;background:#25D366;color:#fff;display:flex;align-items:center;justify-content:center;flex-shrink:0;">{WA_SVG}</div>
            <div>
              <div style="font-size:11px;font-weight:700;text-transform:uppercase;color:#64748B;letter-spacing:0.06em;margin-bottom:4px;">Direct Line &amp; WhatsApp</div>
              <div style="font-family:var(--font-serif);font-size:1.3rem;font-weight:700;color:var(--color-deep-navy);">
                <a href="tel:+6597301013" style="color:inherit;">+65 97301013</a>
              </div>
              <div style="font-size:13px;color:#25D366;font-weight:600;margin-top:2px;">Available on WhatsApp</div>
            </div>
          </div>

          <!-- General Enquiries Card -->
          <div class="feature-card" style="padding:22px 24px;margin-bottom:16px;display:flex;gap:16px;align-items:center;">
            <div style="width:52px;height:52px;border-radius:50%;background:var(--color-light-blue);color:var(--color-primary);display:flex;align-items:center;justify-content:center;flex-shrink:0;">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg>
            </div>
            <div>
              <div style="font-size:11px;font-weight:700;text-transform:uppercase;color:#64748B;letter-spacing:0.06em;margin-bottom:4px;">Business Enquiries &amp; Support</div>
              <div style="font-family:var(--font-serif);font-size:1.1rem;font-weight:700;color:var(--color-deep-navy);">Haditech Group Singapore</div>
              <div style="font-size:13px;color:var(--color-secondary-text);margin-top:2px;">haditechgroup.com</div>
            </div>
          </div>

          <!-- Singapore Office Card -->
          <div class="feature-card" style="padding:22px 24px;margin-bottom:24px;display:flex;gap:16px;align-items:flex-start;">
            <div style="width:52px;height:52px;border-radius:50%;background:var(--color-light-blue);color:var(--color-primary);display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:2px;">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>
            </div>
            <div>
              <div style="font-size:11px;font-weight:700;text-transform:uppercase;color:#64748B;letter-spacing:0.06em;margin-bottom:4px;">Singapore Office</div>
              <div style="font-family:var(--font-serif);font-size:1.1rem;font-weight:700;color:var(--color-deep-navy);">5037 Ang Mo Kio Industrial Park 2, #01-391, Singapore 569540</div>
              <div style="font-size:13px;color:var(--color-secondary-text);margin-top:4px;">
                {CLOCK_SVG} Operating Hours: Mon &ndash; Fri, 9:00 am &ndash; 6:00 pm (SGT)
              </div>
            </div>
          </div>

          <a href="{WA_BASE}" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta" style="font-size:1rem;padding:14px 24px;">
            {WA_SVG}<span>Chat on WhatsApp Now</span>
          </a>
        </div>

        <!-- RIGHT COLUMN: Enquiry Form (mirrors reference's visitor registration form) -->
        <div>
          <span class="section-badge" style="margin-bottom:16px;">ONLINE REGISTRATION</span>
          <h2 class="section-title" style="margin-bottom:8px;">Send an Enquiry</h2>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin-bottom:24px;">
            Complete the details below. All enquiries are responded to promptly by our Singapore team.
          </p>

          <div class="feature-card" style="padding:36px;">
            <form id="haditechContactForm">
              <div class="card-grid-2" style="gap:16px;margin-bottom:16px;">
                <div>
                  <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Full Name *</label>
                  <input type="text" name="name" required placeholder="Your full name" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;font-family:var(--font-sans);transition:border-color 0.2s;" onfocus="this.style.borderColor='#2455D6'" onblur="this.style.borderColor='#E2E8F0'">
                </div>
                <div>
                  <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Company Name</label>
                  <input type="text" name="company" placeholder="Acme Pte Ltd" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;font-family:var(--font-sans);transition:border-color 0.2s;" onfocus="this.style.borderColor='#2455D6'" onblur="this.style.borderColor='#E2E8F0'">
                </div>
              </div>
              <div class="card-grid-2" style="gap:16px;margin-bottom:16px;">
                <div>
                  <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Email Address *</label>
                  <input type="email" name="email" required placeholder="your@email.com" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;font-family:var(--font-sans);" onfocus="this.style.borderColor='#2455D6'" onblur="this.style.borderColor='#E2E8F0'">
                </div>
                <div>
                  <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Phone / WhatsApp *</label>
                  <input type="tel" name="phone" placeholder="+65 ..." style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;font-family:var(--font-sans);" onfocus="this.style.borderColor='#2455D6'" onblur="this.style.borderColor='#E2E8F0'">
                </div>
              </div>
              <div class="card-grid-2" style="gap:16px;margin-bottom:16px;">
                <div>
                  <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Service of Interest</label>
                  <select name="service" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;background:#fff;font-family:var(--font-sans);">
                    <option>Digital Marketing &amp; Advertising</option>
                    <option>Business Management Consultancy</option>
                    <option>IT &amp; Digital Solutions</option>
                    <option>Academic Diploma Programmes</option>
                    <option>Singapore MOM Safety Courses</option>
                    <option>Multiple Services / General Enquiry</option>
                  </select>
                </div>
                <div>
                  <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Type of Inquiry</label>
                  <select name="inquiry_type" style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;background:#fff;font-family:var(--font-sans);">
                    <option>New Client Enquiry</option>
                    <option>Existing Client Support</option>
                    <option>Course Enrolment</option>
                    <option>Partnership / Collaboration</option>
                    <option>Other</option>
                  </select>
                </div>
              </div>
              <div style="margin-bottom:24px;">
                <label style="display:block;font-size:13px;font-weight:600;color:var(--color-deep-navy);margin-bottom:6px;">Your Message or Business Objectives *</label>
                <textarea name="message" rows="4" required placeholder="Please share your business goals, challenges, or specific questions..." style="width:100%;padding:12px 14px;border-radius:var(--radius-sm);border:1px solid var(--color-border);font-size:14px;outline:none;resize:vertical;font-family:var(--font-sans);" onfocus="this.style.borderColor='#2455D6'" onblur="this.style.borderColor='#E2E8F0'"></textarea>
              </div>
              <button type="submit" class="btn btn-royal" style="width:100%;padding:14px;font-size:15px;border-radius:var(--radius-sm);">
                Send Enquiry &rarr;
              </button>
              <div style="text-align:center;margin-top:12px;font-size:12px;color:var(--color-secondary-text);">
                {WA_SVG} WhatsApp: <a href="tel:+6597301013" style="color:var(--color-primary);font-weight:600;">+65 97301013</a>
              </div>
              <div id="formStatusMsg"></div>
            </form>
          </div>
        </div>
      </div>
    </div>
  </section>

{footer()}"""
    with open(os.path.join(TARGET, "contact.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("Built contact.html")

if __name__ == "__main__":
    build_about()
    build_services()
    build_courses()
    build_industries()
    build_contact()
    print("ALL 5 PAGES GENERATED SUCCESSFULLY!")
