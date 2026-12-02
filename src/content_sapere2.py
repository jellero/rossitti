"""Il sapere, seconda parte: nove approfondimenti in più, temi, FAQ tecniche, glossario esteso.
Le fonti continuano la numerazione di content_sapere.FONTI (1–5): qui 6–10."""
from content_sapere import f

FONTI2 = [
    ("UFAM – Ufficio federale dell'ambiente (Svizzera), «Legno»: funghi, insetti, preservanti, 2021",
     "https://www.bafu.admin.ch/it/legno"),
    ("Lignum, Economia svizzera del legno, «Lignum Compact – Protezione del legno nell'edilizia», gennaio 2026 (con il sostegno dell'UFAM)",
     "https://www.lignum.ch/files/shopimages/Lignum_Compact_protezione_del_legno_nell_edilizia.pdf"),
    ("Bulletin of Insectology 71 (2018): primo ritrovamento di Reticulitermes lucifugus corsicus in Piemonte",
     "https://archive.bulletinofinsectology.org/pdfarticles/vol71-2018-247-250dutto.pdf"),
    ("Ingenio, «Biodeterioramento del legno: funghi e insetti, come prevenire o curare il materiale»",
     "https://www.ingenio-web.it/articoli/biodeterioramento-del-legno-funghi-e-insetti-come-prevenire-o-curare-il-materiale-in-presenza-di-attacco/"),
    ("Centro di coordinamento per la protezione dei pipistrelli (Svizzera), preservanti del legno approvati, 2023",
     "https://fledermausschutz.ch/sites/default/files/2023-08/PreservantiLegno_ProdottiApprovatiPipistrelli_2023.pdf"),
]

# temi della pagina indice: (titolo, sottotitolo, [slug...])
TEMI = [
    ("Riconoscere", "Chi sta mangiando il legno, e da quanto", ["insetti-del-legno", "termiti", "funghi-e-carie", "ciclo-biologico"]),
    ("Capire il legno", "Umidità, specie, danni: le domande prima della cura", ["umidita-del-legno", "durabilita-specie", "valutare-danni-travi", "leggere-termocamera"]),
    ("Trattare", "Come funzionano davvero i metodi", ["calore-e-microonde", "anossia", "confronto-metodi", "storia-trattamenti"]),
    ("Prevenire", "Perché i tarli non tornino", ["prevenzione", "calendario", "legno-di-recupero"]),
]

ARTICOLI2 = [
    dict(slug="termiti", titolo="Termiti: il nemico che non lascia fori",
         kicker="Il sapere · Entomologia", img="wm:termiti",
         desc="Termiti sotterranee e del legno secco: come vivono, perché non lasciano fori né polvere e quali segnali devono far pensare a loro."),
    dict(slug="funghi-e-carie", titolo="Funghi e carie: quando il nemico è l'umidità",
         kicker="Il sapere · Biologia", img="legno-numerato-ridotta.jpg",
         desc="Muffe, azzurramento, carie bruna, bianca e soffice, fungo delle case: come i funghi degradano il legno e perché senza umidità non partono."),
    dict(slug="umidita-del-legno", titolo="L'umidità del legno: il numero che decide tutto",
         kicker="Il sapere · Fisica del legno", img="accatastati-ridotta.jpg",
         desc="8, 12, 16, 20 per cento: le soglie di umidità che separano un legno sano da uno a rischio, e le cinque classi di utilizzo della norma UNI EN 335."),
    dict(slug="durabilita-specie", titolo="Quali legni resistono: durame, alburno e durabilità",
         kicker="Il sapere · Specie legnose", img="Larice antico.png",
         desc="Perché il larice resiste e l'abete no, perché l'alburno è sempre attaccabile: le classi di durabilità della norma UNI EN 350 specie per specie."),
    dict(slug="valutare-danni-travi", titolo="Una trave tarlata è ancora sicura?",
         kicker="Il sapere · Strutture", img="local:aerotermico-tetto-telo.jpg",
         desc="Come si valuta il danno di una trave attaccata da insetti o funghi, cosa si può capire da soli e quando serve un tecnico strutturista."),
    dict(slug="leggere-termocamera", titolo="Come si legge un'immagine termica",
         kicker="Il sapere · Tecnologia", img="local:termo-mobile.jpg",
         desc="Cosa mostrano i colori della termocamera durante un trattamento a calore, cosa ci dice e anche cosa non può dirci."),
    dict(slug="storia-trattamenti", titolo="Dal lindano alla termocamera: come sono cambiati i trattamenti",
         kicker="Il sapere · Storia", img="slide-macchine3.jpg",
         desc="Per decenni il legno si è difeso con sostanze oggi vietate. Perché le abbiamo abbandonate e cosa le ha sostituite."),
    dict(slug="calendario", titolo="Il calendario del tarlo: cosa controllare durante l'anno",
         kicker="Il sapere · Prevenzione", img="Q30A8657 copia.jpg",
         desc="Quando escono gli adulti, quando si vedono i fori nuovi, quando conviene intervenire: un anno di attenzioni per il legno di casa."),
    dict(slug="legno-di-recupero", titolo="Legno di recupero: bellezza senza ospiti",
         kicker="Il sapere · Prevenzione", img="castellerio_0.jpg",
         desc="Tavole di fienile, travi antiche, mobili di soffitta: i rischi del legno di recupero e come renderlo sicuro prima di portarlo in casa."),
]

