# La prova intermedia

La prova intermedia è uno scritto breve: **35 minuti** per due parti, una di teoria e una di programmazione. Questa pagina riassume come è fatta, indica per ogni domanda quali capitoli ripassare e propone qualche esercizio dello stesso tipo, con la soluzione.

---

## Com'è fatta

| | Teoria | Bonus |
| --- | --- | --- |
| **Punti** | fino a 6 | fino a 3 |
| **Quante domande** | 3, una per argomento | 3 esercizi |
| **Che cosa si chiede** | una domanda di teoria su Python, una sull'architettura del calcolatore, una somma in complemento a due o in modulo e segno | leggere un breve programma Python e trovare la riga che manca, oppure rimettere in ordine le sue righe |
| **Dove ripassare** | [Python](#1-la-domanda-su-python), [architettura](#2-la-domanda-di-architettura), [numerazione](#3-la-somma-in-complemento-a-due-o-in-modulo-e-segno) | [riga mancante](#41-trovare-la-riga-mancante), [righe da riordinare](#42-rimettere-in-ordine-le-righe) |

!!! tip "Il tempo"
    Sei domande in 35 minuti fanno meno di sei minuti l'una. La teoria vale il doppio del bonus: conviene farla per prima, lasciare la somma binaria per ultima fra le tre domande di teoria (è la più meccanica, ma va ricontrollata) e tenere qualche minuto per verificarla tornando in decimale.

---

## 1. La domanda su Python

Una domanda di teoria sul linguaggio: che cosa fa un'istruzione, che differenza c'è fra due costrutti, perché un frammento di codice dà un certo risultato o un certo errore. Gli argomenti su cui è più facile essere interrogati, con il punto degli appunti in cui sono spiegati:

| argomento | dove |
| --- | --- |
| compilatore e interprete | [cap. 1, §5](01-calcolatori-e-programmi.md#5-compilatori-e-interpreti) |
| errori di sintassi, di esecuzione e logici | [cap. 9, §5](09-primo-programma-in-python.md#5-errori) |
| variabili, assegnazione, tipi; il tipo appartiene al valore | [cap. 10, §1–2](10-variabili-e-aritmetica.md#1-variabili) |
| `/`, `//` e `%` | [cap. 10, §4.3](10-variabili-e-aritmetica.md#43-divisione-intera-e-resto) |
| indici, porzioni, stringhe immutabili | [cap. 11, §3–4](11-stringhe.md#3-indici) |
| valutazione in cortocircuito, De Morgan | [cap. 14](14-condizioni-booleane-e-validazione.md) |
| `while` e `for`, `range`, `break` e `continue` | [cap. 15](15-ciclo-while.md), [cap. 16](16-ciclo-for-e-algoritmi-con-cicli.md) |
| funzioni, `return`, funzioni senza valore | [cap. 18](18-funzioni.md) |
| passaggio dei parametri, ambito di visibilità | [cap. 19, §1 e §3](19-parametri-visibilita-e-moduli.md#1-il-passaggio-dei-parametri) |
| liste e riferimenti: perché `b = a` non copia | [cap. 20, §3](20-liste.md#3-riferimenti) |
| tuple, liste, insiemi, dizionari: differenze e quando usarli | [cap. 22](22-tuple-e-comprehension.md), [cap. 28, §6](28-scegliere-il-contenitore.md#6-come-scegliere) |
| eccezioni, `try` / `except` | [cap. 25](25-eccezioni.md) |

!!! tip "Come rispondere"
    Una definizione in una frase, poi un esempio di due o tre righe di codice con quello che stampa. Un esempio corretto vale più di una definizione lunga.

---

## 2. La domanda di architettura

Una domanda su come è fatto e come lavora un calcolatore. Gli argomenti sono tutti nei [capitoli 6](06-processore-e-ciclo-di-istruzione.md) e [7](07-memoria-bus-e-sistema-operativo.md):

- i blocchi di un calcolatore e come sono collegati ([cap. 6, §1](06-processore-e-ciclo-di-istruzione.md#1-i-blocchi-di-un-calcolatore));
- il processore: ALU, registri, unità di controllo ([cap. 6, §2](06-processore-e-ciclo-di-istruzione.md#2-il-microprocessore));
- il ciclo di istruzione, fase per fase ([cap. 6, §3](06-processore-e-ciclo-di-istruzione.md#3-il-ciclo-di-istruzione));
- clock e tempo di esecuzione, con il calcolo ([cap. 6, §4](06-processore-e-ciclo-di-istruzione.md#4-il-clock-e-i-tempi-di-esecuzione));
- memoria: indirizzi, parallelismo, accesso casuale e sequenziale ([cap. 7, §1](07-memoria-bus-e-sistema-operativo.md#1-che-cosa-fa-la-memoria));
- la gerarchia di memoria, dai registri al disco ([cap. 7, §2](07-memoria-bus-e-sistema-operativo.md#2-la-gerarchia-di-memoria));
- il bus e quanta memoria si può indirizzare con $k$ bit di indirizzo ([cap. 7, §3](07-memoria-bus-e-sistema-operativo.md#3-il-bus));
- i compiti del sistema operativo ([cap. 7, §4](07-memoria-bus-e-sistema-operativo.md#4-il-sistema-operativo)).

!!! tip "Come rispondere"
    Quando la domanda chiede di descrivere un meccanismo (il ciclo di istruzione, un accesso in memoria), conviene seguirlo passo per passo, nominando i registri e i bus coinvolti in ogni passo. Uno schema a blocchi disegnato in fretta aiuta.

---

## 3. La somma in complemento a due o in modulo e segno

Un esercizio di calcolo: dati due numeri decimali e un numero di bit, scriverli in complemento a due (CA2) o in modulo e segno (MS), sommarli e dire se c'è overflow. Si ripassa nei [capitoli 2](02-numeri-interi-in-binario.md) e [3](03-numeri-con-segno.md).

!!! tip "La procedura"
    1. Controllare che i due numeri stiano nell'intervallo della codifica su $N$ bit: in CA2 da $-2^{N-1}$ a $2^{N-1} - 1$, in MS da $-(2^{N-1} - 1)$ a $2^{N-1} - 1$.
    2. Convertire i valori assoluti in binario ([cap. 2, §2.2](02-numeri-interi-in-binario.md#22-da-decimale-a-binario-divisioni-successive)).
    3. Scrivere i negativi: in MS si mette 1 nel bit di segno; in CA2 si invertono i bit e si somma 1 ([cap. 3, §2.2](03-numeri-con-segno.md#22-da-decimale-a-complemento-a-due)).
    4. Sommare. In CA2 si sommano tutti i bit e si scarta il riporto oltre l'MSB ([cap. 3, §3](03-numeri-con-segno.md#3-operazioni-in-complemento-a-due)); in MS si confrontano prima i segni ([cap. 3, §1](03-numeri-con-segno.md#somma-in-modulo-e-segno)).
    5. Controllare l'overflow e riconvertire il risultato in decimale per verificarlo.

!!! warning "Attenzione"
    In CA2 il riporto oltre l'MSB **non** è overflow: si scarta e basta. C'è overflow quando due addendi con lo stesso segno danno un risultato di segno opposto. In MS, invece, c'è overflow quando i segni sono uguali e la somma dei moduli non sta in $N-1$ bit.

### Esercizi

1. Calcolare $(+45) + (-28)$ su 8 bit, sia in CA2 sia in MS.

    ??? question "Soluzione"
        $45 = 00101101$, $28 = 00011100$.

        **CA2.** $-28$: inversione $11100011$, più 1: $11100100$. Somma: $00101101 + 11100100 = 1\,00010001$; si scarta il riporto e resta $00010001 = 17$. Segni diversi: l'overflow è impossibile.

        **MS.** $-28 = 10011100$. Segni diversi: si sottrae il modulo minore dal maggiore, $0101101 - 0011100 = 0010001$, e si prende il segno di 45: $00010001 = +17$.

2. Calcolare $(-37) + (-50)$ su 8 bit in CA2 e in MS.

    ??? question "Soluzione"
        $37 = 00100101$, $50 = 00110010$.

        **CA2.** $-37 = 11011010 + 1 = 11011011$; $-50 = 11001101 + 1 = 11001110$. Somma: $1\,10101001$, si scarta il riporto: $10101001$. Due negativi, risultato negativo: niente overflow. Verifica: $-128 + 32 + 8 + 1 = -87$.

        **MS.** Segni uguali: si sommano i moduli, $0100101 + 0110010 = 1010111$ (87, sta in 7 bit) e si mette il segno meno: $11010111 = -87$.

3. Calcolare $(+90) + (+50)$ su 8 bit in CA2 e in MS.

    ??? question "Soluzione"
        $90 = 01011010$, $50 = 00110010$.

        **CA2.** Somma: $10001100$. Due positivi danno un risultato con il bit di segno a 1: **overflow**. Infatti $140 > 127$.

        **MS.** Segni uguali: $1011010 + 0110010 = 10001100$, che ha 8 bit: il modulo non sta in 7 bit, **overflow**.

4. Su 6 bit in CA2, calcolare $(-20) + (+31)$.

    ??? question "Soluzione"
        Su 6 bit l'intervallo è da $-32$ a $31$: entrambi i numeri sono rappresentabili. $20 = 010100$, quindi $-20 = 101011 + 1 = 101100$; $31 = 011111$. Somma: $101100 + 011111 = 1\,001011$; si scarta il riporto: $001011 = 11$. Segni diversi, niente overflow.

---

## 4. Gli esercizi bonus

Tre esercizi su brevi programmi Python. Non si scrive codice da zero: si legge un programma già quasi pronto e lo si completa o lo si rimette in ordine. Servono soprattutto i capitoli sui [cicli](16-ciclo-for-e-algoritmi-con-cicli.md#3-algoritmi-di-base-con-i-cicli), sulle [funzioni](18-funzioni.md), sulle [liste](21-algoritmi-sulle-liste.md) e sui [dizionari](27-dizionari.md), e l'abitudine a [tracciare un programma a mano](15-ciclo-while.md#2-tracciare-un-ciclo-a-mano).

### 4.1 Trovare la riga mancante

Il programma ha una riga vuota: bisogna scrivere quella che lo fa funzionare.

!!! tip "Come si fa"
    1. Capire che cosa deve fare il programma: dal testo, dal nome della funzione, dall'output atteso.
    2. Guardare le variabili: ce n'è una usata ma mai aggiornata, o mai inizializzata? Spesso è lì la riga mancante.
    3. Guardare l'indentazione intorno al buco: dice se la riga sta dentro un ciclo, dentro un `if`, o se apre un blocco (e allora finisce con `:`).
    4. Provare la soluzione tracciando il programma con un input piccolo.

Esercizi: scrivere la riga al posto di `________`.

1. La funzione conta le vocali di una stringa.

    ```python
    def conta_vocali(testo):
        conteggio = 0
        for carattere in testo.lower():
            if carattere in "aeiou":
                ________
        return conteggio

    print(conta_vocali("Programmazione"))  # 6
    ```

    ??? question "Soluzione"
        `conteggio = conteggio + 1` (oppure `conteggio += 1`). La variabile `conteggio` è inizializzata e restituita, ma nessuna riga la aggiorna: manca l'incremento, dentro l'`if`.

2. Il programma trova il massimo di una lista e la posizione in cui compare **per la prima volta**.

    ```python
    valori = [4, 9, 2, 9, 7]
    pos_max = 0
    for i in range(1, len(valori)):
        ________
            pos_max = i
    print("Massimo", valori[pos_max], "in posizione", pos_max)
    ```

    ??? question "Soluzione"
        `if valori[i] > valori[pos_max]:`. La riga dopo è indentata di più, quindi quella mancante apre un blocco. Con `>=` il programma funzionerebbe, ma troverebbe l'**ultima** posizione del massimo (3 invece di 1): il dettaglio del testo decide fra i due.

3. Il programma chiede un'età finché non è valida.

    ```python
    eta = int(input("Età: "))
    while eta < 0 or eta > 120:
        print("Valore non valido")
        ________
    print("Hai", eta, "anni")
    ```

    ??? question "Soluzione"
        `eta = int(input("Età: "))`. Senza rileggere il dato dentro il ciclo, la condizione resta sempre vera e il ciclo non finisce più ([cap. 15, §3.1](15-ciclo-while.md#31-il-ciclo-infinito)).

### 4.2 Rimettere in ordine le righe

Le righe di un programma corretto sono date in disordine: bisogna ricostruire il programma, con la giusta indentazione.

!!! tip "Come si fa"
    1. Prima la riga `def`, se c'è; in fondo il `return` o la stampa finale.
    2. Subito dopo, le inizializzazioni (`= 0`, `= []`, `= {}`): devono venire prima del ciclo che le usa.
    3. Poi il ciclo e, dentro, il suo corpo. Ogni riga che finisce con `:` apre un blocco: la riga successiva va indentata di un livello in più.
    4. `else` ed `elif` vengono subito dopo il blocco dell'`if` a cui appartengono.
    5. Controllare che ogni variabile sia definita prima di essere usata, poi tracciare con un esempio.

Esercizi: ricostruire il programma.

1. Una funzione che calcola la media dei soli numeri positivi di una lista.

    ```text
    A   return somma / conteggio
    B   conteggio = 0
    C   def media_positivi(numeri):
    D   if x > 0:
    E   for x in numeri:
    F   somma = 0
    G   somma = somma + x
    H   conteggio = conteggio + 1
    ```

    ??? question "Soluzione"
        Ordine C, F, B, E, D, G, H, A (F e B si possono scambiare, e così G e H):

        ```python
        def media_positivi(numeri):
            somma = 0
            conteggio = 0
            for x in numeri:
                if x > 0:
                    somma = somma + x
                    conteggio = conteggio + 1
            return somma / conteggio
        ```

        Il `return` sta fuori dal ciclo: se fosse indentato dentro il `for`, la funzione finirebbe al primo elemento. Se la lista non contiene positivi, la divisione per zero solleva un'eccezione: in un programma vero andrebbe controllato prima.

2. Una funzione che conta quante volte compare ogni parola di una frase.

    ```text
    A   conteggi[parola] = 1
    B   for parola in frase.split():
    C   return conteggi
    D   else:
    E   conteggi = {}
    F   def conta_parole(frase):
    G   conteggi[parola] = conteggi[parola] + 1
    H   if parola in conteggi:
    ```

    ??? question "Soluzione"
        Ordine F, E, B, H, G, D, A, C:

        ```python
        def conta_parole(frase):
            conteggi = {}
            for parola in frase.split():
                if parola in conteggi:
                    conteggi[parola] = conteggi[parola] + 1
                else:
                    conteggi[parola] = 1
            return conteggi
        ```

        La riga G deve stare sotto l'`if` e la A sotto l'`else`: al contrario, G proverebbe a leggere una chiave che non c'è ancora e solleverebbe un `KeyError` ([cap. 27](27-dizionari.md)).

3. Un programma che stampa i numeri da 1 a 20 divisibili per 3, separati da virgole.

    ```text
    A   print(", ".join(risultato))
    B   if n % 3 == 0:
    C   risultato = []
    D   risultato.append(str(n))
    E   for n in range(1, 21):
    ```

    ??? question "Soluzione"
        Ordine C, E, B, D, A:

        ```python
        risultato = []
        for n in range(1, 21):
            if n % 3 == 0:
                risultato.append(str(n))
        print(", ".join(risultato))
        ```

        Stampa `3, 6, 9, 12, 15, 18`. Il `str(n)` serve perché `join` accetta solo stringhe; la stampa va fuori dal ciclo, altrimenti uscirebbe una riga per ogni numero trovato.

---

!!! note "Vedi anche"
    [Indice di Informatica](index.md) — l'elenco completo dei capitoli.
