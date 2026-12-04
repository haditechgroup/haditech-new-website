/**
 * HADITECH PTE LTD - SINGAPORE CORPORATE WEBSITE
 * Clean, lightweight vanilla JavaScript:
 * - Sticky navigation & mobile drawer + dropdown accessibility
 * - Hero slideshow
 * - Course search, category filters & programme detail modal
 * - Contact form validation, URL service pre-selection & WhatsApp enquiry
 * - Smooth anchor scrolling
 */

document.addEventListener('DOMContentLoaded', function () {
  initNavbar();
  initHeroSlideshow();
  initCourseFilters();
  initCourseModal();
  initServicePreselect();
  initContactForm();
  initSmoothScroll();
  initFooterSocials();
  initMultilingualWelcome();
});

/* ==========================================================================
   1. NAVBAR & MOBILE DRAWER
   ========================================================================== */
function initNavbar() {
  const header = document.querySelector('.header-nav, .site-header');
  const toggleBtn = document.querySelector('.nav-mobile-toggle, .menu-toggle');
  const navMenu = document.querySelector('.nav-menu');
  const dropdownToggles = document.querySelectorAll('.dropdown-toggle-btn');

  window.addEventListener('scroll', function () {
    if (!header) return;
    header.classList.toggle('scrolled', window.scrollY > 20);
  }, { passive: true });

  if (toggleBtn && navMenu) {
    toggleBtn.addEventListener('click', function () {
      const isOpen = navMenu.classList.toggle('is-open');
      toggleBtn.classList.toggle('is-active', isOpen);
      toggleBtn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      document.body.classList.toggle('menu-open', isOpen);
    });

    document.addEventListener('click', function (e) {
      if (header && !header.contains(e.target) && navMenu.classList.contains('is-open')) {
        navMenu.classList.remove('is-open');
        toggleBtn.classList.remove('is-active');
        toggleBtn.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('menu-open');
      }
    });
  }

  dropdownToggles.forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      const parentDropdown = btn.closest('.nav-item-dropdown');
      const isExpanded = btn.getAttribute('aria-expanded') === 'true';

      dropdownToggles.forEach(function (otherBtn) {
        if (otherBtn !== btn) {
          otherBtn.setAttribute('aria-expanded', 'false');
          const otherParent = otherBtn.closest('.nav-item-dropdown');
          if (otherParent) otherParent.classList.remove('dropdown-open');
        }
      });

      btn.setAttribute('aria-expanded', !isExpanded ? 'true' : 'false');
      if (parentDropdown) {
        parentDropdown.classList.toggle('dropdown-open', !isExpanded);
      }
    });
  });

  // Close mobile drawer when any navigation link (including submenu links) is clicked
  if (toggleBtn && navMenu) {
    navMenu.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        if (navMenu.classList.contains('is-open')) {
          navMenu.classList.remove('is-open');
          toggleBtn.classList.remove('is-active');
          toggleBtn.setAttribute('aria-expanded', 'false');
          document.body.classList.remove('menu-open');
        }
      });
    });
  }
}

/* ==========================================================================
   2. HERO CAROUSEL / SLIDESHOW
   ========================================================================== */
