# Algoritmi e diagrammi di flusso

Un calcolatore non capisce che cosa vogliamo: esegue soltanto passi. Prima di scrivere codice bisogna quindi avere chiari quei passi, uno per uno. Questo capitolo spiega che cos'è un algoritmo, da quali tre costruzioni è fatto ogni algoritmo, come lo si disegna con un diagramma di flusso e come lo si scrive in pseudocodice. Poi segue un problema dall'inizio alla fine e mostra come scegliere le prove che lo mettono in difficoltà.

!!! note "Prerequisiti"
    [Calcolatori e programmi](01-calcolatori-e-programmi.md)

---

## 1. Che cos'è un algoritmo

Un **algoritmo** è un procedimento descritto passo per passo, così preciso che chiunque, anche una macchina, possa seguirlo senza dover indovinare niente e ottenere il risultato.

!!! tip "Da ricordare"
    Un algoritmo deve essere:

    - **non ambiguo**: ogni passo è preciso e non lascia nulla all'interpretazione di chi lo esegue;
    - **eseguibile**: ogni passo si può davvero compiere, con i mezzi a disposizione;
    - **finito**: dopo un numero finito di passi termina.

Un esempio dalla vita quotidiana: cercare una parola in un dizionario cartaceo.

1. apri il dizionario circa a metà;
2. se la parola è nella pagina aperta, leggi la definizione e fermati;
3. se la parola viene prima nell'ordine alfabetico, considera solo la metà sinistra; altrimenti solo la metà destra;
4. apri la parte che hai tenuto circa a metà e torna al passo 2.

Sembra completo, ma una persona lo esegue bene soprattutto perché sa già cosa fare quando le cose vanno storte. Che cosa succede se la parola non c'è? La parte da considerare si restringe sempre di più finché non resta niente, e il passo 4 chiede di aprire «a metà» un insieme vuoto di pagine. Per essere un vero algoritmo, il passo 3 deve prevedere questo caso: «se non resta nessuna pagina, la parola non c'è: fermati».

!!! warning "Attenzione"
    Un calcolatore non ha buon senso. Ogni caso particolare (dati mancanti, valori uguali, elenchi vuoti, divisioni per zero) deve essere previsto da chi scrive l'algoritmo, perché la macchina non lo farà al posto suo.

---

## 2. Tre mattoni: sequenza, scelta, ripetizione

L'algoritmo del dizionario usa tre modi diversi di andare avanti, e sono gli unici che servono.

- **Sequenza**: un passo dopo l'altro, nell'ordine scritto (dal passo 1 al passo 2).
- **Scelta**: in base a una condizione si fa una cosa oppure un'altra (passo 3: metà sinistra o metà destra).
- **Ripetizione**: un gruppo di passi si ripete finché vale una condizione (il «torna al passo 2»).

!!! tip "Da ricordare"
    Qualunque algoritmo si può scrivere combinando sequenze, scelte e ripetizioni, mettendo l'una dentro l'altra. È il principio della **programmazione strutturata**, e Python ha un'istruzione per ciascun mattone: le righe una sotto l'altra, `if` ([capitolo 13](13-istruzione-if.md)), `while` e `for` ([capitoli 15](15-ciclo-while.md) e [16](16-ciclo-for-e-algoritmi-con-cicli.md)).

Ogni mattone ha **un solo ingresso e una sola uscita**: si entra dall'alto, si esce dal basso, e ciò che succede dentro non tocca il resto. È questa proprietà che permette di mettere un mattone dentro l'altro senza creare confusione, ed è la regola da rispettare anche quando si disegna.

---

## 3. Diagrammi di flusso

Un **diagramma di flusso** (in inglese *flowchart*) disegna un algoritmo: ogni passo è un blocco, e le frecce dicono in che ordine si eseguono i blocchi.

