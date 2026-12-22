# Condizioni booleane e validazione

Le decisioni reali dipendono quasi sempre da più condizioni insieme: «se il valore è fra 0 e 100», «se manca il nome oppure l'età». Questo capitolo introduce il tipo booleano e gli operatori `and`, `or` e `not`, le leggi di De Morgan, gli strumenti per analizzare il contenuto di una stringa e, come applicazione, il controllo dei dati inseriti dall'utente.

!!! note "Prerequisiti"
    [L'istruzione if](13-istruzione-if.md) · [Stringhe](11-stringhe.md)

---

## 1. Il tipo booleano

Il tipo `bool` ha due soli valori: `True` e `False`. Prende il nome da George Boole, che a metà Ottocento costruì un'algebra di enunciati che possono essere solo veri o falsi: la stessa logica su cui funzionano i circuiti dei calcolatori.

Un confronto produce un booleano, e un booleano si può conservare in una variabile:

```python
temperatura = 37.9
ha_febbre = temperatura >= 37.5      # True
if ha_febbre:
    print("Resta a casa.")
```

Le variabili booleane servono a **ricordare** una condizione e controllarla più avanti, e danno un nome a condizioni complicate, rendendo il codice più leggibile. Si scrive `if ha_febbre:`, non `if ha_febbre == True:`: il confronto con `True` è ridondante.

---

## 2. Gli operatori `and`, `or`, `not`

| `a` | `b` | `a and b` | `a or b` | `not a` |
| --- | --- | --- | --- | --- |
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |

!!! tip "Da ricordare"
    - `a and b` è vera solo se **entrambe** sono vere.
    - `a or b` è vera se **almeno una** è vera (anche entrambe).
    - `not a` è vera se `a` è falsa.

La precedenza è: prima `not`, poi `and`, poi `or`. Tutti e tre vengono dopo gli operatori aritmetici e di confronto, quindi `x > 0 and x < 10` non richiede parentesi. Quando si mescolano `and` e `or` conviene comunque aggiungerle.

### 2.1 Dentro o fuori da un intervallo

Il caso tipico di `and` è controllare che un valore stia **dentro** un intervallo:

```python
if voto >= 0 and voto <= 30:
    print("Voto valido")
```

Python permette anche la scrittura della matematica, $0 \le \text{voto} \le 30$:

```python
if 0 <= voto <= 30:
    print("Voto valido")
```

Il caso tipico di `or` è controllare che un valore sia **fuori** da un intervallo:

```python
if voto < 0 or voto > 30:
    print("Voto non valido")
```

```mermaid
flowchart LR
    subgraph AND["voto ≥ 0 and voto ≤ 30"]
        direction TB
        A1{"voto ≥ 0?"} -- vero --> A2{"voto ≤ 30?"}
        A2 -- vero --> AV["vero"]
        A1 -- falso --> AF["falso"]
        A2 -- falso --> AF
    end
    subgraph OR["voto < 0 or voto > 30"]
        direction TB
        O1{"voto < 0?"} -- vero --> OV["vero"]
        O1 -- falso --> O2{"voto > 30?"}
        O2 -- vero --> OV
        O2 -- falso --> OF["falso"]
    end
```

### 2.2 `not`

`not` inverte una condizione. Spesso però la condizione si legge meglio riscritta senza `not`:

```python
if not (eta < 18):     # funziona, ma è contorto
if eta >= 18:          # stessa cosa, più chiaro

if not (a == b):       # equivale a
if a != b:
```

### 2.3 Valutazione in cortocircuito

`and` e `or` valutano gli operandi **da sinistra a destra** e si fermano appena il risultato è deciso:

- in `a and b`, se `a` è falsa il risultato è falso comunque: `b` **non viene valutata**;
- in `a or b`, se `a` è vera il risultato è vero comunque: `b` **non viene valutata**.

Questo permette di mettere prima un controllo che rende sicura la seconda parte:

```python
if quantita != 0 and totale / quantita > 10:
    print("Prezzo medio alto")
```

Se `quantita` vale 0, la divisione non viene mai eseguita: niente `ZeroDivisionError`. Invertire l'ordine delle due condizioni farebbe fermare il programma.

```python
if len(codice) > 0 and codice[0] == "X":
    ...
```

Allo stesso modo, `codice[0]` viene letto solo se la stringa non è vuota.

### 2.4 Le leggi di De Morgan

Negare una condizione composta richiede attenzione. Le leggi di De Morgan dicono come farlo:

!!! tip "Da ricordare"
    $$
    \texttt{not (a and b)} \iff \texttt{(not a) or (not b)}
    $$

    $$
    \texttt{not (a or b)} \iff \texttt{(not a) and (not b)}
    $$

    Negando, `and` diventa `or` e viceversa, e ogni condizione si nega.

Esempio: la spedizione è gratuita se l'ordine è di almeno 49 € **e** la destinazione è in Italia. Quando si paga?

```python
gratuita = totale >= 49 and paese == "Italia"
# la negazione:
a_pagamento = totale < 49 or paese != "Italia"
```

Si paga se l'ordine è basso **oppure** se si spedisce all'estero (o entrambe le cose).

### 2.5 Errori comuni

!!! warning "Attenzione"
    - **Confondere `and` e `or`.** «Accetta i valori fra 1 e 10» è `x >= 1 and x <= 10`; scrivere `or` rende la condizione sempre vera. Non c'è una regola meccanica: va pensata, e verificata con un caso di prova per parte.
    - **Abbreviare come si parla.** `if x == 1 or 2:` non significa «se x è 1 o 2». Python la legge come `(x == 1) or 2`, e `2` da solo conta come vero: la condizione è **sempre** vera. Si scrive `if x == 1 or x == 2:`.

### 2.6 Valori «veri» e «falsi»

In una condizione Python accetta anche valori non booleani. Contano come **falsi** lo zero (`0`, `0.0`), la stringa vuota `""`, le liste e gli altri contenitori vuoti, e il valore speciale `None`; tutto il resto conta come **vero**.

```python
nome = input("Nome: ")
if nome:                 # equivale a: if nome != "":
    print("Ciao,", nome)
else:
    print("Nessun nome inserito")
```

È una scrittura molto diffusa; finché non è familiare, la forma esplicita è altrettanto corretta.

---

## 3. Analizzare una stringa

Prima di usare un testo spesso bisogna controllarne il contenuto.

### 3.1 L'operatore `in`

`t in s` è vero se `t` compare come sotto-stringa di `s`; `t not in s` è il contrario.

```python
print("ana" in "banana")     # True
print("B" in "banana")       # False: distingue le maiuscole
if "@" not in indirizzo:
    print("Manca la chiocciola")
```

Per cercare la posizione, invece della sola presenza, si usano `find` e `count` ([capitolo 11](11-stringhe.md)); per l'inizio e la fine, `startswith` ed `endswith`.

### 3.2 Metodi di controllo

Questi metodi restituiscono `True` o `False` in base ai caratteri contenuti. Sono tutti falsi per la stringa vuota.

| metodo | vero se tutti i caratteri sono… | `"123"` | `"-12"` | `"3.5"` | `"abc"` |
| --- | --- | --- | --- | --- | --- |
| `isdigit()` | cifre | ✓ | | | |
| `isalpha()` | lettere (anche accentate) | | | | ✓ |
| `isalnum()` | lettere o cifre | ✓ | | | ✓ |
| `isspace()` | spazi, tabulazioni, a capo | | | | |
| `isupper()`, `islower()` | lettere maiuscole (minuscole), ignorando gli altri caratteri | | | | `islower` ✓ |

!!! warning "Attenzione"
    `isdigit` non riconosce i numeri negativi né quelli con il punto decimale: `"-12".isdigit()` e `"3.5".isdigit()` sono falsi. Per sapere se un testo è un numero valido qualsiasi, il modo sicuro è provare a convertirlo e gestire l'errore ([capitolo 25](25-eccezioni.md)).

### 3.3 Esempio: una targa automobilistica

Le targhe italiane attuali hanno 7 caratteri: due lettere maiuscole, tre cifre, due lettere maiuscole (come `AB123CD`).

```python
targa = input("Targa: ").strip().upper()

valida = (len(targa) == 7
          and targa[:2].isalpha()
          and targa[2:5].isdigit()
          and targa[5:].isalpha())

if valida:
    print("Formato corretto")
else:
    print("Formato non valido")
```

Il cortocircuito garantisce che le porzioni vengano controllate solo se la lunghezza è giusta. Le parentesi attorno all'espressione permettono di spezzarla su più righe. `strip()` toglie spazi accidentali all'inizio e alla fine; `upper()` accetta anche la targa scritta in minuscolo.

---

## 4. Validare l'input

!!! tip "Da ricordare"
    Non fidarsi mai dei dati inseriti dall'utente. Prima di usarli, controllare che abbiano senso: tipo giusto, valori nell'intervallo ammesso, formato corretto.

Un programma che chiede un mese deve accettare solo i numeri da 1 a 12:

```python
from sys import exit

mese = int(input("Mese (1-12): "))
if mese < 1 or mese > 12:
    exit("Errore: il mese deve essere compreso fra 1 e 12.")

giorno = int(input("Giorno: "))
if mese == 2:
    giorni_nel_mese = 29     # ammettiamo anche gli anni bisestili
elif mese == 4 or mese == 6 or mese == 9 or mese == 11:
    giorni_nel_mese = 30
else:
    giorni_nel_mese = 31

if not (1 <= giorno <= giorni_nel_mese):
    exit(f"Errore: il mese {mese} ha {giorni_nel_mese} giorni.")

print(f"Data accettata: {giorno}/{mese}")
```

La funzione `exit` del modulo `sys` termina subito il programma, stampando il messaggio. Quando un valore non è accettabile ci sono due possibilità:

- **fermarsi** con un messaggio chiaro, come qui;
- **chiedere di nuovo** il valore finché non è corretto: richiede un ciclo ([capitolo 15](15-ciclo-while.md)).

Casi di prova per il programma: un mese valido qualunque; i confini 1 e 12; i valori non validi 0, 13, −3; per i giorni, 30 e 31 in un mese da 30, 29 a febbraio. E un input che non è un numero, come `marzo`: `int` si ferma con un `ValueError`. Per gestire anche questo serve il meccanismo delle eccezioni ([capitolo 25](25-eccezioni.md)).

---

## Esercizi

1. Con `a = 5`, `b = 0`, `s = ""`, calcolare: `a > 3 and b > 3`, `a > 3 or b > 3`, `not (a > 3)`, `b != 0 and a / b > 1`, `s or "vuota"`, `0 < a <= 5`.

    ??? question "Soluzione"
        `False`, `True`, `False`, `False` (la divisione non viene valutata grazie al cortocircuito), `"vuota"` (la stringa vuota conta come falsa, quindi `or` restituisce il secondo operando), `True`.

2. Riscrivere senza `not`: `not (x >= 10 and x <= 20)` e `not (nome == "" or eta < 0)`.

    ??? question "Soluzione"
        Con De Morgan: `x < 10 or x > 20`; `nome != "" and eta >= 0`.

3. Un anno è bisestile se è divisibile per 4, tranne quelli divisibili per 100 che non sono divisibili per 400. Scrivere la condizione in un'unica espressione e verificarla con 2024, 1900, 2000, 2023.

    ??? question "Soluzione"
        ```python
        bisestile = (anno % 4 == 0 and anno % 100 != 0) or anno % 400 == 0
        ```
        2024: vero (divisibile per 4, non per 100). 1900: falso (divisibile per 100, non per 400). 2000: vero (divisibile per 400). 2023: falso.

4. Perché questa condizione è sempre vera? Correggerla.

    ```python
    risposta = input("Continuare? ")
    if risposta == "s" or "si" or "sì":
        print("Continuo")
    ```

    ??? question "Soluzione"
        Python la legge come `(risposta == "s") or "si" or "sì"`, e la stringa non vuota `"si"` conta come vera. Si corregge con `risposta == "s" or risposta == "si" or risposta == "sì"`, oppure, più compatto, `risposta in ("s", "si", "sì")`.

5. Scrivere un programma che legga una password e controlli che abbia almeno 8 caratteri, almeno una cifra e almeno una lettera maiuscola, usando solo `in` e i metodi del §3. (Suggerimento: una password contiene una maiuscola se è diversa dalla sua versione tutta minuscola.)

    ??? question "Soluzione"
        ```python
        pw = input("Password: ")
        lunga = len(pw) >= 8
        ha_maiuscola = pw != pw.lower()
        ha_cifra = ("0" in pw or "1" in pw or "2" in pw or "3" in pw or "4" in pw
                    or "5" in pw or "6" in pw or "7" in pw or "8" in pw or "9" in pw)
        if lunga and ha_maiuscola and ha_cifra:
            print("Password accettata")
        else:
            print("Password troppo debole")
        ```
        Con i cicli ([capitolo 16](16-ciclo-for-e-algoritmi-con-cicli.md)) il controllo sulle cifre diventa molto più corto.

6. Un codice prodotto è valido se inizia con `PRD-`, è lungo 9 caratteri e finisce con 5 cifre. Scrivere la condizione.

    ??? question "Soluzione"
        `len(codice) == 9 and codice.startswith("PRD-") and codice[4:].isdigit()`.

---

!!! note "Vedi anche"
    [Il ciclo while](15-ciclo-while.md) — ripetere istruzioni finché una condizione è vera, anche per richiedere un dato sbagliato.
