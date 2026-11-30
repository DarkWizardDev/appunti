# Appunti

Appunti universitari del primo anno di Ingegneria, riscritti per argomento e liberi per tutti gli studenti. Ogni capitolo spiega un argomento dalle definizioni ai calcoli, con esempi svolti ed esercizi risolti.

## Materie

| Materia | Contenuto | Stato |
| --- | --- | --- |
| [Chimica](docs/chimica/index.md) | 30 capitoli, dalla nomenclatura all'elettrochimica | completa |
| [Analisi](docs/analisi/index.md) | 20 capitoli, dalla logica agli integrali impropri | completa |
| [Informatica](docs/informatica/index.md) | 29 capitoli, dal codice binario ai dizionari in Python | completa |

## Leggere gli appunti

I file sono in Markdown, nella cartella [`docs/`](docs/), e si leggono anche direttamente su GitHub. Per vederli come sito, con formule, riquadri e ricerca:

```bash
python -m venv .venv
source .venv/bin/activate        # su Windows: .venv\Scripts\activate
pip install -r requirements.txt
mkdocs serve
```

Poi apri <http://127.0.0.1:8000> nel browser.

## Segnalare un errore

Se trovi un errore o un passaggio poco chiaro, apri una issue indicando il file e la sezione. Le correzioni proposte con una pull request sono benvenute.

## Autore e licenza

Appunti di **DarkWizardDev**, distribuiti con licenza [Creative Commons Attribuzione - Non commerciale - Condividi allo stesso modo 4.0 Internazionale (CC BY-NC-SA 4.0)](LICENSE).

Puoi copiarli, condividerli e modificarli, a tre condizioni:
- citi l'autore e il link a questa repository;
- non li usi a scopo commerciale;
- se li modifichi, distribuisci il risultato con la stessa licenza.
