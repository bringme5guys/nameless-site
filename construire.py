"""Assemble index.html et connexion/index.html (textes et répétitions). Usage : python3 construire.py"""
EXT='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg><span class="sr"> (lien externe, nouvel onglet)</span>'
OK='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 5 5L20 7"/></svg>'
OUTILS=[('Signalz','signalz.fr'),('Productize','weproductize.ai'),('Promote','letspromote.eu'),('Price Index','priceindex.fr'),('MediaInsight','mediainsight.eu'),('Thesis','investmentthesis.eu')]
menu=''.join(f'<a class="t-{n.lower().replace(" ","")}" href="https://{d}" rel="noopener" target="_blank"><span class="dot"></span><span><strong>{n}</strong><small>{d}</small></span>{EXT}</a>' for n,d in OUTILS)
pied=''.join(f'<li><a href="https://{d}" target="_blank" rel="noopener">{n}{EXT}</a></li>' for n,d in OUTILS)
logo=lambda a:f'<img class="only-dark" src="/assets/nameless-dark.svg" alt="{a}" width="144" height="40"><img class="only-light" src="/assets/nameless-light.svg" alt="{a}" width="144" height="40">'
# Un nom et son repère, superposés : le masque recouvre le nom sans déplacer le texte.
N=lambda v,r,c='':f'<span class="n {c}"><span class="n__v">{v}</span><span class="n__m" aria-hidden="true">{r}</span></span>'
B=lambda v,r,k:f'<button type="button" class="n" data-k="{k}" data-v="{v}" data-m="{r}"><span class="n__v">{v}</span><span class="n__m">{r}</span></button>'
import re
def typo(h):
    # espaces insécables à la française, et ponctuation solidaire du nom qui la précède
    h=re.sub(r'(?<=\d) (?=\d{3}\b)','\u202f',h)
    h=re.sub(r' (?=[?:;»](?:[ <]|$))','\u00a0',h).replace('« ','«\u00a0')
    return re.sub(r'(<button type="button" class="n".*?</button>|<span class="n n--.*?</span></span>)([.,])',r'<span class="col">\1\2</span>',h)
def page(titre,desc,url,corps,script=''):
    return f'''<!doctype html>
<html lang="fr" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data:; style-src 'self'; script-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#0C0D0F">
<meta name="color-scheme" content="dark light">
<script src="/assets/theme.js"></script>
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://staynameless.eu{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<link rel="canonical" href="https://staynameless.eu{url}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/styles.css?v=1">
<link rel="stylesheet" href="/nameless.css?v=5">
</head>
<body class="t-nameless">
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="topbar"><div class="wrap topbar__in">
  <a class="brand" href="/">{logo('Nameless by Kovo, accueil')}</a>
  <nav class="nav" aria-label="Navigation principale"><a href="/#essai">Essayer</a><a href="/#dossiers">Vos dossiers</a><a href="/#donnees">Vos données</a><a href="/#limites">Les limites</a></nav>
  <details class="switcher"><summary><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><rect x="14" y="14" width="6" height="6" rx="1"/></svg><span class="switcher__txt">Applications</span><svg class="ic ic-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary>
  <div class="switcher__menu"><p class="mono switcher__label">APPLICATIONS KOVO</p>{menu}<a class="t-nameless" href="/" aria-current="page"><span class="dot"></span><span><strong>Nameless</strong><small>staynameless.eu</small></span></a></div></details>
  <button class="iconbtn" type="button" id="theme-toggle" aria-label="Passer en thème clair"><svg class="ic ic-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg><svg class="ic ic-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg></button>
  <a class="btn btn--accent" href="/connexion/">Se connecter</a>
</div></header>
{typo(corps)}
<footer class="footer"><div class="wrap"><div class="footer__grid">
  <div class="footer__brand">{logo('Nameless by Kovo')}<p class="sig" lang="en">Everything works together.</p><p>Un outil <a class="link" href="https://bekovo.com/">Kovo</a>.</p></div>
  <nav aria-labelledby="ft-outils"><h2 id="ft-outils">Outils</h2><ul>{pied}</ul></nav>
  <nav aria-labelledby="ft-site"><h2 id="ft-site">Nameless</h2><ul><li><a href="/#essai">Essayer</a></li><li><a href="/#dossiers">Vos dossiers</a></li><li><a href="/#donnees">Vos données</a></li><li><a href="/#limites">Les limites</a></li><li><a href="/connexion/">Se connecter</a></li></ul></nav>
  <div><h2>Contact</h2><ul><li><a href="mailto:hello@bekovo.com">hello@bekovo.com</a></li><li><a href="https://bekovo.com/confidentialite/">Confidentialité</a></li></ul></div>
</div><div class="footer__bottom"><p class="mono">© 2026 Kovo</p><p class="mono">Ce site n’utilise ni cookie ni mesure d’audience.</p></div></div></footer>
<script src="/assets/site.js" defer></script>{script}
</body>
</html>
'''
DEMO='mailto:hello@bekovo.com?subject=D%C3%A9monstration%20Nameless'
acte=f'''<div class="acte" id="acte">
      <p class="acte__t">Contrat de travaux</p>
      <p>Entre la société {B('Bertin Rénovation','Société 1','s1')} et Mme {B('Claire Aubert','Personne 1','p1')}, demeurant {B('14 rue des Tanneurs','Adresse 1','a1')}, {B('59800 Lille','Lieu 1','l1')}.</p>
      <p><b>Article 3.</b> Le chantier est livré avant le 30 juin. Au-delà, {B('Bertin Rénovation','Société 1','s1')} doit 50 euros par jour, dans la limite de 1 000 euros.</p>
      <p><b>Article 5.</b> L’acompte de 12 000 euros versé par Mme {B('Aubert','Personne 1b','p1b')} reste acquis à l’entreprise, même si le chantier ne commence pas.</p>
      <p><b>Article 8.</b> Le présent contrat s’inscrit dans le projet {B('Halcyon','Autre 1','x')}.</p>
    </div>'''