BODY2 = {}

BODY2["termiti"] = f"""
<p class="dropcap">Le termiti non sono tarli e non si comportano come loro. Vivono in colonie, lavorano al buio dentro il legno e lo svuotano senza bucarne la superficie. Per questo spesso ci si accorge di loro quando il danno è già grande.</p>
<h2>Due modi di vivere</h2>
<div class="table-wrap"><table class="compare" style="min-width:600px">
<thead><tr><th></th><th>Termiti sotterranee</th><th>Termiti del legno secco</th></tr></thead>
<tbody>
<tr><td data-l=""><b>Genere</b></td><td data-l="Sotterranee"><i>Reticulitermes</i> (es. <i>R. lucifugus</i>)</td><td data-l="Legno secco"><i>Kalotermes flavicollis</i></td></tr>
<tr><td data-l=""><b>Dove vivono</b></td><td data-l="Sotterranee">nel terreno, risalgono verso il legno umido</td><td data-l="Legno secco">dentro il legno stesso, anche asciutto</td></tr>
<tr><td data-l=""><b>Cosa attaccano</b></td><td data-l="Sotterranee">legno a contatto con murature umide e terreno, serramenti, pavimenti</td><td data-l="Legno secco">parquet e travi, anche molto secchi</td></tr>
</tbody></table></div>
<p>In Italia <i>R. lucifugus</i> è diffusa in gran parte del Paese e non solo al Sud: nel 2018 il <i>Bulletin of Insectology</i> ha documentato danni a edifici in Piemonte causati da una sua sottospecie {f(8)}.</p>
<h2>I segnali da non ignorare</h2>
<ul>
<li><b>Niente fori, niente polvere</b>: a differenza dei tarli, il legno viene svuotato dall'interno lungo le venature, lasciando intatta la superficie.</li>
<li><b>Il legno suona vuoto</b> se lo si batte con le nocche o con il manico di un cacciavite.</li>
<li><b>Porte e finestre che si incastrano</b>: l'umidità portata dalla colonia fa gonfiare il legno.</li>
<li><b>Sciami di insetti alati</b> in primavera o in estate, spesso scambiati per formiche alate, e ali staccate sui davanzali.</li>
<li><b>Gallerie di terra</b> sui muri, tubicini che collegano il terreno al legno (per le sotterranee).</li>
</ul>
<div class="callout"><b>Cosa facciamo.</b> Il legno infestato che si può spostare, come tavole di recupero e mobili, si bonifica con la camera a microonde prima che entri in casa. Per un'infestazione in un edificio serve una diagnosi sul posto: le termiti sotterranee arrivano dal terreno, e il legno trattato da solo non basta se la colonia resta attiva.</div>
"""

