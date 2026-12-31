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
from schemas import trajet,liens
def typo(h):
    # espaces insécables à la française, et ponctuation solidaire du nom qui la précède
    h=''.join(x if x[:1]=='<' else re.sub(r'(?<=\d) (?=\d{3}\b)','\u202f',x) for x in re.split(r'(<[^>]+>)',h))  # jamais dans une balise : coordonnées des schémas
    h=re.sub(r' (?=[?:;»%](?:[ <]|$))','\u00a0',h).replace('« ','«\u00a0')
    return re.sub(r'(<button type="button" class="n"(?:(?!</button>).)*</button>|<span class="n (?:(?!</span></span>).)*</span></span>)([.,])',r'<span class="col">\1\2</span>',h)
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
<link rel="stylesheet" href="/nameless.css?v=9">
</head>
<body class="t-nameless">
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="topbar"><div class="wrap topbar__in">
  <a class="brand" href="/">{logo('Nameless by Kovo, accueil')}</a>
  <nav class="nav" aria-label="Navigation principale"><a href="/#trajet">Le trajet</a><a href="/#essai">Essayer</a><a href="/#detection">Le masquage</a><a href="/#donnees">Vos données</a><a href="/#limites">Les limites</a></nav>
  <details class="switcher"><summary><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><rect x="14" y="14" width="6" height="6" rx="1"/></svg><span class="switcher__txt">Applications</span><svg class="ic ic-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary>
  <div class="switcher__menu"><p class="mono switcher__label">APPLICATIONS KOVO</p>{menu}<a class="t-nameless" href="/" aria-current="page"><span class="dot"></span><span><strong>Nameless</strong><small>staynameless.eu</small></span></a></div></details>
  <button class="iconbtn" type="button" id="theme-toggle" aria-label="Passer en thème clair"><svg class="ic ic-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg><svg class="ic ic-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg></button>
  <a class="btn btn--accent" href="/connexion/">Se connecter</a>
</div></header>
{typo(corps)}
<footer class="footer"><div class="wrap"><div class="footer__grid">
  <div class="footer__brand">{logo('Nameless by Kovo')}<p class="sig" lang="en">Everything works together.</p><p>Un outil <a class="link" href="https://bekovo.com/">Kovo</a>.</p></div>
  <nav aria-labelledby="ft-outils"><h2 id="ft-outils">Outils</h2><ul>{pied}</ul></nav>
  <nav aria-labelledby="ft-site"><h2 id="ft-site">Nameless</h2><ul><li><a href="/#trajet">Le trajet</a></li><li><a href="/#essai">Essayer</a></li><li><a href="/#detection">Le masquage</a></li><li><a href="/#donnees">Vos données</a></li><li><a href="/#limites">Les limites</a></li><li><a href="/installer/">Installer</a></li><li><a href="/connexion/">Se connecter</a></li></ul></nav>
  <div><h2>Contact</h2><ul><li><a href="mailto:hello@bekovo.com">hello@bekovo.com</a></li><li><a href="https://bekovo.com/confidentialite/">Confidentialité</a></li></ul></div>
