"""Genera il sito statico Fratelli Rossitti.

Uso:
  python build.py            -> versione definitiva in ../dist (immagini da /img/)
  python build.py --preview  -> anteprima in ../dist (immagini caricate dal vecchio sito)
  python build.py --pages    -> anteprima per GitHub Pages, scritta nella root del repo
                                (percorsi sotto /rossitti/, noindex per non fare concorrenza al sito vero)

Testi lunghi e liste (portfolio, notizie, storia...) stanno in content.py.
"""
import json
import re
import shutil
import sys
import unicodedata
import urllib.parse
from datetime import date
from html import escape
from pathlib import Path

from content import (ATTESTATI, CATEGORIE, ESSENZE, NOTIZIE, PORTFOLIO, STORIA,
                     TIPI_NOTIZIA, ZONE)

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "dist"
PAGES_MODE = "--pages" in sys.argv
PREVIEW = "--preview" in sys.argv or PAGES_MODE
BASE = "/rossitti" if PAGES_MODE else ""
if PAGES_MODE:
    DIST = ROOT.parent

SITE = "https://www.fratellirossitti.com"
BIZ = {
    "nome": "Fratelli Rossitti",
    "ragione": "ROSSITTI GIOBATTA f.lli snc di Rossitti Mauro & C.",
    "via": "Via Grialba, 39", "cap": "33028", "citta": "Tolmezzo", "prov": "UD",
    "tel": "0433 2650", "tel_href": "+3904332650",
    "tel2": "0433 467894", "tel2_href": "+390433467894",
    "email": "info@fratellirossitti.com", "piva": "00256490301",
    "facebook": "https://www.facebook.com/fratellirossitti/",
    "maps": "https://www.google.com/maps/search/?api=1&query=Fratelli+Rossitti+Via+Grialba+39+Tolmezzo",
}

# ------------------------------------------------------------------ IMMAGINI
OLD = "https://www.fratellirossitti.com/sites/default/files/"
USED = {}  # percorso vecchio -> nome locale


def local_name(path):
    stem, _, ext = path.rpartition(".")
    stem = unicodedata.normalize("NFKD", stem).encode("ascii", "ignore").decode()
    stem = re.sub(r"[^a-zA-Z0-9]+", "-", stem).strip("-").lower()
    ext = ext.lower().replace("jpeg", "jpg")
    return f"{stem}.{ext}"


def img(path):
    """URL dell'immagine: vecchio sito in anteprima, /img/ in produzione."""
    if path.startswith("http"):
        return path
    USED[path] = local_name(path)
    if PREVIEW:
        return OLD + urllib.parse.quote(path)
    return f"/img/{USED[path]}"


LOGO = "logo.png"
VELOXY = "https://www.fratellirossitti.com/Logo%20VELOXY%C2%AE.png"
if not PREVIEW:
    VELOXY = "/img/logo-veloxy.png"  # scaricato da scarica_immagini.py

# ------------------------------------------------------------------ MENU
NAV = [
    ("/antitarlo/", "Antitarlo"),
    ("/restauro/", "Restauro"),
    ("/arredamento-su-misura/", "Arredamento"),
    ("/liuteria/", "Liuteria"),
    ("/portfolio/", "Lavori"),
    ("/chi-siamo/", "La famiglia"),
    ("/notizie/", "Notizie"),
]

FONTS = "https://fonts.bunny.net/css?family=fraunces:300,300i,400,400i,500|source-sans-3:400,600,700&display=swap"


def head(title, desc, path, ld=None, og_img=None):
    blocks = [{
        "@context": "https://schema.org",
        "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
        "name": BIZ["nome"], "legalName": BIZ["ragione"], "url": SITE + "/",
        "telephone": BIZ["tel_href"], "email": BIZ["email"], "foundingDate": "1949",
        "vatID": "IT" + BIZ["piva"], "logo": SITE + "/img/logo.png",
        "address": {"@type": "PostalAddress", "streetAddress": BIZ["via"], "postalCode": BIZ["cap"],
                    "addressLocality": BIZ["citta"], "addressRegion": BIZ["prov"], "addressCountry": "IT"},
        "areaServed": ["Friuli Venezia Giulia", "Veneto"],
        "sameAs": [BIZ["facebook"]],
    }]
    blocks += ld if isinstance(ld, list) else ([ld] if ld else [])
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' for b in blocks)
    robots = '<meta name="robots" content="noindex, nofollow">\n' if PAGES_MODE else ""
    og = og_img or SITE + "/img/" + local_name("img-restauro/img-restauro2.jpg")
    return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{robots}<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{og}">
<meta property="og:locale" content="it_IT">
<link rel="preconnect" href="https://fonts.bunny.net">
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/style.css">
{ld_html}
<!-- Qui va lo snippet cookie di iubenda (già in uso sui vecchi siti) e, dopo, Google Analytics -->
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>"""


def header(path):
    links = "\n    ".join(
        f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    return f"""
<header class="site-header"><div class="wrap">
  <a class="brand" href="/">
    <span class="brand-logo"><img src="{img(LOGO)}" alt="Fratelli Rossitti" width="176" height="46"></span>
    <span class="brand-since">maestri falegnami<br>in Carnia dal 1949</span>
  </a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="nav" id="nav" aria-label="Menu principale">
    {links}
    <a class="btn btn-red" href="/contatti/">Preventivo</a>
  </nav>
</div></header>
<main id="main">"""


SCRIPT = """<script>
(function(){
  var t=document.querySelector('.nav-toggle'),n=document.getElementById('nav');
  t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o);});
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(e){io.observe(e);});
  } else els.forEach(function(e){e.classList.add('in');});
  document.querySelectorAll('.filters button').forEach(function(b){
    b.addEventListener('click',function(){
      var c=b.dataset.cat;
      document.querySelectorAll('.filters button').forEach(function(x){x.setAttribute('aria-pressed',x===b);});
      document.querySelectorAll('.work').forEach(function(w){w.hidden=!(c==='tutti'||w.dataset.cat===c);});
    });
  });
})();
</script>"""


def footer():
    zone = "".join(f'<li><a href="/antitarlo/{z["slug"]}/">Antitarlo {z["nome"]}</a></li>' for z in ZONE)
    return f"""
</main>
<footer class="site-footer"><div class="wrap">
  <p class="foot-claim">Il legno della Carnia, nelle mani della stessa famiglia dal 1949.</p>
  <div class="foot-grid">
    <div>
      <h3>Bottega e showroom</h3>
      <p>{BIZ['via']}<br>{BIZ['cap']} {BIZ['citta']} ({BIZ['prov']}), località Pissebus<br><a href="{BIZ['maps']}" rel="noopener">Come arrivare →</a></p>
      <p><a href="tel:{BIZ['tel_href']}">{BIZ['tel']}</a> · <a href="tel:{BIZ['tel2_href']}">{BIZ['tel2']}</a><br><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
    </div>
    <div>
      <h3>Antitarlo</h3>
      <ul>
        <li><a href="/antitarlo/microonde/">Microonde per mobili</a></li>
        <li><a href="/antitarlo/aerotermico-travi/">Aerotermico per travi</a></li>
        <li><a href="/antitarlo/anossia-veloxy/">Anossia VELOXY®</a></li>
        <li><a href="/antitarlo/impregnazione/">Impregnazione</a></li>
        {zone}
      </ul>
    </div>
    <div>
      <h3>Bottega</h3>
      <ul>
        <li><a href="/restauro/">Restauro</a></li>
        <li><a href="/arredamento-su-misura/">Arredamento su misura</a></li>
        <li><a href="/liuteria/">Liuteria</a></li>
        <li><a href="/ebanisteria-intarsio/">Ebanisteria e intarsio</a></li>
        <li><a href="/portfolio/">Lavori realizzati</a></li>
      </ul>
    </div>
    <div>
      <h3>Rossitti</h3>
      <ul>
        <li><a href="/chi-siamo/">La famiglia</a></li>
        <li><a href="/notizie/">Notizie e guide</a></li>
        <li><a href="/contatti/">Contatti</a></li>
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
{SCRIPT}
</body>
</html>
"""


def phero(kicker, title, lead, image=None, crumbs=None):
    c = ""
    if crumbs:
        c = '<div class="crumbs"><a href="/">Home</a> / ' + " / ".join(
            f'<a href="{h}">{t}</a>' if h else t for h, t in crumbs) + "</div>"
    im = f'<img src="{img(image)}" alt="" fetchpriority="high">' if image else ""
    cls = "phero" if image else "phero plain"
    return f"""
