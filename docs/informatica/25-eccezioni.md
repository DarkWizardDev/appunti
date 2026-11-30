# Eccezioni

Un programma vero incontra situazioni anomale: l'utente scrive «dodici» invece di 12, un file non esiste, una riga di dati è incompleta. Python segnala questi problemi con le **eccezioni**. Questo capitolo spiega come leggerle, come gestirle senza far terminare il programma e come segnalarne di proprie dalle funzioni che scriviamo.

!!! note "Prerequisiti"
    [Funzioni](18-funzioni.md), [File di testo e CSV](24-file-di-testo-e-csv.md)

---

## 1. Che cos'è un'eccezione

Quando un'istruzione non può essere eseguita, Python **solleva** (*raise*) un'eccezione: interrompe il normale flusso del programma e, se nessuno la gestisce, termina stampando un messaggio.

```python
quantita = int("dodici")
```

```text
Traceback (most recent call last):
  File "ordini.py", line 1, in <module>
    quantita = int("dodici")
ValueError: invalid literal for int() with base 10: 'dodici'
```

Il messaggio, detto **traceback**, si legge dal basso: l'ultima riga dice il **tipo** di eccezione (`ValueError`) e la causa; sopra c'è la riga del programma in cui è successo. Se l'errore nasce dentro una funzione, il traceback elenca tutta la catena di chiamate, dalla più esterna (in alto) a quella dove si è verificato (in basso).

Le eccezioni più comuni:

| eccezione | quando | esempio |
| --- | --- | --- |
| `ValueError` | valore del tipo giusto ma inaccettabile | `int("12a")`, `float("")` |
| `TypeError` | operazione su un tipo sbagliato | `"3" + 4`, `len(5)` |
| `ZeroDivisionError` | divisione per zero | `10 / 0`, `7 % 0` |
| `IndexError` | indice fuori dalla lista o stringa | `[1, 2][5]` |
| `KeyError` | chiave assente in un dizionario | `{"a": 1}["b"]` |
| `NameError` | variabile mai definita | un nome scritto male |
| `FileNotFoundError` | file inesistente | `open("manca.txt")` |

Alcune di queste (`NameError`, quasi sempre `TypeError` e `IndexError`) indicano un **errore nel programma**, da correggere nel codice. Altre (`ValueError` su un input, `FileNotFoundError`) dipendono da **dati esterni** che il programmatore non controlla: sono queste che vanno gestite.

---

## 2. Gestire un'eccezione: `try` / `except`

Le istruzioni che possono fallire si mettono in un blocco `try`; nel blocco `except` si scrive che cosa fare se falliscono.

```python
risposta = input("Quanti biglietti? ")
try:
    quantita = int(risposta)
    print(f"Totale: {quantita * 12.50:.2f} €")
except ValueError:
    print(f"'{risposta}' non è un numero intero")
```

- Se nel `try` non succede nulla di anomalo, il blocco `except` viene saltato.
- Se un'istruzione del `try` solleva `ValueError`, le istruzioni **rimanenti** del `try` vengono saltate e si esegue il blocco `except`. Poi il programma prosegue normalmente dopo l'intero `try`/`except`.
- Se l'eccezione è di un altro tipo, `except ValueError` non la cattura, e il programma si ferma come se il `try` non ci fosse.

### 2.1 Più tipi di eccezione

Si possono scrivere più clausole `except`, ciascuna per un tipo; viene eseguita la prima che corrisponde. Con `as` si ottiene l'oggetto eccezione, e `str(e)` è il suo messaggio.

```python
nome = input("File dei dati: ")
try:
    with open(nome, encoding="utf-8") as f:
        prima = f.readline()
    valore = float(prima)
    print(100 / valore)
except FileNotFoundError:
    print("Il file non esiste")
except ValueError as e:
    print("La prima riga non contiene un numero:", e)
except ZeroDivisionError:
    print("Il valore letto è zero")
```

Una clausola può anche raccogliere più tipi: `except (ValueError, ZeroDivisionError):`.

!!! warning "Attenzione"
    `except:` da solo, o `except Exception:`, cattura **qualunque** eccezione, anche quelle dovute a errori nel codice, come un nome scritto male. Il programma non si ferma e l'errore resta nascosto. Conviene catturare solo i tipi che si sanno gestire.

### 2.2 `else` e `finally`

