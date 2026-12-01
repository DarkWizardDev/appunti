# Variabili e aritmetica

Un programma utile deve ricordare dei valori e farci dei conti. Questo capitolo introduce le variabili e i tipi di dato numerici di Python, gli operatori aritmetici (compresi divisione intera e resto), le funzioni matematiche già pronte e come si importano dai moduli, le conversioni fra tipi e gli arrotondamenti.

!!! note "Prerequisiti"
    [Il primo programma in Python](09-primo-programma-in-python.md) · [Numeri reali in virgola mobile](04-numeri-reali-in-virgola-mobile.md)

---

## 1. Variabili

Una **variabile** è un nome che il programma usa per riferirsi a un valore conservato in memoria. Si crea con un'**assegnazione**: il nome, il segno `=`, il valore iniziale.

```python
posti = 120              # crea la variabile posti e le assegna 120
prezzo_biglietto = 8.5
titolo = "Metropolis"
```

Da questo momento il nome `posti` si può usare al posto del valore:

```python
incasso_massimo = posti * prezzo_biglietto
print(incasso_massimo)   # 1020.0
```

### 1.1 L'assegnazione

!!! tip "Da ricordare"
    L'istruzione `variabile = espressione` si esegue in due tempi:
    1. si calcola il valore dell'espressione a **destra** del segno `=`;
    2. si fa riferire la variabile a **sinistra** a quel valore, dimenticando quello precedente.

Il segno `=` **non** è l'uguaglianza della matematica, ma un comando: «metti in». Per questo ha senso scrivere

```python
posti = posti - 3        # tre posti venduti: posti passa da 120 a 117
```

che in matematica sarebbe un'equazione impossibile. Prima si calcola `posti - 3` con il valore attuale (120), poi il risultato (117) diventa il nuovo valore di `posti`.

Modifiche di questo tipo sono così frequenti che esiste una scrittura abbreviata:

| abbreviata | equivale a |
| --- | --- |
| `x += 3` | `x = x + 3` |
| `x -= 3` | `x = x - 3` |
| `x *= 2` | `x = x * 2` |
| `x /= 2` | `x = x / 2` |

### 1.2 Prima si definisce, poi si usa

Una variabile esiste solo dopo che le si è assegnato un valore. Usarla prima è un errore:

```python
costo = quantita * 2.5   # NameError: name 'quantita' is not defined
quantita = 4
```

L'ordine giusto è definire `quantita` sopra la riga che la usa. Python esegue le istruzioni dall'alto in basso.

!!! info "Approfondimento"
    Esistono strumenti online che eseguono un programma Python passo per passo e disegnano, accanto al codice, le variabili e i valori a cui si riferiscono. Sono utilissimi all'inizio per vedere che cosa fa davvero un'assegnazione.

---

## 2. Tipi di dato

Ogni valore ha un **tipo**, che dice che genere di dato è e quali operazioni ci si possono fare. I primi tre:

| tipo | nome in Python | esempi |
| --- | --- | --- |
| numero intero | `int` | `7`, `-12`, `0`, `1_000_000` |
| numero in virgola mobile | `float` | `8.5`, `-0.25`, `3.0`, `2.5e-3` (cioè $2{,}5 \cdot 10^{-3}$) |
| stringa (testo) | `str` | `"Metropolis"`, `'a'`, `""` (stringa vuota) |

```python
print(type(7), type(7.0), type("7"))
# <class 'int'> <class 'float'> <class 'str'>
```

`7`, `7.0` e `"7"` sono tre valori diversi per il calcolatore: un intero, un float e un testo di un carattere.

!!! warning "Attenzione"
    In Python i decimali si scrivono con il **punto**, non con la virgola. `8,5` non è un numero: è una coppia di due interi, 8 e 5.

### 2.1 Il tipo appartiene al valore

In Python il tipo è legato al **valore**, non alla variabile. La stessa variabile può riferirsi prima a un intero e poi a una stringa:

```python
sconto = 10           # int
sconto = 12.5         # float
sconto = "nessuno"    # str
```

È permesso, ma raramente è una buona idea: le operazioni valide dipendono dal tipo del valore attuale, e un cambio di tipo inatteso produce errori lontano dal punto in cui è avvenuto.