</div><div class="footer__bottom"><p class="mono">© 2026 Kovo</p><p class="mono">Ce site n’utilise ni cookie ni mesure d’audience.</p></div></div></footer>
<script src="/assets/site.js" defer></script>{script}
</body>
</html>
'''
# La même page deux fois, l'une sur l'autre : les noms à gauche du mur, les repères à droite.
_h=f'''<p class="acte__t">Note au comité de direction</p>
<p>{N('Claire Aubert','Personne 1')} propose le rachat de la société {N('Verdane Logistique','Société 1')} pour {N('14 millions d’euros','Montant 1')}. Le vendeur, {N('Hugo Delattre','Personne 2')}, se retire pour raison de santé : {N('insuffisance cardiaque','Santé 1')}.</p>
<p>Le premier client pèse plus du tiers des ventes. Son contrat se termine en mars. Faut-il signer avant ?</p>'''
face=f'''<div class="face" id="face"><div class="face__t"><p>Sur votre ordinateur</p><p>Ce que Claude reçoit</p></div>
<div class="face__p"><div class="planche">{_h}</div><div class="planche planche--m" aria-hidden="true">{_h}</div><input type="range" id="mur" min="0" max="100" value="50" aria-label="Déplacer le mur entre votre document et ce que Claude reçoit" hidden><span class="face__m" aria-hidden="true"><i></i></span></div></div>'''
DEMO='mailto:hello@bekovo.com?subject=D%C3%A9monstration%20Nameless'
juridique=f'''<div class="acte" data-doc="juridique">
      <p class="acte__t">Contrat de travaux</p>
      <p>Entre la société {B('Bertin Rénovation','Société 1','s1')} et Mme {B('Claire Aubert','Personne 1','p1')}, demeurant {B('14 rue des Tanneurs','Adresse 1','a1')}, {B('59800 Lille','Lieu 1','l1')}.</p>
      <p><b>Article 3.</b> Le chantier est livré avant le 30 juin. Au-delà, {B('Bertin Rénovation','Société 1','s1')} doit {B('50 euros','Montant 3','e3')} par jour, dans la limite de {B('1 000 euros','Montant 2','e2')}.</p>
      <p><b>Article 5.</b> L’acompte de {B('12 000 euros','Montant 1','e1')} versé par Mme {B('Aubert','Personne 1b','p1b')} reste acquis à l’entreprise, même si le chantier ne commence pas.</p>
      <p><b>Article 8.</b> Le présent contrat s’inscrit dans le projet {B('Halcyon','Autre 1','x')}.</p>
    </div>'''
entreprise=f'''<div class="acte" data-doc="entreprise" hidden>
      <p class="acte__t">Note au comité de direction</p>
      <p>Le projet {B('Halcyon','Autre 1','x')} prévoit le rachat de la société {B('Verdane Logistique','Société 2','s2')} pour {B('14 millions d’euros','Montant 1','e1')}.</p>
      <p>Son premier client, la société {B('Ormeval Distribution','Société 1','s1')}, pèse {B('38 %','Pourcentage 1','f1')} du chiffre d’affaires. Son contrat se termine en mars.</p>
      <p>M. {B('Hugo Delattre','Personne 1','p1')} mène la négociation. L’annonce est prévue le 12 mai.</p>
    </div>'''
sante=f'''<div class="acte" data-doc="sante" hidden>
      <p class="acte__t">Compte rendu de consultation</p>
      <p>Mme {B('Inès Carpentier','Personne 1','p1')}, née le {B('3 février 1968','Naissance 1','n1')}, suivie par le Dr {B('Marc Vasselin','Personne 2','p2')}.</p>
      <p>Elle souffre d’une {B('insuffisance cardiaque','Santé 1','m1')} et prend du {B('bisoprolol','Autre 1','x')}. Essoufflement à l’effort depuis trois semaines.</p>
      <p>Contrôle prévu à {B('Roubaix','Lieu 1','l1')}. À joindre au {B('06 12 34 56 78','Téléphone 1','t1')}.</p>
    </div>'''
# Qui repère quoi : relevé détecteur par détecteur sur cette phrase, avec le moteur de Nameless.
DET=['Vocabulaire médical','Règles françaises','Presidio','Langue (Mac)','Dictionnaire']
MOTS=[('Claire Aubert',[1,2,3],'Personne 1'),('06 12 34 56 78',[1,2],'Téléphone 1'),('hernie discale',[0],'Santé 1'),('Bertin Rénovation',[1],'Société 1'),('Halcyon',[4],None)]
def ligne(v,vus,rep):
    c=''.join(f'<td class="{"vu" if i in vus else ""}{" apres" if i>vus[0] else ""}">'+(f'<span>{DET[i]}</span>' if i in vus else '')+'</td>' for i in range(5))
    f=f'<span class="m">{rep}</span>' if rep else '<span class="m m--doute">À trancher</span>'
    return f'<tr class="{"" if rep else "inconnu"}"><th scope="row">{v}</th>{c}<td class="sortie">{f}</td></tr>'
circuit='<table class="circuit"><thead><tr><td></td>'+''.join(f'<th scope="col">{d}</th>' for d in DET)+'<th scope="col">Résultat</th></tr></thead><tbody>'+''.join(ligne(*m) for m in MOTS)+'</tbody></table>'
def mur(nom,sens):
    fin={'stop':'<span class="sr">Claude ne le reçoit pas.</span>','aller':'Reçu','libre':'Reçu en clair','retour':'Renvoyée'}[sens]
    return f'<li class="{sens}"><span class="mur__n">{nom}</span><span class="mur__b"></span><span class="mur__m"></span><span class="mur__f">{fin}</span></li>'
passage='<ul class="mur"><li class="mur__t"><h3>Votre ordinateur</h3><span></span><span class="mur__m"></span><h3>Claude</h3></li>'+''.join(mur(*x) for x in [('Le document d’origine','stop'),('Le nom des fichiers','stop'),('La table des noms','stop'),('Vos conversations avec les vrais noms','stop'),('Le texte masqué','aller'),('Votre question masquée','aller'),('Les mots que vous laissez visibles','libre'),('La réponse, avec les repères','retour')])+'</ul>'
accueil=f'''<main id="contenu">
<section class="ouverture"><div class="wrap">
  <h1 class="geant"><span>Claude lit le dossier.</span> <span>Pas le nom de {N('Claire Aubert','Personne 1','n--lever')}.</span></h1>
  <div class="ouverture__bas">
    <p class="lead">Contrat, projet de rachat, compte rendu médical : Nameless masque les noms, et les montants si vous le voulez, avant l’envoi. Les vrais noms reviennent dans la réponse.</p>
    <div class="actions"><a class="btn btn--accent btn--xl" href="/installer/">Demander Nameless</a><a class="btn btn--ghost btn--xl" href="#essai">Essayer sur un exemple</a></div>
  </div>
  {face}
