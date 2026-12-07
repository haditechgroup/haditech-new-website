(function () {
  'use strict';

  var POPUP_ID = 'consultationPopup';
  var WHATSAPP_NUMBER = '6597301013';
  var MESSAGE = 'Hi Revathi, I would like to enquire about Diploma programmes or Singapore Workplace Safety and Health (WSH) Courses. Please share more details.';
  var SHOW_DELAY_MS = 3000;

  function initConsultationPopup() {
    var popup = document.getElementById(POPUP_ID);
    if (!popup) {
      return;
    }

    var whatsappLink = popup.querySelector('[data-consultation-whatsapp]');
    var closeButton = popup.querySelector('[data-close-consultation]');
    var dismissed = false;
    var showTimer = null;

    if (whatsappLink) {
      whatsappLink.href = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(MESSAGE);
    }

    function showPopup() {
      if (dismissed) {
        return;
      }

      popup.hidden = false;
      popup.setAttribute('aria-hidden', 'false');

      // Force a reflow so the fade-in transition is applied reliably even
      // when the page was loaded in a background tab.
      void popup.offsetWidth;
      popup.classList.add('is-visible');
    }

    function closePopup() {
      dismissed = true;

      if (showTimer !== null) {
        window.clearTimeout(showTimer);
        showTimer = null;
      }

      popup.classList.remove('is-visible');
      popup.hidden = true;
      popup.setAttribute('aria-hidden', 'true');
    }

    if (closeButton) {
      closeButton.addEventListener('click', closePopup);
    }

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !popup.hidden) {
        closePopup();
      }
    });

    showTimer = window.setTimeout(showPopup, SHOW_DELAY_MS);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initConsultationPopup);
  } else {
    initConsultationPopup();
  }
})();
