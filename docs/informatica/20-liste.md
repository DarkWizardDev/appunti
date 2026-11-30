# Liste

Finora ogni variabile conteneva un solo valore. Per elaborare cento misure servirebbero cento variabili, e un ciclo non potrebbe scorrerle. La **lista** risolve il problema: un unico contenitore con una sequenza di valori, a cui si accede per posizione e che si può modificare, allungare e accorciare. Questo capitolo presenta la lista, il modo in cui una variabile vi fa riferimento, e le sue operazioni.

!!! note "Prerequisiti"
    [Stringhe](11-stringhe.md) · [Il ciclo for e gli algoritmi con i cicli](16-ciclo-for-e-algoritmi-con-cicli.md)

---

## 1. Che cos'è una lista

Una **lista** è una sequenza ordinata di valori, gli **elementi**. Si scrive fra parentesi quadre, con gli elementi separati da virgole:

```python
temperature = [18.5, 21.0, 19.2, 23.4, 22.1]
nomi = ["Ada", "Alan", "Grace"]
vuota = []
```

Come in una stringa, ogni elemento ha un **indice**, a partire da 0:

```text
 indice:     0      1      2      3      4
          ┌──────┬──────┬──────┬──────┬──────┐
          │ 18.5 │ 21.0 │ 19.2 │ 23.4 │ 22.1 │
          └──────┴──────┴──────┴──────┴──────┘
```

```python
print(temperature[0])     # 18.5
print(temperature[3])     # 23.4
print(temperature[-1])    # 22.1: gli indici negativi contano dalla fine
print(len(temperature))   # 5
print(temperature)        # [18.5, 21.0, 19.2, 23.4, 22.1]
```

### 1.1 Liste e stringhe

Le liste si comportano in molte cose come le stringhe: indici da 0 a `len - 1`, indici negativi, slice, `len`, `in`, il ciclo `for`. Le differenze importanti sono due.

| | stringa | lista |
| --- | --- | --- |
| elementi | solo caratteri | valori di qualsiasi tipo |
| si può modificare? | no (immutabile) | **sì** (mutabile) |

Una lista può contenere numeri, stringhe, booleani, altre liste, anche mescolati. Di solito però conviene che gli elementi siano tutti dello stesso tipo e rappresentino la stessa cosa (tutte temperature, tutti nomi): così ogni elemento si tratta allo stesso modo in un ciclo.

### 1.2 Modificare un elemento

L'operatore `[]` si usa anche a sinistra di un'assegnazione:

```python
temperature[2] = 19.8       # sostituisce il terzo elemento
temperature[-1] += 0.5      # 22.1 diventa 22.6
```

Con una stringa la stessa operazione sarebbe un errore.

### 1.3 Indici validi

Gli indici validi vanno da `0` a `len(lista) - 1`. Fuori da questo intervallo:

```python
print(temperature[5])       # IndexError: list index out of range
```

Le parentesi quadre hanno due usi da non confondere: `[18.5, 21.0]` **crea** una lista; `temperature[4]` **accede** a un elemento.

---

## 2. Scorrere una lista

Ci sono tre modi, che si scelgono in base a che cosa serve dentro il ciclo.

**Solo i valori**: il `for` sugli elementi. È la forma più semplice.

```python
for t in temperature:
    print(t)
```

**Gli indici**: il `for` su `range(len(...))`. Serve quando bisogna modificare gli elementi o guardare gli elementi vicini.

```python
for i in range(len(temperature)):
    temperature[i] = temperature[i] + 273.15     # in kelvin
```

!!! warning "Attenzione"
    Il `for` sui valori **non** permette di modificare la lista: `for t in temperature: t = t + 273.15` cambia la variabile `t`, non gli elementi.

**Indici e valori insieme**: `enumerate` ([capitolo 16](16-ciclo-for-e-algoritmi-con-cicli.md)).

```python
for i, nome in enumerate(nomi):
    print(f"{i + 1}. {nome}")
```

---

## 3. Riferimenti

Una variabile non **contiene** la lista: contiene un **riferimento** alla lista, cioè l'indicazione di dove si trova in memoria.

```python
voti = [28, 24, 30]
altri = voti            # copia il riferimento, non la lista
altri[0] = 18
print(voti)             # [18, 24, 30]: la lista è una sola!
```

```text
  voti  ──┐
          ├──►  [ 18 | 24 | 30 ]
  altri ──┘
```

Dopo `altri = voti` le due variabili sono **alias**: due nomi per la stessa lista. Una modifica fatta attraverso uno dei due nomi si vede anche dall'altro.

Per avere una lista **indipendente** bisogna copiarla esplicitamente:

```python
copia = list(voti)      # oppure voti[:]  oppure voti.copy()
copia[0] = 30
print(voti)             # [18, 24, 30]: l'originale non cambia
```

!!! tip "Da ricordare"
    `b = a` non copia una lista: crea un secondo nome per la stessa lista. Per copiarla si usa `list(a)`, `a[:]` o `a.copy()`.

