#!/usr/bin/env python3
"""Builds index.html for the 2027 sales homepage.

Every visible string is written once in French and once in English; the page
ships French by default (the site's existing rule) with data-fr / data-en pairs
that assets/js/main.js swaps. Voice: Stray Dog Media in the third person,
never "we", "our", "us" or "I".
"""
import html, json, sys

OUT = sys.argv[1]

def esc(s):
    return html.escape(s, quote=True)

def t(fr, en, tag="span", cls=None, attrs=""):
    """A bilingual element. fr/en may contain simple inline HTML."""
    c = f' class="{cls}"' if cls else ""
    a = f" {attrs}" if attrs else ""
    return f'<{tag}{c}{a} data-fr="{esc(fr)}" data-en="{esc(en)}">{fr}</{tag}>'

PLAY = '<div class="reel__play"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></div>'

def reel(href, img, alt, cat, title, preview=None, extra_cls="", external=True):
    prev = f' data-preview="{preview}"' if preview else ""
    tgt = ' target="_blank" rel="noopener"' if external and href.startswith("http") else ""
    vid = (f'<video class="reel__vid" muted loop playsinline preload="none" poster="{img}"></video>'
           if preview else "")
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

def li(fr, en):
    return t(fr, en, "li")

# ---------------------------------------------------------------- content
# Positioning (Jan 1, 2027): bilingual marketing consultancy and creative
# studio for small businesses, events, non-profits and community groups.
# Photo and video stay at the heart of it; strAI is the sister technology
# and automation studio. Public claims: verified or approved only (see the
# Notion implementation brief).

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
    dict(n=1151079, plus=False, fr="vues organiques du contenu", en="organic content views"),
    dict(n=284724, plus=False, fr="personnes ayant vu le contenu", en="viewers"),
    dict(n=4800, plus=True, fr="heures de visionnement", en="hours watched"),
    dict(n=13882, plus=False, fr="interactions avec le contenu", en="content interactions"),
    dict(n=100, plus=False, pct=True, fr="de vues organiques", en="organic views"),
]

PATHS = [
    dict(id="organisateurs", type="event",
         title=("Vous organisez un événement", "You run an event"),
         body=("Promotion avant, couverture pendant, contenu pour vos commanditaires après. Webdiffusion en option.",
               "Promotion before, coverage during, content for your sponsors after. Livestreaming optional."),
         cta=("Planifier votre événement", "Plan your event")),
    dict(id="entreprises", type="business",
         title=("Vous avez une entreprise", "You run a business"),
         body=("Un plan clair, un site qui convertit et du contenu qui garde votre entreprise visible toute l’année.",
               "A clear plan, a website that converts and content that keeps your business visible all year."),
         cta=("Planifier votre marketing", "Plan your marketing")),
    dict(id="obnl", type="nonprofit",
         title=("Vous représentez un OBNL", "You represent a non-profit"),
         body=("Des récits, des vidéos et un site qui montrent à vos donateurs et partenaires ce que leur appui rend possible.",
               "Stories, video and a website that show donors and partners what their support makes possible."),
         cta=("Raconter votre histoire", "Tell your story")),
]

CASES = [
    dict(tag=("Exposition agricole · promotion et inscriptions", "Agricultural fair · promotion and registration"),
         name="Exposition de Havelock / Havelock Fair",
         body=("Stray Dog Media a filmé les moments forts de l’édition 2025. strAI a ensuite relié les inscriptions en ligne de la foire "
               "aux feuilles de jugement et aux chèques de prix, pour 27 classes et 659 sections.",
               "Stray Dog Media filmed the fair’s 2025 highlights. strAI then connected its online registration to judging sheets "
               "and prize cheques across 27 classes and 659 sections."),
         did=[("Film de faits saillants", "Highlights film"), ("Inscriptions en ligne reliées au jugement", "Online registration linked to judging"), ("Chèques de prix", "Prize cheques")],
         links=[("https://havelockfair.ca/#film", "Voir le film", "Watch the film"),
                ("https://strai.ca/examples/havelock-fair/", "Voir le processus sur strai.ca", "See the workflow on strai.ca")]),
    dict(tag=("Producteur agricole · campagne et rapports", "Farm producer · campaign and reporting"),
         name="Le Boisé St-Jean-Baptiste",
         body=("Stray Dog Media a créé des reels de Noël et des modèles Canva réutilisables. Avec strAI, les ventes et l’activité en ligne "
               "sont réunies dans un rapport bilingue privé que la propriétaire consulte sur son téléphone.",
               "Stray Dog Media created Christmas reels and reusable Canva templates. With strAI, sales and online activity now come "
               "together in one private bilingual report the owner checks on her phone."),
         did=[("Reels saisonniers", "Seasonal reels"), ("Modèles Canva", "Canva templates"), ("Rapport bilingue privé", "Private bilingual report")],
         links=[("https://strai.ca/examples/le-boise/", "Lire l’histoire sur strai.ca", "Read the story on strai.ca")]),
]

