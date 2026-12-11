# Assemble les pages du site : en-tête et pied communs + contenu de chaque page.
# Usage : python outils/assembler.py   (depuis le dossier Cabinet_kakou_doumbia_niang)
import pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent / "site"

NOM = "SCPA Kakou-Doumbia-Niang & Associés"
TEL1, TEL1_L = "+2252722427284", "+225 27 22 42 72 84"
TEL2, TEL2_L = "+2252722427483", "+225 27 22 42 74 83"
MOB, MOB_L = "+2250747658632", "+225 07 47 65 86 32"
WA = "https://wa.me/2250747658632?text=" + "Bonjour%20Ma%C3%AEtre%2C%20je%20souhaite%20prendre%20rendez-vous%20avec%20le%20cabinet."
EMAIL = "kadelamo@yahoo.fr"
ADRESSE = "Cocody II Plateaux, Carrefour Duncan, Route du Zoo, Cité Lauriers 5, Villa 1, Abidjan"
CARTE = "https://www.google.com/maps/search/?api=1&query=Cocody+II+Plateaux+Carrefour+Duncan+Route+du+Zoo+Abidjan"

I = {  # icônes en trait
    "societe": '<path d="M3 21h18M5 21V8l7-4 7 4v13M9 21v-6h6v6M9 10h.01M15 10h.01"/>',
    "balance": '<path d="M12 3v18M7 21h10M4 7h16M6 7l-3 7a3 3 0 006 0L6 7zM18 7l-3 7a3 3 0 006 0l-3-7z"/>',
    "banque": '<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18"/>',
    "acte": '<path d="M14 3H6v18h12V7l-4-4zM14 3v4h4M9 13h6M9 17h6"/>',
    "ancre": '<circle cx="12" cy="5" r="2"/><path d="M12 7v14M5 13a7 7 0 0014 0M8 10h8"/>',
    "puce": '<rect x="7" y="7" width="10" height="10"/><path d="M9 3v4M15 3v4M9 17v4M15 17v4M3 9h4M3 15h4M17 9h4M17 15h4"/>',
    "tel": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14"/><path d="M3 7l9 6 9-6"/>',
    "lieu": '<path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "wa": '<path d="M4 20l1.3-4A8 8 0 1112 20a8 8 0 01-4-1.1L4 20z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2L9 9.5z"/>',
}

def ico(n):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

SEP = '<svg class="separateur{c}" viewBox="0 0 1440 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 70 L1440 0 L1440 70 Z"/></svg>'

PAGES = [("index.html", "Accueil"), ("cabinet.html", "Le cabinet"), ("expertises.html", "Expertises"), ("contact.html", "Contact")]

def entete(actif):
    liens = "".join(
        f'<li><a href="{f}"{" aria-current=\"page\"" if f == actif else ""}>{t}</a></li>' for f, t in PAGES
    )
    return f'''<a class="visuellement-cache" href="#contenu">Aller au contenu</a>
<div class="barre-haut">
  <div class="conteneur">
    <div class="infos">
      <a href="tel:{TEL1}">{TEL1_L}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
    <span class="adresse-courte">Cocody II Plateaux · Abidjan</span>
  </div>
</div>
<header class="entete">
  <div class="conteneur">
    <a class="logo" href="index.html">
      <img src="images/logo-horizontal.png" alt="{NOM} — accueil" width="687" height="120">
    </a>
    <button class="menu-bouton" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
    </button>
    <nav class="nav" id="nav" aria-label="Menu principal">
      <ul>{liens}<li class="nav-action"><a href="contact.html#rdv">Rendez-vous</a></li></ul>
    </nav>
  </div>
</header>'''