BODY2["funghi-e-carie"] = f"""
<p class="dropcap">Non tutto il legno rovinato è opera degli insetti. Molto spesso il colpevole è un fungo, e il fungo ha un complice preciso: l'acqua. Sotto una certa umidità non parte.</p>
<h2>La soglia del 20%</h2>
<p>I funghi possono attaccare il legno già a partire da un'umidità del 20% {f(6)}. In una casa asciutta e riscaldata il legno sta molto sotto questa soglia; il rischio cresce dove c'è freddo, condensa, infiltrazioni o contatto con murature umide {f(6)}{f(7)}.</p>
<h2>Funghi che macchiano e funghi che distruggono</h2>
<ul>
<li><b>Funghi cromogeni</b>: muffe e funghi dell'azzurramento. Cambiano il colore del legno ma non ne riducono la resistenza. Le muffe restano in superficie, l'azzurramento penetra in profondità {f(6)}.</li>
<li><b>Funghi lignivori</b>: distruggono i componenti del legno, che perde solidità {f(6)}. Sono quelli da temere nelle strutture.</li>
</ul>
<h2>Tre tipi di carie</h2>
<div class="table-wrap"><table class="compare" style="min-width:600px">
<thead><tr><th>Carie</th><th>Cosa attacca</th><th>Come si riconosce</th></tr></thead>
<tbody>
<tr><td data-l="Carie"><b>Bruna</b> (cubica)</td><td data-l="Cosa attacca">la cellulosa</td><td data-l="Come si riconosce">legno più scuro e leggero, che si spacca in cubetti e si sbriciola tra le dita {f(9)}</td></tr>
<tr><td data-l="Carie"><b>Bianca</b> (fibrosa)</td><td data-l="Cosa attacca">anche la lignina</td><td data-l="Come si riconosce">legno sbiancato, fibroso, spugnoso {f(9)}</td></tr>
<tr><td data-l="Carie"><b>Soffice</b></td><td data-l="Cosa attacca">gli strati superficiali</td><td data-l="Come si riconosce">tipica del legno molto bagnato, a contatto con terreno o acqua {f(7)}</td></tr>
</tbody></table></div>
<p>La carie bruna è particolarmente insidiosa nelle travi: anche un attacco iniziale può ridurre molto la resistenza a flessione {f(9)}.</p>
<h2>Il fungo delle case</h2>
<p>Tra i funghi lignivori il più pericoloso è il fungo delle case (<i>Serpula lacrymans</i>) {f(6)}: attacca il legno di conifera negli ambienti interni umidi e poco ventilati. Altri funghi comuni negli edifici sono <i>Coniophora puteana</i> e <i>Antrodia sinuosa</i> {f(6)}.</p>
<div class="callout"><b>Prima l'acqua, poi il legno.</b> Un trattamento contro i funghi non serve a nulla se non si elimina la causa dell'umidità: infiltrazione, condensa, risalita dal terreno. Nelle nostre diagnosi guardiamo sempre anche questo.</div>
"""

