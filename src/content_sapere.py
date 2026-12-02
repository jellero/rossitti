"""Il sapere: approfondimenti tecnici sui tarli e sui trattamenti.
Ogni affermazione tecnica è legata a una fonte in FONTI (citata con [n] nel testo)."""

WM = "https://upload.wikimedia.org/wikipedia/commons/thumb/"

# Foto Wikimedia Commons: (url, autore, licenza, pagina del file)
FOTO = {
    'holzwurm-loecher': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4a/Holzwurm_loecher.jpg/1280px-Holzwurm_loecher.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail', 'Kai-Martin Knaak', 'CC BY-SA 3.0', 'https://commons.wikimedia.org/wiki/File:Holzwurm_loecher.jpg'),
    'holzwurm-frassbild': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f3/Holzwurm_frassbild_aussen.jpg/1280px-Holzwurm_frassbild_aussen.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail', 'Kai-Martin Knaak', 'CC BY-SA 3.0', 'https://commons.wikimedia.org/wiki/File:Holzwurm_frassbild_aussen.jpg'),
    'holzwurm-gaenge': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a8/Holzwurm_gaenge.jpg/1280px-Holzwurm_gaenge.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail', 'Kai-Martin Knaak', 'CC BY-SA 3.0', 'https://commons.wikimedia.org/wiki/File:Holzwurm_gaenge.jpg'),
    'larva-anobium': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c7/Foto_tarlo_del_legno_in_larva.jpg/1280px-Foto_tarlo_del_legno_in_larva.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail', 'Natuky', 'CC BY-SA 4.0', 'https://commons.wikimedia.org/wiki/File:Foto_tarlo_del_legno_in_larva.jpg'),
    'hausbock-danno': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/8/83/Hausbockkaefer-beispiel.jpg/1280px-Hausbockkaefer-beispiel.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail', 'Ralf Roletschek', 'GFDL 1.2', 'https://commons.wikimedia.org/wiki/File:Hausbockkaefer-beispiel.jpg'),
    'fori-texture': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bf/Wood_texture_with_wormholes.jpg/1280px-Wood_texture_with_wormholes.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail', 'wheatfields', 'CC BY 2.0', 'https://commons.wikimedia.org/wiki/File:Wood_texture_with_wormholes.jpg'),
    'manico-distrutto': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/BroomstickDestroyedByWoodworm_3866.jpg/1280px-BroomstickDestroyedByWoodworm_3866.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail', 'Túrelio', 'CC BY-SA 3.0 de', 'https://commons.wikimedia.org/wiki/File:BroomstickDestroyedByWoodworm_3866.jpg'),
    "anobium": (WM + "e/e0/Anobium_punctatum_above.jpg/1280px-Anobium_punctatum_above.jpg", "Siga", "CC BY-SA 3.0",
                "https://commons.wikimedia.org/wiki/File:Anobium_punctatum_above.jpg"),
    "hylotrupes": (WM + "0/02/Hylotrupes_bajulus01.jpg/1280px-Hylotrupes_bajulus01.jpg", "Siga", "Pubblico dominio",
                   "https://commons.wikimedia.org/wiki/File:Hylotrupes_bajulus01.jpg"),
    "lyctus": (WM + "b/b9/Individuen_Lyctus_brunneus.JPG/1280px-Individuen_Lyctus_brunneus.JPG", "Malte Jörn Krafft", "CC BY-SA 3.0",
               "https://commons.wikimedia.org/wiki/File:Individuen_Lyctus_brunneus.JPG"),
    "lyctus_danno": (WM + "0/0d/Lyctus_brunneus_Fra%C3%9Fbild.JPG/1280px-Lyctus_brunneus_Fra%C3%9Fbild.JPG", "Malte Jörn Krafft", "CC BY-SA 3.0",
                     "https://commons.wikimedia.org/wiki/File:Lyctus_brunneus_Fra%C3%9Fbild.JPG"),
    "xestobium": (WM + "3/3d/Xestobium_rufovillosum.JPG/1280px-Xestobium_rufovillosum.JPG", "Gilles San Martin", "CC BY-SA 3.0",
                  "https://commons.wikimedia.org/wiki/File:Xestobium_rufovillosum.JPG"),
    "xestobium_danno": (WM + "c/cb/Xestobium_rufovillosum_Schadbild.jpg/1280px-Xestobium_rufovillosum_Schadbild.jpg", "Mätes II.", "CC BY-SA 3.0",
                        "https://commons.wikimedia.org/wiki/File:Xestobium_rufovillosum_Schadbild.jpg"),
    "termiti": (WM + "2/28/Isoptera_%28Termiti%29_-_foto_1.JPG/1280px-Isoptera_%28Termiti%29_-_foto_1.JPG", "Marco Vinci", "CC BY-SA 3.0",
                "https://commons.wikimedia.org/wiki/File:Isoptera_(Termiti)_-_foto_1.JPG"),
    "danno": (WM + "9/95/FloorboardWithWoodwormDamage.JPG/1280px-FloorboardWithWoodwormDamage.JPG", "ML5 (en.wikipedia)", "Pubblico dominio",
              "https://commons.wikimedia.org/wiki/File:FloorboardWithWoodwormDamage.JPG"),
    "uova": (WM + "9/94/Anobium_punctatum_huevos_20120803.jpg/1280px-Anobium_punctatum_huevos_20120803.jpg", "Luis Fernández García", "CC BY-SA 3.0",
             "https://commons.wikimedia.org/wiki/File:Anobium_punctatum_huevos_20120803.jpg"),
}

