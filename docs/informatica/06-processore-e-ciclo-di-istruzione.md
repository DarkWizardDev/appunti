# Il processore e il ciclo di istruzione

Per scrivere buoni programmi non serve saper progettare un processore, ma serve sapere cosa fa: quali operazioni sono davvero elementari, come vengono eseguite una dopo l'altra e quanto costano in tempo. Questo capitolo descrive i blocchi di un calcolatore, l'interno della CPU, il ciclo con cui esegue le istruzioni e il legame fra frequenza di clock, numero di istruzioni e tempo di esecuzione.

!!! note "Prerequisiti"
    [Calcolatori e programmi](01-calcolatori-e-programmi.md) · [Numeri con segno](03-numeri-con-segno.md)

---

## 1. I blocchi di un calcolatore

Qualunque calcolatore, dal telefono al supercalcolatore, ha la stessa struttura di base.

```mermaid
flowchart LR
    IN["Unità di<br/>ingresso"] --> CPU
    subgraph D["Dominio digitale"]
        CPU["Unità di elaborazione<br/>(CPU)"] <--> MEM["Memoria"]
    end
    CPU --> OUT["Unità di<br/>uscita"]
```

- L'**unità di elaborazione** contiene i circuiti che eseguono le istruzioni. Fisicamente è il **microprocessore**.
- La **memoria** conserva dati e programmi. Serve sia per tenerli nel tempo, sia per averli vicini al processore mentre lavora.
- Le **unità di ingresso e uscita** (I/O) collegano il calcolatore con l'esterno.

Le unità di I/O fanno anche da **traduttori fra due mondi fisici**. Il mondo umano è analogico (grandezze continue), asincrono (gli eventi accadono quando capita) e non elettrico (luce, suono, pressione di un dito). Il calcolatore è digitale (solo due livelli), sincrono (tutto avanza al ritmo di un orologio) ed elettrico. Un microfono, per esempio, trasforma la pressione dell'aria in una tensione continua, e un convertitore analogico-digitale la trasforma in una sequenza di numeri.

---

## 2. Il microprocessore

Il microprocessore esegue **tutte** le istruzioni di tutti i programmi. Contiene:

- i circuiti che fanno le operazioni di base: aritmetica su interi e su numeri reali, operazioni logiche, confronti;
- i circuiti che **coordinano** l'esecuzione: decidono quale istruzione viene dopo, controllano gli errori;
- le interfacce verso la memoria e verso le unità di I/O;
- una piccola quantità di memoria interna: i **registri** e la **cache**.

La parte che esegue i programmi è la **CPU** (*central processing unit*). È fatta di due blocchi: l'**unità operativa**, che fa i calcoli, e l'**unità di controllo**, che decide cosa fare.

```mermaid
flowchart TB
    subgraph CPU
        direction LR
        subgraph UC["Unità di controllo"]
            PC["PC"]
            IR["IR"]
            LC["Logica di<br/>controllo"]
        end
        subgraph UO["Unità operativa"]
            ALU["ALU"]
            FPU["FPU"]
            REG["Registri"]
            FL["Registro<br/>dei flag"]
        end
        UC -- comandi --> UO
        UO -- stato --> UC
    end
    CPU <--> M["Memoria e I/O"]
```

### 2.1 L'unità operativa

- La **ALU** (*arithmetic logic unit*) esegue i calcoli sugli **interi**: somme, sottrazioni, moltiplicazioni, divisioni, resti, operazioni logiche e confronti.
- La **FPU** (*floating point unit*) esegue i calcoli sui numeri **in virgola mobile**. Un'operazione della FPU è in genere molto più lenta di una della ALU: da qualche volta a qualche decina di volte, a seconda del processore.
- I **registri** sono piccole celle di memoria dentro la CPU, velocissime, che contengono gli operandi e i risultati parziali. Sono pochi (da qualche unità a qualche centinaio) e ognuno contiene una word. Ogni scambio di dati con la memoria passa da un registro.
- Il **registro dei flag** è un registro in cui ogni bit segnala qualcosa sull'ultima operazione eseguita.

| flag | si accende quando… |
| --- | --- |
| Z (*zero*) | il risultato è zero |
| S o N (*segno*) | il risultato è negativo |
| C (*carry*) | c'è stato un riporto oltre l'MSB |
| V o O (*overflow*) | il risultato in complemento a due è uscito dall'intervallo |

I flag sono il meccanismo con cui il processore prende decisioni. Per eseguire «se $a = b$ allora…», la CPU calcola $a - b$ e poi, in base al flag Z, decide se saltare a un'altra istruzione.

### 2.2 L'unità di controllo

È il «direttore d'orchestra»: in base all'istruzione corrente e allo stato delle altre unità, decide quale operazione fare e manda i comandi corrispondenti. Contiene:

- il **PC** (*program counter*), un registro con l'**indirizzo** della prossima istruzione da eseguire;
- l'**IR** (*instruction register*), un registro che contiene l'istruzione in esecuzione;
- la **logica di controllo**, che interpreta il codice binario contenuto nell'IR e genera i comandi per la ALU, la FPU, i registri e la memoria.

---

## 3. Il ciclo di istruzione

Il processore ripete all'infinito lo stesso ciclo in tre fasi.

!!! tip "Da ricordare"
    1. **Fetch** (prelievo): copia nell'IR l'istruzione che si trova in memoria all'indirizzo contenuto nel PC, poi incrementa il PC.

        $$
        \text{IR} \leftarrow M[\text{PC}], \qquad \text{PC} \leftarrow \text{PC} + 1
        $$

    2. **Decode** (decodifica): la logica di controllo interpreta l'istruzione nell'IR e stabilisce quali unità attivare.

    3. **Execute** (esecuzione): le unità coinvolte eseguono l'operazione.

Incrementare il PC durante il fetch fa sì che, di norma, le istruzioni vengano eseguite in fila. Un'istruzione di **salto** modifica il PC durante l'esecuzione, e il fetch successivo preleva l'istruzione dal nuovo indirizzo: così si realizzano scelte e ripetizioni.

### 3.1 Un esempio passo per passo

Un programma minimo, già tradotto in linguaggio macchina, che calcola `y = x + 5`. Le istruzioni stanno agli indirizzi 200–202, i dati agli indirizzi 300 (`x`) e 301 (`y`). Supponiamo $x = 12$.

| indirizzo | contenuto | significato |
| --- | --- | --- |
| 200 | `LOAD R1, [300]` | copia in R1 il contenuto della cella 300 |
| 201 | `ADD R1, 5` | somma 5 a R1 |
| 202 | `STORE [301], R1` | scrivi R1 nella cella 301 |
| … | | |
| 300 | 12 | `x` |
| 301 | ? | `y` |

| passo | fase | PC | IR | effetto |
| --- | --- | --- | --- | --- |
| 1 | fetch | 200 → 201 | `LOAD R1, [300]` | |
| | decode, execute | 201 | | la memoria legge la cella 300; R1 = 12 |
| 2 | fetch | 201 → 202 | `ADD R1, 5` | |
| | decode, execute | 202 | | la ALU calcola 12 + 5; R1 = 17, flag Z = 0 |
| 3 | fetch | 202 → 203 | `STORE [301], R1` | |
| | decode, execute | 203 | | la memoria scrive 17 nella cella 301 |

Anche un'istruzione Python semplicissima diventa diverse istruzioni macchina, ognuna con il suo ciclo completo.

### 3.2 Quali operazioni sono elementari

Conoscere i blocchi del processore dice anche quali operazioni si possono considerare «di base» quando si descrive un algoritmo ([capitolo 8](08-algoritmi-e-diagrammi-di-flusso.md)):

| blocco | operazioni |
| --- | --- |
| ALU | `+ − × ÷` e resto fra interi; operazioni logiche (e, o, non); confronti `< > = ≤ ≥ ≠` |
| FPU | `+ − × ÷` fra numeri reali |
| CPU + memoria | leggere e scrivere un dato in memoria |
| CPU + I/O | leggere un dato da un dispositivo di ingresso o scriverlo su uno di uscita |

Tutto il resto, dal calcolo di una radice quadrata all'ordinamento di un elenco, è una combinazione di queste.

---

## 4. Il clock e i tempi di esecuzione

Tutto il calcolatore avanza al ritmo del **clock**, un segnale periodico che fa da riferimento comune.

- Il **periodo** $T$ è la durata di un ciclo di clock, in secondi.
- La **frequenza** $f = 1/T$ è il numero di cicli al secondo, in hertz (Hz).

Un processore a 2 GHz ha $T = 1 / (2 \cdot 10^9) = 0{,}5$ ns.

Un'operazione elementare dura un **ciclo macchina**, che è un numero intero di periodi di clock. Un'istruzione richiede un numero intero di cicli, che dipende dal suo tipo: un'operazione della ALU ne richiede pochi, una della FPU di più, un accesso alla memoria ancora di più, un'operazione di I/O moltissimi.

!!! tip "Da ricordare"
    $$
    \text{tempo di esecuzione} = \text{numero di istruzioni} \times \text{cicli medi per istruzione} \times T
    $$

    I cicli medi per istruzione dipendono dal **mix** di istruzioni del programma.

### 4.1 Esempio di calcolo

Un processore a 2 GHz esegue un programma di $5 \cdot 10^8$ istruzioni, così distribuite:

| tipo | quota | cicli |
| --- | --- | --- |
| ALU | 60 % | 1 |
| FPU | 10 % | 10 |
| memoria | 25 % | 4 |
| I/O | 5 % | 50 |