BODY2["umidita-del-legno"] = f"""
<p class="dropcap">Il legno respira: assorbe e cede umidità all'ambiente. Il suo contenuto d'acqua, espresso in percentuale, decide se insetti e funghi possono vivere dentro di lui.</p>
<h2>Le soglie da ricordare</h2>
<div class="moist reveal">
  <div class="moist-bar"><span style="left:30%">9%</span><span style="left:40%">12%</span><span style="left:53.3%">16%</span><span style="left:66.6%">20%</span><em style="left:0">0%</em><em style="left:100%">30%</em></div>
  <ul>
    <li><b>8–10%</b> — il legno in un ambiente interno riscaldato {f(1)}. Tarli e funghi faticano a svilupparsi.</li>
    <li><b>12%</b> — il limite dell'«ambiente secco» per i pannelli incollati {f(7)}.</li>
    <li><b>16%</b> — da qui tarlo comune e lictide possono infestare il legno {f(1)}{f(6)}.</li>
    <li><b>20%</b> — da qui possono partire i funghi della carie {f(6)}.</li>
  </ul>
</div>
<h2>Le cinque classi di utilizzo</h2>
<p>La norma UNI EN 335 classifica le situazioni in cui si trova il legno in base all'umidità che raggiunge, e indica quali organismi possono attaccarlo in ciascuna {f(7)}.</p>
<div class="table-wrap"><table class="compare">
<thead><tr><th>Classe</th><th>Situazione</th><th>Umidità del legno</th><th>Organismi presenti</th></tr></thead>
<tbody>
<tr><td data-l="Classe"><b>CU 1</b></td><td data-l="Situazione">all'interno, all'asciutto</td><td data-l="Umidità">costantemente sotto il 20%</td><td data-l="Organismi">raramente insetti (es. lictide)</td></tr>
<tr><td data-l="Classe"><b>CU 2</b></td><td data-l="Situazione">interno o sotto tettoia, possibili condensazioni</td><td data-l="Umidità">a volte oltre il 20%</td><td data-l="Organismi">come CU 1, più funghi dell'azzurramento</td></tr>
<tr><td data-l="Classe"><b>CU 3.1</b></td><td data-l="Situazione">esterno fuori terra, bagnature brevi</td><td data-l="Umidità">a volte o spesso oltre il 20%</td><td data-l="Organismi">come CU 2, più funghi della carie</td></tr>
<tr><td data-l="Classe"><b>CU 3.2</b></td><td data-l="Situazione">esterno fuori terra, bagnature lunghe</td><td data-l="Umidità">spesso oltre il 20%</td><td data-l="Organismi">come CU 3.1</td></tr>
<tr><td data-l="Classe"><b>CU 4</b></td><td data-l="Situazione">a contatto con il suolo o con acqua dolce</td><td data-l="Umidità">costantemente oltre il 20%</td><td data-l="Organismi">come CU 3, più carie soffice e batteri</td></tr>
<tr><td data-l="Classe"><b>CU 5</b></td><td data-l="Situazione">in acqua salata</td><td data-l="Umidità">costantemente oltre il 20%</td><td data-l="Organismi">come CU 4, più organismi marini</td></tr>
</tbody></table></div>
<p class="muted" style="font-size:.9rem">Fonte: tabelle UNI EN 335:2013 riportate da Lignum {f(7)}. Le classi di utilizzo non indicano la vita utile di un elemento {f(7)}.</p>
<h2>Cosa significa in casa</h2>
<ul>
<li>Il mobile in salotto è in CU 1: se ha i tarli, quasi sempre li ha portati da un ambiente più umido.</li>
<li>Travi di un sottotetto freddo, stavoli, cantine, porticati possono stare in CU 2: lì insetti e funghi trovano condizioni migliori.</li>
<li>Per questo, insieme al trattamento, consigliamo sempre di correggere l'ambiente: ventilazione, riscaldamento, eliminazione delle infiltrazioni.</li>
</ul>
"""

