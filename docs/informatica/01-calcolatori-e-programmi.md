# Calcolatori e programmi

Un calcolatore sa fare pochissime cose, ma le fa in fretta e senza sbagliare. Questo capitolo spiega di cosa è fatto, cosa vuol dire «eseguire un programma» e in che senso un linguaggio come Python sta a metà strada fra noi e la macchina.

---

## 1. Che cosa studia l'informatica

L'**informatica** studia come si rappresenta l'informazione e come la si trasforma in modo automatico. Le due parole chiave sono *rappresentare* e *trasformare*: prima bisogna decidere come scrivere i dati in una forma che una macchina può maneggiare, poi bisogna descrivere i passi che li trasformano nel risultato voluto.

Ogni elaborazione ha la stessa forma:

```mermaid
flowchart LR
    I["Dati in ingresso<br/>(input)"] --> E["Elaborazione"] --> O["Risultati<br/>(output)"]
```

Un termostato legge la temperatura (input), la confronta con quella desiderata (elaborazione) e accende o spegne la caldaia (output). Un navigatore legge la posizione e la destinazione, calcola un percorso e lo disegna sullo schermo. La struttura è sempre questa; cambia la quantità di lavoro nel mezzo.

Per far lavorare una macchina servono quindi tre traduzioni:

1. dai dati del mondo reale a una codifica che la macchina capisce;
2. dal procedimento che abbiamo in mente a una sequenza di operazioni che la macchina sa eseguire;
3. dalla codifica del risultato a qualcosa che una persona sa leggere.

### Tutto diventa bit

Dentro un calcolatore ogni informazione (un numero, una lettera, una foto, una canzone, un video) è scritta come sequenza di **bit**, cioè di cifre che valgono 0 oppure 1. Il motivo è tecnologico: un circuito distingue in modo affidabile due soli stati, per esempio «tensione alta» e «tensione bassa». Come si passa da un numero o da una lettera a una fila di bit è l'argomento dei capitoli dal [2](02-numeri-interi-in-binario.md) al [5](05-codifica-dei-caratteri.md).

---

## 2. Hardware e software

Un calcolatore è fatto di due parti di natura molto diversa.

!!! tip "Da ricordare"
    - L'**hardware** è la parte fisica: circuiti elettronici, dischi, schermo, tastiera, cavi.
    - Il **software** è la parte immateriale: i **programmi**, cioè le istruzioni da eseguire, e i **dati** su cui i programmi lavorano.

### 2.1 I componenti hardware

| Componente | Che cosa fa | Esempi |
| --- | --- | --- |
| **CPU** (unità centrale di elaborazione) | esegue le istruzioni dei programmi ed elabora i dati | il processore del portatile o del telefono |
| **Memoria principale** (RAM) | contiene i programmi in esecuzione e i loro dati; si svuota allo spegnimento | i moduli di RAM |
| **Memoria di massa** (o secondaria) | conserva programmi e dati anche a macchina spenta | SSD, disco rigido, chiavetta USB |
| **Dispositivi di ingresso e uscita** (I/O) | permettono lo scambio di informazioni con l'utente e con altre macchine | tastiera, mouse, schermo, stampante, scheda di rete |

Il funzionamento di ciascun blocco è descritto nei capitoli [6](06-processore-e-ciclo-di-istruzione.md) e [7](07-memoria-bus-e-sistema-operativo.md).

### 2.2 Il software