<section class="{cls}">{im}<div class="wrap">
  {c}
  <span class="kicker">{kicker}</span>
  <h1>{title}</h1>
  {f'<p class="lead">{lead}</p>' if lead else ''}
</div></section>"""


def cta(title="Raccontaci il tuo <em>legno</em>",
        text="Un mobile da salvare, una trave che scricchiola, una cucina da progettare: mandaci due righe e qualche foto.",
        bg="accatastati-ridotta.jpg"):
    return f"""
<section class="cta"><img src="{img(bg)}" alt="" loading="lazy"><div class="wrap reveal">
  <span class="kicker" style="color:#f6dcdc">Preventivi e sopralluoghi</span>
  <h2>{title}</h2>
  <p>{text}</p>
  <div class="actions">
    <a class="btn btn-red" href="/contatti/">Chiedi un preventivo</a>
    <a class="btn btn-white" href="tel:{BIZ['tel_href']}">Chiama {BIZ['tel']}</a>
  </div>
</div></section>"""


TESTIMONIANZE = [
    ("Semplicemente innovativa ed efficace la tecnologia a microonde! Veloce e non invasiva, sana e risolutiva: mi ha permesso di rimettere al loro posto i vecchi mobili di famiglia a cui ero affezionato.", "Valentino"),
    ("Il pensiero di avere i tarli nelle travi dentro casa non mi concedeva sonni tranquilli. Fortunatamente la ditta Rossitti è riuscita a risolvere questo problema in modo veloce e pulito.", "Maria Bianca B."),
    ("Un grande risultato estetico, con la certezza di non portare dentro casa tarli o termiti, debellati in maniera definitiva dalle tavole usate per rivestire pareti e soffitti.", "Franco P."),
]


def testimonianze():
    q = "\n".join(f'<blockquote class="quote reveal"><p>{t}</p><footer>{n}</footer></blockquote>' for t, n in TESTIMONIANZE)
    return f"""
<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Dicono di noi</span><h2>Mobili tornati <em>a casa</em></h2></div>
  <div class="quotes">{q}</div>
</div></section>"""


def zones_block():
    z = "".join(f'<a href="/antitarlo/{x["slug"]}/">{x["nome"]}<small>Trattamenti antitarlo →</small></a>' for x in ZONE)
    return f"""
<section class="s-abete s-tight"><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">Dove lavoriamo</span><h2>Da Tolmezzo a tutto il <em>Nord-Est</em></h2></div>
  <p style="max-width:36ch;margin:0">Mobili e oggetti li ritiriamo noi; travi e strutture le trattiamo sul posto.</p></div>
  <div class="zones reveal">{z}</div>
</div></section>"""


def faq_block(items):
    det = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}
    return f'<div class="faq">{det}</div>', ld


def render_body(blocks):
    out = []
    for b in blocks:
        if isinstance(b, str):
            out.append(f"<blockquote>{b}</blockquote>" if b.startswith("«") else f"<p>{b}</p>")
        elif b[0] == "h":
            out.append(f"<h2>{b[1]}</h2>")
        elif b[0] == "ul":
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>")
    return "\n".join(out)


MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
        "settembre", "ottobre", "novembre", "dicembre"]


def data_it(d):
    if not d:
        return ""
    y, m, g = d.split("-")
    return f"{int(g)} {MESI[int(m) - 1]} {y}"


def work_card(w):
    return (f'<a class="work reveal" data-cat="{w["cat"]}" href="/portfolio/{w["slug"]}/">'
            f'<img src="{img(w["imgs"][0])}" alt="{escape(w["title"])}" loading="lazy">'
            f'<figcaption><span>{CATEGORIE[w["cat"]]}</span><b>{w["title"]}</b></figcaption></a>')


def works_by(cat):
    return [w for w in PORTFOLIO if w["cat"] == cat]


def post_card(p, feature=False):
    cls = "post feature reveal" if feature else "post reveal"
    meta = TIPI_NOTIZIA[p["tipo"]] + (f" · {data_it(p['data'])}" if p["data"] else "")
    return (f'<a class="{cls}" href="/notizie/{p["slug"]}/"><img src="{img(p["img"])}" alt="" loading="lazy">'
            f'<div><div class="meta">{meta}</div><h3>{p["title"]}</h3><p>{p["desc"]}</p></div></a>')


# ------------------------------------------------------------------ PAGINE
PAGES = {}


def page(path, title, desc, body, ld=None, og_img=None):
    PAGES[path] = head(title, desc, path, ld, og_img) + header(path) + body + footer()


TECH = [
    ("/antitarlo/microonde/", "Mobili e oggetti", "Microonde", "Q30A8664 copia.jpg",
     "Il sistema più rapido per liberare dai tarli mobili, cornici e sculture, nella nostra camera in bottega."),
    ("/antitarlo/aerotermico-travi/", "Travi e strutture", "Aerotermico", "accatastati-ridotta.jpg",
     "Calore controllato per travi, tetti, solai, scale e pavimenti. Portiamo l'impianto da voi, senza smontare."),
    ("/antitarlo/anossia-veloxy/", "Opere d'arte", "Anossia VELOXY®", "img-liuteria/lavorazioneviolino4.jpg",
     "Ossigeno sotto lo 0,2%: per quadri, carta, tessuti, pelle e cuoio. Nessun calore, nessun residuo."),
]


def tech_cards():
    return "\n".join(
        f'<a class="tech reveal" href="{h}"><img src="{img(i)}" alt="" loading="lazy"><div class="tech-body">'
        f'<div class="for">{f}</div><h3>{t}</h3><p>{d}</p><span class="more">Come funziona →</span></div></a>'
        for h, f, t, i, d in TECH)


ordered = sorted(NOTIZIE, key=lambda n: n["data"] or "0000", reverse=True)

# HOME -----------------------------------------------------------------------
page("/", "Fratelli Rossitti | Falegnami, restauro e antitarlo in Carnia dal 1949",
     "Maestri falegnami a Tolmezzo dal 1949: trattamenti antitarlo senza chimica per mobili, travi e opere d'arte, restauro di mobili antichi, arredamento su misura e liuteria.",
     f"""
