# Appunti

<p align="center">
  <a href="https://darkwizarddev.github.io/appunti/"><img alt="Leggi gli appunti online" src="https://img.shields.io/badge/Leggi_gli_appunti_online-%E2%86%92-F6C15C?style=for-the-badge&labelColor=111111"></a>
</p>

<p align="center"><strong>👉 <a href="https://darkwizarddev.github.io/appunti/">darkwizarddev.github.io/appunti</a></strong></p>

Appunti universitari del primo anno di Ingegneria, riscritti per argomento e liberi per tutti gli studenti. Ogni capitolo spiega un argomento dalle definizioni ai calcoli, con esempi svolti ed esercizi risolti.

Il modo più comodo per leggerli è il **sito**: formule ben impaginate, ricerca, tema chiaro e scuro, soluzioni degli esercizi nascoste finché non le apri. Non serve installare niente e non ci sono cookie né tracciamenti.

## Materie

| Materia | Contenuto | Sul sito | Sorgente |
| --- | --- | --- | --- |
| Chimica | 31 capitoli, dalla nomenclatura alla chimica organica | [Leggi →](https://darkwizarddev.github.io/appunti/chimica/) | [Markdown](docs/chimica/) |
| Analisi | 23 capitoli, dalla logica alle equazioni differenziali | [Leggi →](https://darkwizarddev.github.io/appunti/analisi/) | [Markdown](docs/analisi/) |
| Informatica | 29 capitoli, dal codice binario ai dizionari in Python | [Leggi →](https://darkwizarddev.github.io/appunti/informatica/) | [Markdown](docs/informatica/) |

### Come navigare il sito

- Dalla home scegli la materia; nella barra laterale trovi i capitoli in ordine, da leggere in sequenza.
- La ricerca (in alto, o tasto <kbd>/</kbd>) trova un termine in tutte le materie.
- Negli esercizi la soluzione è chiusa: provaci, poi aprila con un clic.

## Sorgenti e sito in locale

Il sito si aggiorna da solo a ogni modifica di questa repository. I file sorgente sono in Markdown, nella cartella [`docs/`](docs/), e si leggono anche direttamente su GitHub (alcune formule e riquadri lì si vedono peggio). Per avere il sito in locale:

```bash
python -m venv .venv
source .venv/bin/activate        # su Windows: .venv\Scripts\activate
pip install -r requirements.txt
mkdocs serve
```

Poi apri <http://127.0.0.1:8000> nel browser.

## Correzioni, aggiunte e pareri

Ogni contributo è benvenuto. Il modo più semplice è aprire una issue con uno dei moduli già pronti:

- [Segnala un errore](https://github.com/DarkWizardDev/appunti/issues/new?template=correzione.yml): calcoli, formule, refusi, passaggi poco chiari;
- [Proponi un'aggiunta](https://github.com/DarkWizardDev/appunti/issues/new?template=aggiunta.yml): un argomento che manca, un esempio, un esercizio;
- [Lascia un parere](https://github.com/DarkWizardDev/appunti/issues/new?template=parere.yml): cosa ti è stato utile e cosa cambieresti.

Sul sito gli stessi pulsanti sono in fondo a ogni pagina, con la pagina già indicata. Chi conosce Git può anche proporre la modifica direttamente con una pull request: vedi [CONTRIBUTING.md](CONTRIBUTING.md).

## Autore e licenza

Appunti di **DarkWizardDev**, distribuiti con licenza [Creative Commons Attribuzione - Non commerciale - Condividi allo stesso modo 4.0 Internazionale (CC BY-NC-SA 4.0)](LICENSE).

Puoi copiarli, condividerli e modificarli, a tre condizioni:
- citi l'autore e il link a questa repository;
- non li usi a scopo commerciale;
- se li modifichi, distribuisci il risultato con la stessa licenza.
