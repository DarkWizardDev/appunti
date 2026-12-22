# Scegliere il contenitore

Liste, tuple, insiemi e dizionari si possono annidare: una lista di dizionari, un dizionario di liste, un dizionario di insiemi. Con queste combinazioni si rappresenta quasi qualunque insieme di dati, ma la stessa informazione si può organizzare in più modi, e una scelta sbagliata rende il programma lungo e lento. Questo capitolo mostra le combinazioni più utili, come ordinarle con l'argomento `key` e come scegliere la struttura partendo dalle operazioni che servono.

!!! note "Prerequisiti"
    [Tabelle](23-tabelle.md) · [Dizionari](27-dizionari.md)

---

## 1. Un dizionario come scheda

Finora un dizionario è servito a raccogliere molti dati **dello stesso tipo** (tutti i prezzi, tutti i conteggi). Può anche descrivere **un solo oggetto** con più caratteristiche, come una scheda compilata: le chiavi sono i nomi dei campi.

```python
rifugio = {"nome": "Rifugio Alpe", "quota": 2140, "valle": "Val Masino", "posti": 38}
print(rifugio["quota"])
```

Rispetto a una tupla `("Rifugio Alpe", 2140, "Val Masino", 38)` il codice si legge meglio (`rifugio["quota"]` invece di `rifugio[1]`) e non dipende dall'ordine dei campi.

---

## 2. Lista di dizionari

Molte schede dello stesso tipo formano una **lista di dizionari**: è la forma più vicina a una tabella con le intestazioni, ed è quella che produce `csv.DictReader` ([capitolo 24](24-file-di-testo-e-csv.md)).

```python
rifugi = [
    {"nome": "Rifugio Alpe",   "quota": 2140, "valle": "Val Masino",  "posti": 38},
    {"nome": "Capanna Nord",   "quota": 2730, "valle": "Valmalenco",  "posti": 24},
    {"nome": "Baita del Lago", "quota": 1850, "valle": "Val Masino",  "posti": 52},
    {"nome": "Rifugio Sasso",  "quota": 2410, "valle": "Valmalenco",  "posti": 30},
]

for r in rifugi:
    if r["quota"] > 2000:
        print(f"{r['nome']:<16}{r['quota']:>6} m")
```

Si scorre come una lista, si filtra con una condizione, si aggiunge con `append`. Cercare un rifugio **per nome**, però, richiede una ricerca lineare.

!!! warning "Attenzione"
    Dentro una f-string delimitata da doppi apici, le chiavi si scrivono con gli apici singoli: `f"{r['nome']}"`. Prima di Python 3.12 era obbligatorio; nelle versioni più recenti anche i doppi apici funzionano, ma così il codice resta più leggibile e gira ovunque.

---

## 3. Ordinare con `key`

`rifugi.sort()` dà `TypeError`: Python non sa confrontare due dizionari. Bisogna dirgli **su che cosa** confrontare, con l'argomento `key`: una funzione che, ricevuto un elemento, restituisce il valore in base a cui ordinarlo.

```python
def quota_di(r):
    return r["quota"]

rifugi.sort(key=quota_di)            # dal più basso al più alto
```

`sort` chiama `quota_di` su ogni elemento e ordina in base ai risultati. Si passa la funzione **senza parentesi**: non la chiamiamo noi, la chiamerà `sort`.

Lo stesso argomento `key` funziona con `sorted`, `max` e `min`:

```python
piu_alto = max(rifugi, key=quota_di)          # il dizionario intero, non solo la quota
print(piu_alto["nome"])                       # Capanna Nord
```

Che `max` restituisca l'elemento intero è proprio ciò che serve: con `max(r["quota"] for r in rifugi)` si saprebbe la quota massima, ma non di quale rifugio.

Funzioni già esistenti vanno bene come chiave: `sorted(parole, key=len)` ordina per lunghezza, `sorted(nomi, key=str.lower)` ignora le maiuscole, `sorted(tabella, key=sum)` ordina le righe in base alla loro somma.

### 3.1 `lambda`

Scrivere una funzione con nome solo per passarla a `sort` è scomodo. Una **lambda** è una funzione anonima di una sola espressione, scritta nel punto in cui serve:

```python
rifugi.sort(key=lambda r: r["posti"])
```

`lambda r: r["posti"]` equivale a una funzione con parametro `r` che restituisce `r["posti"]`; il `return` è sottinteso.