FONTI = [
    ("UFAM – Ufficio federale dell'ambiente (Svizzera), «Parassiti del legno», 2021",
     "https://www.bafu.admin.ch/it/parassiti-del-legno"),
    ("D. Andreuccetti, M. Bini, A. Ignesti, A. Gambetta, R. Olmi (CNR-IFAC), «Microwave Destruction of Woodworms», 1994",
     "https://iris.cnr.it/handle/20.500.14243/125298"),
    ("D. Gulotta, P. Fermo, L. Toniolo, S. Goidanich (Politecnico di Milano, Università di Milano), «Anoxic treatment for the disinfestation of wood cultural heritage», 2015",
     "https://re.public.polimi.it/handle/11311/968889"),
    ("Università di Ferrara, corso di Ecologia urbana: insetti xilofagi e fori di sfarfallamento",
     "https://www.unife.it/scienze/biologia/Insegnamenti/ecologia-urbana-1/sesto-file"),
    ("Provincia autonoma di Trento, «Il legno di risonanza»",
     "https://www.provincia.tn.it/News/Approfondimenti/Il-legno-di-risonanza"),
]


def f(n):
    return f'<sup><a href="#fonti">[{n}]</a></sup>'


INSETTI = [
    dict(id="anobium", nome="Tarlo comune", lat="Anobium punctatum", foto="anobium",
         dati=[("Adulto", "2,5–5 mm, bruno"), ("Foro di uscita", "rotondo, 1–2 mm"), ("Legni", "latifoglie e conifere, soprattutto l'alburno"),
               ("Dove", "mobili, pavimenti, cornici, travi"), ("Ciclo", "da 1 a diversi anni")],
         testo="È il tarlo più comune in Europa centrale " + f(1) + ", quello dei mobili di casa. Le larve scavano gallerie fitte riempite di rosume granuloso; l'adulto esce da fori rotondi di uno o due millimetri " + f(4) + ". Ha bisogno di legno con un'umidità intorno al 16% o più " + f(1) + ": per questo lo troviamo soprattutto nei mobili rimasti in cantine, soffitte e stanze fredde."),
    dict(id="hylotrupes", nome="Capricorno delle case", lat="Hylotrupes bajulus", foto="hylotrupes",
         dati=[("Adulto", "8–25 mm"), ("Foro di uscita", "ovale, circa 3×7 mm e oltre"), ("Legni", "solo conifere: abete, pino, larice"),
               ("Dove", "travi, tetti, solai, capriate"), ("Ciclo larvale", "da 2 a 10 anni")],
         testo="È il più pericoloso per le strutture. Attacca solo il legno di conifera " + f(1) + " e le sue larve possono restare nella trave per molti anni, scavando sotto una superficie che sembra integra " + f(1) + ". I fori di uscita sono ovali e grandi " + f(1) + f(4) + ". Nelle travi infestate a volte si sente il rosicchiare delle larve: lo cita anche l'UFAM, che suggerisce di ascoltare di notte con uno stetoscopio " + f(1) + "."),
    dict(id="lyctus", nome="Lictide", lat="Lyctus brunneus", foto="lyctus",
         dati=[("Adulto", "circa 5 mm"), ("Foro di uscita", "rotondo, circa 1 mm"), ("Legni", "solo latifoglie (legno duro)"),
               ("Dove", "parquet, mobili, listelli, legno giovane"), ("Rosume", "finissimo, come farina")],
         testo="Attacca solo il legno duro " + f(1) + " e lascia fori minuscoli, di circa un millimetro " + f(1) + f(4) + ". Il rosume è una polvere sottilissima, che esce dai fori come farina."),
    dict(id="xestobium", nome="Orologio della morte", lat="Xestobium rufovillosum", foto="xestobium",
         dati=[("Adulto", "5–7 mm"), ("Foro di uscita", "rotondo, circa 3 mm"), ("Legni", "latifoglie, specie quercia"),
               ("Dove", "travi antiche, strutture umide"), ("Segno tipico", "il ticchettio")],
         testo="Deve il nome al ticchettio con cui gli adulti si richiamano, che nel silenzio delle case antiche si sente bene. Predilige il legno di quercia già indebolito dall'umidità e dai funghi: dove compare, oltre a disinfestare bisogna capire da dove arriva l'umidità."),
    dict(id="termiti", nome="Termiti", lat="Reticulitermes, Kalotermes", foto="termiti",
         dati=[("Cosa sono", "insetti sociali, non coleotteri"), ("Segni", "gallerie lungo le venature, superficie intatta"),
               ("Legni", "tutti, specie se umidi"), ("Dove", "legno a contatto con murature e terreno"), ("Attenzione", "serve un intervento mirato")],
         testo="Non sono tarli, ma vengono spesso confuse con loro. Vivono in colonie e svuotano il legno lungo le venature lasciando intatta la superficie. Le tavole di recupero infestate vanno trattate prima di entrare in casa: è quello che facciamo con la camera a microonde quando lavoriamo legno antico per rivestimenti e arredi."),
]