function initHeroSlideshow() {
  const carousel = document.querySelector('.hero-carousel');
  const slides = carousel ? Array.from(carousel.querySelectorAll('.hero-carousel-slide')) : [];
  const prevBtn = carousel ? carousel.querySelector('.hero-carousel-arrow.prev') : null;
  const nextBtn = carousel ? carousel.querySelector('.hero-carousel-arrow.next') : null;
  const dotsWrap = carousel ? carousel.querySelector('.hero-carousel-dots') : null;
  const dots = carousel ? Array.from(carousel.querySelectorAll('.hero-carousel-dot')) : [];
  const SLIDE_DURATION = 5000; // 5 seconds per slide
  const FADE_DURATION = 820;   // slightly longer than the 800ms CSS opacity fade

  if (!slides.length) return;

  // Preload every photograph so the fade never reveals an empty frame.
  slides.forEach(function (slide) {
    const source = slide.currentSrc || slide.src;
    if (source) {
      const preloadedImage = new Image();
      preloadedImage.src = source;
    }
  });

  // When only one approved slide remains, present it cleanly as a static hero.
  if (slides.length === 1) {
    slides[0].classList.add('active');
    if (carousel) carousel.dataset.active = '0';
    if (prevBtn) prevBtn.style.display = 'none';
    if (nextBtn) nextBtn.style.display = 'none';
    if (dotsWrap) dotsWrap.style.display = 'none';
    return;
  }

  let current = Math.max(0, slides.findIndex(function (slide) {
    return slide.classList.contains('active');
  }));
  let timer = null;

  slides[current].classList.add('active');
  if (carousel) carousel.dataset.active = String(current);

  function applySlidePos(slide) {
    let pos = slide.getAttribute('data-pos');
    if (window.matchMedia('(max-width: 768px)').matches) {
      pos = slide.getAttribute('data-pos-mobile') || pos;
    }
    if (pos) {
      slide.style.objectPosition = pos;
      slide.style.backgroundPosition = pos;
    }
  }

  function clearLeavingSlides(except) {
    slides.forEach(function (slide) {
      if (slide !== except) slide.classList.remove('leaving');
    });
  }

  function goToSlide(index) {
    const next = (index + slides.length) % slides.length;
    if (next === current) return;

    // The first slide only skips the fade on initial page load.
    if (slides[0]) slides[0].classList.remove('initial');

    const outgoing = slides[current];
    clearLeavingSlides(outgoing);
    outgoing.classList.remove('active');
    outgoing.classList.add('leaving');

    if (dots[current]) {
      dots[current].classList.remove('active');
      dots[current].removeAttribute('aria-current');
    }

    current = next;
    const incoming = slides[current];
    incoming.classList.remove('leaving');
    incoming.classList.add('active');
    if (carousel) carousel.dataset.active = String(current);
    if (dots[current]) {
      dots[current].classList.add('active');
      dots[current].setAttribute('aria-current', 'true');
    }
    applySlidePos(incoming);

    window.setTimeout(function () {
      outgoing.classList.remove('leaving');
    }, FADE_DURATION);
  }

  // Apply every slide's individual framing on load, and keep it correct on resize.
  function applyAllSlidePositions() {
    slides.forEach(applySlidePos);
  }
  applyAllSlidePositions();
  window.addEventListener('resize', applyAllSlidePositions, { passive: true });

  function resetTimer() {
    if (timer) clearInterval(timer);
    timer = setInterval(function () {
      goToSlide(current + 1);
    }, SLIDE_DURATION);
  }

  if (prevBtn) {
    prevBtn.addEventListener('click', function () {
      goToSlide(current - 1);
      resetTimer();
    });
  }
  if (nextBtn) {
    nextBtn.addEventListener('click', function () {
      goToSlide(current + 1);
      resetTimer();
    });
  }
  dots.forEach(function (dot, idx) {
    dot.addEventListener('click', function () {
      goToSlide(idx);
      resetTimer();
    });
  });

  resetTimer();
}

/* ==========================================================================
   3. COURSE FILTER TABS, SUB-CATEGORY FILTERS & SEARCH (Listed Partner Programmes)
   ========================================================================== */