</div></section>
<section id="trajet" class="trajet"><div class="wrap">
  <h2 class="grand">Le trajet d’un document</h2>
  {trajet()}
</div></section>
<section id="essai" class="essai"><div class="wrap">
  <h2 class="grand">Masquez un document de votre métier</h2>
  <div class="metiers" id="metiers" role="group" aria-label="Choisir un document"><button type="button" data-doc="juridique" aria-pressed="true">Juridique</button><button type="button" data-doc="entreprise" aria-pressed="false">Entreprise</button><button type="button" data-doc="sante" aria-pressed="false">Santé</button></div>
  <ol class="etapes" id="etapes"><li>Déposer</li><li>Trancher</li><li>Relire</li><li>Lire la réponse</li></ol>
  <div class="etabli">
    <div class="actes" id="actes">{juridique}{entreprise}{sante}</div>
    <div class="poste" id="poste" aria-live="polite">
      <h3>Claude raisonne sur les repères, vous lisez les noms</h3>
      <p>« L’article 5 est défavorable à Personne 1 » s’affiche, sur votre ordinateur, « L’article 5 est défavorable à Claire Aubert ».</p>
    </div>
  </div>
  <p class="mention">Documents inventés, réponses écrites d’avance. Rien n’est envoyé depuis cette page.</p>
</div></section>
<section id="detection" class="dossiers"><div class="wrap">
  <h2 class="grand">Cinq lectures avant l’envoi</h2>
  <p class="phrase">« Mme Claire Aubert, joignable au 06 12 34 56 78, souffre d’une hernie discale depuis le chantier Halcyon de la société Bertin Rénovation. »</p>
  {circuit}
  <p class="legende">Un seul détecteur suffit pour masquer un mot. Sur Windows, la lecture propre au Mac manque : l’outil vous demande plus souvent de trancher. S’il est inconnu du dictionnaire, l’envoi reste bloqué jusqu’à votre décision.</p>
</div></section>
<section id="dossiers" class="pieces2"><div class="wrap cas">
  <article>
    <h2>Une personne garde son numéro dans tout le dossier</h2>
    {liens()}
    <p>Chaque façon d’écrire le nom a sa lettre. Claude peut donc recouper les pièces sans connaître les noms. Vous ajoutez une pièce quand vous voulez.</p>
  </article>
  <article>
    <h2>Ce que le fichier Word cache</h2>
    <ul class="couches">
      <li><span>Auteur du fichier</span><b>Paul Durand</b></li>
      <li><span>Commentaire</span><b>Mme Aubert accepterait moins</b></li>
      <li><span>Texte supprimé</span><b><del>Notre plancher est de 41 000 euros</del></b></li>
      <li class="dessus"><span>Ce que vous voyez</span><b>Le prix des travaux est fixé à 48 000 euros.</b></li>
    </ul>
    <p>L’outil vous montre ces couches. Aucune ne part sans votre accord.</p>
  </article>
</div></section>
<section id="donnees" class="frontiere"><div class="wrap">
  <h2 class="grand">Ce qui passe, ce qui reste</h2>
  {passage}
  <p class="acces">La table des noms et vos conversations sont chiffrées en AES-256. On entre avec Touch ID, Windows Hello ou le mot de passe de l’ordinateur, et l’outil se verrouille après 30 minutes sans activité.</p>