PIED = f'''<section class="cta">
  <div class="conteneur">
    <div>
      <h2>Un dossier, une question juridique ?</h2>
      <p>Exposez-nous votre situation : un avocat du cabinet vous recontacte.</p>
    </div>
    <div class="actions">
      <a class="bouton bouton-blanc" href="tel:{TEL1}">Appeler le cabinet</a>
      <a class="bouton bouton-contour" href="{WA}">WhatsApp</a>
    </div>
  </div>
</section>
<footer class="pied">
  <div class="conteneur pied-grille">
    <div>
      <a class="logo-pied" href="index.html">
        <img src="images/logo-carre-blanc.png" alt="{NOM}" width="265" height="360">
      </a>
      <p>Cabinet d'avocats d'affaires inscrit au Barreau de Côte d'Ivoire. Conseil juridique et représentation judiciaire, spécialisé en droit OHADA et en droit des sociétés.</p>
    </div>
    <div>
      <h4>Le site</h4>
      <ul>{"".join(f'<li><a href="{f}">{t}</a></li>' for f, t in PAGES)}</ul>
    </div>
    <div>
      <h4>Expertises</h4>
      <ul>
        <li><a href="expertises.html#societes">Droit des sociétés</a></li>
        <li><a href="expertises.html#ohada">Actes uniformes OHADA</a></li>
        <li><a href="expertises.html#fiscal">Fiscal &amp; douanes</a></li>
        <li><a href="expertises.html#bancaire">Banque &amp; assurances</a></li>
      </ul>
    </div>
    <div>
      <h4>Nous joindre</h4>
      <ul>
        <li><a href="{CARTE}" target="_blank" rel="noopener">{ADRESSE}</a></li>
        <li><a href="tel:{TEL1}">{TEL1_L}</a></li>
        <li><a href="tel:{TEL2}">{TEL2_L}</a></li>
        <li><a href="tel:{MOB}">{MOB_L}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
  </div>
  <div class="pied-bas">
    <div class="conteneur">
      <span>© <span id="annee">2026</span> {NOM}. Tous droits réservés.</span>
      <span>Barreau de Côte d'Ivoire · Abidjan</span>
    </div>
  </div>
</footer>
<a class="haut-de-page" href="#contenu" aria-label="Revenir en haut">↑</a>
<script src="menu.js"></script>
<!-- Statistiques de visite Vercel Web Analytics (sans cookie). Ne fonctionne qu'une fois le site en ligne sur Vercel. -->
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>'''

def page(fichier, titre, description, corps):
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="images/partage.png">
<link rel="icon" href="images/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
{entete(fichier)}
<main id="contenu">
{corps}
</main>
{PIED}
</body>
</html>
'''
    (RACINE / fichier).write_text(html, encoding="utf-8")

# ---------------------------------------------------------------- Domaines
DOMAINES = [
    ("societes", "societe", "Droit des sociétés commerciales et des sociétés d'État",
     "Constitution, gouvernance, opérations sur le capital, restructurations et contentieux entre associés, pour les sociétés privées comme pour les entreprises publiques.", True),
    ("ohada", "balance", "Actes uniformes OHADA",
     "Application des différents Actes uniformes : droit commercial général, sociétés, sûretés, procédures collectives, recouvrement et voies d'exécution, arbitrage.", True),
    ("fiscal", "acte", "Droit fiscal",
     "Conseil en fiscalité des entreprises, assistance lors des contrôles et accompagnement du contentieux fiscal.", False),
    ("bancaire", "banque", "Droit et techniques bancaires",
     "Opérations et contrats bancaires, garanties et sûretés, relations entre établissements de crédit et clientèle.", False),
    ("notarial", "acte", "Droit notarial",
     "Sécurisation des actes et des opérations qui relèvent du notariat, en lien avec les études notariales.", False),
    ("commercial", "societe", "Droit commercial général",
     "Contrats commerciaux, statut du commerçant, bail commercial, fonds de commerce et litiges entre opérateurs économiques.", False),
    ("maritime", "ancre", "Droit maritime",
     "Transport de marchandises par mer, affrètement, avaries et litiges portuaires.", False),
    ("douanes", "acte", "Droit des douanes",
     "Régimes douaniers, opérations d'import-export et contentieux douanier.", False),
    ("assurances", "balance", "Droit des assurances",
     "Contrats d'assurance, gestion des sinistres et contentieux entre assureurs et assurés.", False),
    ("immobilier", "societe", "Droit immobilier",
     "Acquisitions, ventes, baux, construction et contentieux immobilier.", False),
    ("foncier", "lieu", "Droit foncier",
     "Sécurisation des droits fonciers, procédures d'immatriculation et litiges sur les terrains.", False),
    ("digital", "puce", "Droit du digital et de la propriété intellectuelle",
     "Marques, droits d'auteur, protection des créations et des actifs immatériels de l'entreprise.", False),
    ("ntic", "puce", "Droit des nouvelles technologies de l'information et de la communication",
     "Contrats informatiques, commerce électronique, données personnelles et régulation des télécommunications.", False),
    ("penal", "balance", "Droit pénal général et spécial",
     "Assistance et défense devant les juridictions pénales, notamment en droit pénal des affaires.", False),
]

# ---------------------------------------------------------------- Accueil
vedettes = [DOMAINES[i] for i in (0, 1, 2, 3, 6, 11)]
blurbs = "".join(f'''<article class="blurb">
  <div class="blurb-icone">{ico(ic)}</div>
  <h3>{t}</h3>
  <p>{d}</p>
  <a class="lien-fleche" href="expertises.html#{a}">En savoir plus</a>
