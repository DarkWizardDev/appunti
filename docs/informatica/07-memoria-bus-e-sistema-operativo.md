# Memoria, bus e sistema operativo

Il processore è velocissimo, ma lavora solo su ciò che ha a portata di mano. Questo capitolo descrive come è organizzata la memoria e perché è divisa in livelli, come i componenti si scambiano dati attraverso il bus, e che ruolo ha il sistema operativo fra l'hardware e i programmi.

!!! note "Prerequisiti"
    [Il processore e il ciclo di istruzione](06-processore-e-ciclo-di-istruzione.md)

---

## 1. Che cosa fa la memoria

La memoria conserva i dati e le istruzioni. Serve per due motivi diversi:

- **conservare** le informazioni nel tempo, anche a calcolatore spento (memoria di massa);
- **lavorare in fretta**: il processore non può aspettare un disco ogni volta che gli serve un dato, quindi istruzioni e dati in uso stanno in memorie più veloci, vicine alla CPU.

### 1.1 Indirizzamento

La memoria è divisa in **celle**, la più piccola unità a cui si accede direttamente. Ogni cella ha un **indirizzo**, un numero che la identifica in modo univoco. Per leggere si fornisce l'indirizzo; per scrivere l'indirizzo e il dato.

```text
 indirizzo   contenuto
   1000      01001101
   1001      11100010
   1002      00000111
    ...         ...
```

### 1.2 Parallelismo

Ogni cella contiene un numero fisso di bit, uguale per tutte le celle e letto o scritto in un'unica operazione. Nel modello più semplice è un multiplo del byte e coincide con la dimensione dei registri della CPU, così un registro si riempie con un solo accesso.

Nei calcolatori di oggi l'indirizzo individua quasi sempre un singolo byte, ma un accesso ne trasferisce più d'uno insieme, consecutivi: il registro si riempie comunque in un colpo solo.

### 1.3 Accesso casuale e sequenziale

- Ad **accesso casuale** (*random access*): si raggiunge qualunque cella nello stesso tempo, indipendentemente dalla posizione. È il caso della RAM.
- Ad **accesso sequenziale**: per arrivare a un dato bisogna passare per quelli che lo precedono, come su un nastro. Il tempo dipende dalla posizione.

### 1.4 Che cosa succede quando un programma usa una variabile

Quando un programma crea una variabile, una zona di memoria viene riservata per il suo valore. Quando la legge, il valore viene copiato da quella zona in un registro della CPU. Quando la modifica, il nuovo valore viene calcolato in un registro e riscritto in memoria. In Python questi passaggi sono nascosti, ma avvengono a ogni riga.

---

## 2. La gerarchia di memoria

La memoria ideale sarebbe enorme, economica, velocissima e **non volatile** (cioè capace di conservare i dati senza alimentazione). Non esiste: le tecnologie veloci costano molto per byte e perdono i dati quando manca la corrente; quelle economiche e permanenti sono lente.

La soluzione è una **gerarchia**: vicino al processore poche memorie veloci e costose, lontano molte memorie lente ed economiche.

```mermaid
flowchart TB
    R["Registri<br/>(dentro la CPU)"] --> C["Cache<br/>(SRAM)"] --> M["Memoria principale<br/>(DRAM)"] --> S["Memoria di massa<br/>(SSD, disco rigido)"]
```

Scendendo verso il basso aumentano la capacità e il tempo di accesso, diminuisce il costo per byte.

### 2.1 Registri

La memoria più veloce in assoluto, dentro la CPU. Contengono gli operandi delle istruzioni in corso. Decidere quali variabili tenere nei registri è compito del compilatore o dell'interprete, non di chi programma.

### 2.2 Cache

Una memoria piccola e veloce fra la CPU e la memoria principale. Tiene una copia dei dati e delle istruzioni che probabilmente serviranno a breve. Funziona perché i programmi tendono a riusare i dati appena usati e quelli vicini: un ciclo ripete le stesse istruzioni, un elenco si scorre un elemento dopo l'altro.

### 2.3 Memoria principale (RAM)

La **RAM** (*random access memory*) è ad accesso casuale ed è **volatile**. Contiene i programmi in esecuzione e i loro dati: per essere eseguito, un programma viene **caricato** (copiato) dalla memoria di massa nella RAM. Le modifiche fatte a un documento e non salvate su disco si perdono alla chiusura, proprio perché esistono solo in RAM.

Ne esistono due tecnologie.