</div></section>
<section id="limites" class="limites"><div class="wrap">
  <h2 class="grand">Ce que le masquage ne fait pas</h2>
  <ul>
    <li>Un dossier peut rester reconnaissable sans aucun nom : « le maire de la commune » en dit parfois assez. Votre relecture reste nécessaire.</li>
    <li>Les montants et les pourcentages restent visibles tant que vous n’activez pas leur masquage. Une fois masqués, Claude ne peut plus calculer avec. La plupart des dates restent visibles.</li>
    <li>En santé, la liste des termes médicaux est incomplète et les symptômes décrits en phrases restent visibles. L’outil n’est pas présenté comme conforme aux règles d’hébergement des données de santé.</li>
    <li>Un nom qui est aussi un mot courant, comme « rose », peut échapper au repérage.</li>
    <li>Au sens du RGPD, le masquage est une pseudonymisation : les données restent des données personnelles.</li>
    <li>Avec le modèle utilisé par défaut, Anthropic, l’éditeur de Claude, peut conserver le texte masqué 30 jours.</li>
    <li>L’outil fonctionne sur Mac Apple Silicon (M1 ou plus récent) et sur PC Windows 10 ou 11. Il lit les documents scannés sur l’ordinateur, mais une lecture automatique fait des erreurs : vous comparez le texte à l’image avant tout envoi. L’écriture manuscrite est mal lue, les annotations d’un PDF ne le sont pas. L’export en Word reprend le texte, pas la mise en page.</li>
  </ul>
</div></section>
<section id="contact" class="fin"><div class="wrap">
  <h2 class="geant geant--fin">Voyez-le travailler sur un document.</h2>
  <div class="ouverture__bas">
    <p class="lead">Nameless est un prototype, fourni sur demande. Commencez par un document sans enjeu. Pour une démonstration, écrivez-nous votre métier et le type de documents que vous relisez. N’envoyez aucun vrai document.</p>
    <div class="actions"><a class="btn btn--accent btn--xl" href="/installer/">Demander Nameless</a><a class="btn btn--ghost btn--xl" href="{DEMO}">Demander une démonstration</a></div>
  </div>
</div></section>
</main>'''
connexion=f'''<main id="contenu" class="connexion"><div class="wrap">
  <h1 class="grand">Se connecter à Nameless</h1>
  <p class="lead">Nameless est installé sur votre ordinateur, pas sur ce site : vos documents d’origine y restent. Ce bouton ouvre l’outil sur cette machine. Vous confirmez ensuite votre identité.</p>
  <div class="actions"><a class="btn btn--accent btn--xl" href="http://localhost:8110/">Ouvrir Nameless sur cet ordinateur</a></div>
  <dl class="aide">
    <div><dt>La page ne s’ouvre pas</dt><dd>Nameless n’est pas démarré. Lancez-le depuis le dossier Applications sur Mac, ou le menu Démarrer sur Windows, puis cliquez de nouveau.</dd></div>
    <div><dt>Vous êtes sur un téléphone ou un autre ordinateur</dt><dd>L’outil s’ouvre seulement sur l’ordinateur où il est installé.</dd></div>
    <div><dt>Vous n’avez pas encore Nameless</dt><dd><a class="link" href="/installer/">Demandez-le pour votre ordinateur</a>, ou <a class="link" href="{DEMO}">demandez une démonstration</a>.</dd></div>
  </dl>
