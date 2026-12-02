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

from content_extra import (CASI, TECH_DATA, MONITORAGGIO, GIUSEPPE, LIUTERIA_SERVIZI, OROLOGI_IMGS,
                           INTARSI_IMGS, PARTNER, VETRINE, CONCERTO)
from content import (ATTESTATI, CATEGORIE, ESSENZE, NOTIZIE, PORTFOLIO, STORIA,
                     TIPI_NOTIZIA, ZONE)

ROOT = Path(__file__).resolve().parent
DIST = ROOT.parent / "dist"
PAGES_MODE = "--pages" in sys.argv
PREVIEW = "--preview" in sys.argv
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
    # TODO: numero WhatsApp PROVVISORIO (inventato). Sostituire con quello vero.
    "wa": "393330000000", "wa_vis": "333 000 0000",
}

# ------------------------------------------------------------------ IMMAGINI
OLD = "https://www.fratellirossitti.com/sites/default/files/"
RT = "https://www.restaurotecnologico.it/sites/default/files/"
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
    if path.startswith("local:"):
        return "/img/" + path[6:]
    if path.startswith("wm:"):
        return "/img/wm-" + path[3:] + ".jpg"
    if path.startswith("rt:"):
        USED[path] = "rt-" + local_name(path[3:])
        return RT + urllib.parse.quote(path[3:]) if PREVIEW else f"/img/{USED[path]}"
    USED[path] = local_name(path)
    if PREVIEW:
        return OLD + urllib.parse.quote(path)
    return f"/img/{USED[path]}"


LOGO = "logo.png"
VELOXY = "https://www.fratellirossitti.com/Logo%20VELOXY%C2%AE.png"
if not PREVIEW:
    VELOXY = "/img/logo-veloxy.png"  # scaricato da scarica_immagini.py


# ------------------------------------------------------------------ WHATSAPP
WA_SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true" width="22" height="22"><path fill="currentColor" d="M16.04 3C9.07 3 3.4 8.64 3.4 15.59c0 2.22.59 4.4 1.7 6.31L3.3 28.5l6.78-1.77a12.7 12.7 0 0 0 5.96 1.51h.01c6.97 0 12.64-5.65 12.64-12.6C28.69 8.64 23.01 3 16.04 3zm0 23.06h-.01a10.5 10.5 0 0 1-5.35-1.46l-.38-.23-4.02 1.05 1.07-3.91-.25-.4a10.4 10.4 0 0 1-1.6-5.52c0-5.78 4.72-10.48 10.54-10.48 2.82 0 5.46 1.09 7.45 3.07a10.4 10.4 0 0 1 3.08 7.42c0 5.78-4.72 10.46-10.53 10.46zm5.78-7.84c-.32-.16-1.87-.92-2.16-1.02-.29-.11-.5-.16-.71.16-.21.31-.82 1.02-1 1.23-.18.21-.37.24-.69.08-.32-.16-1.34-.49-2.55-1.57-.94-.84-1.58-1.87-1.76-2.18-.18-.32-.02-.49.14-.65.14-.14.32-.37.48-.55.16-.18.21-.32.32-.53.11-.21.05-.4-.03-.55-.08-.16-.71-1.71-.98-2.34-.26-.62-.52-.53-.71-.54h-.61c-.21 0-.55.08-.84.4-.29.31-1.1 1.07-1.1 2.62 0 1.55 1.13 3.04 1.29 3.25.16.21 2.22 3.38 5.38 4.74.75.32 1.34.52 1.8.66.75.24 1.44.21 1.98.13.6-.09 1.87-.76 2.13-1.5.26-.74.26-1.37.18-1.5-.08-.13-.29-.21-.61-.37z"/></svg>')

WA_MSG = {
    "antitarlo": "Buongiorno, vi scrivo dal sito: ho un problema di tarli. Vi mando qualche foto.",
    "restauro": "Buongiorno, vi scrivo dal sito: ho un mobile da restaurare. Vi mando qualche foto.",
    "arredo": "Buongiorno, vi scrivo dal sito: vorrei informazioni per un arredo su misura.",
    "liuteria": "Buongiorno, vi scrivo dal sito per uno strumento ad arco.",
    "generico": "Buongiorno, vi scrivo dal sito dei Fratelli Rossitti.",
}


def wa_link(kind="generico"):
    return f"https://wa.me/{BIZ['wa']}?text=" + urllib.parse.quote(WA_MSG[kind])


def wa_kind(path):
    if path.startswith("/antitarlo") or path.startswith("/notizie/") and "tarl" in path:
        return "antitarlo"
    if path.startswith("/restauro") or path.startswith("/portfolio"):
        return "restauro"
    if path.startswith(("/arredamento", "/falegnameria", "/ebanisteria")):
        return "arredo"
    if path.startswith("/liuteria"):
        return "liuteria"
    return "generico"


def wa_btn(kind="generico", label="Scrivici su WhatsApp", cls="btn btn-wa"):
    return f'<a class="{cls}" href="{wa_link(kind)}" target="_blank" rel="noopener">{WA_SVG}<span>{label}</span></a>'


# ------------------------------------------------------------------ MENU
NAV = [
    ("Antitarlo", "/antitarlo/", [
        ("/antitarlo/", "Trattamenti antitarlo", "microonde, aria calda, anossia"),
        ("/antitarlo/casi/", "Casi reali", "tetti, solai, mobili, un museo: come abbiamo lavorato"),
        ("/antitarlo/sapere/", "Il sapere", "insetti, funghi, umidità, metodi: gli approfondimenti"),
        ("/antitarlo/monitoraggio/", "Monitoraggio", "trappole e controlli dopo il trattamento"),
        ("/antitarlo/carnia/", "Carnia", None), ("/antitarlo/udine/", "Udine e provincia", None), ("/antitarlo/veneto/", "Veneto", None),
    ]),
    ("Bottega", "/falegnameria/", [
        ("/falegnameria/", "La falegnameria", "macchine, reparti, capacità"),
        ("/arredamento-su-misura/", "Arredamento su misura", None),
        ("/restauro/", "Restauro", None),
        ("/liuteria/", "Liuteria", None),
        ("/ebanisteria-intarsio/", "Ebanisteria e intarsio", None),
        ("/portfolio/", "Lavori realizzati", None),
    ]),
    ("La famiglia", "/chi-siamo/", None),
    ("Notizie", "/notizie/", None),
]

FONTS = "https://fonts.bunny.net/css?family=fraunces:300,300i,400,400i,500|source-sans-3:400,600,700|caveat:600|josefin-sans:300&display=swap"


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
        "geo": {"@type": "GeoCoordinates", "latitude": 46.3943058, "longitude": 13.0322022},
        "hasMap": BIZ["maps"],
        "image": SITE + "/img/" + local_name("img-restauro/img-restauro2.jpg"),
        "knowsAbout": ["trattamenti antitarlo", "disinfestazione del legno", "restauro mobili antichi", "arredamento su misura", "liuteria"],
        "sameAs": [BIZ["facebook"], "https://www.turismofvg.it/it/carnia-rotte-musicali/fratelli-rossiti"],
    }]
    blocks += ld if isinstance(ld, list) else ([ld] if ld else [])
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' for b in blocks)
    robots = '<meta name="robots" content="noindex, nofollow">\n' if PAGES_MODE else ""
    og = og_img or SITE + "/img/" + local_name("img-restauro/img-restauro2.jpg")
    return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add("js")</script>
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
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#24170f">
<link rel="preconnect" href="https://fonts.bunny.net">
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/style.css">
{ld_html}
<!-- Qui va lo snippet cookie di iubenda (già in uso sui vecchi siti) e, dopo, Google Analytics -->
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>"""


def header(path):
    def active(href, sub):
        hrefs = [href] + [h for h, _, _ in (sub or [])]
        return any(path.startswith(h) and (h != "/" or path == "/") for h in hrefs)
    items = []
    for label, href, sub in NAV:
        cur = ' aria-current="page"' if active(href, sub) else ""
        if not sub:
            items.append(f'<a class="nav-top" href="{href}"{cur}>{label}</a>')
            continue
        links = "".join(
            f'<a href="{h}"><b>{t}</b>{f"<small>{d}</small>" if d else ""}</a>' for h, t, d in sub)
        items.append(f'<div class="nav-group"><a class="nav-top" href="{href}"{cur}>{label}<span class="caret" aria-hidden="true"></span></a>'
                     f'<div class="nav-drop">{links}</div></div>')
    nav = "\n    ".join(items)
    if path.startswith("/antitarlo"):
        topstrip = f'<span class="ts-long">Il modo più veloce: <b>mandaci le foto dei tarli su WhatsApp</b></span><a href="__WA_LINK__" target="_blank" rel="noopener">{WA_SVG} WhatsApp {BIZ["wa_vis"]}</a>'
    else:
        topstrip = '<span class="ts-long"><b>Tarli in casa?</b> Trattamenti antitarlo senza insetticidi per mobili, travi e opere d’arte</span><a href="/antitarlo/"><span class="ts-short">Tarli in casa? </span>Trattamenti antitarlo →</a>'
    return f"""
<header class="site-header">
<div class="topstrip"><div class="wrap">{topstrip}</div></div>
<div class="wrap">
  <a class="brand" href="/">
    <span class="brand-logo"><img src="{img(LOGO)}" alt="Fratelli Rossitti" width="176" height="46"></span>
    <span class="brand-since">maestri falegnami<br>in Carnia dal 1949</span>
  </a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="nav" id="nav" aria-label="Menu principale">
    {nav}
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
    setTimeout(function(){if(!document.querySelector('.reveal.in'))els.forEach(function(e){e.classList.add('in');});},2500);
  } else els.forEach(function(e){e.classList.add('in');});
  var tlb=document.getElementById('timeline');
  if(tlb){var STEP=258,bs=document.querySelectorAll('.tl-btn');
    var upd=function(){bs[0].disabled=tlb.scrollLeft<5;bs[1].disabled=tlb.scrollLeft+tlb.clientWidth>=tlb.scrollWidth-5;};
    var go=function(dir){var per=Math.max(1,Math.floor((tlb.clientWidth||STEP)/STEP)-1),x0=tlb.scrollLeft,
      max=tlb.scrollWidth-(tlb.clientWidth||0),tg=Math.max(0,Math.min(max,(Math.round(x0/STEP)+dir*per)*STEP)),t0=null;
      tlb.style.scrollSnapType='none';
      var fin=function(){tlb.scrollLeft=tg;tlb.style.scrollSnapType='';upd();};
      var step=function(ts){if(t0===null)t0=ts;var k=Math.min(1,(ts-t0)/350);tlb.scrollLeft=x0+(tg-x0)*(1-Math.pow(1-k,3));if(k<1)requestAnimationFrame(step);};
      requestAnimationFrame(step);setTimeout(fin,450);};
    bs.forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.dir);});});
    tlb.addEventListener('scroll',upd);upd();}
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
      <p><a href="tel:{BIZ['tel_href']}">{BIZ['tel']}</a> · <a href="tel:{BIZ['tel2_href']}">{BIZ['tel2']}</a><br>WhatsApp <a href="https://wa.me/{BIZ['wa']}" target="_blank" rel="noopener">{BIZ['wa_vis']}</a><br><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
    </div>
    <div>
      <h3>Antitarlo</h3>
      <ul>
        <li><a href="/antitarlo/microonde/">Microonde per mobili</a></li>
        <li><a href="/antitarlo/aerotermico-travi/">Aerotermico per travi</a></li>
        <li><a href="/antitarlo/anossia-veloxy/">Anossia VELOXY®</a></li>
        <li><a href="/antitarlo/impregnazione/">Impregnazione</a></li>
        <li><a href="/antitarlo/sapere/">Il sapere: approfondimenti</a></li>
        {zone}
      </ul>
    </div>
    <div>
      <h3>Bottega</h3>
      <ul>
        <li><a href="/falegnameria/">La falegnameria</a></li>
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
<div class="callbar"><a href="tel:{BIZ['tel_href']}">Chiama</a><a class="cb-wa" href="__WA_LINK__" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a><a href="/contatti/">Preventivo</a></div>
<a class="wa-float" href="__WA_LINK__" target="_blank" rel="noopener" aria-label="Scrivici su WhatsApp">{WA_SVG}<span>Scrivici su WhatsApp</span></a>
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
    <a class="btn btn-wa" href="__WA_LINK__" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp</span></a>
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
        elif b[0] in ("img", "imgs"):
            from content_sapere import FOTO as _F
            items = [(b[1], b[2])] if b[0] == "img" else b[1]
            figs = "".join(
                f'<figure><img src="/img/wm-{k}.jpg" alt="{escape(c)}" loading="lazy"><figcaption>{c}'
                f'<span class="credit">Foto: {_F[k][1]}, <a href="{_F[k][3]}" rel="noopener">{_F[k][2]}</a>, Wikimedia Commons</span></figcaption></figure>'
                for k, c in items)
            out.append(f'<div class="guide-figs n{len(items)}">{figs}</div>')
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


TECH_URL = {"microonde": "/antitarlo/microonde/", "aerotermico": "/antitarlo/aerotermico-travi/",
            "anossia": "/antitarlo/anossia-veloxy/", "impregnazione": "/antitarlo/impregnazione/"}


def caso_card(c):
    return (f'<a class="caso reveal" href="/antitarlo/casi/{c["slug"]}/"><img src="{img(c["imgs"][0])}" alt="{escape(c["titolo"])}" loading="lazy">'
            f'<div><span class="tag">{c["tech"]}</span><h3>{c["titolo"]}</h3><p>{c["sotto"]} · {c["luogo"]}</p></div></a>')


