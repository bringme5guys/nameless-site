"""Schémas de l'accueil, dessinés en SVG. Couleurs par classes (nameless.css) : la CSP interdit les styles en ligne."""
def txt(x,y,s,c='',a='start'): return f'<text x="{x}" y="{y}" class="{c}" text-anchor="{a}">{s}</text>'
def feuille(x,y,w,lignes,h=None):
    """Une page : ('g',largeur) texte gris, ('n',nom) nom lisible, ('m',repère) masqué, ('d',mot) à trancher."""
    h=h or 28+len(lignes)*24; o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" class="s-papier"/>'
    for i,(t,v) in enumerate(lignes):
        b=y+18+i*24; X=x+14; W=w-28
        if t=='g': o+=f'<rect x="{X}" y="{b+4}" width="{W*v/100:.0f}" height="6" rx="1" class="s-gris"/>'
        elif t=='n': o+=txt(X,b+12,v,'s-nom')
        elif t=='m': o+=f'<rect x="{X}" y="{b-3}" width="{W}" height="20" rx="2" class="s-masque"/>'+txt(X+W/2,b+12,v,'s-rep','middle')
        elif t=='d': o+=f'<rect x="{X}" y="{b-3}" width="{W}" height="20" rx="2" class="s-doute"/>'+txt(X+W/2,b+12,v,'s-rep','middle')
    return o
def table(x,y,w):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="100" rx="4" class="s-boite"/>'
    for i,(a,b) in enumerate([('Claire Aubert','P. 1'),('Bertin Rénov.','S. 1'),('Halcyon','A. 1')]):
        Y=y+27+i*28; o+=txt(x+12,Y,a,'s-petit')+f'<rect x="{x+w-46}" y="{Y-14}" width="36" height="19" rx="2" class="s-masque"/>'+txt(x+w-28,Y,b,'s-rep','middle')
    return o
def fil(d,c=''): return f'<path d="{d}" class="s-fil {c}"/><path d="{d}" class="s-flux {c}" pathLength="100"/>'
def pointe(x,y,s): 
    d={'d':f'M{x-8} {y-6}L{x} {y}L{x-8} {y+6}','g':f'M{x+8} {y-6}L{x} {y}L{x+8} {y+6}','b':f'M{x-6} {y-8}L{x} {y}L{x+6} {y-8}','h':f'M{x-6} {y+8}L{x} {y}L{x+6} {y+8}'}[s]
    return f'<path d="{d}" class="s-pointe"/>'
