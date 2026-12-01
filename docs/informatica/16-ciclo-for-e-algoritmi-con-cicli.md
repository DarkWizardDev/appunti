# Il ciclo for e gli algoritmi con i cicli

Il ciclo `for` ripete un blocco **per ogni elemento** di una sequenza: ogni carattere di una stringa, ogni numero di un intervallo, ogni elemento di una lista. Questo capitolo lo presenta insieme alla funzione `range`, poi raccoglie gli schemi di ciclo che si usano di continuo (somme, conteggi, massimi, ricerche), i cicli annidati e l'elaborazione delle stringhe carattere per carattere.

!!! note "Prerequisiti"
    [Il ciclo while](15-ciclo-while.md) · [Stringhe](11-stringhe.md)

---

## 1. Il ciclo `for`

```python
for lettera in "nave":
    print(lettera)
```

```text
n
a
v
e
```

!!! tip "Da ricordare"
    ```text
    for variabile in contenitore:
        istruzioni del corpo
    ```
    Il corpo viene eseguito una volta per ogni elemento del contenitore; a ogni iterazione la variabile assume il valore dell'elemento successivo, nell'ordine.

Un **contenitore** è un oggetto che contiene più elementi: le stringhe (che contengono caratteri), gli intervalli di numeri (`range`, §2), le liste, i file e gli altri contenitori dei capitoli successivi.

Il `for` non ha bisogno di una condizione, di un contatore da inizializzare o da aggiornare: se ne occupa lui. Questo elimina alla radice i cicli infiniti e molti errori di uno.

Confronto con il `while` equivalente:

```python
parola = "nave"

i = 0
while i < len(parola):          # versione con while: si gestisce l'indice a mano
    print(parola[i])
    i = i + 1

for lettera in parola:          # versione con for: più corta e più sicura
    print(lettera)
```

Nel `while` la variabile `i` contiene gli **indici** 0, 1, 2, 3; nel `for` la variabile `lettera` contiene direttamente i **caratteri**.

---

## 2. La funzione `range`

`range` produce una sequenza di interi consecutivi. È il modo di scrivere con il `for` un ciclo controllato da un contatore.

| chiamata | valori | note |
| --- | --- | --- |
| `range(5)` | 0, 1, 2, 3, 4 | da 0 a 5 escluso: 5 valori |
| `range(2, 7)` | 2, 3, 4, 5, 6 | da 2 incluso a 7 escluso |
| `range(0, 20, 5)` | 0, 5, 10, 15 | il terzo argomento è il passo |
| `range(10, 0, -3)` | 10, 7, 4, 1 | con un passo negativo si conta all'indietro |
| `range(5, 5)` | nessuno | intervallo vuoto: il corpo non viene eseguito |

```python
for i in range(1, 6):
    print(i, i ** 2)
```

!!! tip "Da ricordare"
    `range(a, b)` va da `a` **incluso** a `b` **escluso** e contiene `b - a` valori. Per andare da 1 a `n` compreso si scrive `range(1, n + 1)`.

I limiti **asimmetrici** (inizio incluso, fine esclusa) sembrano strani all'inizio, ma semplificano i conti: `range(a, b)` ha esattamente `b - a` elementi, e `range(0, len(s))` percorre esattamente gli indici validi di `s`. Un ciclo con limiti simmetrici, come `while i <= b`, si esegue invece `b - a + 1` volte, ed è lì che si sbaglia di uno.

### 2.1 Esempio: una tabella di conversione

```python
KM_PER_MIGLIO = 1.609344

print(" km     miglia")
for km in range(10, 51, 10):
    print(f"{km:3d} {km / KM_PER_MIGLIO:10.2f}")
```

```text
 km     miglia
 10       6.21
 20      12.43
 30      18.64
 40      24.85
 50      31.07
```

### 2.2 Indice e valore insieme: `enumerate`

