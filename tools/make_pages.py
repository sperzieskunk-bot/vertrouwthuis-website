"""Generator voor de HTML-pagina's van vertrouwthuis.nl (versie 2, zachte huisstijl).

Draai `python3 tools/make_pages.py` om alle pagina's in site/ opnieuw te maken.
Teksten en gedeelde onderdelen (header, footer, contactblok) staan hieronder.
"""
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "docs"
BASE = "https://vertrouwthuis.nl"
TEL_DISPLAY = "0182 239 399"
TEL = "+31182239399"
MAIL = "info@vertrouwthuis.nl"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=VertrouwThuis%2C%20Gouda"

NAV = [
    ("index.html", "Home"),
    ("diensten.html", "Onze zorg"),
    ("ambulante-begeleiding.html", "Ambulante begeleiding"),
    ("about.html", "Over ons"),
    ("contact.html", "Contact"),
    ("mijnvertrouwthuis.html", "MijnVertrouwThuis"),
]


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="assets/img/icons.svg#i-{name}"></use></svg>'


def eyebrow(text):
    return f'<p class="eyebrow">{text}</p>'


ROOF = ('<svg class="house__roof" viewBox="0 0 200 56" aria-hidden="true">'
        '<path pathLength="1" d="M2 54 100 3l98 51M146 26.9V13h12v20.2"/></svg>')


def house(src, w, h, alt, extra="", eager=False, pos=None):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    style = f' style="object-position:{pos}"' if pos else ""
    return (f'<div class="house {extra}">{ROOF}<div class="house__img">'
            f'<img src="assets/img/{src}" width="{w}" height="{h}" alt="{alt}" {load}{style}></div></div>')


def head(title, desc, path, extra=""):
    canonical = f"{BASE}/{path}" if path else f"{BASE}/"
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="VertrouwThuis">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/assets/img/og-image.jpg">
<meta name="theme-color" content="#f5ece2">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,500;0,600;1,500&amp;family=Nunito+Sans:wght@400;600;700&amp;display=swap">
<link rel="stylesheet" href="assets/css/site.css?v=20261218a">
{extra}</head>
<body>
"""


def header(current):
    links = "\n".join(
        f'        <a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}{icon("chevron")}</a>'
        for href, label in NAV
    )
    return f"""<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="VertrouwThuis, naar de homepage">
      <img src="assets/img/logo.webp" width="640" height="400" alt="VertrouwThuis – Zorg en vertrouwen, bij u thuis">
    </a>
    <a class="header-call" href="tel:{TEL}" aria-label="Bel ons: {TEL_DISPLAY}">{icon("phone")}</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="hoofdmenu">
      <svg class="icon" aria-hidden="true"><use href="assets/img/icons.svg#i-menu"></use></svg><span class="nav-toggle__label">Menu</span>
    </button>
    <nav class="nav" id="hoofdmenu" aria-label="Hoofdmenu">
      <div class="nav__links">
{links}
      </div>
      <div class="nav__cta">
        <a class="btn btn--primary" href="tel:{TEL}">{icon("phone")}{TEL_DISPLAY}</a>
        <a class="btn btn--soft" href="mailto:{MAIL}">{icon("mail")}Mail ons</a>
      </div>
      <p class="nav__meta">VertrouwThuis · Gouda · {MAIL}</p>
    </nav>
  </div>
</header>
<main id="inhoud">
"""


def footer(message_href="contact.html#formulier"):
    return f"""</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="footer-logo" href="index.html"><img src="assets/img/logo.webp" width="640" height="400" alt="VertrouwThuis" loading="lazy"></a>
        <p>Zorg en vertrouwen, bij u thuis. Thuiszorg en ambulante begeleiding vanuit Gouda.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul class="footer-list">
          <li><a href="tel:{TEL}">{icon("phone")}{TEL_DISPLAY}</a></li>
          <li><a href="mailto:{MAIL}">{icon("mail")}{MAIL}</a></li>
          <li><a href="{MAPS}" rel="noopener">{icon("pin")}Gouda</a></li>
        </ul>
      </div>
      <div>
        <h2>Gegevens</h2>
        <dl class="footer-facts">
          <div><dt>KVK-nummer</dt><dd>85609420</dd></div>
          <div><dt>AGB-codes</dt><dd>75756756 · 41552692</dd></div>
        </dl>
      </div>
      <div>
        <h2>Menu</h2>
        <ul class="footer-list">
          <li><a href="diensten.html">Onze zorg</a></li>
          <li><a href="ambulante-begeleiding.html">Ambulante begeleiding</a></li>
          <li><a href="diensten.html#vergoeding">Vergoeding</a></li>
          <li><a href="about.html">Over ons</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="mijnvertrouwthuis.html">MijnVertrouwThuis</a></li>
          <li><a href="assets/docs/privacyverklaring.pdf">Privacyverklaring</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> VertrouwThuis</span>
      <span>Zorg en vertrouwen, bij u thuis</span>
    </div>
  </div>
</footer>

<nav class="action-bar" aria-label="Direct contact">
  <a class="btn btn--primary" href="tel:{TEL}">{icon("phone")}Bellen</a>
  <a class="btn btn--soft" href="{message_href}">{icon("chat")}Contact</a>
</nav>