function initCourseFilters() {
  const filterBtns = document.querySelectorAll('.course-filter-btn');
  const subfilterBtns = document.querySelectorAll('.course-subfilter-btn');
  const academicPanel = document.getElementById('academicSubfilters');
  const momPanel = document.getElementById('momSubfilters');
  const courseCards = document.querySelectorAll('.course-card');
  const searchInput = document.getElementById('courseSearchInput');
  const clearBtn = document.getElementById('courseSearchClearBtn');
  const emptyState = document.getElementById('courseEmptyState');
  const resetBtn = document.getElementById('resetCourseSearchBtn');
  const countDisplay = document.getElementById('courseResultCount');

  if (!courseCards.length) return;

  let activeCategory = 'all';
  let activeSubcat = 'all';

  function syncSubpanels() {
    if (academicPanel) {
      academicPanel.style.display = (activeCategory === 'academic') ? '' : 'none';
    }
    if (momPanel) {
      momPanel.style.display = (activeCategory === 'mom') ? '' : 'none';
    }
  }

  function applyFilters() {
    const searchQuery = (searchInput ? searchInput.value : '').toLowerCase().trim();
    let visibleCount = 0;

    courseCards.forEach(function (card) {
      const category = card.getAttribute('data-category') || '';
      const subcat = card.getAttribute('data-subcat') || '';
      const keywords = (card.getAttribute('data-keywords') || '').toLowerCase();
      const text = card.textContent.toLowerCase() + ' ' + keywords;

      const matchesCat = (activeCategory === 'all') || (category === activeCategory);
      const matchesSub = (activeSubcat === 'all') || (subcat === activeSubcat);
      const matchesSearch = !searchQuery || text.indexOf(searchQuery) !== -1;

      if (matchesCat && matchesSub && matchesSearch) {
        card.style.display = '';
        visibleCount++;
      } else {
        card.style.display = 'none';
      }
    });

    if (countDisplay) {
      countDisplay.textContent = visibleCount + ' programme' + (visibleCount === 1 ? '' : 's') + ' found';
    }
    if (clearBtn) {
      clearBtn.style.display = searchQuery ? 'inline-flex' : 'none';
    }
    if (emptyState) {
      emptyState.style.display = (visibleCount === 0) ? 'block' : 'none';
    }
  }

  function setPrimaryCategory(cat) {
    activeCategory = cat;
    activeSubcat = 'all';
    filterBtns.forEach(function (b) {
      b.classList.toggle('active', b.getAttribute('data-category') === cat);
    });
    subfilterBtns.forEach(function (sb) {
      sb.classList.toggle('active', sb.getAttribute('data-subcat') === 'all');
    });
    syncSubpanels();
    applyFilters();
  }

  function applyHashCategory() {
    const hash = window.location.hash;
    const hashMap = {
      '#mom-safety': ['mom', 'all'],
      '#academic-diplomas': ['academic', 'all'],
      '#engineering': ['academic', 'engineering'],
      '#management': ['academic', 'management'],
      '#healthcare': ['academic', 'healthcare'],
      '#wsq-manager': ['mom', 'wsq-manager'],
      '#wsq-supervisors': ['mom', 'wsq-supervisors'],
      '#wsq-workers': ['mom', 'wsq-workers'],
      '#operators': ['mom', 'operators'],
      '#recertification': ['mom', 'recertification'],
      '#lsp': ['mom', 'lsp']
    };
    const match = hashMap[hash];
    if (!match) return;

    setPrimaryCategory(match[0]);
    if (match[1] !== 'all') {
      activeSubcat = match[1];
      subfilterBtns.forEach(function (sb) {
        const isTarget = sb.getAttribute('data-parent') === match[0] && sb.getAttribute('data-subcat') === match[1];
        sb.classList.toggle('active', isTarget);
      });
      applyFilters();
    }
    const directory = document.getElementById('course-directory');
    if (directory) {
      setTimeout(function () {
        directory.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }, 60);
    }
  }

  syncSubpanels();
  applyHashCategory();
  window.addEventListener('hashchange', applyHashCategory);

  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      setPrimaryCategory(btn.getAttribute('data-category') || 'all');
    });
  });

  subfilterBtns.forEach(function (sb) {
    sb.addEventListener('click', function () {
      const parentCat = sb.getAttribute('data-parent') || 'academic';
      const subcat = sb.getAttribute('data-subcat') || 'all';

      activeCategory = parentCat;
      activeSubcat = subcat;

      filterBtns.forEach(function (b) {
        b.classList.toggle('active', b.getAttribute('data-category') === parentCat);
      });
      subfilterBtns.forEach(function (other) {
        if (other.getAttribute('data-parent') === parentCat) {
          other.classList.toggle('active', other === sb);
        }
      });

      syncSubpanels();
      applyFilters();
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', applyFilters);
  }
  if (clearBtn && searchInput) {
    clearBtn.addEventListener('click', function () {
      searchInput.value = '';
      applyFilters();
      searchInput.focus();
    });
  }
  if (resetBtn) {
    resetBtn.addEventListener('click', function () {
      if (searchInput) searchInput.value = '';
      setPrimaryCategory('all');
    });
  }
}

/* ==========================================================================
   4. COURSE DETAIL MODAL
   ========================================================================== */
function initCourseModal() {
  const modal = document.getElementById('courseDetailModal');
  if (!modal) return;

  const closeBtn = modal.querySelector('.course-modal-close');
  const imgWrapEl = document.getElementById('modalCourseImgWrap');
  const imgEl = document.getElementById('modalCourseImg');
  const badgeEl = document.getElementById('modalCourseBadge');
  const titleEl = document.getElementById('modalCourseTitle');
  const metaEl = document.getElementById('modalCourseMeta');
  const factsEl = document.getElementById('modalCourseFacts');
  const overviewEl = document.getElementById('modalCourseOverview');
  const skillsEl = document.getElementById('modalCourseSkills');
  const audienceEl = document.getElementById('modalCourseAudience');
  const contextEl = document.getElementById('modalCourseContext');
  const waBtn = document.getElementById('modalCourseWaBtn');

  function closeModal() {
    modal.classList.remove('is-open');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('.btn-course-details').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const card = btn.closest('.course-card');
      if (!card) return;

      const title = card.getAttribute('data-title') || '';
      const badge = card.getAttribute('data-badge') || '';
      const meta = card.getAttribute('data-meta') || '';
      const img = card.getAttribute('data-img') || '';
      const duration = card.getAttribute('data-duration') || '';
      const overview = card.getAttribute('data-overview') || '';
      const skills = (card.getAttribute('data-skills') || '').split('|').filter(Boolean);
      const audience = card.getAttribute('data-audience') || '';
      const context = card.getAttribute('data-context') || '';
      const waHref = card.getAttribute('data-wa') || 'https://wa.me/6597301013';

      if (imgWrapEl && imgEl) {
        if (img) {
          imgEl.setAttribute('src', img);
          imgEl.setAttribute('alt', title);
          imgWrapEl.style.display = 'block';
        } else {
          imgWrapEl.style.display = 'none';
        }
      }
      if (badgeEl) badgeEl.textContent = badge;
      if (titleEl) titleEl.textContent = title;
      if (metaEl) metaEl.textContent = meta;

      if (factsEl) {
        factsEl.innerHTML = '';
        if (duration) {
          const dChip = document.createElement('span');
          dChip.className = 'course-info-chip';
          dChip.textContent = 'Indicative Duration: ' + duration;
          factsEl.appendChild(dChip);
        }
        factsEl.style.display = duration ? 'flex' : 'none';
      }

      if (overviewEl) overviewEl.textContent = overview;
      if (audienceEl) audienceEl.textContent = audience;
      if (contextEl) contextEl.innerHTML = context;
      if (waBtn) waBtn.setAttribute('href', waHref);

      if (skillsEl) {
        skillsEl.innerHTML = '';
        skills.forEach(function (s) {
          const li = document.createElement('li');
          li.textContent = s;
          skillsEl.appendChild(li);
        });
      }

      modal.classList.add('is-open');
      document.body.style.overflow = 'hidden';
    });
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', closeModal);
  }
  modal.addEventListener('click', function (e) {
    if (e.target === modal) closeModal();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && modal.classList.contains('is-open')) {
      closeModal();
    }
  });
}

