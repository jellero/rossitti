"""Contenuti recuperati dai vecchi siti (fratellirossitti.com, restaurotecnologico.it e il curriculum di
Giuseppe Rossitti) che mancavano nel sito nuovo. Immagini: "rt:..." = restaurotecnologico.it,
percorso normale = fratellirossitti.com."""

# ------------------------------------------------------------------ CASI ANTITARLO
CASI = [
    dict(slug="casa-bruseschi-pesariis", old="casa-bruseschi-pesariis", tech="Anossia e microonde", techs=["anossia", "microonde"],
         titolo="Casa Bruseschi, Pesariis", sotto="Un archivio di memorie", luogo="Pesariis (Prato Carnico, UD)", cliente="Beni collettivi di Pesariis",
         imgs=["rt:Casa-Bruseschi-(2)_0.jpg", "rt:Casa-Bruseschi-(anossia).jpg", "rt:Casa-Bruseschi-carta.jpg", "rt:Casa-Bruseschi-(3).jpg", "rt:Casa-Bruseschi-(7).jpg", "rt:Casa-Bruseschi-3.jpg"],
         intro="La casa Bruseschi, oggi piccolo museo, è un esempio pregevole di casa carnica borghese del Sei-Settecento. Serviva un lavoro completo di disinfestazione e restauro.",
         fasi=[("Censimento", "Con la Soprintendenza abbiamo censito i mobili e analizzato lo stato di fatto."),
               ("Disinfestazione", "Mobili, opere d'arte, tessuti e libri sono stati trattati con l'anossia in atmosfera controllata e con le microonde, in base ai materiali."),
               ("Restauro", "Dopo la disinfestazione, il restauro degli arredi."),
               ("Monitoraggio", "La casa è stata dotata di un sistema di monitoraggio delle infestazioni con lampade UV e trappole alimentari.")]),
    dict(slug="tetto-e-travature", old="tetto-e-travature", tech="Aria calda", techs=["aerotermico"],
         titolo="Tetto e travature", sotto="Un intervento urgente, misurato ora per ora", luogo="Friuli", cliente="Privato",
         imgs=["rt:tetto-e-travature-1_0.jpg", "rt:tetto-e-travature-2.jpg", "rt:tetto-e-travature-3.jpg", "rt:tetto-e-travature-4.jpg", "rt:tetto-e-travature-5.jpg"],
         intro="Un attacco di anobidi aveva compromesso le travature del tetto e stava passando al tavolato di copertura. Dopo il sopralluogo abbiamo deciso di intervenire con urgenza.",
         fasi=[("Allestimento", "Preparazione della struttura e posizionamento delle macchine, completati entro le 15."),
               ("Avvio", "Accensione degli impianti alle 15, con il termoregolatore impostato a 80–85 °C."),
               ("Prima misura", "Alle 22 dello stesso giorno, temperatura interna di 49 °C."),
               ("Dopo 16 ore", "Temperatura interna di 58 °C; termoregolatore alzato a 90–95 °C."),
               ("Dopo 24 ore", "Nella trave più dura, di castagno, forata in diagonale verso l'esterno per la sonda: 64 °C. La temperatura letale per l'anobide è di 55 °C.")],
         dato="64 °C al cuore della trave di castagno dopo 24 ore, contro i 55 °C letali per l'anobide."),
    dict(slug="pavimento-primo-piano", old="pavimento-primo-piano", tech="Aria calda", techs=["aerotermico"],
         titolo="Solaio e parquet del primo piano", sotto="Due giorni, senza spostare gli arredi", luogo="Friuli", cliente="Privato",
         imgs=["rt:Pavimento-(1)_0.jpg", "rt:Pavimento-(2).jpg", "rt:Pavimento-(3).jpg", "rt:Pavimento-(4).jpg", "rt:Pavimento-(5).jpg"],
         intro="L'infestazione aveva colpito le travi del primo piano e il parquet sovrapposto. L'intervento ad aria calda ha preservato la solidità della struttura.",
         fasi=[("Camera superiore", "Al piano di sopra abbiamo creato una camera con doppia copertura per trattenere il calore."),
               ("Copertura dal basso", "Dal piano terra abbiamo coperto il soffitto e posizionato i controlli sulle travi."),
               ("Trattamento", "Circa due giorni di lavoro, senza dover spostare gli arredi del piano inferiore.")],
         dato="Circa due giorni, con gli arredi del piano terra rimasti al loro posto."),
    dict(slug="travi-recupero-udine", old="trattamenti-antitarlo-udine-travature-tetto", tech="Aria calda", techs=["aerotermico"],
         titolo="Travi di recupero da un tetto di Udine", sotto="Il recupero dei materiali edili", luogo="Udine", cliente="Privato",
         imgs=["rt:Disinfestazione-Travi-1-copia_0.jpg", "rt:Disinfestazione-travi-b.jpg", "rt:Disinfestazione-travi-c.jpg"],
         intro="Alcune travi antiche e altro materiale recuperato dal tetto di una casa di Udine potevano tornare a vivere negli interni di un'altra abitazione.",
         fasi=[("Box chiuso", "Abbiamo costruito un box chiuso in cui trattare il materiale con l'aria calda."),
               ("Risanamento", "Il trattamento ha risanato le travi e il materiale edile."),
               ("Seconda vita", "Il legno è poi passato alla nuova sagomatura e alla seconda lavorazione.")]),
    dict(slug="arredi-e-tavole-microonde", old="disinfestazione-dai-tarli-microonde", tech="Microonde", techs=["microonde"],
         titolo="Arredi e tavole di una casa privata", sotto="Le microonde all'opera", luogo="Friuli", cliente="Privato",
         imgs=["rt:microondeportfolio-(9)_0_3.jpg", "rt:microondeportfolio-(8)_0_0.jpg", "rt:microondeportfolio-(16)_0_0.jpg", "rt:microondeportfolio-(21)_0.jpg", "rt:microondeportfolio-(23)_0.jpg"],
         intro="L'intero arredo di una residenza privata è stato disinfestato e restaurato, insieme a un lotto di tavole poi usate per realizzare una parete attrezzata.",
         fasi=[("Microonde", "Mobili e tavole sono passati nella camera a microonde."),
               ("Restauro", "Gli arredi sono stati restaurati nella nostra bottega."),
               ("Nuovo uso", "Le tavole bonificate sono diventate una parete attrezzata.")]),
    dict(slug="travi-sottotetto-impregnazione", old="travi-e-tavolato-sottotetto", tech="Impregnazione", techs=["impregnazione", "aerotermico"],
         titolo="Travi e tavolato del sottotetto", sotto="Nel cuore del legno", luogo="Friuli", cliente="Privato",
         imgs=["rt:20160622_103320_0_0.jpg", "rt:20160621_092744_0_0.jpg", "rt:20160622_103258_0.jpg", "rt:20160622_103451_0.jpg"],
         intro="Dopo il trattamento ad aria calda, le travi e il tavolato del sottotetto sono stati protetti con un'impregnazione forzata.",
         fasi=[("Ugelli", "Posizionamento di ugelli con valvola di non ritorno nelle travi."),
               ("Iniezione", "Iniezione ad alta pressione di un prodotto antitarlo e fungicida, fino al cuore del legno."),
               ("Manutenzione", "Un intervento di manutenzione ordinaria preventiva che prolunga l'efficacia del trattamento ad aria calda.")]),
]