<script src="assets/js/site.js?v=20261218a"></script>
</body>
</html>
"""


def form_tail(prefix, button, informal=False):
    note = ("We gebruiken je gegevens alleen om op je aanmelding of vraag te reageren." if informal
            else "We gebruiken uw gegevens alleen om op uw bericht te reageren.")
    return f"""<div class="hp" aria-hidden="true"><label for="{prefix}-website">Laat dit veld leeg</label><input id="{prefix}-website" name="website" tabindex="-1" autocomplete="off"></div>
            <p class="form-note">{note} Lees onze <a href="assets/docs/privacyverklaring.pdf">privacyverklaring</a>.</p>
            <p class="form-status" role="status" hidden></p>
            <div><button class="btn btn--primary" type="submit">{button}</button></div>"""


def contact_options(route=True):
    route_html = f"""
          <a class="contact-option" href="{MAPS}" rel="noopener">
            <span class="dot">{icon("pin")}</span><span><small>Kantoor</small><b>VertrouwThuis, Gouda</b></span>{icon("chevron")}
          </a>""" if route else ""
    return f"""<div class="contact-options">
          <a class="contact-option" href="tel:{TEL}">
            <span class="dot">{icon("phone")}</span><span><small>Bel ons</small><b>{TEL_DISPLAY}</b></span>{icon("chevron")}
          </a>
          <a class="contact-option" href="mailto:{MAIL}">
            <span class="dot">{icon("mail")}</span><span><small>Mail ons</small><b>{MAIL}</b></span>{icon("chevron")}
          </a>{route_html}
        </div>"""


CTA = f"""
  <section class="band band--tight">
    <div class="wrap">
      <div class="cta">
        <div class="stack">
          {eyebrow("Wij helpen u graag")}
          <h2>Vragen over zorg thuis?</h2>
          <p>Wij denken graag met u mee. Bel ons of stuur een bericht, dan nemen wij zo snel mogelijk contact met u op.</p>
        </div>
        <div class="btn-row">
          <a class="btn btn--primary" href="tel:{TEL}">{icon("phone")}Bel {TEL_DISPLAY}</a>
          <a class="btn btn--soft" href="contact.html#formulier">Stuur een bericht</a>
        </div>
      </div>
    </div>
  </section>
"""

PARTNER_LOGOS = """<ul class="plain logos logos--2" role="list">
          <li><img src="assets/img/partner-wtza.webp" width="402" height="238" alt="WTZa erkend" loading="lazy"></li>
          <li><img src="assets/img/partner-zorgdomein.webp" width="480" height="141" alt="ZorgDomein" loading="lazy"></li>
        </ul>"""

CLIENT_LOGOS = """<ul class="plain logos logos--5" role="list">
          <li><img src="assets/img/klant-florence.webp" width="480" height="156" alt="Florence" loading="lazy"></li>
          <li><img src="assets/img/klant-claris.webp" width="480" height="242" alt="Claris Zorgvilla's" loading="lazy"></li>
          <li><img src="assets/img/klant-futura.webp" width="480" height="224" alt="Futura" loading="lazy"></li>
          <li><img src="assets/img/klant-marente.webp" width="480" height="195" alt="Marente" loading="lazy"></li>
          <li><img src="assets/img/klant-domus-valuas.webp" width="480" height="346" alt="Domus Valuas" loading="lazy"></li>
        </ul>"""

JSONLD = f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "MedicalBusiness",
  "name": "VertrouwThuis",
  "slogan": "Zorg en vertrouwen, bij u thuis",
  "description": "Thuiszorg en ambulante begeleiding: persoonlijke verzorging, verpleging, begeleiding, huishoudelijke hulp en begeleiding bij verslaving.",
  "url": "{BASE}/",
  "logo": "{BASE}/assets/img/logo.webp",
  "image": "{BASE}/assets/img/og-image.jpg",
  "telephone": "{TEL}",
  "email": "{MAIL}",
  "address": {{ "@type": "PostalAddress", "addressLocality": "Gouda", "addressCountry": "NL" }}
}}
</script>
"""

SERVICES = [
    {
        "id": "verzorging", "icon": "verzorging", "title": "Persoonlijke verzorging",
        "short": "Hulp bij dagelijkse dingen die niet meer vanzelf gaan, zoals wassen, aankleden en het aantrekken van steunkousen.",
        "intro": "Persoonlijke verzorging ondersteunt u bij dagelijkse handelingen die niet meer vanzelf gaan.",
        "list": ["Wassen en douchen", "Aankleden", "Eten en drinken", "Medicijnen innemen", "Steunkousen aan- en uittrekken"],
        "outro": "Onze zorgverleners helpen u rustig en respectvol. We nemen niet zomaar alles over, maar kijken samen met u wat u zelf nog kunt. Uw zelfstandigheid staat altijd centraal.",
    },
    {
        "id": "verpleging", "icon": "verpleging", "title": "Verpleging",
        "short": "Deskundige zorg van onze verpleegkundigen, zoals wondzorg, medicatie en controles. Ook bij een complexere zorgvraag.",
        "intro": "Verpleging is medische zorg die nodig is om uw gezondheid te ondersteunen. Onze verpleegkundigen komen hiervoor bij u thuis.",
        "list": ["Wondzorg", "Katheterzorg", "Stomazorg", "Toedienen van medicatie"],
        "outro": "Waar nodig werken wij samen met uw huisarts, specialist of andere zorgverleners. Zo krijgt u de juiste zorg: professioneel en persoonlijk, met aandacht voor uw situatie.",
    },
    {
        "id": "begeleiding", "icon": "begeleiding", "title": "Begeleiding",
        "short": "Ondersteuning bij structuur in uw dag, afspraken en sociale contacten, zodat u zelf de regie houdt.",
        "intro": "Begeleiding helpt u bij het organiseren van uw dagelijks leven. Bijvoorbeeld als structuur, plannen of contact met anderen lastig is geworden, of als u moet leren omgaan met een ziekte of beperking.",
        "list": ["Structuur in uw dag", "Plannen van activiteiten en afspraken", "Sociale contacten", "Omgaan met een ziekte of beperking"],
        "outro": "Samen kijken we wat u nodig heeft. Zo blijft u zo zelfstandig mogelijk en houdt u zelf de regie over uw leven.",
        "more": 'Begeleiding nodig bij verslaving of mentale problemen? Lees meer over <a href="ambulante-begeleiding.html">ambulante begeleiding</a>.',
    },
    {
        "id": "huishoudelijke-hulp", "icon": "huishouden", "title": "Huishoudelijke hulp",
        "short": "Hulp bij schoonmaken, de was en opruimen, zodat uw huis schoon, veilig en fijn blijft.",
        "intro": "Huishoudelijke hulp ondersteunt u bij taken in en om het huis die moeilijker zijn geworden.",
        "list": ["Schoonmaken", "De was doen", "Opruimen", "Verzorgen van uw leefomgeving"],
        "outro": "We stemmen de hulp af op uw wensen. Zo blijft uw huis schoon, veilig en leefbaar, en houdt u rust en overzicht.",
    },
]

