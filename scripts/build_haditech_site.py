"""
build_haditech_site.py
Generates the complete set of HTML pages for Haditech Singapore Audit Website Redesign.
Uses authentic data from haditech_complete_dataset.json and the exact design language
from the Church Website redesign project.
"""
import os
import json

TARGET_DIR = r"c:\Users\Acer\Music\Singapore-Audit-Website-Redesign"
DATA_PATH = os.path.join(TARGET_DIR, "data", "haditech_complete_dataset.json")

with open(DATA_PATH, "r", encoding="utf-8") as f:
    DATA = json.load(f)

# Common SVG icons
ICONS = {
    "phone": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px; display:inline-block;"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>',
    "pin": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px; display:inline-block;"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>',
    "mail": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px; display:inline-block;"><rect x="2" y="4" width="20" height="16" rx="2"></rect><path d="m22 7-10 6L2 7"></path></svg>',
    "clock": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-2px; display:inline-block;"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>',
    "check": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2455D6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-3px; display:inline-block; margin-right:8px;"><polyline points="20 6 9 17 4 12"></polyline></svg>',
    "search": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>',
    "arrow_right": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-1px; margin-left:4px;"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true" style="vertical-align:-2px; margin-right:6px;"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2m.01 1.67c4.54 0 8.24 3.7 8.24 8.24 0 2.2-.86 4.27-2.42 5.82a8.19 8.19 0 0 1-5.82 2.42c-1.46 0-2.89-.39-4.14-1.13l-.3-.18-3.08.81.82-3-.2-.31a8.15 8.15 0 0 1-1.25-4.43c0-4.54 3.7-8.24 8.24-8.24m4.57 11.66c-.25-.13-1.47-.72-1.7-.81-.23-.08-.39-.13-.56.13-.17.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.13-1.06-.39-2.02-1.24-.75-.67-1.26-1.5-1.4-1.75-.15-.25-.02-.39.11-.51.11-.11.25-.29.38-.44.13-.14.17-.25.25-.42.08-.17.04-.31-.02-.44-.06-.13-.56-1.35-.77-1.85-.2-.49-.4-.42-.56-.43h-.48c-.17 0-.44.06-.67.31-.23.25-.88.86-.88 2.1s.9 2.43 1.03 2.6c.13.17 1.77 2.7 4.29 3.78.6.26 1.07.41 1.43.53.6.19 1.15.16 1.58.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.07.15-1.18-.06-.12-.22-.19-.47-.32" /></svg>'
}

def get_header(active_page="home"):
    pages = [
        ("index.html", "Home", active_page == "home"),
        ("about.html", "About Us", active_page == "about"),
        ("services.html", "Our Services", active_page == "services"),
        ("courses.html", "Courses & Training", active_page == "courses"),
        ("industries.html", "Industries & Solutions", active_page == "industries"),
        ("contact.html", "Contact Us", active_page == "contact"),
    ]
    nav_links_html = ""
    for href, label, is_active in pages:
        active_class = " nav-link-active" if is_active else ""
        nav_links_html += f'        <a href="{href}" class="nav-link{active_class}">{label}</a>\n'

    return f"""  <!-- SITE HEADER / NAVBAR (Sticky White Glassmorphic Navbar) -->
  <header class="site-header">
    <div class="container nav-container">
      <a href="index.html" class="logo-link">
        <img src="assets/images/haditech-logo.png?v=20261130" alt="Haditech Pte Ltd Singapore" class="site-logo">
      </a>

      <nav class="nav-menu" aria-label="Main Navigation">
{nav_links_html}        <a href="contact.html" class="nav-link nav-menu-contact-mobile">Enquire Now</a>
      </nav>

      <div class="nav-actions">
        <a href="contact.html" class="btn btn-royal btn-pill">Get in Touch</a>
      </div>

      <button class="menu-toggle" aria-label="Toggle navigation">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>"""

def get_subpage_hero(tag, title, lead, page_id="subpage"):
    return f"""  <!-- SUBPAGE HERO (Premium Royal Navy Gradient with Curved Cyan Wave Ribbon) -->
  <section class="hero-subpage">
    <div class="container hero-subpage-content">
      <span class="hero-tag">{tag}</span>
      <h1 class="hero-subpage-title">{title}</h1>
      <p class="hero-subpage-lead">{lead}</p>
    </div>
    <div class="hero-waves-wrap" aria-hidden="true">
      <svg class="hero-waves-svg" viewBox="0 0 1440 140" preserveAspectRatio="none" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="cyanWaveGrad1-{page_id}" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#00d2ff" stop-opacity="0.65" />
            <stop offset="30%" stop-color="#0095ff" stop-opacity="0.42" />
            <stop offset="70%" stop-color="#00b4d8" stop-opacity="0.52" />
            <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.70" />
          </linearGradient>
          <linearGradient id="cyanWaveGrad2-{page_id}" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#0099ff" stop-opacity="0.35" />
            <stop offset="45%" stop-color="#00c8ff" stop-opacity="0.22" />
            <stop offset="100%" stop-color="#0072ee" stop-opacity="0.40" />
          </linearGradient>
          <linearGradient id="crestGlow-{page_id}" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95" />
            <stop offset="35%" stop-color="#d0eeff" stop-opacity="0.80" />
            <stop offset="70%" stop-color="#e4f6ff" stop-opacity="0.90" />
            <stop offset="100%" stop-color="#ffffff" stop-opacity="0.98" />
          </linearGradient>
          <linearGradient id="baseGrad-{page_id}" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#003896" stop-opacity="0.30" />
            <stop offset="100%" stop-color="#01266b" stop-opacity="0.85" />
          </linearGradient>
          <filter id="glowFilter-{page_id}" x="-5%" y="-30%" width="110%" height="180%">
            <feGaussianBlur stdDeviation="2.5" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>

        <!-- Back Ambient Wave -->
        <path d="M 0,38 C 220,68 440,110 635,126 C 850,130 1150,82 1440,48 L 1440,92 C 1150,122 850,140 635,140 C 440,140 220,122 0,105 Z" fill="url(#cyanWaveGrad2-{page_id})" />

        <!-- Primary Vibrant Cyan Wave Ribbon -->
        <path d="M 0,55 C 200,80 420,115 635,130 C 840,130 1150,75 1440,38 L 1440,82 C 1150,115 840,140 635,140 C 400,140 200,120 0,98 Z" fill="url(#cyanWaveGrad1-{page_id})" />

        <!-- Deep Blue Base Wedge -->
        <path d="M 0,98 C 200,118 420,134 635,134 C 840,134 1150,118 1440,92 L 1440,140 L 0,140 Z" fill="url(#baseGrad-{page_id})" />

        <!-- Luminous White-Cyan Crest Contour Line -->
        <path d="M 0,98 C 200,100 420,130 635,130 C 840,130 1150,68 1440,36" fill="none" stroke="url(#crestGlow-{page_id})" stroke-width="2.5" filter="url(#glowFilter-{page_id})" stroke-linecap="round" />
      </svg>
    </div>
  </section>"""

