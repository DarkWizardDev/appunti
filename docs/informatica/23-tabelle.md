# Tabelle

Molti dati hanno due dimensioni: le vendite di ogni negozio in ogni mese, i posti di una sala divisi in file e poltrone, i pixel di un'immagine. In Python una tabella (o **matrice**) si rappresenta come una lista di righe, dove ogni riga è a sua volta una lista. Questo capitolo mostra come crearla, scorrerla per righe e per colonne, passarla alle funzioni e copiarla senza sorprese.

!!! note "Prerequisiti"
    [Algoritmi sulle liste](21-algoritmi-sulle-liste.md) · [Tuple e comprehension](22-tuple-e-comprehension.md)

---

## 1. Una lista di liste

Le vendite (in migliaia di euro) di tre negozi nei quattro trimestri dell'anno:

```python
vendite = [
    [12, 15, 11, 20],      # negozio 0
    [ 8,  9, 14, 13],      # negozio 1
    [21, 18, 17, 25],      # negozio 2
]
```

```text
               colonna j →
               0    1    2    3
 riga i   0 [ 12 | 15 | 11 | 20 ]
   ↓      1 [  8 |  9 | 14 | 13 ]
          2 [ 21 | 18 | 17 | 25 ]
```

Si usano **due indici**, prima la riga e poi la colonna: `vendite[1][2]` è 14, le vendite del negozio 1 nella colonna 2, cioè nel terzo trimestre (gli indici partono da 0). `vendite[1]` da solo è l'intera riga `[8, 9, 14, 13]`.

- numero di righe: `len(vendite)` → 3
- numero di colonne: `len(vendite[0])` → 4 (la lunghezza di una riga)

Le righe potrebbero anche avere lunghezze diverse, ma in una tabella vera hanno tutte la stessa lunghezza, e il resto del capitolo lo dà per scontato.

---

## 2. Creare una tabella

Quando le dimensioni si conoscono solo durante l'esecuzione, si costruisce la tabella riga per riga, creando **ogni volta una lista nuova**:

```python
RIGHE = 4
COLONNE = 6
sala = []
for i in range(RIGHE):
    sala.append([0] * COLONNE)
```

oppure, con una comprehension ([capitolo 22](22-tuple-e-comprehension.md)):

```python
sala = [[0] * COLONNE for i in range(RIGHE)]
```

!!! warning "Attenzione"
    `sala = [[0] * COLONNE] * RIGHE` sembra equivalente, ma non lo è: la ripetizione con `*` copia i **riferimenti**, quindi le quattro righe sono la **stessa** lista. Assegnando `sala[0][0] = 1` cambia la prima colonna di tutte le righe.

    ```text
      sala ──► [ • | • | • | • ]
                 └───┴─┬─┴───┘
                       ▼
                 [ 0 | 0 | 0 | 0 | 0 | 0 ]      una sola riga!
    ```

    `[0] * COLONNE` va bene perché ripete un numero, che è immutabile; `[riga] * RIGHE` no, perché ripete una lista.

---

## 3. Scorrere una tabella

Per visitare tutti gli elementi servono due cicli annidati: quello esterno sulle righe, quello interno sulle colonne della riga.

```python
for i in range(len(vendite)):
    for j in range(len(vendite[i])):
        print(f"{vendite[i][j]:5}", end="")
    print()                                   # a capo alla fine di ogni riga
```

```text
   12   15   11   20
    8    9   14   13
   21   18   17   25
```

Se non servono gli indici, si scorrono direttamente righe ed elementi:

```python
for riga in vendite:
    for valore in riga:
        print(f"{valore:5}", end="")
    print()
```

### 3.1 Somme per riga e per colonna

