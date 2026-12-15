# Come contribuire

Grazie per voler migliorare gli appunti! Ci sono due strade.

## 1. Aprire una issue (la più semplice)

Scegli il modulo giusto e compilalo:

- [Segnala un errore](https://github.com/DarkWizardDev/appunti/issues/new?template=correzione.yml)
- [Proponi un'aggiunta](https://github.com/DarkWizardDev/appunti/issues/new?template=aggiunta.yml)
- [Lascia un parere](https://github.com/DarkWizardDev/appunti/issues/new?template=parere.yml)

Dal sito i pulsanti in fondo a ogni pagina aprono gli stessi moduli con la pagina già indicata.

## 2. Proporre la modifica con una pull request

Su ogni pagina del sito la matita in alto apre il file su GitHub: lo modifichi nel browser e GitHub crea da solo la copia e la pull request. In locale:

```bash
pip install -r requirements.txt
mkdocs serve
```

e il sito si vede su <http://127.0.0.1:8000> mentre scrivi.

### Regole per il testo

- **Un argomento per file**: i capitoli stanno in `docs/<materia>/`, numerati in ordine di lettura.
- **Scritto da te**: niente testo, esercizi o figure copiati da libri, slide o dispense. Un esercizio preso da una fonte va riformulato con dati nuovi.
- **Niente nomi**: né di docenti, né di corsi, atenei o anni accademici.
- **Formule** in LaTeX: `$...$` nel testo, `$$...$$` su una riga a sé, con una riga vuota prima e dopo.
- **Soluzioni** degli esercizi dentro un riquadro chiuso: `??? question "Soluzione"`.

Proponendo una modifica accetti che venga distribuita con la stessa licenza degli appunti, [CC BY-NC-SA 4.0](LICENSE).