def get_footer():
    return f"""  <!-- FOOTER (Deep Navy Solid Background - Executive Design System) -->
  <footer class="site-footer">
    <div class="container footer-container">
      <div class="footer-grid">
        <!-- Col 1: Brand Info -->
        <div class="footer-col footer-col-brand">
          <div class="footer-logo-row">
            <img src="assets/images/haditech-logo.png?v=20261130" alt="Haditech Pte Ltd Singapore" class="footer-logo-img">
          </div>
          <p class="footer-brand-desc">
            Haditech Pte Ltd is a Singapore-incorporated company providing business management consultancy, digital marketing &amp; advertising, enterprise IT solutions, and professional training programmes.
          </p>
          <div class="footer-jurisdiction">
            <span class="badge" style="background:rgba(255,255,255,0.1); color:#94A3B8; padding:4px 10px; border-radius:6px; font-size:12px;">Singapore Registered Enterprise</span>
          </div>
        </div>

        <!-- Col 2: Navigation Links -->
        <div class="footer-col">
          <h4 class="footer-col-title">Quick Navigation</h4>
          <ul class="footer-links-list">
            <li><a href="index.html">Home</a></li>
            <li><a href="about.html">About Us</a></li>
            <li><a href="services.html">Our Services</a></li>
            <li><a href="courses.html">Academic &amp; MOM Courses</a></li>
            <li><a href="industries.html">Industries &amp; Solutions</a></li>
            <li><a href="contact.html">Contact Us</a></li>
          </ul>
        </div>

        <!-- Col 3: Core Services -->
        <div class="footer-col">
          <h4 class="footer-col-title">Our Solutions</h4>
          <ul class="footer-links-list">
            <li><a href="services.html#digital-marketing">Digital Marketing &amp; SEO</a></li>
            <li><a href="services.html#business-consultancy">Business Consultancy</a></li>
            <li><a href="services.html#it-solutions">IT &amp; Digital Solutions</a></li>
            <li><a href="courses.html">Academic Diplomas (47)</a></li>
            <li><a href="courses.html#mom-safety">Singapore MOM Safety (24)</a></li>
            <li><a href="industries.html">SME &amp; Corporate Advisory</a></li>
          </ul>
        </div>

        <!-- Col 4: Corporate Contact -->
        <div class="footer-col">
          <h4 class="footer-col-title">Singapore Office</h4>
          <div class="footer-contact-list">
            <div class="footer-contact-entry">
              <span class="icon">{ICONS['pin']}</span>
              <div>5037 Ang Mo Kio Industrial Park 2, #01-391, Singapore 569540</div>
            </div>
            <div class="footer-contact-entry">
              <span class="icon">{ICONS['mail']}</span>
              <div><a href="mailto:haditechgroup@gmail.com" style="color:inherit;">haditechgroup@gmail.com</a></div>
            </div>
            <div class="footer-contact-entry">
              <span class="icon">{ICONS['phone']}</span>
              <div>Direct Phone: <a href="tel:+6597301013">+65 97301013</a></div>
            </div>
            <div class="footer-contact-entry">
              <span class="icon">{ICONS['clock']}</span>
              <div>Mon &ndash; Fri: 9:00 am &ndash; 6:00 pm (SGT)</div>
            </div>
            <div style="margin-top: 14px;">
              <a href="https://wa.me/6597301013" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta">
                {ICONS['whatsapp']}
                <span>Chat on WhatsApp</span>
              </a>
            </div>
          </div>
        </div>
      </div>

      <!-- Bottom Bar -->
      <div class="footer-bottom">
        <div>&copy; 2026 Haditech Pte Ltd. All rights reserved. &bull; Designed &amp; Developed for Haditech Group.</div>
        <div>
          <a href="about.html">About</a> &bull; <a href="services.html">Services</a> &bull; <a href="courses.html">Courses</a> &bull; <a href="contact.html">Contact</a>
        </div>
      </div>
    </div>
  </footer>

  <script src="js/main.js"></script>"""