<section class="hero">
  <img src="{img('img-restauro/img-restauro2.jpg')}" alt="Un falegname al banco nella bottega Rossitti di Tolmezzo" fetchpriority="high">
  <div class="wrap">
    <span class="kicker">Tolmezzo · Carnia</span>
    <div class="hero-foot">
      <div>
        <h1>Il legno ha <em>memoria.</em> Noi ce ne prendiamo cura.</h1>
        <p class="lead">Tre generazioni di falegnami, restauratori e liutai. Salviamo i mobili dai tarli senza chimica, restauriamo l'antico, costruiamo su misura.</p>
        <div class="actions">
          <a class="btn btn-red" href="/antitarlo/">Ho un problema di tarli</a>
          <a class="btn btn-white" href="/chi-siamo/">Entra in bottega</a>
        </div>
      </div>
      <div class="hero-stamp"><b>1949</b>Trava di Lauco,<br>poi Tolmezzo</div>
    </div>
  </div>
</section>

<div class="doors">
  <a class="door" href="/antitarlo/">
    <img src="{img('credenza liberty (4).jpg')}" alt="" loading="lazy">
    <div><span class="tag">Trattamenti antitarlo</span>
      <h2>Tarli in casa? Li fermiamo senza veleni.</h2>
      <p>Microonde per i mobili, calore per le travi, anossia per le opere d'arte. Prima la diagnosi, poi il trattamento giusto, con certificato di garanzia.</p>
      <span class="go">Scopri i trattamenti →</span></div>
  </a>
  <a class="door craft" href="/portfolio/">
    <img src="{img('img-liuteria/liutaioGiuseppe.jpg')}" alt="" loading="lazy">
    <div><span class="tag">La bottega</span>
      <h2>Restauro, arredo, liuteria.</h2>
      <p>Dal comò del Settecento alla cucina in ciliegio, fino ai violini in abete di risonanza della Carnia.</p>
      <span class="go">Guarda i lavori →</span></div>
  </a>
</div>

<section><div class="wrap">
  <div class="split">
    <div class="reveal">
      <span class="kicker">La bottega</span>
      <h2>Fratelli, figli e nipoti. <em>Tutti</em> nella stessa bottega.</h2>
      <p class="lead">Tutto è cominciato a Trava di Lauco, nel 1949, con un amore sincero per i legni della Carnia.</p>
      <p>Oggi la terza generazione lavora nel laboratorio di Tolmezzo, in località Pissebus: le mani di sempre e un pantografo a 5 assi, l'intaglio e la camera a microonde, la filiera del legno locale e un impianto fotovoltaico. Insegniamo il mestiere nelle scuole friulane, tra cui l'ISIS di Tolmezzo.</p>
      <div class="actions"><a class="btn btn-line" href="/chi-siamo/">La nostra storia</a></div>
    </div>
    <div class="split-media reveal"><img src="{img('le mani.png')}" alt="Mani di falegname che tracciano un disegno sul legno" loading="lazy"><span class="tagline">«Le mani sono il luogo dove mente e materia si incontrano.»</span></div>
  </div>
  <div class="facts reveal" style="margin-top:96px">
    <div class="fact"><b>1949</b><span>l'anno in cui tutto è cominciato</span></div>
    <div class="fact"><b>3</b><span>generazioni in bottega</span></div>
    <div class="fact"><b>14</b><span>specie legnose, dal noce carnico al pino cembro</span></div>
    <div class="fact"><b>1991</b><span>un violino Rossitti al Concorso Stradivari</span></div>
  </div>
</div></section>

<section class="s-paper2"><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">Antitarlo</span><h2>Un trattamento per <em>ogni</em> legno</h2></div>
  <a class="btn btn-line" href="/antitarlo/">Tutti i trattamenti</a></div>
  <div class="grid g3">{tech_cards()}</div>
</div></section>

<div class="band"><img src="{img('slide-macchine1.jpg')}" alt="" loading="lazy"><blockquote><span>«Diamo importanza a come creiamo i mobili, perché vi accompagneranno per molto, molto tempo.»</span></blockquote></div>

<section><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">Dalla bottega</span><h2>Mobili salvati, <em>mobili nuovi</em></h2></div>
  <a class="btn btn-line" href="/portfolio/">Tutti i lavori</a></div>
  <div class="works">{''.join(work_card(PORTFOLIO[i]) for i in (1, 0, 17, 7, 3, 12))}</div>
</div></section>

{testimonianze()}

<section class="s-paper2"><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">Notizie e guide</span><h2>Dal nostro <em>quaderno</em></h2></div>
  <a class="btn btn-line" href="/notizie/">Tutte le notizie</a></div>
  <div class="posts">{''.join(post_card(p) for p in ordered[:3])}</div>
</div></section>

{zones_block()}
{cta()}
""")

# ANTITARLO -----------------------------------------------------------------
faq_html, faq_ld = faq_block([
    ("Come capisco se ho i tarli?", "Piccoli fori rotondi, polvere sottile (rosume) sotto il mobile o la trave, parti che si sbriciolano. Se la polvere ricompare dopo averla pulita, l'attacco è attivo. Trovi tutti i segnali nella nostra <a href=\"/notizie/come-riconoscere-i-tarli/\">guida</a>."),
    ("I trattamenti usano prodotti chimici?", "No. Microonde, aerotermico e anossia agiscono con il calore o con l'assenza di ossigeno, senza insetticidi. L'impregnazione, quando serve, è una protezione preventiva applicata dopo la disinfestazione."),
    ("Devo portare io il mobile in bottega?", "Puoi portarlo tu oppure prenotare il ritiro. Travi, solai, scale e pavimenti li trattiamo sul posto."),
    ("Il trattamento rovina il legno o la vernice?", "La tecnologia viene scelta proprio per non alterare il manufatto. Se il pezzo è già indebolito dai tarli, essendo restauratori possiamo consolidarlo e restaurarlo."),
    ("In che zona lavorate?", "La bottega è a Tolmezzo (UD). Lavoriamo in tutta la Carnia, in provincia di Udine, in Friuli Venezia Giulia e nel resto del Nord-Est."),
    ("Rilasciate una garanzia?", "Sì: ogni intervento è accompagnato da un certificato di garanzia personalizzato che documenta il processo dall'inizio alla fine."),
])
page("/antitarlo/", "Trattamenti antitarlo senza chimica in Friuli | Fratelli Rossitti",
     "Disinfestazione dai tarli senza prodotti chimici: microonde per mobili, aerotermico per travi e tetti, anossia VELOXY® per opere d'arte. Bottega a Tolmezzo, interventi in tutto il Nord-Est.",
     phero("Trattamenti antitarlo", "Fermiamo i tarli <em>senza veleni</em>",
           "Siamo falegnami e restauratori: per noi la disinfestazione è il primo passo per far tornare sano il legno, e farlo durare.",
           "Q30A8716 copia.jpg", [(None, "Antitarlo")]) + f"""
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Cosa devi trattare?</span><h2>Ogni legno ha il suo <em>trattamento</em></h2></div>
  <div class="grid g3">{tech_cards()}</div>
  <p class="reveal" style="margin-top:36px">Dopo la disinfestazione delle travi consigliamo l'<a href="/antitarlo/impregnazione/">impregnazione preventiva</a>, che protegge il legno da nuovi attacchi.</p>
</div></section>
<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Il metodo</span><h2>Tre fasi, <em>sempre</em></h2></div>
  <div class="steps">
    <div class="step reveal"><h3>Diagnosi</h3><p>Guardiamo il manufatto e l'ambiente in cui vive. Il degrado può dipendere dagli insetti, ma anche da umidità, disidratazione o funghi.</p></div>
    <div class="step reveal"><h3>Intervento</h3><p>In bottega per ciò che si può spostare (lo porti tu o lo ritiriamo noi), sul posto per strutture e pezzi inamovibili.</p></div>
    <div class="step reveal"><h3>Salvaguardia</h3><p>Certificato di garanzia personalizzato, consigli per evitare nuovi attacchi e, se serve, restauro nello stesso laboratorio.</p></div>
  </div>
