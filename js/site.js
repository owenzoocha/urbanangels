// Urban Angels Llanharan — theme toggle + mobile menu
(function () {
  var root = document.documentElement;

  function setTheme(theme) {
    root.setAttribute('data-theme', theme);
    try { localStorage.setItem('ua-theme', theme); } catch (e) {}
    document.querySelectorAll('.theme-toggle').forEach(function (btn) {
      var next = theme === 'light' ? 'dark' : 'light';
      btn.setAttribute('aria-label', 'Switch to ' + next + ' mode');
      btn.setAttribute('title', 'Switch to ' + next + ' mode');
    });
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', theme === 'light' ? '#FBF8F6' : '#0E0C0D');
  }

  setTheme(root.getAttribute('data-theme') === 'light' ? 'light' : 'dark');

  document.querySelectorAll('.theme-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      setTheme(root.getAttribute('data-theme') === 'light' ? 'dark' : 'light');
    });
  });

  var menuBtn = document.querySelector('.menu-toggle');
  var nav = document.getElementById('main-nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        menuBtn.setAttribute('aria-expanded', 'false');
        menuBtn.focus();
      }
    });
  }

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();

// ---------- Booking ----------
(function () {
  var code = (window.BOOKSY_WIDGET_CODE || '').trim();
  var dialog = document.querySelector('.book-dialog');
  var slot = document.getElementById('booksy-widget-slot');
  var toast = document.querySelector('.book-toast');
  var toastText = toast && toast.querySelector('.book-toast-text');
  var toastTimer;
  var widgetLoaded = false;

  function hint(el) {
    var svc = el.getAttribute('data-service');
    var cat = el.getAttribute('data-category');
    var staff = el.getAttribute('data-staff');
    if (svc) return 'Look for “' + svc + '”' + (cat ? ' under ' + cat : '') + '.';
    if (staff) return 'Pick your service, then choose ' + staff + ' as your stylist.';
    return '';
  }

  function showToast(msg) {
    if (!toast || !msg) return;
    toastText.textContent = 'Booksy has opened in a new tab. ' + msg;
    toast.hidden = false;
    requestAnimationFrame(function () { toast.classList.add('show'); });
    clearTimeout(toastTimer);
    toastTimer = setTimeout(hideToast, 9000);
  }
  function hideToast() {
    if (!toast) return;
    toast.classList.remove('show');
    setTimeout(function () { toast.hidden = true; }, 250);
  }
  if (toast) toast.querySelector('.book-toast-close').addEventListener('click', hideToast);

  // Insert the pasted widget code, re-creating <script> tags so they run.
  function loadWidget() {
    if (widgetLoaded || !slot) return;
    widgetLoaded = true;
    var tmp = document.createElement('div');
    tmp.innerHTML = code;
    Array.prototype.forEach.call(tmp.childNodes, function (node) {
      if (node.nodeName === 'SCRIPT') {
        var s = document.createElement('script');
        Array.prototype.forEach.call(node.attributes, function (a) { s.setAttribute(a.name, a.value); });
        s.text = node.text;
        slot.appendChild(s);
      } else {
        slot.appendChild(node.cloneNode(true));
      }
    });
  }

  document.addEventListener('click', function (e) {
    var el = e.target.closest && e.target.closest('[data-book]');
    if (!el) return;
    if (code && dialog && typeof dialog.showModal === 'function') {
      e.preventDefault();
      var pick = dialog.querySelector('.book-dialog-pick');
      var msg = hint(el);
      pick.textContent = msg ? msg.replace(' on Booksy', '') : '';
      pick.hidden = !msg;
      loadWidget();
      dialog.showModal();
      return;
    }
    // No widget yet: let the link open Booksy in a new tab, and leave a hint here.
    showToast(hint(el));
  });

  if (dialog) {
    dialog.querySelector('.book-dialog-close').addEventListener('click', function () { dialog.close(); });
    dialog.addEventListener('click', function (e) { if (e.target === dialog) dialog.close(); });
  }
})();
