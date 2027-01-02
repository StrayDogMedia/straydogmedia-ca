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
HERO = dict(
    kicker=("COUVERTURE D’ÉVÉNEMENTS · WEBDIFFUSION · CRÉATION DE CONTENU",
            "EVENT COVERAGE · LIVESTREAMING · CONTENT CREATION"),
    h1=("AU CŒUR<br>DE L’ACTION", "RIGHT IN<br>THE ACTION"),
    sub=("L’événement dure une fin de semaine. Le contenu travaille pour vous toute l’année.",
         "The event lasts a weekend. The content works for you all year."),
    body=("De la barrière du rodéo à l’arène du derby, Stray Dog Media capte les moments qui rassemblent les gens, "
          "puis en fait du matériel promotionnel pour votre prochain événement, vos commanditaires et votre communauté.",
          "From the chute gate to the derby pit, Stray Dog Media captures the moments that bring people together "
          "and turns them into marketing material for your next event, your sponsors and your community."),
    place=("Basé à Ormstown. Au service du Haut-Saint-Laurent et des environs.",
           "Based in Ormstown. Serving the Haut-Saint-Laurent and beyond."),
)

STATS = [
    dict(n=1151079, plus=False, fr="vues organiques du contenu", en="organic content views"),
    dict(n=284724, plus=False, fr="personnes ayant vu le contenu", en="viewers"),
    dict(n=4800, plus=True, fr="heures de visionnement", en="hours watched"),
    dict(n=13882, plus=False, fr="interactions avec le contenu", en="content interactions"),
    dict(n=100, plus=False, pct=True, fr="de vues organiques", en="organic views"),
]

