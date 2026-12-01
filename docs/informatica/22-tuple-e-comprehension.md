# Tuple e comprehension

Una **tupla** è una sequenza come la lista, ma immutabile: una volta creata non si può cambiare. Si usa per raggruppare pochi valori che vanno insieme, come le coordinate di un punto. La seconda parte del capitolo presenta le **comprehension**, una scrittura compatta per costruire una lista a partire da un'altra sequenza.

!!! note "Prerequisiti"
    [Algoritmi sulle liste](21-algoritmi-sulle-liste.md)

---

## 1. Tuple

Una tupla si scrive elencando i valori fra parentesi tonde:

```python
punto = (3, -2)
colore = (255, 140, 0)        # rosso, verde, blu
vuota = ()
singola = (7,)                # una tupla di un solo elemento: serve la virgola
```

Le parentesi si possono anche omettere, perché è la **virgola** a creare la tupla: `punto = 3, -2` è la stessa cosa. Per chiarezza conviene metterle. Senza virgola, `(7)` è solo il numero 7 fra parentesi.

Sulle tuple funziona tutto ciò che sulle liste **legge** senza modificare:

```python
colore[0]                 # 255
len(colore)               # 3
max(colore)               # 255
140 in colore             # True
colore[1:]                # (140, 0): una nuova tupla
colore + (128,)           # (255, 140, 0, 128): una nuova tupla
for c in colore: ...
```

Non funziona invece niente che modifica: `colore[0] = 0` dà `TypeError`, e non esistono `append`, `pop`, `sort`. Per «cambiare» una tupla se ne costruisce un'altra.

`tuple(sequenza)` e `list(sequenza)` convertono in un senso e nell'altro.

### 1.1 Perché usare una tupla

- **Sicurezza**: un valore che non deve cambiare (le coordinate di una città, le dimensioni di un foglio A4) non può essere modificato per errore da una funzione che lo riceve.
- **Significato**: per convenzione, una lista contiene molti valori **dello stesso tipo** (tutti i prezzi, tutte le temperature); una tupla contiene pochi valori **di significato diverso** in posizioni fisse (nome, età, città). Una tupla è come una riga di un modulo, una lista come una colonna.
- **Uso come chiave**: le tuple, essendo immutabili, possono stare in un insieme o essere chiavi di un dizionario; le liste no ([capitolo 27](27-dizionari.md)).

---

## 2. Assegnazione multipla

Una tupla a destra dell'`=` si può **spacchettare** in più variabili a sinistra, una per elemento:

```python
x, y = punto              # x vale 3, y vale -2
r, g, b = colore
```

Il numero di variabili deve coincidere con la lunghezza della tupla, altrimenti è un `ValueError`.

Python valuta **tutta** la parte destra prima di assegnare. Per questo lo scambio di due variabili non ha bisogno di una variabile d'appoggio:

```python
a, b = b, a
```

Lo spacchettamento funziona anche con le liste e con le stringhe di lunghezza giusta: `primo, secondo = "ok"` assegna `"o"` e `"k"`.

### 2.1 Restituire più valori

Una funzione che deve produrre più risultati restituisce una tupla, e chi la chiama la spacchetta ([capitolo 19](19-parametri-visibilita-e-moduli.md)):

```python
def statistiche(valori):
    """Restituisce minimo, massimo e media di una lista non vuota."""
    return min(valori), max(valori), sum(valori) / len(valori)

basso, alto, media = statistiche([12, 7, 21, 16])
print(basso, alto, media)          # 7 21 14.0
```

### 2.2 Tuple nei cicli

Una lista di tuple si scorre spacchettando direttamente nel `for`:

```python
citta = [("Aosta", 583), ("Bari", 5), ("Cortina", 1224)]   # nome, altitudine in m
for nome, quota in citta:
    print(f"{nome:<10}{quota:>6} m")
```

È ciò che accade con `enumerate`: produce tuple `(indice, elemento)`, che il `for i, x in enumerate(...)` spacchetta.

### 2.3 Confrontare e ordinare tuple

Le tuple si confrontano come le liste, elemento per elemento ([capitolo 20](20-liste.md)): `(2, 9) < (3, 0)` è vero. Quindi ordinare una lista di tuple significa ordinare per il primo elemento e, a parità, per il secondo:

```python
classifica = [(2, "Neri"), (1, "Rossi"), (2, "Bianchi")]
classifica.sort()
# [(1, 'Rossi'), (2, 'Bianchi'), (2, 'Neri')]
```

Ordinare in base a un elemento diverso dal primo richiede l'argomento `key` ([capitolo 28](28-scegliere-il-contenitore.md)).

---

## 3. `zip`: scorrere più liste insieme

Quando due liste sono «parallele» (l'elemento `i` dell'una corrisponde all'elemento `i` dell'altra), `zip` le accoppia, producendo tuple:

```python
prodotti = ["matite", "gomme", "righelli"]
quantita = [40, 25, 12]

for nome, q in zip(prodotti, quantita):
    print(f"{nome}: {q}")
```

`zip` si ferma alla lista più corta. Funziona con qualunque numero di sequenze: `zip(a, b, c)` dà terne. `list(zip(prodotti, quantita))` costruisce la lista di coppie `[("matite", 40), ...]`.

!!! tip "Da ricordare"
    Due liste parallele sono fragili: ordinando o togliendo elementi da una si rischia di disallinearla dall'altra. Spesso è meglio una sola lista di tuple, o un dizionario ([capitolo 27](27-dizionari.md)).

---

## 4. List comprehension

Molte liste si costruiscono con lo stesso schema: lista vuota, ciclo, `append` di un valore calcolato da ogni elemento di un'altra sequenza.

```python
lati = [2, 5, 3]
aree = []
for l in lati:
    aree.append(l * l)
```

