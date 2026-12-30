/* Démonstration de l'accueil : même enchaînement que l'outil, sur un contrat inventé. Rien n'est envoyé. */
(function () {
  var acte = document.getElementById('acte'), poste = document.getElementById('poste');
  if (!acte || !poste) return;
  var rails = [].slice.call(document.querySelectorAll('#etapes li')), noms = [].slice.call(acte.querySelectorAll('.n'));
  var etape = 0, tranche = null, brut = false, attente = [];
  var REPONSE = ['L’article 5 est très défavorable à ', ['Mme Claire Aubert', 'Personne 1'], ' : elle perd 12 000 euros même si ', ['Bertin Rénovation', 'Société 1'], ' n’ouvre jamais le chantier. Demandez que l’acompte soit remboursé dans ce cas. L’article 3 limite aussi les pénalités de retard à 1 000 euros.'];
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }
  function bouton(x, f, second) { var b = el('button', 'btn ' + (second ? 'btn--ghost' : 'btn--accent'), x); b.type = 'button'; b.onclick = f; return b; }
  function actions() { var d = el('div', 'actions'); [].forEach.call(arguments, function (b) { d.append(b); }); return d; }
  function mettre(n, on) {
    n.classList.toggle('on', on);
    n.setAttribute('aria-label', on ? n.dataset.m + ', masqué' : n.dataset.v + (n.classList.contains('doute') ? ', à trancher' : ', visible'));
  }
  function memes(k) { return noms.filter(function (n) { return n.dataset.k.slice(0, 2) === k.slice(0, 2); }); }
  function visibles() { return noms.filter(function (n) { return !n.classList.contains('on') && n.dataset.k !== 'x'; }).length; }
  function aller(i, focus) { etape = i; dessiner(); if (focus) { var h = poste.querySelector('h3'); h.tabIndex = -1; h.focus({ preventScroll: true }); } }
  function decider(oui) {
    tranche = oui; var x = noms.filter(function (n) { return n.dataset.k === 'x'; })[0];
    x.classList.remove('doute'); x.classList.toggle('libre', !oui); mettre(x, oui); aller(2, true);
  }
  function debut() { attente.forEach(clearTimeout); attente = []; tranche = null; brut = false; noms.forEach(function (n) { n.classList.remove('doute', 'libre'); mettre(n, false); }); }
  function masquer() {
    var l = noms.filter(function (n) { return n.dataset.k !== 'x'; });
    noms.forEach(function (n) { if (n.dataset.k === 'x') { n.classList.add('doute'); mettre(n, false); } });
    var calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
    l.forEach(function (n, i) { attente.push(setTimeout(function () { mettre(n, true); }, calme ? 0 : i * 110)); });
    aller(1, true);
  }
  function dessiner() {
    rails.forEach(function (r, i) { if (i === etape) r.setAttribute('aria-current', 'step'); else r.removeAttribute('aria-current'); });
    poste.replaceChildren();
    if (etape === 0) poste.append(el('h3', '', 'Voici un contrat, avec ses noms'), el('p', '', 'Dans l’outil, vous déposez un PDF, un Word ou un texte. Il est lu sur votre ordinateur.'), actions(bouton('Masquer les noms', masquer)));
    if (etape === 1) poste.append(el('h3', '', '« Halcyon » : est-ce un nom ?'), el('p', '', 'L’outil ne connaît pas ce mot et ne devine pas. Tant qu’il reste un mot à trancher, rien ne part.'), actions(bouton('Masquer', function () { decider(true); }), bouton('Laisser visible', function () { decider(false); }, true)));
    if (etape === 2) {
      var n = visibles(), b = bouton('Envoyer', function () { aller(3, true); });
      poste.append(el('h3', '', 'Relisez ce qui part'), el('p', '', 'Le contrat s’affiche exactement comme Claude va le recevoir. Cliquez sur un repère pour revoir le nom, et de nouveau pour le masquer.'));
      var q = el('p', 'question', 'Que risque Mme '); var vu = !memes('p1')[0].classList.contains('on'); q.append(vu ? 'Aubert' : el('span', 'm', 'Personne 1b'), ' si le chantier ne commence pas ?'); poste.append(q);
      if (n) poste.append(el('p', '', n > 1 ? n + ' passages sont visibles : Claude les lirait.' : '1 passage est visible : Claude le lirait.'));
      poste.append(actions(b));
    }
    if (etape === 3) {
      var r = el('p', 'reponse');
      REPONSE.forEach(function (x) { if (typeof x === 'string') r.append(x); else r.append(brut ? el('span', 'm', x[1]) : el('span', 'nom', x[0])); });
      poste.append(el('h3', '', brut ? 'Ce que Claude a écrit' : 'La réponse, avec les noms'), r,
        actions(bouton(brut ? 'Remettre les noms' : 'Voir ce que Claude a écrit', function () { brut = !brut; dessiner(); poste.querySelector('.btn').focus({ preventScroll: true }); }), bouton('Recommencer', function () { debut(); aller(0, true); }, true)));
    }
  }
  noms.forEach(function (n) {
    n.onclick = function () {
      if (etape === 0) return masquer();
      if (n.dataset.k === 'x') { if (etape === 2) decider(!n.classList.contains('on')); return; }
      if (etape !== 2) return;
      var on = !n.classList.contains('on'); memes(n.dataset.k).forEach(function (m) { mettre(m, on); }); dessiner();
    };
  });
  acte.classList.add('pret'); debut(); dessiner();
})();