</div></section>
<section><div class="wrap split">
  <div class="split-media reveal"><img src="{img('prima.jpg')}" alt="Comò a ribalta prima del restauro" loading="lazy"><span class="tagline">Comò a ribalta, Cavazzo Carnico: disinfestato e restaurato</span></div>
  <div class="reveal">
    <span class="kicker">Perché noi</span>
    <h2>Disinfestatori che sono anche <em>restauratori</em></h2>
    <ul class="checks">
      <li>Nessun insetticida: tecnologie sicure per persone, animali e ambiente</li>
      <li>Diagnosi prima di ogni intervento e certificato di garanzia</li>
      <li>Restauri eseguiti anche sotto il controllo delle Belle Arti</li>
      <li>Bottega di famiglia a Tolmezzo, interventi in tutto il Nord-Est</li>
    </ul>
    <div class="badges"><img src="{VELOXY}" alt="Sistema VELOXY®" loading="lazy"></div>
  </div>
</div></section>
{zones_block()}
<section><div class="wrap narrow">
  <div class="reveal"><span class="kicker">Domande frequenti</span><h2>Quello che ci chiedono <em>tutti</em></h2></div>
  {faq_html}
</div></section>
{cta("Hai visto <em>tarli</em> o tracce sospette?", "Mandaci una foto dal modulo di contatto: ti diciamo come procedere.")}
""", faq_ld)

ANTI = ("/antitarlo/", "Antitarlo")


def tech_page(path, title, desc, kicker, h1, lead, hero, body, cta_args=()):
    page(path, title, desc, phero(kicker, h1, lead, hero, [ANTI, (None, kicker.split(" · ")[-1])]) + body + cta(*cta_args))


tech_page("/antitarlo/microonde/", "Antitarlo a microonde per mobili antichi | Fratelli Rossitti, Tolmezzo",
          "Disinfestazione dai tarli con microonde: rapida, senza chimica, sicura per mobili antichi, cornici, sculture e oggetti in legno. Bottega a Tolmezzo (UD), ritiro su richiesta.",
          "Antitarlo · Microonde", "Microonde: il legno <em>torna sano</em> in bottega",
          "Il sistema più rapido ed efficace per liberare i mobili dai tarli, senza insetticidi e senza alterare il manufatto.",
          "Q30A8664 copia.jpg", f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Come funziona</span>
    <h2>Calore dall'interno, <em>senza chimica</em></h2>
    <p>Il manufatto entra nella nostra camera a microonde, in funzione in bottega dal 2007. Le microonde riscaldano il legno in profondità fino a una temperatura letale per gli insetti xilofagi, in ogni fase della loro vita: uova, larve e adulti.</p>
    <p>Il legno resta integro nelle sue caratteristiche strutturali ed estetiche. La camera accoglie manufatti lignei e tessili di forme e dimensioni diverse.</p>
    <ul class="checks"><li>Nessun prodotto chimico, nessun odore</li><li>Tempi rapidi e certi</li><li>Certificato di garanzia personalizzato</li><li>Restauro del pezzo dopo il trattamento, se serve</li></ul>
  </div>
  <div class="split-media reveal"><img src="{img('ridmicroondeportfolio (9)A.jpg')}" alt="Un mobile viene preparato per il trattamento a microonde" loading="lazy"></div>
</div></section>
<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">Salvati dai tarli</span><h2>Mobili trattati a microonde <em>e restaurati</em></h2></div>
  <div class="works">{''.join(work_card(w) for w in works_by('restauro'))}</div>
  <div class="note reveal" style="margin-top:24px"><b>Travi o pavimenti?</b> Si trattano con il <a href="/antitarlo/aerotermico-travi/">sistema aerotermico</a>. Per quadri, carta e materiali che non sopportano il calore c'è l'<a href="/antitarlo/anossia-veloxy/">anossia VELOXY®</a>.</div>
</div></section>""", ("Hai un mobile <em>con i tarli</em>?", "Mandaci una foto: ti diamo una prima valutazione e ti diciamo se conviene il ritiro."))

tech_page("/antitarlo/aerotermico-travi/", "Tarli nelle travi: trattamento aerotermico sul posto | Fratelli Rossitti",
          "Disinfestazione dai tarli di travi, tetti, solai, scale e pavimenti con il sistema aerotermico, direttamente in casa e senza prodotti chimici. Carnia, Friuli e Nord-Est.",
          "Antitarlo · Aerotermico", "Tarli nelle travi? Li fermiamo <em>sul posto</em>",
          "Per le strutture che non si possono spostare: travi, tetti, solai, ringhiere, scale, pavimenti, pareti e arredi sacri.",
          "accatastati-ridotta.jpg", f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Come funziona</span>
    <h2>Il calore arriva <em>dove serve</em></h2>
    <p>Portiamo l'impianto direttamente da voi. Aria calda controllata viene indirizzata sulla struttura e il calore penetra nel legno fino a eliminare i tarli in tutte le fasi del loro ciclo vitale.</p>
    <p>Non si usano insetticidi e non servono lunghi isolamenti degli ambienti: meno disagi per voi e per la vostra famiglia.</p>
    <ul class="checks"><li>Intervento in loco, senza smontare</li><li>Nessun residuo chimico in casa</li><li>Adatto anche a strutture storiche e arredi sacri</li><li>Certificato di garanzia personalizzato</li></ul>
  </div>
  <div class="split-media reveal"><img src="{img('legno-numerato-ridotta.jpg')}" alt="Tavole di legno numerate in bottega" loading="lazy"></div>
</div></section>
<section class="s-dark"><div class="wrap split">
  <div class="reveal"><span class="kicker">E dopo?</span><h2>Proteggere le travi <em>nel tempo</em></h2></div>
  <div class="reveal"><p class="lead">Una volta disinfestate, consigliamo di proteggere le travi con l'<a href="/antitarlo/impregnazione/" style="color:var(--miele)">impregnazione tradizionale o forzata</a>: rende il legno inappetibile e previene nuovi attacchi.</p><p>Leggi anche la nostra guida: <a href="/notizie/tarli-nelle-travi-cosa-fare/" style="color:var(--miele)">tarli nelle travi, cosa fare e cosa evitare</a>.</p></div>
</div></section>""", ("Senti scricchiolii o vedi <em>polvere</em> sotto le travi?", "Prenota un sopralluogo: valutiamo la struttura e ti proponiamo l'intervento."))

tech_page("/antitarlo/anossia-veloxy/", "Anossia VELOXY® per opere d'arte, carta e tessuti | Fratelli Rossitti",
          "Anossia controllata VELOXY® (ossigeno sotto lo 0,2%) per eliminare i parassiti da quadri, carta, tessuti, pelle, cuoio e legno, senza calore né sostanze chimiche.",
          "Antitarlo · Anossia VELOXY®", "Togliamo l'ossigeno, <em>non aggiungiamo nulla</em>",
          "Gli insetti muoiono, l'opera resta intatta. Il metodo scelto da musei e laboratori di restauro di tutto il mondo.",
          "img-liuteria/lavorazioneviolino4.jpg", f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Come funziona</span>
    <h2>Un'atmosfera <em>controllata</em></h2>
    <p>L'opera viene chiusa in un ambiente sigillato dove l'ossigeno viene abbassato sotto lo <b>0,2%</b>. In queste condizioni i parassiti non sopravvivono, in nessuno stadio vitale.</p>
    <p>Non si usano calore né sostanze chimiche: è la soluzione per i materiali più delicati.</p>
    <ul class="checks"><li>Legno dipinto e dorato, sculture, strumenti</li><li>Carta, libri, documenti</li><li>Tessuti, arazzi, costumi</li><li>Pelle e cuoio</li></ul>
    <div class="badges" style="margin-top:28px"><img src="{VELOXY}" alt="Sistema VELOXY®" loading="lazy"></div>
  </div>
  <div class="split-media reveal"><img src="{img('tabernacolo2.jpg')}" alt="Tabernacolo intarsiato" loading="lazy"></div>
</div></section>""", ("Hai un'opera <em>da proteggere</em>?", "Descrivici materiale e dimensioni: ti diciamo se l'anossia è il trattamento giusto."))

