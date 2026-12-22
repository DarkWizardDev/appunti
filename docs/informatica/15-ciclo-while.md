# Il ciclo while

Un ciclo ripete lo stesso blocco di istruzioni più volte. È ciò che rende un calcolatore utile: fare mille volte la stessa operazione senza stancarsi. Questo capitolo presenta il ciclo `while`, i due modi tipici di controllarlo (con un contatore o con un evento), gli errori più frequenti, le istruzioni `break` e `continue`, e la lettura di una sequenza di dati che termina con un valore speciale.

!!! note "Prerequisiti"
    [L'istruzione if](13-istruzione-if.md) · [Condizioni booleane e validazione](14-condizioni-booleane-e-validazione.md)

---

## 1. L'istruzione `while`

**Problema.** Una tazza di tè a 90 °C si raffredda in una stanza a 20 °C. Ogni minuto, la differenza fra la temperatura del tè e quella della stanza si riduce del 10 %. Dopo quanti minuti si può bere, cioè scende sotto i 50 °C?

Non sappiamo in anticipo quanti passi servono: bisogna ripetere il calcolo «finché» la temperatura è ancora troppo alta.

```python
AMBIENTE = 20.0
SOGLIA = 50.0

temperatura = 90.0
minuti = 0

while temperatura >= SOGLIA:
    minuti = minuti + 1
    temperatura = AMBIENTE + (temperatura - AMBIENTE) * 0.9

print(f"Si beve dopo {minuti} minuti, a {temperatura:.1f} °C")
```

```text
Si beve dopo 9 minuti, a 47.1 °C
```

!!! tip "Da ricordare"
    ```text
    while condizione:
        istruzioni del corpo
    ```

    1. Si valuta la condizione.
    2. Se è vera, si esegue il **corpo** (il blocco indentato) e si torna al punto 1.
    3. Se è falsa, il ciclo termina e si prosegue con l'istruzione dopo il blocco.

```mermaid
flowchart TD
    A["minuti ← 0<br/>temperatura ← 90"] --> B{"temperatura ≥ 50?"}
    B -- vero --> C["minuti ← minuti + 1<br/>aggiorna temperatura"]
    C --> B
    B -- falso --> D[/Stampa minuti/]
```

Ogni esecuzione del corpo si chiama **iterazione**. La condizione si controlla **prima** di ogni iterazione: se è falsa già all'inizio, il corpo non viene eseguito nemmeno una volta.

### 1.1 Come si scrive un ciclo

Ogni ciclo ha quattro ingredienti; conviene individuarli prima di scrivere il codice.

1. **Inizializzazione**: le variabili usate nella condizione devono avere un valore **prima** del ciclo (`temperatura = 90.0`, `minuti = 0`).
2. **Condizione**: quando si deve continuare? (`temperatura >= SOGLIA`)
3. **Corpo**: che cosa si fa a ogni passo?
4. **Aggiornamento**: il corpo deve cambiare qualcosa che prima o poi renderà falsa la condizione.

Le variabili che servono **dopo** il ciclo (come `minuti`) vanno create fuori dal ciclo, prima. Una variabile assegnata solo dentro il corpo riceve un valore nuovo a ogni iterazione, e se il ciclo non parte nemmeno una volta non esiste affatto.

### 1.2 Due tipi di ciclo

- **Controllato da un contatore**: si sa quante volte ripetere.

    ```python
    i = 1                  # inizializza il contatore
    while i <= 5:          # controlla il contatore
        print(i, i * i)
        i = i + 1          # aggiorna il contatore
    ```

    Per questo caso il ciclo `for` è più comodo ([capitolo 16](16-ciclo-for-e-algoritmi-con-cicli.md)).

- **Controllato da un evento**: si ripete finché non succede qualcosa, senza sapere in anticipo quando. Il tè che si raffredda è di questo tipo.

---

## 2. Tracciare un ciclo a mano

Per capire che cosa fa un ciclo lo si esegue a mano, con una tabella delle variabili: una riga per ogni iterazione.

Che cosa fa questo programma?

```python
n = 4071
rovesciato = 0
while n > 0:
    cifra = n % 10
    rovesciato = rovesciato * 10 + cifra
    n = n // 10
print(rovesciato)
```

| | `n` | `cifra` | `rovesciato` | `n > 0`? |
| --- | --- | --- | --- | --- |
| inizio | 4071 | | 0 | vero |
| 1ª iterazione | 407 | 1 | 1 | vero |
| 2ª iterazione | 40 | 7 | 17 | vero |
| 3ª iterazione | 4 | 0 | 170 | vero |
| 4ª iterazione | 0 | 4 | 1704 | falso → fine |

Stampa `1704`: il ciclo **rovescia le cifre** del numero. `n % 10` stacca l'ultima cifra, `n // 10` la toglie da `n`, `rovesciato * 10 + cifra` la aggiunge in fondo al risultato.

Tracciare a mano è il modo più sicuro per capire codice scritto da altri e per trovare un errore nel proprio. Conviene farlo con un input piccolo e anche con un caso limite (qui: `n = 0`, per cui il ciclo non parte e il risultato è 0).

---

## 3. Errori frequenti

### 3.1 Il ciclo infinito

Se nessuna istruzione del corpo può rendere falsa la condizione, il ciclo non termina:

```python
minuti = 0
temperatura = 90.0
while temperatura >= 50:
    minuti = minuti + 1     # manca l'aggiornamento della temperatura!
```

Il programma sembra bloccato e non stampa nulla. Si ferma dall'IDE (pulsante di stop) o dal terminale con la combinazione di tasti Ctrl+C. Le cause tipiche sono un aggiornamento dimenticato, un aggiornamento nella direzione sbagliata (`i = i - 1` al posto di `i = i + 1`), o una condizione che non può più diventare falsa (come `x != 1.0` con i float, [capitolo 4](04-numeri-reali-in-virgola-mobile.md)).

### 3.2 La condizione rovesciata

La condizione di un `while` dice quando **continuare**, non quando fermarsi. Per far crescere un saldo fino a un obiettivo si scrive `while saldo < OBIETTIVO:`. Scrivere `while saldo >= OBIETTIVO:` (pensando a «quando fermarsi») fa sì che il ciclo non parta nemmeno.

### 3.3 Uno di troppo, uno di meno

Gli errori **off by one** (sbagliare di uno) sono i più frequenti: il ciclo fa un'iterazione in più o in meno del dovuto. Per ripetere 5 volte ci sono due scritture corrette:

```python
i = 0
while i < 5:       # i vale 0, 1, 2, 3, 4: cinque volte
    ...
    i = i + 1

i = 1
while i <= 5:      # i vale 1, 2, 3, 4, 5: cinque volte
    ...
    i = i + 1
```

Mescolarle (partire da 0 e usare `<=`, o da 1 e usare `<`) dà 6 o 4 iterazioni. In informatica si conta di solito **da 0 con il `<`**: è la stessa convenzione degli indici delle stringhe. Nel dubbio, si traccia il ciclo a mano con un numero piccolo.

---

## 4. Uscire prima: `break` e `continue`

- `break` termina **subito** il ciclo, saltando il resto del corpo e le iterazioni successive; il programma riprende dopo il ciclo.
- `continue` salta il resto del corpo e passa **all'iterazione successiva** (ricontrollando la condizione).

```python
# Cerca il primo multiplo di 7 maggiore di 100 che finisce per 3
n = 101
while True:
    if n % 7 == 0 and n % 10 == 3:
        break
    n = n + 1
print(n)    # 133
```

`while True` è un ciclo che, da solo, non finirebbe mai: l'uscita è affidata al `break`. È una forma comune quando la condizione di uscita si scopre solo a metà del corpo.

```python
# Somma solo i numeri positivi fra quelli inseriti
somma = 0
conteggio = 0
while conteggio < 5:
    conteggio = conteggio + 1
    x = float(input("Valore: "))
    if x <= 0:
        continue        # ignora e passa al prossimo
    somma = somma + x
print("Somma dei positivi:", somma)
```

!!! warning "Attenzione"
    `break` e `continue` sono comodi ma rendono più difficile seguire il flusso del ciclo, perché le uscite non sono più tutte nella condizione. Vanno usati con misura: spesso una condizione ben scritta o una variabile booleana (§5.3) sono più chiare.

### 4.1 Condizioni miste

Non tutti i cicli dipendono da una sola cosa. Leggere al massimo 10 numeri, fermandosi prima se arriva uno 0:

```python
letti = 0
finito = False
while letti < 10 and not finito:
    x = int(input("Numero: "))
    if x == 0:
        finito = True
    else:
        letti = letti + 1
        print("Letto:", x)
```

---

## 5. Leggere una sequenza di dati

Spesso un programma deve leggere un numero imprecisato di valori. Si usa un **valore sentinella**: un valore speciale, che non può essere un dato vero, con cui l'utente segnala la fine. Per misure che sono sempre positive va bene un numero negativo; per testi, la riga vuota.

### 5.1 La media di una serie di valori

**Problema.** Leggere le durate (in minuti) di una serie di telefonate, terminate da un numero negativo, e stamparne la media.

```python
totale = 0.0
quante = 0

durata = float(input("Durata (negativa per finire): "))   # prima lettura
while durata >= 0:
    totale = totale + durata
    quante = quante + 1
    durata = float(input("Durata (negativa per finire): "))  # lettura seguente

if quante > 0:
    print(f"Media: {totale / quante:.1f} minuti su {quante} telefonate")
else:
    print("Nessuna durata inserita")
```

```text
Durata (negativa per finire): 4
Durata (negativa per finire): 12.5
Durata (negativa per finire): 3
Durata (negativa per finire): -1
Media: 6.5 minuti su 3 telefonate
```

Due dettagli importanti:

- la **prima lettura** avviene **prima** del ciclo, e la lettura successiva è l'**ultima** istruzione del corpo. Così la condizione controlla sempre l'ultimo valore letto, e la sentinella non viene mai sommata;
- prima di dividere si controlla che sia stato letto almeno un valore: altrimenti `totale / quante` sarebbe una divisione per zero.

!!! info "Approfondimento"
    Un'alternativa è dare alla variabile un valore iniziale qualsiasi diverso dalla sentinella (per esempio `durata = 0`), per entrare nel ciclo la prima volta, e fare la lettura all'inizio del corpo. Funziona, ma richiede di controllare la sentinella due volte (nella condizione e prima di sommare). La versione con la prima lettura fuori dal ciclo è più pulita.

### 5.2 Riga vuota come sentinella

Quando i dati sono testi, o quando qualunque numero è valido (anche i negativi), si usa la riga vuota: si legge la stringa e la si converte solo se non è vuota.

```python
somma = 0
riga = input("Numero (Invio per finire): ")
while riga != "":
    somma = somma + int(riga)
    riga = input("Numero (Invio per finire): ")
print("Somma:", somma)
```

### 5.3 Una variabile booleana per finire

Se la decisione di uscire si prende in mezzo al corpo, si può usare una variabile booleana come **segnale** (*flag*):

```python
somma = 0
finito = False
while not finito:
    riga = input("Numero (Invio per finire): ")
    if riga == "":
        finito = True
    else:
        somma = somma + int(riga)
print("Somma:", somma)
```

### 5.4 Chiedere finché il dato è valido

Il ciclo è anche il modo per ripetere una domanda finché la risposta non va bene ([capitolo 14](14-condizioni-booleane-e-validazione.md)):

```python
mese = int(input("Mese (1-12): "))
while mese < 1 or mese > 12:
    print("Valore non valido.")
    mese = int(input("Mese (1-12): "))
```

La condizione è la descrizione dei valori **sbagliati**: si continua a chiedere finché il valore è fuori intervallo.

---

## Esercizi

1. Quante volte viene eseguito il corpo di ciascun ciclo, e qual è il valore finale di `i`?

    ```python
    i = 0
    while i < 10:
        i = i + 3

    i = 10
    while i > 0:
        i = i // 2

    i = 5
    while i < 5:
        i = i + 1
    ```

    ??? question "Soluzione"
        Primo: `i` vale 0, 3, 6, 9, 12: quattro iterazioni, alla fine 12. Secondo: 10, 5, 2, 1, 0: quattro iterazioni, alla fine 0. Terzo: la condizione è falsa subito, zero iterazioni, `i` resta 5.

2. Scrivere un programma che stampi le potenze di 2 minori di 1000.

    ??? question "Soluzione"
        ```python
        p = 1
        while p < 1000:
            print(p)
            p = p * 2
        ```
        Stampa 1, 2, 4, …, 512.

3. Tracciare a mano il programma con `n = 36` e dire che cosa calcola in generale.

    ```python
    n = 36
    k = 0
    while n % 2 == 0:
        n = n // 2
        k = k + 1
    print(k, n)
    ```

    ??? question "Soluzione"
        | `n` | `k` |
        | --- | --- |
        | 36 | 0 |
        | 18 | 1 |
        | 9 | 2 |

        Stampa `2 9`: quante volte il numero si divide per 2 e la parte dispari che resta ($36 = 2^2 \cdot 9$). Attenzione: con `n = 0` il ciclo non termina, perché $0 \bmod 2 = 0$ e $0 \mathbin{//} 2 = 0$.

4. Un capitale di 2000 € viene investito al 3 % annuo composto. Scrivere un programma che stampi dopo quanti anni supera 3000 €.

    ??? question "Soluzione"
        ```python
        capitale = 2000.0
        anni = 0
        while capitale <= 3000:
            capitale = capitale * 1.03
            anni = anni + 1
        print(anni, round(capitale, 2))
        ```
        Risultato: 14 anni (3025,18 €).

5. Scrivere un programma che legga numeri interi fino alla riga vuota e stampi quanti erano pari e quanti dispari.

    ??? question "Soluzione"
        ```python
        pari = 0
        dispari = 0
        riga = input("Numero: ")
        while riga != "":
            if int(riga) % 2 == 0:
                pari = pari + 1
            else:
                dispari = dispari + 1
            riga = input("Numero: ")
        print("Pari:", pari, "Dispari:", dispari)
        ```

6. Il programma dovrebbe sommare i numeri da 1 a 100, ma non funziona. Perché?

    ```python
    i = 1
    somma = 0
    while i <= 100:
        somma = somma + i
    i = i + 1
    print(somma)
    ```

    ??? question "Soluzione"
        L'incremento `i = i + 1` non è indentato, quindi è fuori dal corpo: `i` resta 1 e il ciclo è infinito. Va indentato allo stesso livello di `somma = somma + i`. Il risultato corretto è 5050.

---

!!! note "Vedi anche"
    [Il ciclo for e gli algoritmi con i cicli](16-ciclo-for-e-algoritmi-con-cicli.md) — ripetere per ogni elemento di una sequenza, e gli schemi di ciclo che si usano sempre.
