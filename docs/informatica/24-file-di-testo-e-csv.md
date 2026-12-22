# File di testo e CSV

Finora i dati arrivavano dalla tastiera o erano scritti nel programma, e i risultati sparivano alla chiusura. I **file** permettono di leggere grandi quantità di dati preparati altrove e di salvare i risultati in modo permanente. Questo capitolo tratta i file di testo: come aprirli, leggerli riga per riga, scomporre le righe in campi, scrivere risultati e usare il formato CSV.

!!! note "Prerequisiti"
    [Stringhe](11-stringhe.md) · [Algoritmi sulle liste](21-algoritmi-sulle-liste.md)

---

## 1. File di testo

Un **file di testo** contiene solo caratteri, organizzati in righe separate dal carattere di fine riga `"\n"`. Si apre con qualunque editor ed è il formato più semplice per scambiare dati fra programmi diversi: sono file di testo i sorgenti Python, le pagine HTML, i file CSV. Gli altri file (immagini, documenti di un elaboratore di testi, programmi eseguibili) si dicono **binari**: contengono byte che hanno senso solo per il programma che li usa.

I file di testo si distinguono a loro volta per come sono organizzati:

- **testo libero**: un romanzo, una lettera; si elabora per righe, per parole o per caratteri;
- **testo strutturato**: ogni riga è un **record** (i dati di un oggetto) diviso in **campi** da un separatore, come `Rossi;Anna;1998`. Il caso più diffuso è il formato CSV (sezione 6).

---

## 2. Aprire e chiudere un file

```python
f = open("misure.txt", "r", encoding="utf-8")
# ... lettura ...
f.close()
```

`open` restituisce un **oggetto file**, attraverso cui si legge o si scrive. Il secondo argomento è la **modalità**:

| modalità | significato | se il file non esiste | se il file esiste |
| --- | --- | --- | --- |
| `"r"` | lettura (default) | errore `FileNotFoundError` | si legge dall'inizio |
| `"w"` | scrittura | viene creato | **viene svuotato** |
| `"a"` | aggiunta in fondo | viene creato | si scrive dopo il contenuto esistente |

!!! warning "Attenzione"
    Aprire in modalità `"w"` cancella subito il contenuto del file, prima ancora di scrivere qualcosa. Aprire per errore in `"w"` il file da cui si volevano leggere i dati significa perderli.

### 2.1 La codifica

Un file di testo è una sequenza di byte che va interpretata con una codifica ([capitolo 5](05-codifica-dei-caratteri.md)). Se non la si indica, fino alla versione 3.14 Python usa quella predefinita del sistema operativo, che non è la stessa su tutti i computer: un file con lettere accentate scritto su un sistema può apparire con caratteri strani su un altro. Dalla versione 3.15 la codifica predefinita è UTF-8 ovunque. Conviene comunque indicare **sempre** `encoding="utf-8"`, la codifica oggi più diffusa: il programma si comporta allo stesso modo con qualunque versione.

### 2.2 Dove si trova il file

Un nome semplice come `"misure.txt"` viene cercato nella **cartella di lavoro**, cioè la cartella da cui è stato avviato Python, che non sempre coincide con quella del programma: gli ambienti di sviluppo hanno di solito un'impostazione per scegliere. Se il file non viene trovato, si ottiene `FileNotFoundError`.

Si può anche indicare un **percorso**: relativo alla cartella di lavoro, come `"dati/misure.txt"`, o assoluto. Su Windows i percorsi usano la barra rovesciata, che nelle stringhe Python introduce le sequenze di escape (`"\n"`, `"\t"`…): `"C:\nuovi\dati.txt"` contiene un a capo! Si scrive `"C:\\nuovi\\dati.txt"`, oppure si usa la barra normale `"C:/nuovi/dati.txt"`, che Python accetta anche su Windows.

### 2.3 Chiudere: l'istruzione `with`

Un file aperto va chiuso con `close()`: in scrittura, parte dei dati resta in memoria in attesa di essere scritta e arriva sul disco solo alla chiusura. Per non dimenticarsene si usa l'istruzione `with`, che chiude il file automaticamente alla fine del blocco, anche se nel frattempo si verifica un errore:

```python
with open("misure.txt", "r", encoding="utf-8") as f:
    for riga in f:
        print(riga, end="")
# qui il file è già chiuso
```

!!! tip "Da ricordare"
    Si apre un file con `with open(nome, modalità, encoding="utf-8") as f:` e si lavora sul file solo dentro il blocco.

---

## 3. Leggere

### 3.1 Riga per riga

Un oggetto file aperto in lettura si comporta come una sequenza di righe, e il modo più semplice di leggerlo è un `for`:

```python
with open("misure.txt", encoding="utf-8") as f:
    for riga in f:
        ...
```

Ogni `riga` è una stringa che **termina con `"\n"`** (tranne, a volte, l'ultima). Quasi sempre il fine riga va tolto prima di usare la riga:

| metodo | effetto |
| --- | --- |
| `riga.rstrip("\n")` | toglie solo il fine riga |
| `riga.rstrip()` | toglie fine riga e spazi a destra |
| `riga.strip()` | toglie spazi e fine riga da entrambe le parti |
| `riga.strip(".,;")` | toglie i caratteri indicati da entrambe le parti |

Come con `input`, ciò che si legge è sempre una **stringa**: i numeri vanno convertiti con `int` o `float`.

Esempio: il file `misure.txt` contiene una temperatura per riga.

```text
18.5
21.0
19.75
22.5
```

```python
temperature = []
with open("misure.txt", encoding="utf-8") as f:
    for riga in f:
        temperature.append(float(riga))     # float ignora gli spazi e il "\n"

print(f"{len(temperature)} misure, media {sum(temperature) / len(temperature):.2f}")
```

```text
4 misure, media 20.44
```

### 3.2 `readline`

`f.readline()` legge **una** riga, dalla posizione corrente fino al `"\n"` compreso, e avanza. Alla fine del file restituisce la stringa vuota `""`. Una riga vuota nel mezzo del file invece vale `"\n"`, quindi non si confonde con la fine.

`readline` serve quando non si vogliono trattare tutte le righe allo stesso modo, per esempio una prima riga d'intestazione seguita dai dati, o record che occupano più righe:

```python
with open("misure.txt", encoding="utf-8") as f:
    intestazione = f.readline()      # la prima riga, letta a parte
    for riga in f:                   # il for prosegue dalla seconda
        ...
```

### 3.3 Tutto il file in una volta

| metodo | risultato |
| --- | --- |
| `f.read()` | l'intero file in un'unica stringa |
| `f.read(n)` | i prossimi `n` caratteri (`""` alla fine del file) |
| `f.readlines()` | la lista delle righe, ciascuna con il suo `"\n"` |
| `f.read().splitlines()` | la lista delle righe, senza `"\n"` |

Leggere tutto è comodo per file piccoli; per file molto grandi il `for` riga per riga occupa meno memoria, perché tiene una sola riga alla volta.

---

## 4. Scrivere

```python
with open("risultati.txt", "w", encoding="utf-8") as out:
    out.write("Media delle misure\n")
    out.write(f"{media:.2f}\n")
```

`write` scrive esattamente la stringa che riceve: **non** va a capo da sola e accetta solo stringhe, quindi i numeri vanno formattati, di solito con una f-string ([capitolo 12](12-input-e-output-formattato.md)).

In alternativa si può usare `print` con l'argomento `file`, che converte e va a capo come al solito:

```python
print("Media:", media, file=out)
```

`out.writelines(lista)` scrive tutte le stringhe di una lista, senza aggiungere fine riga.

---

## 5. Scomporre le righe

### 5.1 Parole

Il metodo `split()` senza argomenti divide una stringa nelle sue parole, usando come separatore qualunque sequenza di spazi, tabulazioni e fine riga:

```python
"  il gatto   nero\n".split()        # ['il', 'gatto', 'nero']
```

La punteggiatura resta attaccata alle parole (`"nero,"`): si toglie con `strip`. Esempio: contare le parole di un testo più lunghe di 8 lettere.

```python
lunghe = 0
with open("racconto.txt", encoding="utf-8") as f:
    for riga in f:
        for parola in riga.split():
            parola = parola.strip(".,;:!?«»\"'()")
            if len(parola) > 8:
                lunghe = lunghe + 1
print(lunghe)
```

### 5.2 Campi

In un file strutturato ogni riga si divide nei campi con `split(separatore)`. Con un separatore esplicito i campi vuoti vengono conservati, e gli spazi non vengono tolti:

```python
"Rossi;Anna;;1998".split(";")       # ['Rossi', 'Anna', '', '1998']
"a, b".split(",")                   # ['a', ' b']: lo spazio resta
```

Lo schema tipico, con lo spacchettamento ([capitolo 22](22-tuple-e-comprehension.md)):

```python
for riga in f:
    cognome, nome, anno = riga.rstrip("\n").split(";")
    anno = int(anno)
```

`split` accetta un secondo argomento, il numero massimo di divisioni, contate da sinistra. La variante `rsplit` le conta da destra: `"Lago di Garda 370".rsplit(" ", 1)` divide solo all'**ultimo** spazio e dà `['Lago di Garda', '370']`, utile quando l'ultimo campo è un numero e il primo può contenere spazi.

### 5.3 Esempio completo

Il file `uscite.txt` registra le uscite in bicicletta: data, chilometri e minuti, separati da punto e virgola.

```text
2026-03-01;42.5;105
2026-03-08;18.0;50
2026-03-15;61.2;160
```

Vogliamo scrivere un file `velocita.txt` con la velocità media di ogni uscita, ben incolonnata, e in fondo il totale dei chilometri.

Prima di scrivere codice conviene fissare alcune scelte:

- **al volo o in memoria?** Ogni uscita si elabora da sola e il totale è una somma: basta elaborare una riga alla volta, senza conservare tutto in una lista;
- **quali file?** Uno in lettura, uno in scrittura; i nomi come costanti;
- **come leggere?** Un record per riga, campi separati da `;`: un `for` sul file e `split(";")`.

```python
INGRESSO = "uscite.txt"
USCITA = "velocita.txt"

totale_km = 0
with open(INGRESSO, encoding="utf-8") as f, open(USCITA, "w", encoding="utf-8") as out:
    for riga in f:
        data, km, minuti = riga.rstrip("\n").split(";")
        km = float(km)
        velocita = km / (int(minuti) / 60)
        out.write(f"{data}  {km:6.1f} km  {velocita:5.1f} km/h\n")
        totale_km = totale_km + km
    out.write(f"Totale: {totale_km:.1f} km\n")
```

```text
2026-03-01    42.5 km   24.3 km/h
2026-03-08    18.0 km   21.6 km/h
2026-03-15    61.2 km   23.0 km/h
Totale: 121.7 km
```

Un solo `with` può aprire più file, separati da virgole. Se fosse servito, per esempio, stampare le uscite più veloci della media, si sarebbero dovuti prima leggere tutti i dati in una lista, perché la media si conosce solo alla fine.

---

## 6. File CSV

**CSV** (*comma-separated values*, valori separati da virgole) è il formato più comune per le tabelle in un file di testo: una riga per record, i campi separati da un delimitatore. I fogli di calcolo lo leggono e lo scrivono direttamente. Spesso la prima riga contiene i nomi delle colonne.

```text
titolo,autore,anno
Il barone rampante,Italo Calvino,1957
"Uno, nessuno e centomila",Luigi Pirandello,1926
```

L'ultima riga mostra il problema: un campo che contiene il delimitatore va racchiuso fra virgolette, e `split(",")` lo spezzerebbe in due. Il delimitatore poi non è sempre la virgola: nei paesi dove la virgola è il separatore decimale, come l'Italia, si usa spesso il punto e virgola.

Il modulo `csv` gestisce tutti questi casi:

```python
import csv

with open("libri.csv", encoding="utf-8", newline="") as f:
    lettore = csv.reader(f)
    intestazione = next(lettore)         # salta la riga con i nomi delle colonne
    for titolo, autore, anno in lettore:
        print(f"{titolo} ({anno})")
```

```text
Il barone rampante (1957)
Uno, nessuno e centomila (1926)
```

- `csv.reader(f)` produce, per ogni riga, la **lista dei campi** (sempre stringhe), con le virgolette già tolte;
- `next(lettore)` legge una riga sola: qui serve a scartare l'intestazione;
- `csv.reader(f, delimiter=";")` usa un altro delimitatore;
- `list(csv.reader(f))` legge tutto il file in una tabella ([capitolo 23](23-tabelle.md));
- `newline=""` in `open` lascia al modulo `csv` la gestione dei fine riga, come raccomanda la documentazione.

Per scrivere si usa `csv.writer`, il cui metodo `writerow` riceve la lista dei campi e aggiunge virgolette e fine riga dove servono:

```python
with open("riepilogo.csv", "w", encoding="utf-8", newline="") as out:
    scrittore = csv.writer(out)
    scrittore.writerow(["categoria", "totale"])
    scrittore.writerow(["cancelleria", 125.4])
```

!!! info "Approfondimento"
    `csv.DictReader` legge ogni riga come un dizionario che ha per chiavi i nomi della riga d'intestazione: `riga["anno"]` invece di `riga[2]`. Il codice resta corretto anche se le colonne cambiano ordine ([capitolo 27](27-dizionari.md)).

---

## Esercizi

1. Scrivere un programma che, dato il nome di un file, stampa il numero di righe, di parole e di caratteri che contiene.

    ??? question "Soluzione"
        ```python
        nome = input("Nome del file: ")
        righe = 0
        parole = 0
        caratteri = 0
        with open(nome, encoding="utf-8") as f:
            for riga in f:
                righe = righe + 1
                parole = parole + len(riga.split())
                caratteri = caratteri + len(riga)
        print(righe, parole, caratteri)
        ```
        I caratteri contano anche i `"\n"`.

2. Scrivere un programma che copia un file di testo in un altro, numerando le righe: `1: ...`, `2: ...`. Le righe vuote vanno copiate ma non numerate.

    ??? question "Soluzione"
        ```python
        with open("testo.txt", encoding="utf-8") as f, \
             open("numerato.txt", "w", encoding="utf-8") as out:
            n = 0
            for riga in f:
                riga = riga.rstrip("\n")
                if riga.strip() == "":
                    out.write("\n")
                else:
                    n = n + 1
                    out.write(f"{n}: {riga}\n")
        ```
        La barra rovesciata in fondo alla prima riga permette di continuare l'istruzione sulla riga successiva.

3. Il file `voti.txt` contiene righe come `Bianchi Luca 27`: cognome, nome e voto, separati da spazi. Alcuni cognomi sono formati da due parole (`De Luca Marta 30`). Stampare il nome completo di chi ha il voto più alto.

    ??? question "Soluzione"
        Il voto è sempre l'ultimo campo: si divide all'ultimo spazio.
        ```python
        migliore = ""
        voto_max = -1
        with open("voti.txt", encoding="utf-8") as f:
            for riga in f:
                persona, voto = riga.rstrip("\n").rsplit(" ", 1)
                if int(voto) > voto_max:
                    voto_max = int(voto)
                    migliore = persona
        print(migliore, voto_max)
        ```

4. Che cosa c'è di sbagliato in questo programma, che dovrebbe aggiungere una riga a un registro?

    ```python
    out = open("registro.txt", "w")
    out.write("Nuovo accesso")
    ```

    ??? question "Soluzione"
        Tre problemi: la modalità `"w"` cancella il registro esistente (serve `"a"`); manca `"\n"`, quindi le righe successive si attaccherebbero a questa; il file non viene chiuso (meglio `with`). Inoltre manca `encoding="utf-8"`.

5. Il file `spese.csv` usa il punto e virgola come delimitatore e ha l'intestazione `data;descrizione;importo`. Scrivere un programma che crea `grandi.csv`, con la stessa intestazione e solo le righe con importo superiore a 100.

    ??? question "Soluzione"
        ```python
        import csv

        with open("spese.csv", encoding="utf-8", newline="") as f, \
             open("grandi.csv", "w", encoding="utf-8", newline="") as out:
            lettore = csv.reader(f, delimiter=";")
            scrittore = csv.writer(out, delimiter=";")
            scrittore.writerow(next(lettore))          # copia l'intestazione
            for riga in lettore:
                if float(riga[2]) > 100:
                    scrittore.writerow(riga)
        ```

---

!!! note "Vedi anche"
    [Eccezioni](25-eccezioni.md) — che cosa fare quando il file non esiste o contiene dati sbagliati.