```text
try:
    istruzioni che possono fallire
except TipoDiEccezione:
    eseguito se c'è stata quell'eccezione
else:
    eseguito se NON c'è stata nessuna eccezione
finally:
    eseguito SEMPRE, alla fine, in ogni caso
```

`else` serve a tenere nel `try` solo l'istruzione rischiosa, mettendo dopo il resto: così un `except` non cattura per sbaglio un errore nato in un punto diverso da quello previsto.

`finally` serve per le operazioni di «pulizia» che vanno fatte comunque, anche se un'eccezione sta facendo uscire dal blocco, come chiudere un file. Con i file però `with` lo fa già ([capitolo 24](24-file-di-testo-e-csv.md)), quindi `finally` si usa meno spesso.

---

## 3. Validare l'input

Lo schema più utile: ripetere la domanda finché la risposta non è valida.

```python
def leggi_intero(messaggio, minimo, massimo):
    """Chiede un intero fra minimo e massimo finché l'utente non lo scrive."""
    while True:
        risposta = input(messaggio)
        try:
            n = int(risposta)
        except ValueError:
            print("Serve un numero intero.")
        else:
            if minimo <= n <= massimo:
                return n
            print(f"Il numero deve essere fra {minimo} e {massimo}.")

posti = leggi_intero("Posti da prenotare (1-8): ", 1, 8)
```

```text
Posti da prenotare (1-8): tre
Serve un numero intero.
Posti da prenotare (1-8): 12
Il numero deve essere fra 1 e 8.
Posti da prenotare (1-8): 3
```

Il ciclo `while True` termina solo con il `return`, quando il valore va bene. Si poteva anche controllare la stringa prima di convertirla, per esempio con `risposta.isdigit()` ([capitolo 14](14-condizioni-booleane-e-validazione.md)), ma `isdigit` rifiuta i negativi e per i `float` il controllo diventa complicato. Provare la conversione e gestire l'eccezione è più semplice e copre tutti i casi.

---

## 4. Sollevare un'eccezione: `raise`

Anche le nostre funzioni possono trovarsi davanti a dati con cui non possono lavorare. In quel caso la scelta giusta di solito non è stampare un messaggio (la funzione non sa se chi la usa ha un terminale, né che cosa vuole fare) e nemmeno restituire un valore speciale, che il chiamante potrebbe dimenticare di controllare. La funzione **solleva un'eccezione** con `raise`:

```python
def velocita_media(km, minuti):
    """Velocità in km/h. Solleva ValueError se i dati non hanno senso."""
    if minuti <= 0:
        raise ValueError(f"durata non valida: {minuti} minuti")
    if km < 0:
        raise ValueError(f"distanza negativa: {km} km")
    return km / (minuti / 60)
```

`raise` interrompe subito la funzione: l'istruzione successiva non viene eseguita e non si restituisce nulla. L'eccezione «risale» la catena delle chiamate (prima alla funzione che ha chiamato `velocita_media`, poi a chi ha chiamato quella, e così via) finché non trova un `try` con un `except` adatto. Se non lo trova, il programma termina.

Si sceglie il tipo che descrive il problema: `ValueError` per un valore inaccettabile, `TypeError` per un tipo sbagliato. Il messaggio dovrebbe permettere di capire che cosa è andato storto senza leggere il codice.

### 4.1 Dove rilevare, dove gestire

Spesso chi **si accorge** di un problema non è chi può **rimediare**. Una funzione che legge un file di dati scopre che una riga è malformata, ma solo il programma principale sa se è meglio chiedere un altro file, saltare la riga o fermarsi.

```text
main ──► elabora(nome) ──► leggi_dati(nome) ──► float(campo)
  ▲                                                  │
  │         ValueError risale la catena              │
  └──────────────────────────────────────────────────┘
  except ValueError: chiede un altro file
```

Ne nasce una regola pratica:

!!! tip "Da ricordare"
    Sollevare presto, catturare tardi. Una funzione solleva un'eccezione appena scopre di non poter fare il suo lavoro; la cattura solo il punto del programma che sa davvero che cosa fare.

---

## 5. Esempio: leggere un file di dati in modo robusto

Il file contiene una misura di pressione per riga, in hPa. Vogliamo la media, gestendo un file mancante e righe non valide.

