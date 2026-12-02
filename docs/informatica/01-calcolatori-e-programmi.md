# Calcolatori e programmi

Un calcolatore sa fare pochissime cose, ma le fa in fretta e senza sbagliare. Questo capitolo parte da un gesto quotidiano, fare un conto con il telefono, e lo usa per vedere di che cosa è fatta la macchina, che cosa capisce davvero il processore e perché per parlargli si usano linguaggi come Python.

---

## 1. Che cosa succede quando si fa un conto con il telefono

Si apre l'app della calcolatrice, si digita 12 × 7 e compare 84. Dietro questi due secondi c'è già tutto quello che fa un calcolatore.

1. **L'app viene caricata.** Il programma della calcolatrice è salvato nella memoria permanente del telefono. Quando lo si apre, le sue istruzioni vengono copiate nella memoria di lavoro, la **RAM**, perché il processore legge le istruzioni solo da lì.
2. **Arrivano i dati.** Ogni tocco sullo schermo diventa un numero che il programma riceve: prima «1», poi «2», poi «×» e così via.
3. **Il processore esegue.** La **CPU** legge le istruzioni del programma una alla volta e le esegue. Sono istruzioni minuscole: prendi questo numero, moltiplicalo per quello, metti il risultato in quella cella di memoria.
4. **Esce il risultato.** Altre istruzioni trasformano il numero 84 nei puntini colorati che formano le cifre sullo schermo.

Togliendo i dettagli resta uno schema che vale per ogni elaborazione, da un termostato a un videogioco:

```mermaid
flowchart LR
    I["Dati in ingresso<br/>(input)"] --> E["Elaborazione"] --> O["Risultati<br/>(output)"]
```

Il termostato riceve la temperatura della stanza, la confronta con quella desiderata e accende o spegne la caldaia. Il navigatore riceve posizione e destinazione, calcola il percorso e lo disegna. Cambia solo quanto lavoro c'è nel mezzo.

L'**informatica** è la disciplina che studia proprio questo: come si scrivono le informazioni in una forma adatta a una macchina, e come si descrivono i passi che le trasformano automaticamente nel risultato voluto.

---

## 2. Hardware e software

Nell'esempio compaiono due cose di natura diversa: oggetti fisici (lo schermo, la memoria, il processore) e istruzioni (l'app).

!!! tip "Da ricordare"
    - L'**hardware** è la parte fisica: circuiti elettronici, dischi, schermo, tastiera, cavi.
    - Il **software** è la parte immateriale: i **programmi**, cioè le istruzioni da eseguire, e i **dati** su cui i programmi lavorano.

### 2.1 I componenti hardware

| Componente | Che cosa fa | Nell'esempio della calcolatrice |
| --- | --- | --- |
| **CPU** (unità centrale di elaborazione) | esegue le istruzioni dei programmi ed elabora i dati | fa la moltiplicazione |
| **Memoria principale** (RAM) | contiene i programmi in esecuzione e i loro dati; si svuota allo spegnimento | tiene l'app aperta, 12, 7 e 84 |
| **Memoria di massa** (o secondaria) | conserva programmi e dati anche a macchina spenta | conserva l'app quando è chiusa |
| **Dispositivi di ingresso e uscita** (I/O) | permettono lo scambio di informazioni con l'utente e con altre macchine | lo schermo tattile, in entrambe le direzioni |

Su un portatile la memoria di massa è un SSD o un disco rigido, i dispositivi di ingresso sono tastiera e mouse, quelli di uscita lo schermo e la stampante; la scheda di rete fa entrambe le cose. Come funziona ciascun blocco è spiegato nei capitoli [6](06-processore-e-ciclo-di-istruzione.md) e [7](07-memoria-bus-e-sistema-operativo.md).

### 2.2 Il software

Sono software le app, il browser e i videogiochi, ma anche due tipi di programma che l'utente quasi non vede: il **sistema operativo**, che gestisce la macchina e fa da intermediario fra i programmi e l'hardware, e i **driver**, piccoli programmi che sanno comandare un dispositivo specifico, come una stampante o una webcam.

Lo stesso telefono fa da calcolatrice, da macchina fotografica e da mappa senza cambiare un solo circuito: cambia il programma che sta eseguendo. È questa la forza di un calcolatore, e il motivo per cui conta tanto saper scrivere programmi.

---

## 3. Che cosa capisce davvero il processore

### 3.1 Solo bit

Dentro il telefono non ci sono cifre decimali, lettere o colori: c'è soltanto una lunghissima fila di **bit**, cifre che valgono 0 oppure 1. Il motivo è tecnologico: un circuito distingue in modo affidabile due soli stati, per esempio «tensione alta» e «tensione bassa», mentre dieci livelli diversi si confonderebbero facilmente.

Numeri, testi, foto, musica e video vanno quindi tutti scritti come sequenze di bit, secondo regole precise. Come si fa è l'argomento dei capitoli dal [2](02-numeri-interi-in-binario.md) al [5](05-codifica-dei-caratteri.md).

### 3.2 Istruzioni elementari

Anche le istruzioni sono sequenze di bit, scritte nel **linguaggio macchina** del processore. Ognuna fa pochissimo: somma due numeri, copia un valore da una cella di memoria a un'altra, confronta due valori. Un'istruzione speciale, il **salto**, dice al processore di continuare da un'altra istruzione invece che dalla successiva, magari solo se un confronto è andato in un certo modo. È con i salti che un programma sceglie fra due strade o ripete un gruppo di istruzioni: è l'unico modo in cui una macchina «prende decisioni».

Un compito complesso, come mostrare una foto o calcolare un percorso, si ottiene mettendo in fila milioni di queste istruzioni. Il processore ne esegue miliardi al secondo, e per questo il risultato sembra immediato.