Il totale di una **riga** `i` (un negozio in tutto l'anno) tiene fisso `i` e fa variare `j`; il totale di una **colonna** `j` (tutti i negozi in un trimestre) tiene fisso `j` e fa variare `i`.

```python
def totale_riga(tabella, i):
    totale = 0
    for j in range(len(tabella[i])):
        totale = totale + tabella[i][j]
    return totale

def totale_colonna(tabella, j):
    totale = 0
    for i in range(len(tabella)):
        totale = totale + tabella[i][j]
    return totale

for i in range(len(vendite)):
    print(f"Negozio {i}: {totale_riga(vendite, i)}")
for j in range(len(vendite[0])):
    print(f"Trimestre {j + 1}: {totale_colonna(vendite, j)}")
```

Per una riga basta anche `sum(vendite[i])`, perché la riga è una lista; per una colonna serve il ciclo, oppure `sum(riga[j] for riga in vendite)`.

### 3.2 Gli elementi vicini

In molti problemi su griglie (mappe, giochi, immagini) serve guardare le celle adiacenti a una cella `(i, j)`: sopra `(i-1, j)`, sotto `(i+1, j)`, a sinistra `(i, j-1)`, a destra `(i, j+1)`, più le quattro diagonali.

```text
  (i-1,j-1)  (i-1,j)  (i-1,j+1)
  (i,  j-1)  (i,  j)  (i,  j+1)
  (i+1,j-1)  (i+1,j)  (i+1,j+1)
```

Sui bordi alcune di queste celle non esistono, e vanno escluse controllando gli indici. Attenzione: un indice −1 non dà errore ma, come per le liste, indica l'**ultima** riga o colonna, quindi produce risultati sbagliati senza avvisare.

Esempio: in una mappa di altitudini, una cella è un **picco** se è più alta di tutte le vicine esistenti.

```python
def e_picco(mappa, i, j):
    righe = len(mappa)
    colonne = len(mappa[0])
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            r = i + di
            c = j + dj
            if (di != 0 or dj != 0) and 0 <= r < righe and 0 <= c < colonne:
                if mappa[r][c] >= mappa[i][j]:
                    return False
    return True

mappa = [
    [3, 4, 2, 1],
    [5, 9, 3, 2],
    [4, 6, 2, 7],
]
for i in range(len(mappa)):
    for j in range(len(mappa[0])):
        if e_picco(mappa, i, j):
            print(f"Picco in ({i}, {j}), quota {mappa[i][j]}")
```

```text
Picco in (1, 1), quota 9
Picco in (2, 3), quota 7
```

I due cicli su `di` e `dj` generano gli otto spostamenti (più `(0, 0)`, che si esclude); la condizione `0 <= r < righe and 0 <= c < colonne` scarta le celle fuori dalla mappa.

---

## 4. Tabelle e funzioni

Una funzione che riceve una tabella ne ricava le dimensioni da sola, con `len(tabella)` e `len(tabella[0])`, così funziona con tabelle di qualunque formato:

```python
def massimo_tabella(tabella):
    """Restituisce (valore, riga, colonna) dell'elemento massimo."""
    migliore = (tabella[0][0], 0, 0)
    for i in range(len(tabella)):
        for j in range(len(tabella[0])):
            if tabella[i][j] > migliore[0]:
                migliore = (tabella[i][j], i, j)
    return migliore

valore, i, j = massimo_tabella(vendite)     # (25, 2, 3)
```

Come per le liste ([capitolo 21](21-algoritmi-sulle-liste.md)), una funzione che modifica gli elementi di una tabella ricevuta modifica la tabella di chi l'ha chiamata.

### 4.1 Ordinare le righe

`sort` applicato a una tabella ordina le **righe**, confrontandole come liste: prima per il primo elemento, a parità per il secondo, e così via.

```python
punteggi = [[3, 90], [1, 75], [3, 60], [2, 88]]
punteggi.sort()
# [[1, 75], [2, 88], [3, 60], [3, 90]]
```

Le righe si spostano intere, quindi i dati di ogni riga restano insieme.

---

## 5. Copiare una tabella

Con le liste di liste ci sono **tre** livelli di «copia», e scegliere quello sbagliato è una fonte classica di errori.

```python
tab = [[1, 2], [3, 4]]
```

**Alias**: nessuna copia, due nomi per la stessa tabella.

```python
alias = tab
```

**Copia superficiale** (*shallow*): una nuova lista esterna, ma le righe sono **condivise**.

```python
superficiale = list(tab)        # oppure tab[:] o tab.copy()
superficiale.append([5, 6])     # tab non cambia: le liste esterne sono diverse
superficiale[0][0] = 99         # tab[0][0] diventa 99: la riga 0 è la stessa!
```

**Copia profonda** (*deep*): anche ogni riga viene copiata, e le due tabelle sono del tutto indipendenti.

```python
profonda = [list(riga) for riga in tab]

import copy
profonda = copy.deepcopy(tab)   # copia a qualunque livello di annidamento
```

```text
 alias          tab, alias ──► [ • , • ]   un'unica tabella

 superficiale   tab  ──► [ • , • ] ──┐
                sup  ──► [ • , • ] ──┴──► le stesse righe [1, 2] e [3, 4]

 profonda       tab  ──► [ • , • ] ──► [1, 2] e [3, 4]
                prof ──► [ • , • ] ──► altre righe [1, 2] e [3, 4]
```

!!! tip "Da ricordare"
    `list(t)`, `t[:]` e `t.copy()` copiano solo il primo livello. Per una tabella da modificare senza toccare l'originale serve una copia profonda: `[list(r) for r in t]` oppure `copy.deepcopy(t)`.

---

## Esercizi

1. Scrivere una funzione `crea_tabella(righe, colonne, valore)` che restituisce una tabella nuova con tutti gli elementi uguali a `valore`, senza righe condivise.

    ??? question "Soluzione"
        ```python
        def crea_tabella(righe, colonne, valore):
            return [[valore] * colonne for i in range(righe)]
        ```

2. Una sala ha 5 file da 8 posti, rappresentata da una tabella di `0` (libero) e `1` (occupato). Scrivere una funzione che restituisce il numero della prima fila che ha almeno `k` posti liberi **consecutivi**, oppure `-1`.

    ??? question "Soluzione"
        ```python
        def fila_libera(sala, k):
            for i in range(len(sala)):
                consecutivi = 0
                for posto in sala[i]:
                    if posto == 0:
                        consecutivi = consecutivi + 1
                        if consecutivi >= k:
                            return i
                    else:
                        consecutivi = 0
            return -1
        ```

3. Scrivere una funzione `trasposta(t)` che restituisce una nuova tabella con righe e colonne scambiate: l'elemento `[i][j]` diventa `[j][i]`. Una tabella 2 × 3 diventa 3 × 2.

    ??? question "Soluzione"
        ```python
        def trasposta(t):
            righe = len(t)
            colonne = len(t[0])
            risultato = []
            for j in range(colonne):
                nuova_riga = []
                for i in range(righe):
                    nuova_riga.append(t[i][j])
                risultato.append(nuova_riga)
            return risultato
        ```
        In forma compatta: `[[t[i][j] for i in range(len(t))] for j in range(len(t[0]))]`, oppure `[list(c) for c in zip(*t)]`.

4. Che cosa stampa il programma? Correggerlo perché stampi `[[1, 0], [0, 0]]`.

    ```python
    t = [[0, 0]] * 2
    t[0][0] = 1
    print(t)
    ```

    ??? question "Soluzione"
        Stampa `[[1, 0], [1, 0]]`: le due righe sono la stessa lista. Correzione: `t = [[0, 0] for i in range(2)]`.

5. In una tabella quadrata $n \times n$, la **diagonale principale** è formata dagli elementi con `i == j`. Scrivere una funzione che restituisce la somma della diagonale principale e una che restituisce la somma dell'altra diagonale (dall'angolo in alto a destra a quello in basso a sinistra).

    ??? question "Soluzione"
        Sull'altra diagonale, nella riga `i` la colonna è `n - 1 - i`.
        ```python
        def diagonale(t):
            return sum(t[i][i] for i in range(len(t)))

        def antidiagonale(t):
            n = len(t)
            return sum(t[i][n - 1 - i] for i in range(n))
        ```

---

!!! note "Vedi anche"
    [File di testo e CSV](24-file-di-testo-e-csv.md) — leggere i dati da un file invece di scriverli nel programma.