STEPS = """<ol class="steps" role="list">
        <li class="step">
          <span class="step__num">1</span>
          <div>
            <h3>Aanmelding</h3>
            <p>Uw huisarts, specialist of zorgverlener meldt u bij ons aan. U kunt ook zelf contact met ons opnemen. Wij pakken uw zorgvraag snel op.</p>
          </div>
        </li>
        <li class="step">
          <span class="step__num">2</span>
          <div>
            <h3>Intakegesprek</h3>
            <p>Onze wijkverpleegkundige maakt een afspraak met u. Samen bespreken we uw wensen, uw behoeften en de zorg die u nodig heeft.</p>
          </div>
        </li>
        <li class="step">
          <span class="step__num">3</span>
          <div>
            <h3>Start van de zorg</h3>
            <p>We maken samen met u een persoonlijk zorgplan. Na uw akkoord dienen wij het in bij uw zorgverzekering en starten we met de zorg bij u thuis.</p>
          </div>
        </li>
      </ol>"""

# ================================================================ Home
service_cards = "\n".join(
    f"""        <article class="service-card">
          <span class="ico">{icon(s["icon"])}</span>
          <h3><a href="diensten.html#{s["id"]}">{s["title"]}</a></h3>
          <p>{s["short"]}</p>
          <span class="text-link" aria-hidden="true">Lees meer {icon("arrow")}</span>
        </article>"""
    for s in SERVICES
)

HOME = head(
    "VertrouwThuis | Thuiszorg vanuit Gouda",
    "Persoonlijke verzorging, verpleging, begeleiding en huishoudelijke hulp bij u thuis. Zorg met aandacht, zodat u zo lang mogelijk prettig en veilig thuis kunt blijven wonen.",
    "",
    JSONLD,
) + header("index.html") + f"""
  <section class="hero hero--home hero--warm">
    <div class="wrap">
      <div class="hero__grid">
        <div class="hero__text">
          {eyebrow("Thuiszorg vanuit Gouda")}
          <h1>Zorg en vertrouwen, bij&nbsp;u&nbsp;<em>thuis</em></h1>
          <p class="lead">Persoonlijke zorg met aandacht en respect. Zodat u zo lang mogelijk prettig en veilig thuis kunt blijven wonen.</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="contact.html">Neem contact op {icon("arrow")}</a>
            <a class="btn btn--soft" href="diensten.html">Bekijk onze zorg</a>
          </div>
        </div>
        <div class="hero__visual">
          {house("hero-home.webp", 1402, 1122, "Een zorgverlener van VertrouwThuis in gesprek met een oudere vrouw", "house--draw", eager=True)}
          <a class="float-call" href="tel:{TEL}"><span class="dot">{icon("phone")}</span><span><small>Bel ons gerust</small><b>{TEL_DISPLAY}</b></span></a>
        </div>
      </div>
    </div>
  </section>

  <section class="assure-band" aria-label="Waarom VertrouwThuis">
    <div class="wrap">
      <ul class="plain assure" role="list">
        <li><span class="dot">{icon("home-heart")}</span><span><strong>Zorg in uw eigen huis</strong><span>Verzorging, verpleging, begeleiding en huishoudelijke hulp.</span></span></li>
        <li><span class="dot">{icon("shield")}</span><span><strong>Geen onverwachte kosten</strong><span>U betaalt nooit meer dan uw zorgverzekering vergoedt.</span></span></li>
        <li><span class="dot">{icon("award")}</span><span><strong>Erkend en aangesloten</strong><span>Erkend door de WTZa en aangesloten bij ZorgDomein.</span></span></li>
      </ul>
    </div>
  </section>

  <section class="band band--sage" aria-labelledby="zorg-titel">
    <div class="wrap">
      <div class="section-head">
        {eyebrow("Onze zorg")}
        <h2 id="zorg-titel">Samen kijken we wat <em>u</em> nodig heeft</h2>
        <p class="lead">Of het nu gaat om een helpende hand bij het aankleden of om verpleegkundige zorg: wij bieden zorg die past bij uw situatie.</p>
      </div>
      <div class="services">
{service_cards}
      </div>
      <article class="feature-card">
        <div class="stack">
          {eyebrow("Ambulante begeleiding")}
          <h3>Je hoeft het niet <em>alleen</em> te doen</h3>
          <p>Begeleiding bij verslaving, mentale struggles of het weer op de rit krijgen van je dagelijkse leven. Met begeleiders die je echt begrijpen.</p>
        </div>
        <a class="btn btn--light" href="ambulante-begeleiding.html">Lees meer {icon("arrow")}</a>
      </article>
    </div>
  </section>

  <section class="band" aria-labelledby="verhaal-titel">
    <div class="wrap split">
      <div class="photo"><img src="assets/img/hero-team.webp" width="1402" height="1122" alt="Het team van VertrouwThuis in overleg" loading="lazy"></div>
      <div class="stack measure">
        {eyebrow("Ons verhaal")}
        <h2 id="verhaal-titel">Lukt het niet meer om zelfstandig thuis te wonen?</h2>
        <p>VertrouwThuis is ontstaan vanuit de overtuiging dat zorg anders kan en moet: persoonlijker, met meer aandacht en echt afgestemd op de mens. In de praktijk zagen wij dat zorg soms te snel en te onpersoonlijk werd. Dat wilden we veranderen.</p>
        <p>Onze missie is duidelijk: mensen helpen om zo lang mogelijk prettig en veilig thuis te blijven wonen, met zorg die écht bij hen past.</p>
        <p><a class="text-link" href="about.html">Meer over VertrouwThuis {icon("arrow")}</a></p>
      </div>
    </div>
  </section>

  <section class="band band--blush" aria-labelledby="start-titel">
    <div class="wrap">
      <div class="section-head">
        {eyebrow("Zo eenvoudig start u")}
        <h2 id="start-titel">In 3 stappen naar de <em>juiste zorg</em></h2>
      </div>
      {STEPS}
      <div class="btn-row steps-cta"><a class="btn btn--primary" href="contact.html">Meld u aan of stel uw vraag {icon("arrow")}</a></div>
    </div>
  </section>

  <section class="band band--green" aria-labelledby="ervaringen-titel">
    <div class="wrap">
      <div class="section-head center">
        {eyebrow("Ervaringen")}
        <h2 id="ervaringen-titel">Wat klanten over ons <em>zeggen</em></h2>
      </div>
      <div class="quotes">
        <figure class="quote">
          {icon("quote")}
          <blockquote>Wij zijn zeer tevreden over de professionele en zorgzame benadering van VertrouwThuis. Dank voor de geweldige ondersteuning!</blockquote>
          <figcaption><strong>Marie de Vries</strong>Claris Zorgvilla</figcaption>
        </figure>
        <figure class="quote">
          {icon("quote")}
          <blockquote>VertrouwThuis heeft onze woning uitstekend geholpen. Hun toewijding aan zorg en aan service maakt echt een verschil in ons leven.</blockquote>
          <figcaption><strong>Peter Jansen</strong>Futura Wonen</figcaption>
        </figure>
        <figure class="quote">
          {icon("quote")}
          <blockquote>Dank aan VertrouwThuis voor de uitstekende zorg die ze bieden. Onze ervaring met hen was ongeëvenaard positief.</blockquote>
          <figcaption><strong>Monique van Zanten</strong>Domus Valuas</figcaption>
        </figure>
      </div>
      <p class="swipe-hint">Veeg opzij voor meer ervaringen</p>
    </div>
  </section>

  <section class="band band--white" aria-labelledby="samenwerking-titel">
    <div class="wrap">
      <div class="section-head center">
        {eyebrow("Samenwerking")}
        <h2 id="samenwerking-titel">Professionele zorg voor ouderen</h2>
      </div>
      <div class="logo-group">
        <h3>Partner van en erkend door</h3>
        {PARTNER_LOGOS}
      </div>
      <div class="logo-group">
        <h3>Onze klanten</h3>
        {CLIENT_LOGOS}
      </div>
    </div>
  </section>

  <section class="band band--sage" aria-labelledby="vraag-titel">
    <div class="wrap split">
      <div class="stack measure">
        <div class="hello">
          <img class="hello__avatar" src="assets/img/hero-contact.webp" width="1000" height="1333" alt="" loading="lazy">
          {eyebrow("Wij helpen u graag")}
        </div>
        <h2 id="vraag-titel">Heeft u een vraag? Wij bellen u <em>terug</em>.</h2>
        <p class="lead">Laat uw naam, telefoonnummer en vraag achter. Wij nemen zo snel mogelijk contact met u op.</p>
        {contact_options(route=False)}
      </div>
      <div class="form-card">
        <form class="form" data-form="Vraag via de homepage" novalidate>
          <div class="field"><label for="h-naam">Uw naam</label><input id="h-naam" name="naam" autocomplete="name" required></div>
          <div class="field"><label for="h-tel">Telefoonnummer</label><input id="h-tel" name="telefoon" type="tel" inputmode="tel" autocomplete="tel" required></div>
          <div class="field"><label for="h-vraag">Uw vraag</label><textarea id="h-vraag" name="vraag" required></textarea></div>
          {form_tail("h", "Verstuur mijn vraag")}
        </form>
      </div>
    </div>
  </section>
""" + footer()

