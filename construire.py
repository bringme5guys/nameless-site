"""Assemble index.html (textes et répétitions). Usage : python3 construire.py"""
EXT='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg><span class="sr"> (lien externe, nouvel onglet)</span>'
OK='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 5 5L20 7"/></svg>'
OUTILS=[('Signalz','signalz.fr'),('Productize','weproductize.ai'),('Promote','letspromote.eu'),('Price Index','priceindex.fr'),('MediaInsight','mediainsight.eu'),('Thesis','investmentthesis.eu')]
menu=''.join(f'<a class="t-{n.lower().replace(" ","")}" href="https://{d}" rel="noopener" target="_blank"><span class="dot"></span><span><strong>{n}</strong><small>{d}</small></span>{EXT}</a>' for n,d in OUTILS)
pied=''.join(f'<li><a href="https://{d}" target="_blank" rel="noopener">{n}{EXT}</a></li>' for n,d in OUTILS)
R=lambda x:f'<span class="repere">⟦{x}⟧</span>'
N=lambda x:f'<span class="nom">{x}</span>'
logo=lambda a:f'<img class="only-dark" src="/assets/nameless-dark.svg" alt="{a}" width="144" height="40"><img class="only-light" src="/assets/nameless-light.svg" alt="{a}" width="144" height="40">'
etapes=[('Déposez vos pièces','Une ou plusieurs, en PDF, Word ou texte. Tout est lu sur votre ordinateur. Vous posez votre question à côté, avec vos mots.'),
('Tranchez les mots inconnus','Les noms repérés sont remplacés par des repères. Tout mot que l’outil ne reconnaît pas vous est soumis : masquer ou laisser visible. Tant qu’il en reste un, rien ne part.'),
('Relisez ce qui part','Vous voyez exactement le texte que Claude va recevoir, question comprise. Vous pouvez encore masquer un mot, puis vous envoyez.'),
('Lisez la réponse','Claude raisonne sur les repères. Les vrais noms sont remis à leur place sur votre ordinateur.')]
et=''.join(f'<li class="principle"><p class="mono">ÉTAPE {i}</p><h3>{t}</h3><p>{p}</p></li>' for i,(t,p) in enumerate(etapes,1))
lignes=[('Le document d’origine','Reste sur votre ordinateur. Il n’est envoyé ni à Kovo, ni à Claude.'),
('La table des noms','Le lien entre chaque repère et le vrai nom est chiffré (AES-256) sur votre ordinateur.'),
('Vos conversations','Chiffrées elles aussi, et rangées dans vos dossiers.'),
('Ce que reçoit Claude','Le texte masqué des pièces que vous envoyez et vos questions masquées. Jamais le nom des fichiers.'),
('Votre accès','Un lien reçu par mail, valable 15 minutes. L’outil se verrouille après 30 minutes sans activité.')]
li=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in lignes)
cas=[('Plusieurs pièces à la fois','Contrat, courrier, assignation : une même personne garde le même repère dans tout le dossier, et vous ajoutez une pièce quand vous voulez.'),
('Ce que le fichier Word cache','Commentaires, texte supprimé mais encore présent, nom de l’auteur : l’outil vous les montre. Ils ne partent que si vous choisissez de les joindre.'),
('Les données de santé','Maladies, blessures et traitements repérés sont masqués par défaut. Vous les laissez visibles si l’analyse en dépend, par exemple pour un dommage corporel.'),
('Les listes du cabinet','Les noms à toujours masquer, et ceux à toujours laisser visibles, comme vos tribunaux.'),
('L’export en Word','La réponse avec les vrais noms, ou une pièce masquée à transmettre à un confrère ou à un expert.')]
ca=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in cas)
html=f'''<!doctype html>
<html lang="fr" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#0C0D0F">
<meta name="color-scheme" content="dark light">
<script src="/assets/theme.js"></script>
<title>Nameless by Kovo : l’IA pour les avocats, sans les noms de vos clients</title>
<meta name="description" content="Nameless masque les noms de vos dossiers sur votre ordinateur. Claude analyse la version masquée, puis les vrais noms reviennent dans la réponse. Pour les avocats.">
<meta property="og:title" content="Nameless by Kovo">
<meta property="og:description" content="Vos dossiers, sans les noms. L’assistant IA des avocats qui masque avant d’envoyer.">
<meta property="og:url" content="https://staynameless.eu/">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<link rel="canonical" href="https://staynameless.eu/">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/styles.css?v=1">
<link rel="stylesheet" href="/nameless.css?v=1">
</head>
<body class="t-nameless">
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="topbar"><div class="wrap topbar__in">
  <a class="brand" href="/">{logo('Nameless by Kovo, accueil')}</a>
  <nav class="nav" aria-label="Navigation principale"><a href="#parcours">Le parcours</a><a href="#dossiers">Vos dossiers</a><a href="#donnees">Vos données</a><a href="#limites">Les limites</a></nav>
  <details class="switcher"><summary><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><rect x="14" y="14" width="6" height="6" rx="1"/></svg><span class="switcher__txt">Applications</span><svg class="ic ic-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary>
  <div class="switcher__menu"><p class="mono switcher__label">APPLICATIONS KOVO</p>{menu}<a class="t-nameless" href="/" aria-current="page"><span class="dot"></span><span><strong>Nameless</strong><small>staynameless.eu</small></span></a></div></details>
  <button class="iconbtn" type="button" id="theme-toggle" aria-label="Passer en thème clair"><svg class="ic ic-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg><svg class="ic ic-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg></button>
  <a class="btn btn--accent" href="#contact">Voir l’outil</a>
</div></header>
<main id="contenu">
<section class="hero"><div class="wrap hero__grid">
  <div>
    <h1 class="titre">Vos dossiers,<br><span class="accent">sans les noms.</span></h1>
    <p class="hero__fr">L’assistant IA des avocats qui masque avant d’envoyer.</p>
    <p class="lead">Déposez un contrat ou une assignation, posez votre question. Nameless remplace les noms sur votre ordinateur, Claude analyse la version masquée, et les vrais noms reviennent dans la réponse.</p>
    <div class="actions"><a class="btn btn--accent" href="#contact">Voir l’outil sur un exemple</a><a class="btn btn--ghost" href="#parcours">Comment ça marche</a></div>
  </div>
  <figure class="feuilles">
    <div class="feuille"><p class="mono">SUR VOTRE ORDINATEUR</p><p>La société {N('Bertin Rénovation')} s’engage à livrer le chantier de {N('Mme Claire Aubert')}, {N('14 rue des Tanneurs, Lille')}, avant le 30 juin.</p></div>
    <p class="passage">ce qui est envoyé</p>
    <div class="feuille feuille--claude"><p class="mono">CE QUE CLAUDE REÇOIT</p><p>La société {R('SOCIETE_1')} s’engage à livrer le chantier de {R('PERSONNE_1')}, {R('ADRESSE_1')}, avant le 30 juin.</p></div>
    <figcaption>Exemple inventé, pour illustrer le masquage.</figcaption>
  </figure>
</div></section>
<section id="parcours" class="section"><div class="wrap">
  <header class="section__head"><h2>Rien ne part sans votre relecture</h2><p>Quatre étapes, toujours les mêmes, du document à la réponse.</p></header>
  <ol class="principles etapes">{et}</ol>
</div></section>
<section id="dossiers" class="section section--alt"><div class="wrap deux">
  <header class="section__head"><h2>Fait pour de vrais dossiers</h2><p>Un nom ne se trouve pas seulement dans le texte d’un contrat. Nameless regarde aussi là où on l’oublie.</p></header>
  <dl class="lignes">{ca}</dl>
</div></section>
<section id="donnees" class="section"><div class="wrap deux">
  <header class="section__head"><h2>Où vont vos données</h2><p>Nameless s’installe sur votre ordinateur. Le masquage s’y fait entièrement, avec Presidio, un outil open source, et des règles propres aux documents français.</p></header>
  <dl class="lignes">{li}</dl>
</div></section>
<section id="limites" class="section section--alt"><div class="wrap deux">
  <header class="section__head"><h2>Ce que le masquage ne fait pas</h2><p>Votre secret professionnel mérite une réponse précise, pas une promesse de risque nul.</p></header>
  <ul class="demo__list">
    <li><span>Un dossier peut rester reconnaissable sans aucun nom : « le maire de la commune » en dit parfois assez. Votre relecture reste nécessaire.</span></li>
    <li><span>Un nom qui est aussi un mot courant, comme « rose », peut échapper au repérage. Un terme médical rare aussi.</span></li>
    <li><span>Au sens du RGPD, le masquage est une pseudonymisation : les données restent des données personnelles.</span></li>
    <li><span>Avec le modèle utilisé par défaut, Anthropic, l’éditeur de Claude, peut conserver le texte masqué 30 jours.</span></li>
    <li><span>L’outil fonctionne aujourd’hui sur Mac et ne lit ni les documents scannés, ni les annotations d’un PDF. L’export en Word reprend le texte, pas la mise en page.</span></li>
  </ul>
</div></section>
<section id="contact" class="section"><div class="wrap deux">
  <header class="section__head"><h2>Voir Nameless à l’œuvre</h2><p>L’outil est un prototype, montré sur demande. La démonstration se fait sur un document inventé : ne nous envoyez aucune pièce de vos dossiers.</p></header>
  <div class="panel"><h3>Demander une démonstration</h3><p>Écrivez-nous en précisant votre domaine de droit et le type de documents que vous relisez le plus.</p><a class="btn btn--accent" href="mailto:hello@bekovo.com?subject=D%C3%A9monstration%20Nameless">Écrire à hello@bekovo.com</a><p>Vous pouvez aussi passer par <a class="link" href="https://bekovo.com/contact/">le formulaire de Kovo</a>.</p></div>
</div></section>
</main>
<footer class="footer"><div class="wrap"><div class="footer__grid">
  <div class="footer__brand">{logo('Nameless by Kovo')}<p class="sig" lang="en">Everything works together.</p><p>Un outil <a class="link" href="https://bekovo.com/">Kovo</a>.</p></div>
  <nav aria-labelledby="ft-outils"><h2 id="ft-outils">Outils</h2><ul>{pied}</ul></nav>
  <nav aria-labelledby="ft-site"><h2 id="ft-site">Nameless</h2><ul><li><a href="#parcours">Le parcours</a></li><li><a href="#dossiers">Vos dossiers</a></li><li><a href="#donnees">Vos données</a></li><li><a href="#limites">Les limites</a></li></ul></nav>
  <div><h2>Contact</h2><ul><li><a href="mailto:hello@bekovo.com">hello@bekovo.com</a></li><li><a href="https://bekovo.com/confidentialite/">Confidentialité</a></li></ul></div>
</div><div class="footer__bottom"><p class="mono">© 2026 Kovo</p><p class="mono">Ce site n’utilise ni cookie ni mesure d’audience.</p></div></div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
open('index.html','w').write(html)