/* ==========================================================================
   5. CONTACT FORM PRE-SELECT SERVICE FROM URL QUERY (?service=...)
   ========================================================================== */
function initServicePreselect() {
  const selectEl = document.querySelector('#haditechContactForm select[name="service"]');
  if (!selectEl) return;

  const params = new URLSearchParams(window.location.search);
  const serviceParam = params.get('service');
  if (!serviceParam) return;

  const normalized = serviceParam.toLowerCase();
  for (let i = 0; i < selectEl.options.length; i++) {
    const optVal = selectEl.options[i].value.toLowerCase();
    const optText = selectEl.options[i].text.toLowerCase();
    if (optVal.indexOf(normalized) !== -1 || optText.indexOf(normalized) !== -1) {
      selectEl.selectedIndex = i;
      break;
    }
  }
}

/* ==========================================================================
   6. CONTACT FORM VALIDATION & WHATSAPP SUBMISSION
   ========================================================================== */
function initContactForm() {
  const form = document.getElementById('haditechContactForm');
  if (!form) return;

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    const statusMsg = document.getElementById('formStatusMsg');

    const name = (form.querySelector('[name="name"]')?.value || '').trim();
    const company = (form.querySelector('[name="company"]')?.value || '').trim() || 'Not specified';
    const email = (form.querySelector('[name="email"]')?.value || '').trim();
    const phone = (form.querySelector('[name="phone"]')?.value || '').trim() || 'Not specified';
    const service = (form.querySelector('[name="service"]')?.value || '').trim() || 'General Enquiry';
    const inquiryType = (form.querySelector('[name="inquiry_type"]')?.value || '').trim() || 'New Client Enquiry';
    const message = (form.querySelector('[name="message"]')?.value || '').trim();

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    const pdpaBox = form.querySelector('[name="pdpa_consent"]');
    if (pdpaBox && !pdpaBox.checked) {
      if (statusMsg) {
        statusMsg.innerHTML = '<div style="padding:12px 14px;background:#FEF2F2;color:#991B1B;border:1px solid #FECACA;border-radius:8px;margin-top:14px;font-size:0.9rem;font-weight:600;">Please tick the PDPA consent checkbox to confirm you agree to our Privacy Policy before submitting.</div>';
      }
      return;
    }

    if (!name || !email || !message) {
      if (statusMsg) {
        statusMsg.innerHTML = '<div style="padding:12px 14px;background:#FEF2F2;color:#991B1B;border:1px solid #FECACA;border-radius:8px;margin-top:14px;font-size:0.9rem;font-weight:600;">Please complete all required fields (Full Name, Email Address, and Message).</div>';
      }
      return;
    }

    if (!emailRegex.test(email)) {
      if (statusMsg) {
        statusMsg.innerHTML = '<div style="padding:12px 14px;background:#FEF2F2;color:#991B1B;border:1px solid #FECACA;border-radius:8px;margin-top:14px;font-size:0.9rem;font-weight:600;">Please enter a valid email address.</div>';
      }
      return;
    }

    const waText = encodeURIComponent(
      'Hello Haditech Pte Ltd,\n\n' +
      'Website Enquiry (' + inquiryType + '):\n' +
      '• Name: ' + name + '\n' +
      '• Company: ' + company + '\n' +
      '• Email: ' + email + '\n' +
      '• Phone / WhatsApp: ' + phone + '\n' +
      '• Service of Interest: ' + service + '\n\n' +
      'Message:\n' + message
    );

    const waUrl = 'https://wa.me/6597301013?text=' + waText;

    if (statusMsg) {
      statusMsg.innerHTML =
        '<div style="padding:14px 16px;background:#EEF4FF;color:#0B1B45;border:1px solid #BFDBFE;border-radius:8px;margin-top:14px;font-size:0.9rem;line-height:1.5;">' +
        '<strong>Enquiry prepared for ' + name.replace(/</g, '&lt;') + '.</strong> ' +
        'Opening WhatsApp to send directly to Haditech Singapore (<span class="tabular-nums">+65 97301013</span>). ' +
        '<a href="' + waUrl + '" target="_blank" rel="noopener noreferrer" style="color:#2455D6;font-weight:700;text-decoration:underline;margin-left:4px;">Click here if WhatsApp did not open</a>.' +
        '</div>';
    }

    window.open(waUrl, '_blank', 'noopener,noreferrer');
  });
}