# ================================================================ Onze zorg
service_blocks = "\n".join(
    f"""      <article class="service-block" id="{s["id"]}">
        <div class="service-block__head"><span class="ico">{icon(s["icon"])}</span><h2>{s["title"]}</h2></div>
        <div class="service-block__body">
          <p>{s["intro"]}</p>
          <p>{s["outro"]}</p>{f'{chr(10)}          <p class="note-link">{s["more"]}</p>' if s.get("more") else ""}
        </div>
        <div class="stack">
          <p class="checks-title">Waar wij u bij helpen</p>
          <ul class="checks" role="list">
            {"".join(f"<li>{icon('check')}<span>{item}</span></li>" for item in s["list"])}
          </ul>
        </div>
      </article>"""
    for s in SERVICES
)
chips = "".join(f'<a href="#{s["id"]}">{s["title"]}</a>' for s in SERVICES) + '<a href="#vergoeding">Vergoeding</a>'

DIENSTEN = head(
    "Onze zorg | VertrouwThuis",
    "Persoonlijke verzorging, verpleging, begeleiding en huishoudelijke hulp bij u thuis. In 3 stappen naar de juiste zorg, en u betaalt nooit meer dan uw zorgverzekering vergoedt.",
    "diensten",
) + header("diensten.html") + f"""
  <section class="hero hero--page hero--warm">
    <div class="wrap">
      <div class="hero__grid">
        <div class="hero__text">
          {eyebrow("Onze zorg")}
          <h1>Samen zorgen voor wat <em>u</em> nodig heeft</h1>
          <p class="lead">Van hulp bij het wassen tot verpleging thuis. Wij kijken samen met u welke zorg bij uw situatie past.</p>
          <nav class="chips" aria-label="Ga naar">{chips}</nav>
        </div>
        {house("hero-team.webp", 1402, 1122, "Zorgverleners van VertrouwThuis in overleg", "house--wide house--draw", eager=True)}
      </div>
    </div>
  </section>

  <section class="band" aria-label="Onze diensten">
    <div class="wrap">
{service_blocks}
    </div>
  </section>

  <section class="band band--sage" aria-labelledby="stappen-titel">
    <div class="wrap">
      <div class="section-head">
        {eyebrow("Zo werkt het")}
        <h2 id="stappen-titel">In 3 stappen naar de juiste zorg</h2>
      </div>
      {STEPS}
    </div>
  </section>

  <section class="band" id="vergoeding" aria-labelledby="vergoeding-titel">
    <div class="wrap">
      <div class="promise">
        <div class="stack">
          {eyebrow("Vergoeding")}
          <h2 id="vergoeding-titel" class="promise__claim">Bij VertrouwThuis betaalt u <em>nooit meer</em> dan uw zorgverzekering vergoedt.</h2>
        </div>
        <div class="stack">
          <p>VertrouwThuis is een niet-gecontracteerde thuiszorgorganisatie. Wij hebben geen contract met alle zorgverzekeraars, waardoor onze zorg niet altijd volledig wordt vergoed.</p>
          <p>Het deel dat niet wordt vergoed, nemen wij voor onze rekening. Zo komt u niet voor onverwachte kosten te staan.</p>
          <p>Vragen over uw vergoeding? Wij kijken graag met u mee.</p>
          <div><a class="btn btn--primary" href="contact.html#formulier">Stel uw vraag</a></div>
        </div>
      </div>
    </div>
  </section>
""" + CTA + footer()