```python
sconto = "nessuno"
print(sconto + 5)     # TypeError: can only concatenate str (not "int") to str
```

Conviene che ogni variabile contenga sempre valori dello stesso tipo.

---

## 3. Nomi delle variabili

Le regole:

- un nome inizia con una lettera o con il trattino basso `_`, e continua con lettere, cifre o `_`;
- niente spazi né altri simboli (`?`, `%`, `-`, `.`…);
- maiuscole e minuscole sono diverse: `Prezzo` e `prezzo` sono due variabili diverse;
- non si possono usare le **parole riservate** del linguaggio, come `if`, `for`, `while`, `def`, `return`, `and`, `or`, `not`, `True`, `False`, `None`, `import`, `class`.

| nome | valido? |
| --- | --- |
| `temperatura_media` | sì |
| `_contatore` | sì |
| `voto2` | sì |
| `2voto` | no: inizia con una cifra |
| `prezzo totale` | no: contiene uno spazio |
| `costo-finale` | no: `-` è il segno meno |
| `for` | no: parola riservata |

Quando un nome è fatto di più parole, in Python si usa per convenzione lo stile **snake_case**, con le parole separate da `_` (`prezzo_biglietto`). Un'alternativa diffusa in altri linguaggi è il **camelCase** (`prezzoBiglietto`). L'importante è essere coerenti.

!!! tip "Da ricordare"
    Nomi **descrittivi**: `area_cerchio` dice cosa contiene, `ac` no. Tre lettere risparmiate oggi costano dieci minuti di comprensione domani, soprattutto a chi legge il codice di altri.

Un errore tipico, difficile da vedere:

```python
importo = 100
Importo = importo * 1.22    # crea una NUOVA variabile, con la I maiuscola
print(importo)              # 100: l'IVA non è stata aggiunta
```

### 3.1 Costanti

Una **costante** è una variabile il cui valore non deve cambiare dopo la prima assegnazione. Python non impedisce di modificarla; per convenzione la si scrive **tutta in maiuscolo**, così chi legge sa che non va toccata.

```python
ALIQUOTA_IVA = 0.22
POSTI_SALA = 120
```

Usare costanti con nome al posto dei numeri scritti direttamente nel codice rende i calcoli leggibili:

```python
prezzo_finale = prezzo * (1 + 0.22)           # che cos'è 0.22?
prezzo_finale = prezzo * (1 + ALIQUOTA_IVA)   # chiaro
```

e se l'aliquota cambia basta modificare una riga.

### 3.2 Commenti

I commenti spiegano **perché** il codice fa qualcosa, non ripetono che cosa fa. Conviene metterne uno all'inizio di ogni programma, che dica a cosa serve, e uno davanti a ogni passaggio non ovvio.

```python
# Calcola quanti fogli servono per stampare un documento fronte-retro
# con due pagine per facciata.

PAGINE_PER_FOGLIO = 4   # 2 facciate × 2 pagine per facciata
```

---

## 4. Operatori aritmetici

| operatore | significato | esempio | risultato |
| --- | --- | --- | --- |
| `+` | somma | `7 + 2` | `9` |
| `-` | differenza | `7 - 2` | `5` |
| `*` | prodotto | `7 * 2` | `14` |
| `/` | divisione | `7 / 2` | `3.5` |
| `//` | divisione intera | `7 // 2` | `3` |
| `%` | resto (modulo) | `7 % 2` | `1` |
| `**` | potenza | `2 ** 10` | `1024` |

### 4.1 Precedenza

Come in algebra: prima le parentesi, poi le potenze, poi moltiplicazioni e divisioni (`*`, `/`, `//`, `%`), infine somme e sottrazioni. A parità di livello si procede da sinistra a destra, tranne la potenza, che si calcola da destra.

```python
print(2 + 3 * 4)        # 14
print((2 + 3) * 4)      # 20
print(10 / 4 * 2)       # 5.0: prima 10/4, poi × 2
print(2 ** 3 ** 2)      # 512: cioè 2 ** 9
print(-2 ** 2)          # -4: la potenza prima del segno meno
```

