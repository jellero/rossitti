"""Genera il sito statico Fratelli Rossitti in ../dist

Uso:
  python build.py            -> versione definitiva (immagini da /img/)
  python build.py --preview  -> anteprima (immagini caricate dal vecchio sito)
  python build.py --pages    -> anteprima per GitHub Pages, scritta nella root del repo
                                (percorsi sotto /rossitti/, noindex per non fare concorrenza al sito vero)

Tutti i dati ripetuti (contatti, menu, footer) stanno qui in alto:
cambiali una volta e rigenera.
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "dist"
PAGES_MODE = "--pages" in sys.argv
PREVIEW = "--preview" in sys.argv or PAGES_MODE
BASE = "/rossitti" if PAGES_MODE else ""   # sottocartella di jellero.github.io
if PAGES_MODE:
    DIST = ROOT.parent

SITE = "https://www.fratellirossitti.com"
BIZ = {
    "nome": "Fratelli Rossitti",
    "ragione": "ROSSITTI GIOBATTA f.lli snc di Rossitti Mauro & C.",
    "via": "Via Grialba, 39",
    "cap": "33028",
    "citta": "Tolmezzo",
    "prov": "UD",
    "tel": "0433 2650",
    "tel_href": "+3904332650",
    "tel2": "0433 467894",
    "email": "info@fratellirossitti.com",
    "piva": "00256490301",
    "facebook": "https://www.facebook.com/fratellirossitti/",
    "maps": "https://www.google.com/maps/search/?api=1&query=Fratelli+Rossitti+Via+Grialba+39+Tolmezzo",
}

# chiave -> percorso sul vecchio sito (sotto /sites/default/files/ salvo URL completo)
OLD = "https://www.fratellirossitti.com/sites/default/files/"
IMAGES = {
    "logo": "logo.png",
    "hero": "img-arredo/cucinallapiazzetta.jpg",
    "famiglia": "famiglia-rossitti.jpg",
    "arredo": "img-arredo/cucinallapiazzetta.jpg",
    "arredo2": "img-arredo/allapiazzetta1.jpg",
    "arredo3": "img-arredo/cucina-bianca.jpg",
    "boiserie": "img-arredo/boiserì.jpg",
    "restauro": "img-restauro/img-restauro1.jpg",
    "restauro2": "img-restauro/img-restauro2.jpg",
    "restauro3": "img-restauro/faserestauro2piccola.jpg",
    "liuteria": "img-liuteria/liuteriasx2.jpg",
    "violino": "img-liuteria/violinopremiato1.jpg",
    "violino2": "img-liuteria/lavorazioneviolino1.jpg",
    "ebanisteria": "img-ebanisteria/intarsio-1.jpg",
    "intaglio": "intaglionew1.jpg",
    "ultraleggero": "Ebanisteriamod1.jpg",
    "macchine": "slide-macchine1.jpg",
    "filiera": "accatastati-ridotta.jpg",
    "mani": "le mani.png",
    "microonde": "ridmicroondeportfolio (9)A.jpg",
    "ciart": "logo CIARTpiccolo.png",
    "veloxy": "https://www.fratellirossitti.com/Logo VELOXY®.png",
    "p_boiserie": "styles/portfolio/public/boiserì noce 4.jpg",
    "p_como": "styles/portfolio/public/comò ok_0.jpg",
    "p_cassettone": "styles/portfolio/public/cassettone-intarsiato.jpg",
    "p_liberty": "styles/portfolio/public/Credenza-liberty.jpg",
    "p_tabernacolo": "styles/portfolio/public/tabernacolo.jpg",
    "p_credenza": "styles/portfolio/public/credenza-noce-alzata.jpg",
    "p_cucina": "styles/portfolio/public/cucina A.jpg",
    "p_cassapanca": "styles/portfolio/public/cassapanca-intagliata.jpg",
    "p_libreria": "styles/portfolio/public/libreria-noce.jpg",
    "p_smussata": "styles/portfolio/public/credenza-smussata-intarsi.jpg",
    "p_abete": "styles/portfolio/public/credenza-abete.jpg",
    "p_cartellato": "styles/portfolio/public/cassettone-cartellato.jpg",
}


def img_ext(src):
    tail = src.rsplit(".", 1)[-1].lower()
    return "jpg" if tail == "jpeg" else tail


def img(key):
    src = IMAGES[key]
    if PREVIEW:
        return src if src.startswith("http") else OLD + src
    return f"/img/{key}.{img_ext(src)}"


NAV = [
    ("/antitarlo/", "Antitarlo"),
    ("/restauro/", "Restauro"),
    ("/arredamento-su-misura/", "Arredamento"),
    ("/liuteria/", "Liuteria"),
    ("/ebanisteria-intarsio/", "Ebanisteria"),
    ("/chi-siamo/", "Chi siamo"),
]


def head(title, desc, path, extra_ld=None):
    ld = [{
        "@context": "https://schema.org",
        "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
        "name": BIZ["nome"],
        "legalName": BIZ["ragione"],
        "url": SITE + "/",
        "telephone": BIZ["tel_href"],
        "email": BIZ["email"],
        "foundingDate": "1949",
        "vatID": "IT" + BIZ["piva"],
        "image": SITE + "/img/hero.jpg",
        "logo": SITE + "/img/logo.png",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": BIZ["via"],
            "postalCode": BIZ["cap"],
            "addressLocality": BIZ["citta"],
            "addressRegion": BIZ["prov"],
            "addressCountry": "IT",
        },
        "areaServed": ["Friuli Venezia Giulia", "Veneto"],
        "sameAs": [BIZ["facebook"]],
    }]
    if extra_ld:
        ld.append(extra_ld)
    ld_html = "\n".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld
    )
    return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{'<meta name="robots" content="noindex, nofollow">' if PAGES_MODE else ''}
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/img/hero.jpg">
<meta property="og:locale" content="it_IT">
<link rel="icon" href="/favicon.png">
<link rel="stylesheet" href="/style.css">
{ld_html}
<!-- Qui va lo snippet cookie di iubenda (già in uso sui vecchi siti) e, dopo, Google Analytics -->
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>"""


def header(path):
    links = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if path.startswith(href) else ""}>{label}</a>'
        for href, label in NAV
    )
    return f"""
<div class="topbar"><div class="wrap">
  <span>Maestri falegnami a Tolmezzo dal 1949 · Centro autorizzato C.I.A.R.T. per il Friuli Venezia Giulia</span>
  <span><a href="tel:{BIZ['tel_href']}">Tel. {BIZ['tel']}</a> · <a href="mailto:{BIZ['email']}">{BIZ['email']}</a></span>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="brand" href="/"><img src="{img('logo')}" alt="Fratelli Rossitti, maestri falegnami dal 1949" width="200" height="52"></a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="nav" id="nav" aria-label="Menu principale">
    {links}
    <a class="btn btn-primary" href="/contatti/">Chiedi un preventivo</a>
  </nav>
</div></header>
<main id="main">"""


