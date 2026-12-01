# Nuovo sito Fratelli Rossitti (statico)

Un solo sito su **www.fratellirossitti.com** che sostituisce i due Drupal 7 (senza aggiornamenti di sicurezza dal 2025) e la landing.

## Struttura
- `src/build.py`: tutte le pagine, i testi, il menu e i contatti. Si modifica qui.
- `src/style.css`: grafica.
- `src/invia.php`: invio del modulo contatti via email, con foto allegate.
- `src/.htaccess`: redirect 301 dalle vecchie pagine Drupal, HTTPS, cache.
- `redirect-altri-domini/`: `.htaccess` da mettere su restaurotecnologico.it e landing.restaurotecnologico.it.
- `dist/`: il sito generato, da caricare sull'hosting.

## Generare il sito
```
cd src
python scarica_immagini.py     # una volta sola, prima di spegnere il vecchio sito
python build.py                # versione definitiva in dist/
python build.py --preview      # anteprima con immagini caricate dal vecchio sito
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
- Foto vere per **aerotermico** (impianto sulle travi) e **anossia** (le pagine oggi usano foto generiche del laboratorio).
- Foto ad alta risoluzione: quelle del vecchio sito sono piccole (portfolio 272 px).
- Le immagini del vecchio sito non hanno testi verificati per la cronologia (1956, 1962, 1978...): da completare in `/chi-siamo/` con la famiglia.
- Il testo "tradizionale vs forzata" in `/antitarlo/impregnazione/` va confermato dai Rossitti.
- Versioni inglese e tedesca: per ora reindirizzate alla home.
- Il tag Google Ads della landing non è stato ripreso (campagna non attiva).