Nel dubbio, si aggiungono le parentesi. La formula del montante di un capitale $C$ dopo $n$ anni al tasso $r$ %, $C\left(1 + \frac{r}{100}\right)^n$, diventa:

```python
montante = capitale * (1 + tasso / 100) ** anni
```

!!! warning "Attenzione"
    Le parentesi devono essere bilanciate. Leggendo l'espressione da sinistra, in ogni punto il numero di `(` aperte deve essere maggiore o uguale a quello delle `)` chiuse, e alla fine i due numeri devono essere uguali. `(a + b) * c) / (2` ha tre aperte e tre chiuse, ma è sbagliata: dopo `c` ci sono più chiuse che aperte.

### 4.2 Interi e float insieme

Se in un'operazione c'è almeno un `float`, il risultato è un `float`. La divisione `/` dà **sempre** un `float`, anche fra interi che si dividono esattamente.

```python
print(3 + 2.0)    # 5.0
print(8 / 2)      # 4.0
```

### 4.3 Divisione intera e resto

`//` calcola il quoziente e scarta la parte frazionaria; `%` calcola il resto. Insieme rispondono a domande come «quanti gruppi pieni e quanti avanzi».

```python
# Converte una durata in secondi in ore, minuti e secondi
durata = 7384
ore = durata // 3600
minuti = (durata % 3600) // 60
secondi = durata % 60
print(ore, "h", minuti, "min", secondi, "s")   # 2 h 3 min 4 s
```

Altri usi tipici del resto:

- `n % 2 == 0` vale se `n` è pari;
- `n % 10` è l'ultima cifra di `n`, e `n // 10` è `n` senza l'ultima cifra;
- `(giorno + k) % 7` fa «girare» un indice del giorno della settimana dopo `k` giorni.