Il modulo `operator` offre `itemgetter`, che costruisce la stessa funzione: `itemgetter("posti")` estrae il campo `"posti"`, `itemgetter(2)` l'elemento di indice 2 di una lista o tupla.

```python
from operator import itemgetter
rifugi.sort(key=itemgetter("posti"))
```

### 3.2 Più criteri

Per ordinare per valle e, a parità di valle, per quota, la chiave restituisce una **tupla**: le tuple si confrontano elemento per elemento ([capitolo 22](22-tuple-e-comprehension.md)).

```python
rifugi.sort(key=lambda r: (r["valle"], r["quota"]))
```

Per un criterio decrescente su un numero basta cambiarne il segno: `key=lambda r: (r["valle"], -r["quota"])` ordina le valli alfabeticamente e, dentro ogni valle, dal rifugio più alto. Per l'intero ordinamento al contrario c'è `reverse=True`.

!!! info "Approfondimento"
    L'ordinamento di Python è **stabile**: elementi con la stessa chiave restano nell'ordine in cui erano. Si può quindi ordinare per più criteri anche con più `sort` successivi, partendo dal criterio **meno** importante: prima per quota, poi per valle.

---

## 4. Dizionario di dizionari

Se le schede si cercano spesso **per nome**, conviene un dizionario che ha per chiave il nome e per valore la scheda:

```python
per_nome = {r["nome"]: r for r in rifugi}

scheda = per_nome["Capanna Nord"]          # accesso immediato, nessuna ricerca
print(scheda["posti"])
```

La chiave deve essere **unica**: due rifugi con lo stesso nome si sovrascriverebbero. In quel caso si usa un identificativo diverso (un codice), o un dizionario di liste.

---

## 5. Dizionario di liste e di insiemi

Per **raggruppare** ([capitolo 27](27-dizionari.md)) i valori del dizionario sono contenitori. I rifugi divisi per valle:

```python
per_valle = {}
for r in rifugi:
    per_valle.setdefault(r["valle"], []).append(r["nome"])
# con i rifugi nell'ordine del §2:
# {'Val Masino': ['Rifugio Alpe', 'Baita del Lago'], 'Valmalenco': [...]}
```

`d.setdefault(k, vuoto)` restituisce `d[k]` se la chiave c'è; altrimenti prima assegna `d[k] = vuoto` e poi lo restituisce. È una scorciatoia per il «se manca, crea» del capitolo 27.

Se i valori di ogni gruppo non devono ripetersi, il contenitore interno è un insieme. Esempio: da un registro di prenotazioni `(rifugio, escursionista)`, chi ha soggiornato dove, contando una sola volta chi ci è stato più volte.

```python
prenotazioni = [("Capanna Nord", "Ugo"), ("Rifugio Alpe", "Lia"),
                ("Capanna Nord", "Lia"), ("Capanna Nord", "Ugo")]
ospiti = {}
for rifugio, persona in prenotazioni:
    ospiti.setdefault(rifugio, set()).add(persona)

for rifugio in sorted(ospiti):
    print(rifugio, sorted(ospiti[rifugio]))
```

```text
Capanna Nord ['Lia', 'Ugo']
Rifugio Alpe ['Lia']
```

Il livello di annidamento si legge dalle parentesi: `ospiti["Capanna Nord"]` è un insieme, `per_nome["Capanna Nord"]["quota"]` un numero.

---

## 6. Come scegliere

Il contenitore giusto dipende dalle **operazioni** che il programma deve fare sui dati, più che dai dati stessi. Alcune domande guidano la scelta.

**Conta l'ordine o la posizione?** Misure nel tempo, una classifica, le righe di un file nell'ordine originale: una **lista**. Se gli elementi sono pochi, di significato diverso e non devono cambiare (una coppia di coordinate, una data scomposta): una **tupla**.

**Interessa solo se un elemento c'è o no, senza ripetizioni?** Utenti già visti, parole di un vocabolario, lettere usate: un **insieme**.

**Ogni valore si ritrova da un nome?** Prezzo di un prodotto, scheda di una persona dato il codice, contatore di ogni parola: un **dizionario**, con quel nome come chiave.

**Ogni elemento ha più caratteristiche?** Una scheda: un dizionario con i nomi dei campi (o una tupla, se i campi sono pochi e fissi).