| blocco | forma | significato |
| --- | --- | --- |
| inizio / fine | ovale | dove parte e dove termina l'algoritmo |
| ingresso / uscita | parallelogramma | leggere un dato, scrivere un risultato |
| azione | rettangolo | un calcolo, un'assegnazione |
| decisione | rombo | una condizione con due uscite, vero e falso |

### 3.1 Una scelta con più alternative

Il biglietto di un museo costa 12 €. I bambini sotto i 6 anni entrano gratis, i ragazzi fino a 17 anni pagano 5 €, chi ha 65 anni o più paga 7 €.

Le alternative sono quattro, ma un rombo ne ha solo due. Si mettono allora i rombi in cascata: ogni nuova domanda sta nel ramo «falso» della precedente.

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

L'ordine delle domande conta: al secondo rombo si arriva solo se l'età è almeno 6, quindi «età < 18» individua proprio la fascia 6-17. Ogni ramo calcola soltanto il prezzo, e la stampa è una sola, in fondo, dove i rami si sono ricongiunti.

### 3.2 Una ripetizione

Una ripetizione si riconosce subito nel disegno: è una freccia che torna indietro, verso un rombo già incontrato.

**Problema.** Una pallina cade da 2 m e a ogni rimbalzo risale ai tre quarti dell'altezza precedente. Dopo quanti rimbalzi l'altezza scende sotto i 10 cm?

```mermaid
flowchart TD
    A([Inizio]) --> B["altezza ← 2<br/>rimbalzi ← 0"]
    B --> C{"altezza ≥ 0,10?"}
    C -- vero --> D["altezza ← altezza × 0,75<br/>rimbalzi ← rimbalzi + 1"]
    D --> C
    C -- falso --> E[/Scrivi rimbalzi/]
    E --> F([Fine])
```

Eseguendolo a mano: 1,5 m, 1,125 m, 0,844 m, … 0,113 m al decimo rimbalzo, 0,084 m all'undicesimo. Risultato: **11 rimbalzi**.

### 3.3 Diagrammi strutturati

Un diagramma si legge e si traduce bene in codice quando è fatto solo dei tre mattoni del §2, ciascuno con un ingresso e un'uscita. In pratica:

- una freccia arriva sempre a un blocco, mai a metà di un'altra freccia;
- un rombo ha esattamente due uscite, etichettate «vero» e «falso»;
- dentro un ramo può esserci qualunque cosa, anche altri rombi, ma il ramo deve chiudersi e ricongiungersi con l'altro prima di proseguire;
- in una ripetizione la freccia di ritorno torna al rombo che la controlla, non a un punto qualsiasi.

Un diagramma che non rispetta queste regole, con frecce che saltano da un ramo all'altro, si chiama scherzosamente «a spaghetti»: funziona magari lo stesso, ma per capire che cosa fa bisogna seguire ogni filo a mano.

---

## 4. Pseudocodice

Lo **pseudocodice** descrive un algoritmo per iscritto: frasi in italiano, ma con la forma di un programma. I passi si scrivono uno per riga, le scelte con «se… altrimenti», le ripetizioni con «finché», e ciò che sta dentro una scelta o una ripetizione si sposta a destra (**indentazione**). Non ha regole fisse, basta che non sia ambiguo; qui si usa la freccia `←` per «assegna».

Rispetto al disegno ha un vantaggio pratico: si scrive in fretta, si corregge facilmente ed è già molto vicino al codice Python. Il disegno, d'altra parte, fa vedere a colpo d'occhio come sono annidate scelte e ripetizioni. Per algoritmi brevi vanno bene entrambi; per algoritmi lunghi lo pseudocodice è più pratico.

### 4.1 Solo sequenza: convertire un tempo

**Problema.** Un cronometro misura un tempo in secondi. Scriverlo in ore, minuti e secondi.

```text
leggi totale
ore ← parte intera di totale / 3600
resto ← totale − ore × 3600
minuti ← parte intera di resto / 60
secondi ← resto − minuti × 60
scrivi ore, minuti, secondi
```

