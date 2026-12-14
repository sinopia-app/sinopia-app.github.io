# Sito di Sinopia

Pubblicato con GitHub Pages su https://sinopia-app.github.io/ dal ramo `main`.

| Percorso | Cosa |
| --- | --- |
| `index.html` | Landing (incompleta: l'indirizzo della demo è ancora `demo@ESEMPIO.it`) |
| `presentazione/index.html` | Presentazione, **generata**: non si modifica a mano |
| `sorgenti/presentazione/` | Sorgenti della presentazione: `shell.html` (stile e comandi), `slides.html` (contenuto), `build.py` |
| `bozze/` | Bozze e proposte di partenza della landing, non collegate dalle pagine |
| `fonts/`, `OFL.txt` | Font della landing e licenza |

Per aggiornare la presentazione: modifica i sorgenti, lancia `python3 sorgenti/presentazione/build.py`, fai commit e push.
Il logo e le illustrazioni si leggono da `../sinopia/docs/brand`: il repo del prodotto deve stare accanto a questo.

Tutto il contenuto del repo è pubblico.