</article>''' for a, ic, t, d, _ in vedettes)

page("index.html",
     "SCPA Kakou-Doumbia-Niang & Associés — Avocats d'affaires à Abidjan",
     "Cabinet d'avocats à Abidjan : conseil juridique et représentation judiciaire et arbitrale des entreprises et institutions publiques. Droit OHADA, droit des sociétés, fiscal, bancaire, maritime.",
f'''<section class="heros">
  <img class="heros-embleme" src="images/logo-carre-blanc.png" alt="" aria-hidden="true">
  <div class="conteneur">
    <p class="surtitre">Société Civile Professionnelle d'Avocats · Abidjan</p>
    <h1>Le droit des affaires, <em>du conseil au prétoire.</em></h1>
    <p class="chapeau">Nous accompagnons les entreprises et les institutions publiques en conseil juridique et les représentons devant les juridictions et les instances arbitrales, avec une spécialité : le droit communautaire OHADA et le droit des sociétés.</p>
    <div class="actions">
      <a class="bouton bouton-plein" href="contact.html#rdv">Prendre rendez-vous</a>
      <a class="bouton bouton-contour" href="expertises.html">Nos expertises</a>
    </div>
  </div>
  {SEP.format(c="")}
</section>

<div class="conteneur chiffres-wrap">
  <div class="chiffres">
    <div class="chiffre"><strong>3</strong><span>Avocats</span></div>
    <div class="chiffre"><strong>5</strong><span>Juristes spécialisés</span></div>
    <div class="chiffre"><strong>14</strong><span>Domaines d'expertise</span></div>
    <div class="chiffre"><strong>2</strong><span>Métiers : conseil &amp; contentieux</span></div>
  </div>
</div>

<section class="section apparait">
  <div class="conteneur split">
    <div>
      <p class="surtitre">Le cabinet</p>
      <h2>Deux compétences réunies au service de l'entreprise</h2>
      <p class="lead">La SCPA Kakou-Doumbia-Niang &amp; Associés associe des avocats rompus aux procédures contentieuses et des juristes d'affaires qui connaissent les contraintes du monde de l'entreprise.</p>
      <ul class="liste-coches">
        <li><span><strong>Expertise juridique</strong> dans chacun de nos domaines de compétence.</span></li>
        <li><span><strong>Maîtrise des techniques procédurales</strong>, portée par des avocats à l'expérience confirmée.</span></li>
        <li><span><strong>Sens des réalités de l'entreprise</strong>, grâce à des juristes d'affaires expérimentés en conseil.</span></li>
      </ul>
      <a class="bouton bouton-contour-sombre" href="cabinet.html">Découvrir le cabinet</a>
    </div>
    <div class="encart">
      <blockquote>Une expertise juridique, la maîtrise de la procédure et la sensibilité aux contraintes de l'entreprise.</blockquote>
      <p class="signature">SCPA Kakou-Doumbia-Niang &amp; Associés</p>
    </div>
  </div>
</section>

<section class="section section-alt apparait">
  <div class="conteneur">
    <div class="entete-section centre">
      <p class="surtitre">Domaines d'intervention</p>
      <h2>Une expertise confirmée en droit des affaires</h2>
      <p>Spécialistes du droit communautaire OHADA et du droit des sociétés, nous couvrons l'ensemble des besoins juridiques de l'entreprise.</p>
    </div>
    <div class="blurbs">{blurbs}</div>
    <p style="text-align:center;margin-top:2.5rem"><a class="bouton bouton-plein" href="expertises.html">Voir les 14 domaines</a></p>
  </div>
</section>

<section class="section sombre apparait">
  <div class="conteneur">
    <div class="entete-section">
      <p class="surtitre">Notre démarche</p>
      <h2>Comment nous travaillons avec vous</h2>
    </div>
    <div class="etapes">
      <div class="etape"><h3>Écoute et analyse</h3><p>Nous prenons le temps de comprendre votre activité, vos enjeux et vos contraintes avant de qualifier juridiquement la situation.</p></div>
      <div class="etape"><h3>Stratégie</h3><p>Nous vous présentons les options possibles, leurs risques et leurs délais, pour que la décision vous appartienne en toute connaissance.</p></div>
      <div class="etape"><h3>Conseil ou représentation</h3><p>Nous rédigeons, négocions, ou défendons vos intérêts devant les juridictions et les instances arbitrales.</p></div>
    </div>
  </div>
