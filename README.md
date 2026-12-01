# Nuovo sito Fratelli Rossitti (statico)

Un solo sito su **www.fratellirossitti.com** che sostituisce i due Drupal 7 (senza aggiornamenti di sicurezza dal 2025) e la landing.

## Struttura
- `src/build.py`: modelli di pagina, menu e contatti.
- `src/content.py`: portfolio (22 lavori), storia, specie legnose, attestati, notizie e guide, pagine di zona. Per aggiungere una notizia basta aggiungere un blocco a `NOTIZIE`.
- `src/style.css`: grafica.
- `src/invia.php`: invio del modulo contatti via email, con foto allegate.
- `src/.htaccess`: redirect 301 dalle vecchie pagine Drupal, HTTPS, cache.
- `redirect-altri-domini/`: `.htaccess` da mettere su restaurotecnologico.it e landing.restaurotecnologico.it.
- `dist/`: il sito generato, da caricare sull'hosting.

## Generare il sito
```
cd src
python build.py                # genera anche immagini.json
python scarica_immagini.py     # una volta sola, prima di spegnere il vecchio sito
python build.py                # versione definitiva in dist/
python build.py --preview      # anteprima con immagini caricate dal vecchio sito
python build.py --pages        # anteprima per GitHub Pages nella root del repo
```

## Messa online
1. Backup completo dei due Drupal (file + database).
2. `python scarica_immagini.py`, poi `python build.py`.
3. Carica il contenuto di `dist/` nella root di fratellirossitti.com.
4. Su restaurotecnologico.it e sul sottodominio landing lascia **solo** il rispettivo `.htaccess`.
5. Prova il modulo contatti: deve arrivare una mail a info@ (serve che l'hosting abbia mail() attivo e che `sito@fratellirossitti.com` sia un mittente valido).
6. Inserisci lo snippet cookie di iubenda in `head()` di build.py e l'informativa in /privacy/.
7. Search Console: aggiungi la proprietà fratellirossitti.com, invia `sitemap.xml`, e su restaurotecnologico.it usa "Cambio di indirizzo".
8. Google Business Profile: link al nuovo sito, foto, categoria "Falegnameria" + servizi antitarlo.

## Da completare
- Foto vere per **aerotermico** (impianto sulle travi) e **anossia** (oggi foto di legname e di un violino).
- Le 4 guide sui tarli e le 3 pagine di zona sono testi nuovi: da far rileggere ai Rossitti.
- Alcune foto restano piccole (famiglia 450 px, macchinari a striscia): se ci sono originali migliori, sostituiscili in `src/img/` con lo stesso nome.
- Il testo "tradizionale vs forzata" in `/antitarlo/impregnazione/` va confermato dai Rossitti.
- Versioni inglese e tedesca: per ora reindirizzate alla home.
- Il tag Google Ads della landing non è stato ripreso (campagna non attiva).