ARTICOLI = [
    dict(slug="insetti-del-legno", titolo="I nemici del legno: riconoscerli dai fori",
         kicker="Il sapere · Entomologia", img="Q30A8665 copia.jpg",
         desc="Tarlo comune, capricorno delle case, lictide, orologio della morte, termiti: chi sono, che legni attaccano e come riconoscerli dai fori di uscita."),
    dict(slug="ciclo-biologico", titolo="Il ciclo del tarlo: perché il danno si vede tardi",
         kicker="Il sapere · Biologia", img="legno-numerato-ridotta.jpg",
         desc="Uova, larve, pupe, adulti: come vive un tarlo dentro il legno, quanto dura ogni fase e perché un trattamento serio deve colpirle tutte."),
    dict(slug="calore-e-microonde", titolo="Calore e microonde: la fisica del trattamento",
         kicker="Il sapere · Tecnologia", img="Q30A8664 copia.jpg",
         desc="A che temperatura muore una larva, perché le microonde la scaldano più del legno, perché conta il cuore della trave e non la superficie."),
    dict(slug="anossia", titolo="Anossia: quando togliere l'ossigeno è la scelta giusta",
         kicker="Il sapere · Conservazione", img="img-liuteria/lavorazioneviolino4.jpg",
         desc="Come funziona il trattamento in atmosfera priva di ossigeno, quanto dura, cosa dicono gli studi sugli effetti sul legno e sulle finiture."),
    dict(slug="confronto-metodi", titolo="Confronto tra i metodi di disinfestazione",
         kicker="Il sapere · Metodi", img="slide-macchine3.jpg",
         desc="Insetticidi, congelamento, forno, microonde, aria calda, anossia: cosa fa ciascuno, dove arriva, che rischi comporta."),
    dict(slug="prevenzione", titolo="Prevenzione e conservazione del legno",
         kicker="Il sapere · Prevenzione", img="Q30A8681 copia.jpg",
         desc="L'umidità del legno, i controlli periodici, il trucco della cera nei fori, l'impregnazione: come evitare che i tarli tornino."),
]

