# Il primo programma in Python

Questo capitolo presenta il linguaggio Python e gli strumenti per usarlo: dove si scrive un programma, come lo si esegue, come si prova un'istruzione al volo. Poi introduce la prima istruzione, `print`, e i tipi di errore che si incontrano fin dal primo giorno.

!!! note "Prerequisiti"
    [Calcolatori e programmi](01-calcolatori-e-programmi.md) · [Algoritmi e diagrammi di flusso](08-algoritmi-e-diagrammi-di-flusso.md)

---

## 1. Il linguaggio Python

Python è stato progettato da Guido van Rossum all'inizio degli anni Novanta. L'obiettivo era un linguaggio con cui scrivere programmi **in fretta** e **modificarli facilmente**, a differenza dei linguaggi dell'epoca, pensati soprattutto per programmi grandi ed efficienti. Ne derivano alcune caratteristiche:

- una sintassi semplice e pulita, che si impara più in fretta di quella di C, C++ o Java;
- una ricca **libreria standard** già inclusa, con funzioni pronte per la matematica, i file, le date, la rete e molto altro;
- è **interpretato** ([capitolo 1](01-calcolatori-e-programmi.md)): si scrive una riga e la si prova subito.

I programmi Python sono eseguiti dall'**interprete Python**, che si scarica gratuitamente dal sito ufficiale del linguaggio, dove si trova anche la documentazione completa della libreria standard.

---

## 2. Dove si scrive un programma

Un programma Python è un file di testo semplice con estensione `.py`. Si può scrivere in due modi.

- Con un **editor di testo** qualsiasi, purché salvi testo semplice ([capitolo 5](05-codifica-dei-caratteri.md)).
- Con un **IDE** (*integrated development environment*, ambiente di sviluppo integrato): un programma che riunisce tutto ciò che serve. Ce ne sono molti, gratuiti e non; alcuni funzionano anche nel browser, senza installare nulla.

Un IDE offre di solito:

- un **editor del codice** con numeri di riga, colori diversi per parole chiave, testi e commenti, indentazione automatica, segnalazione degli errori di sintassi mentre si scrive, completamento automatico dei nomi;
- una **finestra di output**, dove compare ciò che il programma stampa;
- un **debugger**, che esegue il programma una riga alla volta e mostra il valore delle variabili: lo strumento principale per trovare gli errori logici;
- la gestione dei **progetti**: un programma grande è fatto di molti file, e l'IDE li raggruppa (di solito tutti i file di un progetto stanno in una cartella).

Lo strumento giusto è quello con cui ci si trova meglio. Conta di più l'abitudine a usarlo bene.

!!! tip "Da ricordare"
    Una cartella per ogni programma, tutte dentro una cartella del corso. E copie di sicurezza frequenti, su un disco esterno o un servizio cloud: un file perso il giorno prima di una consegna non si recupera.

---

## 3. Eseguire un programma

Il file `saluto.py` contiene:

```python
print("Il mio primo programma funziona!")
```

Nell'IDE lo si esegue con il pulsante di avvio. Da una finestra di comandi (il terminale) si scrive:

```text
python saluto.py
```

(Su alcuni sistemi il comando si chiama `python3`.) In entrambi i casi l'interprete traduce il file in bytecode, lo esegue e mostra:

```text
Il mio primo programma funziona!
```

### 3.1 La modalità interattiva

L'interprete può anche eseguire **un'istruzione alla volta**, man mano che la si scrive. Si avvia scrivendo `python` nel terminale senza nome di file (gli IDE hanno di solito una finestra apposita). Compare il **prompt** `>>>`:

```text
>>> 7 * 6
42
>>> print("prova")
prova
```

Questa modalità si chiama anche **REPL** (*read, evaluate, print, loop*): legge un'istruzione, la valuta, stampa il risultato e ricomincia. È perfetta per provare un'istruzione di cui non si è sicuri o per fare un conto veloce, senza creare un file. Ciò che si scrive nel REPL però non viene salvato: i programmi veri vanno in un file `.py`.

---

## 4. La funzione `print`

`print` è una **funzione**: un gruppo di istruzioni con un nome, scritto da qualcun altro, che svolge un compito preciso (in questo caso mostrare valori sullo schermo). Per **chiamare** (o invocare) una funzione si scrive:

- il suo **nome**;
- fra parentesi tonde, i valori di cui ha bisogno, detti **argomenti**, separati da virgole.

```python
print("Temperatura:", 21.5, "gradi")
```

### 4.1 Stringhe

Una sequenza di caratteri racchiusa fra virgolette è una **stringa**. Si possono usare indifferentemente gli apici singoli o doppi, purché siano uguali all'inizio e alla fine:

```python
print('apici singoli')
print("apici doppi")
print("L'apostrofo dentro le doppie non dà problemi")
```

### 4.2 Che cosa stampa `print`

```python
print(18 + 24)                  # valuta l'espressione e stampa 42
print("18 + 24")                # stampa il testo così com'è: 18 + 24
print("Totale:", 18 + 24, "€")  # Totale: 42 €
print()                         # una riga vuota
```

- Se l'argomento è un'espressione, `print` ne mostra il **valore**.
- Più argomenti vengono stampati uno dopo l'altro, **separati da uno spazio**.
- Ogni chiamata a `print` termina andando a capo; `print()` senza argomenti stampa solo una riga vuota.

