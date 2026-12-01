# Dizionari

In una lista un valore si ritrova dalla sua **posizione**: il terzo elemento, il decimo. Spesso però è più naturale ritrovarlo da un **nome**: il prezzo del cappuccino, la popolazione di una città, il numero di volte che compare una parola. Un **dizionario** (`dict`) associa a ogni **chiave** un **valore**, e permette di passare dalla chiave al valore in modo immediato.

!!! note "Prerequisiti"
    [Insiemi](26-insiemi.md)

---

## 1. Chiavi e valori

```python
listino = {"caffè": 1.20, "cappuccino": 1.60, "spremuta": 3.00}
```

```text
   chiave          valore
  "caffè"       ──►  1.20
  "cappuccino"  ──►  1.60
  "spremuta"    ──►  3.00
```

Ogni elemento è una coppia `chiave: valore`. Le regole:

- le **chiavi sono uniche**: una seconda associazione con la stessa chiave sostituisce la prima;
- le chiavi devono essere **immutabili** (stringhe, numeri, tuple), come gli elementi di un insieme;
- i **valori** possono essere qualunque cosa, anche liste o altri dizionari, e possono ripetersi.

Un dizionario vuoto si scrive `{}` oppure `dict()`.

### 1.1 Leggere un valore

```python
print(listino["cappuccino"])      # 1.6
```

La chiave fra parentesi quadre deve esistere, altrimenti si ottiene un `KeyError`. Per evitarlo si controlla prima con `in`, che su un dizionario guarda **le chiavi**:

```python
voce = input("Che cosa desidera? ")
if voce in listino:
    print(f"Sono {listino[voce]:.2f} €")
else:
    print("Non è nel listino")
```

oppure si usa `get`, che restituisce un valore di riserva quando la chiave manca (`None` se non lo si indica):

```python
prezzo = listino.get(voce, 0.0)
```

### 1.2 Aggiungere, modificare, togliere

```python
listino["tè"] = 1.50               # chiave nuova: aggiunge
listino["caffè"] = 1.30            # chiave esistente: sostituisce il valore
tolto = listino.pop("spremuta")    # toglie e restituisce il valore (3.0)
del listino["tè"]                  # toglie senza restituire
```

`pop` e `del` su una chiave inesistente sollevano `KeyError`; `listino.pop(chiave, None)` non dà errore.

A differenza delle liste, l'assegnazione con una chiave nuova **crea** l'elemento: non serve un metodo come `append`.

Come per le liste, `altro = listino` crea un alias, non una copia. Una copia (superficiale) si ottiene con `dict(listino)` o `listino.copy()`.

---

## 2. Scorrere un dizionario

Un `for` su un dizionario scorre le **chiavi**, nell'ordine in cui sono state inserite:

```python
for voce in listino:
    print(voce, listino[voce])
```

Più comodo è `items()`, che produce le coppie `(chiave, valore)` da spacchettare ([capitolo 22](22-tuple-e-comprehension.md)):

```python
for voce, prezzo in listino.items():
    print(f"{voce:<12}{prezzo:>6.2f} €")
```

`keys()` e `values()` danno solo le chiavi o solo i valori: `sum(listino.values())`, `max(listino.values())`.

### 2.1 In ordine

`sorted(diz)` restituisce la lista delle chiavi in ordine. Per stampare il listino in ordine alfabetico:

```python
for voce in sorted(listino):
    print(voce, listino[voce])
```

Per ordinare in base ai **valori** serve l'argomento `key` di `sorted`, che indica in base a che cosa confrontare ([capitolo 28](28-scegliere-il-contenitore.md)):

```python
for voce in sorted(listino, key=listino.get):     # dal più economico
    print(voce, listino[voce])
```

Qui `listino.get` è la funzione che, data una chiave, ne calcola il valore: `sorted` ordina le chiavi in base a quel valore.

!!! warning "Attenzione"
    Non si aggiungono né si tolgono chiavi da un dizionario mentre lo si scorre con un `for`: Python lo segnala con un `RuntimeError`. Si scorre una copia delle chiavi, `for k in list(diz):`, oppure si costruisce un dizionario nuovo.

---

## 3. Contare

Il dizionario è lo strumento naturale per contare quante volte compare ogni valore: la chiave è il valore contato, il valore associato è il contatore.

```python
testo = "il gatto e il cane e il topo"
conteggi = {}
for parola in testo.split():
    if parola in conteggi:
        conteggi[parola] = conteggi[parola] + 1
    else:
        conteggi[parola] = 1
print(conteggi)
```

```text
{'il': 3, 'gatto': 1, 'e': 2, 'cane': 1, 'topo': 1}
```

Con `get` il corpo del ciclo diventa una riga sola: se la parola non c'è ancora, `get` dà 0.

```python
conteggi[parola] = conteggi.get(parola, 0) + 1
```

Per trovare la parola più frequente si usa `max` con `key`, come per l'ordinamento:

```python
piu_frequente = max(conteggi, key=conteggi.get)    # 'il'
```

Rispetto al contatore per posizione (`[0] * 7` per i giorni della settimana, [capitolo 21](21-algoritmi-sulle-liste.md)), il dizionario funziona anche quando i valori da contare non sono interi piccoli e consecutivi, e non si sanno in anticipo.

---

## 4. Raggruppare

Un dizionario i cui valori sono **liste** raccoglie gli elementi per gruppo. Per esempio, i comuni di un elenco raggruppati per provincia:

```python
comuni = [("Lecco", "LC"), ("Bormio", "SO"), ("Varenna", "LC"),
          ("Sondrio", "SO"), ("Bellagio", "CO")]

per_provincia = {}
for nome, sigla in comuni:
    if sigla not in per_provincia:
        per_provincia[sigla] = []          # primo comune di questa provincia
    per_provincia[sigla].append(nome)

for sigla in sorted(per_provincia):
    print(sigla, ", ".join(per_provincia[sigla]))
```