Cicli medi per istruzione: $0{,}60 \cdot 1 + 0{,}10 \cdot 10 + 0{,}25 \cdot 4 + 0{,}05 \cdot 50 = 0{,}6 + 1 + 1 + 2{,}5 = 5{,}1$.

Tempo: $5 \cdot 10^8 \times 5{,}1 \times 0{,}5\ \text{ns} = 1{,}275$ s.

Si noti che le istruzioni di I/O sono solo il 5 % ma pesano per metà del tempo: per velocizzare il programma conviene prima di tutto ridurre quelle.

### 4.2 L'algoritmo conta più del processore

Un programma ordina $n$ valori facendo circa $n^2$ operazioni, su un processore che ne esegue una ogni nanosecondo. Per $n = 10^6$:

$$
(10^6)^2 = 10^{12} \ \text{operazioni} \times 1\ \text{ns} = 1000\ \text{s} \approx 17\ \text{minuti}.
$$

Un algoritmo di ordinamento migliore fa circa $n \log_2 n \approx 10^6 \times 20 = 2 \cdot 10^7$ operazioni, cioè 0,02 secondi sulla stessa macchina.

Si può guardare la cosa al contrario: se il calcolatore diventa 1000 volte più veloce, quanti dati in più si elaborano nello stesso tempo? Dipende da come cresce il numero di operazioni con $n$.

| operazioni | dati elaborabili con un calcolatore 1000 volte più veloce |
| --- | --- |
| $n$ | 1000 volte tanti |
| $n \log n$ | qualche centinaio di volte tanti (circa 680 se oggi $n = 10^6$) |
| $n^2$ | $\sqrt{1000} \approx 31{,}6$ volte tanti |
| $n^3$ | $\sqrt[3]{1000} = 10$ volte tanti |
| $2^n$ | solo circa 10 dati in più ($2^{10} \approx 1000$) |

Per i problemi che crescono in fretta, un hardware più veloce aiuta pochissimo: serve un algoritmo migliore.

---

## Esercizi

1. A che cosa serve il registro PC? E perché viene incrementato già durante il fetch, prima che l'istruzione sia eseguita?

    ??? question "Soluzione"
        Il PC contiene l'indirizzo della prossima istruzione da prelevare. Incrementarlo subito prepara il caso normale, in cui le istruzioni si eseguono in sequenza. Se l'istruzione corrente è un salto, durante l'esecuzione sovrascrive il PC con l'indirizzo di destinazione.

2. Quali flag si accendono dopo che la ALU ha calcolato, su 8 bit in complemento a due, $01111111 + 00000001$?

    ??? question "Soluzione"
        Il risultato è $10000000$, cioè $-128$: non è zero (Z = 0), è negativo (S = 1), non c'è riporto oltre l'MSB (C = 0), e due positivi hanno dato un negativo, quindi c'è overflow (V = 1).

3. Un processore ha un clock a 3 GHz. Quanto dura un ciclo? Quante istruzioni al secondo esegue se ogni istruzione richiede in media 2 cicli?

    ??? question "Soluzione"
        $T = 1/(3 \cdot 10^9) \approx 0{,}33$ ns. Un'istruzione dura in media $0{,}67$ ns, quindi se ne eseguono $1{,}5 \cdot 10^9$ al secondo.

4. Un programma esegue $2 \cdot 10^9$ istruzioni: 70 % ALU (1 ciclo), 20 % memoria (5 cicli), 10 % FPU (8 cicli), su un processore a 1 GHz. Quanto dura? Di quanto si riduce il tempo se si dimezzano i cicli degli accessi in memoria?

    ??? question "Soluzione"
        Cicli medi: $0{,}7 + 0{,}2 \cdot 5 + 0{,}1 \cdot 8 = 0{,}7 + 1 + 0{,}8 = 2{,}5$. Tempo: $2 \cdot 10^9 \times 2{,}5 \times 1$ ns $= 5$ s.
        Con 2,5 cicli per gli accessi in memoria: $0{,}7 + 0{,}5 + 0{,}8 = 2{,}0$ cicli, tempo 4 s. Il guadagno è del 20 %.

5. Un algoritmo richiede $n^2$ operazioni e oggi elabora 10 000 dati in un'ora. Quanti ne elaborerebbe in un'ora con un calcolatore 100 volte più veloce? E se l'algoritmo richiedesse $2^n$ operazioni e oggi arrivasse a $n = 40$?

    ??? question "Soluzione"
        Con $n^2$: servono $n'^2 = 100 \, n^2$, cioè $n' = 10\,n = 100\,000$ dati. Con $2^n$: $2^{n'} = 100 \cdot 2^{40}$, cioè $n' = 40 + \log_2 100 \approx 46{,}6$: si passa da 40 a 46 dati.

---

!!! note "Vedi anche"
    [Memoria, bus e sistema operativo](07-memoria-bus-e-sistema-operativo.md) — da dove arrivano istruzioni e dati, e chi decide quale programma usa il processore.