Con 7384 s: 2 ore (7200 s), restano 184 s, cioè 3 minuti e 4 secondi.

### 4.2 La pallina e il museo in pseudocodice

La pallina del §3.2 diventa:

```text
altezza ← 2
rimbalzi ← 0
finché altezza ≥ 0,10:
    altezza ← altezza × 0,75
    rimbalzi ← rimbalzi + 1
scrivi rimbalzi
```

e il museo del §3.1:

```text
leggi età
se età < 6:
    prezzo ← 0
altrimenti se età < 18:
    prezzo ← 5
altrimenti se età ≥ 65:
    prezzo ← 7
altrimenti:
    prezzo ← 12
scrivi prezzo
```

Il contenuto è identico a quello dei diagrammi: cambia solo il modo di scriverlo.

### 4.3 Una ripetizione con una scelta dentro: l'algoritmo di Euclide

**Problema.** Dati due interi positivi $a$ e $b$, trovare il loro massimo comun divisore.

L'idea di Euclide: un numero che divide sia $a$ sia $b$ divide anche la loro differenza. Si può quindi sostituire il più grande dei due con la differenza, senza cambiare il MCD, e ripetere finché i due numeri diventano uguali.

```text
finché a ≠ b:
    se a > b:
        a ← a − b
    altrimenti:
        b ← b − a
il risultato è a
```

Con 84 e 36: (84, 36) → (48, 36) → (12, 36) → (12, 24) → (12, 12). Il MCD è **12**.

L'algoritmo termina sempre: i due numeri restano interi positivi e a ogni passo uno dei due diminuisce, quindi non si può andare avanti all'infinito. Qui una scelta sta dentro una ripetizione: i mattoni si annidano come previsto.

---

## 5. Dal problema all'algoritmo: un esempio completo

Gli esempi visti finora avevano già un procedimento pronto. Di solito non è così: il procedimento va inventato. Conviene partire da un caso concreto e osservare che cosa si fa risolvendolo a mano.

**Problema.** Dato un elenco di numeri, trovare il secondo più grande.

**Prima domanda: che cosa vuol dire esattamente?** Nell'elenco 7, 3, 9, 9, 4 il secondo più grande è 9 (il secondo elemento in ordine decrescente) o 7 (il secondo valore diverso)? Il testo non lo dice, e le due risposte portano ad algoritmi diversi. Qui si sceglie il secondo **valore diverso**: la risposta è 7. E se tutti i numeri sono uguali, o l'elenco ne contiene uno solo, il secondo non esiste: va detto.

!!! tip "Da ricordare"
    Prima di cercare il procedimento bisogna sapere che cosa deve uscire in ogni caso, anche in quelli strani. Se non lo si sa dire su un esempio, non lo si saprà programmare.

**Seconda domanda: come lo faccio io?** Scorrendo l'elenco a occhio si tengono a mente due numeri, il più grande visto finora e quello appena sotto, e li si aggiorna quando arriva un numero nuovo. Il nuovo numero può:

- superare il più grande: il vecchio più grande diventa il secondo, e il nuovo prende il primo posto;
- stare fra i due: diventa il nuovo secondo;
- essere uguale al più grande, oppure stare sotto il secondo: non cambia niente.

Le cose che si tengono a mente diventano le variabili dell'algoritmo; i tre casi diventano le scelte.

```text
primo ← il primo numero dell'elenco
secondo ← nessuno
per ogni altro numero x dell'elenco:
    se x > primo:
        secondo ← primo
        primo ← x
    altrimenti se x < primo e (secondo è nessuno oppure x > secondo):
        secondo ← x
il risultato è secondo
```

**Terza domanda: funziona davvero?** Si esegue a mano, segnando i valori dopo ogni numero:

| numero letto | primo | secondo |
| --- | --- | --- |
| 7 (iniziale) | 7 | nessuno |
| 3 | 7 | 3 |
| 9 | 9 | 7 |
| 9 | 9 | 7 |
| 4 | 9 | 7 |