def footer():
    return f"""
</main>
<footer class="site-footer"><div class="wrap">
  <div class="foot-grid">
    <div>
      <h3>Fratelli Rossitti</h3>
      <p>Tre generazioni di falegnami, restauratori e liutai in Carnia. Laboratorio e showroom a Tolmezzo, in località Pissebus.</p>
      <p>{BIZ['via']}<br>{BIZ['cap']} {BIZ['citta']} ({BIZ['prov']})<br><a href="{BIZ['maps']}" rel="noopener">Come arrivare</a></p>
    </div>
    <div>
      <h3>Antitarlo</h3>
      <ul>
        <li><a href="/antitarlo/microonde/">Microonde per mobili</a></li>
        <li><a href="/antitarlo/aerotermico-travi/">Aerotermico per travi</a></li>
        <li><a href="/antitarlo/anossia-veloxy/">Anossia VELOXY® per opere d'arte</a></li>
        <li><a href="/antitarlo/impregnazione/">Impregnazione preventiva</a></li>
      </ul>
    </div>
    <div>
      <h3>Laboratorio</h3>
      <ul>
        <li><a href="/restauro/">Restauro mobili antichi</a></li>
        <li><a href="/arredamento-su-misura/">Arredamento su misura</a></li>
        <li><a href="/liuteria/">Liuteria</a></li>
        <li><a href="/ebanisteria-intarsio/">Ebanisteria e intarsio</a></li>
        <li><a href="/portfolio/">Lavori realizzati</a></li>
      </ul>
    </div>
    <div>
      <h3>Contatti</h3>
      <ul>
        <li><a href="tel:{BIZ['tel_href']}">{BIZ['tel']}</a></li>
        <li><a href="tel:+390433467894">{BIZ['tel2']}</a></li>
        <li><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
        <li><a href="{BIZ['facebook']}" rel="noopener">Facebook</a></li>
      </ul>
    </div>
  </div>
  <div class="legal">
    <span>{BIZ['ragione']} · P.IVA {BIZ['piva']}</span>
    <span><a href="/privacy/">Privacy e cookie</a></span>
  </div>
</div></footer>
<div class="callbar"><a href="tel:{BIZ['tel_href']}">Chiama</a><a href="/contatti/">Preventivo</a></div>
<script>
document.querySelector('.nav-toggle').addEventListener('click', function () {{
  var n = document.getElementById('nav'), o = n.classList.toggle('open');
  this.setAttribute('aria-expanded', o);
}});
</script>
</body>
</html>
"""


def page_hero(eyebrow, title, lead, crumbs=None):
    c = ""
    if crumbs:
        c = '<div class="crumbs"><a href="/">Home</a> › ' + " › ".join(
            f'<a href="{h}">{t}</a>' if h else t for h, t in crumbs) + "</div>"
    return f"""
<div class="page-hero"><div class="wrap">
  {c}
  <span class="eyebrow">{eyebrow}</span>
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
</div></div>"""


def cta(title="Hai un lavoro in mente o un problema di tarli?",
        text="Raccontaci cosa devi trattare o realizzare: ti rispondiamo con una prima valutazione."):
    return f"""
<div class="cta"><div class="wrap">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="actions" style="margin:0">
    <a class="btn btn-primary" href="/contatti/">Chiedi un preventivo</a>
    <a class="btn btn-light" href="tel:{BIZ['tel_href']}">Chiama {BIZ['tel']}</a>
  </div>
</div></div>"""


TESTIMONIANZE = [
    ("Semplicemente innovativa ed efficace la tecnologia a microonde! Veloce e non invasiva, sana e risolutiva: mi ha permesso di rimettere al loro posto i vecchi mobili di famiglia a cui ero affezionato.", "Valentino"),
    ("Il pensiero di avere i tarli nelle travi dentro casa non mi concedeva sonni tranquilli. Fortunatamente la ditta Rossitti è riuscita a risolvere questo problema in modo veloce e pulito.", "Maria Bianca B."),
    ("Un grande risultato estetico, con la certezza di non portare dentro casa tarli o termiti, debellati in maniera definitiva dalle tavole usate per rivestire pareti e soffitti.", "Franco P."),
]


def testimonianze():
    q = "\n".join(f'<blockquote class="quote"><p>“{t}”</p><footer>{n}</footer></blockquote>' for t, n in TESTIMONIANZE)
    return f"""
<section><div class="wrap">
  <div class="section-head"><span class="eyebrow">Dicono di noi</span><h2>Cosa raccontano i clienti</h2></div>
  <div class="grid g3">{q}</div>
</div></section>"""


def faq_block(items):
    det = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items],
    }
    return f'<div class="faq">{det}</div>', ld


# ---------------------------------------------------------------- PAGINE

PAGES = {}


def page(path, title, desc, body, ld=None):
    PAGES[path] = head(title, desc, path, ld) + header(path) + body + footer()