A volte servono sia l'elemento sia la sua posizione. La funzione `enumerate` produce, per ogni elemento, la coppia (indice, elemento):

```python
for i, lettera in enumerate("nave"):
    print(i, lettera)
```

```text
0 n
1 a
2 v
3 e
```

Le alternative sono meno comode: un `while` con l'indice gestito a mano, oppure un `for` sugli indici (`for i in range(len(parola))`) che poi legge `parola[i]`. Le coppie prodotte da `enumerate` sono **tuple** ([capitolo 22](22-tuple-e-comprehension.md)).

---

## 3. Algoritmi di base con i cicli

Gli schemi che seguono ricorrono in quasi tutti i programmi. Sono scritti per valori letti da tastiera, ma funzionano identici per i caratteri di una stringa, gli elementi di una lista o le righe di un file.

### 3.1 Somma e media

Un **accumulatore** parte da 0 e a ogni passo si aggiunge il valore corrente.

```python
n = int(input("Quanti valori? "))
totale = 0.0
for i in range(n):
    x = float(input(f"Valore {i + 1}: "))
    totale = totale + x

if n > 0:
    print(f"Media: {totale / n:.2f}")
```

Come sempre, la media si calcola solo se c'è almeno un valore.

### 3.2 Contare

Un **contatore** parte da 0 e aumenta di 1 ogni volta che un elemento soddisfa una condizione.

```python
frase = "Il treno 4 parte alle 17:45"
cifre = 0
for c in frase:
    if c.isdigit():
        cifre = cifre + 1
print(cifre)    # 5
```

### 3.3 Trovare la prima corrispondenza

Si scorre finché non si trova ciò che si cerca. Con un `while` e una variabile booleana ci si ferma al primo risultato:

```python
frase = "Ci vediamo alle 9 o alle 10"
trovato = False
posizione = 0
while not trovato and posizione < len(frase):
    if frase[posizione].isdigit():
        trovato = True
    else:
        posizione = posizione + 1

if trovato:
    print("Prima cifra in posizione", posizione)    # 16
else:
    print("Nessuna cifra")
```

La condizione `posizione < len(frase)` evita di uscire dalla stringa se la cifra non c'è. Con un `for` e un `break` si ottiene lo stesso risultato.

Lo stesso schema serve a **chiedere un dato finché non è valido** ([capitolo 15](15-ciclo-while.md), §5.4).

### 3.4 Massimo e minimo

Si tiene il valore migliore trovato finora e lo si sostituisce quando ne arriva uno migliore. Il valore iniziale è il **primo** elemento, non zero: con valori tutti negativi, un massimo inizializzato a 0 resterebbe 0, un valore che non c'è.

```python
riga = input("Temperatura (Invio per finire): ")
if riga != "":
    massima = float(riga)
    minima = massima
    riga = input("Temperatura (Invio per finire): ")
    while riga != "":
        t = float(riga)
        if t > massima:
            massima = t
        if t < minima:
            minima = t
        riga = input("Temperatura (Invio per finire): ")
    print("Massima:", massima, "minima:", minima)
```

### 3.5 Confrontare valori consecutivi

Per confrontare ogni valore con il precedente bisogna **ricordarsi** il precedente in una variabile. Contare in quanti giorni la temperatura è salita rispetto al giorno prima:

```python
n = int(input("Quanti giorni? "))
precedente = float(input("Giorno 1: "))
aumenti = 0
for giorno in range(2, n + 1):
    attuale = float(input(f"Giorno {giorno}: "))
    if attuale > precedente:
        aumenti = aumenti + 1
    precedente = attuale          # il valore di oggi è il "precedente" di domani
print("Giorni in aumento:", aumenti)
```

Con 12, 14, 13, 15, 15, 17 il risultato è 3 (14 > 12, 15 > 13, 17 > 15).

---

## 4. Cicli annidati

