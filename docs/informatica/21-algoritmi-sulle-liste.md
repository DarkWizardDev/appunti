# Algoritmi sulle liste

Gli schemi del [capitolo 16](16-ciclo-for-e-algoritmi-con-cicli.md) (somma, conteggio, massimo, ricerca) funzionano anche sulle liste, con un vantaggio: i dati restano in memoria e si possono scorrere più volte, modificare, spostare. Questo capitolo raccoglie gli algoritmi più comuni, mostra come combinarli e spiega che cosa succede quando una lista viene passata a una funzione.

!!! note "Prerequisiti"
    [Liste](20-liste.md) · [Parametri, visibilità e moduli](19-parametri-visibilita-e-moduli.md)

---

## 1. Riempire una lista

Una lista di `n` elementi tutti uguali si crea con la ripetizione:

```python
presenze = [0] * 7          # un contatore per ogni giorno della settimana
```

Quando gli elementi si calcolano, si parte da una lista vuota e si aggiunge con `append`:

```python
multipli = []
for k in range(1, 11):
    multipli.append(7 * k)          # [7, 14, 21, ..., 70]
```

### 1.1 Leggere una serie di valori

Quando non si sa in anticipo quanti valori arriveranno, si legge fino a un valore sentinella ([capitolo 15](15-ciclo-while.md)). Qui la sentinella è una riga vuota:

```python
pesi = []
riga = input("Peso del pacco (invio per finire): ")
while riga != "":
    pesi.append(float(riga))
    riga = input("Peso del pacco (invio per finire): ")

print(f"{len(pesi)} pacchi, {sum(pesi):.1f} kg in tutto")
```

A differenza del calcolo «al volo» del capitolo 15, ora i valori restano disponibili: dopo la lettura si può, per esempio, stampare quali pacchi superano la media, cosa impossibile senza conservarli.

---

## 2. Stampare con i separatori

Per stampare `3 | 8 | 1` (separatori solo **fra** gli elementi) si stampa il separatore prima di ogni elemento tranne il primo:

```python
valori = [3, 8, 1]
for i in range(len(valori)):
    if i > 0:
        print(" | ", end="")
    print(valori[i], end="")
print()
```

Con una lista di stringhe lo stesso risultato si ottiene con `join`, che unisce gli elementi usando la stringa su cui è chiamato come separatore:

```python
nomi = ["Ada", "Bruno", "Carla"]
print(", ".join(nomi))                      # Ada, Bruno, Carla
print(" | ".join(str(v) for v in valori))   # 3 | 8 | 1
```

`join` vuole stringhe: i numeri vanno convertiti, come nella seconda riga. L'operazione inversa è `split`, che spezza una stringa in una lista ([capitolo 24](24-file-di-testo-e-csv.md)):

```python
"10,20,30".split(",")          # ['10', '20', '30']
```

---

## 3. Massimo e minimo con la posizione

`max(lista)` dà il valore più grande, ma spesso serve sapere **dove** si trova. Si tiene l'indice del migliore visto finora:

```python
quote = [312, 540, 498, 610, 575, 402]     # metri, lungo un sentiero
pos_max = 0
for i in range(1, len(quote)):
    if quote[i] > quote[pos_max]:
        pos_max = i

print(f"Punto più alto: {quote[pos_max]} m, al rilevamento {pos_max + 1}")
```

```text
Punto più alto: 610 m, al rilevamento 4
```

Partire da `pos_max = 0` e confrontare dall'indice 1 evita di inventare un valore iniziale «piccolissimo». La lista non deve essere vuota.

Con `>` a parità di valore si tiene la **prima** posizione; con `>=` l'ultima.

---

## 4. Cercare

### 4.1 Ricerca lineare

Per trovare la posizione del primo elemento che soddisfa una condizione si scorre la lista finché lo si trova o finché la lista finisce. Il `while` con due condizioni esprime proprio questo:

```python
quote = [312, 540, 498, 610, 575, 402]
SOGLIA = 500

i = 0
while i < len(quote) and quote[i] <= SOGLIA:
    i = i + 1

if i < len(quote):
    print(f"Si supera quota {SOGLIA} al rilevamento {i + 1}")
else:
    print("La soglia non viene mai superata")
```

L'ordine delle condizioni conta: `i < len(quote)` va controllata **prima**, così quando `i` è fuori dalla lista il cortocircuito di `and` ([capitolo 14](14-condizioni-booleane-e-validazione.md)) evita di leggere `quote[i]`.

Si chiama **ricerca lineare** perché, nel caso peggiore, guarda tutti gli elementi uno dopo l'altro: con una lista di $n$ elementi fa fino a $n$ confronti.