Risultato 7, come previsto. Con 5, 5, 5 il secondo resta «nessuno», ed è giusto. Se la prova avesse dato un risultato sbagliato, l'errore starebbe quasi sempre nei casi del ragionamento, non nella scrittura: si torna alla seconda domanda.

Solo a questo punto conviene tradurre in Python, e la traduzione è quasi riga per riga.

---

## 6. Casi di prova

Un programma che dà il risultato giusto sull'esempio usato per scriverlo non è per questo corretto: è stato costruito proprio su quell'esempio. Va **collaudato** (*testato*) su altri dati, scelti apposta per metterlo in difficoltà.

!!! tip "Da ricordare"
    Un **caso di prova** (*test case*) è un insieme di dati in ingresso, insieme al risultato che il programma deve produrre con quei dati. Il risultato atteso si scrive **prima** di eseguire il programma, altrimenti si finisce per accettare quello che esce.

Per il museo del §3.1 un buon insieme di prove è questo:

| età | prezzo atteso | perché questa prova |
| --- | --- | --- |
| 3 | 0 | un caso tipico della prima fascia |
| 12 | 5 | un caso tipico della seconda |
| 40 | 12 | un caso tipico della terza |
| 70 | 7 | un caso tipico della quarta |
| 5 e 6 | 0 e 5 | il confine fra prima e seconda fascia |
| 17 e 18 | 5 e 12 | il confine fra seconda e terza |
| 64 e 65 | 12 e 7 | il confine fra terza e quarta |
| 0 | 0 | il valore più piccolo possibile |
| −4, «dieci» | messaggio d'errore | dati che non hanno senso |

Le prime quattro righe percorrono ogni ramo del diagramma almeno una volta: se un ramo non viene mai eseguito, un errore lì dentro passa inosservato. Le coppie di confine sono le più preziose, perché è proprio sui bordi che si scopre di aver scritto `<` al posto di `≤`. Le ultime righe controllano che il programma non produca un prezzo insensato quando l'ingresso è sbagliato.

Nessun insieme di prove dimostra che un programma è corretto in tutti i casi. Un insieme scelto così, però, trova la grande maggioranza degli errori, e il momento giusto per prepararlo è quando si risponde alla «prima domanda» del §5.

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
        Il diagramma ha due rombi in cascata, come quello del museo (§3.1). Prima si controlla la soglia più alta: se si controllasse prima «> 50», anche 120 € avrebbe solo il 10 %.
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

5. Nel problema della pallina (§3.2), che cosa succederebbe se a ogni rimbalzo la pallina tornasse esattamente all'altezza di partenza? Come si può modificare l'algoritmo per evitare il problema?

    ??? question "Soluzione"
        Con il fattore 1 invece di 0,75 l'altezza resterebbe sempre 2 m, la condizione «altezza ≥ 0,10» sarebbe sempre vera e la ripetizione non finirebbe mai: l'algoritmo non rispetterebbe la proprietà di finitezza. Si aggiunge un controllo prima del ciclo: se il fattore è maggiore o uguale a 1 e l'altezza iniziale è già sopra la soglia, si scrive che l'altezza non scenderà mai sotto i 10 cm.

6. Nell'algoritmo di Euclide (§4.3), quante sottrazioni servono con $a = 100$ e $b = 1$? Che cosa suggerisce sulla sua velocità?

    ??? question "Soluzione"
        Si toglie 1 da 100 per 99 volte, fino a (1, 1). Quando un numero è molto più grande dell'altro le sottrazioni si accumulano. Una sequenza di sottrazioni dello stesso numero equivale a calcolare il resto della divisione: la versione con il resto, $a \leftarrow a \bmod b$, arriva al risultato in pochissimi passi anche con numeri enormi.

---

!!! note "Vedi anche"
    [Il primo programma in Python](09-primo-programma-in-python.md) — gli strumenti per tradurre un algoritmo in un programma che gira davvero.