---

## 4. Linguaggi per parlare alla macchina

Scrivere direttamente in bit sarebbe impossibile per qualunque programma serio. Per questo esistono linguaggi più comodi, a distanze diverse dalla macchina.

- Un **linguaggio assembly** dà un nome leggibile a ogni istruzione del linguaggio macchina (`ADD` per la somma, `JLE` per un salto condizionato…). Resta un'istruzione elementare per riga, e ogni famiglia di processori ha il suo assembly: un programma scritto per una non funziona sulle altre.
- Un **linguaggio ad alto livello**, come Python, C, Java o JavaScript, ha istruzioni che corrispondono a idee: «ripeti finché», «se… altrimenti», «per ogni elemento della lista». Una sua riga diventa molte istruzioni macchina, e lo stesso programma funziona su processori diversi.

Ecco la stessa operazione, «se il punteggio supera 100, raddoppia il bonus», nei due stili:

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

(L'assembly qui è inventato, ma ha la forma tipica: ogni riga fa una sola cosa.) Nella versione assembly si vedono i dettagli che Python nasconde: i **registri** (piccole memorie dentro la CPU, qui R1 e R2) e il salto che evita il raddoppio quando la condizione è falsa.

Python nasconde anche un'altra cosa. La memoria è una lunga fila di celle numerate, e ogni cella si individua con il suo numero, l'**indirizzo**. In Python non si parla mai di indirizzi: si dà un **nome** al dato (`punteggio`), e a scegliere in quale cella metterlo, e quanto spazio riservargli a seconda che sia un intero, un numero con la virgola o un testo, ci pensa il sistema.

---

## 5. Compilatori e interpreti

Il processore capisce solo il proprio linguaggio macchina, quindi un programma ad alto livello va tradotto. Ci sono due strategie.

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

## 6. Che cosa vuol dire programmare

**Programmare** significa progettare, scrivere e collaudare un programma che risolve un problema. Il programma si scrive in un file di testo, il **codice sorgente**.

La parte difficile raramente è la sintassi del linguaggio. È trasformare una richiesta detta a parole, che a una persona basta («trova il prezzo più basso»), in una sequenza di passi così precisa che una macchina senza buon senso possa eseguirla: che cosa fare se l'elenco è vuoto? Se due prezzi sono uguali, quale si sceglie? Una volta chiariti questi punti e scritti i passi, la traduzione in Python è quasi meccanica. Il [capitolo 8](08-algoritmi-e-diagrammi-di-flusso.md) mostra come si fa.

Di solito non c'è una sola soluzione giusta: lo stesso problema si risolve in molti modi, alcuni più veloci, altri più facili da leggere o da modificare. Imparare a programmare vuol dire anche imparare a scegliere.

---

## Esercizi

1. Classificare come hardware o software: il sistema operativo, la RAM, un driver della stampante, il file di una canzone, la scheda video, un'app per le note.

    ??? question "Soluzione"
        Hardware: la RAM e la scheda video. Software: il sistema operativo, il driver e l'app (programmi) e il file della canzone (dati). Anche i dati sono software: non sono oggetti fisici, ma informazione registrata su un supporto.

2. Perché un programma deve essere copiato nella memoria principale prima di poter essere eseguito, se è già salvato sul disco?

    ??? question "Soluzione"
        La CPU legge le istruzioni solo dalla memoria principale, che è molto più veloce della memoria di massa. Il disco serve a conservare il programma quando non è in uso (anche a macchina spenta); la RAM serve a tenerlo a portata di mano mentre viene eseguito.

3. Qualcuno sostiene che un programma assembly è «più facile» per il calcolatore e quindi andrebbe usato sempre. Quali svantaggi ha?

    ??? question "Soluzione"
        Un programma assembly funziona solo sulla famiglia di processori per cui è scritto, richiede molte più righe per fare la stessa cosa (ogni riga è un'operazione elementare) ed è molto più difficile da leggere, correggere e modificare. Si usa solo dove servono prestazioni estreme o il controllo diretto dell'hardware.

4. Nel frammento assembly del §4, che cosa succede se `punteggio` vale esattamente 100?

    ??? question "Soluzione"
        `CMP` confronta 100 con 100 e `JLE` («salta se minore o uguale») salta a `fine`: il bonus non cambia. È coerente con il Python, dove la condizione è `punteggio > 100` (stretta).

5. Descrivere con lo schema ingresso-elaborazione-uscita (§1) una lavatrice con programma automatico: che cosa entra, che cosa viene elaborato, che cosa esce?

    ??? question "Soluzione"
        Ingresso: il programma scelto, la temperatura impostata e i sensori (livello dell'acqua, temperatura reale, peso del carico). Elaborazione: in base a questi dati il controllo decide quanta acqua far entrare, quando scaldarla e quanto far girare il cestello. Uscita: i comandi alla valvola dell'acqua, alla resistenza e al motore, e il tempo residuo sul display.

6. Perché un programma C compilato per un portatile non parte su un telefono con un processore diverso, mentre lo stesso programma Python funziona su entrambi?

    ??? question "Soluzione"
        Il file eseguibile prodotto dal compilatore contiene istruzioni nel linguaggio macchina di un processore preciso, che un processore di un'altra famiglia non capisce. Il programma Python invece viene distribuito come sorgente e tradotto al momento in bytecode, eseguito dalla macchina virtuale Python presente su ciascun dispositivo (§5).

---

!!! note "Vedi anche"
    [Processore e ciclo di istruzione](06-processore-e-ciclo-di-istruzione.md) — come la CPU esegue davvero le istruzioni, una alla volta.