!!! info "Approfondimento"
    Se la lista è **ordinata** si può fare molto meglio: si guarda l'elemento centrale e, a seconda che il valore cercato sia più grande o più piccolo, si scarta metà della lista. È la **ricerca binaria**, che trova un elemento fra un milione con una ventina di confronti.

### 4.2 Raccogliere e contare

Tutti gli elementi che soddisfano una condizione si raccolgono in una nuova lista; il loro numero è la lunghezza di quella lista, oppure si conta direttamente:

```python
sopra = []
for q in quote:
    if q > SOGLIA:
        sopra.append(q)
print(sopra, len(sopra))        # [540, 610, 575] 3
```

### 4.3 L'errore di `index` nei cicli

```python
tappe = ["Arco", "Riva", "Arco", "Torbole"]
for tappa in tappe:
    print(tappe.index(tappa) + 1, tappa)        # SBAGLIATO
```

```text
1 Arco
2 Riva
1 Arco
4 Torbole
```

`index` cerca da capo ogni volta (lavoro inutile) e, con elementi ripetuti, trova sempre il **primo**: la terza tappa viene numerata 1. La posizione nel ciclo si ottiene con `enumerate`, che la conosce già:

```python
for i, tappa in enumerate(tappe):
    print(i + 1, tappa)
```

---

## 5. Togliere elementi

Togliere da una lista tutte le parole di meno di 3 lettere sembra facile, ma la versione più spontanea è sbagliata:

```python
parole = ["un", "re", "senza", "il", "suo", "regno"]
for i in range(len(parole)):
    if len(parole[i]) < 3:
        parole.pop(i)                   # IndexError
```

Ogni `pop` accorcia la lista e sposta indietro gli elementi successivi, mentre `range(len(parole))` è stato calcolato all'inizio: gli indici finiscono oltre la fine. Anche quando non c'è errore, l'elemento che scivola nella posizione appena liberata viene **saltato** (qui "re", che segue "un").

Due soluzioni corrette.

**Un `while` che avanza solo se non toglie:**

```python
i = 0
while i < len(parole):
    if len(parole[i]) < 3:
        parole.pop(i)           # l'elemento successivo arriva in posizione i
    else:
        i = i + 1
```

**Costruire una lista nuova** con gli elementi da tenere, di solito più semplice e più veloce:

```python
tenute = []
for p in parole:
    if len(p) >= 3:
        tenute.append(p)
parole = tenute                 # ['senza', 'suo', 'regno']
```

!!! tip "Da ricordare"
    Non si tolgono (né si aggiungono) elementi a una lista mentre la si scorre con un `for`. Si usa un `while` con l'indice controllato a mano, oppure si costruisce una nuova lista.

---

## 6. Scambiare due elementi

Per scambiare `a[i]` e `a[j]` non basta `a[i] = a[j]` seguito da `a[j] = a[i]`: dopo la prima assegnazione il vecchio `a[i]` è perso, e alla fine i due elementi sono uguali. Serve una variabile d'appoggio:

```python
tmp = a[i]
a[i] = a[j]
a[j] = tmp
```

Come per due bicchieri di cui scambiare il contenuto: serve un terzo bicchiere vuoto.

In Python lo stesso scambio si scrive in una riga con l'**assegnazione multipla** ([capitolo 22](22-tuple-e-comprehension.md)): tutti i valori a destra vengono calcolati prima di assegnare quelli a sinistra.

```python
a[i], a[j] = a[j], a[i]
```

### 6.1 Rovesciare una lista con gli scambi

Come si rovescia una lista *sul posto*, cioè senza crearne un'altra? Conviene provare a mano con delle carte in fila: si scambiano la prima e l'ultima, poi la seconda e la penultima, e così via, fino a incontrarsi a metà.

```text
 [ A  B  C  D  E ]
   ↑           ↑      scambio 0 ↔ 4
 [ E  B  C  D  A ]
      ↑     ↑         scambio 1 ↔ 3
 [ E  D  C  B  A ]    C resta al centro
```

L'elemento di indice `i` si scambia con quello di indice `n - 1 - i`, e gli scambi sono `n // 2` (con un numero dispari di elementi quello centrale resta dov'è):

```python
def rovescia(lista):
    n = len(lista)
    for i in range(n // 2):
        lista[i], lista[n - 1 - i] = lista[n - 1 - i], lista[i]
```

Fare gli scambi per **tutta** la lunghezza sarebbe un errore: la seconda metà degli scambi rimetterebbe tutto com'era.

Python ha già `lista.reverse()` e `lista[::-1]`; l'esercizio serve a imparare a ricavare un algoritmo manipolando oggetti concreti, un metodo che funziona anche per problemi senza una soluzione pronta.

