# Sito Angolana 1923 (GitHub Pages)

Online: https://angolana1923.github.io/

- Si modificano SOLO i sorgenti in `src/` (`src/club.html`, immagini e font in `src/a/`, referenziati come `{{nome.file}}`).
- Poi `python3 src/build.py` rigenera `index.html` (file unici con immagini incorporate).
- Commit e push su `main`: GitHub Pages pubblica in 1-2 minuti.
- Dati della stagione (calendario, risultati, classifica) sono negli array `C` e `T` dentro lo script di `src/club.html`.
- Regole: niente penalizzazione in classifica; niente #FallaTua / azionariato sul sito finché la società non lo decide (tolto il 02/12/2026); font Bison per i titoli; colori blu #022C83, oro #F6C70F, nero.
