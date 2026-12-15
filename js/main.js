(function () {
  var root = document.documentElement;
  var toggle = document.getElementById('navToggle');
  var nav = document.getElementById('primaryNav');
  var langBtn = document.getElementById('langBtn');

  function setLang(lang, save) {
    root.setAttribute('data-lang', lang);
    root.setAttribute('lang', lang);
    var t = root.getAttribute('data-title-' + lang);
    if (t) document.title = t;
    if (langBtn) {
      langBtn.querySelector('b').textContent = lang === 'en' ? 'Tiếng Việt' : 'English';
      langBtn.setAttribute('aria-label', lang === 'en' ? 'Chuyển sang tiếng Việt' : 'Switch to English');
    }
    if (save) { try { localStorage.setItem('ttbb-lang', lang); } catch (e) {} }
  }
  setLang(root.getAttribute('data-lang') || 'en', false);
  if (langBtn) langBtn.addEventListener('click', function () {
    setLang(root.getAttribute('data-lang') === 'en' ? 'vi' : 'en', true);
  });

  function closeNav() {
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', closeNav); });
    document.addEventListener('click', function (e) {
      if (nav.classList.contains('open') && !nav.contains(e.target) && !toggle.contains(e.target)) closeNav();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { closeNav(); toggle.focus(); }
    });
  }

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
