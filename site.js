// Copyright (c) 2026 Martial Systems LLC. All rights reserved.
// Mobile menu toggle and the demo inquiry form (nothing is sent anywhere).
(function () {
  var btn = document.querySelector(".menu-btn");
  if (btn) {
    btn.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? "Close" : "Menu";
    });
  }
  var form = document.getElementById("inquiry-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var status = document.getElementById("form-status");
      var name = form.elements.name, email = form.elements.email;
      var missing = [];
      if (!name.value.trim()) missing.push(name);
      if (!email.value.trim() || !email.checkValidity()) missing.push(email);
      [name, email].forEach(function (el) { el.setAttribute("aria-invalid", missing.indexOf(el) > -1 ? "true" : "false"); });
      if (missing.length) {
        status.textContent = "Please add your name and a valid email address so I can reply.";
        missing[0].focus();
        return;
      }
      status.textContent = "Thanks, " + name.value.trim().split(" ")[0] + ". This is a demo site, so nothing was sent or saved. On a live site, Joel would get this by email and you would get a copy.";
      form.reset();
    });
  }
})();