CLAIR=[('g',90),('n','Claire Aubert'),('g',70),('n','Bertin Rénovation'),('n','Halcyon')]
FLOU=[('g',90),('m','Personne 1'),('g',70),('m','Société 1'),('d','Halcyon ?')]
FINI=[('g',90),('m','Personne 1'),('g',70),('m','Société 1'),('m','Autre 1')]
REP=[('n','Claire Aubert'),('g',95),('g',60),('n','Bertin Rénovation'),('g',80)]
def claude(x,y,w,h):
    cx=x+w/2
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" class="s-dehors"/>'+txt(cx,y+h/2+4,'Claude','s-titre','middle')+txt(cx,y+h/2+26,'ne voit que les repères','s-petit','middle')
def trajet():
    AL='Schéma du trajet d’un document. Sur votre ordinateur : 1, le document arrive avec ses noms ; 2, les noms sont masqués ; 3, vous relisez et tranchez les mots inconnus. 4, Claude, à l’extérieur, analyse la version masquée. De retour sur votre ordinateur : 5, la table des noms, chiffrée, remet les vrais noms ; 6, vous lisez la réponse.'
    g=f'<svg class="schema schema--large" viewBox="0 0 1200 500" role="img" aria-label="{AL}">'
    g+='<rect x="1" y="1" width="868" height="498" rx="6" class="s-zone"/>'+txt(28,36,'Votre ordinateur','s-titre')
    g+=fil('M212 158H332')+fil('M512 158H632')+fil('M812 158H1000')
    g+=fil('M1000 392H512')+fil('M332 392H212')+'<path d="M422 238V330" class="s-lien"/>'
    for x,y,s in [(332,158,'d'),(632,158,'d'),(1000,158,'d'),(512,392,'g'),(212,392,'g'),(422,338,'b')]: g+=pointe(x,y,s)
    g+=feuille(32,84,180,CLAIR)+feuille(332,84,180,FLOU)+feuille(632,84,180,FINI)+table(332,342,180)+feuille(32,318,180,REP)
    g+=claude(1000,84,198,382)+feuille(1019,102,160,FINI)+feuille(1019,338,160,[('m','Personne 1'),('g',95),('m','Société 1'),('g',70)],112)
    g+='<path d="M869 1V499" class="s-mur"/>'
    for x,y,s in [(32,72,'1. Votre document'),(332,72,'2. Les noms sont masqués'),(632,72,'3. Vous relisez'),(1000,72,'4. Claude analyse'),(332,300,'5. Les noms reviennent'),(32,306,'6. Vous lisez la réponse')]: 
        if s[0]=='5': g+=f'<rect x="326" y="284" width="190" height="24" class="s-fondzone"/>'
        g+=txt(x,y,s,'s-etape')
    g+=txt(690,416,'réponse, avec les repères','s-petit','middle')
    g+=txt(422,464,'table des noms, chiffrée','s-petit','middle')+'</svg>'
    p=f'<svg class="schema schema--etroit" viewBox="0 0 360 780" role="img" aria-label="{AL}">'
    p+='<rect x="1" y="1" width="358" height="622" rx="6" class="s-zone"/>'+txt(14,30,'Votre ordinateur','s-titre')
    p+=fil('M91 216V262')+fil('M91 410V456')+fil('M91 604V676')+fil('M269 676V566')+fil('M269 440V216')+'<path d="M168 336H186V500H190" class="s-lien"/>'
    for x,y,s in [(91,240,'b'),(91,434,'b'),(91,676,'b'),(269,566,'h'),(269,216,'h')]: p+=pointe(x,y,s)
    C=[('g',90),('n','Claire Aubert'),('g',70),('n','Bertin Rénov.'),('n','Halcyon')]; R=[('n','Claire Aubert'),('g',95),('g',60),('n','Bertin Rénov.'),('g',80)]
    p+=feuille(14,68,154,C)+feuille(14,262,154,FLOU)+feuille(14,456,154,FINI)+table(192,466,154)+feuille(192,68,154,R)
    for x,y,s in [(14,58,'1. Document'),(14,254,'2. Masquage'),(14,448,'3. Relecture'),(192,458,'5. Retour des noms'),(192,58,'6. Réponse')]:
        if s[0] in '235': p+=f'<rect x="{x-3}" y="{y-15}" width="150" height="20" class="s-fondzone"/>'
        p+=txt(x,y,s,'s-etape')
    p+='<path d="M1 623H359" class="s-mur"/>'+claude(1,678,358,100).replace('>Claude<','>4. Claude<')+'</svg>'
    return g+p
def liens():
    """Trois pièces, trois écritures, les mêmes repères."""
    D=[('Contrat',0,[('Claire Aubert','p'),('Bertin Rénovation','s')]),('Assignation',142,[('AUBERT Claire','b')]),('Courrier',246,[('Aubert','c'),('Bertin Rénovation','s')])]
    Y={'p':43,'b':93,'c':143,'s':300}; g='<svg class="liens" viewBox="0 0 560 366" role="img" aria-label="Dans le contrat, l’assignation et le courrier, Claire Aubert devient Personne 1, AUBERT Claire Personne 1b et Aubert Personne 1c : le même numéro signale une seule personne. Bertin Rénovation devient partout Société 1.">'
    traits=boites=''
    for t,y,n in D:
        boites+=txt(0,y+16,t,'s-petit')
        for i,(v,k) in enumerate(n):
            b=y+26+i*42; boites+=f'<rect x="0" y="{b}" width="206" height="34" rx="3" class="s-papier"/>'+txt(14,b+23,v,'s-nomg')
            traits+=f'<path d="M206 {b+17}C300 {b+17} 300 {Y[k]} 386 {Y[k]}" class="s-lie"/>'
    chips=''.join(f'<rect x="386" y="{Y[k]-20}" width="174" height="40" rx="3" class="s-masque"/>'+txt(473,Y[k]+7,v,'s-repg','middle') for k,v in [('p','Personne 1'),('b','Personne 1b'),('c','Personne 1c'),('s','Société 1')])
    return g+traits+txt(473,192,'une seule personne','s-petit','middle')+boites+chips+'</svg>'