**Gli elementi vanno raggruppati?** Un dizionario che ha per chiave il criterio di raggruppamento e per valore una lista (se contano ordine e ripetizioni) o un insieme (se no).

| dati | operazioni principali | struttura |
| --- | --- | --- |
| temperature orarie | media, massimo, andamento | lista di numeri |
| catalogo di libri | filtrare, ordinare per campi diversi | lista di dizionari |
| catalogo di libri | trovare un libro dal codice | dizionario di dizionari |
| iscritti a più corsi | chi è in entrambi, chi in uno solo | un insieme per corso |
| parole di un testo | quante volte compare ciascuna | dizionario parola → intero |
| studenti per classe | elencare una classe | dizionario classe → lista |
| griglia di gioco piena | vicini di una cella | tabella (lista di liste) |
| griglia quasi vuota | che cosa c'è in una cella | dizionario (riga, colonna) → contenuto |

Nessuna scelta è definitiva: spesso si leggono i dati in una forma (una lista di dizionari, da un file) e si costruiscono **indici** aggiuntivi (un dizionario per nome, un raggruppamento per valle) a seconda delle domande da fare.

!!! tip "Da ricordare"
    Prima di scegliere la struttura, scrivere le domande che il programma dovrà fare ai dati. «Trovare per nome» chiede un dizionario; «ordinare e filtrare» una lista; «c'è o non c'è» un insieme; «raggruppare» un dizionario di contenitori.

---

## Esercizi

1. Data la lista `rifugi` della sezione 2, scrivere le istruzioni che: (a) stampano i nomi in ordine di posti decrescenti; (b) trovano il rifugio più basso della Valmalenco; (c) calcolano i posti totali di ogni valle in un dizionario.

    ??? question "Soluzione"
        ```python
        # (a)
        for r in sorted(rifugi, key=lambda r: r["posti"], reverse=True):
            print(r["nome"])

        # (b)
        valmalenco = [r for r in rifugi if r["valle"] == "Valmalenco"]
        print(min(valmalenco, key=lambda r: r["quota"])["nome"])     # Rifugio Sasso

        # (c)
        posti = {}
        for r in rifugi:
            posti[r["valle"]] = posti.get(r["valle"], 0) + r["posti"]
        print(posti)       # {'Val Masino': 90, 'Valmalenco': 54}
        ```

2. Ordinare la lista di parole `["tram", "bus", "treno", "auto", "metro"]` per lunghezza e, a parità di lunghezza, in ordine alfabetico.

    ??? question "Soluzione"
        `sorted(parole, key=lambda p: (len(p), p))` dà `['bus', 'auto', 'tram', 'metro', 'treno']`.

3. Una biblioteca registra i prestiti come tuple `(codice_libro, tessera, giorni)`. Quale struttura conviene costruire per rispondere velocemente a ciascuna domanda? (a) Quali libri ha preso la tessera 4417? (b) Quante persone diverse hanno preso il libro B-120? (c) Quali sono i dieci prestiti più lunghi?

    ??? question "Soluzione"
        (a) Un dizionario tessera → lista dei codici (lista se interessa anche quante volte, insieme se no). (b) Un dizionario codice → insieme delle tessere: la risposta è la lunghezza dell'insieme. (c) Basta la lista dei prestiti ordinata con `key=lambda p: p[2]` e `reverse=True`, e i primi dieci elementi.

4. Scrivere una funzione che, data una lista di dizionari con i campi `"nome"` e `"squadra"`, restituisce un dizionario squadra → lista dei nomi in ordine alfabetico.

    ??? question "Soluzione"
        ```python
        def per_squadra(giocatori):
            squadre = {}
            for g in giocatori:
                squadre.setdefault(g["squadra"], []).append(g["nome"])
            for nomi in squadre.values():
                nomi.sort()
            return squadre
        ```
        Il secondo ciclo funziona perché `nomi` è un alias della lista contenuta nel dizionario: ordinarla sul posto modifica il dizionario.

5. Che differenza c'è fra `max(rifugi, key=lambda r: r["quota"])` e `max(r["quota"] for r in rifugi)`?

    ??? question "Soluzione"
        Il primo restituisce il **dizionario** del rifugio più alto, quindi permette di sapere nome, valle e posti. Il secondo restituisce solo il **numero** 2730.

---

!!! note "Vedi anche"
    [Esercizi di riepilogo](29-esercizi-di-riepilogo.md) — problemi completi che mettono insieme file, strutture dati e ordinamenti.