BODY2["durabilita-specie"] = f"""
<p class="dropcap">Non tutti i legni sono uguali davanti a insetti e funghi. Ci sono specie che la natura ha armato meglio di altre, e dentro lo stesso tronco c'è una parte che resiste e una che no.</p>
<h2>Durame e alburno</h2>
<p>L'<b>alburno</b> è la parte esterna e più giovane del tronco: è ricco di sostanze nutritive ed è sempre poco durabile, in qualsiasi specie {f(7)}. Il <b>durame</b>, la parte interna, contiene sostanze che in alcune specie lo rendono molto più resistente. Le classi di durabilità si riferiscono al durame {f(6)}{f(7)}.</p>
<h2>Le classi di durabilità</h2>
<p>Per i funghi la norma UNI EN 350 usa una scala da 1 (molto durabile) a 5 (non durabile) {f(6)}. Per le larve dei coleotteri indica se il durame è <b>D</b>, durevole, o <b>S</b>, non durevole {f(7)}.</p>
<div class="table-wrap"><table class="compare">
<thead><tr><th>Specie</th><th>Funghi (1–5)</th><th>Capricorno delle case</th><th>Tarlo comune</th></tr></thead>
<tbody>
<tr><td data-l="Specie"><b>Robinia</b></td><td data-l="Funghi">1–2</td><td data-l="Capricorno">non attaccata (latifoglia)</td><td data-l="Tarlo">D</td></tr>
<tr><td data-l="Specie"><b>Castagno</b></td><td data-l="Funghi">2</td><td data-l="Capricorno">non attaccato (latifoglia)</td><td data-l="Tarlo">D</td></tr>
<tr><td data-l="Specie"><b>Quercia (rovere)</b></td><td data-l="Funghi">2–4</td><td data-l="Capricorno">non attaccata (latifoglia)</td><td data-l="Tarlo">D</td></tr>
<tr><td data-l="Specie"><b>Larice</b></td><td data-l="Funghi">3–4</td><td data-l="Capricorno">D</td><td data-l="Tarlo">D</td></tr>
<tr><td data-l="Specie"><b>Pino</b></td><td data-l="Funghi">3–4</td><td data-l="Capricorno">D</td><td data-l="Tarlo">D</td></tr>
<tr><td data-l="Specie"><b>Abete bianco</b></td><td data-l="Funghi">4</td><td data-l="Capricorno">S</td><td data-l="Tarlo">S</td></tr>
<tr><td data-l="Specie"><b>Abete rosso</b></td><td data-l="Funghi">4</td><td data-l="Capricorno">S</td><td data-l="Tarlo">S</td></tr>
<tr><td data-l="Specie"><b>Acero di montagna</b></td><td data-l="Funghi">5</td><td data-l="Capricorno">non attaccato (latifoglia)</td><td data-l="Tarlo">D</td></tr>
<tr><td data-l="Specie"><b>Faggio</b></td><td data-l="Funghi">5</td><td data-l="Capricorno">non attaccato (latifoglia)</td><td data-l="Tarlo">S</td></tr>
<tr><td data-l="Specie"><b>Frassino</b></td><td data-l="Funghi">5</td><td data-l="Capricorno">non attaccato (latifoglia)</td><td data-l="Tarlo">S</td></tr>
<tr><td data-l="Specie"><b>Alburno di qualsiasi specie</b></td><td data-l="Funghi">5</td><td data-l="Capricorno">attaccabile</td><td data-l="Tarlo">attaccabile</td></tr>
</tbody></table></div>
<p class="muted" style="font-size:.9rem">Valori del durame secondo UNI EN 350, dalla tabella di Lignum {f(7)}. Il capricorno delle case attacca solo le conifere {f(1)}{f(7)}.</p>
<h2>Cosa ce ne facciamo in bottega</h2>
<ul>
<li><b>Le travi delle case carniche</b> sono spesso di abete: classe 4 e non durevole contro capricorno e tarlo. È il motivo per cui le vediamo attaccate così spesso.</li>
<li><b>Il larice</b>, nel durame, resiste molto meglio: per questo era la scelta tradizionale per le parti più esposte.</li>
<li><b>Nei mobili</b> le zone più attaccate sono quasi sempre di alburno o di legni teneri: fondi, retri, cassetti, parti interne in abete o faggio.</li>
<li><b>Nei mobili nuovi</b> scegliamo e posizioniamo le essenze anche in base a questo: il durame dove serve resistenza, l'alburno escluso dove c'è rischio.</li>
</ul>
"""

