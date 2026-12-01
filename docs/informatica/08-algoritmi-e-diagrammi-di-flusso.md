# Algoritmi e diagrammi di flusso

Prima di scrivere una riga di Python bisogna sapere che cosa si vuole far fare al calcolatore, passo per passo. Questo capitolo definisce che cos'è un algoritmo, mostra due modi di descriverlo con precisione (lo pseudocodice e i diagrammi di flusso), propone un metodo per affrontare un problema nuovo e spiega come si controlla che un programma funzioni.

!!! note "Prerequisiti"
    [Calcolatori e programmi](01-calcolatori-e-programmi.md)

---

## 1. Che cos'è un algoritmo

Un **algoritmo** è una descrizione passo per passo di come risolvere un problema. È una sequenza ordinata di azioni: l'ordine conta, come in una ricetta o nelle istruzioni di montaggio di un mobile.

!!! tip "Da ricordare"
    Un algoritmo deve essere:
    - **non ambiguo**: ogni passo è preciso e non lascia nulla all'interpretazione di chi lo esegue;
    - **eseguibile**: ogni passo si può davvero compiere, con i mezzi a disposizione;
    - **finito**: dopo un numero finito di passi termina.

Un esempio dalla vita quotidiana, cercare una parola in un dizionario cartaceo:

1. apri il dizionario circa a metà;
2. se la parola è nella pagina aperta, leggi la definizione e fermati;
3. se la parola viene prima nell'ordine alfabetico, considera solo la metà sinistra; altrimenti solo la metà destra;
4. apri la parte che hai tenuto circa a metà e torna al passo 2.

Contiene già tutti gli ingredienti di un programma: passi in **sequenza**, **scelte** («se… altrimenti») e **ripetizioni** («torna al passo 2»). E pone le domande giuste: che cosa succede se la parola non c'è? (Il passo 3 deve prevedere il caso in cui la parte rimasta è vuota, altrimenti l'algoritmo non termina.)

!!! warning "Attenzione"
    Quello che è ovvio per una persona non lo è per un calcolatore. Un algoritmo per una macchina non può contare su «buon senso»: ogni caso, compresi quelli strani (dati mancanti, valori uguali, elenchi vuoti), va previsto esplicitamente.

Alcuni algoritmi li conosciamo da sempre: calcolare l'area di un rettangolo, trovare l'ipotenusa con il teorema di Pitagora. Altri richiedono più passi: risolvere un'equazione di secondo grado, trovare il massimo comun divisore di due numeri, simulare il volo di un drone.

---

## 2. Un metodo per affrontare un problema

Davanti a un problema nuovo conviene procedere in quest'ordine, senza saltare passi.

1. **Capire che cosa entra e che cosa esce.** Quali dati ho a disposizione, esattamente? Che risultato devo produrre? Come capirò se è giusto? Conviene scrivere subito un esempio concreto, con numeri inventati, e calcolare a mano il risultato atteso.
2. **Decidere come organizzare i dati.** Un solo valore, un elenco, una tabella, coppie nome-valore? La scelta dipende da che cosa ci si deve fare dopo: per calcolare una media basta un elenco di numeri, per sapere *chi* ha preso il voto più alto servono anche i nomi.
3. **Scrivere i passi**, in italiano o in pseudocodice, senza preoccuparsi della sintassi di Python. Poi «eseguirli» a mano sull'esempio del punto 1.
4. **Solo alla fine, tradurre in codice.** Se i punti precedenti sono fatti bene, questo è il passaggio più semplice.

Se l'esecuzione a mano o il programma danno un risultato sbagliato, si torna ai punti 2 e 3: quasi sempre l'errore è nel ragionamento, non nella sintassi.

!!! tip "Da ricordare"
    Se non si sa risolvere un problema a mano, su un esempio piccolo, non si riuscirà a scrivere il programma che lo risolve.

Una regola utile per questa fase: immaginare di avere solo **un foglio e una penna**. Tutto quello che bisogna ricordare va scritto sul foglio. Le cose scritte sul foglio diventeranno le variabili del programma.

---

## 3. Pseudocodice

Lo **pseudocodice** è una via di mezzo fra il linguaggio naturale e un linguaggio di programmazione: frasi in italiano, ma con la struttura precisa di un programma (passi numerati o indentati, «se… altrimenti», «ripeti finché»). Non ha regole fisse; deve solo essere chiaro e non ambiguo.