```python
# Stampa un piccolo scontrino
print("Caffè", 1.2)
print("Brioche", 1.5)
print()
print("Totale", 1.2 + 1.5)
```

```text
Caffè 1.2
Brioche 1.5

Totale 2.7
```

!!! info "Approfondimento"
    Il separatore e il fine riga si possono cambiare con due argomenti speciali: `print("a", "b", sep="-")` stampa `a-b`; `print("senza a capo", end="")` non va a capo. Altri modi di controllare l'aspetto dell'output sono nel [capitolo 12](12-input-e-output-formattato.md).

### 4.3 Regole di scrittura

- **Maiuscole e minuscole sono diverse**: `print`, `Print` e `PRINT` sono tre nomi diversi, e solo il primo esiste.
- **Gli spazi all'inizio della riga contano**: in Python l'indentazione fa parte della sintassi ([capitolo 13](13-istruzione-if.md)). Una riga indentata senza motivo è un errore.
- Tutto ciò che segue il carattere `#` fino a fine riga è un **commento**: l'interprete lo ignora. I commenti servono a chi legge il codice, compresi noi stessi fra un mese.

---

## 5. Errori

Sbagliare è normale; conta riconoscere che tipo di errore si è fatto.

### 5.1 Errori di sintassi

Il programma non rispetta le regole del linguaggio: una parola scritta male, una parentesi o una virgoletta non chiusa, un'indentazione sbagliata. Python se ne accorge **prima** di eseguire qualsiasi istruzione, e non esegue nulla.

```python
print("Buongiorno)
```

```text
    print("Buongiorno)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```

Il messaggio indica il file, la riga e, con il segno `^`, il punto in cui Python si è accorto del problema. L'errore vero può essere poco prima: una parentesi aperta in una riga e mai chiusa viene spesso segnalata alla riga successiva.

!!! tip "Da ricordare"
    Con molti errori di sintassi, si corregge **il primo** segnalato e si riprova: spesso gli altri ne sono una conseguenza.

### 5.2 Errori durante l'esecuzione

La sintassi è giusta, ma un'istruzione non si può eseguire: il programma si interrompe a metà con un messaggio. Le istruzioni precedenti sono state eseguite.

```python
print("prima riga")
print(10 / 0)
print("questa non viene stampata")
```

```text
prima riga
Traceback (most recent call last):
  File "prova.py", line 2, in <module>
    print(10 / 0)
ZeroDivisionError: division by zero
```

Lo stesso accade usando un nome che non esiste (`NameError`), come scrivendo `Print` con la maiuscola.

### 5.3 Errori logici

Il programma gira fino in fondo senza messaggi, ma il risultato è sbagliato: `print("Totale", 1.2 - 1.5)` al posto della somma, una formula con i termini invertiti, una riga dimenticata. Python non può accorgersene, perché il programma fa esattamente ciò che c'è scritto.

Sono gli errori più difficili da trovare, anche per chi programma da anni. Si scoprono solo confrontando l'output con i risultati attesi dei casi di prova ([capitolo 8](08-algoritmi-e-diagrammi-di-flusso.md)) e si localizzano con il debugger o stampando i valori intermedi.

| tipo | quando si manifesta | chi lo trova |
| --- | --- | --- |
| di sintassi | prima dell'esecuzione | Python, con un messaggio |
| durante l'esecuzione | a metà esecuzione: il programma si ferma | Python, con un messaggio |
| logico | mai: il risultato è solo sbagliato | chi programma, con i casi di prova |

---

## Esercizi

1. Che cosa stampa questo programma?

    ```python
    print("3 + 4")
    print(3 + 4)
    print("3", "+", 4, "=", 3 + 4)
    ```

    ??? question "Soluzione"
        ```text
        3 + 4
        7
        3 + 4 = 7
        ```
        Nella prima riga l'argomento è una stringa e viene stampato così com'è; nella seconda è un'espressione e viene stampato il suo valore; nella terza gli argomenti sono separati da spazi.

2. Scrivere un programma che stampi un rettangolo di asterischi largo 6 e alto 3, con una riga vuota prima e dopo.

    ??? question "Soluzione"
        ```python
        print()
        print("******")
        print("******")
        print("******")
        print()
        ```

3. Trovare e classificare gli errori in ciascuna riga.

    ```python
    print('Ciao")
    Print("Ciao")
    print("La somma è", 5 - 3)
    print("Media:" (4 + 6) / 2)
    ```

    ??? question "Soluzione"
        Riga 1: le virgolette non corrispondono, errore di sintassi. Riga 2: `Print` non esiste, errore durante l'esecuzione (`NameError`). Riga 3: nessun errore per Python, ma se si voleva la somma è un errore logico. Riga 4: manca la virgola dopo la stringa; Python prova a «chiamare» la stringa come se fosse una funzione e si ferma con un `TypeError` durante l'esecuzione (e un avviso di sintassi).

4. Scrivere un programma che stampi su tre righe il proprio nome, il titolo di un libro e la somma dei numeri da 1 a 5, calcolata da Python.

    ??? question "Soluzione"
        ```python
        print("Nome: Ada")
        print("Libro: Il barone rampante")
        print("Somma da 1 a 5:", 1 + 2 + 3 + 4 + 5)
        ```

---

!!! note "Vedi anche"
    [Variabili e aritmetica](10-variabili-e-aritmetica.md) — come conservare i valori per usarli più avanti nel programma.