def get_page_head(title, description=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Haditech Pte Ltd Singapore</title>
  <meta name="description" content="{description}">
  <link rel="icon" type="image/png" href="assets/images/haditech-icon.png?v=20261130">
  
  <!-- Google Fonts: Inter & Playfair Display (Design System) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">
  
  <!-- Design System CSS -->
  <link rel="stylesheet" href="css/style.css">
  <link rel="stylesheet" href="css/footer.css">
  <link rel="stylesheet" href="css/responsive-fixes.css">
</head>
<body>"""

# ==============================================================================
# 1. BUILD index.html (HOMEPAGE)
# ==============================================================================
def build_index():
    head = get_page_head(
        "Empowering Businesses Through Digital Innovation",
        "Haditech Pte Ltd is a Singapore business management consultancy, digital marketing, IT solutions, and professional training provider."
    )
    header = get_header("home")
    footer = get_footer()

    body = f"""{head}
{header}

  <!-- HOMEPAGE HERO (Slideshow with Preloaded High-Res Images & Blue Overlay) -->
  <section class="hero-home" id="hero-slideshow-section">
    <div class="hero-slideshow">
      <div class="hero-slide active" style="background-image:url('assets/images/hero-office.jpg'); background-position:center center;"></div>
      <div class="hero-slide" style="background-image:url('assets/images/hero-strategy.jpg'); background-position:center center;"></div>
      <div class="hero-slide" style="background-image:url('assets/images/hero-digital.jpg'); background-position:center center;"></div>
    </div>
    <div class="hero-overlay"></div>
    <div class="container hero-content">
      <span class="hero-tag">SINGAPORE ENTERPRISE ADVISORY &bull; DIGITAL INNOVATION</span>
      <h1 class="hero-title">Empowering Businesses Through Digital Innovation</h1>
      <p class="hero-lead">
        Smarter strategies for business development, digital marketing, operational efficiency, and certified professional training in Singapore.
      </p>
      <div class="hero-buttons" style="margin-top:32px;">
        <a href="services.html" class="btn btn-royal btn-pill">Explore Our Services</a>
        <a href="https://wa.me/6597301013" target="_blank" rel="noopener noreferrer" class="btn btn-royal btn-pill" style="background:transparent; border:2px solid #fff; color:#fff;">Connect on WhatsApp</a>
      </div>
    </div>
  </section>

  <!-- ABOUT HADITECH SPLIT SECTION -->
  <section class="section bg-white">
    <div class="container">
      <div class="split-layout">
        <div class="split-text-wrap">
          <span class="section-tag">Your Trusted Business Partner</span>
          <h2 class="section-title">Turn Digital Opportunities Into Business Momentum</h2>
          <div class="blue-divider"></div>
          <p style="font-size:1.05rem; color:var(--color-main-text); margin-bottom:16px; line-height:1.75;">
            Haditech Pte Ltd is a Singapore-incorporated company committed to providing practical business and digital solutions that support our clients' growth, operational efficiency, and long-term development.
          </p>
          <p style="color:var(--color-secondary-text); margin-bottom:16px; line-height:1.75;">
            Whether strengthening your online visibility, modernising business workflows, or upskilling your workforce through accredited academic and safety programmes, we work collaboratively to deliver tangible outcomes.
          </p>
          <p style="color:var(--color-secondary-text); margin-bottom:28px; line-height:1.75;">
            Our approach prioritises clear communication, actionable roadmaps, and solutions tailored to the unique regulatory and commercial landscape of Singapore.
          </p>
          <div style="display:flex; gap:16px; flex-wrap:wrap;">
            <a href="about.html" class="btn btn-royal">Learn More About Us &rarr;</a>
            <a href="contact.html" class="btn btn-royal" style="background:#F1F5F9; color:#0B1B45; border:1px solid #CBD5E1;">Schedule Consultation &rarr;</a>
          </div>
        </div>

        <div class="split-image-wrap">
          <div class="split-image-frame">
            <img src="assets/images/about-office.jpg" alt="Haditech Singapore Corporate Office Consultation">
          </div>
          <div class="split-badge-overlay">
            <div class="split-badge-title">Haditech Pte Ltd</div>
            <div class="split-badge-info-row">
              <span class="split-badge-chip">{ICONS['pin']} Singapore</span>
              <span class="split-badge-chip">{ICONS['phone']} +65 97301013</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- WHAT WE DO (4 CORE SERVICES - GenZova Card Grid) -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="section-header centered">
        <span class="section-tag">Comprehensive Capabilities</span>
        <h2 class="section-title">Our Core Service Offerings</h2>
        <div class="blue-divider"></div>
        <p class="section-subtitle">
          Tailored business advisory, digital acceleration, and workforce capability programmes designed for Singapore enterprises.
        </p>
      </div>

      <div class="card-grid-3" style="grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));">
        <!-- Service 1 -->
        <div class="feature-card">
          <div class="feature-card-media">
            <img src="assets/images/service-marketing.jpg" alt="Digital Marketing & Advertising" style="object-position: center;">
            <span class="feature-card-badge">Growth &amp; Acquisition</span>
          </div>
          <h3 class="feature-card-title">Digital Marketing &amp; Advertising</h3>
          <p class="feature-card-desc">
            Digital strategy, Search Engine Optimisation (SEO), targeted social media marketing, PPC campaigns, and inbound lead generation to maximize customer acquisition.
          </p>
          <div class="feature-card-footer">
            <span style="font-size:0.85rem; color:var(--color-secondary-text); font-weight:600;">Online Visibility</span>
            <a href="services.html#digital-marketing" class="btn-card-action">Explore &rarr;</a>
          </div>
        </div>

        <!-- Service 2 -->
        <div class="feature-card" style="border-color:var(--color-primary); box-shadow:var(--shadow-hover);">
          <div class="feature-card-media">
            <img src="assets/images/service-consultancy.jpg" alt="Business Management Consultancy">
            <span class="feature-card-badge" style="background:var(--color-primary);">Strategy &amp; Efficiency</span>
          </div>
          <h3 class="feature-card-title">Business Management Consultancy</h3>
          <p class="feature-card-desc">
            Strategic business planning, workflow optimization, operational restructuring, and guided digital transformation frameworks to scale enterprise productivity.
          </p>
          <div class="feature-card-footer">
            <span style="font-size:0.85rem; color:var(--color-primary); font-weight:600;">Advisory Solutions</span>
            <a href="services.html#business-consultancy" class="btn-card-action">Explore &rarr;</a>
          </div>
        </div>

        <!-- Service 3 -->
        <div class="feature-card">
          <div class="feature-card-media">
            <img src="assets/images/service-it.jpg" alt="IT & Digital Solutions">
            <span class="feature-card-badge">Technology</span>
          </div>
          <h3 class="feature-card-title">IT &amp; Digital Solutions</h3>
          <p class="feature-card-desc">
            Modern corporate website design, custom digital web tools, IT support, infrastructure stability, and seamless workflow automation tailored to your business needs.
          </p>
          <div class="feature-card-footer">
            <span style="font-size:0.85rem; color:var(--color-secondary-text); font-weight:600;">Digital Infrastructure</span>
            <a href="services.html#it-solutions" class="btn-card-action">Explore &rarr;</a>
          </div>
        </div>

        <!-- Service 4 -->
        <div class="feature-card">
          <div class="feature-card-media">
            <img src="assets/images/hero-digital.jpg" alt="Professional Training & Safety">
            <span class="feature-card-badge">Workforce Upskilling</span>
          </div>
          <h3 class="feature-card-title">Professional Training &amp; Safety</h3>
          <p class="feature-card-desc">
            47 accredited Higher, Advanced &amp; Diploma programmes across engineering, IT, and management, alongside 24 Singapore MOM workplace safety certifications.
          </p>
          <div class="feature-card-footer">
            <span style="font-size:0.85rem; color:var(--color-secondary-text); font-weight:600;">71+ Total Courses</span>
            <a href="courses.html" class="btn-card-action">Browse Courses &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 3-STEP ENGAGEMENT APPROACH -->
  <section class="section bg-white">
    <div class="container">
      <div class="section-header centered">
        <span class="section-tag">Structured Methodology</span>
        <h2 class="section-title">How We Work With You</h2>
        <div class="blue-divider"></div>
        <p class="section-subtitle">
          Our straightforward 3-step consulting framework ensures your business objectives translate into practical, high-impact results.
        </p>
      </div>

      <div class="card-grid-3">
        <div class="feature-card" style="text-align:center; padding:36px 28px;">
          <div style="width:56px; height:56px; border-radius:50%; background:var(--color-light-blue); color:var(--color-primary); font-size:22px; font-weight:700; display:flex; align-items:center; justify-content:center; margin:0 auto 20px auto;">01</div>
          <h3 class="feature-card-title" style="margin-bottom:12px;">Understand Your Objectives</h3>
          <p class="feature-card-desc">
            We discuss your commercial goals, challenges, and operational priorities to establish a clear and thorough understanding of your requirements.
          </p>
        </div>

        <div class="feature-card" style="text-align:center; padding:36px 28px; border-color:var(--color-primary); box-shadow:var(--shadow-hover);">
          <div style="width:56px; height:56px; border-radius:50%; background:var(--color-primary); color:#fff; font-size:22px; font-weight:700; display:flex; align-items:center; justify-content:center; margin:0 auto 20px auto;">02</div>
          <h3 class="feature-card-title" style="margin-bottom:12px;">Identify Opportunities</h3>
          <p class="feature-card-desc">
            We explore suitable digital, business, and technological opportunities to address bottlenecks and unlock operational efficiency.
          </p>
        </div>

        <div class="feature-card" style="text-align:center; padding:36px 28px;">
          <div style="width:56px; height:56px; border-radius:50%; background:var(--color-light-blue); color:var(--color-primary); font-size:22px; font-weight:700; display:flex; align-items:center; justify-content:center; margin:0 auto 20px auto;">03</div>
          <h3 class="feature-card-title" style="margin-bottom:12px;">Recommend Solutions</h3>
          <p class="feature-card-desc">
            We deliver actionable recommendations, services, and practical tools tightly aligned with your timeline, budget, and internal capabilities.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- CTA STRIP (Deep Navy Gradient with WhatsApp CTA) -->
  <section class="section" style="background: linear-gradient(135deg, #0B1B45 0%, #07112C 100%); color:#fff; padding:60px 0;">
    <div class="container" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:24px;">
      <div style="max-width:680px;">
        <span style="color:#38bdf8; font-weight:700; font-size:13px; text-transform:uppercase; letter-spacing:0.08em; display:block; margin-bottom:8px;">Ready to Elevate Your Business?</span>
        <h2 style="color:#fff; font-family:'Playfair Display', serif; font-size:2rem; margin-bottom:12px;">Connect with Haditech's Advisory Team in Singapore</h2>
        <p style="color:#94A3B8; font-size:1.05rem; line-height:1.6; margin:0;">
          Contact us today for a tailored discussion on your digital strategy, management consulting needs, or workforce training programmes.
        </p>
      </div>
      <div style="display:flex; gap:16px; flex-wrap:wrap;">
        <a href="https://wa.me/6597301013" target="_blank" rel="noopener noreferrer" class="btn-whatsapp-cta" style="padding:14px 28px; font-size:15px;">
          {ICONS['whatsapp']}
          <span>Chat on WhatsApp</span>
        </a>
        <a href="contact.html" class="btn btn-royal" style="padding:14px 28px; font-size:15px; background:rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.25);">
          Online Form &rarr;
        </a>
      </div>
    </div>
  </section>

{footer}
</body>
</html>"""
    
    with open(os.path.join(TARGET_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(body)
    print("Built index.html")

# ==============================================================================
# 2. BUILD about.html (ABOUT US)
# ==============================================================================
def build_about():
    head = get_page_head(
        "About Us & Corporate Profile",
        "Learn about Haditech Pte Ltd, our corporate mission, vision, values, and engagement approach in Singapore."
    )
    header = get_header("about")
    hero = get_subpage_hero(
        "SINGAPORE ENTERPRISE ADVISORY &bull; ESTABLISHED 2026",
        "About Haditech Pte Ltd",
        "A Singapore-incorporated consultancy dedicated to practical business strategies, digital acceleration, and workforce empowerment.",
        "about"
    )
    footer = get_footer()

    body = f"""{head}
{header}
{hero}

  <!-- CORPORATE OVERVIEW -->
  <section class="section bg-white">
    <div class="container">
      <div class="split-layout">
        <div class="split-text-wrap">
          <span class="section-tag">Our Corporate Identity</span>
          <h2 class="section-title">Your Vision, Our Solutions</h2>
          <div class="blue-divider"></div>
          <p style="font-size:1.05rem; color:var(--color-main-text); margin-bottom:16px; line-height:1.75;">
            Haditech Pte Ltd is a business management and technology consultancy based in Singapore. We specialize in empowering organisations to navigate digital disruption, streamline internal operations, and unlock new commercial opportunities.
          </p>
          <p style="color:var(--color-secondary-text); margin-bottom:16px; line-height:1.75;">
            Our multidisciplinary capabilities span digital marketing, web infrastructure, strategic management advisory, and an extensive portfolio of academic diplomas and Ministry of Manpower (MOM) safety courses.
          </p>
          <p style="color:var(--color-secondary-text); margin-bottom:28px; line-height:1.75;">
            By combining deep commercial insight with technological execution, we assist clients from emerging startups to established corporate enterprises in achieving sustainable momentum.
          </p>
          <div class="split-button-row">
            <a href="services.html" class="btn btn-royal">Explore Our Services &rarr;</a>
          </div>
        </div>

        <div class="split-image-wrap">
          <div class="split-image-frame">
            <img src="assets/images/about-office.jpg" alt="Haditech Singapore Team Meeting">
          </div>
          <div class="split-badge-overlay">
            <div class="split-badge-title">Singapore Corporate Registration</div>
            <div class="split-badge-info-row">
              <span class="split-badge-chip">{ICONS['pin']} Singapore</span>
              <span class="split-badge-chip">{ICONS['phone']} +65 97301013</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- MISSION & VISION SECTION (Split Cards) -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="section-header centered">
        <span class="section-tag">Our Guiding Purpose</span>
        <h2 class="section-title">Mission &amp; Vision</h2>
        <div class="blue-divider"></div>
      </div>

      <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(320px, 1fr)); gap:32px; max-width:960px; margin:0 auto;">
        <!-- Mission Card -->
        <div style="background:#fff; border-radius:18px; padding:36px; border:1px solid #E2E8F0; box-shadow:0 8px 24px rgba(11,27,69,0.06);">
          <div style="display:inline-block; font-size:12px; font-weight:700; text-transform:uppercase; color:#2455D6; background:#EEF4FF; padding:4px 12px; border-radius:999px; margin-bottom:16px;">Corporate Mission</div>
          <h3 style="font-family:'Playfair Display', serif; font-size:1.6rem; color:#0B1B45; margin-bottom:16px;">Our Mission</h3>
          <p style="color:var(--color-secondary-text); font-size:1.05rem; line-height:1.75; margin:0;">
            To provide practical business and digital solutions that support our clients' growth, operational efficiency and long-term development.
          </p>
        </div>

        <!-- Vision Card -->
        <div style="background:#fff; border-radius:18px; padding:36px; border:1px solid #2455D6; box-shadow:0 12px 28px rgba(36,85,214,0.12);">
          <div style="display:inline-block; font-size:12px; font-weight:700; text-transform:uppercase; color:#fff; background:#2455D6; padding:4px 12px; border-radius:999px; margin-bottom:16px;">Strategic Vision</div>
          <h3 style="font-family:'Playfair Display', serif; font-size:1.6rem; color:#0B1B45; margin-bottom:16px;">Our Vision</h3>
          <p style="color:var(--color-secondary-text); font-size:1.05rem; line-height:1.75; margin:0;">
            To be a trusted business partner for organisations seeking to improve their operations, strengthen their digital presence and embrace new business opportunities.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- CORE VALUES (4 Principles) -->
  <section class="section bg-white">
    <div class="container">
      <div class="section-header centered">
        <span class="section-tag">What Drives Us</span>
        <h2 class="section-title">Our Core Principles</h2>
        <div class="blue-divider"></div>
        <p class="section-subtitle">
          The foundational principles underpinning our client partnerships, professional advisory, and daily conduct.
        </p>
      </div>

      <div class="card-grid-3" style="grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));">
        <!-- Principle 1 -->
        <div class="feature-card">
          <div style="width:48px; height:48px; border-radius:12px; background:#EEF4FF; color:#2455D6; display:flex; align-items:center; justify-content:center; margin-bottom:20px; font-weight:700; font-size:18px;">01</div>
          <h3 class="feature-card-title">Client Focus</h3>
          <p class="feature-card-desc">
            Understanding business requirements deeply before recommending solutions that align precisely with each client's strategic objectives and resources.
          </p>
        </div>

        <!-- Principle 2 -->
        <div class="feature-card">
          <div style="width:48px; height:48px; border-radius:12px; background:#EEF4FF; color:#2455D6; display:flex; align-items:center; justify-content:center; margin-bottom:20px; font-weight:700; font-size:18px;">02</div>
          <h3 class="feature-card-title">Innovation</h3>
          <p class="feature-card-desc">
            Actively exploring relevant digital tools, progressive methods, and emerging opportunities that deliver measurable momentum to business growth.
          </p>
        </div>

        <!-- Principle 3 -->
        <div class="feature-card">
          <div style="width:48px; height:48px; border-radius:12px; background:#EEF4FF; color:#2455D6; display:flex; align-items:center; justify-content:center; margin-bottom:20px; font-weight:700; font-size:18px;">03</div>
          <h3 class="feature-card-title">Integrity</h3>
          <p class="feature-card-desc">
            Maintaining clear communication, ethical professional conduct, and open, transparent working relationships at every step of collaboration.
          </p>
        </div>

        <!-- Principle 4 -->
        <div class="feature-card">
          <div style="width:48px; height:48px; border-radius:12px; background:#EEF4FF; color:#2455D6; display:flex; align-items:center; justify-content:center; margin-bottom:20px; font-weight:700; font-size:18px;">04</div>
          <h3 class="feature-card-title">Continuous Improvement</h3>
          <p class="feature-card-desc">
            Encouraging sustained, practical refinements in business processes, operational efficiency, and digital capabilities over time.
          </p>
        </div>
      </div>
    </div>
  </section>