accueil=f'''<main id="contenu">
<section class="ouverture"><div class="wrap">
  <h1 class="geant"><span>Claude lit le dossier.</span> <span>Pas le nom de {N('Claire Aubert','Personne 1','n--lever')}.</span></h1>
  <div class="ouverture__bas">
    <p class="lead">Nameless masque les noms sur votre ordinateur, avant l’envoi. Claude analyse le contrat ou l’assignation sans savoir de qui il s’agit, et les vrais noms reviennent dans la réponse.</p>
    <div class="actions"><a class="btn btn--accent btn--xl" href="#essai">Masquer un contrat</a><a class="btn btn--ghost btn--xl" href="/connexion/">Se connecter</a></div>
  </div>
</div></section>
<section id="essai" class="essai"><div class="wrap">
  <h2 class="sr">Essayer Nameless sur un contrat inventé</h2>
  <ol class="etapes" id="etapes"><li>Déposer</li><li>Trancher</li><li>Relire</li><li>Lire la réponse</li></ol>
  <div class="etabli">
    {acte}
    <div class="poste" id="poste" aria-live="polite">
      <h3>Claude raisonne sur les repères, vous lisez les noms</h3>
      <p>« L’article 5 est défavorable à Personne 1 » s’affiche, sur votre ordinateur, « L’article 5 est défavorable à Claire Aubert ».</p>
    </div>
  </div>
  <p class="mention">Contrat inventé, réponse écrite d’avance. Rien n’est envoyé depuis cette page.</p>
</div></section>
<section id="dossiers" class="dossiers"><div class="wrap">
  <h2 class="grand">Les noms ne sont pas que dans le contrat</h2>
  <div class="cas">
    <article class="cas__grand">
      <div class="revision">
        <p>Le prix des travaux est fixé à 48 000 euros. <del>Notre plancher est de 41 000 euros.</del></p>
        <aside><b>Paul Durand</b>Ne pas leur dire que Mme Aubert accepterait moins.</aside>
      </div>
      <h3>Ce que le fichier Word cache</h3>
      <p>Commentaires, texte supprimé mais encore présent, nom de l’auteur. L’outil vous les montre, et rien de tout cela ne part sans votre accord.</p>
    </article>
    <article>
      <ul class="pieces">
        <li><span>Contrat</span>Claire Aubert</li><li><span>Assignation</span>AUBERT Claire</li><li><span>Courrier</span>Mme Aubert</li>
      </ul>
      <p class="pieces__fin"><span class="m">Personne 1</span></p>
      <h3>Une personne, un repère</h3>
      <p>Le même dans toutes les pièces et toutes les conversations d’un dossier. Vous ajoutez une pièce quand vous voulez.</p>
    </article>
  </div>
  <dl class="trio">
    <div><dt>Données de santé</dt><dd>Les maladies, blessures et traitements repérés sont masqués par défaut. Laissez-les visibles si l’analyse en dépend, par exemple pour un dommage corporel.</dd></div>
    <div><dt>Listes du cabinet</dt><dd>Les noms à toujours masquer, et ceux à toujours laisser visibles, comme vos tribunaux.</dd></div>
    <div><dt>Export en Word</dt><dd>La réponse avec les vrais noms, ou une pièce masquée à transmettre à un confrère ou à un expert.</dd></div>
  </dl>
</div></section>
<section id="donnees" class="frontiere"><div class="wrap">
  <h2 class="grand">Une seule chose franchit la ligne</h2>
  <div class="carte">
    <div class="chez">
      <h3>Votre ordinateur</h3>
      <dl>
        <div><dt>Le document d’origine</dt><dd>Il n’est envoyé ni à Kovo, ni à Claude.</dd></div>
        <div><dt>La table des noms</dt><dd>Le lien entre chaque repère et le vrai nom, chiffré en AES-256.</dd></div>
        <div><dt>Vos conversations</dt><dd>Chiffrées elles aussi, et rangées dans vos dossiers.</dd></div>
        <div><dt>Le masquage</dt><dd>Il se fait ici, avec Presidio, un outil open source, et des règles propres aux documents français.</dd></div>
      </dl>
    </div>
    <div class="ligne" aria-hidden="true"><span class="ligne__aller"></span><span class="ligne__retour"></span></div>
    <div class="dehors">
      <h3>Claude</h3>
      <p>Reçoit le texte <span class="m">masqué</span> des pièces que vous envoyez et vos questions <span class="m">masquées</span>. Jamais le nom des fichiers.</p>
      <p>Renvoie une réponse avec les repères. Les noms sont remis chez vous.</p>
    </div>
  </div>
  <p class="acces">On entre par un lien reçu par mail, valable 15 minutes. L’outil se verrouille après 30 minutes sans activité.</p>
</div></section>
<section id="limites" class="limites"><div class="wrap">
  <h2 class="grand">Ce que le masquage ne fait pas</h2>
  <ul>
    <li>Un dossier peut rester reconnaissable sans aucun nom : « le maire de la commune » en dit parfois assez. Votre relecture reste nécessaire.</li>
    <li>Un nom qui est aussi un mot courant, comme « rose », peut échapper au repérage. Un terme médical rare aussi.</li>
    <li>Au sens du RGPD, le masquage est une pseudonymisation : les données restent des données personnelles.</li>
    <li>Avec le modèle utilisé par défaut, Anthropic, l’éditeur de Claude, peut conserver le texte masqué 30 jours.</li>
    <li>L’outil fonctionne aujourd’hui sur Mac et ne lit ni les documents scannés, ni les annotations d’un PDF. L’export en Word reprend le texte, pas la mise en page.</li>
  </ul>
</div></section>
<section id="contact" class="fin"><div class="wrap">
  <h2 class="geant geant--fin">Voyez-le travailler sur un acte.</h2>
  <div class="ouverture__bas">
    <p class="lead">Nameless est un prototype, montré sur demande et sur un document inventé. Écrivez-nous votre domaine de droit et le type de documents que vous relisez le plus. N’envoyez aucune pièce de vos dossiers.</p>
    <div class="actions"><a class="btn btn--accent btn--xl" href="{DEMO}">Demander une démonstration</a><a class="btn btn--ghost btn--xl" href="https://bekovo.com/contact/">Passer par le formulaire</a></div>
  </div>
</div></section>
</main>'''
connexion=f'''<main id="contenu" class="connexion"><div class="wrap">
  <h1 class="grand">Se connecter à Nameless</h1>
  <p class="lead">Nameless est installé sur votre ordinateur, pas sur ce site : vos documents d’origine y restent. Ce bouton ouvre l’outil sur cette machine. Vous y recevrez votre lien de connexion par mail.</p>
  <div class="actions"><a class="btn btn--accent btn--xl" href="http://localhost:8110/">Ouvrir Nameless sur cet ordinateur</a></div>
  <dl class="aide">
    <div><dt>La page ne s’ouvre pas</dt><dd>Nameless n’est pas démarré. Lancez-le, puis cliquez de nouveau.</dd></div>
    <div><dt>Vous êtes sur un téléphone ou un autre ordinateur</dt><dd>L’outil s’ouvre seulement sur l’ordinateur où il est installé.</dd></div>
    <div><dt>Vous n’avez pas encore Nameless</dt><dd><a class="link" href="{DEMO}">Demandez une démonstration</a>, l’outil est montré sur demande.</dd></div>
  </dl>
</div></main>'''
import os
open('index.html','w').write(page('Nameless by Kovo : l’IA pour les avocats, sans les noms de vos clients','Nameless masque les noms de vos dossiers sur votre ordinateur. Claude analyse la version masquée, puis les vrais noms reviennent dans la réponse. Pour les avocats.','/',accueil,'<script src="/assets/essai.js?v=2" defer></script>'))
os.makedirs('connexion',exist_ok=True)
open('connexion/index.html','w').write(page('Se connecter à Nameless','Ouvrez Nameless sur l’ordinateur où il est installé.','/connexion/',connexion))