### 6.2 Mescolare

`random.shuffle(lista)` ([capitolo 17](17-numeri-casuali-e-simulazioni.md)) mette gli elementi in ordine casuale, sul posto. L'idea è ancora una serie di scambi: per ogni posizione, partendo dall'ultima, si sceglie a caso un elemento fra quelli non ancora sistemati e lo si scambia con quella posizione.

```python
import random

def mescola(lista):
    for i in range(len(lista) - 1, 0, -1):
        j = random.randint(0, i)
        lista[i], lista[j] = lista[j], lista[i]
```

---

## 7. Ordinare

`sort` e `sorted` ([capitolo 20](20-liste.md)) ordinano qualunque lista e vanno usati in pratica. Vedere però come si può ordinare con gli strumenti di questo capitolo aiuta a capire che cosa fanno.

**Ordinamento per selezione**: si cerca la posizione del minimo e lo si scambia con il primo elemento; poi si cerca il minimo fra gli elementi dal secondo in poi e lo si scambia con il secondo; e così via.

```python
def ordina_per_selezione(lista):
    n = len(lista)
    for i in range(n - 1):
        pos_min = i
        for j in range(i + 1, n):
            if lista[j] < lista[pos_min]:
                pos_min = j
        lista[i], lista[pos_min] = lista[pos_min], lista[i]
```

```text
 [ 9  4  7  1 ]   minimo 1 in posizione 3, scambio con 0
 [ 1  4  7  9 ]   minimo dei restanti: 4, già al suo posto
 [ 1  4  7  9 ]   minimo dei restanti: 7, già al suo posto
```

L'algoritmo combina due schemi già visti: posizione del minimo (sezione 3) e scambio (sezione 6). Per $n$ elementi fa circa $n^2/2$ confronti: va bene per qualche migliaio di elementi, ma `sort` usa algoritmi molto più efficienti.

---

## 8. Liste e funzioni

### 8.1 Una funzione può modificare la lista che riceve

Il parametro di una funzione riceve un riferimento alla **stessa** lista passata come argomento ([capitolo 19](19-parametri-visibilita-e-moduli.md)): parametro e argomento sono alias. Se la funzione modifica il contenuto, la modifica si vede anche dopo la chiamata.

```python
def applica_sconto(prezzi, percentuale):
    for i in range(len(prezzi)):
        prezzi[i] = round(prezzi[i] * (1 - percentuale / 100), 2)

listino = [20.0, 45.5, 12.0]
applica_sconto(listino, 10)
print(listino)              # [18.0, 40.95, 10.8]
```

```text
 listino ──┐
           ├──►  [ 20.0 | 45.5 | 12.0 ]     durante la chiamata
 prezzi  ──┘
```

### 8.2 Riassegnare il parametro non cambia l'argomento

Se invece la funzione **assegna** al parametro una lista nuova, il parametro smette di essere un alias e l'argomento resta com'era:

```python
def raddoppia_male(valori):
    valori = valori + valori        # crea una lista nuova, solo locale

numeri = [1, 2]
raddoppia_male(numeri)
print(numeri)                       # [1, 2]
```