### 3.1 Esempio: il massimo di tre numeri

**Problema.** Dati tre numeri $a$, $b$, $c$, trovare il più grande.

**Soluzione informale.** Tengo da parte il primo, poi lo confronto con gli altri e lo sostituisco ogni volta che ne trovo uno più grande.

**Pseudocodice.**

```text
massimo ← a
se b > massimo allora massimo ← b
se c > massimo allora massimo ← c
il risultato è massimo
```

Che cosa succede se due numeri sono uguali? Il confronto stretto `>` lascia il primo trovato, e il risultato è comunque corretto: il valore massimo è quello. Porsi domande come questa fa parte del lavoro.

### 3.2 Esempio: il massimo comun divisore

**Problema.** Dati due interi positivi $a$ e $b$, trovare il loro MCD.

**Soluzione informale.** Il MCD è il più grande intero che divide sia $a$ sia $b$. Basta provare tutti i candidati, partendo dal più grande possibile, cioè il minore fra $a$ e $b$, e scendendo.

```text
d ← il minore fra a e b
finché d non divide a oppure d non divide b:
    d ← d − 1
il risultato è d
```

L'algoritmo termina sempre: al peggio $d$ arriva a 1, che divide tutto. Non è il metodo più veloce (quello di Euclide è molto migliore), ma è corretto, ed è il primo che viene in mente partendo dalla definizione.

### 3.3 Esempio: scegliere fra due offerte

**Problema.** Per andare in palestra ci sono due possibilità: l'abbonamento annuale costa 380 € più 1 € per ogni ingresso; senza abbonamento ogni ingresso costa 9 €. Dato il numero di ingressi previsti in un anno, quale conviene?

Dati in ingresso: il numero di ingressi $n$. Le tariffe sono costanti del problema. Risultato: l'opzione più economica (e quanto si spende).

Si scompone in sotto-problemi: per decidere servono i due costi totali, e ciascuno è facile da calcolare.

```text
leggi n
costo_abbonamento ← 380 + 1 × n
costo_ingressi ← 9 × n
se costo_abbonamento < costo_ingressi:
    scrivi "conviene l'abbonamento", costo_abbonamento
altrimenti:
    scrivi "conviene pagare a ingresso", costo_ingressi
```

Verifica a mano: con $n = 30$, abbonamento 410 €, ingressi 270 €: conviene pagare a ingresso. Con $n = 60$: 440 € contro 540 €: conviene l'abbonamento. Il punto di pareggio è $380 + n = 9n$, cioè $n = 47{,}5$.

### 3.4 Esempio con una ripetizione

**Problema.** Su un conto si versano 150 € al mese e la banca non dà interessi. Partendo da 400 €, dopo quanti mesi si superano 2000 €?

Lo si può risolvere a mano con una tabella, aggiungendo una riga per mese finché il saldo non supera la soglia. L'algoritmo fa esattamente questo:

```text
mesi ← 0
saldo ← 400
finché saldo ≤ 2000:
    mesi ← mesi + 1
    saldo ← saldo + 150
il risultato è mesi
```

| mesi | saldo |
| --- | --- |
| 0 | 400 |
| 1 | 550 |
| … | … |
| 10 | 1900 |
| 11 | 2050 |

Risultato: 11 mesi. (Con la formula: servono almeno $1600 / 150 \approx 10{,}7$ versamenti, quindi 11.)

---

## 4. Diagrammi di flusso

Un **diagramma di flusso** (in inglese *flowchart*) descrive un algoritmo con un disegno: blocchi per le azioni, frecce per l'ordine in cui si eseguono.

| blocco | forma | significato |
| --- | --- | --- |
| inizio / fine | ovale | dove parte e dove termina l'algoritmo |
| ingresso / uscita | parallelogramma | leggere un dato, scrivere un risultato |
| azione | rettangolo | un calcolo, un'assegnazione |
| decisione | rombo | una condizione con due uscite, vero e falso |

Il problema della palestra diventa:

```mermaid
flowchart TD
    A([Inizio]) --> B[/Leggi n/]
    B --> C["costo_abb ← 380 + n<br/>costo_ing ← 9 × n"]
    C --> D{"costo_abb < costo_ing?"}
    D -- vero --> E[/"Scrivi: abbonamento"/]
    D -- falso --> F[/"Scrivi: a ingresso"/]
    E --> G([Fine])
    F --> G
```

E il problema del conto, con la ripetizione, diventa un diagramma in cui una freccia torna indietro:

```mermaid
flowchart TD
    A([Inizio]) --> B["mesi ← 0<br/>saldo ← 400"]
    B --> C{"saldo ≤ 2000?"}
    C -- vero --> D["mesi ← mesi + 1<br/>saldo ← saldo + 150"]
    D --> C
    C -- falso --> E[/Scrivi mesi/]
    E --> F([Fine])
```

### 4.1 Regole per diagrammi leggibili

- Le frecce collegano **blocchi**, mai altre frecce.
- Ogni rombo ha esattamente due uscite, etichettate.
- Ogni ramo di una decisione può contenere altre azioni e altre decisioni.
- I rami di una decisione **non si incrociano** e non si entra mai «di lato» in un ramo dall'esterno: ogni ramo si chiude e si ricongiunge con gli altri prima di proseguire.

L'ultima regola è la più importante. Un diagramma in cui le frecce saltano da un ramo all'altro è difficile da seguire e si traduce male in codice. Un diagramma **strutturato**, fatto solo di sequenze, scelte e ripetizioni annidate le une nelle altre, si traduce invece direttamente in Python.

### 4.2 Decisioni con più alternative

Il biglietto di un museo costa 12 €. I bambini sotto i 6 anni entrano gratis, i ragazzi fino a 17 anni pagano 5 €, chi ha 65 anni o più paga 7 €.

Ci sono quattro alternative: si ottengono con decisioni in cascata, ognuna nel ramo «falso» della precedente.

```mermaid
flowchart TD
    A([Inizio]) --> B[/Leggi età/]
    B --> C{"età < 6?"}
    C -- vero --> P1["prezzo ← 0"]
    C -- falso --> D{"età < 18?"}
    D -- vero --> P2["prezzo ← 5"]
    D -- falso --> E{"età ≥ 65?"}
    E -- vero --> P3["prezzo ← 7"]
    E -- falso --> P4["prezzo ← 12"]
    P1 --> Z[/Scrivi prezzo/]
    P2 --> Z
    P3 --> Z
    P4 --> Z
    Z --> F([Fine])
```

Ogni ramo calcola solo il prezzo; la stampa è una sola, dopo che i rami si sono ricongiunti.

### 4.3 Pseudocodice o diagramma?

| | pseudocodice | diagramma di flusso |
| --- | --- | --- |
| pregi | si scrive in fretta; è vicino al codice finale | si vede a colpo d'occhio la struttura delle scelte e delle ripetizioni |
| difetti | per algoritmi lunghi la struttura si legge peggio | bisogna conoscere il significato dei blocchi; diventa ingombrante per algoritmi grandi o molto astratti |

Si può disegnare a mano o con programmi di disegno di diagrammi; esistono anche programmi didattici che controllano la struttura del diagramma e lo eseguono passo per passo.

---

## 5. Casi di prova

Un programma che funziona sull'esempio usato per scriverlo non è per questo corretto. Va **collaudato** (*testato*).

!!! tip "Da ricordare"
    Un **caso di prova** (*test case*) è un insieme di dati in ingresso, insieme al risultato che il programma deve produrre con quei dati.

Nessun insieme di prove garantisce che un programma sia corretto in tutti i casi, ma un buon insieme le mette alla prova in modo sistematico.

- **Una prova per ogni ramo.** Ogni alternativa del programma deve essere percorsa almeno una volta. Per il museo servono almeno quattro età: una per fascia.
- **Valori al confine.** Gli errori si annidano ai bordi delle condizioni: per il museo, 5, 6, 17, 18, 64 e 65 anni. È lì che si scopre se si è scritto `<` invece di `≤`.
- **Valori speciali.** Lo zero, l'uno, numeri molto grandi, un elenco vuoto, un elenco con un solo elemento.
- **Dati non validi.** Un'età negativa, una parola dove serviva un numero, un campo vuoto. Il programma deve accorgersene invece di produrre un risultato insensato.

