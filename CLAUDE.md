# Sito Angolana 1923 (GitHub Pages)

Online: https://angolana1923.github.io/ e https://angolana1923.github.io/fallatua/

- Si modificano SOLO i sorgenti in `src/` (`src/club.html`, `src/fallatua.html`, immagini e font in `src/a/`, referenziati come `{{nome.file}}`).
- Poi `python3 src/build.py` rigenera `index.html` e `fallatua/index.html` (file unici con immagini incorporate).
- Commit e push su `main`: GitHub Pages pubblica in 1-2 minuti.
- Dati della stagione (calendario, risultati, classifica) sono negli array `C` e `T` dentro lo script di `src/club.html`.
- Regole: niente penalizzazione in classifica; "una testa, un voto" su #FallaTua è una proposta, non un fatto; font Bison per i titoli; colori blu #022C83, oro #F6C70F, nero.
