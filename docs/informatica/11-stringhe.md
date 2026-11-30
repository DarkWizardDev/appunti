# Stringhe

Il testo è ovunque nei programmi: nomi, messaggi, codici, righe di un file. In Python il testo è rappresentato dal tipo `str`, la **stringa**, cioè una sequenza di caratteri. Questo capitolo spiega come si costruiscono le stringhe, come si estraggono singoli caratteri e porzioni, quali operazioni e metodi offrono, e come si scrivono i caratteri speciali.

!!! note "Prerequisiti"
    [Variabili e aritmetica](10-variabili-e-aritmetica.md) · [Codifica dei caratteri](05-codifica-dei-caratteri.md)

---

## 1. Stringhe letterali

Una stringa scritta direttamente nel codice (un **letterale**) si racchiude fra apici singoli o doppi, uguali all'inizio e alla fine:

```python
citta = "Ancona"
codice = 'X-27'
vuota = ""            # la stringa vuota: zero caratteri
```

Avere due tipi di virgolette è comodo quando il testo contiene l'altro tipo:

```python
frase = "L'orologio è fermo"
battuta = 'Rispose: "Domani."'
```

Per testi su più righe si usano tre virgolette, singole o doppie:

```python
avviso = """Prima riga
seconda riga
terza riga"""
```

---

## 2. Operazioni sulle stringhe

### 2.1 Concatenazione e ripetizione

L'operatore `+` fra due stringhe le **concatena**, cioè le mette una dopo l'altra:

```python
nome = "Ada"
cognome = "Lovelace"
completo = nome + " " + cognome      # "Ada Lovelace"
```

Lo spazio non si aggiunge da solo: va concatenato esplicitamente.

L'operatore `*` fra una stringa e un intero la **ripete**:

```python
linea = "=" * 30       # trenta segni di uguale
print(linea)
```

Lo stesso simbolo `+` fa quindi cose diverse a seconda del tipo dei valori: somma fra numeri, concatenazione fra stringhe (e fra liste, [capitolo 20](20-liste.md)). Si dice che l'operatore è **sovraccaricato** (*overloaded*). Ma non si possono mescolare i tipi:

```python
eta = 21
print("Ho " + eta + " anni")         # TypeError: can only concatenate str (not "int") to str
print("Ho " + str(eta) + " anni")    # corretto: Ho 21 anni
print("Ho", eta, "anni")             # anche così: print converte da sola
```

### 2.2 Lunghezza

La funzione `len` restituisce il numero di caratteri:

```python
print(len("astronave"))   # 9
print(len(""))            # 0
print(len("a b"))         # 3: anche lo spazio è un carattere
```

---

## 3. Indici

Ogni carattere ha una posizione, l'**indice**, che parte da **0**.

```text
 indice:    0   1   2   3   4   5   6   7   8
           ┌───┬───┬───┬───┬───┬───┬───┬───┬───┐
           │ a │ s │ t │ r │ o │ n │ a │ v │ e │
           └───┴───┴───┴───┴───┴───┴───┴───┴───┘
 negativo: -9  -8  -7  -6  -5  -4  -3  -2  -1
```

L'operatore `[]` restituisce il carattere in una posizione:

```python
parola = "astronave"
print(parola[0])      # a
print(parola[4])      # o
print(parola[8])      # e: l'ultimo, di indice len(parola) - 1
print(parola[-1])     # e: gli indici negativi contano dalla fine
print(parola[-4])     # n
```

!!! tip "Da ricordare"
    Gli indici validi di una stringa `s` vanno da `0` a `len(s) - 1` (o, contando dalla fine, da `-1` a `-len(s)`). Un indice fuori da questo intervallo provoca un errore:
    ```text
    IndexError: string index out of range
    ```

L'errore più comune è usare `len(s)` come indice dell'ultimo carattere: il primo indice è 0, quindi l'ultimo è `len(s) - 1`.

### 3.1 Le stringhe sono immutabili

Una stringa, una volta creata, non si può modificare:

```python
parola = "astronave"
parola[0] = "A"       # TypeError: 'str' object does not support item assignment
```

Si può però costruire una **nuova** stringa e assegnarla alla stessa variabile:

```python
parola = "A" + parola[1:]     # "Astronave"
```

Tutti i metodi delle stringhe che sembrano «modificarle» (§5) in realtà restituiscono una stringa nuova e lasciano intatta l'originale.

---

## 4. Porzioni (slice)

L'operatore `s[inizio:fine]` estrae la **porzione** (*slice*) dei caratteri da `inizio` **incluso** a `fine` **escluso**.

