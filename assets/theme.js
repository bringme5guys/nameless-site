/* Thème Kovo appliqué avant le premier rendu : sombre par défaut, clair si choisi (clé kovo-theme) */
(function () {
  var t = null;
  try { t = localStorage.getItem('kovo-theme'); } catch (e) {}
  var clair = t === 'light', html = document.documentElement;
  html.setAttribute('data-theme', clair ? 'light' : 'dark');
  html.style.colorScheme = clair ? 'light' : 'dark';
})();