tech_page("/antitarlo/impregnazione/", "Impregnazione antitarlo preventiva per travi | Fratelli Rossitti",
          "Impregnazione tradizionale e forzata per proteggere travi e strutture in legno da nuovi attacchi di tarli dopo la disinfestazione.",
          "Antitarlo · Impregnazione", "Impregnazione: il legno <em>si difende</em>",
          "La protezione che rende il legno inappetibile agli insetti e lo difende da nuovi attacchi.",
          "legno-numerato-ridotta.jpg", """
<section><div class="wrap narrow prose reveal">
  <span class="kicker">Perché farla</span>
  <h2>Disinfestare non basta, <em>proteggere</em> sì</h2>
  <p>La disinfestazione elimina gli insetti presenti, ma non impedisce che ne arrivino di nuovi. L'impregnazione applica prodotti protettivi specifici che creano una barriera attiva, senza alterare la struttura e l'aspetto del legno.</p>
  <p>La consigliamo soprattutto dopo il <a href="/antitarlo/aerotermico-travi/">trattamento aerotermico delle travi</a>, come manutenzione ordinaria preventiva per le travature di casa.</p>
  <h3>Tradizionale o forzata?</h3>
  <p>Con l'impregnazione tradizionale il prodotto viene applicato in superficie; con quella forzata viene spinto in profondità nel legno. Scegliamo dopo il sopralluogo, in base allo stato della struttura.</p>
</div></section>""")

for z in ZONE:
    prep = "a" if z["slug"] == "udine" else "in"
    page(f"/antitarlo/{z['slug']}/", f"{z['titolo']} | Fratelli Rossitti", z["meta"],
         phero(f"Antitarlo · {z['nome']}", f"Trattamenti antitarlo <em>{prep} {z['nome']}</em>",
               z["lead"], z["img"], [ANTI, (None, z["nome"])]) + f"""
<section><div class="wrap split" style="align-items:start">
  <div class="prose reveal">{render_body(z['body'])}</div>
  <div class="reveal">
    <span class="kicker">I nostri trattamenti</span>
    <div class="grid" style="gap:20px">{tech_cards()}</div>
  </div>
</div></section>
{testimonianze()}
{cta(f"Antitarlo {prep} {z['nome']}: <em>scrivici</em>", "Mandaci qualche foto e il comune in cui si trova il manufatto: ti rispondiamo con una prima valutazione.")}
""")

# RESTAURO --------------------------------------------------------------------
page("/restauro/", "Restauro di mobili antichi e arredi sacri in Friuli | Fratelli Rossitti",
     "Restauro conservativo di mobili antichi, altari e arredi sacri, anche sotto il controllo della Soprintendenza. Disinfestazione dai tarli inclusa. Bottega a Tolmezzo (UD).",
     phero("Restauro", "Il valore di un mobile è <em>nella sua storia</em>",
           "Prendersi cura di un mobile antico significa conoscerne il valore storico ed emozionale, e conservarne l'estetica e la funzione.",
           "Q30A8718 copia.jpg", [(None, "Restauro")]) + f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Restauro conservativo</span>
    <h2>Valorizzare, <em>non coprire</em></h2>
    <p>Il restauro dei beni lignei si rende necessario quando il bene si degrada per cause interne al materiale o esterne: prima fra tutte gli insetti xilofagi, ma anche la disidratazione o le parassitosi fungine. Per questo un restauro conservativo considera anche l'ambiente in cui il mobile vive.</p>
    <p>Nella verniciatura l'obiettivo non è coprire, ma valorizzare: l'occhio del restauratore conta quanto la mano. Usiamo finiture tradizionali come la gommalacca con lucidatura alla francese e la cera.</p>
  </div>
  <div class="split-media reveal"><img src="{img('dopo.jpg')}" alt="Comò a ribalta dopo il restauro" loading="lazy"><span class="tagline">Lo stesso comò, dopo il restauro</span></div>
</div></section>
<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Arredi sacri</span><h2>Due interventi <em>in chiesa</em></h2></div>
  <div class="grid g2">
    <div class="reveal"><span class="num">I</span><h3>Battistero ligneo, chiesa di Castoia (Socchieve)</h3><p>Il battistero era fortemente degradato da umidità e tarli: perdeva piallacci e intarsi e stava cedendo su se stesso. Il restauro conservativo, eseguito sotto il controllo delle Belle Arti di Udine, ha salvato quanto più materiale originale possibile. Il fonte battesimale del XIX secolo è di nuovo esposto accanto al portone principale.</p></div>
    <div class="reveal"><span class="num">II</span><h3>Altare laterale, chiesa di Stolvizza</h3><p>Molti pezzi erano compromessi o mancanti: un restauro conservativo non era possibile. Dopo la disinfestazione a microonde abbiamo ricostruito le parti mancanti con cura filologica, ripristinato la solidità della struttura, aggiunto una base con due scalini e riverniciato con colori d'epoca.</p></div>
  </div>
  <p class="reveal" style="margin-top:40px;color:#cdb9a2">Per gli interventi di decorazione e restauro artistico collaboriamo con <i>Il Vento e il Sole</i> di dr. Francesca Comello, Tarvisio (UD).</p>
</div></section>
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Restauri e riproduzioni</span><h2>Dalla <em>bottega</em></h2></div>
  <div class="works">{''.join(work_card(w) for w in works_by('restauro') + works_by('riproduzione'))}</div>
</div></section>
{cta("Hai un mobile antico <em>da recuperare</em>?", "Mandaci qualche foto: ti diamo una prima idea dell'intervento.")}
""")

# ARREDAMENTO -----------------------------------------------------------------
page("/arredamento-su-misura/", "Arredamento su misura in legno massiccio | Falegnameria Rossitti, Tolmezzo",
     "Cucine, boiserie, librerie, portoni e arredi completi su misura in legno massiccio, tradizionali o di design. Falegnameria artigiana a Tolmezzo con essenze della filiera locale.",
     phero("Arredamento su misura", "Mobili che vi accompagneranno <em>per molto tempo</em>",
           "Cucine, librerie, boiserie, portoni e arredi completi, in legno massiccio della Carnia.",
           "Libreria (2).jpg", [(None, "Arredamento")]) + f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Su misura</span>
    <h2>L'arredo nasce <em>nel suo ambiente</em></h2>
    <p>Il mobile, che sia minimalista o rassicurante come nello stile tradizionale, diventa parte del luogo in cui vive. Progettiamo cucine, boiserie, librerie, camere e arredi completi per case, B&amp;B e locali.</p>
    <p>Usiamo le essenze della filiera locale e, quando il progetto lo chiede, legno antico di recupero. Il pantografo a 5 assi traduce in realtà i progetti di architetti e designer; il tornio realizza dal piede del tavolo alla colonna.</p>
    <p>La tecnologia aiuta, ma la perfezione nel particolare viene ancora dalle mani.</p>
  </div>
  <div class="split-media reveal"><img src="{img('img-arredo/cucinallapiazzetta.jpg')}" alt="Cucina su misura in legno antico per il B&amp;B Alla Piazzetta" loading="lazy"><span class="tagline">B&amp;B Alla Piazzetta: arredo completo in legno antico recuperato</span></div>
</div></section>
<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">Lavori su misura</span><h2>Cucine, librerie, <em>portoni</em></h2></div>
  <div class="works">{''.join(work_card(w) for w in works_by('su-misura'))}</div>
</div></section>
{cta("Stai progettando una casa <em>o un locale</em>?", "Raccontaci il progetto, anche solo con uno schizzo e qualche misura.")}
""")