# HOME --------------------------------------------------------------------
page("/", "Fratelli Rossitti | Falegnami, restauro e trattamenti antitarlo a Tolmezzo",
     "Maestri falegnami in Carnia dal 1949: trattamenti antitarlo ecologici per mobili, travi e opere d'arte, restauro di mobili antichi, arredamento su misura e liuteria. Tolmezzo (UD).",
     f"""
<section class="hero">
  <img class="hero-img" src="{img('hero')}" alt="" fetchpriority="high">
  <div class="wrap">
    <span class="eyebrow">Tolmezzo · Carnia · dal 1949</span>
    <h1>Il legno, curato da tre generazioni di falegnami</h1>
    <p class="lead">Liberiamo mobili, travi e opere d'arte dai tarli senza prodotti chimici. Restauriamo l'antico, costruiamo su misura, realizziamo violini.</p>
    <div class="actions">
      <a class="btn btn-primary" href="/antitarlo/">Ho un problema di tarli</a>
      <a class="btn btn-light" href="/chi-siamo/">Conosci il laboratorio</a>
    </div>
  </div>
</section>

<section class="paths"><div class="wrap grid g2">
  <div class="path urgent">
    <span class="tag">Trattamenti antitarlo</span>
    <h2>Tarli in casa? Li eliminiamo senza veleni</h2>
    <p>Siamo centro autorizzato C.I.A.R.T. dal 2007. Scegliamo la tecnologia in base a cosa va trattato:</p>
    <ul>
      <li><b>Mobili e oggetti</b>: camera a microonde in laboratorio</li>
      <li><b>Travi, tetti, scale, pavimenti</b>: sistema aerotermico direttamente da te</li>
      <li><b>Quadri, carta, tessuti, sculture</b>: anossia controllata VELOXY®</li>
    </ul>
    <a class="btn btn-primary" href="/antitarlo/">Scopri quale trattamento ti serve</a>
  </div>
  <div class="path craft">
    <span class="tag">Laboratorio</span>
    <h2>Falegnameria, restauro e liuteria</h2>
    <p>Dal mobile del Settecento alla cucina nuova in legno massiccio, lavoriamo le essenze della Carnia con le mani e con un pantografo a 5 assi.</p>
    <ul>
      <li><a href="/restauro/">Restauro di mobili antichi e arredi sacri</a></li>
      <li><a href="/arredamento-su-misura/">Arredamento su misura</a></li>
      <li><a href="/liuteria/">Costruzione e restauro di strumenti ad arco</a></li>
      <li><a href="/ebanisteria-intarsio/">Ebanisteria, intarsio e orologi in legno</a></li>
    </ul>
    <a class="btn btn-ghost" href="/portfolio/">Guarda i lavori</a>
  </div>
</div></section>

<section><div class="wrap split">
  <div>
    <span class="eyebrow">Antitarlo</span>
    <h2>Il trattamento giusto per ogni oggetto</h2>
    <p>I tarli non si vedono finché il danno non è fatto: forellini, polvere sotto i mobili, legno che si sbriciola. Il nostro lavoro parte sempre da una diagnosi, poi scegliamo la tecnologia più adatta e rilasciamo un certificato di garanzia personalizzato.</p>
    <ul class="checks">
      <li>Nessun prodotto chimico tossico</li>
      <li>Interventi in laboratorio o direttamente da te</li>
      <li>Restauro del pezzo dopo il trattamento, se serve</li>
      <li>Lavoriamo in tutto il Nord-Est</li>
    </ul>
    <div class="actions"><a class="btn btn-primary" href="/antitarlo/">Vedi i trattamenti</a></div>
  </div>
  <img src="{img('microonde')}" alt="Mobile antico pronto per il trattamento antitarlo a microonde" loading="lazy">
</div></section>

<section class="dark"><div class="wrap">
  <div class="split">
    <div>
      <span class="eyebrow">La nostra storia</span>
      <h2>Dal 1949 una famiglia di falegnami</h2>
      <p class="lead">Tutto è cominciato a Trava di Lauco, con un sincero amore per i legni della Carnia. La passione è passata alla seconda generazione e oggi continua nella terza.</p>
      <p>Il laboratorio e lo showroom sono a Tolmezzo, in località Pissebus. Insegniamo il mestiere nelle scuole friulane, tra cui l'ISIS di Tolmezzo, e lavoriamo con una filiera del legno locale e un impianto fotovoltaico.</p>
      <div class="actions"><a class="btn btn-light" href="/chi-siamo/">Leggi la nostra storia</a></div>
    </div>
    <img src="{img('famiglia')}" alt="La famiglia Rossitti nel laboratorio di Tolmezzo" loading="lazy">
  </div>
  <div class="facts">
    <div class="fact"><b>1949</b><span>anno di fondazione</span></div>
    <div class="fact"><b>3</b><span>generazioni in laboratorio</span></div>
    <div class="fact"><b>2007</b><span>centro autorizzato C.I.A.R.T.</span></div>
    <div class="fact"><b>5 assi</b><span>pantografo a controllo numerico</span></div>
  </div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Lavori realizzati</span><h2>Dal laboratorio</h2></div>
  <div class="gallery">
    <figure><img src="{img('p_como')}" alt="Comò a ribalta del XVIII secolo restaurato" loading="lazy"><figcaption>Comò a ribalta del XVIII secolo</figcaption></figure>
    <figure><img src="{img('p_cassettone')}" alt="Cassettone intarsiato" loading="lazy"><figcaption>Cassettone intarsiato</figcaption></figure>
    <figure><img src="{img('p_liberty')}" alt="Credenza liberty" loading="lazy"><figcaption>Credenza liberty</figcaption></figure>
    <figure><img src="{img('p_boiserie')}" alt="Boiserie in noce" loading="lazy"><figcaption>Boiserie in noce</figcaption></figure>
  </div>
  <div class="actions"><a class="btn btn-ghost" href="/portfolio/">Tutti i lavori</a></div>
</div></section>
{testimonianze()}
{cta()}
""")

# ANTITARLO HUB ---------------------------------------------------------
faq_antitarlo, faq_antitarlo_ld = faq_block([
    ("Come capisco se ho i tarli?",
     "I segnali tipici sono piccoli fori rotondi nel legno, polvere sottile (rosume) che cade dai fori o si accumula sotto il mobile, e parti che si sbriciolano al tatto. Fori senza polvere fresca possono essere un vecchio attacco ormai spento: per questo partiamo sempre da una diagnosi."),
    ("I trattamenti usano prodotti chimici?",
     "No. Microonde, aerotermico e anossia agiscono con calore o con l'assenza di ossigeno, senza insetticidi. L'impregnazione, quando serve, è una protezione preventiva applicata dopo la disinfestazione."),
    ("Devo portare io il mobile in laboratorio?",
     "Puoi portarlo tu oppure prenotare il ritiro. Travi, solai, scale, pavimenti e tutto ciò che non si può spostare lo trattiamo direttamente sul posto."),
    ("Il trattamento danneggia il legno o la vernice?",
     "Il trattamento è scelto proprio per non alterare il manufatto. Se il pezzo è già rovinato dai tarli, essendo restauratori possiamo consolidarlo e restaurarlo dopo la disinfestazione."),
    ("In che zona lavorate?",
     "Il laboratorio è a Tolmezzo (UD). Interveniamo in tutto il Friuli Venezia Giulia e nel Nord-Est: scrivici dove si trova il manufatto e ti diciamo come organizzarci."),
    ("Rilasciate una garanzia?",
     "Sì. Ogni intervento è accompagnato da un certificato di garanzia personalizzato che documenta il processo dall'inizio alla fine."),
])