| | SRAM (statica) | DRAM (dinamica) |
| --- | --- | --- |
| come conserva il bit | con un piccolo circuito che resta stabile finché c'è alimentazione | con la carica di un minuscolo condensatore, che si scarica in fretta |
| manutenzione | nessuna | va riletta e riscritta di continuo (*refresh*) |
| velocità e costo | più veloce, più costosa | più lenta, più economica |
| uso tipico | cache | memoria principale |

### 2.4 Memoria di massa

Detta anche **memoria secondaria**: più lenta e più economica della RAM, molto più capiente e **non volatile**. Contiene tutti i programmi e tutti i dati, anche quelli non in uso. Il processore non lavora direttamente su di essa: ciò che serve va prima copiato in RAM.

- Le **memorie flash** (chiavette USB, schede SD, dischi a stato solido SSD) sono elettroniche, senza parti in movimento, e non volatili.
- I **dischi rigidi** (HDD) registrano i dati come zone magnetizzate su dischi che ruotano a velocità costante; una testina si sposta per leggere e scrivere. Le parti meccaniche li rendono molto più lenti delle memorie elettroniche.

### 2.5 Ordini di grandezza

I valori cambiano con ogni generazione di hardware; contano i rapporti.

| | cache (SRAM) | RAM (DRAM) | SSD (flash) | disco rigido |
| --- | --- | --- | --- | --- |
| capacità tipica | qualche MB | qualche decina di GB | centinaia di GB – qualche TB | qualche TB |
| tempo di accesso | pochi ns | decine di ns | decine di µs | qualche ms |
| volatile? | sì | sì | no | no |

Fra cache e disco rigido il tempo di accesso cambia di circa un milione di volte: è come la differenza fra un secondo e circa dodici giorni.

---

## 3. Il bus

CPU, memoria e controllori dei dispositivi di I/O devono scambiarsi dati. Collegare ogni coppia di componenti con un filo dedicato non è pratico: con $n$ componenti servirebbero

$$
\frac{n(n-1)}{2}
$$

collegamenti, che crescono con il quadrato di $n$ (10 componenti, 45 collegamenti; 20 componenti, 190).

Si usa invece un **bus**: un'unica linea di collegamento condivisa, a cui tutti i componenti sono agganciati.

```mermaid
flowchart LR
    CPU --- B(("bus"))
    RAM --- B
    D["Disco"] --- B
    T["Tastiera"] --- B
    S["Schermo"] --- B
```

| vantaggi | svantaggi |
| --- | --- |
| costi di produzione bassi | un solo trasferimento alla volta: i componenti si mettono in fila |
| si aggiunge un dispositivo senza rifare i collegamenti | la CPU deve fare da arbitro (*master*) e decidere chi usa il bus |
| regole di comunicazione standard, valide per dispositivi di produttori diversi | se è poco capiente diventa un collo di bottiglia |

Un bus si descrive con due numeri: l'**ampiezza** (quanti bit trasporta in un colpo solo) e la **frequenza** (quanti trasferimenti fa al secondo).

### 3.1 Dati, indirizzi, controllo

Il bus è diviso in tre gruppi di linee.

- Il **bus dati** trasporta i dati letti o scritti.
- Il **bus indirizzi** trasporta l'indirizzo della cella (o del dispositivo) interessata.
- Il **bus di controllo** trasporta i segnali di coordinamento: lettura o scrittura, dato pronto, richiesta di accesso al bus.

### 3.2 Quanta memoria si può indirizzare

Con un bus indirizzi di $A$ linee si distinguono $2^A$ indirizzi diversi, cioè $2^A$ celle. Se il bus dati ha $D$ linee, ogni cella contiene $D$ bit.

!!! tip "Da ricordare"
    $$
    \text{memoria massima} = 2^{A} \times D \ \text{bit}
    $$

Esempio: bus indirizzi da 24 bit e bus dati da 8 bit. Le celle sono $2^{24} = 16\,777\,216$, ciascuna da 1 byte: 16 MiB.

---

## 4. Il sistema operativo

Fra l'hardware e i programmi dell'utente c'è uno strato di software che gestisce la macchina.

```mermaid
flowchart TB
    U["Programmi degli utenti<br/>(browser, editor, giochi…)"]
    A["Programmi di sistema<br/>(interprete Python, compilatori, gestione dei file…)"]
    SO["Sistema operativo"]
    H["Hardware<br/>(CPU, memorie, bus, dispositivi)"]
    U --> A --> SO --> H
```