{footer}
</body>
</html>"""

    with open(os.path.join(TARGET_DIR, "about.html"), "w", encoding="utf-8") as f:
        f.write(body)
    print("Built about.html")

# ==============================================================================
# 3. BUILD services.html (OUR SERVICES)
# ==============================================================================
def build_services():
    head = get_page_head(
        "Our Services & Capabilities",
        "Explore Haditech Pte Ltd's four core service pillars: Digital Marketing, Business Management Consultancy, IT Solutions, and Professional Training."
    )
    header = get_header("services")
    hero = get_subpage_hero(
        "SOLUTIONS &bull; CONSULTING &bull; EXECUTION",
        "Comprehensive Business Services",
        "Practical approaches to business planning, operational optimization, digital visibility, and workforce certifications in Singapore.",
        "services"
    )
    footer = get_footer()

    body = f"""{head}
{header}
{hero}

  <!-- SERVICE 1: DIGITAL MARKETING & ADVERTISING -->
  <section class="section bg-white" id="digital-marketing">
    <div class="container">
      <div class="split-layout">
        <div class="split-text-wrap">
          <span class="section-tag">Pillar 01 &bull; Growth &amp; Visibility</span>
          <h2 class="section-title">Digital Marketing &amp; Advertising</h2>
          <div class="blue-divider"></div>
          <p style="font-size:1.05rem; color:var(--color-main-text); margin-bottom:16px; line-height:1.75;">
            In today's digital-first business environment, effective visibility across search engines and digital channels is paramount. We help businesses communicate their value proposition directly to their ideal target audiences.
          </p>
          <ul style="list-style:none; padding:0; margin:0 0 24px 0; color:var(--color-secondary-text); font-size:1rem; line-height:2;">
            <li>{ICONS['check']} <strong>Search Engine Optimisation (SEO):</strong> Organic ranking, keyword research, technical SEO, and local visibility.</li>
            <li>{ICONS['check']} <strong>Social Media Marketing:</strong> Audience engagement, content planning, and strategic brand positioning.</li>
            <li>{ICONS['check']} <strong>Online Advertising Campaigns:</strong> Data-driven PPC, Google Ads, display marketing, and re-targeting.</li>
            <li>{ICONS['check']} <strong>Brand Visibility &amp; Lead Generation:</strong> Conversion rate optimization and qualified customer acquisition pipelines.</li>
          </ul>
          <div style="display:flex; gap:14px; flex-wrap:wrap;">
            <a href="https://wa.me/6597301013?text=Hi%20Haditech,%20I%20would%20like%20to%20enquire%20about%20Digital%20Marketing%20and%20SEO" target="_blank" rel="noopener noreferrer" class="btn btn-royal">Enquire for Digital Marketing &rarr;</a>
          </div>
        </div>

        <div class="split-image-wrap">
          <div class="split-image-frame">
            <img src="assets/images/service-marketing.jpg" alt="Digital Marketing Campaign Strategy Session">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- SERVICE 2: BUSINESS MANAGEMENT CONSULTANCY -->
  <section class="section bg-light-blue" id="business-consultancy">
    <div class="container">
      <div class="split-layout" style="flex-direction: row-reverse;">
        <div class="split-text-wrap">
          <span class="section-tag">Pillar 02 &bull; Strategy &amp; Process</span>
          <h2 class="section-title">Business Management Consultancy</h2>
          <div class="blue-divider"></div>
          <p style="font-size:1.05rem; color:var(--color-main-text); margin-bottom:16px; line-height:1.75;">
            Growth requires more than ambition—it demands structured workflows, resource optimization, and disciplined business planning. We advise enterprises on refining their operations for maximum resilience.
          </p>
          <ul style="list-style:none; padding:0; margin:0 0 24px 0; color:var(--color-secondary-text); font-size:1rem; line-height:2;">
            <li>{ICONS['check']} <strong>Business Strategy Support:</strong> Comprehensive commercial planning, market readiness, and milestones.</li>
            <li>{ICONS['check']} <strong>Process &amp; Workflow Improvement:</strong> Removing operational bottlenecks to streamline throughput.</li>
            <li>{ICONS['check']} <strong>Operational Efficiency Recommendations:</strong> Optimising operational cost structures and resource utilization.</li>
            <li>{ICONS['check']} <strong>Business Development Guidance:</strong> Identifying high-potential commercial opportunities.</li>
            <li>{ICONS['check']} <strong>Digital Transformation Guidance:</strong> Structured roadmaps for adopting modern enterprise technologies.</li>
          </ul>
          <div style="display:flex; gap:14px; flex-wrap:wrap;">
            <a href="https://wa.me/6597301013?text=Hi%20Haditech,%20I%20would%20like%20to%20enquire%20about%20Business%20Management%20Consultancy" target="_blank" rel="noopener noreferrer" class="btn btn-royal">Consultancy Enquiry &rarr;</a>
          </div>
        </div>

        <div class="split-image-wrap">
          <div class="split-image-frame">
            <img src="assets/images/service-consultancy.jpg" alt="Business Management Advisory Meeting">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- SERVICE 3: IT & DIGITAL SOLUTIONS -->
  <section class="section bg-white" id="it-solutions">
    <div class="container">
      <div class="split-layout">
        <div class="split-text-wrap">
          <span class="section-tag">Pillar 03 &bull; Infrastructure &amp; Tools</span>
          <h2 class="section-title">IT &amp; Digital Solutions</h2>
          <div class="blue-divider"></div>
          <p style="font-size:1.05rem; color:var(--color-main-text); margin-bottom:16px; line-height:1.75;">
            We deliver robust, practical technology solutions tailored to your operational scale. From polished corporate web presence to back-office digital tooling, our solutions bridge manual operations with digital efficiency.
          </p>
          <ul style="list-style:none; padding:0; margin:0 0 24px 0; color:var(--color-secondary-text); font-size:1rem; line-height:2;">
            <li>{ICONS['check']} <strong>Website Design &amp; Development:</strong> Fast, mobile-responsive corporate sites and portals.</li>
            <li>{ICONS['check']} <strong>Digital Business Solutions &amp; Tools:</strong> Custom web applications and automation scripts.</li>
            <li>{ICONS['check']} <strong>IT Support &amp; Technical Services:</strong> Reliable system maintenance, updates, and troubleshooting.</li>
            <li>{ICONS['check']} <strong>Technology &amp; Workflow Modernisation:</strong> Modernising legacy documentation into digital systems.</li>
          </ul>
          <div style="display:flex; gap:14px; flex-wrap:wrap;">
            <a href="https://wa.me/6597301013?text=Hi%20Haditech,%20I%20would%20like%20to%20enquire%20about%20IT%20and%20Digital%20Solutions" target="_blank" rel="noopener noreferrer" class="btn btn-royal">Get IT Support &rarr;</a>
          </div>
        </div>

        <div class="split-image-wrap">
          <div class="split-image-frame">
            <img src="assets/images/service-it.jpg" alt="IT Infrastructure & Software Development">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- SERVICE 4: PROFESSIONAL TRAINING -->
  <section class="section bg-light-blue" id="professional-training">
    <div class="container">
      <div class="split-layout" style="flex-direction: row-reverse;">
        <div class="split-text-wrap">
          <span class="section-tag">Pillar 04 &bull; Human Capital</span>
          <h2 class="section-title">Professional Training &amp; Safety Courses</h2>
          <div class="blue-divider"></div>
          <p style="font-size:1.05rem; color:var(--color-main-text); margin-bottom:16px; line-height:1.75;">
            Developing human capital is essential for business competitiveness and regulatory compliance. Haditech lists 47 academic diploma programmes and 24 Singapore MOM workplace safety courses.
          </p>
          <ul style="list-style:none; padding:0; margin:0 0 24px 0; color:var(--color-secondary-text); font-size:1rem; line-height:2;">
            <li>{ICONS['check']} <strong>Higher &amp; Advanced Diplomas:</strong> Business Management, Civil/Electrical/Mechanical Engineering, Computer Science, and Healthcare.</li>
            <li>{ICONS['check']} <strong>Singapore MOM Safety Certifications:</strong> CSOC, OPSOC, SSIC, Confined Space, Work at Height, and Scaffolding.</li>
            <li>{ICONS['check']} <strong>Supervisor &amp; Management Courses:</strong> BCSS, Lifting Supervisor, and Chemical Process Plant safety.</li>
          </ul>
          <div style="display:flex; gap:14px; flex-wrap:wrap;">
            <a href="courses.html" class="btn btn-royal">View All 71+ Courses &rarr;</a>
          </div>
        </div>

        <div class="split-image-wrap">
          <div class="split-image-frame">
            <img src="assets/images/hero-digital.jpg" alt="Professional Workforce Training">
          </div>
        </div>
      </div>
    </div>
  </section>