/* ==========================================================================
   7. SMOOTH SCROLLING
   ========================================================================== */
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener('click', function (e) {
      const targetId = this.getAttribute('href');
      if (!targetId || targetId === '#') return;
      const targetEl = document.querySelector(targetId);
      if (targetEl) {
        e.preventDefault();
        const headerOffset = 80;
        const elementPosition = targetEl.getBoundingClientRect().top;
        const offsetPosition = elementPosition + window.pageYOffset - headerOffset;

        window.scrollTo({
          top: offsetPosition,
          behavior: 'smooth'
        });
      }
    });
  });
}

/* ==========================================================================
   8. FOOTER SOCIAL LINKS (ALWAYS VISIBLE – URL FROM ENV CONFIG OR PLACEHOLDER)
   ========================================================================== */
function initFooterSocials() {
  const row = document.getElementById('footerSocialRow');
  if (!row) return;

  const env = window.__HADITECH_ENV__ || {};
  const links = row.querySelectorAll('[data-social-env]');

  row.hidden = false;

  links.forEach(function (link) {
    const key = link.getAttribute('data-social-env');
    const url = (env[key] || '').trim();
    link.hidden = false;
    link.classList.remove('is-disabled');
    link.removeAttribute('aria-disabled');
    link.removeAttribute('tabindex');

    if (/^https?:\/\//i.test(url)) {
      link.setAttribute('href', url);
      link.setAttribute('target', '_blank');
      link.setAttribute('rel', 'noopener noreferrer');
      link.removeAttribute('title');
      link.removeAttribute('onclick');
    } else {
      /* No URL configured yet – show icon at full opacity, link is non-navigating */
      link.setAttribute('href', '#');
      link.setAttribute('target', '_self');
      link.removeAttribute('rel');
      link.setAttribute('title', 'Coming soon');
      link.setAttribute('onclick', 'return false;');
    }
  });
}