GLOSSARIO = [
    ("Alburno", "la parte esterna e più giovane del tronco, più chiara e ricca di sostanze nutritive: è quella che i tarli preferiscono."),
    ("Durame", "la parte interna del tronco, più scura e resistente; viene attaccata più raramente."),
    ("Rosume", "la polvere (escrementi e frammenti di legno) che le larve lasciano nelle gallerie e che esce dai fori."),
    ("Foro di sfarfallamento", "il foro da cui l'insetto adulto esce dal legno; forma e misura aiutano a riconoscere la specie."),
    ("Xilofago", "che si nutre di legno."),
    ("Anossia", "assenza di ossigeno; in conservazione, trattamento in atmosfera di gas inerte."),
    ("Impregnazione", "applicazione di un prodotto protettivo che penetra nel legno e lo rende inappetibile agli insetti."),
    ("Umidità del legno", "la quantità d'acqua contenuta nel legno, in percentuale sul peso secco; decide se il tarlo può svilupparsi."),
]


# ------------------------------------------------------------------ TESTI DEGLI APPROFONDIMENTI
BODY = {}

BODY["ciclo-biologico"] = f"""
<p class="dropcap">Un mobile può sembrare sano per anni mentre dentro qualcuno mangia. È la ragione per cui i tarli spaventano: quello che vediamo, i fori, è solo la porta d'uscita di un lavoro cominciato molto tempo prima.</p>
<h2>Quattro fasi, una sola visibile</h2>
<ol class="cycle">
<li><b>L'uovo.</b> La femmina adulta depone le uova nelle fessure del legno, nei vecchi fori, nelle giunture, sulle parti grezze e non verniciate. Le uova sono minuscole e quasi invisibili.</li>
<li><b>La larva.</b> Appena nata, la larva entra nel legno e comincia a scavare. È la fase più lunga e l'unica che fa danni: a seconda della specie, del legno e dell'ambiente può durare da 2 a 10 anni {f(1)}.</li>
<li><b>La pupa.</b> Vicino alla superficie la larva si trasforma in pupa, ferma, dentro una piccola camera scavata nel legno.</li>
<li><b>L'adulto.</b> L'insetto adulto rompe la superficie ed esce: quel buco è il foro di sfarfallamento. Vive poco, il tempo di accoppiarsi e deporre nuove uova, spesso nello stesso mobile.</li>
</ol>
<div class="callout"><b>Perché conta per il trattamento.</b> In un legno infestato ci sono contemporaneamente uova, larve di età diverse, pupe. Un trattamento serio deve raggiungerle tutte, anche quelle in profondità. È per questo che il calore deve arrivare al cuore del pezzo e che l'anossia deve durare abbastanza a lungo.</div>
<h2>Che cosa decide se il tarlo sopravvive</h2>
<p>Il fattore principale è l'<b>umidità del legno</b>. Il tarlo comune infesta il legno con un'umidità del 16% o superiore, mentre negli ambienti interni riscaldati il legno si stabilizza intorno all'8–10% {f(1)}. Per questo un mobile in salotto è molto meno a rischio dello stesso mobile in cantina o in un fienile.</p>
<p>Contano anche il <b>tipo di legno</b> e la sua parte: gli insetti preferiscono il legno giovane e l'alburno, la parte esterna del tronco, mentre il durame viene attaccato più raramente {f(1)}.</p>
<h2>Leggere i segni nel tempo</h2>
<ul>
<li><b>Fori nuovi</b>: sono la prova più affidabile di un attacco in corso. Un trucco suggerito dall'UFAM: chiudere i fori esistenti con un po' di cera o carta e controllare se ne compaiono di nuovi {f(1)}.</li>
<li><b>Rosume</b>: la polvere sotto il mobile fa pensare a un'infestazione, ma da sola non la dimostra {f(1)}: può cadere anche da gallerie vecchie quando il mobile viene spostato.</li>
<li><b>Rumore</b>: di notte, con uno stetoscopio, a volte si sentono le larve che rosicchiano {f(1)}.</li>
</ul>
"""

