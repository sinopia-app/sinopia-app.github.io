"""Genera presentazione/index.html da shell.html e slides.html.

Il marchio (logo, simbolo, illustrazioni) si legge dal kit del repo del prodotto,
che deve stare accanto a questo: ../sinopia/docs/brand rispetto a sinopia-sito.
Uso: python3 sorgenti/presentazione/build.py (da qualsiasi cartella).
"""
import pathlib
import urllib.parse

QUI = pathlib.Path(__file__).resolve().parent
SITO = QUI.parent.parent
BRAND = SITO.parent / 'sinopia' / 'docs' / 'brand'
USCITA = SITO / 'presentazione' / 'index.html'

if not BRAND.is_dir():
    raise SystemExit(f'Kit del marchio non trovato in {BRAND}: serve il repo sinopia accanto a sinopia-sito.')


def svg(nome: str) -> str:
    return (BRAND / nome).read_text().strip().replace('<svg ', '<svg aria-hidden="true" ', 1)


shell = (QUI / 'shell.html').read_text()
slides = (QUI / 'slides.html').read_text()

slides = (
    slides.replace('{{SIMBOLO}}', svg('sinopia-simbolo.svg'))
    .replace('{{LOGO_ANIMATO}}', svg('animato/sinopia-logo-animato.svg'))
    .replace('{{ILLU_FINITO}}', svg('illustrazioni/punti-aperti-chiusi.svg'))
    .replace('{{LOGO_NEGATIVO}}', svg('sinopia-logo-orizzontale-negativo.svg'))
)
uscita = (
    shell.replace('{{SLIDES}}', slides)
    .replace('{{LOGO_PICCOLO}}', svg('sinopia-logo-orizzontale.svg'))
    .replace('{{FAVICON}}', urllib.parse.quote((BRAND / 'sinopia-simbolo-piccolo.svg').read_text().strip()))
)

USCITA.write_text(uscita)
print(f'scritto {USCITA.relative_to(SITO)}')