Sono software il foglio di calcolo, il browser e i videogiochi, ma anche il **sistema operativo** (che gestisce la macchina e fa da intermediario fra i programmi e l'hardware) e i **driver**, piccoli programmi che sanno comandare un dispositivo specifico, come una stampante.

Un programma è una sequenza di istruzioni, scritta in un **linguaggio di programmazione** e poi tradotta in una forma che il processore sa eseguire. Le istruzioni che il processore capisce davvero sono elementari: «somma questi due numeri», «copia questo valore in quella cella di memoria», «se il risultato è zero salta all'istruzione numero 40». Un compito complesso si ottiene mettendone in fila milioni.

Questo è anche il motivo per cui lo stesso calcolatore sa fare cose diversissime: l'hardware resta lo stesso, cambia il programma che gli si fa eseguire.

---

## 3. Eseguire un programma

Programmi e dati sono conservati in forma digitale nella memoria di massa. Per eseguire un programma:

1. il programma viene **caricato**: le sue istruzioni sono copiate dalla memoria di massa nella memoria principale, dove la CPU le può leggere;
2. la CPU legge le istruzioni **una alla volta** e le esegue nell'ordine stabilito dal programma;
3. durante l'esecuzione la CPU legge dati (dalla memoria, dalla tastiera, da un file), li modifica e scrive i risultati in memoria, sullo schermo o su disco.

L'ordine delle istruzioni non è sempre quello in cui sono scritte: alcune istruzioni servono proprio a scegliere quale sarà la prossima, in base ai dati o a ciò che l'utente ha digitato. È così che un programma «prende decisioni».

---

## 4. Che cosa vuol dire programmare

**Programmare** significa progettare, scrivere e collaudare un programma che risolve un problema. Il programma si scrive in un file di testo, il **codice sorgente**, che descrive la soluzione in un linguaggio di programmazione.

Due osservazioni prima di cominciare.

- Per un problema non esiste *la* soluzione: di solito ce ne sono molte, e alcune sono migliori di altre perché più veloci, più semplici da leggere o meno avide di memoria.
- Passare direttamente dal testo del problema al codice funziona solo per problemi banali. Per tutti gli altri si procede per gradi, rendendo la soluzione via via più precisa.

```mermaid
flowchart LR
    P["Problema"] --> S1["Soluzione informale<br/>(a parole)"] --> S2["Soluzione formale<br/>(pseudocodice o<br/>diagramma di flusso)"] --> C["Programma"]
```

Il passaggio decisivo è quello centrale: una volta che la soluzione è scritta in modo preciso e senza ambiguità, tradurla in Python è quasi meccanico. Come si arriva alla soluzione formale è l'argomento del capitolo [8](08-algoritmi-e-diagrammi-di-flusso.md).

Saper programmare vuol dire soprattutto saper fare questo lavoro mentale: scomporre un problema in pezzi più piccoli, descrivere la soluzione senza lasciare nulla di sottinteso, rendere espliciti tutti i passaggi del ragionamento. È un'abilità utile ben oltre l'informatica.

---

## 5. Linguaggi ad alto e a basso livello

I linguaggi di programmazione si distinguono per quanto sono vicini alla macchina.

- I **linguaggi ad alto livello** (Python, C, C++, Java, JavaScript…) hanno istruzioni che corrispondono a idee: «ripeti finché», «se… altrimenti», «per ogni elemento della lista». Non dipendono dal processore: lo stesso programma Python funziona su un portatile e su un server.
- I **linguaggi assembly** hanno un'istruzione per ogni operazione elementare del processore. Ogni famiglia di processori ha il suo assembly, e un programma scritto per una non funziona sulle altre.

La stessa operazione, «se il punteggio supera 100, raddoppia il bonus», nei due stili:

```python
if punteggio > 100:
    bonus = bonus * 2
```

```text
        LOAD  R1, [punteggio]   ; copia il punteggio dalla memoria nel registro R1
        CMP   R1, 100           ; confronta R1 con 100
        JLE   fine              ; se R1 <= 100 salta all'etichetta "fine"
        LOAD  R2, [bonus]       ; copia il bonus nel registro R2
        ADD   R2, R2            ; R2 = R2 + R2
        STORE [bonus], R2       ; riscrive il bonus in memoria
fine:   ...
```

(L'assembly qui è inventato, ma ha la forma tipica: ogni riga fa una sola cosa.)

### 5.1 Dati: nomi al posto di indirizzi

La memoria è una lunga fila di celle numerate, e ogni cella si individua con il suo numero, l'**indirizzo**. Un linguaggio ad alto livello ci permette di dimenticarcene: diamo un **nome** al dato (`punteggio`) e il traduttore decide in quale cella metterlo e quanti byte riservargli in base al **tipo** del dato (un intero, un numero con la virgola, un carattere).

### 5.2 Tre tipi di istruzioni

In un programma si possono riconoscere tre famiglie di istruzioni.

- **Direttive** al traduttore: non producono operazioni della macchina, ma dicono come trattare il resto del programma (per esempio dichiarare che un nome è una costante, o caricare una libreria).
- **Istruzioni elementari**: corrispondono quasi direttamente a operazioni dell'hardware, come leggere un dato, fare un calcolo, scrivere un risultato, comunicare con un dispositivo.
- **Istruzioni di controllo del flusso**: decidono quale istruzione eseguire dopo, cioè permettono di scegliere fra alternative e di ripetere blocchi di istruzioni.

---

## 6. Compilatori e interpreti

Il processore capisce solo il proprio **linguaggio macchina**, fatto di istruzioni codificate in binario. Un programma scritto in un linguaggio ad alto livello va quindi tradotto. Ci sono due strategie.

| | Compilatore | Interprete |
| --- | --- | --- |
| Quando traduce | tutto il programma, una volta, prima dell'esecuzione | un'istruzione alla volta, durante l'esecuzione |
| Che cosa produce | un file eseguibile, che poi gira da solo | nessun file: esegue direttamente |
| Vantaggio | l'esecuzione è veloce | si prova subito una modifica, anche una riga sola |
| Esempi tipici | C, C++ | Python, JavaScript |

Python usa una via di mezzo. Quando si avvia un programma, Python lo traduce prima in **bytecode**, un linguaggio di istruzioni semplici che non appartiene a nessun processore reale. Poi il bytecode viene eseguito dalla **macchina virtuale Python**, un programma che si comporta come un processore «in software». Per chi programma tutto questo è invisibile: si scrive il sorgente, si lancia, e Python fa il resto (comprese le librerie da caricare).

!!! info "Approfondimento"
    Il bytecode spiega perché lo stesso programma Python funziona su sistemi diversi: basta che su ognuno ci sia una macchina virtuale Python. È lo stesso principio di Java.

---

## Esercizi

1. Classificare come hardware o software: il sistema operativo, la RAM, un driver della stampante, il file di una canzone, la scheda video, un'app per le note.

    ??? question "Soluzione"
        Hardware: la RAM e la scheda video. Software: il sistema operativo, il driver e l'app (programmi) e il file della canzone (dati). Anche i dati sono software: non sono oggetti fisici, ma informazione registrata su un supporto.

2. Perché un programma deve essere copiato nella memoria principale prima di poter essere eseguito, se è già salvato sul disco?

    ??? question "Soluzione"
        La CPU legge le istruzioni solo dalla memoria principale, che è molto più veloce della memoria di massa. Il disco serve a conservare il programma quando non è in uso (anche a macchina spenta); la RAM serve a tenerlo a portata di mano mentre viene eseguito.

3. Un compagno sostiene che un programma assembly è «più facile» per il calcolatore e quindi andrebbe usato sempre. Quali svantaggi ha?

    ??? question "Soluzione"
        Un programma assembly funziona solo sulla famiglia di processori per cui è scritto, richiede molte più righe per fare la stessa cosa (ogni riga è un'operazione elementare) ed è molto più difficile da leggere, correggere e modificare. Si usa solo dove servono prestazioni estreme o il controllo diretto dell'hardware.

4. Nel frammento assembly del §5, che cosa succede se `punteggio` vale esattamente 100?

    ??? question "Soluzione"
        `CMP` confronta 100 con 100 e `JLE` («salta se minore o uguale») salta a `fine`: il bonus non cambia. È coerente con il Python, dove la condizione è `punteggio > 100` (stretta).

5. Indicare per ciascuna istruzione se è una direttiva, un'istruzione elementare o un'istruzione di controllo del flusso: (a) «carica la libreria per i calcoli matematici»; (b) «somma 3 alla variabile `x`»; (c) «ripeti le tre righe seguenti finché `x` è minore di 10»; (d) «stampa `x`».

    ??? question "Soluzione"
        (a) direttiva; (b) elementare; (c) controllo del flusso; (d) elementare (un'operazione di uscita verso lo schermo).

---

!!! note "Vedi anche"
    [Processore e ciclo di istruzione](06-processore-e-ciclo-di-istruzione.md) — come la CPU esegue davvero le istruzioni, una alla volta.