SERVICES = [
    ("Stratégie et consultation marketing", "Marketing strategy and consultation",
     "Qui rejoindre, avec quel message, sur quels canaux, et dans quel ordre. Un plan que vous pouvez suivre.",
     "Who to reach, with what message, on which channels and in what order. A plan you can actually follow."),
    ("Conception et développement Web", "Website design and development",
     "Des sites bilingues, rapides et faits pour transformer les visiteurs en demandes.",
     "Bilingual, fast websites built to turn visitors into inquiries."),
    ("Campagnes et médias sociaux", "Campaigns and social media",
     "Campagnes saisonnières, lancements et calendriers de contenu, avec les modèles pour publier vous-même.",
     "Seasonal campaigns, launches and content calendars, with templates so you can post yourself."),
    ("Photo et vidéo", "Photography and video",
     "Vidéos promotionnelles, reels, portraits et photos de produits, tournés au plus près de l’action.",
     "Promo videos, reels, portraits and product photos, shot right up close to the action."),
    ("Couverture d’événements et webdiffusion", "Event coverage and livestreaming",
     "Films de faits saillants, photos, contenu pour commanditaires et diffusion en direct sur YouTube et Facebook.",
     "Highlight films, photos, sponsor content and live broadcasts to YouTube and Facebook."),
    ("Analytique et rapports", "Analytics and performance reporting",
     "Des rapports simples qui montrent ce qui fonctionne, pour décider de la suite.",
     "Simple reports that show what’s working, so you can decide what comes next."),
]