BODY["calore-e-microonde"] = f"""
<p class="dropcap">Una larva di tarlo è fatta in gran parte d'acqua e sopporta male il calore. Basta superare di poco i cinquanta gradi perché muoia. Il problema non è scaldare: è scaldare <i>dove serve</i>, senza rovinare il legno.</p>
<h2>La temperatura letale</h2>
<p>Uno studio del CNR sul capricorno delle case ha misurato con cura la temperatura letale delle larve: si colloca in un intervallo stretto intorno ai <b>52–53 °C</b> e varia di qualche grado con il peso della larva {f(2)}. Oltre questa soglia la larva non sopravvive.</p>
<p>Per piccoli oggetti l'UFAM indica anche un metodo casalingo: forno o sauna a 60 °C per 12 ore, avvertendo però che il calore prolungato può danneggiare impiallacciature, giunti incollati e parti in plastica {f(1)}. È esattamente il motivo per cui il trattamento termico di un mobile di valore va controllato da chi conosce il legno.</p>
<h2>Perché le microonde funzionano così bene</h2>
<p>Le microonde scaldano le molecole d'acqua. Il legno stagionato ne contiene poca, la larva molta. Lo stesso studio del CNR mostra, con un modello teorico confermato dagli esperimenti, che le larve investite dal campo elettromagnetico raggiungono temperature <b>sensibilmente più alte del legno che le circonda</b> {f(2)}.</p>
<p>In pratica il calore nasce dentro il pezzo, dove si trovano le larve, invece di dover attraversare il legno dall'esterno. Ne derivano tempi brevi e un riscaldamento più uniforme del manufatto.</p>
<div class="callout"><b>Dove serve esperienza.</b> Metalli (chiodi, cerniere, serrature), dorature, parti incollate e legni di spessore molto diverso nello stesso mobile reagiscono in modo diverso alle microonde. Per questo ogni pezzo va valutato prima del trattamento e, se serve, preparato.</div>
<figure style="margin:2em 0"><img src="/img/termo-mobile.jpg" alt="Immagine termica di un mobile durante il trattamento" loading="lazy" style="width:100%"><figcaption class="credit">Un mobile visto con la termocamera durante il trattamento: le zone chiare sono le più calde. È così che verifichiamo che il calore arrivi ovunque.</figcaption></figure>
<h2>Aria calda per le strutture</h2>
<figure style="margin:0 0 1.5em"><img src="/img/aerotermico-tetto-telo.jpg" alt="Tetto avvolto da un telo durante il trattamento ad aria calda" loading="lazy" style="width:100%"><figcaption class="credit">Trattamento ad aria calda di un tetto: il telo trattiene il calore portato dai tubi dell'impianto.</figcaption></figure>
<p>Una trave non entra in una camera a microonde. Per tetti, solai, scale e pavimenti si porta il calore sul posto con aria calda controllata. Qui la regola è una sola: la temperatura letale deve essere raggiunta <b>al cuore della trave</b>, non soltanto in superficie, e mantenuta abbastanza a lungo. Una trave di grande sezione si scalda lentamente, e le larve del capricorno possono trovarsi in profondità.</p>
<h2>Cosa il calore non fa</h2>
<p>Il calore elimina gli insetti presenti, ma non lascia nel legno alcuna protezione: un legno disinfestato può essere attaccato di nuovo. Per le strutture esposte consigliamo quindi di proseguire con l'<a href="/antitarlo/impregnazione/">impregnazione preventiva</a>.</p>
"""