def casi_block(sel, title="Casi <em>reali</em>", tone="s-paper2", kicker="Dal cantiere"):
    if not sel:
        return ""
    return f"""
<section class="{tone}"><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">{kicker}</span><h2>{title}</h2></div><a class="btn btn-line" href="/antitarlo/casi/">Tutti i casi</a></div>
  <div class="casi">{''.join(caso_card(c) for c in sel)}</div>
</div></section>"""


def tech_data_block(path):
    d = TECH_DATA.get(path)
    if not d:
        return ""
    pts = "".join(f'<div class="dato"><b>{a}</b><span>{b}</span></div>' for a, b in d["punti"])
    fs = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in d["fasi"])
    return f"""
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Dati tecnici</span><h2>{d['titolo']}</h2></div>
  <div class="dati reveal">{pts}</div>
  <div class="split" style="align-items:start;margin-top:56px">
    <div class="reveal"><h3>Le fasi</h3><ol class="fasi-list">{fs}</ol></div>
    <div class="reveal"><h3>Dove lo usiamo</h3><p class="lead">{d['ambiti']}</p></div>
  </div>
</div></section>"""


def works_by(cat):
    return [w for w in PORTFOLIO if w["cat"] == cat]


def post_card(p, feature=False):
    cls = "post feature reveal" if feature else "post reveal"
    meta = TIPI_NOTIZIA[p["tipo"]] + (f" · {data_it(p['data'])}" if p["data"] else "")
    return (f'<a class="{cls}" href="/notizie/{p["slug"]}/"><img src="{img(p["img"])}" alt="" loading="lazy">'
            f'<div><div class="meta">{meta}</div><h3>{p["title"]}</h3><p>{p["desc"]}</p></div></a>')



# ------------------------------------------------------------------ SEO: titoli e descrizioni a misura di Google
META = {
    "/": ("Trattamenti antitarlo e falegnameria a Tolmezzo | Rossitti",
          "Tarli in mobili, travi o opere d'arte? Li eliminiamo senza insetticidi, con 2 anni di garanzia. Falegnami a Tolmezzo dal 1949: arredo su misura e restauro."),
    "/antitarlo/": ("Trattamento antitarlo senza insetticidi in Friuli | Rossitti",
                    "Tarli in mobili, travi o opere d'arte? Microonde, aria calda e anossia senza insetticidi, controllo con termocamera e 2 anni di garanzia. Da Tolmezzo."),
    "/antitarlo/aerotermico-travi/": ("Tarli nelle travi: trattamento ad aria calda | Rossitti",
                                      "Travi, tetti, solai e parquet con i tarli: li trattiamo sul posto ad aria calda, senza insetticidi e senza smontare. Garanzia 2 anni, Friuli e Nord-Est."),
    "/antitarlo/microonde/": ("Antitarlo a microonde per mobili antichi | Rossitti",
                              "Mobili, cornici e sculture con i tarli: camera a microonde nella bottega di Tolmezzo, oltre 55 °C, senza insetticidi. Ritiro su richiesta, garanzia 2 anni."),
    "/antitarlo/anossia-veloxy/": ("Anossia VELOXY® per opere d'arte e carta | Rossitti",
                                   "Quadri, libri, tessuti e dorature: disinfestazione in anossia con ossigeno sotto lo 0,2%, senza calore né residui. Anche sul posto e durante le mostre."),
    "/antitarlo/impregnazione/": ("Impregnazione antitarlo preventiva per travi | Rossitti", None),
    "/antitarlo/monitoraggio/": ("Monitoraggio degli insetti del legno | Rossitti",
                                 "Trappole a feromoni, trappole alimentari e lampade UV per tenere sotto controllo musei, chiese, archivi e case dopo il trattamento antitarlo."),
    "/antitarlo/sapere/": ("Tarli, termiti e funghi del legno: guida tecnica | Rossitti",
                           "15 approfondimenti con fonti: riconoscere insetti e funghi, umidità e durabilità del legno, microonde, aria calda, anossia e prevenzione."),
    "/antitarlo/casi/": ("Casi reali di trattamenti antitarlo | Rossitti", None),
    "/arredamento-su-misura/": ("Arredamento su misura in legno massiccio | Rossitti",
                                "Cucine, librerie, boiserie e portoni su misura in legno massiccio della Carnia, dal progetto alla posa. Falegnameria artigiana a Tolmezzo dal 1949."),
    "/chi-siamo/": ("La famiglia Rossitti, falegnami a Tolmezzo dal 1949",
                    "Tre generazioni di falegnami, restauratori e liutai a Tolmezzo dal 1949: la storia della famiglia Rossitti, le specie legnose, gli attestati, i partner."),
    "/falegnameria/": ("Falegnameria a Tolmezzo con CNC a 5 assi | Rossitti",
                       "Falegnameria completa in Carnia: CNC a 5 assi, calibratrici, bordatrici, tornio, verniciatura e camera antitarlo. Dal legno grezzo al mobile finito."),
    "/liuteria/": ("Liuteria in Carnia: violini in abete di risonanza | Rossitti",
                   "Violini e strumenti ad arco costruiti e restaurati a Tolmezzo in abete di risonanza dell'Alta Carnia. La storia di Giuseppe, liutaio riconosciuto a Cremona."),
    "/restauro/": ("Restauro mobili antichi e arredi sacri in Friuli | Rossitti",
                   "Restauro conservativo di mobili antichi, altari e arredi sacri, anche con la Soprintendenza. Disinfestazione dai tarli inclusa. Bottega a Tolmezzo (UD)."),
    "/portfolio/": ("Lavori: restauri e mobili su misura | Rossitti", None),
}

SERVIZI = {
    "/antitarlo/microonde/": "Trattamento antitarlo a microonde",
    "/antitarlo/aerotermico-travi/": "Trattamento antitarlo ad aria calda per travi e strutture",
    "/antitarlo/anossia-veloxy/": "Disinfestazione in anossia per opere d'arte",
    "/antitarlo/impregnazione/": "Impregnazione antitarlo preventiva",
    "/antitarlo/monitoraggio/": "Monitoraggio degli insetti del legno",
    "/restauro/": "Restauro di mobili antichi",
    "/arredamento-su-misura/": "Arredamento su misura in legno massiccio",
    "/liuteria/": "Costruzione e restauro di strumenti ad arco",
}


def seo_title(t):
    if len(t) <= 62:
        return t
    parts = [x.strip() for x in t.split(" | ")]
    head = parts[0]
    if len(head) + 11 <= 62:
        return head + " | Rossitti"
    if len(head) <= 62:
        return head
    cut = head[:60].rsplit(" ", 1)[0].rstrip(":,;–-")
    return cut


def seo_desc(d):
    d = re.sub(r"<[^>]+>", "", d)
    if len(d) <= 158:
        return d
    cut = d[:157]
    dot = cut.rfind(". ")
    if dot > 100:
        return cut[:dot + 1]
    return cut.rsplit(" ", 1)[0].rstrip(",;:") + "…"


def breadcrumbs_ld(body):
    m = re.search(r'<div class="crumbs">(.*?)</div>', body)
    if not m:
        return None
    items, pos = [], 1
    for href, txt in re.findall(r'<a href="([^"]+)">([^<]+)</a>', m.group(1)):
        items.append({"@type": "ListItem", "position": pos, "name": txt, "item": SITE + href}); pos += 1
    last = re.sub(r"<[^>]+>", "", m.group(1).rsplit("/", 1)[-1]).strip()
    if last:
        items.append({"@type": "ListItem", "position": pos, "name": last})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


HERO_CTA = ('<div class="actions hero-cta">' + "{wa}" +
            f'<a class="btn btn-white" href="tel:{BIZ["tel_href"]}">Chiama {BIZ["tel"]}</a></div>')

# ------------------------------------------------------------------ PAGINE
PAGES = {}


def page(path, title, desc, body, ld=None, og_img=None):
    if path in META:
        t2, d2 = META[path]
        title = t2 or title
        desc = d2 or desc
    title, desc = seo_title(title), seo_desc(desc)
    lds = ld if isinstance(ld, list) else ([ld] if ld else [])
    bc = breadcrumbs_ld(body)
    if bc:
        lds.append(bc)
    if path in SERVIZI:
        lds.append({"@context": "https://schema.org", "@type": "Service", "serviceType": SERVIZI[path], "name": SERVIZI[path],
                    "provider": {"@type": "LocalBusiness", "name": BIZ["nome"], "telephone": BIZ["tel_href"], "url": SITE + "/"},
                    "areaServed": ["Friuli Venezia Giulia", "Veneto"], "url": SITE + path})
    # pulsanti nella testata delle pagine antitarlo (chi arriva da Google li vede subito)
    if path.startswith("/antitarlo/") and path != "/antitarlo/" and not path.startswith("/antitarlo/sapere/"):
        body = re.sub(r'(<section class="phero">.*?)(\n</div></section>)',
                      lambda m: m.group(1) + "\n  " + HERO_CTA.replace("{wa}", wa_btn("antitarlo", "Mandaci una foto")) + m.group(2),
                      body, count=1, flags=re.S)
    html = head(title, desc, path, lds or None, og_img) + header(path) + body + footer()
    PAGES[path] = html.replace("__WA_LINK__", wa_link(wa_kind(path)))