```python
parola = "astronave"
print(parola[2:6])    # tron: indici 2, 3, 4, 5
print(parola[:5])     # astro: se manca l'inizio, si parte da 0
print(parola[5:])     # nave: se manca la fine, si arriva in fondo
print(parola[-4:])    # nave: gli ultimi 4 caratteri
print(parola[:])      # astronave: tutta la stringa
```

Il numero di caratteri estratti è `fine - inizio`. E `s[:k] + s[k:]` ricostruisce sempre `s`.

A differenza dell'indice singolo, una slice non dà mai errore: se gli estremi escono dalla stringa vengono ridotti a quelli validi (`parola[5:100]` è `"nave"`, `parola[20:]` è la stringa vuota).

### 4.1 Il passo

Un terzo numero, `s[inizio:fine:passo]`, indica di quanto avanzare ogni volta:

```python
print(parola[::2])     # atoae: un carattere ogni due (indici pari)
print(parola[1::2])    # srnv: indici dispari
print(parola[1:8:3])   # sov: indici 1, 4, 7
```

Con un passo **negativo** si procede all'indietro; in questo caso l'inizio deve essere più a destra della fine:

```python
print(parola[::-1])    # evanortsa: la stringa rovesciata
print(parola[6:1:-2])  # aot: indici 6, 4, 2
```

`s[::-1]` è il modo standard di rovesciare una stringa: per esempio, una parola è palindroma se `s == s[::-1]`.

---

## 5. Metodi

In Python ogni valore è un **oggetto**, e gli oggetti hanno **metodi**: funzioni legate a un tipo specifico, che si chiamano con la **notazione con il punto**:

```python
nome = "ada lovelace"
print(nome.upper())          # ADA LOVELACE
print(nome.title())          # Ada Lovelace
```

| funzione | metodo |
| --- | --- |
| generale: accetta argomenti di tipi diversi | specifico: ogni tipo ha i suoi metodi |
| `risultato = funzione(argomenti)` | `risultato = oggetto.metodo(argomenti)` |
| esempio: `len(nome)` | esempio: `nome.upper()` |

### 5.1 Metodi utili

| metodo | risultato | esempio con `s = "astronave"` |
| --- | --- | --- |
| `s.upper()`, `s.lower()` | tutto maiuscolo, tutto minuscolo | `"ASTRONAVE"` |
| `s.capitalize()` | prima lettera maiuscola, le altre minuscole | `"Astronave"` |
| `s.title()` | ogni parola con l'iniziale maiuscola | |
| `s.strip()` | toglie spazi e a capo all'inizio e alla fine | `"  ok \n".strip()` → `"ok"` |
| `s.lstrip()`, `s.rstrip()` | solo a sinistra, solo a destra | |
| `s.replace(vecchio, nuovo)` | sostituisce tutte le occorrenze | `s.replace("a", "A")` → `"AstronAve"` |
| `s.find(t)` | indice della prima occorrenza di `t`, oppure `-1` | `s.find("nave")` → `5` |
| `s.count(t)` | quante volte compare `t` | `s.count("a")` → `2` |
| `s.startswith(t)`, `s.endswith(t)` | `True` se `s` inizia (finisce) con `t` | `s.endswith("ave")` → `True` |
| `s.split()` | spezza in una lista di parole ([capitolo 24](24-file-di-testo-e-csv.md)) | |

I metodi che controllano il contenuto di una stringa (`isdigit`, `isalpha`, …) sono nel [capitolo 14](14-condizioni-booleane-e-validazione.md).

!!! warning "Attenzione"
    `s.upper()` non modifica `s`: restituisce una nuova stringa. Per conservarla bisogna assegnarla: `s = s.upper()`. Scrivere solo `s.upper()` su una riga da solo non ha alcun effetto.

---

## 6. Caratteri speciali

### 6.1 Sequenze di escape

Il carattere `\` (barra rovesciata, *backslash*) dentro una stringa introduce una **sequenza di escape**, che rappresenta un carattere difficile da scrivere direttamente.

| sequenza | significato |
| --- | --- |
| `\n` | a capo |
| `\t` | tabulazione |
| `\"`, `\'` | virgolette doppie o singole, anche dentro virgolette dello stesso tipo |
| `\\` | la barra rovesciata stessa |

```python
print("Riga uno\nRiga due")
print("Disse: \"Basta così.\"")
print("C:\\dati\\voti.txt")      # stampa C:\dati\voti.txt
print("A\tB\tC")                  # colonne separate da tabulazioni
```

`len("\n")` vale 1: la sequenza si scrive con due simboli ma è un solo carattere.