```python
def leggi_misure(nome):
    """Restituisce la lista delle misure del file.
    Solleva FileNotFoundError se il file non c'è,
    ValueError se una riga non è una misura valida."""
    misure = []
    with open(nome, encoding="utf-8") as f:
        for numero_riga, riga in enumerate(f, start=1):
            riga = riga.strip()
            if riga == "":
                continue                          # le righe vuote si ignorano
            try:
                valore = float(riga)
            except ValueError:
                raise ValueError(f"riga {numero_riga}: '{riga}' non è un numero")
            if not 800 <= valore <= 1100:
                raise ValueError(f"riga {numero_riga}: {valore} fuori scala")
            misure.append(valore)
    if len(misure) == 0:
        raise ValueError("il file non contiene misure")
    return misure


def main():
    while True:
        nome = input("File delle misure: ")
        try:
            misure = leggi_misure(nome)
        except FileNotFoundError:
            print("File non trovato, riprova.")
        except ValueError as e:
            print("Dati non validi:", e)
            return
        else:
            print(f"{len(misure)} misure, media {sum(misure) / len(misure):.1f} hPa")
            return

main()
```

Alcune osservazioni:

- `leggi_misure` non stampa nulla e non chiede nulla: **segnala** i problemi. Il `try` interno cattura il `ValueError` di `float` solo per sollevarne uno con un messaggio più utile, che indica la riga.
- `main` decide la politica: se il file non c'è si richiede il nome; se i dati sono sbagliati si avvisa e si termina, perché chiedere un altro file non aiuterebbe.
- `enumerate(f, start=1)` numera le righe a partire da 1, come le conta un essere umano.
- Il controllo «fuori scala» non è un errore di Python: è una regola del problema, che la funzione fa rispettare con `raise`.

---

## Esercizi

1. Quale eccezione solleva ciascuna istruzione? (a) `float("3,5")`; (b) `"abc"[3]`; (c) `int(None)`; (d) `[].pop()`; (e) `round("2.5")`.

    ??? question "Soluzione"
        (a) `ValueError`: il separatore decimale in Python è il punto; (b) `IndexError`; (c) `TypeError`: `None` non è né un numero né una stringa; (d) `IndexError`: `pop` da una lista vuota; (e) `TypeError`.

2. Che cosa stampa il programma se l'utente scrive `0`? E se scrive `x`? E `4`?

    ```python
    try:
        n = int(input())
        print("A")
        r = 12 / n
        print("B")
    except ValueError:
        print("C")
    except ZeroDivisionError:
        print("D")
    else:
        print("E")
    finally:
        print("F")
    ```

    ??? question "Soluzione"
        Con `0`: `A D F`. Con `x`: `C F` (l'eccezione nasce in `int`, quindi non si arriva a stampare `A`). Con `4`: `A B E F`.

3. Scrivere una funzione `leggi_float(messaggio)` che chiede un numero reale finché l'utente non ne scrive uno valido, accettando anche la virgola come separatore decimale (`3,5`).

    ??? question "Soluzione"
        ```python
        def leggi_float(messaggio):
            while True:
                risposta = input(messaggio).strip().replace(",", ".")
                try:
                    return float(risposta)
                except ValueError:
                    print("Numero non valido.")
        ```

4. Scrivere una funzione `media(lista)` che solleva un `ValueError` con un messaggio chiaro se la lista è vuota, e un programma che la chiama gestendo l'eccezione.

    ??? question "Soluzione"
        ```python
        def media(lista):
            if len(lista) == 0:
                raise ValueError("impossibile calcolare la media di una lista vuota")
            return sum(lista) / len(lista)

        try:
            print(media([]))
        except ValueError as e:
            print("Errore:", e)
        ```

5. Il programma seguente dovrebbe sommare i numeri di un file ignorando le righe non numeriche, ma con alcuni file stampa un totale troppo basso, a volte 0. Trovare l'errore.

    ```python
    totale = 0
    try:
        with open("numeri.txt", encoding="utf-8") as f:
            for riga in f:
                totale = totale + float(riga)
    except ValueError:
        pass
    print(totale)
    ```

    ??? question "Soluzione"
        Il programma somma le righe **fino alla prima** non numerica, poi l'eccezione fa uscire dall'intero ciclo e le righe successive non vengono lette. Se la prima riga è un'intestazione, il totale resta 0. Il `try` va spostato **dentro** il ciclo, attorno alla sola conversione:
        ```python
        for riga in f:
            try:
                totale = totale + float(riga)
            except ValueError:
                pass            # riga ignorata, si passa alla successiva
        ```

---

!!! note "Vedi anche"
    [Insiemi](26-insiemi.md) — collezioni senza ripetizioni e senza ordine, con le operazioni della teoria degli insiemi.