SPRINT = dict(
    price_fr="1 250 $", price_en="$1,250",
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

WORK = [
    dict(href="/work.html", img="/assets/portfolio/huntingdon-demo-2026.jpg", preview="/assets/portfolio/huntingdon-demo-2026.mp4",
         alt="A red car in the demolition derby, Huntingdon Fair 2026",
         cat=("Événement", "Event"), title=("Derby de démolition · Foire de Huntingdon 2026", "Demolition Derby · Huntingdon Fair 2026")),
    dict(href="https://youtu.be/_kdeRIanadk", img="/assets/portfolio/rodeo-finals-2025.jpg", preview="/assets/portfolio/rodeo-finals-2025.mp4",
         alt="Cowboys lined up on horseback at the Rodeo Finals",
         cat=("Événement", "Event"), title=("Finales du rodéo 2025 · jour 3", "Rodeo Finals 2025 · Day 3")),
    dict(href="https://youtu.be/CBQfJ8iGS5c", img="/assets/portfolio/ormstown-fair-parade-2025.jpg", preview="/assets/portfolio/ormstown-fair-parade-2025.mp4",
         alt="Ormstown Fair Parade 2025",
         cat=("Communauté", "Community"), title=("Défilé de la Foire d’Ormstown 2025", "Ormstown Fair Parade 2025")),
    dict(href="https://youtu.be/YZW0EBVIqaA", img="https://i.ytimg.com/vi/YZW0EBVIqaA/hq720.jpg", preview=None,
         alt="Shack Story opening in Ormstown",
         cat=("Entreprise", "Business"), title=("Ouverture de Shack Story · Ormstown", "Shack Story opening · Ormstown")),
    dict(href="https://youtu.be/Azl3G25xECk", img="/assets/portfolio/la-grande-marche-2025.jpg", preview="/assets/portfolio/la-grande-marche-2025.mp4",
         alt="La Grande Marche in Ormstown",
         cat=("Communauté", "Community"), title=("La Grande Marche · Ormstown", "La Grande Marche · Ormstown")),
    dict(href="/work.html", img="/assets/portfolio/community-garden.jpg", preview="/assets/portfolio/community-garden.mp4",
         alt="Community garden",
         cat=("OBNL", "Non-profit"), title=("Jardin communautaire", "Community Garden")),
]

COVERED = [
    ("Foire de Huntingdon", "Huntingdon Fair"),
    ("Rodéo Pro d’Ormstown", "Ormstown Pro Rodeo"),
    ("Défilé de la Foire d’Ormstown", "Ormstown Fair Parade"),
    ("Défilé du père Noël de Howick", "Howick Santa Claus Parade"),
    ("Jour du Souvenir à Ormstown", "Ormstown Remembrance Day"),
    ("La Grande Marche", "La Grande Marche"),
    ("Course Rudolph", "Rudolph Run"),
]

FAQ = [
    ("Combien ça coûte?", "How much does it cost?",
     "Chaque projet est chiffré selon sa portée. Le Sprint de contenu a un prix fixe de lancement; pour le reste, décrivez votre projet et le prix vous revient par écrit avant toute réservation.",
     "Each project is priced on its scope. The Content Sprint has a fixed pilot price; for everything else, describe the project and the price comes back in writing before anything is booked."),
    ("Stray Dog Media fait-il des sites Web?", "Does Stray Dog Media build websites?",
     "Oui. De la page d’atterrissage au site bilingue complet, relié à vos formulaires de demande et à vos rapports.",
     "Yes. From a single landing page to a full bilingual site, connected to your inquiry forms and reporting."),
    ("Quelle est la différence avec strAI?", "What’s the difference with strAI?",
     "Stray Dog Media s’occupe du marketing, des sites Web, de la photo et de la vidéo. strAI, l’atelier techno de Jesse Roskies, s’occupe de l’automatisation et de l’IA. Les deux peuvent travailler ensemble sur un même projet.",
     "Stray Dog Media handles marketing, websites, photography and video. strAI, Jesse Roskies’s technology studio, handles automation and AI. The two can work together on the same project."),
    ("Jusqu’où Stray Dog Media se déplace-t-il?", "How far does Stray Dog Media travel?",
     "Stray Dog Media est basé à Ormstown et couvre le Haut-Saint-Laurent et les régions voisines. Les déplacements plus lointains sont chiffrés à part.",
     "Stray Dog Media is based in Ormstown and covers the Haut-Saint-Laurent and nearby regions. Travel further afield is quoted separately."),
    ("Le service est-il offert en français et en anglais?", "Is the service available in French and English?",
     "Oui. Les échanges se font en français ou en anglais. Sous-titres et textes dans l’une ou l’autre langue; des versions bilingues peuvent être ajoutées à la soumission.",
     "Yes. Communication happens in French or English. Captions and copy in either language; bilingual versions can be added to a quote."),
    ("Nos commanditaires peuvent-ils être mis en valeur?", "Can our sponsors be featured?",
     "Oui. Entrevues de commanditaires, plans de leurs logos et résumés à leur image peuvent faire partie de la couverture.",
     "Yes. Sponsor interviews, logo shots and branded recaps can be built into the coverage."),
    ("Pouvons-nous utiliser le contenu dans nos publicités?", "Can we use the content in our own advertising?",
     "L’utilisation est précisée dans chaque soumission. L’usage en publicité payante se discute et s’entend dès le départ.",
     "Usage is spelled out in each quote. Use in paid advertising is discussed and agreed up front."),
]

def build():
    nav_links = [("#services", "Services", "Services"), ("#projets", "Projets", "Case studies"),
                 ("#realisations", "Réalisations", "Work"), ("#a-propos", "Qui est Stray?", "Who is Stray?"), ("#faq", "FAQ", "FAQ")]
    nav = "".join(f'<a href="{h}" data-fr="{esc(fr)}" data-en="{esc(en)}">{fr}</a>' for h, fr, en in nav_links)

    def fmt_fr(n):
        return f"{n:,}".replace(",", "\u202f")
    def stat(x):
        num = f"{x['n']} %" if x.get("pct") else fmt_fr(x["n"]) + ("+" if x["plus"] else "")
        num = num.replace(" %", "\u00a0%")
        attrs = f'data-count="{x["n"]}"' + (' data-plus="1"' if x["plus"] else "") + (' data-pct="1"' if x.get("pct") else "")
        return f'''<li class="stat"><span class="stat__num" {attrs}>{num}</span>{t(x["fr"], x["en"], "span", "stat__label")}</li>'''
    stats = "".join(stat(x) for x in STATS)
    covered = "".join(t(fr, en, "li") for fr, en in COVERED)

    paths = "".join(f'''<article class="path" id="{p["id"]}">
  {t(p["title"][0], p["title"][1], "h3")}
  {t(p["body"][0], p["body"][1], "p")}
  <a class="path__cta" href="#soumission" data-quote-type="{p["type"]}" data-track="pathway_click">{t(p["cta"][0] + " →", p["cta"][1] + " →")}</a>
</article>''' for p in PATHS)

    def case(c):
        links = " ".join(f'<a href="{u}" target="_blank" rel="noopener" data-track="case_click">{t(fr + " →", en + " →")}</a>' for u, fr, en in c["links"])
        did = "".join(t(a, b, "li") for a, b in c["did"])
        return f'''<article class="case">
  {t(c["tag"][0], c["tag"][1], "p", "case__tag")}
  <h3>{c["name"]}</h3>
  {t(c["body"][0], c["body"][1], "p", "case__body")}
  <ul class="case__did">{did}</ul>
  <p class="case__links">{links}</p>
</article>'''
    cases = "".join(case(c) for c in CASES)

    services = "".join(f'''<article class="svc">
  <div class="svc__num">{i:02d}</div>
  {t(a, b, "h3")}
  {t(c, d, "p")}
</article>''' for i, (a, b, c, d) in enumerate(SERVICES, 1))

    sprint_items = "".join(t(a, b, "li") for a, b in SPRINT["items"])

    steps = "".join(f'''<li class="step"><span class="step__num">{i:02d}</span>{t(a, b, "h3")}{t(c, d, "p")}</li>'''
                    for i, (a, b, c, d) in enumerate(STEPS, 1))

    work = "".join(reel(w["href"], w["img"], w["alt"], w["cat"], w["title"], w["preview"]) for w in WORK)

    faq = "".join(f'''<details class="faq__item">
  <summary>{t(q[0], q[1])}</summary>
  {t(q[2], q[3], "p")}
</details>''' for q in FAQ)

    def opt(v, fr, en):
        return f'<option value="{v}" data-fr="{esc(fr)}" data-en="{esc(en)}">{fr}</option>'

    def chk(name, v, fr, en):
        return f'<label class="check"><input type="checkbox" name="{name}" value="{v}"> {t(fr, en)}</label>'

    def field(label_fr, label_en, inner, req=False, cls="", hint=None, fid=None):
        star = ' <span class="req" aria-hidden="true">*</span>' if req else ""
        h = t(hint[0], hint[1], "span", "hint") if hint else ""
        forattr = f' for="{fid}"' if fid else ""
        return f'<div class="field {cls}"><label{forattr}>{t(label_fr, label_en)}{star}</label>{inner}{h}</div>'

    form = f'''<form id="quote-form" class="quote" action="https://formspree.io/f/xqerjgop" method="POST" novalidate>
  <input type="hidden" name="_subject" value="Demande de soumission — straydogmedia.ca">
  <input type="hidden" name="language" value="fr">
  <input type="hidden" name="pathway" value="">
  <input type="hidden" name="source_page" value="home">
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
    {field("Lieu", "Location", '<input id="q-loc" type="text" name="location">', fid="q-loc")}
  </div>

  <fieldset class="branch" data-branch="event" hidden>
    {t("Votre événement", "Your event", "legend")}
    <div class="quote__grid">
      {field("Date ou période", "Date or timeframe", '<input id="q-edate" type="text" name="event_date">', fid="q-edate")}
      {field("Durée de la couverture", "Coverage length", f"""<select id="q-edur" name="coverage_length">
        {opt("", "Choisir…", "Choose…")}
        {opt("few-hours", "Quelques heures", "A few hours")}
        {opt("full-day", "Une journée", "A full day")}
        {opt("multi-day", "Plusieurs jours", "Several days")}
        {opt("unsure", "Je ne sais pas encore", "Not sure yet")}
      </select>""", fid="q-edur")}
    </div>
  </fieldset>
  <fieldset class="branch" data-branch="business" hidden>
    {t("Votre entreprise", "Your business", "legend")}
    <div class="radios">
      <label class="check"><input type="radio" name="business_scope" value="one-time"> {t("Un tournage ponctuel", "A one-time shoot")}</label>
      <label class="check"><input type="radio" name="business_scope" value="ongoing"> {t("Du contenu régulier", "Ongoing content")}</label>
      <label class="check"><input type="radio" name="business_scope" value="unsure"> {t("Je ne sais pas encore", "Not sure yet")}</label>
    </div>
  </fieldset>

  <fieldset class="services-pick">
    {t("Services qui vous intéressent", "Services you’re interested in", "legend")}
    <div class="checks">
      {chk("services", "strategy", "Stratégie marketing", "Marketing strategy")}
      {chk("services", "website", "Site Web", "Website")}
      {chk("services", "campaign", "Campagne / médias sociaux", "Campaign / social media")}
      {chk("services", "photo-video", "Photo / vidéo", "Photo / video")}
      {chk("services", "event", "Couverture d’événement / webdiffusion", "Event coverage / livestream")}
      {chk("services", "analytics", "Analytique / rapports", "Analytics / reporting")}
      {chk("services", "sprint", "Sprint de contenu", "Content Sprint")}
      {chk("services", "unsure", "Je ne sais pas encore ce qu’il me faut", "I’m not sure what I need yet")}
    </div>
  </fieldset>

  <div class="quote__grid">
    {field("Budget (facultatif)", "Budget (optional)", f"""<select id="q-budget" name="budget">
      {opt("", "Préfère ne pas dire", "Prefer not to say")}
      {opt("under-1000", "Moins de 1 000 $", "Under $1,000")}
      {opt("1000-2500", "1 000 $ à 2 500 $", "$1,000 to $2,500")}
      {opt("2500-5000", "2 500 $ à 5 000 $", "$2,500 to $5,000")}
      {opt("over-5000", "Plus de 5 000 $", "Over $5,000")}
    </select>""", fid="q-budget")}
    {field("Langue préférée", "Preferred language", f"""<select id="q-lang" name="preferred_language">
      {opt("fr", "Français", "French")}
      {opt("en", "Anglais", "English")}
    </select>""", fid="q-lang")}
  </div>
  {field("Décrivez votre projet", "Describe your project", '<textarea id="q-desc" name="message" rows="5"></textarea>', cls="field--wide", fid="q-desc")}

  <p class="quote__note">{t("Les champs marqués * sont obligatoires. Vos renseignements servent seulement à répondre à votre demande.", "Fields marked * are required. Your details are used only to reply to your request.")}</p>
  <p class="quote__error" role="alert" hidden></p>
  <button class="btn btn--red btn--lg" type="submit">{t("Envoyer la demande", "Send request")}</button>
</form>
<div id="quote-success" class="quote__success" role="status" hidden tabindex="-1">
  {t("Merci, votre demande est bien reçue.", "Thanks, your request has been received.", "h3")}
  {t("Stray Dog Media vous répondra dans la langue choisie.", "Stray Dog Media will reply in the language you chose.", "p")}
</div>'''

    jsonld = {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": "Stray Dog Media", "url": "https://straydogmedia.ca/",
        "image": "https://straydogmedia.ca/assets/home/og-image.jpg",
        "logo": "https://straydogmedia.ca/assets/home/logo-sdm-2027.png",
        "telephone": "+1-514-618-6185", "email": "straydogmedia.ca@gmail.com",
        "address": {"@type": "PostalAddress", "addressLocality": "Ormstown", "addressRegion": "QC", "addressCountry": "CA"},
        "areaServed": "Haut-Saint-Laurent, Québec", "description": "Bilingual marketing consultancy and creative studio: strategy, websites, campaigns, photography, video, event coverage and reporting.", "founder": {"@type": "Person", "name": "Jesse Roskies"},
        "knowsLanguage": ["fr", "en"],
        "sameAs": ["https://www.facebook.com/straydogmedia.ca", "https://www.youtube.com/@straydogmedia_ca",
                   "https://www.instagram.com/straydogmedia.ca/"],
    }

    desc_fr = ("Marketing, sites Web, photo et vidéo pour les entreprises, les événements et les OBNL du Haut-Saint-Laurent. "
               "Stray Dog Media, studio bilingue basé à Ormstown : stratégie, campagnes, couverture d’événements et rapports.")
    desc_en = ("Marketing, websites, photography and video for businesses, events and non-profits in the Haut-Saint-Laurent. "
               "Stray Dog Media, a bilingual studio based in Ormstown: strategy, campaigns, event coverage and reporting.")
    title_fr = "Stray Dog Media — Marketing, sites Web, photo et vidéo | Haut-Saint-Laurent"
    title_en = "Stray Dog Media — Marketing, websites, photo and video | Haut-Saint-Laurent"

    return f'''<!DOCTYPE html>
<html lang="fr" data-lang="fr" data-theme="dark"
      data-title-fr="{esc(title_fr)}"
      data-title-en="{esc(title_en)}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_fr}</title>
  <meta name="description" id="meta-desc" data-desc-fr="{esc(desc_fr)}" data-desc-en="{esc(desc_en)}" content="{esc(desc_fr)}">
  <link rel="canonical" href="https://straydogmedia.ca/">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://straydogmedia.ca/">
  <meta property="og:site_name" content="Stray Dog Media">
  <meta property="og:title" content="Stray Dog Media — Right in the action · Au cœur de l’action">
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
  <link rel="preload" as="image" href="/assets/home/stray-bw.webp" type="image/webp">
  <link rel="stylesheet" href="/assets/css/tokens.css">
  <link rel="stylesheet" href="/assets/css/base.css">
  <link rel="stylesheet" href="/assets/css/components.css?v=player2">
  <link rel="stylesheet" href="/assets/css/home-2027.css?v=1">
  <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
  <script src="/assets/js/site-config.js"></script>
</head>
<body class="home-2027">
<a class="skip" href="#main" data-fr="Aller au contenu" data-en="Skip to content">Aller au contenu</a>

<header class="top" id="nav">
  <div class="wrap top__in">
    <a class="top__logo" href="/" aria-label="Stray Dog Media"><img src="/assets/home/logo-sdm-2027.png" alt="Stray Dog Media" width="190" height="45"></a>
    <nav class="top__links" aria-label="Principal">{nav}</nav>
    <button class="top__lang" id="lang-btn" type="button" aria-label="Changer de langue / Switch language">EN</button>
    <a class="btn btn--red top__cta" href="#soumission" data-track="quote_click" data-track-where="header">{t("Soumission", "Get a quote")}</a>
    <button class="top__menu" id="mobile-toggle" type="button" aria-controls="mobile-menu" aria-expanded="false">{t("MENU", "MENU")}</button>
  </div>
  <nav class="mobile-menu" id="mobile-menu" aria-label="Menu mobile">{nav}<a href="/contact.html" data-fr="Contact" data-en="Contact">Contact</a></nav>
</header>

<main id="main">

<section class="hero" id="hero">
  <div class="wrap">{t(HERO["kicker"][0], HERO["kicker"][1], "p", "kicker")}</div>
  <div class="hero__band">
    <div class="wrap hero__bandin">
      <h1 data-fr="{esc(HERO["h1"][0])}" data-en="{esc(HERO["h1"][1])}">{HERO["h1"][0]}</h1>
    </div>
  </div>
  <div class="wrap hero__copy">
    {t(HERO["sub"][0], HERO["sub"][1], "p", "hero__sub")}
    {t(HERO["body"][0], HERO["body"][1], "p", "hero__body")}
    <div class="hero__btns">
      <a class="btn btn--red btn--lg" href="#soumission" data-track="quote_click" data-track-where="hero">{t("Planifier votre projet", "Plan your project")}</a>
      <a class="btn btn--ghost btn--lg" href="#projets">{t("Voir les projets", "See the case studies")}</a>
    </div>
    {t(HERO["place"][0], HERO["place"][1], "p", "hero__place")}
  </div>
  <img class="hero__stray" src="/assets/home/stray-bw.webp" width="900" height="1440"
       alt="Stray, la mascotte de Stray Dog Media, un Staffy avec une caméra au cou"
       data-alt-fr="Stray, la mascotte de Stray Dog Media, un Staffy avec une caméra au cou"
       data-alt-en="Stray, the Stray Dog Media mascot, a Staffy with a film camera around his neck">
</section>

<section class="stats" id="chiffres" aria-labelledby="stats-title">
  <div class="wrap">
    {t("STRAY DOG MEDIA SUR FACEBOOK EN 2026", "STRAY DOG MEDIA ON FACEBOOK IN 2026", "p", "kicker")}
    <h2 id="stats-title" data-fr="{esc("Plus de 1,15 million de vues, toutes organiques.")}" data-en="{esc("More than 1.15 million views. Every one organic.")}">Plus de 1,15 million de vues, toutes organiques.</h2>
    {t("En 2026, le contenu de Stray Dog Media sur Facebook a généré plus de 1,15 million de vues, toutes organiques, auprès d’un public régional bien établi : environ 25 % de ses abonnés Facebook habitent à Ormstown ou à Huntingdon.",
       "In 2026, Stray Dog Media’s Facebook content generated more than 1.15 million views, all of them organic, with an established regional audience: about one in four of its Facebook followers is based in Ormstown or Huntingdon.", "p", "stats__lead")}
    <ul class="stats__grid">{stats}</ul>
    {t("Source : Stray Dog Media · Facebook · Meta Business Suite · 2026. Abonnés : aperçu de l’audience Meta au 31 décembre 2026. Résultats de la page de Stray Dog Media, pas de ceux de ses clients.",
       "Source: Stray Dog Media · Facebook · Meta Business Suite · 2026. Followers: Meta audience snapshot as of December 31, 2026. Results for Stray Dog Media’s own Page, not client results.", "p", "stats__source")}
  </div>
</section>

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
    {t("Deux projets où la vidéo, le contenu et les outils de strAI travaillent pour le même objectif.",
       "Two projects where video, content and strAI’s tools work toward the same goal.", "p", "lead")}
    <div class="cases__grid">{cases}</div>
  </div>
</section>

<section class="section services" id="services">
  <div class="wrap">
    {t("SERVICES", "SERVICES", "p", "kicker")}
    {t("TOUT CE QU’IL FAUT POUR ÊTRE VU", "EVERYTHING IT TAKES TO BE SEEN", "h2")}
    {t("Un seul partenaire, du plan jusqu’au contenu, en français et en anglais. La photo et la vidéo restent au cœur de tout.",
       "One partner from the plan to the content, in French and English. Photography and video stay at the heart of it.", "p", "lead")}
    <div class="svc__grid">{services}</div>

    <div class="sprint" id="sprint">
      <div class="sprint__head">
        {t("POUR COMMENCER", "EASY FIRST STEP", "p", "kicker")}
        {t("SPRINT DE CONTENU", "CONTENT SPRINT", "h3", "sprint__title")}
        {t("Des vidéos prêtes à publier, en un seul tournage.", "Ready-to-post videos from a single shoot.", "p", "sprint__tag")}
        <p class="sprint__price"><span data-fr="{esc(SPRINT["price_fr"])}" data-en="{esc(SPRINT["price_en"])}">{SPRINT["price_fr"]}</span>
          {t("prix de lancement", "pilot price", "span", "sprint__note")}</p>
      </div>
      <ul class="sprint__list">{sprint_items}</ul>
      <div class="sprint__cta">
        <a class="btn btn--red btn--lg" href="#soumission" data-quote-type="business" data-sprint="1" data-track="quote_click" data-track-where="sprint">{t("Réserver un sprint", "Book a sprint")}</a>
        {t("Vous publiez sur vos comptes. Versions bilingues, lieux supplémentaires, fichiers bruts et publicité payante en sus. Portée et taxes confirmées dans la soumission écrite.",
           "You post on your own accounts. Bilingual versions, extra locations, raw files and paid ads are extra. Scope and taxes confirmed in the written quote.", "p", "sprint__fine")}
      </div>
    </div>

    <aside class="strai-band">
      <div>
        {t("AUTOMATISATION ET IA", "AUTOMATION AND AI", "p", "kicker")}
        {t("Besoin que vos formulaires, vos rapports ou vos suivis se fassent tout seuls?", "Need your forms, reports or follow-ups to run themselves?", "h3")}
        {t("C’est le travail de strAI, l’atelier techno de Jesse Roskies. Stray Dog Media fait le marketing; strAI bâtit les outils derrière.",
           "That’s strAI, Jesse Roskies’s technology studio. Stray Dog Media does the marketing; strAI builds the tools behind it.", "p")}
      </div>
      <a class="btn btn--ghost" href="https://strai.ca" target="_blank" rel="noopener" data-track="strai_click">{t("Visiter strai.ca →", "Visit strai.ca →")}</a>
    </aside>
  </div>
</section>

<section class="section steps" id="comment">
  <div class="wrap">
    {t("COMMENT ÇA FONCTIONNE", "HOW IT WORKS", "p", "kicker")}
    {t("DU PREMIER APPEL AU RAPPORT FINAL", "FROM FIRST CALL TO FINAL REPORT", "h2")}
    <ol class="steps__list">{steps}</ol>
  </div>
</section>

<section class="section work" id="realisations">
  <div class="wrap">
    {t("RÉALISATIONS", "WORK", "p", "kicker")}
    {t("AU PLUS PRÈS DE L’ACTION", "RIGHT UP CLOSE", "h2")}
    {t("La photo et la vidéo sont au cœur de Stray Dog Media. Ce qui distingue le travail, c’est la proximité : dans l’arène, contre le mur du derby, au milieu du défilé.",
       "Photography and video are at the heart of Stray Dog Media. What sets the work apart is how close it gets: inside the arena, at the derby pit wall, in the middle of the parade.", "p", "lead")}
    <div class="work__feature">
    {reel("https://youtu.be/wqWkRep6uC8", "/assets/portfolio/recap-2025.jpg", "Stray Dog Media 2025 recap",
          ("Rétrospective", "Showreel"), ("Rétrospective 2025", "2025 Year in Review"),
          "/assets/portfolio/recap-2025.mp4", "reel--featured")}
    </div>
    <div class="work__grid">{work}</div>
    <p class="work__more"><a href="/work.html">{t("Tout le portfolio →", "Full portfolio →")}</a>
      <a href="https://www.youtube.com/@straydogmedia_ca" target="_blank" rel="noopener">{t("La chaîne YouTube →", "The YouTube channel →")}</a></p>
    {t("ÉVÉNEMENTS COUVERTS PAR STRAY DOG MEDIA", "EVENTS STRAY DOG MEDIA HAS COVERED", "p", "kicker work__covered-k")}
    <ul class="work__covered">{covered}</ul>
  </div>
</section>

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
      {t("Formé en marketing, il planifie les campagnes, bâtit les sites et tient la caméra. Il travaille directement avec les organisateurs, les entreprises locales et les OBNL pour créer ce qui montre ce qui les rend uniques, et qui reste utile bien après le tournage.",
         "With a background in marketing, he plans the campaigns, builds the websites and holds the camera. He works directly with organizers, local businesses and non-profits to create work that shows what makes them special and stays useful long after the shoot.", "p")}
      {t("Du premier appel au rapport final, c’est avec lui que vous travaillez. Pas d’agence entre les deux.",
         "From the first call to the final report, he’s the one you work with. No agency in between.", "p")}
    </div>
  </div>
</section>

<section class="section faq" id="faq">
  <div class="wrap">
    {t("FAQ", "FAQ", "p", "kicker")}
    {t("QUESTIONS FRÉQUENTES", "COMMON QUESTIONS", "h2")}
    <div class="faq__list">{faq}</div>
  </div>
</section>

<section class="cta-band" id="soumission">
  <div class="wrap cta-band__in">
    {t("LANCEZ VOTRE PROJET", "PUT YOUR PROJECT IN MOTION", "h2")}
    {t("Un événement à promouvoir, un site à refaire, une campagne à lancer ou une histoire à raconter? Décrivez le projet : Stray Dog Media vous aidera à déterminer ce qu’il faut et combien ça coûte.",
       "An event to promote, a website to rebuild, a campaign to launch or a story to tell? Describe the project and Stray Dog Media will help work out what you need and what it will cost.", "p")}
  </div>
  <div class="wrap">{form}</div>
</section>

</main>

<footer class="foot">
  <div class="wrap foot__in">
    <div>
      <img src="/assets/home/logo-sdm-2027.png" alt="Stray Dog Media" width="170" height="40">
      {t("Marketing, sites Web, photo et vidéo. Studio bilingue à Ormstown, Haut-Saint-Laurent.", "Marketing, websites, photography and video. A bilingual studio in Ormstown, Haut-Saint-Laurent.", "p")}
    </div>
    <div class="foot__contact">
      <a href="mailto:straydogmedia.ca@gmail.com">straydogmedia.ca@gmail.com</a>
      <a href="tel:+15146186185">514-618-6185</a>
      <p class="foot__social"><a href="https://www.facebook.com/straydogmedia.ca" target="_blank" rel="noopener">Facebook</a> · <a href="https://www.youtube.com/@straydogmedia_ca" target="_blank" rel="noopener">YouTube</a> · <a href="https://www.instagram.com/straydogmedia.ca/" target="_blank" rel="noopener">Instagram</a></p>
    </div>
    <nav class="foot__nav" aria-label="Pied de page">
      <a href="/work.html" data-fr="Portfolio" data-en="Portfolio">Portfolio</a>
      <a href="/services.html" data-fr="Services" data-en="Services">Services</a>
      <a href="/about.html" data-fr="À propos" data-en="About">À propos</a>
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
<script src="/assets/js/home-2027.js?v=1"></script>
</body>
</html>
'''

open(OUT, "w").write(build())
print("wrote", OUT)
