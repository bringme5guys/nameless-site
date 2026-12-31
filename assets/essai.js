/* Démonstration de l'accueil : même enchaînement que l'outil, sur un contrat inventé. Rien n'est envoyé. */
(function () {
  var actes = [].slice.call(document.querySelectorAll('#actes .acte')), poste = document.getElementById('poste');
  if (!actes.length || !poste) return;
  var rails = [].slice.call(document.querySelectorAll('#etapes li')), choix = [].slice.call(document.querySelectorAll('#metiers button'));
  var doc = 'juridique', noms = [], etape = 0, tranche = null, brut = false, attente = [];
  // Dans une réponse, [nom, repère] ; un troisième élément signale le mot tranché, resté lisible s'il n'a pas été masqué.
  var DOCS = {
    juridique: { titre: 'Voici un contrat, avec ses noms', mot: 'Halcyon', question: ['Que risque Mme ', ['Aubert', 'Personne 1b', 'p1'], ' si le chantier ne commence pas\u00a0?'],
      reponse: ['L’article 5 est très défavorable à ', ['Mme Claire Aubert', 'Personne 1'], '\u00a0: elle perd ', ['12\u202f000 euros', 'Montant 1', 'e1'], ' même si ', ['Bertin Rénovation', 'Société 1'], ' n’ouvre jamais le chantier. Demandez que l’acompte soit remboursé dans ce cas. L’article 3 limite aussi les pénalités de retard à ', ['1\u202f000 euros', 'Montant 2', 'e2'], '.'] },
    entreprise: { titre: 'Voici une note stratégique, avec ses noms', mot: 'Halcyon', question: ['Quel est le principal risque de ce rachat\u00a0?'],
      reponse: ['Le chiffre d’affaires de ', ['Verdane Logistique', 'Société 2'], ' dépend à ', ['38\u00a0%', 'Pourcentage 1', 'f1'], ' d’un seul client, ', ['Ormeval Distribution', 'Société 1'], '. Son contrat se termine en mars, avant l’annonce du 12 mai. ', ['Hugo Delattre', 'Personne 1'], ' devrait faire confirmer son renouvellement avant de signer.'] },
    sante: { titre: 'Voici un compte rendu, avec ses noms', mot: 'bisoprolol', question: ['Résume ce compte rendu pour un courrier de liaison.'],
      reponse: [['Mme Inès Carpentier', 'Personne 1'], ', suivie par le Dr ', ['Marc Vasselin', 'Personne 2'], ' pour une ', ['insuffisance cardiaque', 'Santé 1'], ', prend du ', ['bisoprolol', 'Autre 1', 'x'], '. Elle signale un essoufflement à l’effort depuis trois semaines. Un contrôle est prévu à ', ['Roubaix', 'Lieu 1'], '.'] }
  };
  function choisir(d) {
    doc = d; actes.forEach(function (a) { a.hidden = a.dataset.doc !== d; });
    choix.forEach(function (c) { c.setAttribute('aria-pressed', String(c.dataset.doc === d)); });
    noms = [].slice.call(actes.filter(function (a) { return a.dataset.doc === d; })[0].querySelectorAll('.n'));
    debut(); aller(0);
  }
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }
  function bouton(x, f, second) { var b = el('button', 'btn ' + (second ? 'btn--ghost' : 'btn--accent'), x); b.type = 'button'; b.onclick = f; return b; }
  function actions() { var d = el('div', 'actions'); [].forEach.call(arguments, function (b) { d.append(b); }); return d; }
  function mettre(n, on) {
    n.classList.toggle('on', on);
    n.setAttribute('aria-label', on ? n.dataset.m + ', masqué' : n.dataset.v + (n.classList.contains('doute') ? ', à trancher' : ', visible'));
  }
  function memes(k) { return noms.filter(function (n) { return n.dataset.k.slice(0, 2) === k.slice(0, 2); }); }
  function chiffre(n) { return /^[ef]/.test(n.dataset.k); }
  function visibles() { return noms.filter(function (n) { return !n.classList.contains('on') && n.dataset.k !== 'x' && !chiffre(n); }).length; }
  // Une ligne par sorte ; les chiffres ont un interrupteur, comme dans l'outil.
  var SORTES = { Personne: 'Personnes', Société: 'Sociétés', Adresse: 'Adresses', Lieu: 'Lieux', Naissance: 'Dates de naissance', Santé: 'Données de santé', Téléphone: 'Téléphones', Autre: 'Autres', Montant: 'Montants', Pourcentage: 'Pourcentages' };
  function fiche() {
    var u = el('ul', 'fiche');
    Object.keys(SORTES).forEach(function (s) {
      var l = noms.filter(function (n) { return n.dataset.m.split(' ')[0] === s; }), on = l.filter(function (n) { return n.classList.contains('on'); }).length;
      if (!l.length) return;
      var seuls = new Set(l.map(function (n) { return n.dataset.k.slice(0, 2); })).size, li = el('li', '', seuls > 1 ? SORTES[s] : s), etat = on === l.length ? 'Masqué' : on ? 'En partie' : 'Visible';
      if (chiffre(l[0])) {
        var b = el('button', 'inter', etat), oui = on === l.length; b.type = 'button'; b.setAttribute('role', 'switch'); b.setAttribute('aria-checked', String(oui)); b.setAttribute('aria-label', 'Masquer : ' + SORTES[s].toLowerCase()); b.append(el('i')); b.dataset.s = s;
        b.onclick = function () { l.forEach(function (n) { mettre(n, !oui); }); dessiner(); poste.querySelector('[data-s="' + s + '"]').focus({ preventScroll: true }); };
        li.append(b);
      } else li.append(el('span', on === l.length ? 'fixe' : '', etat));
      u.append(li);
    });
    return u;
  }
  function aller(i, focus) { etape = i; dessiner(); if (focus) { var h = poste.querySelector('h3'); h.tabIndex = -1; h.focus({ preventScroll: true }); } }
  function decider(oui) {
    tranche = oui; var x = noms.filter(function (n) { return n.dataset.k === 'x'; })[0];
    x.classList.remove('doute'); x.classList.toggle('libre', !oui); mettre(x, oui); aller(2, true);
  }
  function debut() { attente.forEach(clearTimeout); attente = []; tranche = null; brut = false; noms.forEach(function (n) { n.classList.remove('doute', 'libre'); mettre(n, false); }); }
  function masquer() {
    var l = noms.filter(function (n) { return n.dataset.k !== 'x' && !chiffre(n); });
    noms.forEach(function (n) { if (n.dataset.k === 'x') { n.classList.add('doute'); mettre(n, false); } });
    var calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
    l.forEach(function (n, i) { attente.push(setTimeout(function () { mettre(n, true); }, calme ? 0 : i * 110)); });
    aller(1, true);
  }
  function dessiner() {
    rails.forEach(function (r, i) { if (i === etape) r.setAttribute('aria-current', 'step'); else r.removeAttribute('aria-current'); });
    poste.replaceChildren();
    if (etape === 0) poste.append(el('h3', '', DOCS[doc].titre), el('p', '', 'Dans l’outil, vous déposez un PDF, un Word, un texte ou un scan. Il est lu sur votre ordinateur.'), actions(bouton('Masquer les noms', masquer)));
    if (etape === 1) poste.append(el('h3', '', '« ' + DOCS[doc].mot + ' » : masquer ce mot ?'), el('p', '', 'L’outil ne connaît pas ce mot et ne devine pas. Tant qu’il reste un mot à trancher, rien ne part.'), actions(bouton('Masquer', function () { decider(true); }), bouton('Laisser visible', function () { decider(false); }, true)));
    if (etape === 2) {
      var n = visibles(), b = bouton('Envoyer', function () { aller(3, true); });
      poste.append(el('h3', '', 'Relisez ce qui part'), el('p', '', 'Le document s’affiche comme Claude va le recevoir. Les montants restent visibles, sauf si vous choisissez de les masquer.'), fiche());
      var q = el('p', 'question');
      DOCS[doc].question.forEach(function (t) { q.append(typeof t === 'string' ? t : memes(t[2])[0].classList.contains('on') ? el('span', 'm', t[1]) : t[0]); });
      poste.append(q);
      if (n) poste.append(el('p', '', n > 1 ? n + ' passages sont visibles : Claude les lirait.' : '1 passage est visible : Claude le lirait.'));
      poste.append(actions(b));
    }
    if (etape === 3) {
      var r = el('p', 'reponse');
      DOCS[doc].reponse.forEach(function (x) { if (typeof x === 'string') r.append(x); else if (x[2] === 'x' ? !tranche : x[2] && !memes(x[2])[0].classList.contains('on')) r.append(x[0]); else r.append(brut ? el('span', 'm', x[1]) : el('span', 'nom', x[0])); });
      poste.append(el('h3', '', brut ? 'Ce que Claude a écrit' : 'La réponse, avec les noms'), r,
        actions(bouton(brut ? 'Remettre les noms' : 'Voir ce que Claude a écrit', function () { brut = !brut; dessiner(); poste.querySelector('.btn').focus({ preventScroll: true }); }), bouton('Recommencer', function () { debut(); aller(0, true); }, true)));
    }
  }
  actes.forEach(function (a) {
    a.classList.add('pret');
    [].forEach.call(a.querySelectorAll('.n'), function (n) { if (chiffre(n)) n.classList.add('chiffre'); });
    [].forEach.call(a.querySelectorAll('.n'), function (n) {
      n.onclick = function () {
        if (etape === 0) return masquer();
        if (n.dataset.k === 'x') { if (etape === 2) decider(!n.classList.contains('on')); return; }
        if (etape !== 2) return;
        var on = !n.classList.contains('on'); memes(n.dataset.k).forEach(function (m) { mettre(m, on); }); dessiner();
      };
    });
  });
  choix.forEach(function (c) { c.onclick = function () { choisir(c.dataset.doc); }; });
  choisir('juridique');
})();

/* La page et le mur : un passage au chargement, puis on le déplace soi-même. */
(function () {
  var face = document.getElementById('face'), r = document.getElementById('mur');
  if (!face || !r) return;
  function poser(v) { face.style.setProperty('--x', v + '%'); }
  var touche = false;
  r.hidden = false;
  r.setAttribute('aria-valuetext', 'Moitié lisible, moitié masquée');
  r.addEventListener('input', function () { touche = true; poser(r.value); r.setAttribute('aria-valuetext', r.value + ' % de la page lisible, le reste masqué'); });
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var t0 = null; poser(100);
  function pas(t) {
    if (touche) return;
    t0 = t0 || t; var p = Math.min(1, Math.max(0, (t - t0 - 700) / 1500)), e = 1 - Math.pow(1 - p, 3);
    poser(100 - 54 * e); if (p < 1) requestAnimationFrame(pas); else r.value = 46;
  }
  // Le passage attend que la page soit sous les yeux.
  var vu = new IntersectionObserver(function (l) { if (l.some(function (e) { return e.isIntersecting; })) { vu.disconnect(); requestAnimationFrame(pas); } }, { threshold: .3 });
  vu.observe(face);
})();