| modificano la lista ricevuta | creano una lista nuova (l'argomento non cambia) |
| --- | --- |
| `valori[i] = …` | `valori = []` |
| `valori.append(x)`, `insert`, `extend` | `valori = valori + [x]` |
| `valori.pop()`, `remove` | `valori = sorted(valori)` |
| `valori.sort()`, `reverse()` | `valori = valori[1:]` |

### 8.3 Restituire una lista

Una funzione che produce una lista nuova la restituisce con `return`. È spesso la scelta più chiara, perché lascia intatto l'argomento:

```python
def scontati(prezzi, percentuale):
    risultato = []
    for p in prezzi:
        risultato.append(round(p * (1 - percentuale / 100), 2))
    return risultato

listino = [20.0, 45.5, 12.0]
saldi = scontati(listino, 30)       # listino non cambia
```

!!! tip "Da ricordare"
    Una funzione può cambiare il **contenuto** di una lista ricevuta (con indici e metodi), non può sostituirla con un'altra. Decidere e scrivere nella docstring quale delle due cose fa: modifica la lista oppure ne restituisce una nuova. Fare entrambe confonde.

---

## 9. Adattare un algoritmo

Raramente un problema coincide con uno schema già visto, ma spesso gli somiglia abbastanza da poterlo adattare. Esempio: un contatore registra i consumi di energia di una casa, ora per ora; in quale ora c'è stato l'**aumento** più grande rispetto all'ora precedente?

Non si cerca il massimo dei valori, ma il massimo delle **differenze** fra elementi vicini. Lo schema della posizione del massimo (sezione 3) resta lo stesso; cambia la quantità confrontata, e il ciclo parte da 1 perché il primo elemento non ha un precedente.

```python
consumi = [0.4, 0.3, 0.3, 1.8, 2.1, 0.9, 2.6, 1.0]     # kWh, dalle 0 alle 7

ora_max = 1
for i in range(2, len(consumi)):
    if consumi[i] - consumi[i - 1] > consumi[ora_max] - consumi[ora_max - 1]:
        ora_max = i

aumento = consumi[ora_max] - consumi[ora_max - 1]
print(f"Aumento massimo alle {ora_max}: +{aumento:.1f} kWh")
```

```text
Aumento massimo alle 6: +1.7 kWh
```

Per adattare uno schema conviene chiedersi: che cosa sto confrontando (qui la differenza), da dove parte il ciclo (qui da 1, cioè dal secondo elemento), che cosa devo ricordare (qui la posizione, perché il valore da solo non dice l'ora), quali casi limite ci sono (con meno di due misure il problema non ha senso).

---

## Esercizi

1. Scrivere una funzione `posizioni(lista, valore)` che restituisce la lista di **tutte** le posizioni in cui compare `valore`. Per esempio `posizioni([4, 1, 4, 4, 2], 4)` dà `[0, 2, 3]`.

    ??? question "Soluzione"
        ```python
        def posizioni(lista, valore):
            risultato = []
            for i, x in enumerate(lista):
                if x == valore:
                    risultato.append(i)
            return risultato
        ```

2. Scrivere una funzione `ruota(lista)` che sposta tutti gli elementi di un posto verso destra, sul posto: l'ultimo diventa il primo. `[1, 2, 3, 4]` diventa `[4, 1, 2, 3]`.

    ??? question "Soluzione"
        Si salva l'ultimo elemento, si spostano gli altri partendo dal fondo (partendo dall'inizio si sovrascriverebbero valori non ancora spostati), poi si mette il salvato in testa.
        ```python
        def ruota(lista):
            if len(lista) == 0:
                return
            ultimo = lista[-1]
            for i in range(len(lista) - 1, 0, -1):
                lista[i] = lista[i - 1]
            lista[0] = ultimo
        ```
        Più brevemente: `lista.insert(0, lista.pop())`.

3. Una lista contiene le temperature minime di un mese. Scrivere un programma che stampa il numero massimo di giorni **consecutivi** sotto lo zero.

    ??? question "Soluzione"
        ```python
        minime = [2, -1, -3, 0, -2, -4, -1, 3, -1]
        serie = 0
        serie_max = 0
        for t in minime:
            if t < 0:
                serie = serie + 1
                if serie > serie_max:
                    serie_max = serie
            else:
                serie = 0
        print(serie_max)      # 3 (i giorni con -2, -4, -1)
        ```

4. Che cosa stampa questo programma? Perché?

    ```python
    def azzera(v):
        v = [0] * len(v)

    def svuota(v):
        v.clear()

    a = [5, 6, 7]
    b = [5, 6, 7]
    azzera(a)
    svuota(b)
    print(a, b)
    ```

    ??? question "Soluzione"
        Stampa `[5, 6, 7] []`. `azzera` assegna al parametro una lista nuova: `v` non è più un alias di `a`, che resta invariata. `svuota` chiama un metodo che modifica la lista stessa, quindi `b` risulta vuota.

5. Scrivere una funzione `senza_doppioni(lista)` che restituisce una nuova lista con gli stessi elementi, nello stesso ordine, ma ogni valore una volta sola: `[3, 1, 3, 2, 1]` dà `[3, 1, 2]`.

    ??? question "Soluzione"
        ```python
        def senza_doppioni(lista):
            risultato = []
            for x in lista:
                if x not in risultato:
                    risultato.append(x)
            return risultato
        ```
        Per liste lunghe `x not in risultato` è lento (ricerca lineare a ogni passo); con un insieme il controllo è immediato ([capitolo 26](26-insiemi.md)).

6. Scrivere un programma che legge numeri interi fino a una riga vuota e poi stampa quelli maggiori della media, separati da virgole.

    ??? question "Soluzione"
        ```python
        numeri = []
        riga = input("Numero (invio per finire): ")
        while riga != "":
            numeri.append(int(riga))
            riga = input("Numero (invio per finire): ")

        if len(numeri) > 0:
            media = sum(numeri) / len(numeri)
            sopra = []
            for x in numeri:
                if x > media:
                    sopra.append(str(x))
            print(", ".join(sopra))
        ```

---

!!! note "Vedi anche"
    [Tuple e comprehension](22-tuple-e-comprehension.md) — sequenze immutabili, assegnazione multipla e un modo compatto per costruire liste.