Il corpo di un ciclo può contenere un altro ciclo. Per ogni iterazione del ciclo **esterno**, il ciclo **interno** viene eseguito per intero. Lo schema tipico è una tabella: il ciclo esterno scorre le righe, quello interno le colonne.

```python
for riga in range(3):
    for colonna in range(4):
        print(f"({riga},{colonna})", end=" ")
    print()
```

```text
(0,0) (0,1) (0,2) (0,3)
(1,0) (1,1) (1,2) (1,3)
(2,0) (2,1) (2,2) (2,3)
```

L'argomento `end=" "` di `print` sostituisce l'a capo finale con uno spazio, così i valori della stessa riga restano sulla stessa riga; il `print()` vuoto, nel ciclo esterno, va a capo a fine riga. (Analogamente, `sep` cambia il separatore fra gli argomenti: `print(1, 2, 3, sep="-")` stampa `1-2-3`.)

Il corpo interno è stato eseguito $3 \times 4 = 12$ volte.

### 4.1 Il ciclo interno può dipendere da quello esterno

```python
for riga in range(1, 5):
    for k in range(riga):
        print("*", end="")
    print()
```

```text
*
**
***
****
```

Alla riga 1 il ciclo interno fa 1 iterazione, alla riga 2 ne fa 2, e così via. (Per questo esempio basterebbe `print("*" * riga)`; il ciclo annidato diventa necessario quando ogni elemento della riga va calcolato.)

### 4.2 Esempio: il giro più veloce

**Problema.** In un allenamento ogni atleta corre lo stesso numero di giri di pista. Per ogni atleta si leggono i tempi dei giri e si stampa il giro più veloce. Non si sa quanti atleti ci sono: dopo ciascuno si chiede se ce n'è un altro.

**Analisi.**

- Per **un** atleta: un ciclo con un numero noto di iterazioni (i giri), che cerca il minimo: un `for`.
- Per **tutti** gli atleti: si ripete il blocco precedente finché l'utente risponde sì; non si sa quante volte: un `while`.
- Il `for` va quindi **dentro** il `while`.

```python
giri = int(input("Quanti giri per atleta? "))

altro = "s"
while altro == "s":
    nome = input("Atleta: ")
    migliore = float(input("Giro 1 (s): "))
    giro_migliore = 1
    for g in range(2, giri + 1):
        tempo = float(input(f"Giro {g} (s): "))
        if tempo < migliore:
            migliore = tempo
            giro_migliore = g
    print(f"{nome}: giro più veloce il {giro_migliore}°, {migliore:.2f} s")
    altro = input("Un altro atleta (s/n)? ").strip().lower()
```

Le variabili del singolo atleta (`migliore`, `giro_migliore`) vengono reinizializzate **dentro** il `while`, all'inizio di ogni atleta: se fossero inizializzate prima del `while`, il secondo atleta partirebbe dal tempo migliore del primo.

---

## 5. Elaborare stringhe

Molti problemi sulle stringhe si risolvono con un `for` sui caratteri e gli schemi del §3.

**Costruire una nuova stringa.** Le stringhe sono immutabili ([capitolo 11](11-stringhe.md)): per «modificarne» una si costruisce un risultato nuovo, partendo dalla stringa vuota e concatenando.

```python
# Toglie gli spazi e le cifre da una frase
frase = "Ci vediamo alle 9 o alle 10"
risultato = ""
for c in frase:
    if c != " " and not c.isdigit():
        risultato = risultato + c
print(risultato)    # Civediamoalleoalle
```

**Controllare che tutti i caratteri vadano bene.** Si parte dall'ipotesi che vadano tutti bene e la si smentisce al primo carattere sbagliato:

```python
codice = input("Codice (solo lettere maiuscole e cifre): ")
valido = len(codice) > 0
for c in codice:
    if not (c.isupper() or c.isdigit()):
        valido = False
print("Valido" if valido else "Non valido")
```

**Confrontare caratteri vicini.** Con gli indici si accede anche al carattere successivo: attenzione a fermarsi al penultimo.

