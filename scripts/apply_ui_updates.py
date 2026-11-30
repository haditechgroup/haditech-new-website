"""
apply_ui_updates.py
Updates header (larger logo, no PTE LTD — SINGAPORE, single Contact Us button),
footer (no PTE LTD — SINGAPORE), industries.html (removes Retail & Trading),
services.html (adds img-contain-frame to wide service-it.jpg), and
about.html (upgrades Mission & Vision, Core Principles, and 3-Step cards).
"""
import os
import re

ROOT = r"c:\Users\Acer\Music\Singapore-Audit-Website-Redesign"
PAGES = ["index.html", "about.html", "services.html", "courses.html", "industries.html", "contact.html"]

for fn in PAGES:
    p = os.path.join(ROOT, fn)
    txt = open(p, encoding="utf-8").read()
    # 1. Remove PTE LTD — SINGAPORE from header & footer
    txt = re.sub(r'\s*<span class="brand-descriptor">[^<]*</span>', "", txt)
    txt = re.sub(r'\s*<div class="footer-descriptor">[^<]*</div>', "", txt)
    # 2. Replace desktop Contact nav-link inside nav-menu with mobile-only Contact link
    txt = re.sub(
        r'<a href="contact\.html" class="nav-link(?:\s+active)?">Contact(?: Us)?</a>',
        '<a href="contact.html" class="nav-link nav-menu-contact-mobile">Contact Us</a>',
        txt,
    )
    open(p, "w", encoding="utf-8").write(txt)
    print("Header/Footer updated:", fn)

# 3. Remove Retail & Trading Businesses from industries.html and switch card-grid-4 -> card-grid-3
ind_path = os.path.join(ROOT, "industries.html")
ind_txt = open(ind_path, encoding="utf-8").read()
ind_txt = ind_txt.replace('<div class="card-grid-4" style="gap:24px;">', '<div class="card-grid-3" style="gap:24px;">')
ind_txt = re.sub(
    r'\s*<div class="industry-card">\s*<div class="industry-card-media">\s*<img src="assets/images/industry-retail\.jpg"[\s\S]*?</div>\s*</div>\s*</div>',
    "",
    ind_txt,
)
# Fallback regex if closing div count differs
ind_txt = re.sub(
    r'\s*<div class="industry-card">\s*<div class="industry-card-media">\s*<img src="assets/images/industry-retail\.jpg"[\s\S]*?Discuss Solutions &rarr;</a>\s*</div>\s*</div>',
    "",
    ind_txt,
)
open(ind_path, "w", encoding="utf-8").write(ind_txt)
print("industries.html Retail & Trading removed. Remaining industry-card count:", ind_txt.count('class="industry-card"'))

# 4. services.html: add img-contain-frame on service-it.jpg so 1735x906 never crops
srv_path = os.path.join(ROOT, "services.html")
srv_txt = open(srv_path, encoding="utf-8").read()
srv_txt = srv_txt.replace(
    '<div class="split-image-frame" style="min-height:360px;aspect-ratio:4/3;">\n            <img src="assets/images/service-it.jpg"',
    '<div class="split-image-frame img-contain-frame" style="min-height:320px;aspect-ratio:3/2;">\n            <img src="assets/images/service-it.jpg"',
)
srv_txt = srv_txt.replace('style="min-height:360px;aspect-ratio:4/3;"', 'style="min-height:320px;aspect-ratio:3/2;"')
open(srv_path, "w", encoding="utf-8").write(srv_txt)
print("services.html image containers updated.")

# 5. about.html: upgrade Mission & Vision, Core Principles, and 3-Step Approach
abt_path = os.path.join(ROOT, "about.html")
abt_txt = open(abt_path, encoding="utf-8").read()