# LIUTERIA --------------------------------------------------------------------
fasi = "".join(f'<figure class="reveal"><img src="{img(f"img-liuteria/lavorazioneviolino{i}.jpg")}" alt="Fase di lavorazione di un violino" loading="lazy"></figure>' for i in range(1, 6))
page("/liuteria/", "Liuteria in Carnia: costruzione e restauro di violini | Fratelli Rossitti",
     "Costruzione e restauro di strumenti ad arco in abete di risonanza della Carnia. Semilavorati per liutai e digitalizzazione 2D/3D di strumenti antichi. Tolmezzo (UD).",
     phero("Liuteria", "Quando un albero <em>diventa musica</em>",
           "La liuteria è il culmine del mestiere di falegname. Da noi è cominciata con Giuseppe e continua con il figlio Gilberto.",
           "img-liuteria/liutaioGiuseppe.jpg", [(None, "Liuteria")]) + f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Giuseppe e Gilberto</span>
    <h2>L'abete di risonanza <em>della Carnia</em></h2>
    <p>Giuseppe Rossitti, profondo conoscitore delle specie legnose e del valore sociale e culturale della musica, si è fatto conoscere in Italia e all'estero per i suoi violini. Uno è stato selezionato al Concorso internazionale Stradivari del 1991; i suoi strumenti sono stati suonati dal Quartetto Viotti.</p>
    <p>Oggi Gilberto crea e restaura strumenti ad arco usando anche l'abete di risonanza delle foreste dell'Alta Carnia.</p>
    <p><i>«Creare un violino è avvicinare il legno al suo principio più sacro. L'albero che dalla terra ha ottenuto il nutrimento, divenuto musica, ricorda all'uomo l'armonia della Natura.»</i></p>
  </div>
  <div class="split-media reveal"><img src="{img('img-liuteria/violinopremiato1.jpg')}" alt="Violino selezionato al Concorso internazionale Stradivari 1991" loading="lazy"><span class="tagline">Selezionato al Concorso Stradivari, 1991</span></div>
</div></section>
<section class="s-dark"><div class="wrap grid g2">
  <div class="reveal"><span class="num">I</span><h3>Semilavorati per liutai</h3><p>Con il pantografo a 5 assi produciamo fondi e piani armonici in abete certificato della Carnia e della Val Canale.</p></div>
  <div class="reveal"><span class="num">II</span><h3>Digitalizzazione 2D/3D</h3><p>Dal 2025 la misurazione digitale ci permette di riprodurre fedelmente strumenti musicali e digitalizzarne le sagome, per salvaguardare il patrimonio degli strumenti antichi.</p></div>
</div></section>
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Fasi di lavorazione</span><h2>Dal legno <em>allo strumento</em></h2></div>
  <div class="gallery">{fasi}</div>
  <p class="reveal" style="margin-top:32px">Leggi anche: <a href="/notizie/stanzin-di-bepo-e-gilberto/">Tal «stanzin» di Bepo e Gilberto</a> · <a href="/notizie/quartetto-viotti-strumenti-rossitti/">Il Quartetto Viotti suona gli strumenti di Giuseppe</a></p>
</div></section>
{cta("Uno strumento da costruire <em>o restaurare</em>?", "Scrivici con qualche dettaglio sullo strumento.")}
""")

# EBANISTERIA -----------------------------------------------------------------
page("/ebanisteria-intarsio/", "Ebanisteria, intarsio e orologi in legno | Fratelli Rossitti",
     "Intarsio, intaglio, mobili ultraleggeri e orologi in legno con meccanica a scappamento ispirata ai disegni di Leonardo. Ebanisteria artigiana in Carnia.",
     phero("Ebanisteria", "Intarsio, intaglio e <em>orologi di legno</em>",
           "Le arti antiche della decorazione e una ricerca continua su cosa il legno può ancora diventare.",
           "tabernacolo2.jpg", [(None, "Ebanisteria")]) + f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Intarsio e intaglio</span>
    <h2>La decorazione <em>diventa significato</em></h2>
    <p>Nell'ebanisteria la preziosità delle essenze arricchisce la decorazione. Intarsio e intaglio sono ancora oggi sinonimo di precisione: le stesse qualità che abbiamo messo negli orologi con meccanica a scappamento, basati sui disegni di Leonardo da Vinci, che produciamo dal 2015.</p>
  </div>
  <div class="split-media reveal"><img src="{img('img-ebanisteria/intarsio-2.jpg')}" alt="Intarsio in legno su un mobile" loading="lazy"></div>
</div></section>
<section class="s-paper2"><div class="wrap split rev">
  <div class="reveal">
    <span class="kicker">Il mobile ultraleggero</span>
    <h2>Pesa come una piuma, <em>resiste come il massello</em></h2>
    <p>Partendo da un'anima in polistirolo abbiamo «cucito» un sottile vestito di legno seguendo ogni forma, ai limiti della curvatura del materiale.</p>
    <p>Con affermati designer sono nati un comò dell'Ottocento rielaborato in chiave moderna, una panca ergonomica, un tavolo basso portariviste e uno specchio ispirato alla liuteria. Leggeri, naturalmente.</p>
  </div>
  <div class="split-media reveal"><img src="{img('Q30A8739 copia copia.jpg')}" alt="Inside, credenza ultraleggera" loading="lazy"></div>
</div></section>
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Design e sperimentazione</span><h2>Oggetti <em>che non c'erano</em></h2></div>
  <div class="works">{''.join(work_card(w) for w in works_by('design'))}</div>
</div></section>
{cta()}
""")

# PORTFOLIO -------------------------------------------------------------------
filters = '<button data-cat="tutti" aria-pressed="true">Tutti</button>' + "".join(
    f'<button data-cat="{k}" aria-pressed="false">{v}</button>' for k, v in CATEGORIE.items())
page("/portfolio/", "Lavori realizzati: restauri, mobili su misura e design | Fratelli Rossitti",
     "Restauri di mobili antichi della Carnia, riproduzioni fedeli, arredi su misura e oggetti di design realizzati nella bottega Fratelli Rossitti di Tolmezzo.",
     phero("Lavori", "Dalla nostra <em>bottega</em>",
           f"{len(PORTFOLIO)} lavori tra restauri di mobili carnici, riproduzioni fedeli, arredi su misura e sperimentazioni.",
           "tavolo-chiodi_0.jpg", [(None, "Lavori")]) + f"""
<section><div class="wrap">
  <div class="filters" role="group" aria-label="Filtra per tipo">{filters}</div>
  <div class="works">{''.join(work_card(w) for w in PORTFOLIO)}</div>
</div></section>
{cta()}
""")