Il **sistema operativo** gestisce le risorse della macchina e offre servizi di base agli altri programmi. I suoi scopi:

- **eseguire i programmi** e controllarne l'esecuzione;
- **rendere il calcolatore facile da usare**, nascondendo i dettagli dell'hardware: un programma che salva un file non deve sapere se il disco è un SSD o un disco rigido, né di che marca;
- **usare l'hardware in modo efficiente**, distribuendo le risorse fra i programmi.

### 4.1 Che cosa gestisce

- **Interprete dei comandi.** Riceve le richieste dell'utente, scritte in un terminale o date con un clic in un'interfaccia grafica, e le traduce in azioni: avviare un programma, copiare un file, aprire una cartella.
- **Processi.** Un programma è un'entità passiva, un file sul disco; un **processo** è un programma in esecuzione, con le sue risorse (tempo di CPU, memoria, file aperti). Il sistema operativo crea, sospende e termina i processi e decide a turno chi usa il processore, così molti programmi sembrano girare insieme.
- **Memoria principale.** Tiene traccia di quali zone della RAM sono occupate e da chi, decide quali processi caricare e quando liberare spazio.
- **Memoria di massa.** Organizza i dati in **file** e cartelle (il **file system**), assegna e libera lo spazio, ordina le operazioni di lettura e scrittura per renderle più veloci.
- **Dispositivi di I/O.** I programmi non comandano direttamente i dispositivi: il sistema operativo offre un'interfaccia generica e i **driver** traducono le richieste per ogni dispositivo specifico.
- **Protezione.** Impedisce a un processo di leggere o modificare la memoria di un altro e regola gli accessi ai file.
- **Rete.** Gestisce la comunicazione con altri calcolatori.

### 4.2 Che cosa succede quando si avvia un programma

1. L'utente avvia il programma (un doppio clic, un comando nel terminale).
2. Il sistema operativo crea un nuovo processo e gli riserva una zona di RAM.
3. Istruzioni e dati iniziali vengono copiati dalla memoria di massa nella RAM.
4. Il PC della CPU viene puntato sulla prima istruzione, e comincia il ciclo fetch-decode-execute; la cache si riempie man mano delle parti usate più spesso.
5. Quando il programma deve leggere un file o scrivere sullo schermo, chiede il servizio al sistema operativo, che dialoga con il dispositivo attraverso il driver.

---

## Esercizi

1. Spiegare perché un calcolatore non usa solo memorie SRAM, che sono le più veloci.

    ??? question "Soluzione"
        Le SRAM costano molto per byte e sono volatili: una memoria principale da decine di GB in SRAM sarebbe carissima, e comunque non conserverebbe i dati a calcolatore spento. La gerarchia mette poca SRAM dove serve velocità (cache), DRAM dove serve capienza a costo ragionevole, flash e dischi dove serve permanenza.

2. Si sta scrivendo una relazione e va via la corrente. Che cosa si perde e che cosa no? Perché?

    ??? question "Soluzione"
        Si perdono le modifiche fatte dopo l'ultimo salvataggio, che esistevano solo in RAM (volatile). Resta la versione salvata sul disco o sull'SSD (non volatile). Molti programmi salvano automaticamente a intervalli regolari proprio per questo.

3. Un sistema ha un bus indirizzi da 32 bit e celle da 1 byte. Quanta memoria può indirizzare? E con un bus indirizzi da 20 bit e celle da 2 byte?

    ??? question "Soluzione"
        $2^{32}$ byte $= 4$ GiB. Con 20 bit: $2^{20}$ celle da 2 byte $= 2$ MiB.

4. Quanti collegamenti punto-punto servirebbero per 12 componenti? E con un bus?

    ??? question "Soluzione"
        $12 \cdot 11 / 2 = 66$ collegamenti punto-punto. Con un bus ogni componente ha un solo collegamento, alla linea comune.

5. Qual è la differenza fra un programma e un processo? Possono esserci due processi dello stesso programma?

    ??? question "Soluzione"
        Il programma è il file con le istruzioni, fermo sul disco; il processo è una sua esecuzione in corso, con memoria e risorse proprie. Sì: avviando due volte l'interprete Python, in due terminali, si hanno due processi dello stesso programma, ciascuno con i propri dati.

---

!!! note "Vedi anche"
    [Algoritmi e diagrammi di flusso](08-algoritmi-e-diagrammi-di-flusso.md) — dalla macchina ai programmi: come si descrive una soluzione prima di scriverla in Python.