# ------------------------------------------------------------------ DATI TECNICI DEI TRATTAMENTI (dal vecchio restaurotecnologico.it)
TECH_DATA = {
    "/antitarlo/microonde/": dict(
        titolo="I numeri del trattamento",
        punti=[("oltre 55 °C", "la temperatura che raggiungiamo nei parassiti: a questo livello muoiono in pochi minuti"),
               ("30 min – qualche ora", "la durata tipica, in base al volume e all'infestazione"),
               ("Termocamera e sensori", "monitoraggio costante della temperatura durante tutto il trattamento"),
               ("Camera anche mobile", "per i manufatti che non si possono spostare usiamo la sezione mobile della camera")],
        fasi=[("Preparazione", "applichiamo sensori e schermature, misuriamo l'umidità del legno e definiamo il protocollo termico"),
              ("Riscaldamento controllato", "emissione calibrata delle microonde fino alla temperatura letale nei parassiti"),
              ("Verifica finale", "controllo termografico e, se richiesto, analisi al microscopio per confermare l'eliminazione degli infestanti")],
        ambiti="Mobili moderni e d'antiquariato, cornici e sculture, tappeti, arazzi e tessuti, archivi cartacei, tavole di recupero."),
    "/antitarlo/aerotermico-travi/": dict(
        titolo="I numeri del trattamento",
        punti=[("57–62 °C", "la temperatura a cui portiamo gradualmente la struttura, avvolta in teli isolanti"),
               ("sotto i 63 °C", "la superficie del legno, mentre il calore si accumula all'interno: niente deformazioni"),
               ("Sonde e sensori", "temperatura del materiale e umidità relativa controllate in tempo reale"),
               ("Grandi volumi", "sottotetti, solai e pavimenti trattati insieme, con temperatura omogenea")],
        fasi=[("Copertura", "la struttura viene avvolta con teli e coperte termiche che trattengono il calore"),
              ("Riscaldamento graduale", "fino alla temperatura letale, compensando l'umidità per non stressare il legno"),
              ("Controllo continuo", "sonde nelle travi e termocamera; il trattamento finisce quando il cuore del legno ha raggiunto la temperatura giusta")],
        ambiti="Tetti, capriate e sottotetti di case e capannoni, solai e parquet, strutture storiche di chiese e palazzi, altari, cori e pulpiti."),
    "/antitarlo/impregnazione/": dict(
        titolo="Come la facciamo",
        punti=[("Fino a 2 anni", "la durata dell'efficacia massima: consigliamo una riapplicazione periodica"),
               ("Fino al cuore della trave", "con l'impregnazione forzata, attraverso ugelli dedicati"),
               ("Barriera anti-ritorno", "una corretta distribuzione dei fori impedisce alle larve di reinsediarsi"),
               ("Intervento mirato", "solo sulle parti più esposte al rischio")],
        fasi=[("Analisi preliminare", "individuiamo le zone critiche e definiamo il piano delle forature"),
              ("Applicazione", "per nebulizzazione, a pennello oppure, per l'impregnazione forzata, con ugelli a valvola di non ritorno che spingono il prodotto in profondità"),
              ("Controllo programmato", "un monitoraggio periodico mantiene l'efficacia nel tempo")],
        ambiti="Travi interne, anche incassate in murature o cemento; pavimenti e tavolati; grandi librerie, boiserie, arredi fissi; altari, cori e pulpiti."),
    "/antitarlo/anossia-veloxy/": dict(
        titolo="Come la facciamo",
        punti=[("0,1–0,2%", "l'ossigeno residuo nell'involucro: un livello letale per larve e insetti"),
               ("Settimane, non ore", "la durata dipende dalla massa dell'oggetto e dalla temperatura"),
               ("Datalogger", "ossigeno, temperatura e umidità registrati per tutto il trattamento"),
               ("Anche sul posto", "possibile in loco e perfino in situazioni espositive, senza togliere l'opera alla vista")],
        fasi=[("Sigillatura", "l'oggetto viene chiuso in una bolla di film multistrato a barriera d'ossigeno"),
              ("Eliminazione dell'ossigeno", "con assorbitori o gas inerti, fino ai livelli letali"),
              ("Monitoraggio", "controllo elettronico costante del microclima, che salvaguarda i materiali più delicati")],
        ambiti="Libri antichi, mappe e archivi; dipinti, sculture e collezioni; tappeti, arazzi e tessuti; strumenti musicali; pelle e cuoio."),
}