# ================================================================ Over ons
OVER = head(
    "Over ons | VertrouwThuis",
    "De missie en visie van VertrouwThuis: zorg die draait om aandacht, respect en vertrouwen. Erkend door de WTZa en aangesloten bij ZorgDomein.",
    "about",
) + header("about.html") + f"""
  <section class="hero hero--page hero--warm">
    <div class="wrap">
      <div class="hero__grid">
        <div class="hero__text">
          {eyebrow("Over ons")}
          <h1>Zorg die draait om aandacht, respect en <em>vertrouwen</em></h1>
          <p class="lead">Iedereen verdient het om zich prettig en veilig te voelen in zijn eigen huis. Daar zetten wij ons voor in.</p>
        </div>
        {house("hero-contact.webp", 1000, 1333, "Een zorgverlener van VertrouwThuis", "house--draw", eager=True, pos="center 22%")}
      </div>
    </div>
  </section>

  <section class="band band--sage" aria-labelledby="waarden-titel">
    <div class="wrap">
      <div class="section-head">
        {eyebrow("Waar wij voor staan")}
        <h2 id="waarden-titel">Drie woorden die ons werk bepalen</h2>
      </div>
      <div class="values">
        <article class="value"><span class="dot">{icon("begeleiding")}</span><h3>Aandacht</h3><p>Wij hebben oog voor de mens achter de zorgvraag.</p></article>
        <article class="value"><span class="dot">{icon("chat")}</span><h3>Respect</h3><p>Wij sluiten aan bij uw wensen, gewoonten en achtergrond.</p></article>
        <article class="value"><span class="dot">{icon("shield")}</span><h3>Vertrouwen</h3><p>U en uw naasten moeten op ons kunnen bouwen.</p></article>
      </div>
    </div>
  </section>

  <section class="band" aria-label="Missie en visie">
    <div class="wrap pair">
      <div class="stack measure">
        <h2>Onze missie</h2>
        <p>Bij VertrouwThuis bieden wij zorg die draait om aandacht, respect en vertrouwen. Wij vinden het belangrijk dat iedereen zich prettig en veilig voelt in zijn eigen huis.</p>
        <p>Wij leveren persoonlijke zorg die past bij de wensen, gewoonten en achtergrond van iedere cliënt. Met betrokken en deskundige zorgverleners helpen wij mensen om zo zelfstandig mogelijk te blijven en hun dagelijks leven zo fijn mogelijk te maken.</p>
      </div>
      <div class="stack measure">
        <h2>Onze visie</h2>
        <p>VertrouwThuis wil een betrouwbare en herkenbare thuiszorgorganisatie zijn, waar cliënten en hun naasten op kunnen bouwen.</p>
        <p>Wij blijven onze zorg verbeteren en aanpassen aan wat mensen nodig hebben, nu en in de toekomst. Door goed samen te werken, te blijven leren en oog te hebben voor de mens achter de zorgvraag.</p>
        <p>Ons doel: iedere cliënt voelt zich gezien, gehoord en ondersteund.</p>
      </div>
    </div>
  </section>

  <section class="band band--white" aria-labelledby="partners-titel">
    <div class="wrap">
      <div class="section-head">
        {eyebrow("Kwaliteit")}
        <h2 id="partners-titel">Partner van en erkend door</h2>
        <p>Wij hechten veel waarde aan kwaliteit, betrouwbaarheid en goede samenwerking. Daarom zijn wij erkend door de WTZa en aangesloten bij ZorgDomein. Zo weet u zeker dat onze zorg voldoet aan de eisen en richtlijnen die daarbij horen.</p>
      </div>
      {PARTNER_LOGOS}
    </div>
  </section>
""" + CTA + footer()

# ================================================================ Contact
CONTACT = head(
    "Contact | VertrouwThuis",
    "Neem contact op met VertrouwThuis in Gouda. Bel 0182 239 399, mail naar info@vertrouwthuis.nl of stuur ons een bericht.",
    "contact",
) + header("contact.html") + f"""
  <section class="hero hero--plain hero--warm">
    <div class="wrap">
      <div class="stack measure">
        {eyebrow("Contact")}
        <h1>Neem gerust <em>contact</em> met ons op</h1>
        <p class="lead">Heeft u een vraag over zorg, uw vergoeding of een aanmelding? Bel ons, stuur een e-mail of vul het formulier in.</p>
      </div>
    </div>
  </section>

  <section class="band band--tight">
    <div class="wrap split split--top">
      <div class="stack">
        {contact_options(route=True)}
      </div>
      <div class="form-card" id="formulier">
        <h2 class="form-card__title">Stuur ons een bericht</h2>
        <form class="form" data-form="Contactformulier" novalidate>
          <div class="row-2">
            <div class="field"><label for="c-naam">Uw naam</label><input id="c-naam" name="naam" autocomplete="name" required></div>
            <div class="field"><label for="c-mail">E-mailadres</label><input id="c-mail" name="email" type="email" inputmode="email" autocomplete="email" required></div>
          </div>
          <div class="field"><label for="c-tel">Telefoonnummer <span class="opt">(optioneel)</span></label><input id="c-tel" name="telefoon" type="tel" inputmode="tel" autocomplete="tel"></div>
          <div class="field"><label for="c-onderwerp">Onderwerp</label><input id="c-onderwerp" name="onderwerp" required></div>
          <div class="field"><label for="c-bericht">Uw bericht</label><textarea id="c-bericht" name="bericht" required></textarea></div>
          {form_tail("c", "Verstuur bericht")}
        </form>
      </div>
    </div>
  </section>
""" + footer("#formulier")