for i, w in enumerate(PORTFOLIO):
    labels = w.get("labels", [])
    figs = "".join(
        f'<figure class="reveal{" big" if j == 0 else ""}"><img src="{img(p)}" alt="{escape(w["title"])}" loading="{"eager" if j == 0 else "lazy"}">'
        + (f"<figcaption>{labels[j]}</figcaption>" if j < len(labels) else "") + "</figure>"
        for j, p in enumerate(w["imgs"]))
    others = [x for x in PORTFOLIO if x["cat"] == w["cat"] and x is not w][:3]
    nxt = PORTFOLIO[(i + 1) % len(PORTFOLIO)]
    page(f"/portfolio/{w['slug']}/", f"{w['title']} | Lavori Fratelli Rossitti", w["text"][:155],
         phero(CATEGORIE[w["cat"]], w["title"], "", None, [("/portfolio/", "Lavori"), (None, w["title"])]) + f"""
<section class="s-tight"><div class="wrap">
  <div class="split" style="align-items:start;grid-template-columns:2fr 1fr;gap:56px">
    <div class="gallery">{figs}</div>
    <div class="reveal" style="position:sticky;top:110px">
      <span class="kicker">{CATEGORIE[w['cat']]}</span>
      <p class="lead">{w['text']}</p>
      <div class="actions"><a class="btn btn-red" href="/contatti/">Un lavoro simile?</a></div>
      <p style="margin-top:32px"><a href="/portfolio/{nxt['slug']}/">Lavoro successivo: {nxt['title']} →</a></p>
    </div>
  </div>
</div></section>
<section class="s-paper2 s-tight"><div class="wrap">
  <div class="head reveal"><span class="kicker">Altri lavori</span><h2>{CATEGORIE[w['cat']]}</h2></div>
  <div class="works">{''.join(work_card(x) for x in others)}</div>
</div></section>
""")

# CHI SIAMO -------------------------------------------------------------------
tl = "".join(f'<div class="tl reveal"><img src="{img(f)}" alt="{a}" loading="lazy"><b>{a}</b><p>{t}</p></div>' for a, f, t in STORIA)
ess = "".join(f'<div class="essenza reveal"><img src="{img(f)}" alt="Legno di {n.lower()}" loading="lazy"><span>{n}</span></div>' for n, f in ESSENZE)
att = "".join(f'<div class="attestato reveal"><img src="{img(f)}" alt="{escape(t)}, {a}" loading="lazy"><b>{a}</b><span>{t}</span></div>' for a, t, f in ATTESTATI)
page("/chi-siamo/", "La famiglia Rossitti: falegnami in Carnia dal 1949 | Tolmezzo",
     "Tre generazioni di falegnami, restauratori e liutai a Tolmezzo. La storia della famiglia Rossitti dal 1949, le specie legnose, la filiera del legno e gli attestati.",
     phero("La famiglia", "Fratelli, figli e nipoti. <em>Dal 1949.</em>",
           "Da oltre settant'anni costruiamo arredi su misura, restauriamo mobili di valore, creiamo strumenti musicali e, da qualche anno, orologi in legno.",
           "insegheria-ridotta.jpg", [(None, "La famiglia")]) + f"""
<section><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">La storia</span><h2>Settant'anni <em>in nove fotografie</em></h2></div><span class="scroll-hint">Scorri di lato →</span></div>
  <div class="timeline">{tl}</div>
</div></section>
<section class="s-dark"><div class="wrap split">
  <div class="split-media wide reveal"><img src="{img('famiglia-rossitti.jpg')}" alt="La famiglia Rossitti in bottega" loading="lazy"></div>
  <div class="reveal">
    <span class="kicker">Oggi</span>
    <h2>La bottega è <em>la famiglia</em></h2>
    <p>Crediamo nella tradizione della falegnameria e nella formazione moderna, e portiamo entrambe nelle scuole friulane in cui insegniamo o abbiamo insegnato, tra cui l'Istituto professionale ISIS di Tolmezzo.</p>
    <p>Rispettiamo il territorio seguendo la filiera che abbiamo creato, e offriamo ai clienti tutta la passione che ci lega a questo lavoro.</p>
  </div>
</div></section>
<section><div class="wrap grid g3">
  <div class="reveal"><img src="{img('le mani.png')}" alt="Mani di falegname al lavoro" loading="lazy" style="aspect-ratio:3/2;object-fit:cover;margin-bottom:20px"><h3>Le mani</h3><p>Lavorare il legno coinvolge tutti i sensi: il tatto per le superfici, la vista per le proporzioni, l'udito per il rumore che a volte diventa musica.</p></div>
  <div class="reveal"><img src="{img('slide-macchine2.jpg')}" alt="Il pantografo a 5 assi al lavoro" loading="lazy" style="aspect-ratio:3/2;object-fit:cover;margin-bottom:20px"><h3>Le macchine</h3><p>Pantografo a 5 assi a controllo numerico, tornio e camera a microonde per i trattamenti antitarlo: la tecnologia al servizio del mestiere.</p></div>
  <div class="reveal"><img src="{img('accatastati-ridotta.jpg')}" alt="Legname della filiera locale accatastato" loading="lazy" style="aspect-ratio:3/2;object-fit:cover;margin-bottom:20px"><h3>La filiera del legno</h3><p>Lavoriamo con una filiera locale insieme alle aziende con cui collaboriamo. Un impianto fotovoltaico da circa 40 kW e il recupero della segatura in tronchetti riducono la nostra impronta ecologica.</p></div>
</div></section>
<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">Le specie legnose</span><h2>Quattordici legni, <em>quattordici caratteri</em></h2><p class="lead">Dall'abete di risonanza per i violini al noce carnico per i mobili, dal larice antico al profumato pino cembro.</p></div>
  <div class="essenze">{ess}</div>
</div></section>
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Attestati</span><h2>La parete <em>dei diplomi</em></h2><p class="lead">Dal diploma del 1945 al Concorso Stradivari: riconoscimenti raccolti in settant'anni di mostre, fiere e concorsi.</p></div>
  <div class="attestati">{att}</div>
</div></section>
<section class="s-abete"><div class="wrap grid g2">
  <div class="reveal"><span class="kicker">Le reti</span><h2>Non da <em>soli</em></h2></div>
  <div class="reveal"><p><b style="color:#fff">Asquadra</b>, network di imprese artigiane per la progettazione e la realizzazione di arredi completi.</p><p><b style="color:#fff">Terra di Valori</b>, rete nata nel 2016 per far crescere le aziende e, con loro, il territorio e le persone che lo abitano.</p><p>Hanno parlato di noi il Corriere della Sera, Vienincarnia, Carniarmonie e il progetto Materiis: trovi tutto nelle <a href="/notizie/" style="color:#e6d9b8">notizie</a>.</p></div>
</div></section>
{cta()}
""")

# NOTIZIE ---------------------------------------------------------------------
guide = [n for n in ordered if n["tipo"] == "guida"]
altre = [n for n in ordered if n["tipo"] != "guida"]
page("/notizie/", "Notizie e guide sui tarli e sul legno | Fratelli Rossitti",
     "Guide pratiche sui tarli nei mobili e nelle travi, articoli di stampa ed eventi dalla bottega Fratelli Rossitti di Tolmezzo.",
     phero("Notizie e guide", "Il quaderno <em>della bottega</em>",
           "Guide pratiche per chi ha i tarli in casa, e le storie, gli eventi e gli articoli che parlano di noi.",
           "slide-macchine3.jpg", [(None, "Notizie")]) + f"""
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Guide</span><h2>Tarli e legno: <em>cosa sapere</em></h2></div>
  <div class="posts">{post_card(guide[0], True)}{''.join(post_card(p) for p in guide[1:])}</div>
</div></section>
<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">Dicono di noi ed eventi</span><h2>Storie <em>dalla Carnia</em></h2></div>
  <div class="posts">{''.join(post_card(p) for p in altre)}</div>
</div></section>
{cta()}
""")

