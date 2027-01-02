#!/usr/bin/env python3
"""Builds the five public pages of straydogmedia.ca (2027).

    python3 tools/build_site.py            # writes index, services, work, about, contact

Every visible string is written once in French and once in English: the pages
ship French by default (the site's rule) with data-fr / data-en pairs that
assets/js/main.js swaps. Stray Dog Media is always in the third person: never
"we", "our", "us" or "I". Public claims are verified or approved only; see the
Notion implementation brief before adding figures, prices or client work.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def esc(s):
    return html.escape(s, quote=True)


def t(fr, en, tag="span", cls=None, attrs=""):
    """A bilingual element. fr/en may contain simple inline HTML."""
    c = f' class="{cls}"' if cls else ""
    a = f" {attrs}" if attrs else ""
    return f'<{tag}{c}{a} data-fr="{esc(fr)}" data-en="{esc(en)}">{fr}</{tag}>'


PLAY = '<div class="reel__play"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></div>'


def reel(w, extra_cls=""):
    href, img, alt, cat, title, preview = w["href"], w["img"], w["alt"], w["cat"], w["title"], w.get("preview")
    prev = f' data-preview="{preview}"' if preview else ""
    tgt = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    vid = (f'<video class="reel__vid" muted loop playsinline preload="none" poster="{img}"></video>' if preview else "")
    return f'''<a class="reel {extra_cls}" data-track="video_play"{prev} href="{href}"{tgt}>
  <img class="reel__media" src="{img}" alt="{esc(alt)}" loading="lazy">
  {vid}
  <div class="reel__scrim"></div>
  {PLAY}
  <div class="reel__overlay">
    {t(cat[0], cat[1], "span", "reel__cat")}
    {t(title[0], title[1], "span", "reel__title")}
  </div>
</a>'''


def faq_list(items):
    return "".join(f'''<details class="faq__item">
  <summary>{t(q[0], q[1])}</summary>
  {t(q[2], q[3], "p")}
</details>''' for q in items)


# ======================================================================
# Content
# ======================================================================

HERO = dict(
    kicker=("MARKETING · SITES WEB · PHOTO ET VIDÉO", "MARKETING · WEBSITES · PHOTO & VIDEO"),
    h1=("AU CŒUR<br>DE L’ACTION", "RIGHT IN<br>THE ACTION"),
    sub=("Du marketing pour les entreprises locales, les événements et les OBNL.",
         "Marketing for local businesses, events and non-profits."),
    body=("Stray Dog Media planifie votre campagne, crée votre site Web et réalise les photos et les vidéos qui lui donnent vie, "
          "de la barrière du rodéo jusqu’à la vitrine de votre commerce.",
          "Stray Dog Media plans the campaign, builds the website and creates the photos and video that bring it to life, "
          "from the chute gate to your storefront."),
    place=("Bilingue. Basé à Ormstown. Au service du Haut-Saint-Laurent et des environs.",
           "Bilingual. Based in Ormstown. Serving the Haut-Saint-Laurent and beyond."),
)

STATS = [
    dict(n=1151079, fr="vues organiques du contenu", en="organic content views"),
    dict(n=284724, fr="personnes ayant vu le contenu", en="viewers"),
    dict(n=4800, plus=True, fr="heures de visionnement", en="hours watched"),
    dict(n=13882, fr="interactions avec le contenu", en="content interactions"),
    dict(n=100, pct=True, fr="de vues organiques", en="organic views"),
]

PATHS = [
    dict(id="organisateurs", type="event", service="event",
         title=("Vous organisez un événement", "You run an event"),
         body=("Promotion avant, couverture pendant, contenu pour vos commanditaires après. Webdiffusion en option.",
               "Promotion before, coverage during, content for your sponsors after. Livestreaming optional."),
         cta=("Planifier votre événement", "Plan your event")),
    dict(id="entreprises", type="business", service="strategy",
         title=("Vous avez une entreprise", "You run a business"),
         body=("Un plan clair, un site qui convertit et du contenu qui garde votre entreprise visible toute l’année.",
               "A clear plan, a website that converts and content that keeps your business visible all year."),
         cta=("Planifier votre marketing", "Plan your marketing")),
    dict(id="obnl", type="nonprofit", service="photo-video",
         title=("Vous représentez un OBNL", "You represent a non-profit"),
         body=("Des récits, des vidéos et un site qui montrent à vos donateurs et partenaires ce que leur appui rend possible.",
               "Stories, video and a website that show donors and partners what their support makes possible."),
         cta=("Raconter votre histoire", "Tell your story")),
]

CASES = [
    dict(tag=("Exposition agricole · promotion et inscriptions", "Agricultural fair · promotion and registration"),
         name=("Exposition de Havelock", "Havelock Fair"),
         body=("Stray Dog Media a conçu le site Web bilingue de l’exposition et filmé les moments forts de l’édition 2025. strAI a relié "
               "les inscriptions en ligne aux feuilles de jugement et aux chèques de prix, pour 27 classes et 659 sections.",
               "Stray Dog Media built the fair’s bilingual website and filmed its 2025 highlights. strAI connected its online "
               "registration to judging sheets and prize cheques across 27 classes and 659 sections."),
         did=[("Site Web bilingue", "Bilingual website"), ("Film de faits saillants", "Highlights film"), ("Inscriptions reliées au jugement", "Registration linked to judging")],
         links=[("https://havelockfair.ca/", "Voir le site", "Visit the site"), ("https://havelockfair.ca/#film", "Voir le film", "Watch the film"),
                ("https://strai.ca/examples/havelock-fair/", "Le processus sur strai.ca", "The workflow on strai.ca")]),
    dict(tag=("Producteur agricole · campagne et rapports", "Farm producer · campaign and reporting"),
         name=("Le Boisé St-Jean-Baptiste", "Le Boisé St-Jean-Baptiste"),
         body=("Stray Dog Media a créé des reels de Noël et des modèles Canva réutilisables. Avec strAI, les ventes et l’activité "
               "en ligne sont réunies dans un rapport bilingue privé que la propriétaire consulte sur son téléphone.",
               "Stray Dog Media created Christmas reels and reusable Canva templates. With strAI, sales and online activity come "
               "together in one private bilingual report the owner checks on her phone."),
         did=[("Reels saisonniers", "Seasonal reels"), ("Modèles Canva", "Canva templates"), ("Rapport bilingue privé", "Private bilingual report")],
         links=[("https://strai.ca/examples/le-boise/", "L’histoire sur strai.ca", "The story on strai.ca")]),
]

# Six services: (key, name fr/en, one-liner fr/en, need fr/en, deliverables [(fr,en)], next step fr/en, funding service key)
SERVICES = [
    dict(key="strategy", fund="marketing",
         name=("Stratégie et consultation marketing", "Marketing strategy and consultation"),
         line=("Qui rejoindre, avec quel message, sur quels canaux, et dans quel ordre. Un plan que vous pouvez suivre.",
               "Who to reach, with what message, on which channels and in what order. A plan you can actually follow."),
         need=("Vous savez qu’il faut faire plus de marketing, mais pas par où commencer ni quoi laisser tomber.",
               "You know you need more marketing, but not where to start or what to stop doing."),
         deliv=[("Rencontre de découverte", "Discovery session"), ("Portrait de votre public et de vos canaux", "A picture of your audience and channels"),
                ("Plan d’action priorisé", "Prioritized action plan"), ("Calendrier réaliste", "A realistic calendar")],
         next=("Commencez par un appel : vous repartez avec les priorités, et une soumission si un mandat s’impose.",
               "Start with a call: you leave with the priorities, and a quote if a project makes sense.")),
    dict(key="website", fund="web",
         name=("Conception et développement Web", "Website design and development"),
         line=("Des sites bilingues, rapides et faits pour transformer les visiteurs en demandes.",
               "Bilingual, fast websites built to turn visitors into inquiries."),
         need=("Votre site est vieux, lent, unilingue, ou personne ne sait le mettre à jour.",
               "Your site is dated, slow, one-language, or nobody knows how to update it."),
         deliv=[("Structure et textes FR/EN", "Structure and FR/EN copy"), ("Design adapté au mobile", "Mobile-first design"),
                ("Formulaires de demande", "Inquiry forms"), ("Référencement local de base", "Local search basics"), ("Mesure des visites", "Visit tracking")],
         next=("Décrivez votre site actuel et vos objectifs : une soumission écrite suit.",
               "Describe your current site and goals: a written quote follows.")),
    dict(key="campaign", fund="marketing",
         name=("Campagnes et médias sociaux", "Campaigns and social media"),
         line=("Campagnes saisonnières, lancements et calendriers de contenu, avec les modèles pour publier vous-même.",
               "Seasonal campaigns, launches and content calendars, with templates so you can post yourself."),
         need=("Vous publiez quand vous avez le temps, sans plan, et les résultats sont difficiles à voir.",
               "You post when you find the time, without a plan, and results are hard to see."),
         deliv=[("Plan de campagne", "Campaign plan"), ("Contenu photo et vidéo", "Photo and video content"),
                ("Modèles Canva réutilisables", "Reusable Canva templates"), ("Calendrier de publication", "Posting calendar")],
         next=("Dites-nous ce que vous lancez et quand : le plan et le prix suivent.",
               "Say what you’re launching and when: the plan and price follow.")),
    dict(key="photo-video", fund="marketing",
         name=("Photo et vidéo", "Photography and video"),
         line=("Vidéos promotionnelles, reels, portraits et photos de produits, tournés au plus près de l’action.",
               "Promo videos, reels, portraits and product photos, shot right up close to the action."),
         need=("Vos photos et vos vidéos ne montrent pas ce qui rend votre entreprise ou votre organisme unique.",
               "Your photos and videos don’t show what makes your business or organization special."),
         deliv=[("Vidéos promotionnelles", "Promo videos"), ("Reels et formats courts", "Reels and short-form"),
                ("Photos de produits et portraits", "Product photos and portraits"), ("Entrevues et mini-documentaires", "Interviews and mini-documentaries")],
         next=("Le Sprint de contenu est la façon la plus simple de commencer.", "The Content Sprint is the easiest way to start.")),
    dict(key="event", fund="event",
         name=("Couverture d’événements et webdiffusion", "Event coverage and livestreaming"),
         line=("Films de faits saillants, photos, contenu pour commanditaires et diffusion en direct sur YouTube et Facebook.",
               "Highlight films, photos, sponsor content and live broadcasts to YouTube and Facebook."),
         need=("Votre événement dure une fin de semaine, mais vous avez besoin de contenu toute l’année pour vos commanditaires et vos ventes.",
               "Your event lasts a weekend, but you need content all year for sponsors and ticket sales."),
         deliv=[("Vidéographie et photographie sur place", "On-site video and photography"), ("Film de faits saillants", "Highlight film"),
                ("Reels pour les réseaux sociaux", "Social media reels"), ("Contenu pour commanditaires", "Sponsor content"), ("Webdiffusion en option", "Optional livestreaming")],
         next=("Envoyez la date, le lieu et la durée : la couverture et le prix suivent.",
               "Send the date, place and length: the coverage plan and price follow.")),
    dict(key="analytics", fund="digital",
         name=("Analytique et rapports", "Analytics and performance reporting"),
         line=("Des rapports simples qui montrent ce qui fonctionne, pour décider de la suite.",
               "Simple reports that show what’s working, so you can decide what comes next."),
         need=("Vous ne savez pas si vos publications, votre site ou vos campagnes rapportent quelque chose.",
               "You can’t tell whether your posts, website or campaigns are paying off."),
         deliv=[("Mise en place de la mesure", "Tracking set-up"), ("Rapport clair et bilingue", "A clear bilingual report"),
                ("Recommandations pour la suite", "Recommendations for what’s next")],
         next=("Demandez un rapport ponctuel ou un suivi régulier.", "Ask for a one-time report or ongoing reporting.")),
]

SPRINT = dict(
    items=[("Un lieu, un public, un appel à l’action", "One location, one audience, one call to action"),
           ("Jusqu’à 3 heures de tournage", "Up to 3 hours of filming"),
           ("Trois vidéos verticales de 15 à 45 secondes", "Three vertical videos, 15 to 45 seconds"),
           ("Sous-titres dans une langue convenue", "Captions in one agreed language"),
           ("Une ronde de révisions", "One round of revisions")],
)

STEPS = [
    ("Planifier", "Plan", "Un appel pour comprendre votre objectif, votre public et votre budget. Vous recevez une soumission écrite.",
     "A call to understand your goal, audience and budget. A written quote follows."),
    ("Bâtir", "Build", "Le site, la campagne ou le calendrier de contenu prend forme, avec vous à chaque étape.",
     "The website, campaign or content calendar takes shape, with you at every step."),
    ("Créer", "Create", "Tournage, photo et montage, au cœur de l’action, sans nuire au déroulement de votre journée.",
     "Filming, photos and editing, right in the action, without getting in the way of your day."),
    ("Mesurer", "Measure", "Un rapport clair sur ce qui a fonctionné, pour préparer la prochaine étape.",
     "A clear report on what worked, to plan the next step."),
]

# Portfolio: same pieces as the previous Work page (commits 741d891, f3373e5).
def W(href, img, alt, cat, title, preview=None):
    return dict(href=href, img=img, alt=alt, cat=cat, title=title, preview=preview)

EV, CO, BU, NP, SP, PO = ("Événement", "Event"), ("Communauté", "Community"), ("Entreprise", "Business"), ("OBNL", "Non-profit"), ("Sport", "Sport"), ("Portrait", "Portrait")
P = "/assets/portfolio/"
PORTFOLIO = [
    W("https://youtu.be/5f4--OnA0zs", P + "tractor-pull-2026.jpg", "Truck and tractor pull at night, Huntingdon Fair 2026", EV,
      ("Tire de camions et tracteurs · Foire de Huntingdon 2026", "Truck & Tractor Pull · Huntingdon Fair 2026"), P + "tractor-pull-2026.mp4"),
    W("#work", P + "huntingdon-demo-2026.jpg", "A red car in the demolition derby, Huntingdon Fair 2026", EV,
      ("Derby de démolition · Foire de Huntingdon 2026", "Demolition Derby · Huntingdon Fair 2026"), P + "huntingdon-demo-2026.mp4"),
    W("https://youtu.be/YZW0EBVIqaA", "https://i.ytimg.com/vi/YZW0EBVIqaA/hq720.jpg", "Shack Story opening in Ormstown", BU,
      ("Ouverture de Shack Story · Ormstown", "Shack Story opening · Ormstown")),
    W("https://youtu.be/yJEQ0cSoIE0", P + "rodeo-teaser.jpg", "Ormstown Pro Rodeo", EV, ("Rodéo Pro d’Ormstown", "Ormstown Pro Rodeo"), P + "rodeo-teaser.mp4"),
    W("https://youtu.be/_kdeRIanadk", P + "rodeo-finals-2025.jpg", "Cowboys lined up on horseback at the Rodeo Finals", EV,
      ("Finales du rodéo 2025 · jour 3", "Rodeo Finals 2025 · Day 3"), P + "rodeo-finals-2025.mp4"),
    W("#work", P + "erpromo26.jpg", "Business promo", BU, ("Vidéo promotionnelle", "Business promo"), P + "erpromo26.mp4"),
    W("https://youtu.be/CBQfJ8iGS5c", P + "ormstown-fair-parade-2025.jpg", "Ormstown Fair Parade 2025", CO,
      ("Défilé de la Foire d’Ormstown 2025", "Ormstown Fair Parade 2025"), P + "ormstown-fair-parade-2025.mp4"),
    W("#work", P + "community-garden.jpg", "Community Garden", NP, ("Jardin communautaire", "Community Garden"), P + "community-garden.mp4"),
    W("https://youtu.be/Azl3G25xECk", P + "la-grande-marche-2025.jpg", "La Grande Marche Ormstown", CO,
      ("La Grande Marche · Ormstown", "La Grande Marche · Ormstown"), P + "la-grande-marche-2025.mp4"),
    W("https://youtu.be/2bb9RBfDuow", P + "rudolph-run-2025.jpg", "Rudolph Run/Walk in Ormstown", CO,
      ("Course Rudolph · Ormstown", "Rudolph Run · Ormstown"), P + "rudolph-run-2025.mp4"),
    W("#work", P + "huntingdon-mini-demo-2026.jpg", "Kids racing power-wheel trucks in the mini demolition derby", EV,
      ("Mini démolition · Foire de Huntingdon 2026", "Mini Demo · Huntingdon Fair 2026"), P + "huntingdon-mini-demo-2026.mp4"),
    W("https://www.youtube.com/shorts/hBl2upafg30", P + "tuffer-2026.jpg", "Chris McAdam of Tuffer towing at the demolition derby", PO,
      ("Chris McAdam · Tuffer", "Chris McAdam · Tuffer"), P + "tuffer-2026.mp4"),
    W("https://youtu.be/lSh_5RM5y8Q", P + "bull-riding.jpg", "Bull Riding Highlights, Ormstown Pro Rodeo", EV,
      ("Taureaux — faits saillants", "Bull Riding Highlights")),
    W("https://youtu.be/pqJ2wZaPIRc", P + "flat-track-2025.jpg", "Flat track racing 2025", EV, ("Course sur piste 2025", "Flat Track Racing 2025")),
    W("#work", P + "lba-golf-2025.jpg", "LBA Golf Tournament 2025", EV, ("Tournoi de golf LBA 2025", "LBA Golf Tournament 2025"), P + "lba-golf-2025.mp4"),
    W("#work", P + "saracens-braids-bruises.jpg", "Ormstown Saracens women's rugby scrum", SP,
      ("Saracens d’Ormstown · Tresses et bleus", "Ormstown Saracens · Braids & Bruises"), P + "saracens-braids-bruises.mp4"),
    W("https://www.youtube.com/shorts/S869tU1DKCA", P + "derby-reel-2026.jpg", "Demolition derby cars colliding in the mud", EV,
      ("Derby de démolition 2026 · 4 cyl. stock", "Demolition Derby 2026 · 4-cyl stock"), P + "derby-reel-2026.mp4"),
    W("#work", P + "demoshort-2026.jpg", "Demolition derby cars colliding, short cut", EV,
      ("Derby de démolition 2026 · version courte", "Demolition Derby 2026 · Short cut"), P + "demoshort-2026.mp4"),
]
SHOWREEL = W("https://youtu.be/wqWkRep6uC8", P + "recap-2025.jpg", "Stray Dog Media 2025 recap", ("Rétrospective", "Showreel"),
             ("Rétrospective 2025", "2025 Year in Review"), P + "recap-2025.mp4")
HOME_WORK = [0, 2, 4]   # a high-energy event, a business, a rodeo

COVERED = [
    ("Foire de Huntingdon", "Huntingdon Fair"), ("Rodéo Pro d’Ormstown", "Ormstown Pro Rodeo"),
    ("Défilé de la Foire d’Ormstown", "Ormstown Fair Parade"), ("Défilé du père Noël de Howick", "Howick Santa Claus Parade"),
    ("Jour du Souvenir à Ormstown", "Ormstown Remembrance Day"), ("La Grande Marche", "La Grande Marche"), ("Course Rudolph", "Rudolph Run"),
]

Q_COST = ("Combien ça coûte?", "How much does it cost?",
          "Chaque projet est chiffré selon sa portée. Le Sprint de contenu a un prix fixe de lancement; pour le reste, décrivez votre projet et le prix vous revient par écrit avant toute réservation.",
          "Each project is priced on its scope. The Content Sprint has a fixed pilot price; for everything else, describe the project and the price comes back in writing before anything is booked.")
Q_WEB = ("Stray Dog Media fait-il des sites Web?", "Does Stray Dog Media build websites?",
         "Oui. De la page d’atterrissage au site bilingue complet, relié à vos formulaires de demande et à vos rapports.",
         "Yes. From a single landing page to a full bilingual site, connected to your inquiry forms and reporting.")
Q_FUND = ("Pouvez-vous nous aider à trouver du financement?", "Can you help us find funding?",
          "Stray Dog Media peut vous aider à repérer des programmes et à vérifier quelles dépenses du projet pourraient être admissibles. La décision appartient au programme : aucun financement n’est garanti, et c’est votre organisation qui présente et signe la demande.",
          "Stray Dog Media can help you find programs and check which project costs may qualify. The decision belongs to the program: no funding is guaranteed, and your organization submits and signs the application.")
Q_STRAI = ("Quelle est la différence avec strAI?", "What’s the difference with strAI?",
           "Stray Dog Media s’occupe du marketing, des sites Web, de la photo et de la vidéo. strAI, l’atelier techno de Jesse Roskies, s’occupe de l’automatisation et de l’IA. Les deux peuvent travailler ensemble sur un même projet.",
           "Stray Dog Media handles marketing, websites, photography and video. strAI, Jesse Roskies’s technology studio, handles automation and AI. The two can work together on the same project.")
Q_LANG = ("Le service est-il offert en français et en anglais?", "Is the service available in French and English?",
          "Oui. Les échanges se font en français ou en anglais. Sous-titres et textes dans l’une ou l’autre langue; des versions bilingues peuvent être ajoutées à la soumission.",
          "Yes. Communication happens in French or English. Captions and copy in either language; bilingual versions can be added to a quote.")
Q_TRAVEL = ("Jusqu’où Stray Dog Media se déplace-t-il?", "How far does Stray Dog Media travel?",
            "Stray Dog Media est basé à Ormstown et couvre le Haut-Saint-Laurent et les régions voisines. Les déplacements plus lointains sont chiffrés à part.",
            "Stray Dog Media is based in Ormstown and covers the Haut-Saint-Laurent and nearby regions. Travel further afield is quoted separately.")
Q_SPONS = ("Nos commanditaires peuvent-ils être mis en valeur?", "Can our sponsors be featured?",
           "Oui. Entrevues de commanditaires, plans de leurs logos et résumés à leur image peuvent faire partie de la couverture.",
           "Yes. Sponsor interviews, logo shots and branded recaps can be built into the coverage.")
Q_ADS = ("Pouvons-nous utiliser le contenu dans nos publicités?", "Can we use the content in our own advertising?",
         "L’utilisation est précisée dans chaque soumission. L’usage en publicité payante se discute et s’entend dès le départ.",
         "Usage is spelled out in each quote. Use in paid advertising is discussed and agreed up front.")
Q_WHEN = ("Quand recevrons-nous le contenu?", "When will we receive the content?",
          "Les dates de livraison sont fixées dans la soumission, selon le projet.",
          "Delivery dates are set in the quote, based on the project.")

# Testimonials: empty on purpose. Add approved quotes only (written permission from the client),
# e.g. dict(quote=("…fr…", "…en…"), name="Name", role=("Rôle, organisation", "Role, organization")).
# The section appears on the homepage and Work page as soon as this list has one entry.
TESTIMONIALS = []

HOME_FAQ = [Q_COST, Q_WEB, Q_FUND, Q_STRAI, Q_LANG]
SERVICES_FAQ = [Q_COST, Q_FUND, Q_TRAVEL, Q_SPONS, Q_ADS, Q_WHEN, Q_LANG]


# ======================================================================
# Shared pieces
# ======================================================================

NAV = [("services", "/services.html", "Services", "Services"),
       ("projets", "/#projets", "Projets", "Case studies"),
       ("work", "/work.html", "Réalisations", "Work"),
       ("about", "/about.html", "Qui est Stray?", "Who is Stray?"),
       ("contact", "/contact.html", "Contact", "Contact")]


def quote_href(page, qtype="", service="", funding=False, sprint=False):
    """Inquiry links: in-page on pages that carry the form, the Contact page elsewhere."""
    if page in ("home", "contact"):
        return "#soumission"
    q = []
    if qtype: q.append(f"type={qtype}")
    if service: q.append(f"service={service}")
    if funding: q.append("funding=1")
    if sprint: q.append("service=sprint")
    return "/contact.html" + ("?" + "&amp;".join(q) if q else "") + "#soumission"


def qattrs(qtype="", service="", funding=False, sprint=False, where="page", track="quote_click"):
    a = f'data-track="{track}" data-track-where="{where}"'
    if qtype: a += f' data-quote-type="{qtype}"'
    if service: a += f' data-service="{service}"'
    if funding: a += ' data-funding="1"'
    if sprint: a += ' data-service="sprint"'
    return a


def stats_section():
    def fmt_fr(n):
        return f"{n:,}".replace(",", "\u202f")
    items = []
    for x in STATS:
        num = f"{x['n']}\u00a0%" if x.get("pct") else fmt_fr(x["n"]) + ("+" if x.get("plus") else "")
        attrs = f'data-count="{x["n"]}"' + (' data-plus="1"' if x.get("plus") else "") + (' data-pct="1"' if x.get("pct") else "")
        items.append(f'<li class="stat"><span class="stat__num" {attrs}>{num}</span>{t(x["fr"], x["en"], "span", "stat__label")}</li>')
    return f'''<section class="stats" id="chiffres" aria-labelledby="stats-title">
  <div class="wrap">
    {t("STRAY DOG MEDIA SUR FACEBOOK EN 2026", "STRAY DOG MEDIA ON FACEBOOK IN 2026", "p", "kicker")}
    <h2 id="stats-title" data-fr="{esc("Plus de 1,15 million de vues, toutes organiques.")}" data-en="{esc("More than 1.15 million views. Every one organic.")}">Plus de 1,15 million de vues, toutes organiques.</h2>
    {t("En 2026, le contenu de Stray Dog Media sur Facebook a généré plus de 1,15 million de vues, toutes organiques, auprès d’un public régional bien établi : environ 25 % de ses abonnés Facebook habitent à Ormstown ou à Huntingdon.",
       "In 2026, Stray Dog Media’s Facebook content generated more than 1.15 million views, all of them organic, with an established regional audience: about one in four of its Facebook followers is based in Ormstown or Huntingdon.", "p", "stats__lead")}
    <ul class="stats__grid">{"".join(items)}</ul>
    {t("Source : Stray Dog Media · Facebook · Meta Business Suite · 2026. Abonnés : aperçu de l’audience Meta au 31 décembre 2026. Résultats de la page de Stray Dog Media, pas de ceux de ses clients.",
       "Source: Stray Dog Media · Facebook · Meta Business Suite · 2026. Followers: Meta audience snapshot as of December 31, 2026. Results for Stray Dog Media’s own Page, not client results.", "p", "stats__source")}
  </div>
</section>'''


def sprint_block(page):
    items = "".join(t(a, b, "li") for a, b in SPRINT["items"])
    return f'''<div class="sprint" id="sprint">
  <div class="sprint__head">
    {t("POUR COMMENCER", "EASY FIRST STEP", "p", "kicker")}
    {t("SPRINT DE CONTENU", "CONTENT SPRINT", "h3", "sprint__title")}
    {t("Des vidéos prêtes à publier, en un seul tournage.", "Ready-to-post videos from a single shoot.", "p", "sprint__tag")}
    <p class="sprint__price"><span data-fr="1 250 $" data-en="$1,250">1 250 $</span> {t("prix de lancement", "pilot price", "span", "sprint__note")}</p>
  </div>
  <ul class="sprint__list">{items}</ul>
  <div class="sprint__cta">
    <a class="btn btn--red btn--lg" href="{quote_href(page, "business", sprint=True)}" {qattrs("business", sprint=True, where="sprint")}>{t("Réserver un sprint", "Book a sprint")}</a>
    {t("Vous publiez sur vos comptes. Versions bilingues, lieux supplémentaires, fichiers bruts et publicité payante en sus. Portée et taxes confirmées dans la soumission écrite.",
       "You post on your own accounts. Bilingual versions, extra locations, raw files and paid ads are extra. Scope and taxes confirmed in the written quote.", "p", "sprint__fine")}
  </div>
</div>'''


def funding_block(page, fund_service="marketing"):
    return f'''<div class="funding" id="financement">
  <div>
    {t("FINANCEMENT", "FUNDING", "p", "kicker")}
    {t("Une aide financière pourrait-elle couvrir une partie de votre projet?", "Could funding help pay for your project?", "h3")}
    {t("Vous préparez un site Web, une campagne ou un événement? Stray Dog Media aide les entreprises et les OBNL à repérer des programmes de financement et à vérifier quelles dépenses pourraient être admissibles.",
       "Planning a website, a campaign or an event? Stray Dog Media helps businesses and non-profits find funding programs and check which project costs may qualify.", "p")}
    {t("Aucun financement n’est garanti : la décision appartient au programme, et c’est votre organisation qui présente la demande.",
       "No funding is guaranteed: the program decides, and your organization submits the application.", "p", "funding__fine")}
  </div>
  <a class="btn btn--red btn--lg" href="{quote_href(page, funding=True)}" data-fund-service="{fund_service}" {qattrs(funding=True, where="funding", track="funding_click")}>{t("Explorer les options de financement", "Explore funding options")}</a>
</div>'''


def strai_band():
    return f'''<aside class="strai-band">
  <div>
    {t("AUTOMATISATION ET IA", "AUTOMATION AND AI", "p", "kicker")}
    {t("Besoin que vos formulaires, vos rapports ou vos suivis se fassent tout seuls?", "Need your forms, reports or follow-ups to run themselves?", "h3")}
    {t("C’est le travail de strAI, l’atelier techno de Jesse Roskies. Stray Dog Media fait le marketing; strAI bâtit les outils derrière.",
       "That’s strAI, Jesse Roskies’s technology studio. Stray Dog Media does the marketing; strAI builds the tools behind it.", "p")}
  </div>
  <a class="btn btn--ghost" href="https://strai.ca" target="_blank" rel="noopener" data-track="strai_click">{t("Visiter strai.ca →", "Visit strai.ca →")}</a>
</aside>'''


def cases_grid():
    out = []
    for c in CASES:
        links = " ".join(f'<a href="{u}" target="_blank" rel="noopener" data-track="case_click">{t(fr + " →", en + " →")}</a>' for u, fr, en in c["links"])
        did = "".join(t(a, b, "li") for a, b in c["did"])
        out.append(f'''<article class="case">
  {t(c["tag"][0], c["tag"][1], "p", "case__tag")}
  {t(c["name"][0], c["name"][1], "h3")}
  {t(c["body"][0], c["body"][1], "p", "case__body")}
  <ul class="case__did">{did}</ul>
  <p class="case__links">{links}</p>
</article>''')
    return f'<div class="cases__grid">{"".join(out)}</div>'


def testimonials_section():
    if not TESTIMONIALS:
        return ""
    items = "".join(f'''<figure class="testi">
  <blockquote>{t("« " + x["quote"][0] + " »", "“" + x["quote"][1] + "”", "p")}</blockquote>
  <figcaption><strong>{esc(x["name"])}</strong> {t(x["role"][0], x["role"][1], "span")}</figcaption>
</figure>''' for x in TESTIMONIALS)
    return f'''<section class="section testimonials" id="temoignages">
  <div class="wrap">
    {t("TÉMOIGNAGES", "TESTIMONIALS", "p", "kicker")}
    {t("CE QU’EN DISENT LES CLIENTS", "WHAT CLIENTS SAY", "h2")}
    <div class="testi__grid">{items}</div>
  </div>
</section>'''


def steps_list():
    return "<ol class=\"steps__list\">" + "".join(
        f'<li class="step"><span class="step__num">{i:02d}</span>{t(a, b, "h3")}{t(c, d, "p")}</li>'
        for i, (a, b, c, d) in enumerate(STEPS, 1)) + "</ol>"


def page_head(kicker, h1, lead, page, cta=True):
    btn = (f'<div class="hero__btns"><a class="btn btn--red btn--lg" href="{quote_href(page)}" {qattrs(where="page-hero")}>{t("Planifier votre projet", "Plan your project")}</a></div>'
           if cta else "")
    return f'''<section class="page-hero">
  <div class="wrap">{t(kicker[0], kicker[1], "p", "kicker")}</div>
  <div class="hero__band page-hero__band"><div class="wrap hero__bandin"><h1 data-fr="{esc(h1[0])}" data-en="{esc(h1[1])}">{h1[0]}</h1></div></div>
  <div class="wrap page-hero__copy">{t(lead[0], lead[1], "p", "hero__sub")}{btn}</div>
</section>'''


def cta_band(page):
    body = t("Un événement à promouvoir, un site à refaire, une campagne à lancer ou une histoire à raconter? Décrivez le projet : Stray Dog Media vous aidera à déterminer ce qu’il faut et combien ça coûte.",
             "An event to promote, a website to rebuild, a campaign to launch or a story to tell? Describe the project and Stray Dog Media will help work out what you need and what it will cost.", "p")
    if page in ("home", "contact"):
        return f'''<section class="cta-band" id="soumission">
  <div class="wrap cta-band__in">{t("LANCEZ VOTRE PROJET", "PUT YOUR PROJECT IN MOTION", "h2")}{body}</div>
  <div class="wrap">{quote_form(page)}</div>
</section>'''
    return f'''<section class="cta-band cta-band--short">
  <div class="wrap cta-band__in">{t("LANCEZ VOTRE PROJET", "PUT YOUR PROJECT IN MOTION", "h2")}{body}
    <a class="btn btn--light btn--lg" href="{quote_href(page)}" {qattrs(where="cta-band")}>{t("Planifier votre projet", "Plan your project")}</a></div>
</section>'''


def quote_form(page):
    def opt(v, fr, en):
        return f'<option value="{v}" data-fr="{esc(fr)}" data-en="{esc(en)}">{fr}</option>'

    def chk(name, v, fr, en):
        return f'<label class="check"><input type="checkbox" name="{name}" value="{v}"> {t(fr, en)}</label>'

    def field(label_fr, label_en, inner, req=False, cls="", fid=None):
        star = ' <span class="req" aria-hidden="true">*</span>' if req else ""
        return f'<div class="field {cls}"><label for="{fid}">{t(label_fr, label_en)}{star}</label>{inner}</div>'

    return f'''<form id="quote-form" class="quote" action="https://formspree.io/f/xqerjgop" method="POST" novalidate>
  <input type="hidden" name="_subject" value="Demande de soumission — straydogmedia.ca">
  <input type="hidden" name="language" value="fr">
  <input type="hidden" name="pathway" value="">
  <input type="hidden" name="source_page" value="{page}">
  <input type="hidden" name="referrer" value="">
  <input type="hidden" name="utm_source" value=""><input type="hidden" name="utm_medium" value=""><input type="hidden" name="utm_campaign" value="">
  <div class="hp" aria-hidden="true"><label>Leave empty <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>

  <div class="quote__grid">
    {field("Nom", "Name", '<input id="q-name" type="text" name="name" autocomplete="name" required>', True, fid="q-name")}
    {field("Courriel", "Email", '<input id="q-email" type="email" name="email" autocomplete="email" required>', True, fid="q-email")}
    {field("Organisation", "Organization", '<input id="q-org" type="text" name="organization" autocomplete="organization">', fid="q-org")}
    {field("Téléphone", "Phone", '<input id="q-phone" type="tel" name="phone" autocomplete="tel">', fid="q-phone")}
    {field("Type de projet", "Project type", f"""<select id="q-type" name="project_type">
      {opt("", "Choisir…", "Choose…")}
      {opt("event", "Événement", "Event")}
      {opt("business", "Entreprise", "Business")}
      {opt("website", "Site Web", "Website")}
      {opt("nonprofit", "OBNL / organisme", "Non-profit / organization")}
      {opt("municipal", "Municipalité", "Municipality")}
      {opt("other", "Autre", "Other")}
      {opt("unsure", "Je ne sais pas encore", "I’m not sure yet")}
    </select>""", fid="q-type")}
    {field("Municipalité ou lieu", "Municipality or location", '<input id="q-loc" type="text" name="location">', fid="q-loc")}
    {field("Date ou échéancier", "Date or timing", '<input id="q-when" type="text" name="timing">', fid="q-when")}
    {field("Budget (facultatif)", "Budget (optional)", f"""<select id="q-budget" name="budget">
      {opt("", "Préfère ne pas dire", "Prefer not to say")}
      {opt("under-1000", "Moins de 1 000 $", "Under $1,000")}
      {opt("1000-2500", "1 000 $ à 2 500 $", "$1,000 to $2,500")}
      {opt("2500-5000", "2 500 $ à 5 000 $", "$2,500 to $5,000")}
      {opt("over-5000", "Plus de 5 000 $", "Over $5,000")}
    </select>""", fid="q-budget")}
  </div>

  <fieldset class="branch" data-branch="event" hidden>
    {t("Votre événement", "Your event", "legend")}
    <div class="radios">
      <label class="check"><input type="radio" name="coverage_length" value="few-hours"> {t("Quelques heures", "A few hours")}</label>
      <label class="check"><input type="radio" name="coverage_length" value="full-day"> {t("Une journée", "A full day")}</label>
      <label class="check"><input type="radio" name="coverage_length" value="multi-day"> {t("Plusieurs jours", "Several days")}</label>
    </div>
  </fieldset>
  <fieldset class="branch" data-branch="business" hidden>
    {t("Votre entreprise", "Your business", "legend")}
    <div class="radios">
      <label class="check"><input type="radio" name="business_scope" value="one-time"> {t("Un projet ponctuel", "A one-time project")}</label>
      <label class="check"><input type="radio" name="business_scope" value="ongoing"> {t("Du soutien régulier", "Ongoing support")}</label>
    </div>
  </fieldset>

  <fieldset class="services-pick">
    {t("Ce qui vous intéresse", "What you’re interested in", "legend")}
    <div class="checks">
      {chk("services", "strategy", "Stratégie marketing", "Marketing strategy")}
      {chk("services", "website", "Site Web", "Website")}
      {chk("services", "campaign", "Campagne / médias sociaux", "Campaign / social media")}
      {chk("services", "photo-video", "Photo / vidéo", "Photo / video")}
      {chk("services", "event", "Événement / webdiffusion", "Event / livestream")}
      {chk("services", "analytics", "Analytique / rapports", "Analytics / reporting")}
      {chk("services", "sprint", "Sprint de contenu", "Content Sprint")}
      {chk("services", "unsure", "Je ne sais pas encore ce qu’il me faut", "I’m not sure what I need yet")}
    </div>
  </fieldset>

  <div class="fund-opt">
    <label class="check check--fund"><input type="checkbox" name="funding_interest" value="yes" id="q-fund"> {t("J’aimerais explorer les options de financement pour ce projet", "I’d like to explore funding options for this project")}</label>
    {t("Stray Dog Media regardera quels programmes pourraient s’appliquer. Aucun financement n’est garanti.",
       "Stray Dog Media will look at which programs could apply. No funding is guaranteed.", "p", "fund-opt__note")}
  </div>

  <div class="quote__grid">
    {field("Décrivez votre projet", "Describe your project", '<textarea id="q-desc" name="message" rows="5"></textarea>', cls="field--wide", fid="q-desc")}
    {field("Langue préférée", "Preferred language", f"""<select id="q-lang" name="preferred_language">
      {opt("fr", "Français", "French")}
      {opt("en", "Anglais", "English")}
    </select>""", fid="q-lang")}
  </div>

  <p class="quote__note">{t("Seuls le nom et le courriel sont obligatoires. Vos renseignements servent seulement à répondre à votre demande.", "Only name and email are required. Your details are used only to reply to your request.")}</p>
  <p class="quote__error" role="alert" hidden></p>
  <button class="btn btn--red btn--lg" type="submit">{t("Envoyer la demande", "Send request")}</button>
</form>
<div id="quote-success" class="quote__success" role="status" hidden tabindex="-1">
  {t("Merci, votre demande est bien reçue.", "Thanks, your request has been received.", "h3")}
  {t("Stray Dog Media vous répondra dans la langue choisie.", "Stray Dog Media will reply in the language you chose.", "p")}
</div>'''


JSONLD = {
    "@context": "https://schema.org", "@type": "LocalBusiness",
    "name": "Stray Dog Media", "url": "https://straydogmedia.ca/",
    "image": "https://straydogmedia.ca/assets/home/og-image.jpg",
    "logo": "https://straydogmedia.ca/assets/home/logo-sdm-2027.png",
    "telephone": "+1-514-618-6185", "email": "jesse@straydogmedia.ca",
    "address": {"@type": "PostalAddress", "addressLocality": "Ormstown", "addressRegion": "QC", "addressCountry": "CA"},
    "areaServed": "Haut-Saint-Laurent, Québec",
    "description": "Bilingual marketing consultancy and creative studio: strategy, websites, campaigns, photography, video, event coverage and reporting.",
    "founder": {"@type": "Person", "name": "Jesse Roskies"}, "knowsLanguage": ["fr", "en"],
    "sameAs": ["https://www.facebook.com/straydogmedia.ca", "https://www.youtube.com/@straydogmedia_ca",
               "https://www.instagram.com/straydogmedia.ca/", "https://strai.ca"],
}


def shell(page, path, title, desc, body, preload=None):
    title_fr, title_en = title
    desc_fr, desc_en = desc
    url = "https://straydogmedia.ca" + path
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == page else ""} data-fr="{esc(fr)}" data-en="{esc(en)}">{fr}</a>'
        for k, h, fr, en in NAV)
    header_cta = quote_href(page)
    jsonld = f'<script type="application/ld+json">{json.dumps(JSONLD, ensure_ascii=False)}</script>' if page == "home" else ""
    pre = f'<link rel="preload" as="image" href="{preload}" type="image/webp">' if preload else ""
    return f'''<!DOCTYPE html>
<html lang="fr" data-lang="fr" data-theme="dark" data-page="{page}"
      data-title-fr="{esc(title_fr)}"
      data-title-en="{esc(title_en)}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_fr}</title>
  <meta name="description" id="meta-desc" data-desc-fr="{esc(desc_fr)}" data-desc-en="{esc(desc_en)}" content="{esc(desc_fr)}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Stray Dog Media">
  <meta property="og:title" content="{esc(title_en)}">
  <meta property="og:description" content="{esc(desc_en)}">
  <meta property="og:image" content="https://straydogmedia.ca/assets/home/og-image.jpg">
  <meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
  <meta property="og:locale" content="fr_CA"><meta property="og:locale:alternate" content="en_CA">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#191919">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/brand/icon-camera-32.png">
  <link rel="icon" type="image/png" sizes="192x192" href="/assets/brand/icon-camera-192.png">
  <link rel="apple-touch-icon" href="/assets/brand/icon-camera-touch-180.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">
  {pre}
  <link rel="stylesheet" href="/assets/css/tokens.css">
  <link rel="stylesheet" href="/assets/css/base.css">
  <link rel="stylesheet" href="/assets/css/components.css?v=player2">
  <link rel="stylesheet" href="/assets/css/home-2027.css?v=2">
  {jsonld}
  <script src="/assets/js/site-config.js?v=3"></script>
</head>
<body class="home-2027 page-{page}">
<a class="skip" href="#main" data-fr="Aller au contenu" data-en="Skip to content">Aller au contenu</a>

<header class="top" id="nav">
  <div class="wrap top__in">
    <a class="top__logo" href="/" aria-label="Stray Dog Media"><img src="/assets/home/logo-sdm-2027.png" alt="Stray Dog Media" width="190" height="45"></a>
    <nav class="top__links" aria-label="Principal">{nav}</nav>
    <button class="top__lang" id="lang-btn" type="button" aria-label="Changer de langue / Switch language">EN</button>
    <a class="btn btn--red top__cta" href="{header_cta}" {qattrs(where="header")}>{t("Soumission", "Get a quote")}</a>
    <button class="top__menu" id="mobile-toggle" type="button" aria-controls="mobile-menu" aria-expanded="false">{t("MENU", "MENU")}</button>
  </div>
  <nav class="mobile-menu" id="mobile-menu" aria-label="Menu mobile">{nav}</nav>
</header>

<main id="main">
{body}
</main>

<footer class="foot">
  <div class="wrap foot__in">
    <div>
      <img src="/assets/home/logo-sdm-2027.png" alt="Stray Dog Media" width="170" height="40" loading="lazy">
      {t("Marketing, sites Web, photo et vidéo. Studio bilingue à Ormstown, Haut-Saint-Laurent.", "Marketing, websites, photography and video. A bilingual studio in Ormstown, Haut-Saint-Laurent.", "p")}
    </div>
    <div class="foot__contact">
      <a href="mailto:jesse@straydogmedia.ca">jesse@straydogmedia.ca</a>
      <a href="tel:+15146186185">514-618-6185</a>
      <p class="foot__social"><a href="https://www.facebook.com/straydogmedia.ca" target="_blank" rel="noopener">Facebook</a> · <a href="https://www.youtube.com/@straydogmedia_ca" target="_blank" rel="noopener">YouTube</a> · <a href="https://www.instagram.com/straydogmedia.ca/" target="_blank" rel="noopener">Instagram</a></p>
    </div>
    <nav class="foot__nav" aria-label="Pied de page">
      <a href="/services.html" data-fr="Services" data-en="Services">Services</a>
      <a href="/work.html" data-fr="Réalisations" data-en="Work">Réalisations</a>
      <a href="/about.html" data-fr="Qui est Stray?" data-en="Who is Stray?">Qui est Stray?</a>
      <a href="/contact.html" data-fr="Contact" data-en="Contact">Contact</a>
    </nav>
  </div>
  <div class="wrap foot__strai">
    {t("Aussi de Jesse Roskies : <a href=\"https://strai.ca\" target=\"_blank\" rel=\"noopener\">Studio strAI</a>, l’IA et l’automatisation pratiques pour les organisations du Québec.",
       "Also from Jesse Roskies: <a href=\"https://strai.ca\" target=\"_blank\" rel=\"noopener\">Studio strAI</a>, practical AI and automation for Québec organizations.", "p")}
    <p>&copy; 2027 Stray Dog Media</p>
  </div>
</footer>

<div class="consent" id="consent" hidden>
  {t("Ce site peut mesurer sa fréquentation avec Google Analytics, seulement si vous l’acceptez. Aucune donnée de formulaire n’est transmise.",
     "This site can measure visits with Google Analytics, only if you agree. No form data is ever sent.", "p")}
  <div class="consent__btns">
    <button type="button" class="btn btn--red" data-consent="granted">{t("Accepter", "Accept")}</button>
    <button type="button" class="btn btn--ghost" data-consent="denied">{t("Refuser", "Decline")}</button>
  </div>
</div>

<script src="/assets/js/main.js?v=player2"></script>
<script src="/assets/js/home-2027.js?v=3"></script>
</body>
</html>
'''


# ======================================================================
# Pages
# ======================================================================

def home():
    page = "home"
    paths = "".join(f'''<article class="path" id="{p["id"]}">
  {t(p["title"][0], p["title"][1], "h3")}
  {t(p["body"][0], p["body"][1], "p")}
  <a class="path__cta" href="#soumission" {qattrs(p["type"], p["service"], track="pathway_click")}>{t(p["cta"][0] + " →", p["cta"][1] + " →")}</a>
</article>''' for p in PATHS)
    svcs = "".join(f'''<a class="svc" href="/services.html#{s["key"]}">
  <span class="svc__num">{i:02d}</span>
  {t(s["name"][0], s["name"][1], "h3")}
  {t(s["line"][0], s["line"][1], "p")}
</a>''' for i, s in enumerate(SERVICES, 1))
    work = "".join(reel(PORTFOLIO[i]) for i in HOME_WORK)
    body = f'''
<section class="hero" id="hero">
  <div class="wrap">{t(HERO["kicker"][0], HERO["kicker"][1], "p", "kicker")}</div>
  <div class="hero__band"><div class="wrap hero__bandin"><h1 data-fr="{esc(HERO["h1"][0])}" data-en="{esc(HERO["h1"][1])}">{HERO["h1"][0]}</h1></div></div>
  <div class="wrap hero__copy">
    {t(HERO["sub"][0], HERO["sub"][1], "p", "hero__sub")}
    {t(HERO["body"][0], HERO["body"][1], "p", "hero__body")}
    <div class="hero__btns">
      <a class="btn btn--red btn--lg" href="#soumission" {qattrs(where="hero")}>{t("Planifier votre projet", "Plan your project")}</a>
      <a class="btn btn--ghost btn--lg" href="#projets">{t("Voir les projets", "See the case studies")}</a>
    </div>
    {t(HERO["place"][0], HERO["place"][1], "p", "hero__place")}
  </div>
  <img class="hero__stray" src="/assets/home/stray-bw.webp" width="900" height="1440"
       alt="Stray, la mascotte de Stray Dog Media, un Staffy avec une caméra au cou"
       data-alt-fr="Stray, la mascotte de Stray Dog Media, un Staffy avec une caméra au cou"
       data-alt-en="Stray, the Stray Dog Media mascot, a Staffy with a film camera around his neck">
</section>

{stats_section()}

<section class="section paths" id="votre-projet">
  <div class="wrap">
    {t("VOTRE PROJET", "YOUR PROJECT", "p", "kicker")}
    {t("SUR QUOI TRAVAILLEZ-VOUS?", "WHAT ARE YOU WORKING ON?", "h2")}
    <div class="paths__grid">{paths}</div>
  </div>
</section>

<section class="section cases" id="projets">
  <div class="wrap">
    {t("PROJETS", "CASE STUDIES", "p", "kicker")}
    {t("LE MARKETING, LA CRÉATION ET LA TECHNO, ENSEMBLE", "MARKETING, CREATIVE AND TECHNOLOGY, TOGETHER", "h2")}
    {t("La vidéo, le contenu et les outils de strAI, au service d’un même objectif.", "Video, content and strAI’s tools, working toward one goal.", "p", "lead")}
    {cases_grid()}
  </div>
</section>

<section class="section services" id="services">
  <div class="wrap">
    {t("SERVICES", "SERVICES", "p", "kicker")}
    {t("TOUT CE QU’IL FAUT POUR ÊTRE VU", "EVERYTHING IT TAKES TO BE SEEN", "h2")}
    {t("Un seul partenaire, du plan jusqu’au contenu, en français et en anglais. La photo et la vidéo restent au cœur de tout.",
       "One partner from the plan to the content, in French and English. Photography and video stay at the heart of it.", "p", "lead")}
    <div class="svc__grid">{svcs}</div>
    {sprint_block(page)}
    {funding_block(page)}
    {strai_band()}
  </div>
</section>

<section class="section work" id="realisations">
  <div class="wrap">
    {t("RÉALISATIONS", "WORK", "p", "kicker")}
    {t("AU PLUS PRÈS DE L’ACTION", "RIGHT UP CLOSE", "h2")}
    {t("Ce qui distingue le travail de Stray Dog Media, c’est la proximité : dans l’arène, contre le mur du derby, au milieu du défilé.",
       "What sets Stray Dog Media’s work apart is how close it gets: inside the arena, at the derby pit wall, in the middle of the parade.", "p", "lead")}
    <div class="work__feature">{reel(SHOWREEL, "reel--featured")}</div>
    <div class="work__grid">{work}</div>
    <p class="work__more"><a href="/work.html">{t("Tout le portfolio →", "Full portfolio →")}</a></p>
  </div>
</section>

{testimonials_section()}

<section class="section about" id="a-propos">
  <div class="wrap about__in">
    <figure class="about__photo">
      <img src="/assets/home/jesse-roskies-parade.webp" width="760" height="1111" loading="lazy"
           alt="Jesse Roskies filme un défilé de Noël en longboard, stabilisateur en main"
           data-alt-fr="Jesse Roskies filme un défilé de Noël en longboard, stabilisateur en main"
           data-alt-en="Jesse Roskies filming a Christmas parade from a longboard, gimbal in hand">
      {t("En longboard, au milieu du défilé.", "On a longboard, in the middle of the parade.", "figcaption")}
    </figure>
    <div class="about__text">
      {t("L’HOMME DERRIÈRE LA CAMÉRA", "THE PERSON BEHIND THE CAMERA", "p", "kicker")}
      {t("QUI EST STRAY?", "WHO IS STRAY?", "h2")}
      {t("Stray Dog Media, c’est Jesse Roskies. Il vit et travaille à Ormstown, et ses endroits préférés sont les coulisses des événements qui rassemblent la région.",
         "Stray Dog Media is Jesse Roskies. He lives and works in Ormstown, and some of his favourite places are behind the scenes at the events that bring the region together.", "p")}
      {t("Formé en marketing, il planifie les campagnes, bâtit les sites et tient la caméra. Du premier appel au rapport final, c’est avec lui que vous travaillez. Pas d’agence entre les deux.",
         "With a background in marketing, he plans the campaigns, builds the websites and holds the camera. From the first call to the final report, he’s the one you work with. No agency in between.", "p")}
      <p><a class="more-link" href="/about.html">{t("En savoir plus →", "More about Stray →")}</a></p>
    </div>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap">
    {t("FAQ", "FAQ", "p", "kicker")}
    {t("QUESTIONS FRÉQUENTES", "COMMON QUESTIONS", "h2")}
    <div class="faq__list">{faq_list(HOME_FAQ)}</div>
  </div>
</section>

{cta_band(page)}
'''
    return shell(page, "/",
                 ("Stray Dog Media — Marketing, sites Web, photo et vidéo | Haut-Saint-Laurent",
                  "Stray Dog Media — Marketing, websites, photo and video | Haut-Saint-Laurent"),
                 ("Marketing, sites Web, photo et vidéo pour les entreprises, les événements et les OBNL du Haut-Saint-Laurent. Stray Dog Media, studio bilingue basé à Ormstown.",
                  "Marketing, websites, photography and video for businesses, events and non-profits in the Haut-Saint-Laurent. Stray Dog Media, a bilingual studio based in Ormstown."),
                 body, preload="/assets/home/stray-bw.webp")


def services():
    page = "services"
    blocks = []
    for i, s in enumerate(SERVICES, 1):
        deliv = "".join(t(a, b, "li") for a, b in s["deliv"])
        blocks.append(f'''<article class="svc-detail" id="{s["key"]}">
  <div class="svc-detail__head">
    <span class="svc__num">{i:02d}</span>
    {t(s["name"][0], s["name"][1], "h2", "svc-detail__title")}
    {t(s["line"][0], s["line"][1], "p", "svc-detail__line")}
  </div>
  <div class="svc-detail__col">
    {t("LE BESOIN", "THE NEED", "p", "kicker")}
    {t(s["need"][0], s["need"][1], "p")}
  </div>
  <div class="svc-detail__col">
    {t("CE QUE VOUS RECEVEZ", "WHAT YOU GET", "p", "kicker")}
    <ul class="svc-detail__list">{deliv}</ul>
  </div>
  <div class="svc-detail__col">
    {t("PROCHAINE ÉTAPE", "NEXT STEP", "p", "kicker")}
    {t(s["next"][0], s["next"][1], "p")}
    <a class="btn btn--ghost" href="{quote_href(page, service=s["key"])}" {qattrs(service=s["key"], where="services-page")}>{t("Demander une soumission", "Request a quote")}</a>
  </div>
</article>''')
    body = f'''
{page_head(("SERVICES", "SERVICES"), ("TOUT CE QU’IL FAUT<br>POUR ÊTRE VU", "EVERYTHING IT TAKES<br>TO BE SEEN"),
           ("Stratégie, sites Web, campagnes, photo, vidéo, événements et rapports : un seul partenaire bilingue, du plan jusqu’aux résultats.",
            "Strategy, websites, campaigns, photo, video, events and reporting: one bilingual partner from the plan to the results."), page)}

<nav class="section svc-jump" aria-label="Services">
  <div class="wrap svc-jump__in">{"".join(f'<a href="#{s["key"]}">{t(s["name"][0], s["name"][1])}</a>' for s in SERVICES)}</div>
</nav>

<section class="section svc-details">
  <div class="wrap">{"".join(blocks)}</div>
</section>

<section class="section">
  <div class="wrap">
    {sprint_block(page)}
    {funding_block(page)}
    {strai_band()}
  </div>
</section>

<section class="section steps" id="comment">
  <div class="wrap">
    {t("COMMENT ÇA FONCTIONNE", "HOW IT WORKS", "p", "kicker")}
    {t("DU PREMIER APPEL AU RAPPORT FINAL", "FROM FIRST CALL TO FINAL REPORT", "h2")}
    {steps_list()}
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap">
    {t("FAQ", "FAQ", "p", "kicker")}
    {t("QUESTIONS FRÉQUENTES", "COMMON QUESTIONS", "h2")}
    <div class="faq__list">{faq_list(SERVICES_FAQ)}</div>
  </div>
</section>

{cta_band(page)}
'''
    return shell(page, "/services.html",
                 ("Services — Stray Dog Media | Marketing, Web, photo, vidéo, événements", "Services — Stray Dog Media | Marketing, web, photo, video, events"),
                 ("Stratégie marketing, sites Web bilingues, campagnes, photo et vidéo, couverture d’événements, webdiffusion et rapports, dans le Haut-Saint-Laurent. Sprint de contenu et aide pour repérer du financement.",
                  "Marketing strategy, bilingual websites, campaigns, photo and video, event coverage, livestreaming and reporting in the Haut-Saint-Laurent. Content Sprint and help finding funding."),
                 body)


def work():
    page = "work"
    grid = "".join(reel(w) for w in PORTFOLIO)
    covered = "".join(t(fr, en, "li") for fr, en in COVERED)
    body = f'''
{page_head(("RÉALISATIONS", "WORK"), ("AU PLUS PRÈS<br>DE L’ACTION", "RIGHT UP<br>CLOSE"),
           ("Événements, entreprises, OBNL et sport : le travail photo et vidéo de Stray Dog Media, tourné dans l’arène, contre le mur du derby et au milieu du défilé.",
            "Events, businesses, non-profits and sport: Stray Dog Media’s photo and video work, shot inside the arena, at the derby pit wall and in the middle of the parade."), page)}

<section class="section work" id="work">
  <div class="wrap">
    <div class="work__feature">{reel(SHOWREEL, "reel--featured")}</div>
    <div class="work__grid">{grid}</div>
    {t("ÉVÉNEMENTS COUVERTS PAR STRAY DOG MEDIA", "EVENTS STRAY DOG MEDIA HAS COVERED", "p", "kicker work__covered-k")}
    <ul class="work__covered">{covered}</ul>
  </div>
</section>

{testimonials_section()}

<section class="section latest" id="latest">
  <div class="wrap">
    {t("DERNIÈRES PUBLICATIONS", "LATEST UPLOADS", "p", "kicker")}
    {t("TOUT DROIT DE LA CHAÎNE", "FRESH OFF THE CHANNEL", "h2")}
    {t("Mis à jour automatiquement à partir de la chaîne YouTube de Stray Dog Media.", "Updated automatically from Stray Dog Media’s YouTube channel.", "p", "lead")}
    <div class="yt-grid" id="yt-grid" data-loading data-label-watch-fr="Regarder" data-label-watch-en="Watch"></div>
    <p class="work__more"><a href="https://www.youtube.com/@straydogmedia_ca?sub_confirmation=1" target="_blank" rel="noopener">{t("S’abonner sur YouTube →", "Subscribe on YouTube →")}</a></p>
  </div>
</section>

{stats_section()}

{cta_band(page)}
'''
    return shell(page, "/work.html",
                 ("Réalisations — Stray Dog Media | Photo et vidéo dans le Haut-Saint-Laurent", "Work — Stray Dog Media | Photo and video in the Haut-Saint-Laurent"),
                 ("Rodéos, derbys, défilés, entreprises et OBNL : le portfolio photo et vidéo de Stray Dog Media, à Ormstown et dans le Haut-Saint-Laurent.",
                  "Rodeos, derbies, parades, businesses and non-profits: Stray Dog Media’s photo and video portfolio, from Ormstown and the Haut-Saint-Laurent."),
                 body)


def about():
    page = "about"
    values = [
        ("Direct", "Direct", "Un seul interlocuteur, du premier appel au rapport final. Celui qui répond à votre demande est celui qui tient la caméra.",
         "One contact from the first call to the final report. The person who answers your request is the one holding the camera."),
        ("Bilingue", "Bilingual", "Français et anglais, dans les échanges, les textes et les sous-titres.",
         "French and English, in conversation, copy and captions."),
        ("Local", "Local", "Basé à Ormstown, présent aux événements du Haut-Saint-Laurent, avec un public régional bien établi.",
         "Based in Ormstown, at the Haut-Saint-Laurent’s events, with an established regional audience."),
        ("Franc", "Straightforward", "Des soumissions écrites, des rapports clairs et aucune promesse de résultats qu’on ne peut pas tenir.",
         "Written quotes, clear reports and no promises of results that can’t be kept."),
    ]
    vals = "".join(f'<li class="value">{t(a, b, "h3")}{t(c, d, "p")}</li>' for a, b, c, d in values)
    body = f'''
{page_head(("QUI EST STRAY?", "WHO IS STRAY?"), ("L’HOMME DERRIÈRE<br>LA CAMÉRA", "THE PERSON BEHIND<br>THE CAMERA"),
           ("Stray Dog Media, c’est Jesse Roskies : marketing, sites Web, photo et vidéo, à partir d’Ormstown.",
            "Stray Dog Media is Jesse Roskies: marketing, websites, photography and video, from Ormstown."), page, cta=False)}

<section class="section about">
  <div class="wrap about__in">
    <figure class="about__photo">
      <img src="/assets/home/jesse-roskies-parade.webp" width="760" height="1111"
           alt="Jesse Roskies filme un défilé de Noël en longboard, stabilisateur en main"
           data-alt-fr="Jesse Roskies filme un défilé de Noël en longboard, stabilisateur en main"
           data-alt-en="Jesse Roskies filming a Christmas parade from a longboard, gimbal in hand">
      {t("En longboard, au milieu du défilé.", "On a longboard, in the middle of the parade.", "figcaption")}
    </figure>
    <div class="about__text">
      {t("Jesse Roskies vit et travaille à Ormstown. Ses endroits préférés sont les coulisses des événements qui rassemblent la région : rodéos, foires, défilés et derbys.",
         "Jesse Roskies lives and works in Ormstown. His favourite places are behind the scenes at the events that bring the region together: rodeos, fairs, parades and derbies.", "p")}
      {t("Formé en marketing, il a fondé Stray Dog Media pour offrir aux entreprises, aux événements et aux OBNL d’ici ce que les grandes agences offrent ailleurs : un plan, un site qui fonctionne, et des photos et des vidéos qui montrent ce qui les rend uniques.",
         "With a background in marketing, he founded Stray Dog Media to give local businesses, events and non-profits what big agencies offer elsewhere: a plan, a website that works, and photos and video that show what makes them special.", "p")}
      {t("Sa marque de commerce, c’est la proximité. Il filme au plus près de l’action, en longboard au milieu d’un défilé s’il le faut, et ça se voit dans les images.",
         "His trademark is getting close. He films right up against the action, on a longboard in the middle of a parade if that’s what it takes, and it shows in the footage.", "p")}
      {t("Pour l’automatisation et l’IA, il a aussi fondé strAI, un atelier techno qui bâtit les outils derrière le marketing : formulaires, rapports et suivis.",
         "For automation and AI, he also founded strAI, a technology studio that builds the tools behind the marketing: forms, reports and follow-ups.", "p")}
    </div>
  </div>
</section>

<section class="section values">
  <div class="wrap">
    {t("COMMENT IL TRAVAILLE", "HOW HE WORKS", "p", "kicker")}
    {t("CE QUE VOUS POUVEZ ATTENDRE", "WHAT YOU CAN EXPECT", "h2")}
    <ul class="values__list">{vals}</ul>
  </div>
</section>

{stats_section()}

<section class="section">
  <div class="wrap">{strai_band()}</div>
</section>

{cta_band(page)}
'''
    return shell(page, "/about.html",
                 ("Qui est Stray? — Jesse Roskies, Stray Dog Media", "Who is Stray? — Jesse Roskies, Stray Dog Media"),
                 ("Stray Dog Media, c’est Jesse Roskies : marketing, sites Web, photo et vidéo à Ormstown et dans le Haut-Saint-Laurent. Direct, bilingue et au plus près de l’action.",
                  "Stray Dog Media is Jesse Roskies: marketing, websites, photography and video in Ormstown and the Haut-Saint-Laurent. Direct, bilingual and right up close to the action."),
                 body)


def contact():
    page = "contact"
    body = f'''
{page_head(("CONTACT", "CONTACT"), ("LANCEZ<br>VOTRE PROJET", "PUT YOUR PROJECT<br>IN MOTION"),
           ("Décrivez ce sur quoi vous travaillez. Une soumission écrite suit, avant toute réservation.",
            "Describe what you’re working on. A written quote follows, before anything is booked."), page, cta=False)}

<section class="section contact" id="soumission">
  <div class="wrap contact__in">
    <div class="contact__form">{quote_form(page)}</div>
    <aside class="contact__side">
      {t("DIRECTEMENT", "DIRECTLY", "p", "kicker")}
      <p class="contact__line"><a href="mailto:jesse@straydogmedia.ca">jesse@straydogmedia.ca</a></p>
      <p class="contact__line"><a href="tel:+15146186185">514-618-6185</a></p>
      {t("Basé à Ormstown. Au service du Haut-Saint-Laurent et des environs, en français et en anglais.",
         "Based in Ormstown. Serving the Haut-Saint-Laurent and beyond, in French and English.", "p")}
      <p class="foot__social"><a href="https://www.facebook.com/straydogmedia.ca" target="_blank" rel="noopener">Facebook</a> · <a href="https://www.youtube.com/@straydogmedia_ca" target="_blank" rel="noopener">YouTube</a> · <a href="https://www.instagram.com/straydogmedia.ca/" target="_blank" rel="noopener">Instagram</a></p>
      <div class="contact__fund">
        {t("Financement", "Funding", "h3")}
        {t("Cochez « explorer les options de financement » dans le formulaire : Stray Dog Media regardera quels programmes pourraient s’appliquer.",
           "Tick “explore funding options” in the form and Stray Dog Media will look at which programs could apply.", "p")}
      </div>
    </aside>
  </div>
</section>
'''
    return shell(page, "/contact.html",
                 ("Contact — Stray Dog Media | Soumission et financement", "Contact — Stray Dog Media | Quotes and funding"),
                 ("Demandez une soumission à Stray Dog Media : marketing, site Web, photo, vidéo ou événement. Vous pouvez aussi demander de l’aide pour repérer du financement.",
                  "Request a quote from Stray Dog Media: marketing, website, photo, video or an event. You can also ask for help finding funding."),
                 body)


if __name__ == "__main__":
    for name, fn in [("index.html", home), ("services.html", services), ("work.html", work), ("about.html", about), ("contact.html", contact)]:
        with open(os.path.join(ROOT, name), "w") as f:
            f.write(fn())
        print("wrote", name)