# ------------------------------------------------------------------ MONITORAGGIO
MONITORAGGIO = [
    ("Trappole a feromoni", "Le trappole sessuali sono un sistema affidabile per seguire la presenza degli insetti, l'andamento delle popolazioni e i periodi di massimo sfarfallamento. Catturando i maschi riducono anche le possibilità di accoppiamento."),
    ("Trappole alimentari", "Innescate con attrattivi alimentari, sono meno selettive di quelle a feromoni e permettono di monitorare gli insetti striscianti tipici di archivi e biblioteche."),
    ("Lampade UV", "Le trappole luminose UV attirano gli insetti senza distinguere i sessi e svolgono un'azione di disinfestazione permanente, riducendo il rischio di nuove infestazioni dall'esterno."),
]

# ------------------------------------------------------------------ GIUSEPPE ROSSITTI, LIUTAIO (dal suo curriculum)
GIUSEPPE = [
    ("1936", "Nasce a Trava di Lauco il 23 settembre. Lavora con i fratelli nella ditta di famiglia, tra restauro e mobili in legno massiccio su misura."),
    ("1953", "Frequenta la Scuola professionale di Villa Santina, poi un corso di intaglio ad Ampezzo promosso da Angelo Unfer. Intaglia cassapanche, crocifissi, specchiere ispirate al violino, sculture ricavate da radici trovate sui greti dei fiumi."),
    ("1976", "Dopo il terremoto che colpisce il Friuli, nel clima della ricostruzione, nasce l'idea di «far cantare di allegria e speranza anche il legno». Costruisce il suo primo violino, da autodidatta, andando a «rubare il mestiere» alle finestre dei pochi liutai della regione."),
    ("1980", "Si iscrive all'A.L.I., Associazione Liutaria Italiana."),
    ("1984", "Partecipa alla 1ª Mostra di strumenti ad arco di Gorizia, in concomitanza con il 3° Concorso internazionale di violino «Rodolfo Lipizer»."),
    ("1986", "Il Rotary Club di Tolmezzo gli assegna la medaglia d'argento «per aver saputo porre le basi per una nuova espressione di artigianato artistico in Carnia»."),
    ("1987", "Con l'Ente sviluppo artigianato del Friuli Venezia Giulia allestisce una mostra-studio sugli strumenti ad arco della Val Resia, la zìttera e la bùnkola. A settembre è alla 2ª Triennale internazionale di Gorizia."),
    ("1994", "Supera la selezione della 7ª Triennale internazionale degli strumenti ad arco di Cremona."),
    ("1997", "8ª Triennale di Cremona e Concorso nazionale di liuteria di Baveno. È protagonista del documentario «Il Liutar» di Marco Rossitti, selezionato al Filmfestival internazionale di Trento del 1998."),
    ("2000", "Supera le severissime selezioni della 9ª Triennale di Cremona: la consacrazione come liutaio riconosciuto."),
]