La **list comprehension** dice la stessa cosa in una riga:

```python
aree = [l * l for l in lati]        # [4, 25, 9]
```

Si legge quasi come una frase: «la lista di `l * l` per ogni `l` in `lati`». La forma generale è

```text
[ espressione  for variabile in sequenza ]
```

Qualche esempio:

```python
[c.upper() for c in "ciao"]               # ['C', 'I', 'A', 'O']
[len(p) for p in ["il", "gatto", "nero"]] # [2, 5, 4]
[float(s) for s in "1.5 2 3.25".split()]  # [1.5, 2.0, 3.25]
[0 for i in range(4)]                     # [0, 0, 0, 0]
```

### 4.1 Con una condizione

Aggiungendo `if` in fondo si tengono solo gli elementi che soddisfano la condizione:

```python
voti = [18, 30, 24, 27, 21]
alti = [v for v in voti if v >= 25]       # [30, 27]
```

È lo schema «raccogliere le corrispondenze» del [capitolo 21](21-algoritmi-sulle-liste.md) in una riga. Anche togliere elementi diventa semplice, perché si costruisce una lista nuova con quelli da tenere:

```python
parole = [p for p in parole if len(p) >= 3]
```

Condizione e trasformazione si possono combinare: `[v - 18 for v in voti if v > 18]`.

!!! warning "Attenzione"
    `if` in fondo **filtra** (alcuni elementi non entrano). Un'espressione condizionale nella prima parte **sceglie** il valore per ogni elemento, e la lista ha tanti elementi quanti la sequenza: `["pari" if n % 2 == 0 else "dispari" for n in range(4)]` dà `['pari', 'dispari', 'pari', 'dispari']`.

### 4.2 Con più cicli

Si possono scrivere più `for` di seguito, che si comportano come cicli annidati (il primo è il più esterno):

```python
taglie = ["S", "M", "L"]
colori = ["blu", "rosso"]
varianti = [t + "-" + c for t in taglie for c in colori]
# ['S-blu', 'S-rosso', 'M-blu', 'M-rosso', 'L-blu', 'L-rosso']
```

Oltre i due cicli, o con condizioni complicate, il ciclo esplicito è più leggibile: la comprehension conviene solo finché si capisce al primo colpo d'occhio.

### 4.3 Altre comprehension

La stessa sintassi produce tuple, insiemi e dizionari:

```python
tuple(x * 2 for x in range(4))            # (0, 2, 4, 6)
{c for c in "mississippi"}                # {'m', 'i', 's', 'p'}, in un ordine qualsiasi
{n: n ** 2 for n in range(1, 4)}          # {1: 1, 2: 4, 3: 9}: un dizionario
```

Insiemi e dizionari sono nei capitoli [26](26-insiemi.md) e [27](27-dizionari.md).

Senza parentesi quadre, dentro una funzione come `sum`, `max` o `join`, l'espressione produce i valori uno alla volta senza costruire una lista intera:

```python
sum(v * v for v in voti)
", ".join(str(n) for n in range(5))       # '0, 1, 2, 3, 4'
```

---

## Esercizi

1. Che cosa vale ciascuna espressione?
    (a) `(4)` e `(4,)`; (b) `len(("ab", "cd"))`; (c) `(1, 2) + (3,)`; (d) `(1, 9) < (2, 0)`; (e) `(1, 2) == [1, 2]`.

    ??? question "Soluzione"
        (a) il numero 4 e la tupla `(4,)`; (b) 2: la tupla ha due elementi, le stringhe; (c) `(1, 2, 3)`; (d) `True`, il primo elemento decide; (e) `False`: una tupla e una lista non sono mai uguali, anche con gli stessi elementi.

2. Scrivere una funzione `dividi(a, b)` che restituisce quoziente intero e resto di due interi positivi, e usarla per convertire 200 minuti in ore e minuti.

    ??? question "Soluzione"
        ```python
        def dividi(a, b):
            return a // b, a % b

        ore, minuti = dividi(200, 60)
        print(f"{ore} h {minuti} min")       # 3 h 20 min
        ```
        Python ha già la funzione `divmod(a, b)`, che fa la stessa cosa.

3. Riscrivere con una comprehension: (a) la lista dei cubi dei numeri da 1 a 10; (b) la lista delle parole di una frase che iniziano con una maiuscola; (c) la lista delle lunghezze delle righe di un testo diviso con `split("\n")`.

    ??? question "Soluzione"
        (a) `[n ** 3 for n in range(1, 11)]`; (b) `[p for p in frase.split() if p[0].isupper()]`; (c) `[len(r) for r in testo.split("\n")]`.

4. Due liste contengono i prezzi di ieri e di oggi degli stessi prodotti. Scrivere, usando `zip` e una comprehension, la lista delle variazioni percentuali arrotondate a una cifra decimale.

    ??? question "Soluzione"
        ```python
        ieri = [2.50, 1.20, 4.00]
        oggi = [2.60, 1.20, 3.70]
        variazioni = [round((o - i) / i * 100, 1) for i, o in zip(ieri, oggi)]
        print(variazioni)          # [4.0, 0.0, -7.5]
        ```

5. Data una lista di tuple `(nome, punti)`, stampare il nome di chi ha più punti usando un ciclo e lo spacchettamento.

    ??? question "Soluzione"
        ```python
        giocatori = [("Lia", 42), ("Teo", 57), ("Ivo", 51)]
        migliore, record = giocatori[0]
        for nome, punti in giocatori:
            if punti > record:
                migliore, record = nome, punti
        print(migliore)            # Teo
        ```

---

!!! note "Vedi anche"
    [Tabelle](23-tabelle.md) — liste di liste per dati organizzati in righe e colonne.