</section>

<section class="section apparait">
  <div class="conteneur split inverse">
    <div>
      <p class="surtitre">Nos clients</p>
      <h2>Entreprises et institutions publiques</h2>
      <p class="lead">Le cabinet offre aux entreprises et aux institutions publiques une assistance juridique adaptée à leurs besoins et à leurs contraintes, en conseil comme en contentieux.</p>
      <a class="lien-fleche" href="contact.html">Nous présenter votre besoin</a>
    </div>
    <div class="coord">
      <div class="coord-item"><div class="blurb-icone">{ico("balance")}</div><div><h3>Contentieux</h3><p>Représentation devant les juridictions et en arbitrage.</p></div></div>
      <div class="coord-item"><div class="blurb-icone">{ico("acte")}</div><div><h3>Conseil</h3><p>Rédaction d'actes, audits et avis juridiques.</p></div></div>
      <div class="coord-item"><div class="blurb-icone">{ico("societe")}</div><div><h3>Accompagnement</h3><p>Suivi juridique des opérations de l'entreprise.</p></div></div>
    </div>
  </div>
</section>''')

# ---------------------------------------------------------------- Cabinet
page("cabinet.html",
     "Le cabinet — SCPA Kakou-Doumbia-Niang & Associés",
     "Présentation de la SCPA Kakou-Doumbia-Niang & Associés : trois avocats et cinq juristes spécialisés en droit OHADA et droit des sociétés, à Abidjan.",
f'''<section class="heros heros-page">
  <img class="heros-embleme" src="images/logo-carre-blanc.png" alt="" aria-hidden="true">
  <div class="conteneur">
    <p class="fil"><a href="index.html">Accueil</a> / Le cabinet</p>
    <h1>Un cabinet d'avocats d'affaires au cœur d'Abidjan</h1>
  </div>
  {SEP.format(c="")}
</section>

<section class="section apparait">
  <div class="conteneur split">
    <div>
      <p class="surtitre">Qui sommes-nous</p>
      <h2>Conseil juridique et représentation judiciaire</h2>
      <p class="lead">La Société Civile Professionnelle d'Avocats Kakou-Doumbia-Niang &amp; Associés intervient dans les domaines du conseil juridique et de la représentation judiciaire.</p>
      <p>Le cabinet comprend trois avocats et cinq juristes spécialisés en droit communautaire OHADA et en droit des sociétés, avec une large expérience dans l'accompagnement juridique et la représentation de nos clients devant les instances judiciaires et arbitrales.</p>
      <p>Inscrit au Barreau de Côte d'Ivoire, le cabinet est installé à Cocody II Plateaux, à Abidjan.</p>
    </div>
    <div class="encart">
      <blockquote>Des avocats pour la procédure, des juristes d'affaires pour le conseil : une seule équipe pour vos dossiers.</blockquote>
      <p class="signature">3 avocats · 5 juristes</p>
    </div>
  </div>
</section>

<section class="section sombre apparait">
  <div class="conteneur">
    <div class="entete-section">
      <p class="surtitre">Ce que nous apportons</p>
      <h2>Une assistance complète aux entreprises et aux institutions publiques</h2>
    </div>
    <div class="etapes">
      <div class="etape"><h3>L'expertise</h3><p>Une connaissance approfondie des matières juridiques qui relèvent de nos domaines de compétence.</p></div>
      <div class="etape"><h3>La procédure</h3><p>La maîtrise des techniques procédurales, par des avocats à l'expérience confirmée dans la gestion des procédures contentieuses.</p></div>
      <div class="etape"><h3>L'entreprise</h3><p>La sensibilité aux besoins et contraintes du monde de l'entreprise, par des juristes d'affaires à la longue expérience du conseil.</p></div>
    </div>
  </div>
</section>