BODY["anossia"] = f"""
<p class="dropcap">Ci sono oggetti che non sopportano il calore: una tela dipinta, un libro antico, un arazzo, una scultura dorata. Per loro si usa un principio semplice: senza ossigeno nessun insetto può vivere.</p>
<h2>Come funziona</h2>
<p>L'oggetto viene chiuso in un involucro a tenuta e l'aria viene sostituita da un gas inerte, di solito azoto, fino a portare l'ossigeno a concentrazioni bassissime {f(3)}. I metodi usati in conservazione sono diversi: statici, in cui l'oggetto resta sigillato; dinamici, con un flusso continuo di azoto; misti, con assorbitori di ossigeno {f(3)}. Il sistema VELOXY® che utilizziamo lavora con ossigeno inferiore allo 0,2%.</p>
<h2>Quanto dura</h2>
<p>A differenza del calore, l'anossia non è istantanea. Il tempo necessario per eliminare tutti gli insetti varia molto con la specie, la temperatura e l'umidità {f(3)}; per le specie più resistenti la letteratura riporta trattamenti fino a <b>sei settimane</b> {f(3)}. La mortalità aumenta abbassando l'umidità e alzando moderatamente la temperatura, perché gli insetti si disidratano più in fretta {f(3)}.</p>
<h2>Che effetto ha sul legno</h2>
<p>Un gruppo del Politecnico di Milano ha messo alla prova il trattamento anossico in azoto su diverse specie usate per mobili e tavole dipinte, tra cui abete e pioppo, nude e con finiture tradizionali: preparazione a gesso e colla, tempera all'uovo, tempera a olio, doratura a missione. Il trattamento è durato sei settimane, nelle condizioni più stressanti. Conclusione: l'anossia si è dimostrata <b>non dannosa</b> per le superfici trattate dal punto di vista estetico, chimico e microstrutturale {f(3)}. Le piccole variazioni di umidità del legno sono risultate reversibili {f(3)}.</p>
<div class="callout"><b>Quando la consigliamo.</b> Opere d'arte e arredi sacri dipinti o dorati, carta, libri, documenti, tessuti, pelle e cuoio, strumenti musicali e tutti gli oggetti in cui materiali diversi convivono e il calore sarebbe un rischio.</div>
"""