page("/antitarlo/", "Trattamenti antitarlo ecologici in Friuli | Mobili, travi, opere d'arte | Fratelli Rossitti",
     "Disinfestazione dai tarli senza prodotti chimici: microonde per mobili, aerotermico per travi e tetti, anossia VELOXY® per opere d'arte. Centro C.I.A.R.T. a Tolmezzo, interventi in tutto il Nord-Est.",
     page_hero("Trattamenti antitarlo", "Eliminiamo i tarli senza prodotti chimici",
               "Siamo falegnami e restauratori: sappiamo cosa serve al legno per tornare sano e durare. Centro autorizzato C.I.A.R.T. per il Friuli Venezia Giulia dal 2007.",
               [(None, "Antitarlo")]) + f"""
<section><div class="wrap">
  <div class="section-head"><h2>Cosa devi trattare?</h2><p class="lead">Ogni tecnologia ha il suo campo. Ecco come scegliamo.</p></div>
  <div class="grid g3">
    <a class="card" href="/antitarlo/microonde/"><img src="{img('microonde')}" alt="Trattamento antitarlo a microonde su mobile antico" loading="lazy"><div class="card-body"><span class="tag">Mobili e oggetti</span><h3>Microonde</h3><p>Il sistema più rapido per liberare dai tarli mobili, cornici, sculture lignee e oggetti, in laboratorio.</p><span class="more">Come funziona →</span></div></a>
    <a class="card" href="/antitarlo/aerotermico-travi/"><img src="{img('macchine')}" alt="Impianto aerotermico per il trattamento delle travi" loading="lazy"><div class="card-body"><span class="tag">Travi e strutture</span><h3>Aerotermico</h3><p>Calore mirato per travi, tetti, solai, scale, pavimenti, pareti e arredi sacri. Direttamente sul posto.</p><span class="more">Come funziona →</span></div></a>
    <a class="card" href="/antitarlo/anossia-veloxy/"><img src="{img('restauro2')}" alt="Opere d'arte trattate in atmosfera controllata" loading="lazy"><div class="card-body"><span class="tag">Opere d'arte</span><h3>Anossia VELOXY®</h3><p>Ossigeno sotto lo 0,2%: per quadri, carta, tessuti, pelle e cuoio. Nessun calore, nessun residuo.</p><span class="more">Come funziona →</span></div></a>
  </div>
  <p style="margin-top:28px">Dopo la disinfestazione delle travi consigliamo l'<a href="/antitarlo/impregnazione/">impregnazione preventiva</a>, che protegge il legno da nuovi attacchi.</p>
</div></section>

<section class="alt"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Come lavoriamo</span><h2>Tre fasi, sempre</h2></div>
  <div class="steps">
    <div class="step"><h3>Diagnosi</h3><p>Analizziamo il manufatto e l'ambiente in cui si trova. Il degrado può dipendere dagli insetti, ma anche da umidità, disidratazione o funghi: il trattamento giusto parte da qui.</p></div>
    <div class="step"><h3>Intervento</h3><p>In laboratorio per ciò che si può spostare (puoi portarlo o prenotare il ritiro), sul posto per strutture e pezzi inamovibili.</p></div>
    <div class="step"><h3>Salvaguardia</h3><p>Certificato di garanzia personalizzato, consigli per evitare nuovi attacchi e, se serve, restauro del pezzo nel nostro laboratorio.</p></div>
  </div>
</div></section>

<section><div class="wrap split">
  <div>
    <span class="eyebrow">Perché noi</span>
    <h2>Disinfestatori che sono anche restauratori</h2>
    <ul class="checks">
      <li>Centro autorizzato C.I.A.R.T. (Centro Italiano Antitarlo) dal 2007</li>
      <li>Trattamenti senza pesticidi, sicuri per persone e ambiente</li>
      <li>Restauri eseguiti anche sotto il controllo delle Belle Arti</li>
      <li>Laboratorio di famiglia a Tolmezzo, interventi in tutto il Nord-Est</li>
    </ul>
    <div class="badge-row" style="margin-top:24px">
      <img src="{img('ciart')}" alt="Centro Italiano Antitarlo C.I.A.R.T." loading="lazy">
      <img src="{img('veloxy')}" alt="Sistema VELOXY®" loading="lazy">
    </div>
  </div>
  <img src="{img('restauro')}" alt="Mobile antico durante il restauro" loading="lazy">
</div></section>

<section class="alt"><div class="wrap narrow">
  <h2>Domande frequenti</h2>
  {faq_antitarlo}
</div></section>
{cta("Hai visto tarli o tracce sospette?", "Mandaci una foto dal modulo di contatto: ti diciamo come procedere.")}
""", faq_antitarlo_ld)

ANTI_CRUMB = ("/antitarlo/", "Antitarlo")

page("/antitarlo/microonde/", "Trattamento antitarlo a microonde per mobili | Fratelli Rossitti, Tolmezzo",
     "Disinfestazione dai tarli con microonde: rapida, senza prodotti chimici, sicura per mobili antichi, cornici, sculture e oggetti in legno. Laboratorio a Tolmezzo (UD), ritiro su richiesta.",
     page_hero("Antitarlo · Mobili e oggetti", "Antitarlo a microonde per mobili e oggetti in legno",
               "Il sistema più rapido ed efficace per liberare i mobili dai tarli, senza insetticidi e senza alterare il manufatto.",
               [ANTI_CRUMB, (None, "Microonde")]) + f"""
<section><div class="wrap split">
  <div>
    <h2>Come funziona</h2>
    <p>Il manufatto viene trattato nella nostra camera elettromagnetica. Le microonde riscaldano il legno in profondità fino a una temperatura letale per gli insetti xilofagi, in ogni fase della loro vita: uova, larve e adulti.</p>
    <p>Il legno resta integro nelle sue caratteristiche strutturali ed estetiche. La camera accoglie manufatti lignei e tessili di dimensioni e forme diverse.</p>
    <ul class="checks">
      <li>Nessun prodotto chimico, nessun odore</li>
      <li>Tempi rapidi e certi</li>
      <li>Certificato di garanzia personalizzato</li>
      <li>Restauro del pezzo dopo il trattamento, se necessario</li>
    </ul>
  </div>
  <img src="{img('microonde')}" alt="Mobile in trattamento nella camera a microonde" loading="lazy">
</div></section>
<section class="alt"><div class="wrap">
  <div class="section-head"><h2>Cosa possiamo trattare</h2></div>
  <div class="grid g4">
    <div><h3>Mobili antichi</h3><p>Comò, credenze, cassapanche, armadi, sedie.</p></div>
    <div><h3>Cornici e sculture</h3><p>Oggetti decorati, dorati e intagliati.</p></div>
    <div><h3>Oggetti in legno</h3><p>Strumenti, attrezzi, oggetti di famiglia.</p></div>
    <div><h3>Tessili</h3><p>Manufatti tessili che possono ospitare parassiti.</p></div>
  </div>
  <div class="note" style="margin-top:32px"><b>Travi o pavimenti?</b> Le strutture che non si possono spostare si trattano con il <a href="/antitarlo/aerotermico-travi/">sistema aerotermico</a>. Per quadri, carta e materiali delicati al calore c'è l'<a href="/antitarlo/anossia-veloxy/">anossia VELOXY®</a>.</div>
</div></section>
{cta("Hai un mobile con i tarli?", "Mandaci una foto: ti diamo una prima valutazione e ti diciamo se conviene il ritiro.")}
""")

