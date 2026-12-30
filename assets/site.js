/* Bascule jour / nuit et sélecteur d'applications */
(function () {
  /* Bascule jour / nuit */
  var html = document.documentElement;
  var toggle = document.getElementById('theme-toggle');
  var meta = document.querySelector('meta[name="theme-color"]');
  function apply(theme) {
    var clair = theme === 'light';
    html.setAttribute('data-theme', clair ? 'light' : 'dark');
    html.style.colorScheme = clair ? 'light' : 'dark';
    meta.setAttribute('content', clair ? '#F6F7F9' : '#0C0D0F');
    toggle.setAttribute('aria-label', clair ? 'Passer en thème sombre' : 'Passer en thème clair');
    toggle.title = toggle.getAttribute('aria-label');
  }
  apply(html.getAttribute('data-theme'));
  toggle.addEventListener('click', function () {
    var next = html.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    apply(next);
    try { localStorage.setItem('kovo-theme', next); } catch (e) { /* stockage indisponible */ }
  });

  /* Sélecteur d'applications : fermeture par Échap et clic extérieur */
  var sw = document.querySelector('.switcher');
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && sw.open) { sw.open = false; sw.querySelector('summary').focus(); }
  });
  document.addEventListener('click', function (e) { if (sw.open && !sw.contains(e.target)) sw.open = false; });

})();