```python
parola = "cappello"
doppie = 0
for i in range(len(parola) - 1):
    if parola[i] == parola[i + 1]:
        doppie = doppie + 1
print("Doppie:", doppie)    # 2 (pp, ll)
```

---

## Esercizi

1. Quali valori produce ciascun `range`? `range(4)`, `range(3, 8)`, `range(1, 10, 4)`, `range(5, 0, -1)`, `range(0, -6, -2)`, `range(3, 1)`.

    ??? question "Soluzione"
        0 1 2 3; 3 4 5 6 7; 1 5 9; 5 4 3 2 1; 0 −2 −4; nessun valore.

2. Scrivere un ciclo che calcoli il fattoriale $n! = 1 \cdot 2 \cdots n$ per un `n` letto da tastiera.

    ??? question "Soluzione"
        ```python
        n = int(input("n: "))
        fatt = 1
        for k in range(2, n + 1):
            fatt = fatt * k
        print(fatt)
        ```
        Funziona anche per $n = 0$ e $n = 1$ (il ciclo non parte e il risultato è 1). In Python non c'è overflow: `100!` si calcola senza problemi.

3. Scrivere un programma che conti le vocali di una frase, maiuscole comprese.

    ??? question "Soluzione"
        ```python
        frase = input("Frase: ")
        vocali = 0
        for c in frase.lower():
            if c in "aeiou":
                vocali = vocali + 1
        print(vocali)
        ```

4. Stampare questa figura con due cicli annidati, per un numero di righe `n` letto da tastiera (qui `n = 4`):

    ```text
    1
    1 2
    1 2 3
    1 2 3 4
    ```

    ??? question "Soluzione"
        ```python
        n = int(input("Righe: "))
        for riga in range(1, n + 1):
            for k in range(1, riga + 1):
                print(k, end=" ")
            print()
        ```

5. Scrivere un programma che legga una stringa e stampi la stringa con le lettere in posizione pari in maiuscolo e quelle in posizione dispari in minuscolo (`"tastiera"` → `"TaStIeRa"`).

    ??? question "Soluzione"
        ```python
        s = input("Parola: ")
        risultato = ""
        for i, c in enumerate(s):
            if i % 2 == 0:
                risultato = risultato + c.upper()
            else:
                risultato = risultato + c.lower()
        print(risultato)
        ```

6. Un numero è **perfetto** se è uguale alla somma dei suoi divisori minori di sé ($28 = 1 + 2 + 4 + 7 + 14$). Scrivere un programma che stampi i numeri perfetti minori di 10 000.

    ??? question "Soluzione"
        ```python
        for n in range(2, 10000):
            somma = 0
            for d in range(1, n // 2 + 1):
                if n % d == 0:
                    somma = somma + d
            if somma == n:
                print(n)
        ```
        Stampa 6, 28, 496, 8128. Il ciclo interno si ferma a $n/2$ perché nessun divisore proprio è più grande.

7. Scrivere un programma che legga una sequenza di numeri interi, terminata dalla riga vuota, e stampi la lunghezza del tratto più lungo di numeri uguali consecutivi (con 3, 3, 5, 5, 5, 2 il risultato è 3).

    ??? question "Soluzione"
        ```python
        riga = input("Numero: ")
        if riga != "":
            precedente = int(riga)
            corrente = 1
            massimo = 1
            riga = input("Numero: ")
            while riga != "":
                x = int(riga)
                if x == precedente:
                    corrente = corrente + 1
                else:
                    corrente = 1
                if corrente > massimo:
                    massimo = corrente
                precedente = x
                riga = input("Numero: ")
            print("Tratto più lungo:", massimo)
        ```

---

!!! note "Vedi anche"
    [Numeri casuali e simulazioni](17-numeri-casuali-e-simulazioni.md) — usare i cicli per simulare migliaia di esperimenti.