# ================================================================ MijnVertrouwThuis
VILANS = ("https://vilansmvp.b2clogin.com/vilansmvp.onmicrosoft.com/oauth2/v2.0/authorize?p=B2C_1A_signin_membership_check"
          "&amp;client_id=591c5651-872b-40c9-87ac-b8e8ef8d2c4f&amp;redirect_uri=https://www.vilansprotocollen.nl/sso-azure"
          "&amp;scope=openid&amp;response_type=id_token")
MIJN = head(
    "MijnVertrouwThuis | VertrouwThuis",
    "Voor medewerkers en cliënten van VertrouwThuis: Vilans protocollen, HoorayHR, een incident of klacht melden, inzage in uw dossier en onze privacyverklaring.",
    "mijnvertrouwthuis",
) + header("mijnvertrouwthuis.html") + f"""
  <section class="hero hero--plain hero--warm">
    <div class="wrap">
      <div class="stack measure">
        {eyebrow("MijnVertrouwThuis")}
        <h1>Voor medewerkers en cliënten</h1>
        <p class="lead">Handige links, het meldformulier en informatie over klachten, uw dossier en privacy.</p>
        <nav class="chips" aria-label="Ga naar"><a href="#medewerkers">Voor medewerkers</a><a href="#incident-melden">Incident of klacht melden</a><a href="#clienten">Voor cliënten</a></nav>
      </div>
    </div>
  </section>

  <section class="band band--tight" id="medewerkers" aria-labelledby="medewerkers-titel">
    <div class="wrap">
      <div class="section-head">
        <h2 id="medewerkers-titel">Voor medewerkers</h2>
        <p>Werken bij VertrouwThuis betekent zorgen met vertrouwen. Hier vindt u de systemen die u nodig heeft tijdens uw werk.</p>
      </div>
      <div class="link-cards">
        <article class="link-card">
          <div class="link-card__logo"><img src="assets/img/logo-vilans.webp" width="269" height="156" alt="Vilans" loading="lazy"></div>
          <div>
            <h3>Vilans protocollen</h3>
            <p>Wij werken volgens de actuele Vilans protocollen. Zo leveren we altijd veilige en goede zorg.</p>
            <a class="text-link" href="{VILANS}" rel="noopener">Inloggen bij Vilans {icon("external")}</a>
          </div>
        </article>
        <article class="link-card">
          <div class="link-card__logo"><img src="assets/img/logo-hoorayhr.webp" width="231" height="199" alt="HoorayHR" loading="lazy"></div>
          <div>
            <h3>HoorayHR</h3>
            <p>Regel uw persoonlijke HR-zaken veilig in uw eigen omgeving.</p>
            <a class="text-link" href="https://app.hoorayhr.io/authentication/login" rel="noopener">Inloggen bij HoorayHR {icon("external")}</a>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="band band--blush" id="incident-melden" aria-labelledby="incident-titel">
    <div class="wrap split split--top">
      <div class="stack measure">
        {eyebrow("Melden")}
        <h2 id="incident-titel">Incident of klacht melden</h2>
        <p>Veiligheid en kwaliteit in de zorg vinden wij heel belangrijk. Daarom vragen wij iedereen om incidenten en klachten te melden, klein of groot.</p>
        <p>Door ze te registreren kunnen we samen leren, verbeteren en herhaling voorkomen. Uw melding wordt vertrouwelijk behandeld.</p>
      </div>
      <div class="form-card">
        <form class="form" data-form="Incident of klacht" novalidate>
          <div class="field"><label for="i-soort">Waar gaat het over?</label>
            <select id="i-soort" name="soort" required>
              <option value="">Maak een keuze</option>
              <option>Ik wil een incident melden</option>
              <option>Ik heb een klacht</option>
            </select>
          </div>
          <div class="field"><label for="i-naam">Uw naam</label><input id="i-naam" name="naam" autocomplete="name" required></div>
          <div class="row-2">
            <div class="field"><label for="i-tel">Telefoonnummer</label><input id="i-tel" name="telefoon" type="tel" inputmode="tel" autocomplete="tel" required></div>
            <div class="field"><label for="i-mail">E-mailadres</label><input id="i-mail" name="email" type="email" inputmode="email" autocomplete="email" required></div>
          </div>
          <div class="field"><label for="i-datum">Wanneer is het gebeurd? <span class="opt">(optioneel)</span></label><input id="i-datum" name="datum" type="date"></div>
          <div class="field"><label for="i-omschrijving">Wat is er gebeurd?</label><textarea id="i-omschrijving" name="omschrijving" required></textarea></div>
          {form_tail("i", "Verstuur melding")}
        </form>
      </div>
    </div>
  </section>

  <section class="band" id="clienten" aria-labelledby="clienten-titel">
    <div class="wrap">
      <div class="section-head"><h2 id="clienten-titel">Voor cliënten</h2></div>
      <div class="info-cards">
        <article class="info-card">
          <span class="dot">{icon("chat")}</span>
          <h3>Een klacht over onze zorg</h3>
          <p>Bent u ergens ontevreden over? Bespreek het met ons. We gaan graag met u in gesprek en zoeken samen naar een oplossing.</p>
          <p>Wilt of kunt u de klacht niet met ons bespreken, of wilt u onafhankelijke hulp? Neem dan contact op met Solopartners, de externe klachtenorganisatie waarbij wij zijn aangesloten: <a href="mailto:info@solopartners.nl">info@solopartners.nl</a>.</p>
        </article>
        <article class="info-card">
          <span class="dot">{icon("folder")}</span>
          <h3>Inzage in uw dossier</h3>
          <p>U heeft altijd het recht om uw zorgdossier in te zien of een kopie op te vragen. Mail hiervoor naar <a href="mailto:{MAIL}">{MAIL}</a> met uw naam, geboortedatum en uw verzoek.</p>
          <p>Wij reageren binnen uiterlijk 4 weken, zoals de privacywet (AVG) voorschrijft.</p>
        </article>
        <article class="info-card">
          <span class="dot">{icon("doc")}</span>
          <h3>Privacyverklaring</h3>
          <p>Wij gaan zorgvuldig om met uw persoonsgegevens. We gebruiken ze om u goede en veilige zorg te bieden en om u te informeren, en we beschermen ze tegen misbruik, verlies en onbevoegde toegang.</p>
          <p><a class="text-link" href="assets/docs/privacyverklaring.pdf">Lees de privacyverklaring (pdf) {icon("arrow")}</a></p>
        </article>
      </div>
    </div>
  </section>
""" + CTA + footer()