page("/antitarlo/aerotermico-travi/", "Trattamento antitarlo per travi e tetti con sistema aerotermico | Fratelli Rossitti",
     "Disinfestazione dai tarli di travi, tetti, solai, scale e pavimenti con il sistema aerotermico brevettato, direttamente in casa e senza prodotti chimici. Friuli Venezia Giulia e Nord-Est.",
     page_hero("Antitarlo · Travi e strutture", "Tarli nelle travi? Trattamento aerotermico sul posto",
               "Il metodo brevettato per trattare le strutture in legno che non si possono spostare: travi, tetti, solai, ringhiere, scale, pavimenti, pareti e arredi sacri.",
               [ANTI_CRUMB, (None, "Aerotermico")]) + f"""
<section><div class="wrap split">
  <div>
    <h2>Come funziona</h2>
    <p>Portiamo l'impianto direttamente da te. Aria calda controllata viene indirizzata sulla struttura e il calore penetra nel legno fino a eliminare i tarli in tutte le fasi del loro ciclo vitale.</p>
    <p>Non si usano insetticidi e non serve isolare a lungo gli ambienti: meno disagi per te e la tua famiglia.</p>
    <ul class="checks">
      <li>Intervento in loco, senza smontare</li>
      <li>Metodo brevettato C.I.A.R.T.</li>
      <li>Nessun residuo chimico in casa</li>
      <li>Certificato di garanzia personalizzato</li>
    </ul>
  </div>
  <img src="{img('macchine')}" alt="Impianto aerotermico in funzione su una struttura in legno" loading="lazy">
</div></section>
<section class="alt"><div class="wrap narrow">
  <h2>E dopo? Proteggere le travi nel tempo</h2>
  <p>Una volta disinfestate, consigliamo di proteggere le travi con l'<a href="/antitarlo/impregnazione/">impregnazione tradizionale o forzata</a>: rende il legno inappetibile e previene nuovi attacchi. È una manutenzione preventiva, come si fa per il tetto o la caldaia.</p>
</div></section>
{cta("Senti scricchiolii o vedi polvere sotto le travi?", "Prenota un sopralluogo: valutiamo la struttura e ti proponiamo l'intervento.")}
""")

page("/antitarlo/anossia-veloxy/", "Disinfestazione anossica VELOXY® per opere d'arte | Fratelli Rossitti",
     "Anossia controllata VELOXY® (ossigeno sotto lo 0,2%) per eliminare i parassiti da quadri, carta, tessuti, pelle, cuoio e legno senza calore né sostanze chimiche. Usata da musei e restauratori.",
     page_hero("Antitarlo · Opere d'arte", "Anossia controllata VELOXY® per opere d'arte e materiali delicati",
               "Togliamo l'ossigeno, non aggiungiamo nulla: gli insetti muoiono, l'opera resta intatta.",
               [ANTI_CRUMB, (None, "Anossia VELOXY®")]) + f"""
<section><div class="wrap split">
  <div>
    <h2>Come funziona</h2>
    <p>L'opera viene chiusa in un ambiente sigillato dove l'ossigeno viene abbassato sotto lo <b>0,2%</b>. In queste condizioni i parassiti non sopravvivono, in nessuno stadio vitale.</p>
    <p>Non si usano calore né sostanze chimiche: per questo è il metodo adottato da musei e laboratori di restauro di tutto il mondo per i materiali più delicati.</p>
    <ul class="checks">
      <li>Legno dipinto e dorato, sculture</li>
      <li>Carta, libri, documenti</li>
      <li>Tessuti, arazzi, costumi</li>
      <li>Pelle e cuoio</li>
    </ul>
  </div>
  <img src="{img('restauro2')}" alt="Opera trattata in atmosfera controllata" loading="lazy">
</div></section>
<section class="alt"><div class="wrap narrow">
  <div class="badge-row"><img src="{img('veloxy')}" alt="Sistema VELOXY®" loading="lazy"></div>
  <p style="margin-top:20px">Lavoriamo per privati, parrocchie, collezionisti ed enti. Per beni tutelati coordiniamo l'intervento con la Soprintendenza.</p>
</div></section>
{cta("Hai un'opera da proteggere?", "Descrivici materiale e dimensioni: ti diciamo se l'anossia è il trattamento giusto.")}
""")

page("/antitarlo/impregnazione/", "Impregnazione antitarlo preventiva per travi | Fratelli Rossitti",
     "Impregnazione tradizionale e forzata per proteggere travi e strutture in legno da nuovi attacchi di tarli dopo la disinfestazione. Manutenzione preventiva in Friuli Venezia Giulia.",
     page_hero("Antitarlo · Prevenzione", "Impregnazione tradizionale e forzata",
               "La protezione che rende il legno inappetibile agli insetti e lo difende da nuovi attacchi.",
               [ANTI_CRUMB, (None, "Impregnazione")]) + f"""
<section><div class="wrap narrow">
  <h2>Perché farla</h2>
  <p>La disinfestazione elimina gli insetti presenti, ma non impedisce che ne arrivino di nuovi. L'impregnazione applica prodotti protettivi specifici che creano una barriera attiva, senza alterare la struttura e l'aspetto del legno.</p>
  <p>La consigliamo soprattutto dopo il trattamento <a href="/antitarlo/aerotermico-travi/">aerotermico delle travi</a>, come manutenzione ordinaria preventiva per tutelare nel tempo le travature di casa.</p>
  <h3>Tradizionale o forzata?</h3>
  <p>Con l'impregnazione tradizionale il prodotto viene applicato sulla superficie; con quella forzata viene spinto in profondità nel legno. Scegliamo dopo il sopralluogo, in base allo stato della struttura.</p>
</div></section>
{cta()}
""")

# RESTAURO ----------------------------------------------------------------
page("/restauro/", "Restauro mobili antichi e arredi sacri in Friuli | Fratelli Rossitti, Tolmezzo",
     "Restauro conservativo di mobili antichi, altari e arredi sacri, anche sotto il controllo della Soprintendenza. Disinfestazione dai tarli inclusa. Laboratorio a Tolmezzo (UD).",
     page_hero("Restauro", "Restauro di mobili antichi e arredi sacri",
               "Prendersi cura di un mobile antico significa conoscerne il valore storico ed emozionale, e conservarne l'estetica e la funzione.",
               [(None, "Restauro")]) + f"""
<section><div class="wrap split">
  <div>
    <h2>Restauro conservativo</h2>
    <p>Il restauro dei beni lignei si rende necessario quando il bene si degrada per cause interne al materiale o esterne. Prima fra tutte la causa biotica degli insetti xilofagi, ma anche cause fisiche come la disidratazione o vegetali come le parassitosi fungine.</p>
    <p>Per questo un restauro conservativo considera anche l'ambiente in cui il mobile vive, perché la sua vita si prolunghi davvero.</p>
    <p>Nella verniciatura l'obiettivo non è coprire, ma valorizzare: l'occhio del restauratore conta quanto la mano.</p>
  </div>
  <img src="{img('restauro')}" alt="Restauro di un mobile antico nel laboratorio Rossitti" loading="lazy">
</div></section>
<section class="alt"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Casi</span><h2>Alcuni interventi</h2></div>
  <div class="grid g2">
    <div class="card"><div class="card-body"><span class="tag">Restauro conservativo</span><h3>Battistero ligneo, chiesa di Castoia (Socchieve)</h3><p>Il battistero era fortemente degradato da umidità e tarli: perdeva piallacci e intarsi e stava cedendo su se stesso. Il restauro, sotto il controllo delle Belle Arti di Udine, ha salvato quanto più materiale originale possibile. Il fonte battesimale del XIX secolo è di nuovo esposto accanto al portone principale.</p></div></div>
    <div class="card"><div class="card-body"><span class="tag">Restauro e ricostruzione</span><h3>Altare laterale, chiesa di Stolvizza</h3><p>Molti pezzi erano compromessi o mancanti. Dopo la disinfestazione a microonde abbiamo ricostruito le parti mancanti con cura filologica, ripristinato la solidità della struttura, aggiunto una base con due scalini e riverniciato con colori d'epoca.</p></div></div>
  </div>
  <p style="margin-top:28px">Per gli interventi di decorazione e restauro artistico collaboriamo con <i>Il Vento e il Sole</i> di dr. Francesca Comello, Tarvisio (UD).</p>
</div></section>
<section><div class="wrap">
  <div class="gallery">
    <figure><img src="{img('p_como')}" alt="Comò a ribalta del XVIII secolo" loading="lazy"><figcaption>Comò a ribalta, XVIII secolo</figcaption></figure>
    <figure><img src="{img('p_tabernacolo')}" alt="Tabernacolo restaurato" loading="lazy"><figcaption>Tabernacolo</figcaption></figure>
    <figure><img src="{img('p_cassapanca')}" alt="Cassapanca intagliata" loading="lazy"><figcaption>Cassapanca intagliata</figcaption></figure>
    <figure><img src="{img('restauro3')}" alt="Fase di restauro" loading="lazy"><figcaption>Fase di restauro</figcaption></figure>
  </div>
</div></section>
{cta("Hai un mobile antico da recuperare?", "Mandaci qualche foto: ti diamo una prima idea dell'intervento.")}
""")