Con numeri e stringhe la differenza non si nota, perché non si possono modificare: «cambiarli» significa sempre assegnare un valore nuovo alla variabile. Con le liste, che sono mutabili, conta. Le conseguenze per le funzioni sono nel [capitolo 21](21-algoritmi-sulle-liste.md); le copie di liste che contengono altre liste nel [capitolo 23](23-tabelle.md).

---

## 4. Operazioni sulle liste

### 4.1 Aggiungere elementi

```python
spesa = ["pane", "latte"]
spesa.append("uova")           # in fondo: ['pane', 'latte', 'uova']
spesa.insert(1, "caffè")       # in posizione 1: ['pane', 'caffè', 'latte', 'uova']
```

`append` aggiunge in fondo; `insert(i, x)` inserisce `x` in posizione `i`, spostando avanti gli elementi successivi. Con `i` uguale a `len(lista)` equivale ad `append`.

Un uso tipico è costruire una lista partendo da una lista vuota:

```python
quadrati = []
for k in range(1, 6):
    quadrati.append(k * k)
print(quadrati)                # [1, 4, 9, 16, 25]
```

### 4.2 Cercare

```python
print("latte" in spesa)        # True
print("burro" not in spesa)    # True
print(spesa.index("latte"))    # 2: la posizione della prima occorrenza
print(spesa.count("pane"))     # 1: quante volte compare
```

!!! warning "Attenzione"
    `index` provoca un `ValueError` se l'elemento non c'è. Prima di chiamarlo si controlla con `in`:
    ```python
    if "burro" in spesa:
        pos = spesa.index("burro")
    ```

### 4.3 Togliere elementi

```python
spesa = ["pane", "caffè", "latte", "uova"]
ultimo = spesa.pop()           # toglie e restituisce l'ultimo: "uova"
primo = spesa.pop(0)           # toglie e restituisce quello in posizione 0: "pane"
spesa.remove("latte")          # toglie la prima occorrenza di un valore
print(spesa)                   # ['caffè']
```

- `pop(i)` toglie per **posizione** e restituisce l'elemento; senza argomento toglie l'ultimo.
- `remove(x)` toglie per **valore** (la prima occorrenza) e non restituisce nulla; dà `ValueError` se `x` non c'è.

In entrambi i casi gli elementi successivi scalano indietro di una posizione per riempire il vuoto.

### 4.4 Concatenare e ripetere

```python
a = [1, 2]
b = [3, 4]
print(a + b)          # [1, 2, 3, 4]: una nuova lista
print([0] * 5)        # [0, 0, 0, 0, 0]
a.extend(b)           # aggiunge in fondo ad a gli elementi di b
print(a)              # [1, 2, 3, 4]
```

!!! warning "Attenzione"
    `append` aggiunge **un** elemento, `extend` aggiunge **tutti gli elementi** di un'altra lista:
    ```python
    x = [1, 2]
    x.append([3, 4])     # [1, 2, [3, 4]]: tre elementi, l'ultimo è una lista
    y = [1, 2]
    y.extend([3, 4])     # [1, 2, 3, 4]: quattro elementi
    ```

### 4.5 Confrontare

`==` è vero se le due liste hanno la stessa lunghezza e gli stessi elementi nello stesso ordine. `<` e `>` confrontano in ordine lessicografico, elemento per elemento, come per le stringhe: `[1, 2, 9] < [1, 3]` è vero perché al secondo elemento 2 < 3. Gli elementi devono essere confrontabili fra loro: `[1, "a"] < [1, 2]` è un `TypeError`.

### 4.6 Somma, massimo, minimo

Per liste di numeri:

```python
voti = [27, 24, 30, 18]
print(sum(voti), max(voti), min(voti))     # 99 30 18
print(sum(voti) / len(voti))               # 24.75
```

`max` e `min` funzionano anche con le stringhe (in ordine lessicografico). Su una lista vuota danno errore; `sum` di una lista vuota vale 0.

### 4.7 Ordinare

```python
numeri = [5, 2, 9, 1]
ordinata = sorted(numeri)        # nuova lista ordinata; numeri non cambia
numeri.sort()                    # ordina numeri sul posto, non restituisce nulla
numeri.sort(reverse=True)        # in ordine decrescente: [9, 5, 2, 1]
```

`sorted(lista)` è una **funzione** che restituisce una nuova lista e lascia intatta l'originale; `lista.sort()` è un **metodo** che modifica la lista e restituisce `None`. Entrambe accettano `reverse=True`.

!!! warning "Attenzione"
    `numeri = numeri.sort()` è un errore frequente: `sort` restituisce `None`, e la lista va persa. Si scrive `numeri.sort()` da solo, oppure `numeri = sorted(numeri)`.

Le stringhe si ordinano per code point: le maiuscole prima delle minuscole. Per un ordine indipendente dalle maiuscole si usa `sorted(nomi, key=str.lower)`: l'argomento `key` indica una funzione che calcola, per ogni elemento, il valore su cui ordinare ([capitolo 28](28-scegliere-il-contenitore.md)).

---

## 5. Porzioni

Le slice funzionano come per le stringhe e restituiscono una **nuova** lista:

```python
t = [18.5, 21.0, 19.2, 23.4, 22.1]
print(t[1:3])      # [21.0, 19.2]
print(t[:2])       # i primi due
print(t[-2:])      # gli ultimi due
print(t[::-1])     # la lista rovesciata (una copia)
```

A differenza delle stringhe, a una slice si può anche **assegnare**, sostituendo un tratto della lista con un'altra lista, anche di lunghezza diversa:

```python
w = [1, 2, 3, 4, 5]
w[1:3] = ["a", "b", "c"]     # [1, 'a', 'b', 'c', 4, 5]
w[1:4] = []                  # [1, 4, 5]: tratto cancellato
```

---

## 6. Riepilogo

| operazione | effetto |
| --- | --- |
| `[]`, `[a, b, c]`, `list(contenitore)` | crea una lista (vuota, con elementi dati, da un altro contenitore) |
| `lista[i]`, `lista[i] = x` | legge, sostituisce l'elemento in posizione `i` |
| `len(lista)` | numero di elementi |
| `x in lista`, `x not in lista` | appartenenza |
| `lista + altra`, `lista * n` | concatenazione, ripetizione (nuova lista) |
| `lista[a:b]`, `lista[a:b] = altra` | porzione, sostituzione di una porzione |
| `sum`, `max`, `min`, `sorted` | funzioni su liste |
| `lista.append(x)` | aggiunge in fondo |
| `lista.insert(i, x)` | inserisce in posizione `i` |
| `lista.extend(altra)` | aggiunge in fondo tutti gli elementi di `altra` |
| `lista.pop()`, `lista.pop(i)` | toglie e restituisce l'ultimo, quello in posizione `i` |
| `lista.remove(x)` | toglie la prima occorrenza di `x` |
| `lista.index(x)`, `lista.count(x)` | posizione della prima occorrenza, numero di occorrenze |
| `lista.sort()`, `lista.reverse()` | ordina, rovescia sul posto |
| `lista.copy()` | copia |

---

## Esercizi

1. Con `x = [3, 8, 1, 6]`, scrivere il contenuto di `x` dopo ciascuna istruzione, eseguite in sequenza: `x.append(4)`, `x.insert(0, 9)`, `x.pop()`, `x.remove(8)`, `x[1] = x[1] * 10`, `x.sort()`.

    ??? question "Soluzione"
        `[3, 8, 1, 6, 4]` → `[9, 3, 8, 1, 6, 4]` → `[9, 3, 8, 1, 6]` → `[9, 3, 1, 6]` → `[9, 30, 1, 6]` → `[1, 6, 9, 30]`.

2. Che cosa stampa? Spiegare.

    ```python
    a = [1, 2, 3]
    b = a
    c = a[:]
    b.append(4)
    c.append(5)
    print(a, b, c)
    ```

    ??? question "Soluzione"
        `[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3, 5]`. `b` è un alias di `a`, quindi l'`append` su `b` si vede in `a`; `c` è una copia indipendente.

3. Scrivere un programma che legga 7 temperature e le memorizzi in una lista, poi stampi le temperature superiori alla media.

    ??? question "Soluzione"
        ```python
        temperature = []
        for g in range(7):
            temperature.append(float(input(f"Giorno {g + 1}: ")))
        media = sum(temperature) / len(temperature)
        for t in temperature:
            if t > media:
                print(t)
        ```
        Senza la lista non si potrebbe: la media si conosce solo dopo aver letto tutti i valori, e a quel punto bisogna poterli riguardare.

4. Che cosa c'è di sbagliato? Correggere.

    ```python
    prezzi = [3.5, 1.2, 8.0]
    for p in prezzi:
        p = p * 1.1
    print(prezzi)
    ```

    ??? question "Soluzione"
        Il ciclo modifica la variabile `p`, non gli elementi: la lista resta uguale. Si usa il ciclo sugli indici:
        ```python
        for i in range(len(prezzi)):
            prezzi[i] = prezzi[i] * 1.1
        ```

5. Data la lista `n = [4, 9, 2, 7, 5]`, scrivere le espressioni che danno: i tre elementi centrali; la lista senza il primo e l'ultimo; gli elementi in posizione pari; la lista ordinata in modo decrescente senza modificare `n`.

    ??? question "Soluzione"
        `n[1:4]` → `[9, 2, 7]`; `n[1:-1]` → stesso risultato; `n[::2]` → `[4, 2, 5]`; `sorted(n, reverse=True)` → `[9, 7, 5, 4, 2]`.

6. Perché questo programma stampa `None`?

    ```python
    nomi = ["Zoe", "Bea", "Leo"]
    nomi = nomi.sort()
    print(nomi)
    ```

    ??? question "Soluzione"
        `sort` ordina la lista sul posto e restituisce `None`, che viene assegnato a `nomi`. Va scritto `nomi.sort()` senza assegnazione, oppure `nomi = sorted(nomi)`.

---

!!! note "Vedi anche"
    [Algoritmi sulle liste](21-algoritmi-sulle-liste.md) — ricerche, rimozioni, scambi e liste passate alle funzioni.