# ================================================================ Ambulante begeleiding
# Deze pagina spreekt de lezer aan met "je": ze is vooral bedoeld voor jongeren.
# Eigen, pakkender opmaak (donkere hero met foto, grote typografie) en bewust geen dakjes.
AB_QUESTIONS = [
    "Ben je de weg kwijt en weet je niet meer welke kant je op moet?",
    "Weet je niet meer hoe je je dagelijkse leven op gang krijgt?",
    "Zit je in een put en zie je het einde van de tunnel niet meer?",
    "Hebben blowen, alcohol of een andere verslaving invloed op je dagelijkse leven?",
]
AB_HELP = [
    ("shield", "Grip op verslaving", "Blowen, alcohol of een andere verslaving: we helpen je om er weer grip op te krijgen."),
    ("chat", "Mentale struggles", "Omgaan met stress, somberheid en alles wat je bezighoudt."),
    ("begeleiding", "Structuur in je dag", "Een vast ritme en overzicht, zodat je dag weer op gang komt."),
    ("check", "Je leven weer op de rit", "Afspraken, plannen en de dingen die geregeld moeten worden."),
]
AB_STEPS = """<ol class="steps" role="list">
        <li class="step">
          <span class="step__num">1</span>
          <div>
            <h3>Aanmelden</h3>
            <p>Meld je aan via het formulier of bel ons. Ook je huisarts of een andere hulpverlener kan je bij ons aanmelden.</p>
          </div>
        </li>
        <li class="step">
          <span class="step__num">2</span>
          <div>
            <h3>Kennismaken</h3>
            <p>We maken een afspraak en leren je kennen. Samen bespreken we wat er speelt en wat je nodig hebt.</p>
          </div>
        </li>
        <li class="step">
          <span class="step__num">3</span>
          <div>
            <h3>Aan de slag</h3>
            <p>We maken samen een plan dat bij jou past en starten met de begeleiding, in jouw tempo.</p>
          </div>
        </li>
      </ol>"""

SWOOSH = ('<svg class="swoosh__line" viewBox="0 0 220 14" aria-hidden="true">'
          '<path pathLength="1" d="M3 10c48-6 112-9 214-5"/></svg>')