# ARREDAMENTO -------------------------------------------------------------
page("/arredamento-su-misura/", "Arredamento su misura in legno massiccio | Falegnameria Fratelli Rossitti, Tolmezzo",
     "Cucine, boiserie, librerie e arredi completi su misura in legno massiccio, tradizionali o di design. Falegnameria artigiana a Tolmezzo (UD) con essenze della filiera locale.",
     page_hero("Arredamento", "Arredamento su misura in legno massiccio",
               "Mobili fatti con la stessa passione con cui li accoglierete in casa: su misura, curati nel particolare, pensati per durare molto, molto tempo.",
               [(None, "Arredamento su misura")]) + f"""
<section><div class="wrap split">
  <div>
    <h2>L'arredo nasce nel suo ambiente</h2>
    <p>Il mobile, che sia minimalista o rassicurante come nello stile tradizionale, diventa parte del luogo in cui vive. Progettiamo cucine, boiserie, librerie, camere e arredi completi per case, B&amp;B e locali.</p>
    <p>Usiamo le essenze della filiera locale e, quando il progetto lo chiede, legno antico di recupero. Il pantografo a 5 assi traduce in realtà i progetti tridimensionali di architetti e designer; il tornio realizza dal piede del tavolo alla colonna.</p>
    <p>La tecnologia aiuta, ma la perfezione nel particolare viene ancora dalle mani e dall'esperienza.</p>
  </div>
  <img src="{img('arredo')}" alt="Cucina su misura realizzata per il B&amp;B Alla Piazzetta" loading="lazy">
</div></section>
<section class="alt"><div class="wrap">
  <div class="grid g3">
    <div class="card"><img src="{img('arredo2')}" alt="Arredamento completo in legno antico recuperato" loading="lazy"><div class="card-body"><span class="tag">Su misura</span><h3>Arredamento completo</h3><p>Progetto e realizzazione per l'intero ambiente.</p></div></div>
    <div class="card"><img src="{img('p_credenza')}" alt="Credenza tradizionale in noce" loading="lazy"><div class="card-body"><span class="tag">Tradizione</span><h3>Mobile tradizionale</h3><p>Le forme della Carnia, in legno massiccio.</p></div></div>
    <div class="card"><img src="{img('arredo3')}" alt="Cucina moderna bianca" loading="lazy"><div class="card-body"><span class="tag">Design</span><h3>Mobile di design</h3><p>Linee contemporanee, lavorazione artigiana.</p></div></div>
  </div>
</div></section>
{cta("Stai progettando una casa o un locale?", "Raccontaci il progetto, anche solo con uno schizzo e qualche misura.")}
""")

# LIUTERIA ----------------------------------------------------------------
page("/liuteria/", "Liuteria in Carnia: costruzione e restauro di violini | Fratelli Rossitti",
     "Costruzione e restauro di strumenti ad arco con abete di risonanza della Carnia. Semilavorati per liutai e digitalizzazione 2D/3D di strumenti antichi. Tolmezzo (UD).",
     page_hero("Liuteria", "Costruzione e restauro di strumenti ad arco",
               "La liuteria è il culmine del mestiere di falegname. Da noi è iniziata con Giuseppe Rossitti e continua con il figlio Gilberto.",
               [(None, "Liuteria")]) + f"""
<section><div class="wrap split">
  <div>
    <h2>L'abete di risonanza della Carnia</h2>
    <p>Giuseppe Rossitti, profondo conoscitore delle specie legnose e del valore sociale e culturale della musica, si è fatto conoscere in Italia e all'estero per i suoi violini. Uno è stato selezionato al Concorso internazionale Stradivari del 1991.</p>
    <p>Oggi Gilberto crea e restaura strumenti ad arco usando anche l'abete di risonanza delle foreste dell'Alta Carnia.</p>
  </div>
  <img src="{img('liuteria')}" alt="Liutaio al lavoro su un violino" loading="lazy">
</div></section>
<section class="alt"><div class="wrap grid g2">
  <div><h3>Semilavorati per liutai</h3><p>Con il pantografo a 5 assi produciamo fondi e piani armonici in abete certificato della Carnia e della Val Canale.</p></div>
  <div><h3>Digitalizzazione 2D/3D</h3><p>Dal 2025 la misurazione digitale ci permette di riprodurre fedelmente strumenti musicali e digitalizzarne le sagome, per salvaguardare il patrimonio degli strumenti antichi.</p></div>
</div></section>
<section><div class="wrap">
  <div class="gallery">
    <figure><img src="{img('violino')}" alt="Violino selezionato al concorso internazionale Stradivari 1991" loading="lazy"><figcaption>Violino selezionato al Concorso Stradivari 1991</figcaption></figure>
    <figure><img src="{img('violino2')}" alt="Fase di lavorazione di un violino" loading="lazy"><figcaption>Fasi di lavorazione</figcaption></figure>
  </div>
</div></section>
{cta("Uno strumento da costruire o restaurare?", "Scrivici con qualche dettaglio sullo strumento.")}
""")