BODY2["valutare-danni-travi"] = f"""
<p class="dropcap">«È ancora sicura?» è la prima domanda di chi scopre i tarli in una trave. La risposta onesta è: dipende, e va verificato. Ecco come ragioniamo.</p>
<h2>Cosa guardiamo durante il sopralluogo</h2>
<ol class="cycle">
<li><b>Chi ha fatto il danno.</b> Fori ovali grandi su conifera fanno pensare al capricorno, che scava a fondo; fori rotondi piccoli al tarlo comune; legno che si sbriciola in cubetti a una carie bruna. La diagnosi cambia tutto.</li>
<li><b>Se l'attacco è attivo.</b> Rosume fresco, fori dai bordi chiari, rumore di rosicchiamento: un attacco attivo va fermato subito.</li>
<li><b>Quanto è profondo.</b> Si batte la trave per sentire dove suona vuota e si prova la consistenza del legno con una punta: dove affonda senza resistenza, il legno è compromesso.</li>
<li><b>Dove si trova il danno.</b> Un attacco agli spigoli o in superficie pesa meno di uno vicino agli appoggi, dove la trave lavora di più e spesso l'umidità ristagna.</li>
<li><b>Perché è successo.</b> Infiltrazioni, condensa, contatto con murature umide: se la causa resta, il problema tornerà.</li>
</ol>
<div class="callout"><b>La carie è il caso più delicato.</b> Gli insetti tolgono legno in modo visibile, la carie bruna lo indebolisce anche dove sembra ancora integro: un attacco anche iniziale può ridurre molto la resistenza a flessione {f(9)}.</div>
<h2>Cosa può succedere dopo</h2>
<ul>
<li><b>Danno superficiale, attacco attivo</b>: disinfestazione ad aria calda sul posto e impregnazione preventiva.</li>
<li><b>Danno esteso ma sezione ancora adeguata</b>: disinfestazione e, se serve, consolidamento delle parti indebolite.</li>
<li><b>Sezione compromessa o carie diffusa</b>: serve la verifica di un tecnico strutturista, che valuta se rinforzare o sostituire l'elemento. In questi casi lo diciamo chiaramente.</li>
</ul>
<p>Disinfestare una trave ferma il danno ma non restituisce il legno perso. Per questo un attacco preso in tempo costa molto meno di uno trascurato.</p>
"""

BODY2["leggere-termocamera"] = f"""
<p class="dropcap">Durante i trattamenti a calore usiamo la termocamera. È uno strumento potente, ma va saputo leggere, e va detto con onestà anche cosa non può fare.</p>
<figure style="margin:1.5em 0"><img src="/img/termo-mobile.jpg" alt="Immagine termica di un mobile durante il trattamento" loading="lazy" style="width:100%"><figcaption class="credit">Un mobile durante il trattamento: giallo e bianco sono le zone più calde, viola e blu le più fredde.</figcaption></figure>
<h2>Cosa mostrano i colori</h2>
<p>La termocamera misura la radiazione infrarossa emessa dalle superfici e la traduce in una scala di colori. Nella scala che usiamo il <b>bianco e il giallo</b> sono le zone più calde, l'<b>arancio e il magenta</b> quelle intermedie, il <b>viola e il blu</b> le più fredde. La barra accanto all'immagine è la legenda.</p>
<h2>Cosa ci dice</h2>
<ul>
<li><b>Se il calore è uniforme.</b> Un mobile tutto giallo e arancio, piedi e cornici compresi, è un mobile riscaldato bene; una zona blu in mezzo al caldo è una zona da recuperare.</li>
<li><b>Dove il calore arriva tardi.</b> Parti spesse, incastri, angoli, il contatto con il pavimento o con un muro freddo.</li>
<li><b>Come si muove il calore</b> nelle strutture trattate sul posto, come un parquet o un solaio.</li>
</ul>
<h2>Cosa non ci dice</h2>
<div class="callout"><b>La termocamera vede la superficie, non il cuore del legno.</b> Una superficie calda non significa che il centro di una trave spessa abbia già raggiunto la temperatura letale: il calore impiega tempo a penetrare. Per questo la termocamera non sostituisce l'esperienza sui tempi di trattamento in base a specie, spessore e umidità del legno: la completa.</div>
<p>È lo stesso principio che spieghiamo nella pagina su <a href="/antitarlo/sapere/calore-e-microonde/">calore e microonde</a>: conta la temperatura raggiunta dove stanno le larve, mantenuta abbastanza a lungo.</p>
"""