PROOF = [
    ("Basé à Ormstown", "Based in Ormstown"),
    ("Bilingue · français et anglais", "Bilingual · French and English"),
    ("Webdiffusion sur YouTube et Facebook", "Livestreams to YouTube and Facebook"),
    ("Vidéo, photo et reels", "Video, photo and reels"),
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

PATHS = [
    dict(id="organisateurs", type="event",
         title=("Vous organisez un événement", "You run an event"),
         body=("Faites la promotion de votre événement, rejoignez plus de monde et offrez plus de valeur à vos commanditaires.",
               "Promote your event, reach more people and give your sponsors more value."),
         cta=("Planifier la couverture", "Plan your event coverage")),
    dict(id="entreprises", type="business",
         title=("Vous avez une entreprise", "You run a business"),
         body=("Du contenu professionnel qui garde votre entreprise visible entre deux promotions.",
               "Professional content that keeps your business visible between promotions."),
         cta=("Parler de votre contenu", "Talk about your content")),
    dict(id="obnl", type="nonprofit",
         title=("Vous représentez un OBNL", "You represent a non-profit"),
         body=("Montrez à votre communauté, à vos donateurs et à vos partenaires ce que leur appui rend possible.",
               "Show your community, donors and partners what their support makes possible."),
         cta=("Raconter votre histoire", "Tell your story")),
]

BENEFITS = [
    ("Attirez la foule de l’an prochain", "Build next year’s crowd",
     "Donnez aux gens une raison d’inscrire votre événement à leur calendrier. Films de faits saillants, reels promotionnels et réactions de la foule font vivre l’expérience avant même la mise en vente des billets.",
     "Give people a reason to put your event on their calendar. Highlight films, promo reels and crowd reactions bring the experience to life before tickets go on sale."),
    ("Plus de visibilité pour vos commanditaires", "More exposure for your sponsors",
     "Prolongez la visibilité des commanditaires au-delà du site avec des vidéos à leur image, des entrevues et du contenu qu’ils peuvent partager sur leurs propres réseaux. Si le forfait comprend une diffusion sur la page Facebook de Stray Dog Media, votre événement rejoint aussi son public régional.",
     "Extend sponsor visibility beyond the grounds with branded videos, interviews and content sponsors can share on their own channels. If the package includes publication on Stray Dog Media’s Facebook Page, your event also reaches its established regional audience."),
    ("Au-delà des clôtures", "Reach beyond the gates",
     "La webdiffusion amène l’action à ceux qui ne peuvent pas être là : familles, anciens résidents et fans, où qu’ils soient.",
     "Livestreaming brings the action to people who can’t be there: families, former residents and fans, wherever they are."),
    ("Tirez plus de chaque événement", "Get more from every event",
     "Une seule fin de semaine devient une banque de photos, de vidéos et de formats courts pour vos annonces, votre recrutement, vos levées de fonds et la campagne de l’an prochain.",
     "One weekend becomes a library of photos, videos and short clips for announcements, recruitment, fundraising and next year’s campaign."),
    ("Donnez aux clients une raison de venir", "Give customers a reason to visit",
     "Présentez votre entreprise, vos produits et les gens derrière le comptoir avec du contenu authentique, produit ici.",
     "Introduce your business, your products and the people behind the counter with authentic, locally produced content."),
    ("Montrez l’impact de votre travail", "Show the impact of your work",
     "Entrevues, récits de style documentaire et témoignages aident donateurs, partenaires et bailleurs de fonds à comprendre la différence que vous faites.",
     "Interviews, documentary-style stories and testimonials help donors, partners and funders understand the difference you make."),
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

SERVICES = [
    dict(type="event", name=("COUVERTURE D’ÉVÉNEMENTS", "EVENT COVERAGE"),
         tag=("Chaque moment compte.", "Make every moment count."),
         items=[("Vidéographie sur place", "On-site videography"), ("Photographie d’événement", "Event photography"),
                ("Film de faits saillants", "Highlight film"), ("Reels pour les réseaux sociaux", "Social media reels"),
                ("Webdiffusion en option", "Optional livestreaming")]),
    dict(type="business", name=("SPRINT DE CONTENU", "CONTENT SPRINT"),
         tag=("Une série de vidéos prêtes à publier, en un seul tournage.", "A batch of ready-to-post videos from one shoot."),
         items=[("Tournage sur place", "On-location shoot"), ("Courtes vidéos verticales", "Short vertical videos"),
                ("Sous-titres", "Captions"), ("Prêt à publier", "Ready to publish")]),
    dict(type="nonprofit", name=("RÉCITS COMMUNAUTAIRES", "COMMUNITY STORYTELLING"),
         tag=("Montrez pourquoi votre travail compte.", "Show people why your work matters."),
         items=[("Entrevues", "Interviews"), ("Mini-documentaires", "Mini-documentaries"),
                ("Vidéos de levée de fonds", "Fundraising videos"), ("Récits d’impact", "Impact stories")]),
]

FAQ = [
    ("Combien coûte une couverture?", "How much does coverage cost?",
     "Chaque projet est chiffré selon sa portée : la date, le lieu, la durée de la couverture et ce qui doit être livré. Demandez une soumission et le prix vous revient par écrit avant toute réservation.",
     "Each project is priced on its scope: the date, the location, how long the coverage runs and what needs to be delivered. Request a quote and the price comes back in writing before anything is booked."),
    ("Jusqu’où Stray Dog Media se déplace-t-il?", "How far does Stray Dog Media travel?",
     "Stray Dog Media est basé à Ormstown et couvre le Haut-Saint-Laurent et les régions voisines. Les déplacements plus lointains sont chiffrés à part.",
     "Stray Dog Media is based in Ormstown and covers the Haut-Saint-Laurent and nearby regions. Travel further afield is quoted separately."),
    ("Le service est-il offert en français et en anglais?", "Is the service available in French and English?",
     "Oui. Les échanges se font en français ou en anglais, et les sous-titres peuvent être dans l’une ou l’autre langue. Des versions bilingues peuvent être ajoutées à la soumission.",
     "Yes. Communication happens in French or English, and captions can be in either language. Bilingual versions can be added to a quote."),
    ("Nos commanditaires peuvent-ils être mis en valeur?", "Can our sponsors be featured?",
     "Oui. Entrevues de commanditaires, plans de leurs logos et résumés à leur image peuvent faire partie de la couverture.",
     "Yes. Sponsor interviews, logo shots and branded recaps can be built into the coverage."),
    ("Photo et vidéo en même temps?", "Photo and video at the same time?",
     "Oui. La photographie et la vidéo d’un événement peuvent être couvertes ensemble.",
     "Yes. Event photography and video can be covered together."),
    ("Pouvons-nous utiliser les images dans nos publicités?", "Can we use the footage in our own advertising?",
     "L’utilisation est précisée dans chaque soumission. L’usage en publicité payante se discute et s’entend dès le départ.",
     "Usage is spelled out in each quote. Use in paid advertising is discussed and agreed up front."),
    ("Quand recevrons-nous le contenu?", "When will we receive the content?",
     "Les dates de livraison sont fixées dans la soumission, selon le projet.",
     "Delivery dates are set in the quote, based on the project."),
]

# ---------------------------------------------------------------- page
def build():
    nav_links = [("#realisations", "Réalisations", "Work"), ("#services", "Services", "Services"),
                 ("#a-propos", "À propos", "About"), ("#faq", "FAQ", "FAQ")]
    nav = "".join(f'<a href="{h}" data-fr="{esc(fr)}" data-en="{esc(en)}">{fr}</a>' for h, fr, en in nav_links)

    def fmt_fr(n):
        return f"{n:,}".replace(",", "\u202f")
    def stat(x):
        num = f"{x['n']} %" if x.get("pct") else fmt_fr(x["n"]) + ("+" if x["plus"] else "")
        num = num.replace(" %", "\u00a0%")
        attrs = f'data-count="{x["n"]}"' + (' data-plus="1"' if x["plus"] else "") + (' data-pct="1"' if x.get("pct") else "")
        return f'''<li class="stat"><span class="stat__num" {attrs}>{num}</span>{t(x["fr"], x["en"], "span", "stat__label")}</li>'''
    stats = "".join(stat(x) for x in STATS)
    proof = "".join(t(fr, en, "li") for fr, en in PROOF)
    covered = "".join(t(fr, en, "li") for fr, en in COVERED)

    paths = "".join(f'''<article class="path" id="{p["id"]}">
  {t(p["title"][0], p["title"][1], "h3")}
  {t(p["body"][0], p["body"][1], "p")}
  <a class="path__cta" href="#soumission" data-quote-type="{p["type"]}" data-track="pathway_click">{t(p["cta"][0] + " →", p["cta"][1] + " →")}</a>
</article>''' for p in PATHS)

    benefits = "".join(f'''<article class="benefit">
  <div class="benefit__num">{i:02d}</div>
  {t(b[0], b[1], "h3")}
  {t(b[2], b[3], "p")}
</article>''' for i, b in enumerate(BENEFITS, 1))

    work = "".join(reel(w["href"], w["img"], w["alt"], w["cat"], w["title"], w["preview"]) for w in WORK)

    services = "".join(f'''<article class="service">
  {t(s["name"][0], s["name"][1], "h3")}
  {t(s["tag"][0], s["tag"][1], "p", "service__tag")}
  <ul>{"".join(li(a, b) for a, b in s["items"])}</ul>
  <a class="btn btn--ghost" href="#soumission" data-quote-type="{s["type"]}" data-track="quote_click" data-track-where="services">{t("Demander une soumission", "Request a quote")}</a>
</article>''' for s in SERVICES)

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
      {chk("services", "video", "Vidéo", "Video")}
      {chk("services", "photo", "Photo", "Photo")}
      {chk("services", "livestream", "Webdiffusion", "Livestream")}
      {chk("services", "reels", "Reels / formats courts", "Reels / short-form")}
      {chk("services", "interviews", "Entrevues / documentaire", "Interviews / documentary")}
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
        "areaServed": "Haut-Saint-Laurent, Québec", "founder": {"@type": "Person", "name": "Jesse Roskies"},
        "knowsLanguage": ["fr", "en"],
        "sameAs": ["https://www.facebook.com/straydogmedia.ca", "https://www.youtube.com/@straydogmedia_ca",
                   "https://www.instagram.com/straydogmedia.ca/"],
    }

    desc_fr = ("Couverture d’événements, webdiffusion et contenu vidéo dans le Haut-Saint-Laurent. Stray Dog Media, basé à Ormstown, "
               "aide organisateurs, entreprises et OBNL à promouvoir leurs événements et leur travail toute l’année.")
    desc_en = ("Event coverage, livestreaming and video content in the Haut-Saint-Laurent. Stray Dog Media, based in Ormstown, "
               "helps organizers, businesses and non-profits promote their events and their work all year.")
    title_fr = "Stray Dog Media — Vidéo d’événements, webdiffusion et contenu | Haut-Saint-Laurent"
    title_en = "Stray Dog Media — Event video, livestreaming and content | Haut-Saint-Laurent"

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
      <a class="btn btn--red btn--lg" href="#soumission" data-track="quote_click" data-track-where="hero">{t("Obtenir une soumission", "Get a quote")}</a>
      <a class="btn btn--ghost btn--lg" href="#realisations">{t("Voir les réalisations", "See the work")}</a>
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
    {t("Source : Stray Dog Media · Facebook · Meta Business Suite · 2026. Abonnés : aperçu de l’audience Meta au 31 décembre 2026.",
       "Source: Stray Dog Media · Facebook · Meta Business Suite · 2026. Followers: Meta audience snapshot as of December 31, 2026.", "p", "stats__source")}
  </div>
</section>

<section class="proof" aria-label="Stray Dog Media">
  <div class="wrap">
    <ul class="proof__facts">{proof}</ul>
    {t("ÉVÉNEMENTS COUVERTS PAR STRAY DOG MEDIA", "EVENTS STRAY DOG MEDIA HAS COVERED", "p", "kicker proof__kicker")}
    <ul class="proof__events">{covered}</ul>
  </div>
</section>

<section class="section reel-feature" id="bande-demo">
  <div class="wrap">
    {t("BANDE DÉMO", "SHOWREEL", "p", "kicker")}
    {t("VOYEZ-LE EN ACTION", "SEE IT IN ACTION", "h2")}
    {reel("https://youtu.be/wqWkRep6uC8", "/assets/portfolio/recap-2025.jpg", "Stray Dog Media 2025 recap",
          ("Rétrospective", "Showreel"), ("Rétrospective 2025", "2025 Year in Review"),
          "/assets/portfolio/recap-2025.mp4", "reel--featured")}
  </div>
</section>

<section class="section paths" id="projets">
  <div class="wrap">
    {t("VOTRE PROJET", "YOUR PROJECT", "p", "kicker")}
    {t("SUR QUOI TRAVAILLEZ-VOUS?", "WHAT ARE YOU WORKING ON?", "h2")}
    <div class="paths__grid">{paths}</div>
  </div>
</section>

<section class="section benefits" id="pourquoi">
  <div class="wrap">
    {t("CE QUE LA VIDÉO FAIT POUR VOUS", "WHAT THE VIDEO DOES FOR YOU", "p", "kicker")}
    {t("DE LA VIDÉO QUI A UN TRAVAIL À FAIRE", "VIDEO WITH A JOB TO DO", "h2")}
    <div class="benefits__grid">{benefits}</div>
  </div>
</section>

<section class="section work" id="realisations">
  <div class="wrap">
    {t("RÉALISATIONS", "WORK", "p", "kicker")}
    {t("VOYEZ DE QUOI VOTRE ÉVÉNEMENT POURRAIT AVOIR L’AIR", "SEE WHAT YOUR EVENT COULD LOOK LIKE", "h2")}
    {t("Des estrades jusqu’au plancher, Stray Dog Media capte les moments dont les gens se souviennent, au plus près de l’action, et en fait du contenu qu’ils auront envie de partager.",
       "From the grandstands to the ground floor, Stray Dog Media captures the moments people remember, right up close to the action, and turns them into content people want to share.", "p", "lead")}
    <div class="work__grid">{work}</div>
    <p class="work__more"><a href="/work.html">{t("Tout le portfolio →", "Full portfolio →")}</a>
      <a href="https://www.youtube.com/@straydogmedia_ca" target="_blank" rel="noopener">{t("La chaîne YouTube →", "The YouTube channel →")}</a></p>
  </div>
</section>

<section class="section services" id="services">
  <div class="wrap">
    {t("SERVICES", "SERVICES", "p", "kicker")}
    {t("TROIS FAÇONS DE TRAVAILLER ENSEMBLE", "THREE WAYS TO WORK TOGETHER", "h2")}
    <div class="services__grid">{services}</div>
    {t("Chaque projet est chiffré selon sa portée. Décrivez ce dont vous avez besoin et une soumission écrite suit.",
       "Every project is priced on its scope. Describe what you need and a written quote follows.", "p", "services__note")}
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
      {t("JESSE ROSKIES, FONDATEUR", "JESSE ROSKIES, FOUNDER", "h2")}
      {t("Stray Dog Media, c’est Jesse Roskies. Il vit et travaille à Ormstown, et ses endroits préférés sont les coulisses des événements qui rassemblent la région.",
         "Stray Dog Media is Jesse Roskies. He lives and works in Ormstown, and some of his favourite places are behind the scenes at the events that bring the region together.", "p")}
      {t("Il travaille directement avec les organisateurs, les entreprises locales et les OBNL pour créer du contenu qui montre ce qui les rend uniques et qui reste utile bien après le tournage.",
         "He works directly with organizers, local businesses and non-profits to create content that shows what makes them special and stays useful long after the cameras stop.", "p")}
      {t("De la planification au montage final, c’est avec lui que vous travaillez. Pas d’agence entre les deux.",
         "From planning the shoot to delivering the final edit, he’s the one you work with. No agency in between.", "p")}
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
    {t("Un événement à planifier? Une entreprise à promouvoir? L’histoire de votre organisme à raconter? Décrivez le projet : Stray Dog Media vous aidera à déterminer quoi filmer, ce qu’il faut et combien ça coûte.",
       "Planning an event? Promoting a business? Telling your organization’s story? Describe the project and Stray Dog Media will help work out what to capture, what you need and what it will cost.", "p")}
  </div>
  <div class="wrap">{form}</div>
</section>

</main>

<footer class="foot">
  <div class="wrap foot__in">
    <div>
      <img src="/assets/home/logo-sdm-2027.png" alt="Stray Dog Media" width="170" height="40">
      {t("Couverture d’événements, webdiffusion et contenu. Ormstown, Haut-Saint-Laurent.", "Event coverage, livestreaming and content. Ormstown, Haut-Saint-Laurent.", "p")}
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