```text
CO Bellagio
LC Lecco, Varenna
SO Bormio, Sondrio
```

Lo schema è sempre lo stesso: se la chiave non c'è, si crea il contenitore vuoto; poi si aggiunge. Se il gruppo non deve contenere doppioni, il valore può essere un insieme invece di una lista.

---

## 5. Dizionari come tabelle di conversione

Un dizionario sostituisce bene una lunga catena di `elif` che associa valori a valori:

```python
GIORNI = {"lun": "lunedì", "mar": "martedì", "mer": "mercoledì",
          "gio": "giovedì", "ven": "venerdì", "sab": "sabato", "dom": "domenica"}

abbreviazione = input("Giorno: ").strip().lower()
print(GIORNI.get(abbreviazione, "abbreviazione sconosciuta"))
```

Le chiavi non devono essere stringhe: con una tupla come chiave si indicizza una griglia senza costruire tutta la tabella, utile quando quasi tutte le celle sono vuote.

```python
ostacoli = {(0, 3): "roccia", (2, 1): "albero", (4, 4): "lago"}
print(ostacoli.get((2, 1), "libero"))     # albero
print(ostacoli.get((1, 1), "libero"))     # libero
```

### 5.1 Comprehension

La comprehension ([capitolo 22](22-tuple-e-comprehension.md)) costruisce anche dizionari, con `chiave: valore` fra graffe:

```python
quadrati = {n: n * n for n in range(1, 6)}
scontato = {voce: round(p * 0.9, 2) for voce, p in listino.items()}
invertito = {sigla: nome for nome, sigla in [("Lecco", "LC"), ("Sondrio", "SO")]}
```

---

## 6. Riepilogo delle operazioni

| operazione | effetto |
| --- | --- |
| `d[k]` | valore della chiave `k` (`KeyError` se manca) |
| `d.get(k, riserva)` | valore di `k`, oppure `riserva` |
| `d[k] = v` | aggiunge o sostituisce |
| `k in d` | `k` è una chiave? |
| `d.pop(k)`, `del d[k]` | toglie la chiave `k` |
| `len(d)` | numero di coppie |
| `d.keys()`, `d.values()`, `d.items()` | chiavi, valori, coppie |
| `sorted(d)` | lista delle chiavi in ordine |
| `dict(d)`, `d.copy()` | copia superficiale |
| `d.update(altro)` | aggiunge (o sostituisce) le coppie di `altro` |

---

## Esercizi

1. Scrivere una funzione `frequenze_lettere(testo)` che restituisce un dizionario con il numero di occorrenze di ogni lettera, ignorando maiuscole, spazi e punteggiatura.

    ??? question "Soluzione"
        ```python
        def frequenze_lettere(testo):
            conteggi = {}
            for c in testo.lower():
                if c.isalpha():
                    conteggi[c] = conteggi.get(c, 0) + 1
            return conteggi
        ```

2. Dato il dizionario `voti = {"Lia": 27, "Teo": 30, "Ivo": 24, "Sara": 30}`, stampare (a) la media dei voti; (b) i nomi di chi ha il voto massimo, in ordine alfabetico; (c) l'elenco dei nomi ordinato per voto decrescente.

    ??? question "Soluzione"
        ```python
        print(sum(voti.values()) / len(voti))                       # 27.75
        massimo = max(voti.values())
        print(sorted(n for n, v in voti.items() if v == massimo))   # ['Sara', 'Teo']
        print(sorted(voti, key=voti.get, reverse=True))             # ['Teo', 'Sara', 'Lia', 'Ivo']
        ```
        Nella (c) Teo e Sara hanno lo stesso voto: restano nell'ordine in cui erano nel dizionario, perché l'ordinamento di Python è **stabile**.

3. Scrivere una funzione `inverti(d)` che, dato un dizionario i cui valori possono ripetersi, restituisce un dizionario che a ogni valore associa la lista delle chiavi che lo avevano. Per esempio `{"a": 1, "b": 2, "c": 1}` diventa `{1: ["a", "c"], 2: ["b"]}`.

    ??? question "Soluzione"
        ```python
        def inverti(d):
            risultato = {}
            for chiave, valore in d.items():
                if valore not in risultato:
                    risultato[valore] = []
                risultato[valore].append(chiave)
            return risultato
        ```

4. Il file `ordini.txt` contiene righe come `cappuccino;2`: prodotto e quantità. Usando il `listino` della sezione 1, calcolare il totale incassato, segnalando i prodotti che non sono nel listino.

    ??? question "Soluzione"
        ```python
        totale = 0
        with open("ordini.txt", encoding="utf-8") as f:
            for riga in f:
                prodotto, quantita = riga.strip().split(";")
                if prodotto in listino:
                    totale = totale + listino[prodotto] * int(quantita)
                else:
                    print("Prodotto sconosciuto:", prodotto)
        print(f"Totale: {totale:.2f} €")
        ```

5. Che cosa stampa il programma?

    ```python
    d = {"x": 1}
    e = d
    e["y"] = 2
    f = dict(d)
    f["z"] = 3
    print(len(d), len(e), len(f))
    ```

    ??? question "Soluzione"
        `2 2 3`. `e` è un alias di `d`, quindi `d` ha le chiavi `x` e `y`; `f` è una copia fatta quando `d` aveva già due chiavi, e la chiave `z` è stata aggiunta solo alla copia.

---

!!! note "Vedi anche"
    [Scegliere il contenitore](28-scegliere-il-contenitore.md) — combinare liste, tuple, insiemi e dizionari per rappresentare dati complessi.