{footer}
</body>
</html>"""

    with open(os.path.join(TARGET_DIR, "services.html"), "w", encoding="utf-8") as f:
        f.write(body)
    print("Built services.html")

# ==============================================================================
# 4. BUILD courses.html (COURSES & MOM SAFETY)
# ==============================================================================
def build_courses():
    head = get_page_head(
        "Academic Diplomas & Singapore MOM Safety Courses",
        "Browse 47 Academic Diplomas and 24 Singapore MOM Safety Certifications offered by Haditech Pte Ltd. Search and filter programmes directly."
    )
    header = get_header("courses")
    hero = get_subpage_hero(
        "ACADEMIC DIPLOMAS &bull; SINGAPORE MOM SAFETY CERTIFICATIONS",
        "Training Programmes &amp; Courses",
        "Explore 47 accredited Academic Diploma programmes and 24 Ministry of Manpower (MOM) workplace safety and health certifications.",
        "courses"
    )
    footer = get_footer()

    academic_courses = DATA.get("academic_diploma_courses", [])
    mom_courses = DATA.get("mom_safety_courses", [])

    course_cards_html = ""

    # Generate 47 Academic Course Cards
    for c in academic_courses:
        cid = c.get("id")
        name = c.get("name")
        cat = c.get("category", "Academic Diploma")
        wa_text = f"Hi Haditech, I would like to enquire about enrolling in: {name}"
        wa_url = f"https://wa.me/6597301013?text={wa_text.replace(' ', '%20')}"

        card = f"""        <div class="course-card" data-category="academic">
          <div>
            <span class="course-card-badge badge-academic">Academic Diploma</span>
            <h3 class="course-card-title">{name}</h3>
            <div class="course-card-meta">Category: {cat} &bull; Programme #{cid:02d}</div>
          </div>
          <a href="{wa_url}" target="_blank" rel="noopener noreferrer" class="course-card-btn">
            {ICONS['whatsapp']}
            <span>Enquire on WhatsApp</span>
          </a>
        </div>\n"""
        course_cards_html += card

    # Generate 24 MOM Safety Course Cards
    for m in mom_courses:
        mid = m.get("id")
        name = m.get("name")
        code = m.get("code", "")
        domain = m.get("domain", "Safety Certification")
        title_display = f"{name} ({code})" if code else name
        wa_text = f"Hi Haditech, I would like to enquire about Singapore MOM Safety Course: {name}"
        wa_url = f"https://wa.me/6597301013?text={wa_text.replace(' ', '%20')}"

        card = f"""        <div class="course-card" data-category="mom">
          <div>
            <span class="course-card-badge badge-mom">MOM Workplace Safety</span>
            <h3 class="course-card-title">{title_display}</h3>
            <div class="course-card-meta">Domain: {domain} &bull; Singapore MOM #{mid:02d}</div>
          </div>
          <a href="{wa_url}" target="_blank" rel="noopener noreferrer" class="course-card-btn">
            {ICONS['whatsapp']}
            <span>Enquire on WhatsApp</span>
          </a>
        </div>\n"""
        course_cards_html += card

    body = f"""{head}
{header}
{hero}

  <section class="section bg-white" id="course-directory">
    <div class="container">
      <div class="section-header centered">
        <span class="section-tag">Interactive Directory &bull; 71 Programmes</span>
        <h2 class="section-title">Explore Academic &amp; Safety Courses</h2>
        <div class="blue-divider"></div>
        <p class="section-subtitle">
          Filter by category or search by course title to find the appropriate diploma or regulatory safety certification.
        </p>
      </div>

      <!-- Filter Controls -->
      <div class="courses-filter-bar">
        <button type="button" class="course-filter-btn active" data-category="all">All Programmes (71)</button>
        <button type="button" class="course-filter-btn" data-category="academic">Academic Diplomas (47)</button>
        <button type="button" class="course-filter-btn" data-category="mom">Singapore MOM Safety (24)</button>
      </div>

      <!-- Search Box -->
      <div class="course-search-box">
        <span class="search-icon">{ICONS['search']}</span>
        <input type="text" id="courseSearchInput" placeholder="Search by course name, domain, or code (e.g., CSOC, Civil, Management)..." aria-label="Search courses">
      </div>

      <div style="text-align:center; margin-bottom:28px;">
        <span id="courseResultCount" style="font-size:14px; font-weight:600; color:var(--color-secondary-text);">71 programmes found</span>
      </div>

      <!-- Course Cards Grid -->
      <div class="course-grid">
{course_cards_html}      </div>
    </div>
  </section>