BODY["confronto-metodi"] = f"""
<p class="dropcap">Non esiste un trattamento migliore in assoluto. Esiste il trattamento giusto per quel legno, in quel posto, con quel valore. Ecco come si confrontano i metodi più usati.</p>
<div class="table-wrap"><table class="compare">
<thead><tr><th>Metodo</th><th>Come agisce</th><th>Dove arriva</th><th>Residui</th><th>Limiti</th></tr></thead>
<tbody>
<tr><td data-l="Metodo"><b>Insetticidi</b> (pennello, iniezione)</td><td data-l="Come agisce">veleno a contatto</td><td data-l="Dove arriva">soprattutto in superficie</td><td data-l="Residui">sì, odori e sostanze nel legno</td><td data-l="Limiti">difficile raggiungere le larve profonde nelle travi grandi</td></tr>
<tr><td data-l="Metodo"><b>Congelamento</b></td><td data-l="Come agisce">freddo: −18 °C per una settimana {f(1)}</td><td data-l="Dove arriva">tutto l'oggetto, se piccolo</td><td data-l="Residui">no</td><td data-l="Limiti">solo piccoli oggetti; rischio per faccette e incollaggi {f(1)}</td></tr>
<tr><td data-l="Metodo"><b>Forno o sauna</b></td><td data-l="Come agisce">calore: 60 °C per 12 ore {f(1)}</td><td data-l="Dove arriva">tutto l'oggetto, se piccolo</td><td data-l="Residui">no</td><td data-l="Limiti">calore lungo e poco controllato: rischio per colle e impiallacciature {f(1)}</td></tr>
<tr><td data-l="Metodo"><b>Microonde</b></td><td data-l="Come agisce">calore generato dentro il legno e nelle larve {f(2)}</td><td data-l="Dove arriva">in profondità</td><td data-l="Residui">no</td><td data-l="Limiti">attenzione a metalli e dorature; serve l'oggetto in camera</td></tr>
<tr><td data-l="Metodo"><b>Aria calda</b></td><td data-l="Come agisce">calore portato sul posto</td><td data-l="Dove arriva">fino al cuore della trave, se ben condotto</td><td data-l="Residui">no</td><td data-l="Limiti">tempi legati alla sezione del legno; nessuna protezione futura</td></tr>
<tr><td data-l="Metodo"><b>Anossia</b></td><td data-l="Come agisce">assenza di ossigeno {f(3)}</td><td data-l="Dove arriva">tutto l'oggetto</td><td data-l="Residui">no</td><td data-l="Limiti">tempi lunghi, fino a settimane {f(3)}</td></tr>
<tr><td data-l="Metodo"><b>Impregnazione</b></td><td data-l="Come agisce">protezione preventiva</td><td data-l="Dove arriva">dipende dal metodo (superficiale o forzata)</td><td data-l="Residui">sì, è il suo scopo</td><td data-l="Limiti">previene, non sostituisce la disinfestazione</td></tr>
</tbody></table></div>
<h2>Come scegliamo</h2>
<ul>
<li><b>Mobile o oggetto in legno</b> che si può spostare: microonde, poi se serve restauro.</li>
<li><b>Trave, solaio, tetto, pavimento</b>: aria calda sul posto, poi impregnazione preventiva.</li>
<li><b>Opera d'arte, carta, tessuto, oggetto con materiali misti</b>: anossia.</li>
<li><b>Legno di recupero</b> destinato a rivestimenti e arredi: microonde prima di lavorarlo, per non portare insetti in casa.</li>
</ul>
"""

BODY["prevenzione"] = f"""
<p class="dropcap">Il modo migliore di combattere i tarli è non dar loro le condizioni per vivere. Non servono prodotti miracolosi: servono un ambiente giusto e un po' di attenzione.</p>
<h2>1. Tenere il legno asciutto</h2>
<p>È il fattore decisivo {f(1)}. Il tarlo comune ha bisogno di un legno con umidità intorno al 16% o più; in una casa riscaldata il legno scende all'8–10% {f(1)}. Cantine, taverne, soffitte e stavoli non riscaldati sono i luoghi a rischio: se un mobile di valore deve stare lì, conviene controllarlo spesso.</p>
<h2>2. Controllare prima di portare in casa</h2>
<p>Un mobile comprato al mercatino o recuperato da una soffitta può portare con sé un'infestazione. L'UFAM raccomanda di controllare il legno prima dell'acquisto cercando fori di uscita {f(1)}. Nel dubbio, un trattamento a microonde prima di metterlo accanto agli altri mobili è la scelta più prudente.</p>
<h2>3. Il trucco della cera</h2>
<p>Per capire se un attacco è ancora attivo, chiudi i fori esistenti con un po' di cera d'api o carta e controlla dopo qualche mese: se compaiono fori nuovi, l'infestazione è in corso {f(1)}.</p>
<h2>4. Curare le superfici</h2>
<p>Le uova vengono deposte nelle fessure e sul legno grezzo. Una finitura sana, a cera, olio o gommalacca, chiude i pori e rende la deposizione più difficile. Le parti nascoste (retro, fondi dei cassetti, piedi) sono quelle da guardare una volta l'anno, in primavera.</p>
<h2>5. Proteggere le strutture</h2>
<p>Per travi e tetti, dopo una disinfestazione, l'<a href="/antitarlo/impregnazione/">impregnazione</a> applica un prodotto che rende il legno inappetibile e lo difende da nuovi attacchi. È una manutenzione, come quella del tetto o della caldaia.</p>
<div class="callout"><b>Un controllo costa meno di un restauro.</b> Se hai un dubbio, mandaci una foto dei fori e della polvere: spesso basta per capire se c'è da preoccuparsi.</div>
"""