# EBANISTERIA -------------------------------------------------------------
page("/ebanisteria-intarsio/", "Ebanisteria, intarsio e intaglio | Fratelli Rossitti, Tolmezzo",
     "Intarsio, intaglio, mobili ultraleggeri e orologi in legno con meccanica a scappamento ispirata ai disegni di Leonardo. Ebanisteria artigiana in Carnia.",
     page_hero("Ebanisteria", "Ebanisteria, intarsio e orologi in legno",
               "Le arti antiche dell'intarsio e dell'intaglio, e una ricerca continua su cosa il legno può ancora diventare.",
               [(None, "Ebanisteria")]) + f"""
<section><div class="wrap split">
  <div>
    <h2>Intarsio e intaglio</h2>
    <p>Nell'ebanisteria la preziosità delle essenze arricchisce la decorazione. Intarsio e intaglio sono ancora oggi sinonimo di precisione e accuratezza: le stesse qualità che abbiamo messo negli orologi con meccanica a scappamento, basati sui disegni di Leonardo da Vinci.</p>
  </div>
  <img src="{img('ebanisteria')}" alt="Esempio di intarsio in legno" loading="lazy">
</div></section>
<section class="alt"><div class="wrap split rev">
  <div>
    <h2>Il mobile ultraleggero</h2>
    <p>Come creare mobili che pesano come una piuma ma resistono come il massello? Partendo da un'anima in polistirolo, abbiamo “cucito” un sottile vestito di legno seguendo ogni forma, ai limiti della curvatura del materiale.</p>
    <p>Con affermati designer sono nati un comò dell'Ottocento rielaborato in chiave moderna, una panca ergonomica, un tavolo basso portariviste e uno specchio ispirato alla liuteria. Leggeri, naturalmente.</p>
  </div>
  <img src="{img('ultraleggero')}" alt="Mobile ultraleggero rivestito in legno" loading="lazy">
</div></section>
<section><div class="wrap">
  <div class="gallery">
    <figure><img src="{img('intaglio')}" alt="Esempio di intaglio" loading="lazy"><figcaption>Intaglio</figcaption></figure>
    <figure><img src="{img('p_cassettone')}" alt="Cassettone intarsiato" loading="lazy"><figcaption>Cassettone intarsiato</figcaption></figure>
    <figure><img src="{img('p_smussata')}" alt="Credenza smussata in noce con intarsi" loading="lazy"><figcaption>Credenza in noce con intarsi</figcaption></figure>
  </div>
</div></section>
{cta()}
""")