{footer}
</body>
</html>"""

    with open(os.path.join(TARGET_DIR, "courses.html"), "w", encoding="utf-8") as f:
        f.write(body)
    print("Built courses.html")

# ==============================================================================
# 5. BUILD industries.html (INDUSTRIES & SOLUTIONS)
# ==============================================================================
def build_industries():
    head = get_page_head(
        "Industries & Solutions",
        "Discover how Haditech Pte Ltd provides tailored digital, advisory, and operational solutions for SMEs, startups, corporate firms, and B2B traders."
    )
    header = get_header("industries")
    hero = get_subpage_hero(
        "TARGET SECTORS &bull; TAILORED ADVISORY",
        "Industries &amp; Solutions",
        "Delivering sector-specific insights and digital capabilities designed for businesses navigating the Singapore marketplace.",
        "industries"
    )
    footer = get_footer()

    industries = DATA.get("industries_supported", [])

    body = f"""{head}
{header}
{hero}

  <section class="section bg-white">
    <div class="container">
      <div class="section-header centered">
        <span class="section-tag">Sector Focus</span>
        <h2 class="section-title">Who We Support</h2>
        <div class="blue-divider"></div>
        <p class="section-subtitle">
          Every industry encounters distinct operational constraints and market opportunities. We adapt our solutions to fit your commercial landscape.
        </p>
      </div>

      <div class="card-grid-3" style="grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));">
        <!-- Sector 1 -->
        <div class="feature-card">
          <div style="font-size:12px; font-weight:700; color:#2455D6; background:#EEF4FF; padding:4px 12px; border-radius:999px; display:inline-block; margin-bottom:14px;">Sector 01</div>
          <h3 class="feature-card-title">{industries[0].get('name')}</h3>
          <p class="feature-card-desc">
            {industries[0].get('focus')}
          </p>
          <div class="feature-card-footer">
            <a href="contact.html" class="btn-card-action">Discuss SME Solutions &rarr;</a>
          </div>
        </div>

        <!-- Sector 2 -->
        <div class="feature-card">
          <div style="font-size:12px; font-weight:700; color:#2455D6; background:#EEF4FF; padding:4px 12px; border-radius:999px; display:inline-block; margin-bottom:14px;">Sector 02</div>
          <h3 class="feature-card-title">{industries[1].get('name')}</h3>
          <p class="feature-card-desc">
            {industries[1].get('focus')}
          </p>
          <div class="feature-card-footer">
            <a href="contact.html" class="btn-card-action">Discuss Startup Support &rarr;</a>
          </div>
        </div>

        <!-- Sector 3 -->
        <div class="feature-card">
          <div style="font-size:12px; font-weight:700; color:#2455D6; background:#EEF4FF; padding:4px 12px; border-radius:999px; display:inline-block; margin-bottom:14px;">Sector 03</div>
          <h3 class="feature-card-title">{industries[2].get('name')}</h3>
          <p class="feature-card-desc">
            {industries[2].get('focus')}
          </p>
          <div class="feature-card-footer">
            <a href="contact.html" class="btn-card-action">Discuss Corporate Strategy &rarr;</a>
          </div>
        </div>

        <!-- Sector 4 -->
        <div class="feature-card">
          <div style="font-size:12px; font-weight:700; color:#2455D6; background:#EEF4FF; padding:4px 12px; border-radius:999px; display:inline-block; margin-bottom:14px;">Sector 04</div>
          <h3 class="feature-card-title">{industries[3].get('name')}</h3>
          <p class="feature-card-desc">
            {industries[3].get('focus')}
          </p>
          <div class="feature-card-footer">
            <a href="contact.html" class="btn-card-action">Discuss B2B Solutions &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- STRATEGIC ENGAGEMENT HIGHLIGHT -->
  <section class="section bg-light-blue">
    <div class="container">
      <div class="split-layout">
        <div class="split-text-wrap">
          <span class="section-tag">Value Creation</span>
          <h2 class="section-title">Built for Singapore's Competitive Market</h2>
          <div class="blue-divider"></div>
          <p style="font-size:1.05rem; color:var(--color-main-text); margin-bottom:16px; line-height:1.75;">
            Operating successfully in Singapore requires agility, technological adaptability, and compliance with statutory industry benchmarks.
          </p>
          <p style="color:var(--color-secondary-text); margin-bottom:16px; line-height:1.75;">
            Haditech bridges the gap between high-level business strategy and on-the-ground digital execution, ensuring that investments in marketing, technology, and staff capability yield measurable returns.
          </p>
          <div style="margin-top:24px;">
            <a href="contact.html" class="btn btn-royal">Book a Strategy Session &rarr;</a>
          </div>
        </div>

        <div class="split-image-wrap">
          <div class="split-image-frame">
            <img src="assets/images/hero-strategy.jpg" alt="Strategic Enterprise Planning">
          </div>
        </div>
      </div>
    </div>
  </section>