BODY2["storia-trattamenti"] = f"""
<p class="dropcap">Per buona parte del Novecento il legno si è difeso con la chimica pesante. Molte travi e molti mobili antichi che restauriamo ne portano ancora le tracce.</p>
<h2>Le sostanze di ieri</h2>
<p>Tra i preservanti usati per decenni c'erano il lindano (γ-HCH), il pentaclorofenolo (PCP) e il DDT. Oggi sono vietati {f(10)}. Oltre ai rischi per chi li applicava e per chi viveva negli ambienti trattati, hanno avuto effetti gravi sulla fauna: hanno causato una forte mortalità tra i pipistrelli che si rifugiano nei sottotetti {f(10)}.</p>
<h2>Il principio di oggi: prima la costruzione, poi la chimica</h2>
<p>Le indicazioni attuali capovolgono l'approccio. I preservanti con principi attivi biocidi vanno usati solo se, dopo aver applicato tutte le misure preventive possibili, rimane un rischio di infestazione {f(6)}. Le misure principali sono costruttive: scegliere la specie giusta, tenere il legno asciutto, ventilato, lontano dal terreno, e curarlo nel tempo {f(6)}{f(7)}. I trattamenti curativi vanno affidati a uno specialista {f(7)}.</p>
<h2>Dalla chimica alla fisica</h2>
<p>Per eliminare gli insetti già presenti oggi si usano soprattutto metodi fisici, che non lasciano residui:</p>
<ul>
<li><b>Calore</b>, con camere a microonde o aria calda: lo studio del CNR sulle microonde contro il capricorno è del 1994 {f(2)}.</li>
<li><b>Anossia</b>, cioè assenza di ossigeno: diffusa nella gestione delle collezioni museali dagli anni Novanta {f(3)}.</li>
<li><b>Controllo strumentale</b>: la termocamera permette di verificare dove arriva il calore.</li>
</ul>
<div class="callout"><b>Se restauriamo un pezzo trattato in passato</b>, ne teniamo conto: i vecchi preservanti possono essere ancora presenti nel legno, e le lavorazioni vanno fatte con le dovute protezioni.</div>
"""

BODY2["calendario"] = f"""
<p class="dropcap">I tarli hanno le loro stagioni. Conoscerle aiuta ad accorgersi in tempo di un attacco e a scegliere il momento giusto per intervenire.</p>
<div class="cal reveal">
  <div><b>Inverno</b><span>gen · feb · mar</span><p>Le larve lavorano nel legno, invisibili. È il momento migliore per sopralluoghi e lavori su tetti e solai, prima della stagione degli sfarfallamenti.</p></div>
  <div><b>Primavera</b><span>apr · mag · giu</span><p>Con il caldo cominciano a uscire gli adulti del tarlo comune: compaiono fori nuovi e polvere fresca. Chiudi i fori vecchi con la cera e controlla i retri dei mobili.</p></div>
  <div><b>Estate</b><span>lug · ago · set</span><p>Escono gli adulti del capricorno delle case. Nelle travi infestate, la sera, a volte si sente rosicchiare. Attenzione anche agli sciami di termiti alate.</p></div>
  <div><b>Autunno</b><span>ott · nov · dic</span><p>Si controlla se i fori chiusi in primavera si sono riaperti. Si accende il riscaldamento: il legno si asciuga, un buon momento per programmare i trattamenti.</p></div>
</div>
<p class="muted" style="font-size:.9rem">Le stagioni sono indicative: dipendono dalla specie, dall'altitudine e dalla temperatura degli ambienti. In una casa riscaldata il ciclo dei tarli può accelerare {f(4)}.</p>
<h2>Tre abitudini che bastano</h2>
<ol>
<li><b>In primavera</b>, la prova della cera: chiudi i fori esistenti con cera d'api e annota la data {f(1)}.</li>
<li><b>In autunno</b>, il controllo: fori riaperti o nuovi significano attacco attivo {f(1)}.</li>
<li><b>Ogni anno</b>, uno sguardo con la torcia a retri, fondi dei cassetti, piedi dei mobili e appoggi delle travi.</li>
</ol>
<p>Se trovi qualcosa, mandaci una foto: con il servizio assistenza gratuito legato alla garanzia ti ricordiamo noi anche le scadenze della manutenzione.</p>
"""

