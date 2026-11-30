(function () {
  "use strict";

  var pin = document.querySelector(".office-map-pin");
  var popup = document.getElementById("office-map-popup");
  var closeButton = document.querySelector(".office-map-popup-close");

  if (!pin || !popup) return;

  function setPopup(open) {
    popup.hidden = !open;
    pin.setAttribute("aria-expanded", open ? "true" : "false");
  }

  pin.addEventListener("click", function (event) {
    event.stopPropagation();
    setPopup(popup.hidden);
  });

  if (closeButton) {
    closeButton.addEventListener("click", function (event) {
      event.stopPropagation();
      setPopup(false);
      pin.focus();
    });
  }

  popup.addEventListener("click", function (event) {
    event.stopPropagation();
  });

  document.addEventListener("click", function () {
    setPopup(false);
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") setPopup(false);
  });
})();
