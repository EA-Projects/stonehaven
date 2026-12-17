/* ==========================================================================
   Stonehaven — custom code
   Port to Webflow: Site settings › Custom code › Footer code (before </body>).
   Everything here runs on top of native Webflow elements.
   ========================================================================== */
(function () {
  'use strict';

  /* ------------------------------------------------------------------
     Scroll animations (styles and attribute reference in custom.css)
     Runs only when the head code added .anim-ready. Each [data-animate]
     element gets .is-inview the first time it enters the viewport.
     Elements that enter together are staggered in document order.
     ------------------------------------------------------------------ */
  var root = document.documentElement;

  if (root.classList.contains('anim-ready')) {
    var STAGGER = 90;   // ms between elements that enter together
    var MAX_STEPS = 6;  // so a long batch never waits too long

    // [data-animate-children]: give each direct child the parent's type
    document.querySelectorAll('[data-animate-children]').forEach(function (parent) {
      var type = parent.getAttribute('data-animate-children') || 'fade-up';
      Array.prototype.forEach.call(parent.children, function (child) {
        if (!child.hasAttribute('data-animate')) child.setAttribute('data-animate', type);
      });
    });

    var pending = Array.prototype.slice.call(document.querySelectorAll('[data-animate]'));

    function show(el, delay) {
      if (delay) el.style.setProperty('--anim-delay', delay + 'ms');
      el.classList.add('is-inview');
      observer.unobserve(el);
    }

    var observer = new IntersectionObserver(function (entries) {
      var batch = [];
      entries.forEach(function (entry) {
        if (entry.isIntersecting) batch.push(entry.target);
      });

      // A jump (anchor link, reload mid-page) can skip elements without them ever
      // intersecting: show whatever is already above the viewport right away
      pending = pending.filter(function (el) {
        if (batch.indexOf(el) !== -1) return false;
        if (el.getBoundingClientRect().bottom < 0) { show(el, 0); return false; }
        return true;
      });

      batch.sort(function (a, b) {
        return a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1;
      });
      batch.forEach(function (el, i) {
        show(el, Math.min(i, MAX_STEPS) * STAGGER + (parseInt(el.getAttribute('data-animate-delay'), 10) || 0));
      });
    }, { rootMargin: '0px 0px -8% 0px' });

    pending.forEach(function (el) {
      observer.observe(el);
    });
    root.classList.add('anim-init');
  }

  /* ------------------------------------------------------------------
     Links with data-topic pre-select the inquiry type in the form
     (Webflow: add the data-topic custom attribute to the link)
     ------------------------------------------------------------------ */
  var topic = document.getElementById('f-topic');

  document.addEventListener('click', function (e) {
    var link = e.target.closest('[data-topic]');
    if (link && topic) topic.value = link.getAttribute('data-topic');
  });

  /* ------------------------------------------------------------------
     Team bios: [data-modal-open="<dialog id>"] opens that dialog as a
     modal. The close button ([data-modal-close]), Esc and a click on the
     backdrop close it; the browser returns focus to the "Read bio" button.
     ------------------------------------------------------------------ */
  document.addEventListener('click', function (e) {
    var opener = e.target.closest('[data-modal-open]');
    if (opener) {
      var dialog = document.getElementById(opener.getAttribute('data-modal-open'));
      if (dialog && dialog.showModal) dialog.showModal();
      return;
    }

    var closer = e.target.closest('[data-modal-close]');
    if (closer) {
      closer.closest('dialog').close();
      return;
    }

    // The dialog has no padding, so a click that lands on it is on the backdrop
    if (e.target.tagName === 'DIALOG' && e.target.open) e.target.close();
  });

  /* ------------------------------------------------------------------
     Contact form validation
     Runs in the capture phase, before Webflow's own submit handler, and
     stops the submission when a field is invalid. The message is shown in
     the form's error block (.w-form-fail).
     ------------------------------------------------------------------ */
  var form = document.getElementById('form');
  var err = document.getElementById('err');
  var EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

  if (form && err) {
    form.addEventListener('submit', function (e) {
      var name = form.elements.fname;
      var email = form.elements.femail;
      var invalid = null;
      var msg = '';

      if (!name.value.trim()) {
        invalid = name;
        msg = 'Please enter your name.';
      } else if (!EMAIL_RE.test(email.value.trim())) {
        invalid = email;
        msg = 'Please enter a valid work email address.';
      }

      // Tie the error message to the field that caused it
      [name, email].forEach(function (field) {
        if (field === invalid) {
          field.setAttribute('aria-invalid', 'true');
          field.setAttribute('aria-describedby', 'err');
        } else {
          field.removeAttribute('aria-invalid');
          field.removeAttribute('aria-describedby');
        }
      });

      err.textContent = msg;
      err.style.display = msg ? 'block' : '';

      if (invalid) {
        e.preventDefault();
        e.stopImmediatePropagation();
        invalid.focus();
      }
    }, true);
  }
})();
