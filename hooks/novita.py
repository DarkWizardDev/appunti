"""Novità del sito: al massimo cinque, le più vecchie spariscono da sole.

Le novità stanno in docs/novita.md, una per titolo «## data · titolo», dalla più
recente. Questo hook di MkDocs:
- nella pagina Novità tiene solo le prime MASSIMO;
- in home sostituisce il segnaposto <!-- novita --> con l'elenco delle stesse.
"""

import re

MASSIMO = 5
SEGNAPOSTO = "<!-- novita -->"
_TITOLO = re.compile(r"(?m)^(?=## )")


def _dividi(testo):
    parti = _TITOLO.split(testo)
    return parti[0], parti[1:MASSIMO + 1]


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "novita.md":
        testa, voci = _dividi(markdown)
        return testa + "".join(voci)

    if page.file.src_uri == "index.md" and SEGNAPOSTO in markdown:
        novita = files.get_file_from_path("novita.md")
        with open(novita.abs_src_path, encoding="utf-8") as f:
            _, voci = _dividi(f.read())
        righe = []
        for voce in voci:
            titolo = voce.splitlines()[0][3:].strip()
            data, _, nome = titolo.partition(" · ")
            righe.append(f"- **{data}** · [{nome or data}](novita.md)")
        return markdown.replace(SEGNAPOSTO, "\n".join(righe))

    return markdown