for n in NOTIZIE:
    related = [x for x in ordered if x is not n and x["tipo"] == n["tipo"]][:3] or [x for x in ordered if x is not n][:3]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": n["title"], "description": n["desc"],
          "author": {"@type": "Organization", "name": BIZ["nome"]},
          "publisher": {"@type": "Organization", "name": BIZ["nome"]}}
    if n["data"]:
        ld["datePublished"] = n["data"]
    meta = TIPI_NOTIZIA[n["tipo"]] + (f" · {data_it(n['data'])}" if n["data"] else "")
    page(f"/notizie/{n['slug']}/", f"{n['title']} | Fratelli Rossitti", n["desc"],
         phero(meta, n["title"], n["desc"], n["img"], [("/notizie/", "Notizie"), (None, TIPI_NOTIZIA[n["tipo"]])]) + f"""
<section><div class="wrap narrow prose reveal">
{render_body(n['body'])}
<div class="actions"><a class="btn btn-red" href="/contatti/">Scrivici</a><a class="btn btn-line" href="/notizie/">Tutte le notizie</a></div>
</div></section>
<section class="s-paper2 s-tight"><div class="wrap">
  <div class="head reveal"><span class="kicker">Leggi anche</span></div>
  <div class="posts">{''.join(post_card(p) for p in related)}</div>
</div></section>
""", ld)

# CONTATTI --------------------------------------------------------------------
page("/contatti/", "Contatti e preventivi | Fratelli Rossitti, Tolmezzo (UD)",
     "Chiedi un preventivo per trattamenti antitarlo, restauro o arredamento su misura. Fratelli Rossitti, Via Grialba 39, Tolmezzo (UD). Tel. 0433 2650.",
     phero("Contatti", "La porta della bottega <em>è aperta</em>",
           "Raccontaci cosa devi trattare o realizzare. Con qualche foto possiamo già darti una prima valutazione.",
           "castellerio_0.jpg", [(None, "Contatti")]) + f"""
<section><div class="wrap split" style="align-items:start">
  <form class="form reveal" action="/invia.php" method="post" enctype="multipart/form-data">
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
        <option>Antitarlo: mobile o oggetto</option><option>Antitarlo: travi, tetto, pavimento</option>
        <option>Antitarlo: quadro, carta, tessuto, opera d'arte</option><option>Restauro di un mobile</option>
        <option>Arredamento su misura</option><option>Liuteria</option><option>Altro</option>
      </select></div>
    <div class="field"><label for="msg">Descrivi il lavoro</label><textarea id="msg" name="messaggio" required placeholder="Es. comò dell'Ottocento con fori e polvere sotto i cassetti, circa 120 × 60 cm"></textarea></div>
    <div class="field"><label for="foto">Foto (facoltative)</label><input id="foto" name="foto[]" type="file" accept="image/*" multiple><div class="hint">Fino a 5 immagini, massimo 8 MB in totale.</div></div>
    <div class="hp" aria-hidden="true"><label>Lascia vuoto<input name="sito" tabindex="-1" autocomplete="off"></label></div>
    <div class="field"><label class="consent"><input type="checkbox" name="privacy" required> Ho letto l'<a href="/privacy/">informativa privacy</a> e acconsento al trattamento dei dati per ricevere una risposta.</label></div>
    <button class="btn btn-red" type="submit">Invia la richiesta</button>
  </form>
  <div class="reveal">
    <ul class="contact-list">
      <li><b>Telefono</b><a class="big" href="tel:{BIZ['tel_href']}">{BIZ['tel']}</a><br><a href="tel:{BIZ['tel2_href']}">{BIZ['tel2']}</a></li>
      <li><b>Email</b><a class="big" href="mailto:{BIZ['email']}" style="font-size:1.35rem">{BIZ['email']}</a></li>
      <li><b>Bottega e showroom</b>{BIZ['via']}, {BIZ['cap']} {BIZ['citta']} ({BIZ['prov']})<br>località Pissebus<br><a href="{BIZ['maps']}" rel="noopener">Apri in Google Maps →</a></li>
    </ul>
    <div class="note" style="margin-top:32px"><b>In tutto il Nord-Est.</b> Mobili e oggetti puoi portarli in bottega o prenotare il ritiro; travi e strutture le trattiamo sul posto.</div>
  </div>
</div></section>
""")

page("/grazie/", "Richiesta inviata | Fratelli Rossitti", "Grazie per averci scritto.",
     phero("Grazie", "Richiesta <em>inviata</em>", f"Ti risponderemo il prima possibile. Se è urgente, chiamaci allo {BIZ['tel']}.") +
     '<section class="s-tight"><div class="wrap"><a class="btn btn-line" href="/">Torna alla home</a></div></section>')

page("/privacy/", "Privacy e cookie | Fratelli Rossitti", "Informativa privacy e cookie del sito Fratelli Rossitti.",
     phero("Informativa", "Privacy e cookie", "") + f"""
<section class="s-tight"><div class="wrap narrow">
  <!-- Incollare qui il link/embed dell'informativa iubenda già usata dai vecchi siti -->
  <p>Titolare del trattamento: {BIZ['ragione']}, {BIZ['via']}, {BIZ['cap']} {BIZ['citta']} ({BIZ['prov']}), {BIZ['email']}.</p>
</div></section>""")

page("/404.html", "Pagina non trovata | Fratelli Rossitti", "Pagina non trovata.",
     phero("Errore 404", "Questa pagina <em>non esiste più</em>", "Il sito è stato rinnovato. Prova da qui:") + """
<section class="s-tight"><div class="wrap actions"><a class="btn btn-red" href="/antitarlo/">Trattamenti antitarlo</a><a class="btn btn-line" href="/portfolio/">Lavori</a><a class="btn btn-line" href="/">Home</a></div></section>""")


# ------------------------------------------------------------------ SCRITTURA

def rebase(html):
    """Su GitHub Pages il sito sta in /rossitti/: prefissa i percorsi assoluti."""
    if not BASE:
        return html
    for attr in ('href="/', 'src="/', 'action="/'):
        html = html.replace(attr, attr[:-1] + BASE + "/")
    return html


def out_path(path):
    return DIST / path.lstrip("/") if path.endswith(".html") else DIST / path.lstrip("/") / "index.html"


def write():
    (ROOT / "immagini.json").write_text(json.dumps(USED, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    if PAGES_MODE:
        for path, html in PAGES.items():
            out = out_path(path)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(rebase(html), encoding="utf-8")
        shutil.copy(ROOT / "style.css", DIST / "style.css")
        (DIST / ".nojekyll").write_text("", encoding="utf-8")
        print(f"{len(PAGES)} pagine scritte nella root del repo (GitHub Pages), {len(USED)} immagini")
        return
    DIST.mkdir(parents=True, exist_ok=True)
    for x in DIST.iterdir():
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
    sm = "\n".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{date.today()}</lastmod></url>" for u in urls)
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n',
        encoding="utf-8")
    print(f"{len(PAGES)} pagine scritte in {DIST} ({'anteprima' if PREVIEW else 'definitivo'}), {len(USED)} immagini")


if __name__ == "__main__":
    write()