AMBULANT = head(
    "Ambulante begeleiding | VertrouwThuis",
    "Ambulante begeleiding bij verslaving, blowen, alcohol en mentale struggles. Met ervaren begeleiders, hulp bij een Wlz-aanvraag en bij het vinden van een budgetbeheerder.",
    "ambulante-begeleiding",
) + header("ambulante-begeleiding.html") + f"""
  <section class="ab-hero" aria-labelledby="ab-titel">
    <div class="ab-hero__media">
      <img src="assets/img/hero-ambulant.webp" width="580" height="720" alt="Een jonge vrouw zit somber aan tafel met een joint in haar hand en een fles bier naast zich" fetchpriority="high">
    </div>
    <div class="wrap ab-hero__inner">
      <div class="ab-hero__text">
        <p class="eyebrow">Ambulante begeleiding</p>
        <h1 id="ab-titel">Je hoeft het niet <em>alleen</em> te doen.</h1>
        <p class="ab-hero__sub">Er is altijd een <span class="swoosh">weg vooruit{SWOOSH}</span>.</p>
        <div class="ab-hero__card">
          <span class="dot">{icon("chat")}</span>
          <div>
            <p class="ab-hero__card-title">Samen kijken we wat je nodig hebt</p>
            <p>Of het nu gaat om verslaving, mentale struggles of het weer op de rit krijgen van je dagelijkse leven.</p>
          </div>
        </div>
        <div class="btn-row">
          <a class="btn btn--primary" href="#aanmelden">Meld je aan {icon("arrow")}</a>
          <a class="btn btn--outline-light" href="tel:{TEL}">{icon("phone")}Bel {TEL_DISPLAY}</a>
        </div>
      </div>
    </div>
  </section>

  <section class="band" aria-labelledby="herken-titel">
    <div class="wrap ab-recognize">
      <div class="ab-recognize__head stack">
        <p class="eyebrow">Herken je dit?</p>
        <h2 id="herken-titel">Soms zie je even <em>geen uitweg</em> meer</h2>
        <p class="lead">Hulp vragen is lastig. Maar je hoeft het niet in je eentje op te lossen. Meld je aan voor ambulante begeleiding en we helpen je stap voor stap weer op weg.</p>
        <p><a class="btn btn--primary" href="#aanmelden">Meld je aan {icon("arrow")}</a></p>
      </div>
      <ol class="ab-questions" role="list">
{chr(10).join(f'        <li><span class="ab-questions__num">0{i}</span><p>{q}</p></li>' for i, q in enumerate(AB_QUESTIONS, 1))}
      </ol>
    </div>
  </section>

  <section class="band band--blush" aria-labelledby="wie-titel">
    <div class="wrap">
      <div class="ab-statement">
        <p class="eyebrow">Wie je helpen</p>
        <h2 id="wie-titel" class="ab-statement__text">Begeleiders die je <em>echt</em> begrijpen</h2>
        <p class="lead">Een aantal van onze begeleiders heeft zelf in een soortgelijke situatie gezeten. Zij weten hoe het voelt.</p>
      </div>
      <div class="ab-features">
        <article>
          <span class="dot">{icon("award")}</span>
          <h3>Ervaring met verslaving</h3>
          <p>We werken met zorgprofessionals die veel ervaring hebben met verslavingen. Zij hebben cliënten geholpen om van hun verslaving af te komen.</p>
        </article>
        <article>
          <span class="dot">{icon("chat")}</span>
          <h3>In jouw tempo</h3>
          <p>Samen kijken we wat je nodig hebt en wat je zelf wilt bereiken. We maken een plan dat bij je past.</p>
        </article>
        <article>
          <span class="dot">{icon("home-heart")}</span>
          <h3>In je eigen omgeving</h3>
          <p>Bij ambulante begeleiding komen we naar je toe, thuis of in je eigen omgeving. Zo werk je aan je doelen in je eigen leven.</p>
        </article>
      </div>
    </div>
  </section>

  <section class="band band--sage" aria-labelledby="hulp-titel">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Onze begeleiding</p>
        <h2 id="hulp-titel">Waar we je bij <em>helpen</em></h2>
      </div>
      <div class="ab-tiles">
{chr(10).join(f'''        <article class="ab-tile"><span class="dot">{icon(ic)}</span><div><h3>{t}</h3><p>{d}</p></div></article>''' for ic, t, d in AB_HELP)}
      </div>
    </div>
  </section>

  <section class="band" aria-label="Wlz-aanvraag en budgetbeheer">
    <div class="wrap ab-duo">
      <article class="ab-duo__card ab-duo__card--green" id="wlz">
        <span class="ab-badge">Wlz</span>
        <h2>Langdurige begeleiding via de Wlz</h2>
        <p>Heb je langdurig begeleiding nodig? Dan helpen we je bij het aanvragen van zorg vanuit de Wet langdurige zorg (Wlz). De aanvraag gaat via het CIZ. Wij ondersteunen je tijdens de hele aanvraag, zodat je er niet alleen voor staat.</p>
        <p>Daarna kunnen we je langdurig blijven begeleiden.</p>
      </article>
      <article class="ab-duo__card" id="budgetbeheer">
        <span class="ab-badge">€</span>
        <h2>Ook financieel weer vooruit</h2>
        <p>Geldzorgen maken alles zwaarder. Waar nodig helpen we je bij het zoeken naar een budgetbeheerder. Daar hebben we ervaring mee.</p>
        <p>Zo houd je overzicht en boek je ook financieel weer vooruitgang.</p>
      </article>
    </div>
  </section>

  <section class="band band--blush" aria-labelledby="start-titel">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Zo start je</p>
        <h2 id="start-titel">In 3 stappen naar <em>begeleiding</em></h2>
      </div>
      {AB_STEPS}
    </div>
  </section>

  <section class="band" id="aanmelden" aria-labelledby="aanmelden-titel">
    <div class="wrap split split--top">
      <div class="stack measure">
        <p class="eyebrow">Aanmelden</p>
        <h2 id="aanmelden-titel">Meld je aan of stel je <em>vraag</em></h2>
        <p class="lead">Laat je naam en telefoonnummer achter. We nemen zo snel mogelijk contact met je op. Liever eerst even bellen? Dat kan natuurlijk ook.</p>
        {contact_options(route=False)}
        <aside class="urgent" aria-label="Direct hulp nodig">
          {icon("alert")}
          <p><strong>Direct hulp nodig?</strong> Bel bij acuut gevaar 112. Denk je aan zelfmoord? Bel gratis en anoniem 113, dag en nacht, of chat via <a href="https://www.113.nl" rel="noopener">113.nl</a>.</p>
        </aside>
      </div>
      <div class="form-card">
        <form class="form" data-form="Aanmelding ambulante begeleiding" data-tone="je" novalidate>
          <div class="field"><label for="a-voor">Voor wie is de aanmelding?</label>
            <select id="a-voor" name="aanmelding_voor" required>
              <option value="">Maak een keuze</option>
              <option>Voor mezelf</option>
              <option>Voor iemand anders</option>
            </select>
          </div>
          <div class="field"><label for="a-naam">Je naam</label><input id="a-naam" name="naam" autocomplete="name" required></div>
          <div class="row-2">
            <div class="field"><label for="a-tel">Telefoonnummer</label><input id="a-tel" name="telefoon" type="tel" inputmode="tel" autocomplete="tel" required></div>
            <div class="field"><label for="a-mail">E-mailadres <span class="opt">(optioneel)</span></label><input id="a-mail" name="email" type="email" inputmode="email" autocomplete="email"></div>
          </div>
          <div class="field"><label for="a-vraag">Waar kunnen we je mee helpen? <span class="opt">(optioneel)</span></label><textarea id="a-vraag" name="vraag"></textarea></div>
          {form_tail("a", "Verstuur aanmelding", informal=True)}
        </form>
      </div>
    </div>
  </section>
""" + footer("#aanmelden")

# ================================================================ 404
NOTFOUND = head(
    "Pagina niet gevonden | VertrouwThuis",
    "Deze pagina bestaat niet (meer).",
    "404",
    """<meta name="robots" content="noindex">
<script>
  /* Oude adressen met hoofdletters (zoals /Diensten) doorsturen naar de nieuwe pagina */
  (function () {
    var p = location.pathname, l = p.toLowerCase();
    if (p !== l) location.replace(l + location.search + location.hash);
  })();
</script>
""",
) + header("") + f"""
  <section class="hero hero--plain hero--warm">
    <div class="wrap">
      <div class="stack measure">
        {eyebrow("Pagina niet gevonden")}
        <h1>Deze pagina bestaat niet (meer)</h1>
        <p class="lead">Misschien is de pagina verplaatst. Ga terug naar de homepage of neem contact met ons op.</p>
        <div class="btn-row"><a class="btn btn--primary" href="index.html">Naar de homepage</a><a class="btn btn--soft" href="tel:{TEL}">Bel {TEL_DISPLAY}</a></div>
      </div>
    </div>
  </section>
""" + footer()

for name, html in {
    "index.html": HOME,
    "diensten.html": DIENSTEN,
    "ambulante-begeleiding.html": AMBULANT,
    "about.html": OVER,
    "contact.html": CONTACT,
    "mijnvertrouwthuis.html": MIJN,
    "404.html": NOTFOUND,
}.items():
    (SITE / name).write_text(html, encoding="utf-8")

(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
urls = ["", "diensten", "ambulante-begeleiding", "about", "contact", "mijnvertrouwthuis"]
(SITE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}/{u}</loc></url>\n" for u in urls)
    + "</urlset>\n",
    encoding="utf-8",
)
print("klaar")