new_mv_and_principles = """  <!-- MISSION & VISION (Premium Visually Distinct Cards) -->
  <section class="section mv-section-bg">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">GUIDING PURPOSE</span>
        <h2 class="section-title">Mission &amp; Vision</h2>
        <p class="section-lead" style="margin:0 auto;">Our corporate purpose and long-term commitment to Singapore organisations and learners.</p>
      </div>
      <div class="card-grid-2" style="max-width:1020px;margin:0 auto;gap:32px;align-items:stretch;">
        <div class="mv-card mv-card-mission">
          <div class="mv-card-header">
            <div class="mv-icon-box mv-icon-mission">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>
            </div>
            <span class="section-badge" style="margin-bottom:0;">CORPORATE MISSION</span>
          </div>
          <h3 class="mv-card-title">Our Mission</h3>
          <p class="mv-card-text">
            To provide practical business and digital solutions that support our clients&apos; growth, operational efficiency and long-term development.
          </p>
        </div>
        <div class="mv-card mv-card-vision">
          <div class="mv-card-header">
            <div class="mv-icon-box mv-icon-vision">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
            </div>
            <span class="section-badge" style="margin-bottom:0;">STRATEGIC VISION</span>
          </div>
          <h3 class="mv-card-title">Our Vision</h3>
          <p class="mv-card-text">
            To be a trusted business partner for organisations seeking to improve their operations, strengthen their digital presence and embrace new business opportunities.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- OUR CORE PRINCIPLES (Premium 4-card grid with icons) -->
  <section class="section bg-white">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">WHAT DRIVES US</span>
        <h2 class="section-title">Our Core Principles</h2>
        <p class="section-lead" style="margin:0 auto;">The foundational principles underpinning our client partnerships, professional advisory, and daily conduct.</p>
      </div>
      <div class="card-grid-4" style="gap:24px;">
        <div class="principle-card">
          <div class="principle-top-row">
            <div class="principle-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
            </div>
            <span class="section-badge tabular-nums" style="margin-bottom:0;font-size:0.7rem;padding:4px 10px;">01 &bull; Focus</span>
          </div>
          <h3 class="principle-card-title">Client Focus</h3>
          <p class="principle-card-desc">Understanding business requirements before recommending solutions that align with each client&apos;s objectives.</p>
          <div class="principle-card-footer">Client-Centred Advisory</div>
        </div>
        <div class="principle-card">
          <div class="principle-top-row">
            <div class="principle-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
            </div>
            <span class="section-badge tabular-nums" style="margin-bottom:0;font-size:0.7rem;padding:4px 10px;">02 &bull; Growth</span>
          </div>
          <h3 class="principle-card-title">Innovation</h3>
          <p class="principle-card-desc">Exploring relevant digital tools, methods and opportunities that can support sustainable business development.</p>
          <div class="principle-card-footer">Digital Acceleration</div>
        </div>
        <div class="principle-card">
          <div class="principle-top-row">
            <div class="principle-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/></svg>
            </div>
            <span class="section-badge tabular-nums" style="margin-bottom:0;font-size:0.7rem;padding:4px 10px;">03 &bull; Trust</span>
          </div>
          <h3 class="principle-card-title">Integrity</h3>
          <p class="principle-card-desc">Maintaining clear communication, professional conduct and transparent working relationships at every stage.</p>
          <div class="principle-card-footer">Transparent Partnership</div>
        </div>
        <div class="principle-card">
          <div class="principle-top-row">
            <div class="principle-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>
            </div>
            <span class="section-badge tabular-nums" style="margin-bottom:0;font-size:0.7rem;padding:4px 10px;">04 &bull; Quality</span>
          </div>
          <h3 class="principle-card-title">Continuous Improvement</h3>
          <p class="principle-card-desc">Encouraging practical improvements in business processes, operational efficiency and digital capabilities.</p>
          <div class="principle-card-footer">Ongoing Optimisation</div>
        </div>
      </div>
    </div>
  </section>

  <!-- 3-STEP ENGAGEMENT APPROACH -->
  <section class="section mv-section-bg">
    <div class="container">
      <div class="section-header" style="text-align:center;margin-bottom:48px;">
        <span class="section-badge">OUR METHODOLOGY</span>
        <h2 class="section-title">3-Step Engagement Approach</h2>
        <p class="section-lead" style="margin:0 auto;">A straightforward consulting framework ensuring your objectives translate into practical, measurable outcomes.</p>
      </div>
      <div class="card-grid-3" style="gap:28px;">
        <div class="step-card">
          <div class="step-top-row">
            <span class="section-badge tabular-nums" style="margin-bottom:0;">Step 01</span>
            <div class="step-icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg></div>
          </div>
          <h3 style="font-family:var(--font-serif);font-size:1.3rem;color:var(--color-deep-navy);margin-bottom:12px;">Understand Your Objectives</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">Discuss your business goals, challenges and priorities to establish a clear understanding of your requirements.</p>
        </div>
        <div class="step-card step-card-featured">
          <div class="step-top-row">
            <span class="section-badge tabular-nums" style="margin-bottom:0;background:var(--color-primary);color:#fff;border-color:var(--color-primary);">Step 02</span>
            <div class="step-icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7c.7.5 1 1.2 1 2h6c0-.8.3-1.5 1-2A7 7 0 0 0 12 2z"/></svg></div>
          </div>
          <h3 style="font-family:var(--font-serif);font-size:1.3rem;color:var(--color-deep-navy);margin-bottom:12px;">Identify Opportunities</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">Explore suitable digital, business and technology opportunities based on your operational requirements.</p>
        </div>
        <div class="step-card">
          <div class="step-top-row">
            <span class="section-badge tabular-nums" style="margin-bottom:0;">Step 03</span>
            <div class="step-icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg></div>
          </div>
          <h3 style="font-family:var(--font-serif);font-size:1.3rem;color:var(--color-deep-navy);margin-bottom:12px;">Recommend Solutions</h3>
          <p style="color:var(--color-secondary-text);font-size:0.95rem;line-height:1.7;margin:0;">Identify relevant services and practical solutions aligned with your needs, priorities and resources.</p>
        </div>
      </div>
    </div>
  </section>"""

abt_txt = re.sub(
    r'  <!-- MISSION & VISION[\s\S]*?(?=  <!-- FIND US IN SINGAPORE)',
    new_mv_and_principles + "\n\n",
    abt_txt,
)
open(abt_path, "w", encoding="utf-8").write(abt_txt)
print("about.html Mission/Vision, Core Principles, and 3-Step upgraded.")