<section class="section section-alt apparait">
  <div class="conteneur">
    <div class="entete-section centre">
      <p class="surtitre">L'équipe</p>
      <h2>Les associés</h2>
      <p>Autour des associés, cinq juristes spécialisés accompagnent les dossiers de nos clients.</p>
    </div>
    <div class="equipe">
      <article class="membre"><div class="membre-portrait"><span>DK</span></div><div class="membre-corps"><h3>Maître Delphine Kakou</h3><p class="role">Avocate associée</p></div></article>
      <article class="membre"><div class="membre-portrait"><span>ID</span></div><div class="membre-corps"><h3>Maître Issiaka Doumbia</h3><p class="role">Avocat associé</p></div></article>
      <article class="membre"><div class="membre-portrait"><span>N</span></div><div class="membre-corps"><h3>Maître Niang</h3><p class="role">Avocat associé</p><p class="note-a-completer">Prénom à compléter</p></div></article>
    </div>
  </div>
</section>''')

# ---------------------------------------------------------------- Expertises
cartes = "".join(f'''<article class="expertise{" vedette" if v else ""}" id="{a}">
  <div class="expertise-num">{i:02d}</div>
  <div>{'<span class="etiquette">Cœur de métier</span>' if v else ""}<h3>{t}</h3><p>{d}</p></div>
</article>''' for i, (a, ic, t, d, v) in enumerate(DOMAINES, 1))

page("expertises.html",
     "Expertises — SCPA Kakou-Doumbia-Niang & Associés",
     "Les 14 domaines d'expertise du cabinet : droit des sociétés, Actes uniformes OHADA, fiscal, bancaire, notarial, commercial, maritime, douanes, assurances, immobilier, foncier, digital, NTIC, pénal.",
f'''<section class="heros heros-page">
  <img class="heros-embleme" src="images/logo-carre-blanc.png" alt="" aria-hidden="true">
  <div class="conteneur">
    <p class="fil"><a href="index.html">Accueil</a> / Expertises</p>
    <h1>Quatorze domaines, une même exigence</h1>
  </div>
  {SEP.format(c=" vers-alt")}
</section>

<section class="section section-alt">
  <div class="conteneur">
    <div class="entete-section">
      <p class="surtitre">Domaines de compétence</p>
      <h2>Une expertise développée depuis plusieurs années</h2>
      <p>En conseil comme en contentieux, devant les juridictions comme en arbitrage, le cabinet intervient dans les matières suivantes.</p>
    </div>
    <div class="expertises">{cartes}</div>
  </div>
</section>''')

# ---------------------------------------------------------------- Contact
page("contact.html",
     "Contact — SCPA Kakou-Doumbia-Niang & Associés",
     "Contacter le cabinet d'avocats Kakou-Doumbia-Niang & Associés à Cocody II Plateaux, Abidjan : téléphone, WhatsApp, email et adresse.",
f'''<section class="heros heros-page">
  <img class="heros-embleme" src="images/logo-carre-blanc.png" alt="" aria-hidden="true">
  <div class="conteneur">
    <p class="fil"><a href="index.html">Accueil</a> / Contact</p>
    <h1>Parlons de votre dossier</h1>
  </div>
  {SEP.format(c="")}
</section>

<section class="section" id="rdv">
  <div class="conteneur contact-grille">
    <div>
      <p class="surtitre">Coordonnées</p>
      <h2 style="font-size:var(--t-2xl)">Le cabinet</h2>
      <div class="coord">
        <div class="coord-item"><div class="blurb-icone">{ico("lieu")}</div><div><h3>Adresse</h3><a href="{CARTE}" target="_blank" rel="noopener">{ADRESSE}</a></div></div>
        <div class="coord-item"><div class="blurb-icone">{ico("tel")}</div><div><h3>Téléphone</h3><p><a href="tel:{TEL1}">{TEL1_L}</a><br><a href="tel:{TEL2}">{TEL2_L}</a><br><a href="tel:{MOB}">{MOB_L}</a></p></div></div>
        <div class="coord-item"><div class="blurb-icone">{ico("mail")}</div><div><h3>Email</h3><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
      </div>
    </div>
    <div class="panneau-ecrire">
      <p class="surtitre">Rendez-vous</p>
      <h2>Exposez-nous votre situation</h2>
      <p>Appelez le cabinet, écrivez-nous sur WhatsApp ou par email en décrivant brièvement votre besoin. Un avocat vous recontacte pour convenir d'un rendez-vous.</p>
      <div class="actions">
        <a class="bouton bouton-plein" href="tel:{TEL1}">Appeler le cabinet</a>
        <a class="bouton bouton-contour" href="{WA}">Écrire sur WhatsApp</a>
        <a class="bouton bouton-contour" href="mailto:{EMAIL}?subject=Demande%20de%20rendez-vous">Envoyer un email</a>
      </div>
    </div>
  </div>
</section>''')

print("Pages écrites dans", RACINE)