!!! info "Approfondimento"
    Una stringa preceduta da `r` (*raw*) ignora le sequenze di escape: `r"C:\dati\nuovi"` contiene davvero `\n` come due caratteri. È comoda per i percorsi di Windows.

### 6.2 Caratteri Unicode

Le stringhe Python contengono caratteri Unicode ([capitolo 5](05-codifica-dei-caratteri.md)). Un carattere si può scrivere direttamente (`"π"`) oppure con il suo code point in esadecimale: `\u` seguito da 4 cifre, oppure `\U` seguito da 8 cifre.

```python
print("\u03c0")          # π
print("\u2603")          # ☃
print("\U0001F600")      # 😀
```

### 6.3 Dal carattere al codice e ritorno

Ogni carattere è memorizzato come un numero, il suo code point. Le funzioni `ord` e `chr` passano dall'uno all'altro:

```python
print(ord("A"))          # 65
print(chr(66))           # B
print(chr(ord("c") - 32))   # C: la maiuscola, nell'intervallo ASCII
```

### 6.4 Confronto fra stringhe

Gli operatori di confronto funzionano anche fra stringhe e seguono l'**ordine lessicografico** dei code point, carattere per carattere: `"mela" < "pera"` è vero. Ma tutte le maiuscole vengono prima di tutte le minuscole (`"Zebra" < "ape"` è vero), le cifre prima delle lettere, e le lettere accentate dopo tutte le altre. I dettagli sono nel [capitolo 13](13-istruzione-if.md).

---

## Esercizi

1. Con `s = "programmazione"`, che cosa vale: `s[0]`, `s[-1]`, `s[3:7]`, `s[:4]`, `s[-6:]`, `s[::3]`, `len(s)`?

    ??? question "Soluzione"
        `'p'`, `'e'`, `'gram'`, `'prog'`, `'azione'`, `'pgmzn'` (indici 0, 3, 6, 9, 12), `14`.

2. Data una stringa `codice` di 10 caratteri, scrivere le espressioni che estraggono i primi 3 caratteri, gli ultimi 2, e la parte centrale senza il primo e l'ultimo carattere.

    ??? question "Soluzione"
        `codice[:3]`, `codice[-2:]`, `codice[1:-1]`. Le ultime due funzionano per stringhe di qualsiasi lunghezza.

3. Che cosa stampa?

    ```python
    s = "barca"
    s.upper()
    t = s.replace("a", "o")
    print(s, t, s[1] * 3 + s[-1])
    ```

    ??? question "Soluzione"
        `barca borco aaaa`. La seconda riga non ha effetto (il risultato di `upper` non è assegnato); `replace` restituisce una nuova stringa; `s[1]` è `'a'`, ripetuto 3 volte, più `s[-1]` che è `'a'`.

4. Scrivere un programma che, data una stringa `nome` con nome e cognome separati da uno spazio (per esempio `"grace hopper"`), stampi le iniziali maiuscole seguite dal punto (`"G. H."`).

    ??? question "Soluzione"
        ```python
        nome = "grace hopper"
        spazio = nome.find(" ")
        iniziali = nome[0].upper() + ". " + nome[spazio + 1].upper() + "."
        print(iniziali)
        ```

5. Una data è scritta come `"2025-03-18"`. Estrarre anno, mese e giorno come interi e stampare la data nel formato `18/03/2025`.

    ??? question "Soluzione"
        ```python
        data = "2025-03-18"
        anno = int(data[:4])
        mese = int(data[5:7])
        giorno = int(data[8:])
        print(data[8:] + "/" + data[5:7] + "/" + data[:4])
        ```
        Per la stampa conviene usare direttamente le porzioni di stringa, che conservano lo zero iniziale di `03`; gli interi servono se poi si devono fare conti.

6. Scrivere un'espressione che valga `True` se la stringa `p` è palindroma (uguale letta al contrario), senza distinguere maiuscole e minuscole. Provarla con `"Anna"` e `"Otto"`.

    ??? question "Soluzione"
        `p.lower() == p.lower()[::-1]`. Con `"Anna"`: `"anna" == "anna"`, vero. Con `"Otto"`: `"otto" == "otto"`, vero.

7. Che cosa stampa `print(len("a\tb\\n"))`? E `print("a\tb\\n")`?

    ??? question "Soluzione"
        La stringa contiene `a`, tabulazione, `b`, barra rovesciata, `n`: 5 caratteri. La stampa mostra `a`, uno spazio di tabulazione, `b\n` (la doppia barra è una barra sola, seguita dalla lettera n).

---

!!! note "Vedi anche"
    [Input e output formattato](12-input-e-output-formattato.md) — leggere stringhe dalla tastiera e costruire stringhe ben impaginate.