/* ==========================================================================
   9. MULTILINGUAL WELCOME TRANSLATION STRUCTURE (EN DEFAULT, TA/BN READY)
   ========================================================================== */
function initMultilingualWelcome() {
  const section = document.getElementById('multilingual-welcome');
  if (!section) return;

  const translations = {
    en: {
      heading: 'Your Language. Your Opportunities. Your Future.',
      description: 'At HadiTech, we warmly welcome students, learners, professionals and organisations from English, Tamil and Bengali-speaking communities.',
      supporting: 'We believe everyone deserves access to quality educational opportunities, professional development and business support. Our goal is to make every individual feel comfortable, valued and welcome as they explore opportunities with HadiTech.'
    },
    ta: null,
    bn: null
  };

  const buttons = section.querySelectorAll('.lang-pill-btn');

  buttons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      const lang = btn.getAttribute('data-lang');
      buttons.forEach(function (b) {
        const active = b === btn;
        b.classList.toggle('active', active);
        b.setAttribute('aria-pressed', active ? 'true' : 'false');
      });

      const pack = translations[lang];
      if (pack) {
        section.querySelectorAll('[data-i18n-welcome]').forEach(function (el) {
          const k = el.getAttribute('data-i18n-welcome');
          if (pack[k]) el.textContent = pack[k];
        });
      }
    });
  });
}