LIUTERIA_SERVIZI = ["Costruzione di violini, viole e violoncelli", "Restauro di strumenti ad arco", "Messa a punto acustica",
                    "Personalizzazioni e assistenza", "Riparazione di archetti", "Semilavorati in abete di risonanza per liutai"]

# ------------------------------------------------------------------ OROLOGI E INTARSI
OROLOGI_IMGS = [("img-ebanisteria/img-ebanisteria3.jpg", "Orologio a parete con scappamento di Leonardo da Vinci"),
                ("img-ebanisteria/img-ebanisteria2.jpg", "Legno e acciaio nell'orologio"),
                ("orologiolavoro3ridotta.jpg", "Le meccaniche più piccole"),
                ("orologiolavoro2.jpg", "L'assemblaggio finale"),
                ("img-ebanisteria/img-ebanisteria1.jpg", "La precisione del legno")]
INTARSI_IMGS = [("img-ebanisteria/intarsio-1.jpg", "Sedia intarsiata per il Giubileo del 2000"),
                ("img-ebanisteria/intarsio-2.jpg", "Particolare di cassetto con intarsio"),
                ("img-ebanisteria/intarsio-3.jpg", "Scacchiera intarsiata"),
                ("intaglionew1.jpg", "Intaglio sul fronte di una cassapanca in noce"),
                ("intaglionew2.jpg", "Intaglio tradizionale a rosone"),
                ("Ebanisteriamod3.jpg", "Piallaccio curvato e fronte rifinito in foglia d'oro")]

# ------------------------------------------------------------------ COLLABORAZIONI
PARTNER = [
    ("Asquadra", "https://fratellirossitti.com/Asquadra_logo_400x300px.png", None, "Rete di imprese artigiane per l'arredo"),
    ("Full Metal", "fullmetal.png", "http://www.full-metal.it/", "Tavoli in legno e acciaio Cjarisâr e Noiâr, Violet"),
    ("Casanova e Delfabbro", "casanova logo_0.png", "https://www.casanovaedelfabbro.it/", None),
    ("Borchia Marmi", "Borchia logo_0.png", "https://www.borchiamarmi.com", None),
    ("De Stalis", "destalis.png", "http://www.destalisscale.com", None),
    ("Karniafire", "karniafire.png", "http://www.karniafire.it/", None),
    ("Maiero Ivano", "maiero.png", "http://www.maiero.eu/index.html", None),
    ("Noindu", "noindu_0.png", "http://www.maiero.eu/Collaborazioni/Noindu/index.html", None),
    ("Slow Wood", "slowwood.png", "http://www.slowwood.net/", "Network di artigiani per progetti in legno su misura"),
]

VETRINE = [
    ("Carnia rotte musicali", "PromoTurismoFVG: la liuteria è una tappa dell'itinerario musicale della Carnia", "https://www.turismofvg.it/it/carnia-rotte-musicali/fratelli-rossiti"),
    ("Ente Mostra Permanente della Carnia", "la vetrina dell'artigianato carnico a Tolmezzo", "http://www.artigianato-carnia.it/"),
    ("CercArti", "la vetrina online delle imprese friulane associate a Confartigianato Udine", None),
    ("Slow Wood", "il network che seleziona artigiani del legno per progetti esclusivi", "http://www.slowwood.net/"),
]

CONCERTO = [
    "Sabato 30 luglio, nella chiesa di Santa Giuliana a Fresis di Enemonzo, il Quartetto Viotti e poi il chitarrista Claudio Piastra hanno riscosso un grande successo: due bis e applausi che non finivano più.",
    "In programma il Quartetto concertante in si bemolle maggiore di Giovanni Battista Viotti e il meno consueto Quintetto op. 143 per chitarra e archi di Mario Castelnuovo-Tedesco.",
    "Nel pomeriggio il violista Luca Ranieri e la violoncellista del quartetto erano stati ospiti nella nostra bottega, poche ore prima del concerto: semplicità e garbo.",
]