{footer}
</body>
</html>"""

    with open(os.path.join(TARGET_DIR, "industries.html"), "w", encoding="utf-8") as f:
        f.write(body)
    print("Built industries.html")

# ==============================================================================
# 6. BUILD contact.html (CONTACT US)
# ==============================================================================
def build_contact():
    head = get_page_head(
        "Contact Us & Singapore Office",
        "Get in touch with Haditech Pte Ltd in Singapore. Reach our advisory team via direct WhatsApp or submit an enquiry."
    )
    header = get_header("contact")
    hero = get_subpage_hero(
        "SINGAPORE OFFICE &bull; DIRECT ENQUIRIES",
        "Contact Haditech Pte Ltd",
        "Connect with our Singapore advisory team to discuss digital solutions, business management consulting, or training programmes.",
        "contact"
    )
    footer = get_footer()

    body = f"""{head}
{header}
{hero}

  <section class="section bg-white">
    <div class="container">
      <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap:48px; align-items:start;">
        <!-- Left Column: Contact Cards & Info -->
        <div>
          <span class="section-tag">Reach Our Team</span>
          <h2 class="section-title" style="margin-bottom:14px;">Let's Discuss Your Next Move</h2>
          <div class="blue-divider" style="margin-bottom:24px;"></div>
          <p style="color:var(--color-secondary-text); font-size:1.05rem; line-height:1.75; margin-bottom:32px;">
            Have an enquiry regarding our consulting advisory, web solutions, digital marketing campaigns, or course enrolments? Reach out via our direct WhatsApp channel or submit the online form.
          </p>

          <div style="display:flex; flex-direction:column; gap:20px; margin-bottom:32px;">
            <!-- Card 1: Phone & WhatsApp -->
            <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:14px; padding:20px; display:flex; gap:16px; align-items:center;">
              <div style="width:48px; height:48px; border-radius:50%; background:#25D366; color:#fff; display:flex; align-items:center; justify-content:center; flex-shrink:0;">
                {ICONS['whatsapp']}
              </div>
              <div>
                <div style="font-size:12px; font-weight:700; text-transform:uppercase; color:#64748B;">Direct Line &amp; WhatsApp</div>
                <div style="font-size:18px; font-weight:700; color:#0B1B45;">
                  <a href="https://wa.me/6597301013" target="_blank" rel="noopener noreferrer" style="color:#0B1B45; text-decoration:none;">+65 97301013</a>
                </div>
                <div style="font-size:13px; color:#25D366; font-weight:600;">Available on WhatsApp Chat</div>
              </div>
            </div>

            <!-- Card 2: Jurisdiction -->
            <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:14px; padding:20px; display:flex; gap:16px; align-items:center;">
              <div style="width:48px; height:48px; border-radius:50%; background:#EEF4FF; color:#2455D6; display:flex; align-items:center; justify-content:center; flex-shrink:0;">
                {ICONS['pin']}
              </div>
              <div>
                <div style="font-size:12px; font-weight:700; text-transform:uppercase; color:#64748B;">Operating Location</div>
                <div style="font-size:18px; font-weight:700; color:#0B1B45;">Singapore</div>
                <div style="font-size:13px; color:#64748B;">Registered Enterprise Entity</div>
              </div>
            </div>

            <!-- Card 3: Hours -->
            <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:14px; padding:20px; display:flex; gap:16px; align-items:center;">
              <div style="width:48px; height:48px; border-radius:50%; background:#EEF4FF; color:#2455D6; display:flex; align-items:center; justify-content:center; flex-shrink:0;">
                {ICONS['clock']}
              </div>
              <div>
                <div style="font-size:12px; font-weight:700; text-transform:uppercase; color:#64748B;">Operating Hours</div>
                <div style="font-size:16px; font-weight:700; color:#0B1B45;">Mon &ndash; Fri &bull; 9:00 AM &ndash; 6:00 PM (SGT)</div>
                <div style="font-size:13px; color:#64748B;">Closed on Singapore Public Holidays</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Right Column: Interactive Form -->
        <div style="background:#fff; border-radius:20px; border:1px solid #E2E8F0; box-shadow:0 12px 36px rgba(11,27,69,0.08); padding:36px;">
          <h3 style="font-family:'Playfair Display', serif; font-size:1.6rem; color:#0B1B45; margin-bottom:8px;">Send an Online Enquiry</h3>
          <p style="color:var(--color-secondary-text); font-size:14px; margin-bottom:24px;">
            Fill out the details below. Our team responds promptly.
          </p>

          <form id="haditechContactForm">
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:16px;">
              <div>
                <label style="display:block; font-size:13px; font-weight:600; color:#0B1B45; margin-bottom:6px;">Your Name *</label>
                <input type="text" name="name" required placeholder="John Doe" style="width:100%; padding:12px 14px; border-radius:8px; border:1px solid #CBD5E1; font-size:14px; outline:none;">
              </div>
              <div>
                <label style="display:block; font-size:13px; font-weight:600; color:#0B1B45; margin-bottom:6px;">Company Name</label>
                <input type="text" name="company" placeholder="Acme Pte Ltd" style="width:100%; padding:12px 14px; border-radius:8px; border:1px solid #CBD5E1; font-size:14px; outline:none;">
              </div>
            </div>

            <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:16px;">
              <div>
                <label style="display:block; font-size:13px; font-weight:600; color:#0B1B45; margin-bottom:6px;">Email Address *</label>
                <input type="email" name="email" required placeholder="john@example.com" style="width:100%; padding:12px 14px; border-radius:8px; border:1px solid #CBD5E1; font-size:14px; outline:none;">
              </div>
              <div>
                <label style="display:block; font-size:13px; font-weight:600; color:#0B1B45; margin-bottom:6px;">Contact Number</label>
                <input type="tel" name="phone" placeholder="+65 ..." style="width:100%; padding:12px 14px; border-radius:8px; border:1px solid #CBD5E1; font-size:14px; outline:none;">
              </div>
            </div>

            <div style="margin-bottom:16px;">
              <label style="display:block; font-size:13px; font-weight:600; color:#0B1B45; margin-bottom:6px;">Service of Interest</label>
              <select name="service" style="width:100%; padding:12px 14px; border-radius:8px; border:1px solid #CBD5E1; font-size:14px; outline:none; background:#fff;">
                <option value="Digital Marketing & Advertising">Digital Marketing &amp; Advertising</option>
                <option value="Business Management Consultancy">Business Management Consultancy</option>
                <option value="IT & Digital Solutions">IT &amp; Digital Solutions</option>
                <option value="Academic Diplomas (47 Programmes)">Academic Diplomas (47 Programmes)</option>
                <option value="Singapore MOM Workplace Safety (24 Courses)">Singapore MOM Workplace Safety (24 Courses)</option>
                <option value="Multiple Services">Multiple Services / General Enquiry</option>
              </select>
            </div>

            <div style="margin-bottom:24px;">
              <label style="display:block; font-size:13px; font-weight:600; color:#0B1B45; margin-bottom:6px;">Your Message / Objectives *</label>
              <textarea name="message" rows="4" required placeholder="Tell us about your business goals, timeline, or course questions..." style="width:100%; padding:12px 14px; border-radius:8px; border:1px solid #CBD5E1; font-size:14px; outline:none; resize:vertical;"></textarea>
            </div>

            <button type="submit" class="btn btn-royal btn-pill" style="width:100%; padding:14px; font-size:15px; cursor:pointer;">
              Submit Enquiry via WhatsApp &rarr;
            </button>

            <div id="formStatusMsg"></div>
          </form>
        </div>
      </div>
    </div>
  </section>

{footer}
</body>
</html>"""

    with open(os.path.join(TARGET_DIR, "contact.html"), "w", encoding="utf-8") as f:
        f.write(body)
    print("Built contact.html")

if __name__ == "__main__":
    build_index()
    build_about()
    build_services()
    build_courses()
    build_industries()
    build_contact()
    print("ALL 6 PAGES GENERATED SUCCESSFULLY!")
