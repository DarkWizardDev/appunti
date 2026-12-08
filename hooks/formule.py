"""Controllo delle formule: nessuna deve finire nel sito come testo grezzo.

Una formula viene disegnata da MathJax solo se arithmatex l'ha riconosciuta e
racchiusa in un elemento con classe «arithmatex». Il caso tipico in cui non
succede è un blocco $$ ... $$ attaccato al testo che lo precede o lo segue
(manca la riga vuota), oppure rientrato male dentro un elenco o un riquadro.

Questo hook guarda l'HTML di ogni pagina, toglie formule riconosciute e codice,
e se nel testo restano $$, $...$ o comandi TeX segnala la pagina con un
avviso. In CI la build usa --strict, quindi l'avviso la fa fallire.
"""

import logging
import re
from html.parser import HTMLParser

log = logging.getLogger("mkdocs.hooks.formule")

# Elementi il cui contenuto non è testo da controllare.
_SALTA = {"script", "style", "code", "pre"}

# Resti tipici di una formula non riconosciuta.
_GREZZO = re.compile(
    r"\$\$"                      # delimitatore di blocco
    r"|\$[^\s$][^$\n]*\$"        # $...$ nel testo
    r"|\\[()\[\]]"               # \( \) \[ \]
    r"|\\[A-Za-z]{2,}"           # comandi TeX: \text, \frac, \leftarrow...
)

_VUOTI = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
          "meta", "source", "track", "wbr"}


class _Testo(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pila = []   # per ogni elemento aperto: True se va saltato
        self.pezzi = []

    def handle_starttag(self, tag, attrs):
        if tag in _VUOTI:
            return
        classi = (dict(attrs).get("class") or "").split()
        salta = tag in _SALTA or "arithmatex" in classi
        self.pila.append(salta or (self.pila[-1] if self.pila else False))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag not in _VUOTI and self.pila:
            self.pila.pop()

    def handle_data(self, data):
        if not (self.pila and self.pila[-1]):
            self.pezzi.append(data)


def on_page_content(html, page, config, files):
    p = _Testo()
    p.feed(html)
    testo = "".join(p.pezzi)
    trovati = list(_GREZZO.finditer(testo))
    if trovati:
        m = trovati[0]
        contesto = " ".join(testo[max(0, m.start() - 60):m.end() + 60].split())
        log.warning("Formule non disegnate in %s (%d resti di TeX), la prima: «%s»",
                    page.file.src_uri, len(trovati), contesto)
    return html