Il momento migliore per scrivere i casi di prova è **prima** di scrivere il programma, al passo 1 del metodo del §2: costringe a chiarire che cosa deve fare il programma nei casi limite.

### 5.1 Stimare i tempi

Quando si deve consegnare un programma conviene stimare quanto tempo richiederà ogni fase: progettare l'algoritmo, preparare i casi di prova, scrivere il codice, collaudarlo e correggerlo. All'inizio le stime saranno imprecise, quasi sempre per difetto: conviene lasciare un margine per gli imprevisti, che arrivano sempre.

---

## Esercizi

1. Scrivere in pseudocodice un algoritmo che, dato un intero positivo $n$, dica se è pari o dispari, usando solo sottrazioni e confronti.

    ??? question "Soluzione"
        ```text
        finché n ≥ 2:
            n ← n − 2
        se n = 0 allora scrivi "pari" altrimenti scrivi "dispari"
        ```
        Termina perché $n$ diminuisce a ogni passo. Con $n = 7$: 7, 5, 3, 1 → dispari.

2. Un negozio fa lo sconto del 10 % sulle spese superiori a 50 € e del 20 % su quelle superiori a 100 €. Scrivere l'algoritmo che, letto l'importo, scrive il prezzo da pagare, e disegnarne il diagramma di flusso. Quali casi di prova si sceglierebbero?

    ??? question "Soluzione"
        ```text
        leggi importo
        se importo > 100 allora prezzo ← importo × 0,80
        altrimenti se importo > 50 allora prezzo ← importo × 0,90
        altrimenti prezzo ← importo
        scrivi prezzo
        ```
        Il diagramma ha due rombi in cascata, come quello del museo (§4.2). Prima si controlla la soglia più alta: se si controllasse prima «> 50», anche 120 € avrebbe solo il 10 %.
        Casi di prova: 30 (nessuno sconto), 75 (10 %), 150 (20 %), e i confini 50, 50,01, 100, 100,01. Fra i dati non validi: un importo negativo.

3. Un'aula ha $p$ posti e ogni fila ne contiene $f$. Scrivere l'algoritmo che calcola quante file sono completamente piene e quanti posti ci sono nell'ultima fila incompleta. Eseguirlo a mano con $p = 130$, $f = 12$.

    ??? question "Soluzione"
        File piene: parte intera di $p / f$. Posti nell'ultima fila: il resto della divisione $p - f \times \text{file piene}$. Con 130 e 12: 10 file piene, $130 - 120 = 10$ posti nell'ultima. Se il resto è 0, non c'è una fila incompleta: va previsto.

4. Scrivere l'algoritmo che, letti uno alla volta i prezzi degli articoli di uno scontrino (terminati da uno 0), calcola quanti articoli ci sono, il totale, il prezzo più alto e quello più basso.

    ??? question "Soluzione"
        ```text
        conta ← 0
        totale ← 0
        leggi prezzo
        massimo ← prezzo
        minimo ← prezzo
        finché prezzo ≠ 0:
            conta ← conta + 1
            totale ← totale + prezzo
            se prezzo > massimo allora massimo ← prezzo
            se prezzo < minimo allora minimo ← prezzo
            leggi prezzo
        scrivi conta, totale, massimo, minimo
        ```
        Il primo prezzo inizializza massimo e minimo: inizializzarli a 0 renderebbe sbagliato il minimo. Caso speciale: se il primo valore è già 0 lo scontrino è vuoto, e massimo e minimo non hanno senso (vanno scritti solo se `conta > 0`).

5. Nel problema del conto (§3.4), che cosa succederebbe se il versamento mensile fosse 0? Come si può modificare l'algoritmo per evitare il problema?

    ??? question "Soluzione"
        Il saldo non crescerebbe mai e il ciclo non terminerebbe: l'algoritmo non rispetterebbe la proprietà di finitezza. Si aggiunge un controllo prima del ciclo: se il versamento è 0 (o negativo) e il saldo iniziale è già sotto la soglia, si scrive che la soglia non sarà mai raggiunta.

---

!!! note "Vedi anche"
    [Il primo programma in Python](09-primo-programma-in-python.md) — gli strumenti per tradurre un algoritmo in un programma che gira davvero.