BODY2["legno-di-recupero"] = f"""
<p class="dropcap">Tavole di fienile, travi di demolizione, mobili trovati in soffitta: il legno di recupero ha una bellezza che il legno nuovo non ha. Ma può portare con sé ospiti indesiderati.</p>
<h2>I rischi</h2>
<ul>
<li><b>Insetti</b>: il legno rimasto per anni in ambienti freddi e umidi, come stalle, fienili e soffitte, è il più esposto ai tarli {f(1)}.</li>
<li><b>Termiti</b>: le tavole infestate le portano dentro casa senza che si veda nulla dall'esterno.</li>
<li><b>Funghi</b>: tavole rimaste a contatto con il terreno o con muri umidi possono avere carie in corso {f(6)}.</li>
<li><b>Vecchi trattamenti</b>: il legno può essere stato trattato con preservanti oggi vietati {f(10)}.</li>
</ul>
<h2>Come lo rendiamo sicuro</h2>
<ol class="cycle">
<li><b>Selezione</b>: scartiamo le parti con carie avanzata o troppo indebolite.</li>
<li><b>Bonifica a microonde</b>: le tavole passano nella camera prima della lavorazione, e il calore elimina uova, larve e adulti.</li>
<li><b>Asciugatura</b>: il legno deve arrivare all'umidità giusta per l'ambiente in cui andrà, altrimenti si muove e torna a rischio.</li>
<li><b>Lavorazione e finitura</b>: in falegnameria, con le finiture adatte.</li>
</ol>
<div class="callout"><b>Le parole di un cliente.</b> «Un grande risultato estetico, con la certezza di non portare dentro casa tarli o termiti.» Franco P., per tavole usate a rivestimento di pareti e soffitti.</div>
"""

FAQ_TECNICHE = [
    ("I fori vecchi nei mobili antichi sono un problema?", "Non necessariamente. Fori scuri, senza polvere fresca, sono spesso il segno di un attacco esaurito anni fa. Per saperlo: chiudili con la cera e controlla dopo qualche mese. Se ne compaiono di nuovi, l'attacco è attivo."),
    ("Il freddo uccide i tarli?", "Il congelamento può eliminarli in piccoli oggetti: l'UFAM indica −18 °C per una settimana, avvertendo dei rischi per impiallacciature e incollaggi. Per mobili e strutture non è una soluzione pratica."),
    ("Perché le travi di abete sono così attaccate?", "Perché il durame dell'abete, secondo la norma UNI EN 350, è non durevole contro capricorno e tarlo comune, e l'alburno di qualsiasi specie è sempre attaccabile. Il larice resiste molto meglio."),
    ("Un mobile trattato può essere attaccato di nuovo?", "Sì: il trattamento elimina gli insetti presenti ma non rende il legno immune. Per questo contano l'ambiente asciutto, i controlli periodici e, sulle strutture, l'impregnazione."),
    ("Microonde e calore rovinano la vernice?", "Il trattamento è controllato proprio per non alterare il manufatto. Metalli, dorature e parti incollate vanno valutati prima; per materiali sensibili al calore si usa l'anossia."),
    ("Le termiti ci sono anche al Nord?", "Sì. Reticulitermes lucifugus è diffusa in gran parte d'Italia, e danni a edifici sono stati documentati anche in Piemonte."),
]

GLOSSARIO2 = [
    ("Carie bruna", "degrado del legno causato da funghi che attaccano la cellulosa: il legno scurisce, si alleggerisce e si spacca in cubetti."),
    ("Carie bianca", "degrado che attacca anche la lignina: il legno diventa chiaro, fibroso, spugnoso."),
    ("Funghi cromogeni", "muffe e funghi dell'azzurramento: macchiano il legno ma non ne riducono la resistenza."),
    ("Classe di utilizzo (CU)", "secondo UNI EN 335, la situazione in cui si trova il legno (da CU 1, interno asciutto, a CU 5, acqua di mare) e gli organismi che può incontrare."),
    ("Classe di durabilità", "secondo UNI EN 350, la resistenza naturale del durame di una specie ai funghi (da 1, molto durabile, a 5, non durabile) e agli insetti (D o S)."),
    ("Termografia", "rilievo della temperatura delle superfici con una termocamera, che la traduce in una scala di colori."),
    ("Bonifica", "trattamento che elimina gli insetti da un manufatto o da un lotto di legno prima dell'uso."),
    ("Sfarfallamento", "l'uscita dell'insetto adulto dal legno, che lascia il foro."),
]