TECH = [
    ("/antitarlo/microonde/", "Mobili e oggetti", "Microonde", "Q30A8664 copia.jpg",
     "Il sistema più rapido per liberare dai tarli mobili, cornici e sculture, nella nostra camera in bottega."),
    ("/antitarlo/aerotermico-travi/", "Travi e strutture", "Aerotermico", "local:aerotermico-tetto-telo.jpg",
     "Calore controllato per travi, tetti, solai, scale e pavimenti. Portiamo l'impianto da te, senza smontare."),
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
page("/", "Trattamenti antitarlo senza insetticidi e falegnameria in Carnia dal 1949 | Fratelli Rossitti",
     "Trattamenti antitarlo senza insetticidi per mobili, travi e opere d'arte, con due anni di garanzia. Maestri falegnami a Tolmezzo dal 1949: arredamento su misura, restauro, liuteria.",
     f"""
<section class="hero">
  <img src="{img('img-restauro/img-restauro2.jpg')}" alt="Un falegname al banco nella bottega Rossitti di Tolmezzo" fetchpriority="high">
  <div class="wrap">
    <span class="kicker">Tolmezzo · Carnia · dal 1949</span>
    <div class="hero-foot">
      <div>
        <h1>Il legno ha <em>memoria.</em> Noi ce ne prendiamo cura.</h1>
        <p class="lead">Liberiamo mobili, travi e opere d'arte dai tarli <b>senza insetticidi</b>, con <b>due anni di garanzia</b>. E da tre generazioni costruiamo e restauriamo mobili nel legno della Carnia.</p>
        <div class="actions">
          <a class="btn btn-red" href="/antitarlo/">Ho un problema di tarli</a>
          {wa_btn("antitarlo", "Mandaci una foto")}
        </div>
        <div class="chips"><span>Cosa devi trattare?</span>
          <a href="/antitarlo/microonde/">Un mobile</a><a href="/antitarlo/aerotermico-travi/">Travi e tetto</a><a href="/antitarlo/anossia-veloxy/">Un'opera d'arte</a>
        </div>
      </div>
      <div class="hero-stamp"><b>1949</b>Trava di Lauco,<br>poi Tolmezzo</div>
    </div>
  </div>
  <svg class="seal" viewBox="0 0 160 160" aria-hidden="true"><defs><path id="sealc" d="M80,80 m-62,0 a62,62 0 1,1 124,0 a62,62 0 1,1 -124,0"/></defs><circle cx="80" cy="80" r="76" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="80" cy="80" r="46" fill="none" stroke="currentColor" stroke-width=".8"/><text><textPath href="#sealc">Fratelli Rossitti · maestri falegnami · Carnia ·</textPath></text><text class="mid" x="80" y="91" text-anchor="middle">1949</text></svg>
</section>

<!-- 1. ANTITARLO -->
<section class="s-tight"><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">Trattamenti antitarlo</span><h2>Tarli in casa? <em>Scegli cosa salvare</em></h2></div>
  <p style="max-width:40ch;margin:0">Tre tecnologie senza insetticidi, ognuna per un tipo di legno. Prima la diagnosi, poi il trattamento giusto.</p></div>
</div>
<div class="problems">
  <a class="problem" href="/antitarlo/microonde/"><img src="{img('credenza liberty (4).jpg')}" alt="" loading="lazy"><div><span class="hand">mobili e oggetti</span><h3>Un mobile con fori e polvere</h3><p>Camera a microonde in bottega: il legno si scalda dall'interno, uova e larve comprese.</p><span class="go">Microonde →</span></div></a>
  <a class="problem" href="/antitarlo/aerotermico-travi/"><img src="{img('local:aerotermico-tetto-telo.jpg')}" alt="" loading="lazy"><div><span class="hand">travi e strutture</span><h3>Travi, tetto, solaio, pavimento</h3><p>Aria calda portata da noi, sul posto: niente smontaggi, niente chimica in casa.</p><span class="go">Aria calda →</span></div></a>
  <a class="problem" href="/antitarlo/anossia-veloxy/"><img src="{img('img-liuteria/lavorazioneviolino4.jpg')}" alt="" loading="lazy"><div><span class="hand">opere delicate</span><h3>Quadri, carta, tessuti, dorature</h3><p>Anossia VELOXY®: ossigeno sotto lo 0,2%, nessun calore e nessun residuo.</p><span class="go">Anossia →</span></div></a>
</div></section>

<section class="s-paper2"><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Perché fidarsi</span>
    <h2>Il calore, misurato. <em>La garanzia, scritta.</em></h2>
    <ul class="checks">
      <li><b>Nessun insetticida</b>: calore e assenza di ossigeno, sicuri per persone, animali e ambiente</li>
      <li><b>Controllo con la termocamera</b>: verifichiamo che il calore arrivi ovunque, anche nelle parti più spesse</li>
      <li><b>Due anni di garanzia</b> su certificato, con <b>assistenza gratuita</b> per le manutenzioni</li>
      <li><b>Siamo anche restauratori</b>: se il legno è indebolito, lo rimettiamo in sesto nella stessa bottega</li>
    </ul>
    <div class="actions"><a class="btn btn-red" href="/antitarlo/">Tutto sull'antitarlo</a>{wa_btn("antitarlo", "Mandaci le foto")}</div>
  </div>
  <div class="termo-pair reveal">
    <img src="{img('local:termo-mobile.jpg')}" alt="Immagine termica di un mobile durante il trattamento" loading="lazy">
    <img src="{img('local:aerotermico-pavimento.jpg')}" alt="Impianti ad aria calda su un parquet con sovrapposizione termica" loading="lazy">
    <span class="hand">la termocamera non mente</span>
  </div>
</div></section>

<!-- 2. IMMAGINE AZIENDALE -->
<section><div class="wrap">
  <div class="split">
    <div class="reveal">
      <span class="kicker">La famiglia Rossitti</span>
      <h2>Fratelli, figli e nipoti. <em>Tutti</em> nella stessa bottega.</h2>
      <p class="lead">Tutto è cominciato a Trava di Lauco, nel 1949, con un amore sincero per i legni della Carnia.</p>
      <p>Oggi la terza generazione lavora nel laboratorio di Tolmezzo, in località Pissebus: le mani di sempre e un CNC a 5 assi, l'intaglio e la camera a microonde, la filiera del legno locale e un impianto fotovoltaico. Insegniamo il mestiere nelle scuole friulane, tra cui l'ISIS di Tolmezzo, e i violini di Giuseppe sono stati selezionati al Concorso Stradivari.</p>
      <div class="actions"><a class="btn btn-line" href="/chi-siamo/">La nostra storia</a><a class="btn btn-line" href="/liuteria/">La liuteria</a></div>
    </div>
    <div class="split-media reveal"><img src="{img('le mani.png')}" alt="Mani di falegname che tracciano un disegno sul legno" loading="lazy"><span class="tagline">«Le mani sono il luogo dove mente e materia si incontrano.»</span></div>
  </div>
  <div class="facts reveal" style="margin-top:80px">
    <div class="fact"><b>1949</b><span>l'anno in cui tutto è cominciato</span></div>
    <div class="fact"><b>3</b><span>generazioni in bottega</span></div>
    <div class="fact"><b>2 anni</b><span>di garanzia sui trattamenti antitarlo</span></div>
    <div class="fact"><b>14</b><span>specie legnose, dal noce carnico al pino cembro</span></div>
  </div>
</div></section>

<div class="band"><img src="{img('slide-macchine1.jpg')}" alt="" loading="lazy"><blockquote><span>«Diamo importanza a come creiamo i mobili, perché vi accompagneranno per molto, molto tempo.»</span></blockquote></div>

<!-- 3. MOBILI SU MISURA -->
<section><div class="wrap">
  <div class="split rev" style="margin-bottom:56px">
    <div class="reveal">
      <span class="kicker">Mobili su misura</span>
      <h2>Cucine, librerie, armadi. <em>Fatti qui, per te.</em></h2>
      <p>Progettiamo e costruiamo arredi in legno massiccio della filiera locale, tradizionali o di design. Nel laboratorio di Tolmezzo il legno entra grezzo ed esce mobile finito: CNC a 5 assi, calibratrici, bordatrici, tornio, aree di verniciatura. Un solo interlocutore, dall'idea alla posa.</p>
      <p class="hand">vieni a toccare i legni in showroom</p>
      <div class="actions"><a class="btn btn-red" href="/arredamento-su-misura/">Arredamento su misura</a><a class="btn btn-line" href="/falegnameria/">La falegnameria</a></div>
    </div>
    <div class="split-media wide reveal"><img src="{img('img-arredo/cucinallapiazzetta.jpg')}" alt="Cucina su misura in legno antico" loading="lazy"><span class="tagline">Arredo completo in legno antico recuperato</span></div>
  </div>
  <div class="works">{''.join(work_card(w) for w in works_by('su-misura')[:3])}</div>
</div></section>
<div class="woodstrip" style="background-image:url('{img('Noce.png')}')"></div>

<!-- 4. RESTAURO -->
<section class="s-paper2"><div class="wrap split">
  <div class="ba reveal" style="--pos:50%">
    <img src="{img('prima.jpg')}" alt="Comò prima del restauro">
    <img class="after" src="{img('dopo.jpg')}" alt="Comò dopo il restauro">
    <span class="lbl l">Prima</span><span class="lbl r">Dopo</span>
    <span class="bar"></span>
    <input type="range" min="0" max="100" value="50" aria-label="Confronta prima e dopo" oninput="this.parentNode.style.setProperty('--pos',this.value+'%')">
  </div>
  <div class="reveal">
    <span class="kicker">Restauro</span>
    <h2>Il mobile di famiglia, <em>salvato</em></h2>
    <p>Disinfestazione, consolidamento, intarsi e parti mancanti, finiture a gommalacca: restauriamo mobili antichi e arredi sacri, anche sotto il controllo delle Belle Arti. Trascina il cursore sul comò di Cavazzo Carnico.</p>
    <div class="actions"><a class="btn btn-line" href="/restauro/">Il restauro</a>{wa_btn("restauro", "Foto del tuo mobile")}</div>
  </div>
</div></section>

{testimonianze()}

<section class="s-paper2"><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">Guide e notizie</span><h2>Dal nostro <em>quaderno</em></h2></div>
  <a class="btn btn-line" href="/notizie/">Tutte le notizie</a></div>
  <div class="posts">{''.join(post_card(p) for p in ordered[:3])}</div>
</div></section>

{zones_block()}
{cta("Tarli, un mobile da fare, uno da <em>salvare</em>?", "Mandaci due righe e qualche foto, anche su WhatsApp: ti rispondiamo con una prima valutazione.")}
""")


def termo_block(tone="s-dark"):
    figs = "".join(
        f'<figure class="termo reveal"><img src="{img("local:" + f)}" alt="{a}" loading="lazy"><figcaption>{c}</figcaption></figure>'
        for f, a, c in [
            ("termo-mobile.jpg", "Immagine termica di un mobile durante il trattamento", "Un mobile durante il trattamento: il calore copre tutta la struttura, piedi e cornici compresi."),
            ("aerotermico-pavimento.jpg", "Impianti ad aria calda su un pavimento in parquet con sovrapposizione termica", "Impianti ad aria calda su un parquet, in una casa abitata: la termocamera mostra dove arriva il calore."),
            ("termo-pannello.jpg", "Controllo termografico di un pannello", "Controllo termografico di un pannello: le fasce chiare sono le zone più calde."),
            ("termo-pianoforte.jpg", "Controllo termografico su un pianoforte", "Anche gli strumenti si controllano punto per punto: qui un pianoforte."),
        ])
    return f"""
<section class="{tone}"><div class="wrap">
  <div class="split" style="align-items:end;margin-bottom:48px">
    <div class="reveal"><span class="kicker">Il calore, misurato</span><h2>Non ci fidiamo dell'occhio: <em>usiamo la termocamera</em></h2></div>
    <div class="reveal"><p class="lead">La regola dei trattamenti a calore è una sola: la temperatura letale deve arrivare ovunque ci siano larve, anche negli angoli e nelle parti più spesse.</p><p>Per questo durante gli interventi controlliamo le temperature con la termocamera. I colori chiari indicano le zone più calde, quelli scuri le più fredde: se una zona resta indietro, lo vediamo e interveniamo.</p></div>
  </div>
  <div class="termos">{figs}</div>
</div></section>"""


# ANTITARLO (commerciale) ------------------------------------------------------
faq_html, faq_ld = faq_block([
    ("Quanto costa un trattamento antitarlo?", "Dipende da cosa va trattato: per un mobile contano dimensioni e stato; per travi e solai contano i metri, la sezione del legno e l'accessibilità. Mandaci foto e misure dal <a href=\"/contatti/\">modulo</a>: ti diamo una prima valutazione e, per le strutture, fissiamo un sopralluogo."),
    ("Usate prodotti chimici?", "No. Microonde, aria calda e anossia agiscono con il calore o con l'assenza di ossigeno, senza insetticidi. L'impregnazione, quando serve, è una protezione preventiva applicata dopo la disinfestazione."),
    ("Devo lasciare la casa durante il trattamento delle travi?", "Non serve trasferirsi: si lascia libera la zona su cui lavoriamo mentre l'impianto è in funzione. Non restano residui chimici, quindi finito il lavoro si torna a usare gli ambienti."),
    ("Devo portare io il mobile in bottega?", "Puoi portarlo a Tolmezzo oppure prenotare il ritiro. Travi, solai, scale e pavimenti li trattiamo sul posto."),
    ("Il trattamento rovina il legno, la vernice, le dorature?", "La tecnologia viene scelta proprio per non alterare il manufatto: per i materiali delicati al calore usiamo l'anossia. Se il pezzo è già indebolito dai tarli possiamo consolidarlo e restaurarlo."),
    ("I tarli possono tornare?", "Il trattamento elimina gli insetti presenti in tutte le fasi di vita. Un legno disinfestato però non è immune per sempre: per le strutture consigliamo l'impregnazione e per i mobili qualche attenzione all'umidità (trovi tutto nella pagina sulla <a href=\"/antitarlo/sapere/prevenzione/\">prevenzione</a>)."),
    ("In che zona lavorate?", "La bottega è a Tolmezzo (UD). Lavoriamo in Carnia, in provincia di Udine, in tutto il Friuli Venezia Giulia e nel Nord-Est."),
    ("Rilasciate una garanzia?", "Sì: ogni trattamento è accompagnato da un certificato di garanzia valido due anni dalla fine del lavoro, che copre la riuscita della disinfestazione e la protezione da nuove infestazioni. In più c'è un servizio di assistenza gratuito che ti ricorda le manutenzioni."),
])
page("/antitarlo/", "Trattamento antitarlo senza insetticidi in Friuli | Mobili, travi, opere | Fratelli Rossitti",
     "Hai i tarli in un mobile, nelle travi o in un'opera d'arte? Li eliminiamo senza insetticidi: microonde, aria calda, anossia VELOXY®. Bottega a Tolmezzo, interventi in Carnia, Friuli e Nord-Est.",
     f"""
<section class="hero" style="min-height:86vh">
  <img src="{img('Q30A8716 copia.jpg')}" alt="Dettaglio intagliato di una cassa nuziale salvata dai tarli" fetchpriority="high">
  <div class="wrap">
    <div class="crumbs"><a href="/">Home</a> / Antitarlo</div>
    <span class="kicker">Trattamenti antitarlo</span>
    <h1>Hai i tarli? Li fermiamo <em>senza veleni.</em></h1>
    <p class="lead">Mobili, travi, opere d'arte. Siamo falegnami e restauratori: eliminiamo gli insetti e, se serve, rimettiamo in sesto il legno. Con certificato di garanzia.</p>
    <div class="actions">
      {wa_btn("antitarlo", "Mandaci una foto su WhatsApp")}
      <a class="btn btn-white" href="tel:{BIZ['tel_href']}">Chiama {BIZ['tel']}</a>
    </div>
  </div>
</section>

<section class="s-tight"><div class="wrap">
  <div class="head reveal"><span class="kicker">Qual è il tuo caso?</span><h2>Scegli cosa devi <em>salvare</em></h2></div>
</div>
<div class="problems">
  <a class="problem" href="/antitarlo/microonde/"><img src="{img('credenza liberty (4).jpg')}" alt="" loading="lazy"><div><span class="hand">mobili e oggetti</span><h3>Un mobile con fori e polvere</h3><p>Comò, credenze, sedie, cornici, sculture. Lo trattiamo nella camera a microonde in bottega.</p><span class="go">Microonde →</span></div></a>
  <a class="problem" href="/antitarlo/aerotermico-travi/"><img src="{img('local:aerotermico-tetto-telo.jpg')}" alt="" loading="lazy"><div><span class="hand">travi e strutture</span><h3>Travi, tetto, solaio, pavimento</h3><p>Portiamo da te l'impianto ad aria calda: niente smontaggi, niente chimica in casa.</p><span class="go">Aria calda →</span></div></a>
  <a class="problem" href="/antitarlo/anossia-veloxy/"><img src="{img('img-liuteria/lavorazioneviolino4.jpg')}" alt="" loading="lazy"><div><span class="hand">opere delicate</span><h3>Quadri, carta, tessuti, dorature</h3><p>Per ciò che non sopporta il calore: anossia controllata VELOXY®, ossigeno sotto lo 0,2%.</p><span class="go">Anossia →</span></div></a>
</div></section>

<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Prima e dopo</span>
    <h2>Disinfestato <em>e restaurato</em></h2>
    <p class="lead">Comò a ribalta in noce con intarsio a festoni, da Cavazzo Carnico.</p>
    <p>Trattamento antitarlo a microonde, poi restauro strutturale e conservativo nello stesso laboratorio. Trascina il cursore per confrontare.</p>
    <p class="hand">un solo laboratorio, dalla larva alla lucidatura</p>
  </div>
  <div class="ba reveal" style="--pos:50%">
    <img src="{img('prima.jpg')}" alt="Comò prima del restauro">
    <img class="after" src="{img('dopo.jpg')}" alt="Comò dopo il restauro">
    <span class="lbl l">Prima</span><span class="lbl r">Dopo</span>
    <span class="bar"></span>
    <input type="range" min="0" max="100" value="50" aria-label="Confronta prima e dopo" oninput="this.parentNode.style.setProperty('--pos',this.value+'%')">
  </div>
</div></section>

{termo_block("s-paper2")}
{casi_block(CASI[:3], "Tetti, solai, <em>un museo</em>", "", "Casi reali")}
<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Come lavoriamo</span><h2>Dalla foto al <em>certificato</em></h2></div>
  <div class="steps steps-4">
    <div class="step reveal"><h3>Ci scrivi</h3><p>Due righe e qualche foto dei fori e della polvere. Spesso basta per una prima valutazione.</p></div>
    <div class="step reveal"><h3>Diagnosi</h3><p>Capiamo che insetto è, se l'attacco è attivo e in che ambiente vive il legno. Per le strutture, sopralluogo.</p></div>
    <div class="step reveal"><h3>Trattamento</h3><p>In bottega o sul posto, con la tecnologia giusta per quel legno. Senza insetticidi.</p></div>
    <div class="step reveal"><h3>Garanzia</h3><p>Certificato di garanzia di due anni, assistenza gratuita e, se serve, restauro o impregnazione.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="split reveal">
    <div>
      <span class="kicker">Garanzia</span>
      <h2>Due anni di garanzia, <em>per iscritto</em></h2>
      <p class="lead">Ogni trattamento è accompagnato da un certificato di garanzia valido <b>due anni</b> dalla data di completamento del lavoro.</p>
      <ul class="checks">
        <li><b>Cosa copre</b>: la riuscita della disinfestazione, il mantenimento dello stato di assenza di infestanti e la protezione da ulteriori infestazioni incrociate</li>
        <li><b>Cosa ti chiediamo</b>: conservare il bene in un ambiente salubre e idoneo e fare le manutenzioni periodiche che ti indichiamo</li>
        <li><b>Servizio assistenza gratuito</b>: ti accompagniamo nel tempo e ti ricordiamo noi le scadenze della manutenzione ordinaria</li>
      </ul>
      <p class="hand">non una promessa: un documento</p>
    </div>
    <figure class="cert-preview"><img src="{img('local:certificato-garanzia.jpg')}" alt="Fac-simile del certificato di garanzia di due anni" loading="lazy"><figcaption>Fac-simile del certificato</figcaption></figure>
  </div>
</div></section>

<section class="s-paper2"><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Perché noi</span>
    <h2>Disinfestatori che sono anche <em>restauratori</em></h2>
    <ul class="checks">
      <li>Nessun insetticida: tecnologie sicure per persone, animali e ambiente</li>
      <li>Camera a microonde fissa in bottega dal 2007</li>
      <li>Restauri eseguiti anche sotto il controllo delle Belle Arti</li>
      <li>Tre generazioni di falegnami: conosciamo il legno prima ancora dei tarli</li>
    </ul>
    <div class="badges"><img src="{VELOXY}" alt="Sistema VELOXY®" loading="lazy"></div>
  </div>
  <div class="reveal">
    <span class="kicker">Vuoi capire di più?</span>
    <h3>Il sapere, per chi vuole andare a fondo</h3>
    <p>Abbiamo raccolto in una sezione dedicata quello che sappiamo sui tarli e sui trattamenti, con le fonti scientifiche: come riconoscere gli insetti dai fori, come vivono, a che temperatura muoiono, quando serve l'anossia.</p>
    <div class="actions"><a class="btn btn-line" href="/antitarlo/sapere/">Entra nel sapere</a></div>
  </div>
</div></section>


<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">Non solo privati</span><h2>Antitarlo per professionisti <em>ed enti</em></h2><p class="lead">Lavoriamo spesso al fianco di chi gestisce o trasforma edifici e collezioni.</p></div>
  <div class="grid g4">
    <div class="reveal"><span class="num">I</span><h3>Imprese edili e architetti</h3><p>Ristrutturazioni con travi a vista, tetti e solai da recuperare: disinfestazione in cantiere e, se serve, impregnazione e consolidamento.</p></div>
    <div class="reveal"><span class="num">II</span><h3>Parrocchie e Soprintendenza</h3><p>Altari, battisteri, tabernacoli, cantorie: interventi su arredi sacri anche sotto il controllo delle Belle Arti.</p></div>
    <div class="reveal"><span class="num">III</span><h3>Musei, archivi, collezioni</h3><p>Anossia controllata per opere, documenti e tessuti, senza calore e senza residui.</p></div>
    <div class="reveal"><span class="num">IV</span><h3>Falegnamerie e antiquari</h3><p>Bonifica di mobili e tavole di recupero prima della lavorazione o della vendita.</p></div>
  </div>
</div></section>
<section><div class="wrap split">
  <div class="split-media reveal"><img src="{img('legno-numerato-ridotta.jpg')}" alt="Tavole di legno di recupero numerate" loading="lazy"><span class="tagline">Legno antico, ma sano</span></div>
  <div class="reveal">
    <span class="kicker">Legno di recupero</span>
    <h2>Tavole antiche per la casa nuova, <em>senza ospiti</em></h2>
    <p>Rivestimenti, soffitti, pavimenti e mobili in legno di recupero hanno un fascino unico, ma possono portare in casa tarli o termiti. Le tavole passano dalla nostra camera a microonde prima di essere lavorate o posate.</p>
    <blockquote class="quote-light">«Un grande risultato estetico, con la certezza di non portare dentro casa tarli o termiti.» <cite>Franco P.</cite></blockquote>
  </div>
</div></section>
{testimonianze()}
{zones_block()}
<section><div class="wrap narrow">
  <div class="reveal"><span class="kicker">Domande pratiche</span><h2>Quello che ci chiedono <em>tutti</em></h2></div>
  {faq_html}
</div></section>
{cta("Hai visto <em>tarli</em> o tracce sospette?", "Mandaci una foto dal modulo di contatto: ti diciamo come procedere.")}
""", faq_ld)

ANTI = ("/antitarlo/", "Antitarlo")




# Approfondimenti per le pagine dei singoli trattamenti -----------------------------
def tech_extra(quando, svolge, preparare, dipende, faqs, sapere_slug, sapere_tit):
    q = "".join(f"<li>{x}</li>" for x in quando)
    st = "".join(f'<div class="step reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in svolge)
    pr = "".join(f"<li>{x}</li>" for x in preparare)
    dp = "".join(f"<li>{x}</li>" for x in dipende)
    fh, fld = faq_block(faqs)
    html = f"""
<section class="s-paper2"><div class="wrap split" style="align-items:start">
  <div class="reveal"><span class="kicker">Quando sceglierlo</span><h2>È il trattamento <em>giusto</em> se…</h2><ul class="checks">{q}</ul></div>
  <div class="reveal">
    <span class="kicker">Prima di cominciare</span><h3>Cosa ti chiediamo</h3><ul class="checks">{pr}</ul>
    <h3 style="margin-top:1.4em">Tempi e costi dipendono da</h3><ul class="checks">{dp}</ul>
  </div>
</div></section>
<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Come si svolge</span><h2>L'intervento, <em>passo per passo</em></h2></div>
  <div class="steps steps-4">{st}</div>
</div></section>
<section><div class="wrap split" style="align-items:start">
  <div class="reveal"><span class="kicker">Domande</span><h2>Le risposte <em>pratiche</em></h2>
    <p>Hai un caso particolare? Mandaci una foto: è il modo più rapido per avere una risposta.</p>
    <div class="actions">{wa_btn("antitarlo", "Mandaci le foto su WhatsApp")}</div>
    <p style="margin-top:28px"><span class="hand">vuoi capire la tecnica?</span><br><a href="/antitarlo/sapere/{sapere_slug}/">{sapere_tit} →</a></p>
  </div>
  <div class="reveal">{fh}</div>
</div></section>"""
    return html, fld


TECH_EXTRA = {}
TECH_EXTRA["/antitarlo/microonde/"] = tech_extra(
    ["si tratta di un mobile, una sedia, una cornice, una scultura o un oggetto che si può spostare",
     "vedi fori rotondi piccoli e polvere sottile sotto o dentro il mobile",
     "il pezzo va anche restaurato: disinfestazione e restauro avvengono nello stesso laboratorio",
     "hai comprato o recuperato un mobile e non vuoi portare tarli in casa",
     "hai tavole di recupero da usare per rivestimenti o arredi"],
    [("Valutazione", "Dalle foto o in bottega capiamo l'insetto, lo stato del legno e se ci sono metalli o dorature da proteggere."),
     ("Ritiro o consegna", "Porti il mobile a Tolmezzo o organizziamo il ritiro."),
     ("Trattamento in camera", "Il legno viene riscaldato dall'interno fino a una temperatura letale per uova, larve e adulti."),
     ("Riconsegna", "Con certificato di garanzia; se vuoi, prima passa dal restauro.")],
    ["qualche foto del mobile, dei fori e della polvere", "le misure indicative", "il comune in cui si trova, se serve il ritiro"],
    ["dimensioni e numero dei pezzi", "presenza di metalli, dorature, parti delicate", "eventuale ritiro e restauro"],
    [("Il mobile resta danneggiato dal calore?", "Il trattamento è condotto in modo controllato proprio per non alterare il legno. Le parti delicate (metalli, dorature, incollaggi) vengono valutate prima e, se serve, protette o trattate con un altro metodo."),
     ("Devo svuotare i cassetti?", "Sì, il mobile va consegnato vuoto. Togli anche vetri e oggetti fragili se possibile."),
     ("Quanto tempo resta in bottega?", "Il trattamento in sé è rapido; i tempi complessivi dipendono dal calendario e dall'eventuale restauro. Te li indichiamo nel preventivo."),
     ("Tratti anche oggetti non in legno?", "La camera accoglie anche manufatti tessili. Per carta, quadri e materiali sensibili al calore consigliamo l'anossia.")],
    "calore-e-microonde", "Calore e microonde: la fisica del trattamento")

TECH_EXTRA["/antitarlo/aerotermico-travi/"] = tech_extra(
    ["i tarli sono in travi, tetti, solai, capriate, scale, pavimenti o rivestimenti fissi",
     "vedi fori ovali grandi su legno di abete, pino o larice (possibile capricorno delle case)",
     "senti rosicchiare nelle travi o trovi polvere che ricompare dopo la pulizia",
     "stai ristrutturando una casa con travi a vista o uno stavolo",
     "devi trattare arredi sacri o strutture storiche che non si possono smontare"],
    [("Sopralluogo", "Guardiamo le strutture, l'estensione dell'attacco, l'umidità degli ambienti e lo stato del legno."),
     ("Preparazione", "Si libera la zona di lavoro e si proteggono gli elementi che non vanno scaldati."),
     ("Trattamento", "Aria calda controllata sulla struttura, finché il calore raggiunge il cuore del legno."),
     ("Protezione", "Certificato di garanzia e, se consigliato, impregnazione preventiva.")],
    ["foto delle travi da vicino (fori, polvere) e da lontano (l'ambiente)", "le misure indicative o i metri quadri del solaio o del tetto", "come si accede alla zona (soffitta, sottotetto, ambiente abitato)"],
    ["metri e sezione delle travi", "accessibilità della zona e lavori di preparazione", "estensione e gravità dell'attacco", "eventuale impregnazione o consolidamento"],
    [("Devo lasciare la casa?", "Non serve trasferirsi: si lascia libera la zona trattata mentre l'impianto è in funzione. Non restano residui chimici, quindi finito il lavoro si torna a usare gli ambienti."),
     ("Bisogna smontare il soffitto o il tetto?", "No, il trattamento si fa con la struttura in opera. In base al sopralluogo può servire liberare o proteggere alcune zone."),
     ("La trave è ancora sicura?", "Dipende da quanto è avanzato il danno. Durante il sopralluogo valutiamo anche lo stato del legno; se una trave è indebolita lo diciamo e indichiamo come intervenire."),
     ("I tarli possono tornare?", "Il calore elimina gli insetti presenti ma non lascia protezione. Per questo, sulle strutture, consigliamo l'impregnazione dopo il trattamento.")],
    "calore-e-microonde", "Perché il calore deve arrivare al cuore della trave")

TECH_EXTRA["/antitarlo/anossia-veloxy/"] = tech_extra(
    ["l'oggetto è dipinto, dorato o laccato", "si tratta di carta, libri, documenti, archivi", "ci sono tessuti, arazzi, costumi, pelle o cuoio",
     "l'oggetto unisce materiali diversi che reagirebbero male al calore", "è un'opera di pregio di una collezione, di una parrocchia o di un ente"],
    [("Valutazione", "Materiali, dimensioni e stato dell'opera, e se serve il coordinamento con la Soprintendenza."),
     ("Confezionamento", "L'opera viene chiusa in un involucro a tenuta."),
     ("Anossia", "L'ossigeno viene portato sotto lo 0,2% e mantenuto per il tempo necessario."),
     ("Riconsegna", "L'opera torna intatta, senza residui, con la documentazione del trattamento.")],
    ["foto dell'opera e dei punti attaccati", "materiali e dimensioni", "eventuali vincoli di tutela"],
    ["dimensioni e numero degli oggetti", "durata necessaria del trattamento", "eventuale trasporto e confezionamento"],
    [("Quanto dura un trattamento in anossia?", "Più del calore: il tempo dipende dall'insetto, dalla temperatura e dall'umidità, e per le specie più resistenti la letteratura indica fino a sei settimane."),
     ("Rovina i colori o le dorature?", "Gli studi del Politecnico di Milano su legni con finiture tradizionali, tra cui dorature e tempere, hanno mostrato che il trattamento anossico non danneggia le superfici."),
     ("Lo usate anche per i mobili?", "Sì, quando il mobile ha parti delicate o finiture preziose. Per i mobili comuni la soluzione più rapida è la microonde.")],
    "anossia", "Anossia: cosa dicono gli studi")

TECH_EXTRA["/antitarlo/impregnazione/"] = tech_extra(
    ["hai appena disinfestato travi, tetti o solai", "il legno è esposto in ambienti non riscaldati (sottotetti, stavoli, porticati)",
     "vuoi una manutenzione preventiva delle travature di casa", "usi legno di recupero per strutture o rivestimenti"],
    [("Sopralluogo", "Valutiamo il tipo di legno, lo stato delle superfici e l'esposizione."),
     ("Scelta del metodo", "Impregnazione tradizionale, in superficie, o forzata, in profondità."),
     ("Applicazione", "Il prodotto protettivo viene applicato senza alterare la struttura e l'aspetto del legno."),
     ("Manutenzione", "Ti diciamo come e quando controllare le strutture negli anni.")],
    ["foto delle strutture", "metri indicativi", "se il legno è stato già trattato e quando"],
    ["superficie e accessibilità", "metodo tradizionale o forzato", "stato e finitura del legno"],
    [("L'impregnazione sostituisce la disinfestazione?", "No: previene nuovi attacchi, ma non elimina con certezza le larve già presenti in profondità. Per questo la applichiamo dopo il trattamento."),
     ("Cambia il colore del legno?", "Il prodotto viene scelto per non alterare l'aspetto. Su finiture particolari facciamo prima una prova.")],
    "prevenzione", "Prevenzione e conservazione del legno")



def tech_page(path, title, desc, kicker, h1, lead, hero, body, cta_args=()):
    extra, ld = TECH_EXTRA.get(path, ("", None))
    if path in ("/antitarlo/microonde/", "/antitarlo/aerotermico-travi/"):
        extra = termo_block("") + extra
    tkey = [k for k, v in TECH_URL.items() if v == path]
    extra = tech_data_block(path) + extra + casi_block([c for c in CASI if tkey and tkey[0] in c["techs"]][:3],
                                                     "Casi con <em>questa tecnologia</em>")
    page(path, title, desc, phero(kicker, h1, lead, hero, [ANTI, (None, kicker.split(" · ")[-1])]) + body + extra + cta(*cta_args), ld)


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
    <ul class="checks"><li>Nessun prodotto chimico, nessun odore</li><li>Tempi rapidi e certi</li><li>Garanzia scritta di due anni e assistenza gratuita</li><li>Restauro del pezzo dopo il trattamento, se serve</li></ul>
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
          "local:aerotermico-tetto-telo.jpg", f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Come funziona</span>
    <h2>Il calore arriva <em>dove serve</em></h2>
    <p>Portiamo l'impianto direttamente da te. Aria calda controllata viene indirizzata sulla struttura e il calore penetra nel legno fino a eliminare i tarli in tutte le fasi del loro ciclo vitale.</p>
    <p>Non si usano insetticidi e non servono lunghi isolamenti degli ambienti: meno disagi per te e per la tua famiglia.</p>
    <ul class="checks"><li>Intervento in loco, senza smontare</li><li>Nessun residuo chimico in casa</li><li>Adatto anche a strutture storiche e arredi sacri</li><li>Garanzia scritta di due anni e assistenza gratuita</li></ul>
  </div>
  <div class="split-media reveal"><img src="{img('local:aerotermico-tetto-telo.jpg')}" alt="Tetto avvolto dal telo con i tubi dell'impianto ad aria calda" loading="lazy"><span class="tagline">Un tetto in trattamento: il telo trattiene il calore portato dai tubi</span></div>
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
{casi_block([c for c in CASI if (z['slug'] == 'carnia' and 'Pesariis' in c['luogo']) or (z['slug'] == 'udine' and c['luogo'] == 'Udine')] + [c for c in CASI if c['slug'] == 'tetto-e-travature'], "Lavori <em>vicino a te</em>")}
{testimonianze()}
{cta(f"Antitarlo {prep} {z['nome']}: <em>scrivici</em>", "Mandaci qualche foto e il comune in cui si trova il manufatto: ti rispondiamo con una prima valutazione.")}
""")

rest_faq_html, rest_faq_ld = faq_block([('Conviene restaurare un mobile vecchio?', 'Dipende dal valore storico, affettivo ed economico e dallo stato del legno. Dalle foto ti diciamo onestamente se ne vale la pena e quale intervento ha senso.'), ('Il mobile ha i tarli: si può restaurare?', 'Sì, ma prima va disinfestato. Lo facciamo nella nostra camera a microonde, poi passiamo al restauro nello stesso laboratorio.'), ('Venite a prendere il mobile?', 'Puoi portarlo a Tolmezzo o possiamo organizzare il ritiro e la riconsegna.'), ('Quanto tempo ci vuole?', "Dipende dall'intervento e dal calendario della bottega: te lo indichiamo nel preventivo."), ('Restaurate anche arredi di chiese e beni tutelati?', 'Sì: altari, battisteri, tabernacoli, anche con interventi seguiti dalla Soprintendenza.')])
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

<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">Cosa facciamo</span><h2>Ogni mobile ha <em>il suo restauro</em></h2></div>
  <div class="reparti reveal">
    <div class="reparto"><span class="ico">01</span><h3>Restauro conservativo</h3><p>Si conserva il più possibile di originale: pulitura, consolidamento, integrazione delle parti mancanti solo dove serve.</p></div>
    <div class="reparto"><span class="ico">02</span><h3>Disinfestazione inclusa</h3><p>Se il mobile ha i tarli, prima passa dalla camera a microonde: nessun restauro dura se gli insetti sono ancora dentro.</p></div>
    <div class="reparto"><span class="ico">03</span><h3>Consolidamento strutturale</h3><p>Incastri allentati, piedi che cedono, fondi e cassetti da rifare: rimettiamo in sesto la struttura con tecniche da falegname.</p></div>
    <div class="reparto"><span class="ico">04</span><h3>Intarsi, intagli e parti mancanti</h3><p>Ricostruiamo piallacci, intarsi, modanature e parti tornite, anche con il tornio e la misurazione digitale.</p></div>
    <div class="reparto"><span class="ico">05</span><h3>Finiture tradizionali</h3><p>Gommalacca con lucidatura alla francese, cere, colori d'epoca: per valorizzare, non per coprire.</p></div>
    <div class="reparto"><span class="ico">06</span><h3>Riproduzioni fedeli</h3><p>Quando un mobile non c'è più o serve un pezzo gemello, lo ricostruiamo fedele all'originale in noce carnico, abete, acero.</p></div>
  </div>
</div></section>
<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Come funziona</span><h2>Dal primo contatto <em>alla riconsegna</em></h2></div>
  <div class="steps steps-4">
    <div class="step reveal"><h3>Le foto</h3><p>Mandaci qualche foto, anche da WhatsApp, e due righe sulla storia del mobile.</p></div>
    <div class="step reveal"><h3>La valutazione</h3><p>In bottega o da te valutiamo lo stato, i tarli, cosa conservare e cosa ricostruire.</p></div>
    <div class="step reveal"><h3>Il preventivo</h3><p>Ti diciamo cosa faremo, con quali tecniche e in quali tempi.</p></div>
    <div class="step reveal"><h3>Il restauro</h3><p>Disinfestazione, consolidamento, finitura. Il mobile torna a casa pronto a durare.</p></div>
  </div>
</div></section>
<section><div class="wrap narrow"><div class="reveal"><span class="kicker">Domande</span><h2>Prima di <em>restaurare</em></h2></div>{rest_faq_html}<script type="application/ld+json">{json.dumps(rest_faq_ld, ensure_ascii=False)}</script></div></section>

{cta("Hai un mobile antico <em>da recuperare</em>?", "Mandaci qualche foto: ti diamo una prima idea dell'intervento.")}
""")

arr_faq_html, arr_faq_ld = faq_block([('Posso vedere legni e finiture dal vivo?', 'Sì, nello showroom di Tolmezzo, in località Pissebus. Chiamaci o scrivici su WhatsApp per fissare la visita.'), ('Lavorate su progetto del mio architetto?', "Sì: realizziamo da disegni e file 3D, e possiamo collaborare con il tuo progettista dall'inizio."), ('Che legno usate?', 'Soprattutto essenze della filiera locale (noce carnico, ciliegio, abete, larice, cembro…) e, su richiesta, legno antico di recupero disinfestato.'), ('Fate anche la posa?', 'Sì, il montaggio lo seguono le stesse persone che hanno costruito il mobile.')])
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

<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">Cosa realizziamo</span><h2>Dalla cucina <em>al portone</em></h2></div>
  <div class="grid g4">
    <div class="reveal"><h3>Cucine</h3><p>In legno massello, laccate o miste, con interni in abete e frontali in ciliegio, noce, rovere.</p></div>
    <div class="reveal"><h3>Librerie e boiserie</h3><p>Pareti attrezzate, studi, rivestimenti in doghe di noce di nostra produzione.</p></div>
    <div class="reveal"><h3>Armadi, letti, tavoli</h3><p>Camere e zone giorno su misura, tradizionali carniche o di design.</p></div>
    <div class="reveal"><h3>Porte e portoni</h3><p>Portoni padronali e porte in legno massiccio, anche con legno antico.</p></div>
  </div>
</div></section>
<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Come lavoriamo</span><h2>Dall'idea <em>alla posa</em></h2></div>
  <div class="steps steps-4">
    <div class="step reveal"><h3>Ascolto e misure</h3><p>Un incontro in showroom a Tolmezzo o da te: come vivi lo spazio, cosa ti serve, le misure.</p></div>
    <div class="step reveal"><h3>Progetto</h3><p>Proposta, legni e finiture. Lavoriamo anche sui disegni e i file 3D del tuo architetto.</p></div>
    <div class="step reveal"><h3>Produzione</h3><p>In falegnameria: CNC, calibratrici, bordatrici, banco. Tutto sotto lo stesso tetto.</p></div>
    <div class="step reveal"><h3>Posa</h3><p>Montiamo noi, con le stesse persone che l'hanno costruito.</p></div>
  </div>
</div></section>
<section><div class="wrap split" style="align-items:start">
  <div class="reveal">
    <span class="kicker">Legni e finiture</span>
    <h2>Scegli il legno, <em>noi lo conosciamo</em></h2>
    <p>Noce carnico, ciliegio, rovere, abete, larice, cembro e altre essenze della filiera locale, o legno antico di recupero disinfestato. Finiture a olio, cera, gommalacca o laccate.</p>
    <p><a href="/chi-siamo/">Le 14 specie legnose che lavoriamo →</a></p>
    <p class="hand">vieni a toccare i legni in showroom</p>
  </div>
  <div class="reveal">{arr_faq_html}<script type="application/ld+json">{json.dumps(arr_faq_ld, ensure_ascii=False)}</script></div>
</div></section>

{cta("Stai progettando una casa <em>o un locale</em>?", "Raccontaci il progetto, anche solo con uno schizzo e qualche misura.")}
""")

# LIUTERIA ---------------------------------------------------------------------
fasi_img = "".join(f'<figure class="reveal"><img src="{img(f"img-liuteria/lavorazioneviolino{i}.jpg")}" alt="Fase di lavorazione di un violino" loading="lazy"></figure>' for i in range(1, 6))
page("/liuteria/", "Liuteria in Carnia: violini in abete di risonanza | Fratelli Rossitti, Tolmezzo",
     "La liuteria Rossitti di Tolmezzo: violini e strumenti ad arco costruiti e restaurati a mano con abete di risonanza dell'Alta Carnia. La storia di Giuseppe e Gilberto, le fasi di costruzione, il legno, i riconoscimenti.",
     phero("Liuteria", "Quando un albero <em>diventa musica</em>",
           "La liuteria è il culmine del mestiere di falegname. Da noi è cominciata con Giuseppe, falegname diventato liutaio, e continua con il figlio Gilberto.",
           "img-liuteria/liutaioGiuseppe.jpg", [(None, "Liuteria")]) + f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Giuseppe</span>
    <h2>Un falegname che ascoltava <em>il legno</em></h2>
    <p class="dropcap">Giuseppe Rossitti, nato a Trava di Lauco nel 1936, era un maestro falegname e intagliatore. Il suo primo violino nasce nel 1976, dopo il terremoto: nel clima della ricostruzione, l'idea di «far cantare di allegria e speranza anche il legno».</p>
    <p>In Carnia la liuteria era quasi sconosciuta. Giuseppe impara da autodidatta, contando sulle abilità di scultore e falegname e andando a «rubare il mestiere» dai pochi liutai della regione: a volte, trovata chiusa la bottega dopo decine di chilometri, restava ore fuori a scrutare dalle grate per capire a cosa servisse un attrezzo sul banco.</p>
    <p>Fino alla consacrazione alla 9ª Triennale internazionale di Cremona, nel 2000.</p>
  </div>
  <div class="split-media reveal"><img src="{img('img-liuteria/violinopremiato1.jpg')}" alt="Violino di Giuseppe Rossitti" loading="lazy"><span class="tagline">Un violino di Giuseppe, selezionato al Concorso Stradivari</span></div>
</div></section>
<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Il percorso di Giuseppe</span><h2>Da intagliatore <em>a liutaio riconosciuto</em></h2></div>
  <ol class="vtimeline reveal">{''.join(f"<li><b>{a}</b><p>{t}</p></li>" for a, t in GIUSEPPE)}</ol>
</div></section>

<section class="s-paper2"><div class="wrap split rev">
  <div class="reveal">
    <span class="kicker">Gilberto</span>
    <h2>I sabati <em>nello stanzin</em></h2>
    <p>A Giuseppe mancava una cosa: saper suonare i suoi violini, che senza un musicista gli sembravano muti. Così fece studiare violino al figlio Gilberto, che arrivò fino agli esami di quinto anno in conservatorio e lo aiutava nella messa a punto acustica degli strumenti. Poi la scelta: l'azienda di famiglia, con l'impegno di portare avanti la liuteria.</p>
    <p>Gilberto è cresciuto nella stanza della liuteria, il «stanzin», dove il padre passava i sabati mattina e lo reclutava come assistente, spesso contrariato perché sottratto ai giochi. Oggi è lui a creare e restaurare gli strumenti ad arco, seguendo ogni passaggio: dalla scelta del legno, soprattutto abete di risonanza delle foreste dell'Alta Carnia, alla verniciatura e alla montatura delle corde.</p>
    <p class="hand">ricordi e accordi, ancora da stringere</p>
    <p><a href="/notizie/stanzin-di-bepo-e-gilberto/">Leggi il racconto di Gilberto →</a></p>
  </div>
  <div class="polaroids reveal" style="justify-content:flex-start">
    <figure class="polaroid"><img src="{img('liutaio fb_1.jpg')}" alt="Gilberto Rossitti al lavoro" loading="lazy"><figcaption>nello stanzin</figcaption></figure>
    <figure class="polaroid"><img src="{img('viola fb.jpg')}" alt="Una viola in lavorazione" loading="lazy"><figcaption>una viola, quasi finita</figcaption></figure>
  </div>
</div></section>

<section><div class="wrap split" style="align-items:start">
  <div class="reveal">
    <span class="kicker">Il legno</span>
    <h2>L'abete di risonanza <em>dell'Alta Carnia</em></h2>
    <p>Per la tavola armonica, il piano del violino che vibra e fa suonare lo strumento, si usa l'abete rosso (<i>Picea abies</i>) di risonanza: alberi cresciuti lentamente in quota, con anelli stretti e regolari, senza nodi né difetti. È un legno raro: ne nasce poco e solo in alcune foreste alpine <sup><a href="https://www.provincia.tn.it/News/Approfondimenti/Il-legno-di-risonanza" rel="noopener">fonte</a></sup>.</p>
    <p>Il tronco va segato radialmente, in modo che gli anelli risultino verticali nella tavola, e poi stagionato a lungo prima di essere lavorato <sup><a href="https://www.provincia.tn.it/News/Approfondimenti/Il-legno-di-risonanza" rel="noopener">fonte</a></sup>. Uno studio del CNR-IBE su centinaia di violini antichi ha confermato la preferenza dei grandi liutai per abete d'alta quota con anelli sottili e regolari <sup><a href="https://www.agi.it/scienza/news/2026-02-11/violini-stradivari-legno-alpi-val-di-fiemme-35532108/" rel="noopener">fonte</a></sup>.</p>
    <p>Per fondo, fasce e manico si usa l'acero, spesso marezzato; per la tastiera l'ebano.</p>
  </div>
  <div class="reveal">
    <img src="{img('Abete di risonanza.png')}" alt="Campione di abete di risonanza" loading="lazy" style="width:100%;aspect-ratio:16/10;object-fit:cover">
    <p class="muted" style="font-size:.9rem;margin-top:10px">Abete di risonanza: anelli fitti e regolari. Con il pantografo a 5 assi ricaviamo anche fondi e piani armonici semilavorati in abete certificato della Carnia e della Val Canale, per altri liutai.</p>
  </div>
</div></section>

<section class="s-dark"><div class="wrap">
  <div class="head reveal"><span class="kicker">Come nasce un violino</span><h2>Dodici passaggi, <em>tutti a mano</em></h2><p class="lead">Le fasi della costruzione di uno strumento ad arco nella tradizione classica.</p></div>
  <ol class="fasi reveal" style="color:#d8c8b3">
    <li><b style="color:#fff">La scelta del legno</b>Abete per il piano, acero per fondo e fasce, guardando anelli, venatura e suono della tavola.</li>
    <li><b style="color:#fff">La forma</b>Sulla forma interna si costruisce il contorno dello strumento.</li>
    <li><b style="color:#fff">Le fasce</b>Sottili strisce di acero piegate a caldo e incollate ai blocchetti e alle controfasce.</li>
    <li><b style="color:#fff">Le tavole</b>Le due metà del piano e del fondo vengono unite e incollate.</li>
    <li><b style="color:#fff">La bombatura</b>Con sgorbie e pialletti si scolpisce la curvatura esterna di piano e fondo.</li>
    <li><b style="color:#fff">Gli spessori</b>Si svuotano le tavole dall'interno, controllando spessori e risposta del legno.</li>
    <li><b style="color:#fff">Le effe e la catena</b>Si intagliano i fori armonici e si incolla la catena sotto il piano.</li>
    <li><b style="color:#fff">Il filetto</b>Il sottile intarsio lungo il bordo, che decora e protegge dalle crepe.</li>
    <li><b style="color:#fff">La chiusura</b>Piano e fondo vengono incollati alle fasce: la cassa armonica è nata.</li>
    <li><b style="color:#fff">Manico e riccio</b>Scolpiti da un unico blocco di acero e innestati sulla cassa.</li>
    <li><b style="color:#fff">La verniciatura</b>Preparazione, colore e vernice in più mani: protegge il legno e ne cambia la voce.</li>
    <li><b style="color:#fff">La montatura</b>Anima, ponticello, corde e regolazione finale, finché lo strumento suona.</li>
  </ol>
</div></section>

<section><div class="wrap">
  <div class="head reveal"><span class="kicker">In bottega</span><h2>Dal legno <em>allo strumento</em></h2></div>
  <div class="gallery">{fasi_img}</div>
</div></section>

<section class="s-paper2"><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Vieni in bottega</span>
    <h2>Prova i violini <em>di Giuseppe</em></h2>
    <p class="lead">Nella bottega di Tolmezzo si possono provare gli strumenti di Giuseppe, con Gilberto a guidarti in un percorso che parte dalla stagionatura dell'abete di risonanza e arriva all'ascolto e alla prova.</p>
    <div class="actions">{wa_btn("liuteria", "Prenota una visita")}</div>
  </div>
  <div class="reveal"><h3>Cosa facciamo in liuteria</h3><ul class="checks">{''.join(f"<li>{x}</li>" for x in LIUTERIA_SERVIZI)}</ul></div>
</div></section>
<section><div class="wrap grid g3">
  <div class="reveal"><span class="num">I</span><h3>Restauro di strumenti</h3><p>Riparazione di crepe e distacchi, ricostruzione di parti, regolazione di anima e ponticello. Uno strumento antico va conservato, non rifatto.</p></div>
  <div class="reveal"><span class="num">II</span><h3>Semilavorati per liutai</h3><p>Fondi e piani armonici in abete certificato della Carnia e della Val Canale, ricavati con il pantografo a 5 assi.</p></div>
  <div class="reveal"><span class="num">III</span><h3>Digitalizzazione 2D/3D</h3><p>Dal 2025 rileviamo digitalmente sagome e forme per riprodurre fedelmente strumenti e salvaguardare il patrimonio di quelli antichi.</p></div>
</div></section>

<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Carnia rotte musicali</span>
    <h2>Una tappa <em>dell'itinerario</em></h2>
    <p>La liuteria dei Fratelli Rossitti è una delle tappe di «Carnia rotte musicali», il percorso di PromoTurismoFVG dedicato alla musica in Carnia. Tolmezzo, Città alpina dell'anno 2017, ospita la bottega dove gli strumenti nascono ancora a mano.</p>
    <p><a href="https://www.turismofvg.it/it/carnia-rotte-musicali/fratelli-rossiti" rel="noopener">La scheda su turismofvg.it →</a></p>
  </div>
  <div class="reveal">
    <span class="kicker">Riconoscimenti</span>
    <ul class="checks">
      <li>1986 · Medaglia d'argento del Rotary Club di Tolmezzo</li>
      <li>1994 · 7ª Triennale internazionale di Cremona, selezione superata</li>
      <li>1997 · 8ª Triennale di Cremona e Concorso nazionale di Baveno</li>
      <li>1998 · «Il Liutar», documentario selezionato al Filmfestival di Trento</li>
      <li>2000 · 9ª Triennale di Cremona: liutaio riconosciuto</li>
    </ul>
    <p><a href="/notizie/quartetto-viotti-strumenti-rossitti/">Il Quartetto Viotti suona gli strumenti di Giuseppe →</a></p>
  </div>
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
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Intarsio e intaglio</span><h2>Esempi <em>dalla bottega</em></h2></div>
  <div class="gallery">{''.join(f'<figure class="reveal"><img src="{img(f)}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in INTARSI_IMGS)}</div>
</div></section>
<section class="s-dark"><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Gli orologi di mio padre</span>
    <h2>Un orologio <em>tutto di legno</em></h2>
    <p>L'idea è di Bruno Rossitti. Ogni volta che andava a trovare lo zio di sua moglie, guardava gli orologi in ferro che costruiva, bellissimi, e si chiedeva: «Perché non provare a farli in legno?». Così è cominciata la sua avventura.</p>
    <p>Oggi gli orologi Rossitti hanno meccaniche a scappamento basate sui disegni di Leonardo da Vinci, ruote e ingranaggi ricavati dal legno con la stessa precisione dell'intarsio.</p>
    <p class="hand">la precisione del legno</p>
  </div>
  <div class="split-media reveal"><img src="{img(OROLOGI_IMGS[0][0])}" alt="{OROLOGI_IMGS[0][1]}" loading="lazy"><span class="tagline">{OROLOGI_IMGS[0][1]}</span></div>
</div>
<div class="wrap" style="margin-top:40px"><div class="gallery">{''.join(f'<figure class="reveal"><img src="{img(f)}" alt="{c}" loading="lazy"><figcaption style="color:#cdb9a2">{c}</figcaption></figure>' for f, c in OROLOGI_IMGS[1:])}</div></div>
</section>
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
         phero(CATEGORIE[w["cat"]], w["title"], "", w["imgs"][0], [("/portfolio/", "Lavori"), (None, w["title"])]) + f"""
<section class="s-tight"><div class="wrap">
  <div class="work-detail">
    <div class="gallery">{figs}</div>
    <div class="work-info reveal">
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
def tl_item(a, f, t):
    if f.startswith("foto:"):
        pic = f'<div class="tl-photo"><img src="{img(f[5:])}" alt="{a}" loading="lazy"><span>{a}</span></div>'
    else:
        pic = f'<img src="{img(f)}" alt="{a}" loading="lazy">'
    return f'<div class="tl reveal">{pic}<b>{a}</b><p>{t}</p></div>'


tl = "".join(tl_item(a, f, t) for a, f, t in STORIA)
ess = "".join(f'<div class="essenza reveal"><img src="{img(f)}" alt="Legno di {n.lower()}" loading="lazy"><span>{n}</span></div>' for n, f in ESSENZE)
att = "".join(f'<div class="attestato reveal"><img src="{img(f)}" alt="{escape(t)}, {a}" loading="lazy"><b>{a}</b><span>{t}</span></div>' for a, t, f in ATTESTATI)
page("/chi-siamo/", "La famiglia Rossitti: falegnami in Carnia dal 1949 | Tolmezzo",
     "Tre generazioni di falegnami, restauratori e liutai a Tolmezzo. La storia della famiglia Rossitti dal 1949, le specie legnose, la filiera del legno e gli attestati.",
     phero("La famiglia", "Fratelli, figli e nipoti. <em>Dal 1949.</em>",
           "Da oltre settant'anni costruiamo arredi su misura, restauriamo mobili di valore, creiamo strumenti musicali e, da qualche anno, orologi in legno.",
           "insegheria-ridotta.jpg", [(None, "La famiglia")]) + f"""
<section><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">La storia</span><h2>Settant'anni <em>in nove fotografie</em></h2></div>
    <div class="tl-nav"><button type="button" class="tl-btn" data-dir="-1" aria-label="Indietro">←</button><button type="button" class="tl-btn" data-dir="1" aria-label="Avanti">→</button></div></div>
  <div class="timeline" id="timeline">{tl}</div>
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
<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Collaborazioni</span><h2>Lavoriamo <em>in rete</em></h2><p class="lead">Artigiani e aziende con cui abbiamo realizzato progetti, dal tavolo in legno e acciaio all'arredo completo.</p></div>
  <div class="partners reveal">{''.join((f'<a href="{u}" rel="noopener" target="_blank">' if u else '<div>') + f'<img src="{img(l)}" alt="{n}" loading="lazy"><b>{n}</b>' + (f'<span>{d}</span>' if d else '') + ('</a>' if u else '</div>') for n, l, u, d in PARTNER)}</div>
  <p class="muted" style="margin-top:24px">Per la decorazione e il restauro artistico collaboriamo con <i>Il Vento e il Sole</i> di dr. Francesca Comello, Tarvisio. Per l'anossia usiamo il sistema VELOXY®.</p>
</div></section>
<section class="s-paper2 s-tight"><div class="wrap">
  <div class="head reveal"><span class="kicker">Dove ci trovi anche</span><h2>Vetrine <em>e portali</em></h2></div>
  <div class="grid g4">{''.join(f'<div class="reveal"><h3>' + (f'<a href="{u}" rel="noopener" target="_blank">{n}</a>' if u else n) + f'</h3><p>{d}</p></div>' for n, d, u in VETRINE)}</div>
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

# IL SAPERE --------------------------------------------------------------------
from content_sapere import ARTICOLI as _ART1, BODY as _BODY1, FONTI as _FONTI1, FOTO, GLOSSARIO as _GL1, INSETTI, f as fref
from content_sapere2 import ARTICOLI2, BODY2, FONTI2, TEMI, FAQ_TECNICHE, GLOSSARIO2

ARTICOLI = _ART1 + ARTICOLI2
BODY = {**_BODY1, **BODY2}
FONTI = _FONTI1 + FONTI2
GLOSSARIO = sorted(_GL1 + GLOSSARIO2, key=lambda x: x[0].lower())
ART = {a["slug"]: a for a in ARTICOLI}
TEMA_DI = {s: t for t, _, slugs in TEMI for s in slugs}
SAPERE = ("/antitarlo/sapere/", "Il sapere")


def fonti_html():
    li = "".join(f'<li id="fonte-{i}">[{i}] {t} — <a href="{u}" rel="noopener">{u.split("/")[2]}</a></li>' for i, (t, u) in enumerate(FONTI, 1))
    return f'<section class="s-paper2 s-tight" id="fonti"><div class="wrap narrow"><span class="kicker">Fonti</span><ol class="sources" style="list-style:none;padding:0">{li}</ol></div></section>'


def wm(key):
    return f"/img/wm-{key}.jpg"


def credit(key):
    u, a, l, p = FOTO[key]
    return f'<figcaption class="credit">Foto: {a}, <a href="{p}" rel="noopener">{l}</a>, Wikimedia Commons</figcaption>'


def know_card(a, n=None):
    num = f'<span class="n">{TEMA_DI.get(a["slug"], "")}</span>'
    return (f'<a class="reveal" href="/antitarlo/sapere/{a["slug"]}/"><img src="{img(a["img"])}" alt="" loading="lazy">'
            f'<div>{num}<h3>{a["titolo"]}</h3><p>{a["desc"]}</p></div></a>')


def related(slug, n=3):
    tema = TEMA_DI.get(slug)
    same = [ART[s] for t, _, sl in TEMI if t == tema for s in sl if s != slug]
    others = [a for a in ARTICOLI if a["slug"] != slug and a not in same]
    return "".join(know_card(a) for a in (same + others)[:n])


temi_html = "".join(
    f'<div class="tema reveal"><div class="tema-head"><span class="tema-n">{i:02d}</span><div><h2>{t}</h2><p>{sub}</p></div></div>'
    f'<div class="know">{"".join(know_card(ART[s]) for s in slugs)}</div></div>'
    for i, (t, sub, slugs) in enumerate(TEMI, 1))
faqt_html, faqt_ld = faq_block(FAQ_TECNICHE)
gloss = "".join(f"<dt>{t}</dt><dd>{d}</dd>" for t, d in GLOSSARIO)
page("/antitarlo/sapere/", "Il sapere: tarli, termiti, funghi e trattamenti del legno spiegati | Fratelli Rossitti",
     "Il centro di competenza dei Fratelli Rossitti: insetti e funghi del legno, umidità, durabilità delle specie, valutazione dei danni, microonde, aria calda, anossia, prevenzione. 15 approfondimenti con fonti scientifiche.",
     phero("Il sapere", "Conoscere il legno <em>per curarlo</em>",
           "Settantasette anni di bottega e la letteratura tecnica: quello che sappiamo su insetti, funghi, umidità e trattamenti, spiegato senza semplificare troppo.",
           "Q30A8665 copia.jpg", [ANTI, (None, "Il sapere")]) + f"""
<section class="s-tight"><div class="wrap">
  <div class="split" style="align-items:start">
    <div class="reveal"><span class="kicker">Perché questa sezione</span><h2>Ogni buon trattamento comincia <em>da una diagnosi</em></h2></div>
    <div class="reveal"><p class="lead">Qui spieghiamo il ragionamento che facciamo prima di ogni intervento: chi sta danneggiando il legno, in che ambiente vive, di che specie è, quale tecnologia serve.</p><p>Ogni dato tecnico rimanda alla sua fonte: CNR, Politecnico di Milano, Ufficio federale svizzero dell'ambiente, Lignum, Università di Ferrara, norme UNI EN.</p></div>
  </div>
  <div class="facts reveal" style="margin-top:48px">
    <div class="fact"><b>15</b><span>approfondimenti in quattro temi</span></div>
    <div class="fact"><b>{len(FONTI)}</b><span>fonti tecniche e scientifiche citate</span></div>
    <div class="fact"><b>5</b><span>schede di insetti, con le misure dei fori</span></div>
    <div class="fact"><b>10</b><span>specie legnose confrontate per durabilità</span></div>
  </div>
</div></section>
<section class="s-paper2"><div class="wrap">{temi_html}</div></section>
<section><div class="wrap split" style="align-items:start">
  <div class="reveal"><span class="kicker">Domande tecniche</span><h2>Quello che ci chiedono <em>i più curiosi</em></h2><p>Le risposte brevi; i dettagli sono negli approfondimenti.</p>
    <div class="actions">{wa_btn("antitarlo", "Fai la tua domanda")}</div></div>
  <div class="reveal">{faqt_html}</div>
</div></section>
<section class="s-dark"><div class="wrap split" style="align-items:start">
  <div class="reveal"><span class="kicker">Glossario</span><h2>Le parole <em>del mestiere</em></h2><p>I termini che usiamo nelle diagnosi e nei preventivi.</p></div>
  <dl class="reveal gloss">{gloss}</dl>
</div></section>
{fonti_html()}
{cta("Hai un dubbio su un <em>legno</em> di casa?", "Mandaci una foto: la diagnosi è il nostro mestiere.")}
""", faqt_ld)

# pagina insetti: schede
holes = "".join(f'<div class="hole"><i style="width:{w}px;height:{h}px"></i>{n}<br><b>{m}</b></div>' for n, m, w, h in [
    ("Lictide", "~1 mm", 6, 6), ("Tarlo comune", "1–2 mm", 11, 11), ("Orologio della morte", "~3 mm", 17, 17), ("Capricorno", "3×7 mm e oltre", 40, 17)])
bugs = "".join(
    f'<article class="bug reveal" id="{b["id"]}"><figure><img src="{wm(b["foto"])}" alt="{b["nome"]} ({b["lat"]})" loading="lazy">{credit(b["foto"])}</figure>'
    f'<div><h3>{b["nome"]}</h3><span class="lat">{b["lat"]}</span><dl>{"".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in b["dati"])}</dl><p>{b["testo"]}</p></div></article>'
    for b in INSETTI)
art = ART["insetti-del-legno"]
page(f"/antitarlo/sapere/{art['slug']}/", f"{art['titolo']} | Il sapere | Fratelli Rossitti", art["desc"],
     phero(art["kicker"], art["titolo"], art["desc"], art["img"], [ANTI, SAPERE, (None, "Insetti")]) + f"""
<section><div class="wrap">
  <div class="split" style="align-items:start;margin-bottom:56px">
    <div class="reveal"><span class="kicker">Il primo indizio</span><h2>La forma <em>del foro</em></h2>
      <p class="prose dropcap" style="margin-top:1em">Prima ancora di vedere l'insetto, in bottega guardiamo i fori di uscita. Forma e misura raccontano chi ha scavato: rotondi e minuscoli, rotondi di qualche millimetro, ovali e grandi {fref(1)}{fref(4)}. Se i fori non ci sono ma il legno suona vuoto, pensiamo alle <a href="/antitarlo/sapere/termiti/">termiti</a>; se il legno si sbriciola in cubetti, a una <a href="/antitarlo/sapere/funghi-e-carie/">carie</a>.</p></div>
    <div class="reveal"><p class="muted" style="font-size:.9rem">Fori in scala approssimativa</p><div class="holes">{holes}</div>
      <figure style="margin:0"><img src="{wm('danno')}" alt="Tavola di pavimento con fori di tarlo" loading="lazy" style="aspect-ratio:16/9;object-fit:cover;width:100%">{credit('danno')}</figure></div>
  </div>
  <div class="bugs">{bugs}</div>
</div></section>
<section class="s-paper2 s-tight"><div class="wrap"><div class="head reveal"><span class="kicker">Continua a leggere</span></div><div class="know">{related(art['slug'])}</div></div></section>
{fonti_html()}
{cta()}
""")

for art in ARTICOLI:
    if art["slug"] == "insetti-del-legno":
        continue
    page(f"/antitarlo/sapere/{art['slug']}/", f"{art['titolo']} | Il sapere | Fratelli Rossitti", art["desc"],
         phero(art["kicker"], art["titolo"], art["desc"], art["img"], [ANTI, SAPERE, (None, art["kicker"].split(" · ")[1])]) + f"""
<section><div class="wrap narrow prose reveal">
<p class="tema-tag">Tema: <a href="/antitarlo/sapere/">{TEMA_DI.get(art['slug'], 'Il sapere')}</a></p>
{BODY[art['slug']]}
<div class="actions">{wa_btn("antitarlo", "Mandaci una foto")}<a class="btn btn-line" href="/antitarlo/sapere/">Tutti gli approfondimenti</a></div>
</div></section>
<section class="s-paper2 s-tight"><div class="wrap"><div class="head reveal"><span class="kicker">Continua a leggere</span></div><div class="know">{related(art['slug'])}</div></div></section>
{fonti_html()}
{cta()}
""")

# CASI ANTITARLO E MONITORAGGIO -----------------------------------------------------
page("/antitarlo/casi/", "Casi reali di trattamenti antitarlo: tetti, solai, mobili, musei | Fratelli Rossitti",
     "Come abbiamo lavorato su tetti, travi, solai, parquet, arredi e su un museo carnico: aria calda, microonde, anossia e impregnazione, con i dati dei trattamenti.",
     phero("Antitarlo · Casi reali", "Sei lavori, <em>raccontati dal cantiere</em>",
           "Tetti e travature, un solaio con il parquet, travi di recupero, gli arredi di una casa, un museo: cosa abbiamo trovato e come siamo intervenuti.",
           "rt:tetto-e-travature-1_0.jpg", [ANTI, (None, "Casi reali")]) + f"""
<section><div class="wrap">
  <div class="casi casi-big">{''.join(caso_card(c) for c in CASI)}</div>
</div></section>
{cta("Hai un caso <em>simile</em>?", "Mandaci qualche foto: ti diciamo come interverremmo.")}
""")

for i, c in enumerate(CASI):
    figs = "".join(f'<figure class="reveal{" big" if j == 0 else ""}"><img src="{img(p)}" alt="{escape(c["titolo"])}" loading="{"eager" if j == 0 else "lazy"}"></figure>' for j, p in enumerate(c["imgs"]))
    fasi = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in c["fasi"])
    techs = " · ".join(f'<a href="{TECH_URL[t]}">{ {"microonde": "Microonde", "aerotermico": "Aria calda", "anossia": "Anossia", "impregnazione": "Impregnazione"}[t] }</a>' for t in c["techs"])
    dato = f'<div class="callout"><b>Il dato.</b> {c["dato"]}</div>' if c.get("dato") else ""
    nxt = CASI[(i + 1) % len(CASI)]
    page(f"/antitarlo/casi/{c['slug']}/", f"Antitarlo {c['tech'].lower()}: {c['titolo']} | Rossitti", c["intro"][:155],
         phero(f"Caso · {c['tech']}", c["titolo"], c["sotto"], c["imgs"][0], [ANTI, ("/antitarlo/casi/", "Casi"), (None, c["titolo"])]) + f"""
<section class="s-tight"><div class="wrap">
  <div class="work-detail">
    <div class="gallery">{figs}</div>
    <div class="work-info reveal">
      <dl class="scheda"><dt>Luogo</dt><dd>{c['luogo']}</dd><dt>Cliente</dt><dd>{c['cliente']}</dd><dt>Tecnologia</dt><dd>{techs}</dd></dl>
      <p class="lead">{c['intro']}</p>
      <ol class="fasi-list">{fasi}</ol>
      {dato}
      <div class="actions">{wa_btn("antitarlo", "Un caso simile? Scrivici")}</div>
      <p style="margin-top:24px"><a href="/antitarlo/casi/{nxt['slug']}/">Caso successivo: {nxt['titolo']} →</a></p>
    </div>
  </div>
</div></section>
""")

mon = "".join(f'<div class="reparto reveal"><span class="ico">{i:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(MONITORAGGIO, 1))
page("/antitarlo/monitoraggio/", "Monitoraggio degli insetti del legno: trappole e controlli | Fratelli Rossitti",
     "Dopo il trattamento antitarlo, il monitoraggio con trappole a feromoni, trappole alimentari e lampade UV tiene sotto controllo musei, chiese, archivi e abitazioni.",
     phero("Antitarlo · Monitoraggio", "Dopo il trattamento, <em>teniamo d'occhio il legno</em>",
           "Il degrado può ricominciare, e quasi sempre la causa è nell'ambiente. Il monitoraggio periodico permette di accorgersene subito.",
           "rt:Casa-Bruseschi-3.jpg", [ANTI, (None, "Monitoraggio")]) + f"""
<section><div class="wrap split" style="align-items:start">
  <div class="reveal">
    <span class="kicker">Perché monitorare</span>
    <h2>Un controllo costa meno <em>di un nuovo attacco</em></h2>
    <p>Così come è successo prima dell'intervento, il degrado di un manufatto può ricominciare. Un esame periodico, con strumenti che catturano e segnalano gli insetti, permette di avere sempre sotto controllo l'integrità dei beni trattati e di intervenire prima che il danno si veda.</p>
    <p>È il servizio che completa la garanzia di due anni: con l'assistenza gratuita ti ricordiamo le scadenze dei controlli e della manutenzione.</p>
  </div>
  <div class="reveal">
    <span class="kicker">Per chi</span>
    <ul class="checks"><li>Musei e case-museo</li><li>Chiese e arredi sacri</li><li>Archivi e biblioteche</li><li>Collezioni private</li><li>Abitazioni con travi e arredi in legno</li></ul>
  </div>
</div></section>
<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">Gli strumenti</span><h2>Tre modi <em>di sorvegliare</em></h2></div>
  <div class="reparti reparti-3">{mon}</div>
</div></section>
{casi_block([c for c in CASI if c['slug'] == 'casa-bruseschi-pesariis'], "Un museo <em>sotto controllo</em>", "", "Un caso")}
{cta("Vuoi proteggere <em>una collezione</em>?", "Raccontaci cosa conservi e dove: ti proponiamo un piano di monitoraggio.")}
""")

# FALEGNAMERIA -----------------------------------------------------------------
page("/falegnameria/", "Falegnameria a Tolmezzo: CNC, calibratura, bordatura, verniciatura | Fratelli Rossitti",
     "Una falegnameria completa in Carnia: centro di lavoro CNC a 5 assi, calibratrici, bordatrici, tornio, aree di verniciatura e camera antitarlo a microonde. Dal legno grezzo al mobile finito, per privati, architetti e aziende.",
     phero("La falegnameria", "Le mani di sempre, <em>le macchine di oggi</em>",
           "Dal tronco al mobile finito, sotto lo stesso tetto. Una bottega di famiglia attrezzata come un'industria, che lavora come un artigiano.",
           "slide-macchine2.jpg", [(None, "Falegnameria")]) + f"""
<section><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Il laboratorio di Pissebus</span>
    <h2>Tutto il ciclo del legno, <em>in un solo posto</em></h2>
    <p class="lead">La maggior parte dei mobili passa da molte mani e molti capannoni. I nostri no.</p>
    <p>Nel laboratorio di Tolmezzo selezioniamo il legno della filiera locale, lo disinfestiamo se è di recupero, lo lavoriamo con le macchine e con le mani, lo rifiniamo e lo verniciamo. Chi ci affida un progetto parla sempre con le stesse persone, dall'idea alla posa.</p>
    <p class="hand">dal tronco al mobile, senza passaggi di mano</p>
  </div>
  <div class="split-media reveal"><img src="{img('insegheria-ridotta.jpg')}" alt="Lavorazione del tronco in segheria" loading="lazy"><span class="tagline">La filiera comincia dal tronco</span></div>
</div></section>

<div class="band"><img src="{img('slide-macchine1.jpg')}" alt="" loading="lazy"><blockquote><span>«La sapienza delle mani è ancora necessaria: solo l'esperienza porta la perfezione nel particolare.»</span></blockquote></div>

<section class="s-paper2"><div class="wrap">
  <div class="head reveal"><span class="kicker">I reparti</span><h2>Cosa c'è <em>in bottega</em></h2><p class="lead">Ogni macchina ha un compito preciso. Insieme ci permettono di fare in casa lavorazioni che altrove richiedono più fornitori.</p></div>
  <div class="reparti reveal">
    <div class="reparto"><span class="ico">01</span><h3>Centro di lavoro CNC a 5 assi</h3><p>Il pantografo a controllo numerico lavora il legno su cinque assi: traduce in pezzi reali i progetti tridimensionali di architetti e designer, con forme curve, incastri complessi e ripetibilità perfetta. Lo usiamo anche per i fondi e i piani armonici dei violini.</p></div>
    <div class="reparto"><span class="ico">02</span><h3>Calibratrici</h3><p>Portano tavole e pannelli allo spessore esatto e li levigano in modo uniforme su tutta la superficie. È il passaggio che rende piane e perfettamente accostabili le parti di un mobile massiccio.</p></div>
    <div class="reparto"><span class="ico">03</span><h3>Bordatrici</h3><p>Applicano e rifiniscono i bordi dei pannelli, per cucine, armadi e arredi su misura: bordi puliti, resistenti e precisi anche nelle serie lunghe.</p></div>
    <div class="reparto"><span class="ico">04</span><h3>Tornio</h3><p>Dal piede del tavolo al montante del letto, dalla colonna alla ciotola, dal lampadario alla penna: tutte le parti tornite nascono qui, anche per riprodurre pezzi mancanti dei mobili antichi.</p></div>
    <div class="reparto"><span class="ico">05</span><h3>Aree di verniciatura</h3><p>Spazi dedicati alla finitura, separati dalle lavorazioni che fanno polvere. Laccature, oli, cere, gommalacca con lucidatura alla francese: la finitura è metà del mobile, e la trattiamo come tale.</p></div>
    <div class="reparto"><span class="ico">06</span><h3>Camera antitarlo a microonde</h3><p>Una camera fissa in bottega dal 2007. Disinfesta mobili da restaurare e tavole di recupero prima della lavorazione: il legno antico entra in casa tua sano.</p></div>
    <div class="reparto"><span class="ico">07</span><h3>Misurazione digitale 2D/3D</h3><p>Dal 2025 rileviamo e digitalizziamo sagome e superfici: serve per riprodurre fedelmente strumenti musicali e parti di mobili antichi.</p></div>
    <div class="reparto"><span class="ico">08</span><h3>Banchi e mani</h3><p>Intaglio, intarsio, ebanisteria, montaggio, restauro. Le macchine preparano, ma il carattere di un mobile lo decide ancora chi lo finisce a mano.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="head reveal"><span class="kicker">Per chi lavoriamo</span><h2>Privati, progettisti, <em>aziende</em></h2></div>
  <div class="grid g3">
    <div class="reveal"><span class="num">I</span><h3>Privati</h3><p>Cucine, librerie, armadi, boiserie, portoni, arredi completi in legno massiccio, progettati sulla casa e su chi la abita.</p></div>
    <div class="reveal"><span class="num">II</span><h3>Architetti e designer</h3><p>Realizziamo progetti da disegni e file 3D, prototipi e pezzi unici. Con designer affermati abbiamo sviluppato i mobili ultraleggeri; con la ditta Full Metal di Tolmezzo i tavoli in legno e acciaio.</p></div>
    <div class="reveal"><span class="num">III</span><h3>Imprese e strutture</h3><p>Arredamenti completi per B&amp;B, locali e strutture ricettive, come il B&amp;B Alla Piazzetta. Facciamo parte della rete di imprese artigiane Asquadra.</p></div>
  </div>
</div></section>

<section class="s-dark"><div class="wrap split">
  <div class="split-media reveal"><img src="{img('accatastati-ridotta.jpg')}" alt="Legname della filiera locale" loading="lazy"></div>
  <div class="reveal">
    <span class="kicker">Il valore</span>
    <h2>Perché conviene <em>una bottega così</em></h2>
    <ul class="checks">
      <li><b>Un solo interlocutore</b>: progetto, produzione, finitura e posa con le stesse persone</li>
      <li><b>Precisione industriale, cura artigiana</b>: CNC e calibratrici per l'esattezza, le mani per il carattere</li>
      <li><b>Legno locale e tracciabile</b>: filiera del legno della Carnia</li>
      <li><b>Legno antico in sicurezza</b>: il recupero passa dalla camera a microonde prima di essere lavorato</li>
      <li><b>Energia pulita</b>: impianto fotovoltaico da circa 40 kW e segatura recuperata in tronchetti</li>
    </ul>
  </div>
</div></section>

<section><div class="wrap">
  <div class="head-row reveal"><div class="head"><span class="kicker">Dalla falegnameria</span><h2>Alcuni <em>lavori</em></h2></div><a class="btn btn-line" href="/portfolio/">Tutti i lavori</a></div>
  <div class="works">{''.join(work_card(w) for w in works_by('su-misura')[:6])}</div>
</div></section>
{cta("Hai un progetto <em>da realizzare</em>?", "Mandaci disegni, misure o anche solo un'idea: ti diciamo come possiamo realizzarla.")}
""")

# CONTATTI --------------------------------------------------------------------
page("/contatti/", "Contatti e preventivi | Fratelli Rossitti, Tolmezzo (UD)",
     "Chiedi un preventivo per trattamenti antitarlo, restauro o arredamento su misura. Fratelli Rossitti, Via Grialba 39, Tolmezzo (UD). Tel. 0433 2650.",
     phero("Contatti", "La porta della bottega <em>è aperta</em>",
           "Raccontaci cosa devi trattare o realizzare. Con qualche foto possiamo già darti una prima valutazione.",
           "castellerio_0.jpg", [(None, "Contatti")]) + f"""
<section><div class="wrap split contact-split" style="align-items:start">
  <div>
  <div class="form-err" id="form-err" hidden><b>La richiesta non è partita.</b> Controlla di aver compilato nome, email valida, messaggio e consenso privacy, poi riprova. Se il problema continua scrivici su WhatsApp o chiama allo {BIZ['tel']}.</div>
  <script>if(/[?&]errore=1/.test(location.search))document.getElementById('form-err').hidden=false;</script>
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
    <div class="field"><label for="misure">Misure indicative (facoltative)</label><input id="misure" name="misure" placeholder="Es. 120 × 60 × 180 cm, oppure 40 m² di solaio"></div>
    <div class="field"><label for="msg">Descrivi il lavoro</label><textarea id="msg" name="messaggio" required placeholder="Es. comò dell'Ottocento con fori e polvere sotto i cassetti, circa 120 × 60 cm"></textarea></div>
    <div class="field"><label for="foto">Foto (facoltative)</label><input id="foto" name="foto[]" type="file" accept="image/*" multiple><div class="hint">Fino a 5 immagini, massimo 8 MB in totale.</div></div>
    <div class="hp" aria-hidden="true"><label>Lascia vuoto<input name="sito" tabindex="-1" autocomplete="off"></label></div>
    <div class="field"><label class="consent"><input type="checkbox" name="privacy" required><span>Ho letto l'<a href="/privacy/">informativa privacy</a> e acconsento al trattamento dei dati per ricevere una risposta.</span></label></div>
    <button class="btn btn-red" type="submit">Invia la richiesta</button>
  </form>
  </div>
  <div class="reveal">
    <div class="wa-box"><span class="hand">il modo più veloce</span><h3>Mandaci le foto su WhatsApp</h3><p>Fotografa i fori, la polvere, il mobile o lo spazio da arredare e scrivici due righe: ti rispondiamo appena possibile.</p>{wa_btn("generico", "Scrivi su WhatsApp")}</div>
    <ul class="contact-list">
      <li><b>Telefono</b><a class="big" href="tel:{BIZ['tel_href']}">{BIZ['tel']}</a><br><a href="tel:{BIZ['tel2_href']}">{BIZ['tel2']}</a></li>
      <li><b>WhatsApp</b><a class="big" href="https://wa.me/{BIZ['wa']}" target="_blank" rel="noopener">{BIZ['wa_vis']}</a></li>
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
        for f in ("favicon.png", "apple-touch-icon.png"):
            shutil.copy(ROOT / f, DIST / f)
        if (ROOT / "img").exists():
            shutil.copytree(ROOT / "img", DIST / "img", dirs_exist_ok=True)
        (DIST / ".nojekyll").write_text("", encoding="utf-8")
        (DIST / "img").mkdir(exist_ok=True)
        for d in ("img-wm", "img-local"):
            for x in list((ROOT / d).glob("*.jpg")) + list((ROOT / d).glob("*.png")):
                shutil.copy(x, DIST / "img" / x.name)
        print(f"{len(PAGES)} pagine scritte nella root del repo (GitHub Pages), {len(USED)} immagini")
        return
    DIST.mkdir(parents=True, exist_ok=True)
    for x in DIST.iterdir():
        shutil.rmtree(x) if x.is_dir() else x.unlink()
    for path, html in PAGES.items():
        out = out_path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
    for f in ["style.css", "invia.php", ".htaccess", "robots.txt", "favicon.png", "apple-touch-icon.png"]:
        if (ROOT / f).exists():
            shutil.copy(ROOT / f, DIST / f)
    if (ROOT / "img").exists():
        shutil.copytree(ROOT / "img", DIST / "img")
    (DIST / "img").mkdir(exist_ok=True)
    for d in ("img-wm", "img-local"):
        for x in list((ROOT / d).glob("*.jpg")) + list((ROOT / d).glob("*.png")):
            shutil.copy(x, DIST / "img" / x.name)
    urls = [p for p in PAGES if not p.endswith(".html") and p not in ("/grazie/", "/privacy/")]
    sm = "\n".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{date.today()}</lastmod></url>" for u in urls)
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n',
        encoding="utf-8")
    print(f"{len(PAGES)} pagine scritte in {DIST} ({'anteprima' if PREVIEW else 'definitivo'}), {len(USED)} immagini")


if __name__ == "__main__":
    write()