# PORTFOLIO ---------------------------------------------------------------
LAVORI = [
    ("p_como", "Comò a ribalta del XVIII secolo"), ("p_cassettone", "Cassettone intarsiato"),
    ("p_cartellato", "Cassettone cartellato in noce"), ("p_cassapanca", "Cassapanca intagliata"),
    ("p_tabernacolo", "Tabernacolo"), ("p_smussata", "Credenza smussata in noce con intarsi"),
    ("p_liberty", "Credenza liberty"), ("p_libreria", "Libreria in noce con alzata"),
    ("p_credenza", "Credenza in noce con alzata"), ("p_abete", "Credenza smussata in abete"),
    ("p_cucina", "Cucina laccata e rovere naturale"), ("p_boiserie", "Boiserie in noce"),
]
gal = "\n".join(f'<figure><img src="{img(k)}" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for k, t in LAVORI)
page("/portfolio/", "Lavori realizzati: restauri e mobili su misura | Fratelli Rossitti",
     "Una selezione di restauri di mobili antichi, arredi sacri e mobili su misura realizzati nel laboratorio Fratelli Rossitti a Tolmezzo.",
     page_hero("Portfolio", "Lavori realizzati", "Una selezione di restauri e arredi usciti dal nostro laboratorio.", [(None, "Portfolio")]) + f"""
<section><div class="wrap"><div class="gallery">{gal}</div></div></section>
{cta()}
""")

# CHI SIAMO ---------------------------------------------------------------
page("/chi-siamo/", "Chi siamo: la famiglia Rossitti, falegnami dal 1949 | Tolmezzo",
     "Tre generazioni di falegnami, restauratori e liutai a Tolmezzo. La storia della famiglia Rossitti, il laboratorio, la filiera del legno e la stampa che ha parlato di noi.",
     page_hero("Chi siamo", "Fratelli, figli e nipoti: una famiglia di falegnami",
               "Da oltre settant'anni costruiamo arredi su misura, restauriamo mobili di valore, creiamo strumenti musicali e, da qualche anno, orologi in legno.",
               [(None, "Chi siamo")]) + f"""
<section><div class="wrap split">
  <div>
    <h2>La nostra storia</h2>
    <ol class="timeline">
      <li><b>1949</b>Nasce la falegnameria a Trava di Lauco, con un amore sincero per i legni della Carnia.</li>
      <li><b>Seconda generazione</b>La passione passa ai figli. Giuseppe porta in azienda la liuteria.</li>
      <li><b>1991</b>Un violino Rossitti è selezionato al Concorso internazionale Stradivari.</li>
      <li><b>2007</b>Diventiamo centro autorizzato C.I.A.R.T. per i trattamenti antitarlo.</li>
      <li><b>Oggi</b>La terza generazione lavora nel nuovo laboratorio e showroom di Tolmezzo, località Pissebus.</li>
    </ol>
  </div>
  <img src="{img('famiglia')}" alt="La famiglia Rossitti" loading="lazy">
</div></section>
<section class="alt"><div class="wrap grid g3">
  <div class="card"><img src="{img('mani')}" alt="Mani di falegname al lavoro" loading="lazy"><div class="card-body"><h3>Le mani</h3><p>Lavorare il legno coinvolge tutti i sensi: il tatto per le superfici, la vista per le proporzioni, l'udito per il rumore che a volte diventa musica. Le mani sono il luogo dove mente e materia si incontrano.</p></div></div>
  <div class="card"><img src="{img('macchine')}" alt="Macchinari del laboratorio" loading="lazy"><div class="card-body"><h3>Le macchine</h3><p>Pantografo a 5 assi a controllo numerico, tornio e camera elettromagnetica per i trattamenti antitarlo: la tecnologia al servizio del mestiere.</p></div></div>
  <div class="card"><img src="{img('filiera')}" alt="Legname accatastato della filiera locale" loading="lazy"><div class="card-body"><h3>La filiera del legno</h3><p>Lavoriamo con una filiera locale insieme alle aziende con cui collaboriamo. Un impianto fotovoltaico da circa 40 kW e il recupero della segatura in tronchetti riducono la nostra impronta ecologica.</p></div></div>
</div></section>
<section><div class="wrap narrow">
  <h2>Insegnare il mestiere</h2>
  <p>Crediamo nella tradizione della falegnameria e nella formazione moderna, e portiamo entrambe nelle scuole friulane in cui insegniamo o abbiamo insegnato, tra cui l'Istituto professionale ISIS di Tolmezzo.</p>
  <h2 style="margin-top:1.4em">Dicono di noi</h2>
  <ul>
    <li>“Il futuro della tradizione”, Corriere della Sera</li>
    <li>Vienicarnia.com</li>
    <li>Carniarmonie</li>
    <li>Materiis: esperienze artistiche dell'artigianato locale in Carnia</li>
    <li>Gli alberi che suonano</li>
    <li>38ª Rassegna artigianale e artistica della Carnia</li>
  </ul>
  <h2 style="margin-top:1.4em">Le reti di cui facciamo parte</h2>
  <p><b>Asquadra</b>, network di imprese artigiane per la progettazione e realizzazione di arredi, e <b>Terra di Valori</b>, rete nata nel 2016 per far crescere le aziende e il territorio in cui vivono.</p>
</div></section>
{testimonianze()}
{cta()}
""")

# CONTATTI ----------------------------------------------------------------
page("/contatti/", "Contatti e preventivi | Fratelli Rossitti, Tolmezzo (UD)",
     "Chiedi un preventivo per trattamenti antitarlo, restauro o arredamento su misura. Fratelli Rossitti, Via Grialba 39, Tolmezzo (UD). Tel. 0433 2650.",
     page_hero("Contatti", "Chiedi un preventivo",
               "Raccontaci cosa devi trattare o realizzare. Con qualche foto possiamo già darti una prima valutazione.",
               [(None, "Contatti")]) + f"""
<section><div class="wrap split" style="align-items:start">
  <form class="form" action="/invia.php" method="post" enctype="multipart/form-data">
    <div class="row">
      <div class="field"><label for="nome">Nome e cognome</label><input id="nome" name="nome" required autocomplete="name"></div>
      <div class="field"><label for="tel">Telefono</label><input id="tel" name="telefono" type="tel" autocomplete="tel"></div>
    </div>
    <div class="row">
      <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email"></div>
      <div class="field"><label for="comune">Dove si trova il manufatto?</label><input id="comune" name="comune" placeholder="Comune"></div>
    </div>
    <div class="field"><label for="tipo">Di cosa hai bisogno?</label>
      <select id="tipo" name="tipo">
        <option>Antitarlo: mobile o oggetto</option>
        <option>Antitarlo: travi, tetto, pavimento</option>
        <option>Antitarlo: quadro, carta, tessuto, opera d'arte</option>
        <option>Restauro di un mobile</option>
        <option>Arredamento su misura</option>
        <option>Liuteria</option>
        <option>Altro</option>
      </select>
    </div>
    <div class="field"><label for="msg">Descrivi il lavoro</label><textarea id="msg" name="messaggio" required placeholder="Es. comò dell'Ottocento con fori e polvere sotto i cassetti, circa 120 × 60 cm"></textarea></div>
    <div class="field"><label for="foto">Foto (facoltative)</label><input id="foto" name="foto[]" type="file" accept="image/*" multiple><div class="hint">Fino a 5 immagini, massimo 8 MB in totale.</div></div>
    <div class="hp" aria-hidden="true"><label>Lascia vuoto<input name="sito" tabindex="-1" autocomplete="off"></label></div>
    <div class="field"><label class="consent"><input type="checkbox" name="privacy" required> Ho letto l'<a href="/privacy/">informativa privacy</a> e acconsento al trattamento dei dati per ricevere una risposta.</label></div>
    <button class="btn btn-primary" type="submit">Invia la richiesta</button>
  </form>
  <div>
    <ul class="contact-list">
      <li><b>Telefono</b><a href="tel:{BIZ['tel_href']}">{BIZ['tel']}</a> · <a href="tel:+390433467894">{BIZ['tel2']}</a></li>
      <li><b>Email</b><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
      <li><b>Laboratorio e showroom</b>{BIZ['via']}, {BIZ['cap']} {BIZ['citta']} ({BIZ['prov']})<br><a href="{BIZ['maps']}" rel="noopener" style="font-size:1rem">Apri in Google Maps →</a></li>
    </ul>
    <div class="note" style="margin-top:28px">
      <b>Interventi in tutto il Nord-Est.</b> Mobili e oggetti puoi portarli in laboratorio o prenotare il ritiro; travi e strutture le trattiamo sul posto.
    </div>
  </div>
</div></section>
""")

page("/grazie/", "Richiesta inviata | Fratelli Rossitti", "Grazie per averci scritto.",
     page_hero("Grazie", "Richiesta inviata", "Ti risponderemo il prima possibile. Se è urgente, chiamaci allo " + BIZ["tel"] + ".") +
     '<section><div class="wrap"><a class="btn btn-ghost" href="/">Torna alla home</a></div></section>')

page("/privacy/", "Privacy e cookie | Fratelli Rossitti", "Informativa privacy e cookie del sito Fratelli Rossitti.",
     page_hero("Informativa", "Privacy e cookie", "") + """
<section><div class="wrap narrow">
  <p><!-- Incollare qui il link/embed dell'informativa iubenda già usata dai vecchi siti --></p>
  <p>Titolare del trattamento: ROSSITTI GIOBATTA f.lli snc, Via Grialba 39, 33028 Tolmezzo (UD), info@fratellirossitti.com.</p>
</div></section>""")

page("/404.html", "Pagina non trovata | Fratelli Rossitti", "Pagina non trovata.",
     page_hero("Errore 404", "Questa pagina non esiste più",
               "Il sito è stato rinnovato. Prova dal menu o parti da una di queste pagine.") + """
<section><div class="wrap actions"><a class="btn btn-primary" href="/antitarlo/">Trattamenti antitarlo</a><a class="btn btn-ghost" href="/restauro/">Restauro</a><a class="btn btn-ghost" href="/">Home</a></div></section>""")


# ---------------------------------------------------------------- SCRITTURA

def rebase(html):
    """Su GitHub Pages il sito sta in /rossitti/: prefissa i percorsi assoluti."""
    if not BASE:
        return html
    for attr in ('href="/', 'src="/', 'action="/'):
        html = html.replace(attr, attr[:-1] + BASE + "/")
    return html


def out_path(path):
    if path.endswith(".html"):
        return DIST / path.lstrip("/")
    return DIST / path.lstrip("/") / "index.html"


def write_pages():
    """Scrive l'anteprima nella root del repo senza toccare src/ e gli altri file."""
    for path, html in PAGES.items():
        out = out_path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(rebase(html), encoding="utf-8")
    shutil.copy(ROOT / "style.css", DIST / "style.css")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    print(f"{len(PAGES)} pagine scritte nella root del repo (GitHub Pages)")


def write():
    if PAGES_MODE:
        return write_pages()
    DIST.mkdir(parents=True, exist_ok=True)
    for x in DIST.iterdir():  # svuota senza cancellare la cartella
        shutil.rmtree(x) if x.is_dir() else x.unlink()
    for path, html in PAGES.items():
        out = out_path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
    for f in ["style.css", "invia.php", ".htaccess", "robots.txt"]:
        if (ROOT / f).exists():
            shutil.copy(ROOT / f, DIST / f)
    if (ROOT / "img").exists():
        shutil.copytree(ROOT / "img", DIST / "img")
    urls = [p for p in PAGES if not p.endswith(".html") and p not in ("/grazie/", "/privacy/")]
    sm = "\n".join(f"  <url><loc>{SITE}{u}</loc></url>" for u in urls)
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n',
        encoding="utf-8")
    print(f"{len(PAGES)} pagine scritte in {DIST} ({'anteprima' if PREVIEW else 'definitivo'})")


if __name__ == "__main__":
    write()