!!! warning "Attenzione"
    Con numeri negativi, `//` arrotonda verso il basso (verso $-\infty$), non verso lo zero: `-7 // 2` vale `-4`, e `-7 % 2` vale `1`. Vale sempre $a = (a \mathbin{//} b) \cdot b + a \mathbin{\%} b$.

---

## 5. Funzioni e moduli

Una **funzione** è un gruppo di istruzioni con un nome che svolge un compito. Molte funzioni **restituiscono un valore**: quando hanno finito, il loro risultato prende il posto della chiamata nell'espressione.

```python
distanza = abs(-12.5)           # 12.5
print(max(4, 17, 9))            # 17
print(round(3.14159, 2))        # 3.14
```

Bisogna passare il numero giusto di argomenti, del tipo giusto: altrimenti Python si ferma con un errore.

### 5.1 Funzioni sempre disponibili

| funzione | risultato |
| --- | --- |
| `abs(x)` | valore assoluto |
| `round(x)` | intero più vicino |
| `round(x, n)` | `x` arrotondato a `n` cifre decimali |
| `max(a, b, …)`, `min(a, b, …)` | il più grande, il più piccolo |
| `pow(x, y)` | $x^y$, come `x ** y` |

### 5.2 Librerie e moduli

Una **libreria** è una raccolta di codice già scritto (funzioni, costanti, tipi di dato) pronto da usare. La **libreria standard** fa parte di ogni installazione di Python ed è organizzata in **moduli**: ogni modulo raggruppa strumenti affini. Le funzioni di un modulo vanno **importate** prima dell'uso.

Le funzioni matematiche sono nel modulo `math`:

| nome | significato |
| --- | --- |
| `sqrt(x)` | radice quadrata |
| `exp(x)`, `log(x)`, `log10(x)`, `log2(x)` | esponenziale, logaritmo naturale, in base 10, in base 2 |
| `sin(x)`, `cos(x)`, `tan(x)` | funzioni trigonometriche (angoli in radianti) |
| `radians(x)`, `degrees(x)` | da gradi a radianti e viceversa |
| `floor(x)`, `ceil(x)` | arrotondamento per difetto e per eccesso, a intero |
| `pi`, `e` | le costanti $\pi$ ed $e$ |

Ci sono tre modi di importare:

```python
from math import sqrt, pi     # importa solo i nomi elencati
r = sqrt(2)

from math import *            # importa tutti i nomi del modulo
r = sqrt(2)

import math                   # importa il modulo: i nomi si usano con il prefisso
r = math.sqrt(2)
```

Il terzo modo è il più chiaro in programmi lunghi, perché si vede subito da dove viene ogni funzione. Il secondo è sconsigliato: importa decine di nomi senza che si sappia quali, e uno di questi può coprire una variabile del programma.

Le istruzioni `import` vanno **all'inizio** del file.

Oltre alla libreria standard esistono migliaia di librerie esterne, che vanno installate a parte (dall'IDE o con il comando `pip`) e poi si importano allo stesso modo. Prima di usare una funzione nuova conviene sempre leggerne la documentazione.

---

## 6. Conversioni e arrotondamenti

Le funzioni `int`, `float` e `str` convertono un valore in un altro tipo.

```python
print(float(3))        # 3.0
print(int(7.9))        # 7: tronca, non arrotonda
print(int(-7.9))       # -7: tronca verso lo zero
print(str(42) + "!")   # 42!
print(int("125") + 1)  # 126
print(float("2.75"))   # 2.75
```

La conversione da stringa a numero richiede che il testo rappresenti davvero un numero:

```python
int("dodici")    # ValueError: invalid literal for int() with base 10: 'dodici'
int("3.5")       # ValueError anche qui: "3.5" non è un intero
```

### 6.1 Quattro modi di arrivare a un intero

| | 3.7 | -3.7 | 2.5 | 3.5 |
| --- | --- | --- | --- | --- |
| `int(x)` (tronca verso lo zero) | 3 | -3 | 2 | 3 |
| `math.trunc(x)` (come `int`) | 3 | -3 | 2 | 3 |
| `math.floor(x)` (per difetto) | 3 | -4 | 2 | 3 |
| `math.ceil(x)` (per eccesso) | 4 | -3 | 3 | 4 |
| `round(x)` (al più vicino) | 4 | -4 | 2 | 4 |

!!! warning "Attenzione"
    `round` con un valore esattamente a metà arrotonda al **pari** più vicino: `round(2.5)` dà 2 e `round(3.5)` dà 4. È la regola dello standard IEEE 754, pensata per non introdurre una distorsione sistematica nelle somme. E poiché molti decimali non sono esatti in binario, `round(2.675, 2)` dà `2.67`: il numero memorizzato è in realtà un po' meno di 2,675.

### 6.2 Errori di arrotondamento

I float non sono esatti ([capitolo 4](04-numeri-reali-in-virgola-mobile.md)), e gli errori si vedono anche in conti banali:

```python
prezzo = 1.15
pezzi = 100
print(prezzo * pezzi)     # 114.99999999999999
```

Tre rimedi, a seconda dei casi:

- arrotondare il risultato all'intero più vicino o a un numero fisso di decimali (`round`);
- **stampare** con un numero fisso di decimali, lasciando intatto il valore ([capitolo 12](12-input-e-output-formattato.md));
- nei confronti, non usare `==` ma una tolleranza ([capitolo 13](13-istruzione-if.md)).

---

## 7. Esempio: quanti fogli per una stampa

**Problema.** Un documento ha `pagine` pagine e si stampa fronte-retro con due pagine per facciata, cioè 4 pagine per foglio. Quanti fogli servono, e quante facciate restano parzialmente o del tutto vuote nell'ultimo foglio?

**A mano, con valori di esempio.** 4 pagine: 1 foglio pieno. 9 pagine: 2 fogli pieni (8 pagine) più un terzo foglio con 1 sola pagina, quindi 3 fogli; nell'ultimo foglio ci sono posti per 4 pagine e ne è occupato 1, quindi 3 posti vuoti.

**Algoritmo.**

- fogli: le pagine diviso 4, **per eccesso**. Con gli interi: `(pagine + 3) // 4`, oppure `math.ceil(pagine / 4)`;
- posti per pagine liberi nell'ultimo foglio: `fogli * 4 - pagine`.

```python
# Fogli necessari per una stampa fronte-retro, due pagine per facciata.
PAGINE_PER_FOGLIO = 4

pagine = 9
fogli = (pagine + PAGINE_PER_FOGLIO - 1) // PAGINE_PER_FOGLIO
posti_liberi = fogli * PAGINE_PER_FOGLIO - pagine

print("Fogli:", fogli)                    # Fogli: 3
print("Posti liberi:", posti_liberi)      # Posti liberi: 3
```

Casi di prova: 1 pagina (1 foglio, 3 posti liberi), 4 (1 foglio, 0), 5 (2 fogli, 3), 8 (2 fogli, 0). Il trucco `(n + k - 1) // k` per la divisione per eccesso fra interi si usa spessissimo.

!!! tip "Da ricordare"
    Prima si risolve il problema a mano su qualche esempio, poi si scrive l'algoritmo, solo alla fine il codice ([capitolo 8](08-algoritmi-e-diagrammi-di-flusso.md)). E qualche spazio attorno agli operatori, `a = b + c` invece di `a=b+c`, rende il codice molto più leggibile.

---

## Esercizi

1. Che valori hanno `a`, `b` e `c` alla fine?

    ```python
    a = 5
    b = a * 2
    a = a + b
    c = a // b
    b = a % b
    ```

    ??? question "Soluzione"
        `a = 5`, `b = 10`, `a = 15`, `c = 15 // 10 = 1`, `b = 15 % 10 = 5`. Alla fine `a = 15`, `b = 5`, `c = 1`.

2. Calcolare a mente il valore e il tipo di: `17 // 5`, `17 % 5`, `17 / 5`, `2 * 3.0`, `2 ** -1`, `-17 // 5`, `9 ** 0.5`.

    ??? question "Soluzione"
        `3` (int), `2` (int), `3.4` (float), `6.0` (float), `0.5` (float), `-4` (int, arrotonda verso il basso), `3.0` (float).

3. Scrivere in Python la formula dell'ipotenusa $c = \sqrt{a^2 + b^2}$ e quella della distanza percorsa in moto uniformemente accelerato $s = v_0 t + \frac12 a t^2$.

    ??? question "Soluzione"
        ```python
        from math import sqrt
        c = sqrt(a ** 2 + b ** 2)
        s = v0 * t + 0.5 * a * t ** 2
        ```
        `0.5 * a * t ** 2` è corretto perché la potenza si calcola prima del prodotto. Attenzione a non scrivere `1 / 2 * a * t ** 2` pensando che dia un intero: in Python 3 `1 / 2` vale `0.5`, quindi anche questa forma funziona.

4. Dato un numero intero di tre cifre `n`, scrivere le istruzioni che calcolano la somma delle sue cifre. Provarle con 472.

    ??? question "Soluzione"
        ```python
        centinaia = n // 100
        decine = (n // 10) % 10
        unita = n % 10
        somma = centinaia + decine + unita
        ```
        Con 472: 4, 7, 2, somma 13.

5. Una ricetta per 4 persone usa 300 g di farina. Le uova si comprano in confezioni da 6. Scrivere un programma che, dato il numero di persone, calcoli i grammi di farina (in proporzione) e le confezioni di uova da comprare, sapendo che servono 3 uova ogni 4 persone, arrotondate per eccesso.

    ??? question "Soluzione"
        ```python
        import math

        FARINA_PER_4 = 300
        UOVA_PER_4 = 3
        UOVA_PER_CONFEZIONE = 6

        persone = 10
        farina = FARINA_PER_4 * persone / 4
        uova = math.ceil(UOVA_PER_4 * persone / 4)
        confezioni = math.ceil(uova / UOVA_PER_CONFEZIONE)
        print("Farina (g):", farina)        # 750.0
        print("Uova:", uova)                # 8
        print("Confezioni:", confezioni)    # 2
        ```

6. Trovare l'errore: il programma dovrebbe stampare 30.

    ```python
    lato = 5
    area = Lato * 6
    print(area)
    ```

    ??? question "Soluzione"
        `Lato` con la maiuscola non esiste: `NameError`. Le variabili distinguono maiuscole e minuscole; va scritto `lato`.

---

!!! note "Vedi anche"
    [Stringhe](11-stringhe.md) — il terzo tipo di base, con le sue operazioni.