</div></main>'''
DEMANDE='mailto:hello@bekovo.com?subject=Installer%20Nameless&amp;body=Bonjour%2C%0A%0AJe%20souhaite%20installer%20Nameless.%0A%0AMon%20m%C3%A9tier%20%3A%20%0AMon%20ordinateur%20(Mac%20M1%20ou%20plus%20r%C3%A9cent%2C%20ou%20Windows)%20%3A%20%0A'
EMPREINTE=open('empreinte.txt').read().split()[0]
EMPREINTE_WIN=open('empreinte-windows.txt').read().split()[0]
etapes=lambda *l:'<ol class="pose">'+''.join(f'<li><h4>{t}</h4><p>{p}</p></li>' for t,p in l)+'</ol>'
CLE=('Ajoutez votre clé Claude','Elle se crée sur platform.claude.com, avec votre propre compte, qui vous facture les analyses. Sans clé, vous pouvez déjà masquer un document et l’exporter.')
installer=f'''<main id="contenu" class="connexion"><div class="wrap">
  <h1 class="grand">Installer Nameless sur votre ordinateur</h1>
  <p class="lead">Nameless est fourni sur demande, pour Mac et pour Windows : écrivez-nous, nous vous envoyons le fichier d’installation. Le masquage se fait ensuite sur votre ordinateur, même sans internet.</p>
  <div class="actions"><a class="btn btn--accent btn--xl" href="{DEMANDE}">Demander Nameless par mail</a></div>
  <h2 class="moyen">Une fois le fichier reçu</h2>
  <div class="systemes">
  <section aria-labelledby="mac"><h3 id="mac">Sur Mac</h3><p class="requis">Puce Apple (M1 ou plus récent), macOS 13.5 ou plus. Pour vérifier : menu Pomme, « À propos de ce Mac ».</p>
  {etapes(('Ouvrez Nameless.pkg','macOS affiche un avertissement : cette version n’est pas encore signée auprès d’Apple. Fermez le message sans jeter le fichier.'),('Autorisez l’ouverture','Dans Réglages Système, Confidentialité et sécurité, descendez jusqu’à Nameless.pkg et cliquez sur « Ouvrir quand même ».'),('Suivez l’installation','Lancez ensuite Nameless depuis le dossier Applications : il s’ouvre dans votre navigateur.'),('Confirmez votre identité','Avec Touch ID ou le mot de passe de votre Mac.'),CLE)}</section>
  <section aria-labelledby="windows"><h3 id="windows">Sur Windows</h3><p class="requis">Windows 10 (version 1809 ou plus) ou Windows 11, en 64 bits. Pas besoin d’être administrateur.</p>
  {etapes(('Ouvrez Nameless-Windows.exe','Windows affiche « Windows a protégé votre ordinateur » : cette version n’est pas encore signée auprès de Microsoft.'),('Autorisez l’ouverture','Cliquez sur « Informations complémentaires », puis sur « Exécuter quand même ».'),('Suivez l’installation','Lancez ensuite Nameless depuis le Bureau ou le menu Démarrer : il s’ouvre dans votre navigateur.'),('Confirmez votre identité','Avec Windows Hello ou votre mot de passe Windows.'),CLE)}</section>
  </div>
  <p class="requis">N’autorisez l’ouverture que pour un fichier que nous vous avons envoyé.</p>
  <dl class="aide">
    <div><dt>Votre Mac a une puce Intel</dt><dd>Nameless n’y fonctionne pas encore. <a class="link" href="{DEMO}">Écrivez-nous</a> pour être prévenu.</dd></div>
    <div><dt>Le bouton pour autoriser l’ouverture n’apparaît pas</dt><dd>Votre ordinateur est sans doute géré par votre entreprise : demandez à votre service informatique. Sur Windows 11, le « Contrôle intelligent des applications » peut aussi bloquer les programmes non signés.</dd></div>
    <div><dt>Vérifier le fichier</dt><dd>Empreinte SHA-256 pour Mac : <code class="empreinte">{EMPREINTE}</code><br>Pour Windows : <code class="empreinte">{EMPREINTE_WIN}</code></dd></div>
    <div><dt>Mettre à jour ou retirer Nameless</dt><dd>Pour mettre à jour, réinstallez par-dessus : vos conversations restent. Retirer l’application les garde aussi, chiffrées, dans Bibliothèque, Application Support, Nameless sur Mac, et dans AppData, Local, Nameless sur Windows.</dd></div>
  </dl>
</div></main>'''
import os
open('index.html','w').write(page('Nameless by Kovo : l’IA sur vos documents confidentiels, sans les noms','Nameless masque les noms de vos documents sur votre ordinateur. Claude analyse la version masquée, puis les vrais noms reviennent dans la réponse. Pour les avocats, les entreprises et la santé.','/',accueil,'<script src="/assets/essai.js?v=5" defer></script>'))
os.makedirs('connexion',exist_ok=True)
open('connexion/index.html','w').write(page('Se connecter à Nameless','Ouvrez Nameless sur l’ordinateur où il est installé.','/connexion/',connexion))
os.makedirs('installer',exist_ok=True)
open('installer/index.html','w').write(page('Installer Nameless sur Mac ou Windows','Demandez Nameless pour votre Mac ou votre PC Windows et suivez les cinq étapes d’installation.','/installer/',installer))
