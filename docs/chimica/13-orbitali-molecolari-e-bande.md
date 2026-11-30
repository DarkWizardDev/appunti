# Orbitali molecolari e bande

La teoria del legame di valenza descrive un legame come sovrapposizione di due orbitali di due atomi. La teoria degli **orbitali molecolari** (MO) fa un passo in più: gli orbitali atomici si combinano in orbitali nuovi che appartengono **all'intera molecola**. Il prezzo è un modello meno intuitivo; il guadagno è che spiega fatti su cui le teorie precedenti falliscono, come il magnetismo dell'ossigeno. Estesa a un cristallo con miliardi di atomi, la stessa idea diventa la **teoria delle bande**, che spiega perché un materiale è un conduttore, un isolante o un semiconduttore.

!!! note "Prerequisiti"
    - [Legami multipli e idrocarburi](../chimica/12-legami-multipli-e-idrocarburi.md): legami σ e π, il problema dell'ossigeno.
    - [Configurazione elettronica](../chimica/07-configurazione-elettronica.md): principio di Pauli, regola di Hund.

---

## 1. Perché un'altra teoria

Lewis e il legame di valenza descrivono l'ossigeno O₂ con un doppio legame e tutti gli elettroni appaiati: dovrebbe essere **diamagnetico**. Invece è **paramagnetico**, attratto da un magnete, segno che ha elettroni spaiati.

La teoria degli orbitali molecolari fu sviluppata fra la fine degli anni Venti e l'inizio dei Trenta da Friedrich Hund, Robert Mulliken (Nobel per la chimica 1966) e John Lennard-Jones. Serve a calcolare l'energia delle molecole e a spiegarne il comportamento magnetico. Nel 1928 Felix Bloch ne estese le idee agli elettroni di un solido cristallino: è l'origine della teoria delle bande.

---

## 2. Orbitali di legame e di antilegame

!!! tip "Da ricordare: le regole della teoria MO"
    - Gli orbitali atomici degli atomi legati si combinano in **orbitali molecolari**, che appartengono a tutta la molecola.
    - Da $n$ orbitali atomici si ottengono sempre **$n$ orbitali molecolari**: metà di **legame**, a energia più bassa degli orbitali di partenza, e metà di **antilegame** (indicati con un asterisco, *), a energia più alta.
    - Gli elettroni occupano gli orbitali molecolari con le stesse regole degli orbitali atomici: in ordine di energia crescente, al massimo due per orbitale con spin opposti (Pauli), uno per orbitale con spin paralleli negli orbitali degeneri prima di appaiarsi (Hund).

### 2.1 La molecola H₂

I due orbitali 1s si possono combinare in due modi.

| Combinazione | Orbitale molecolare | Densità elettronica fra i nuclei | Energia |
| --- | --- | --- | --- |
| Costruttiva (le due onde si sommano) | σ1s, di legame | aumenta: gli elettroni tengono insieme i nuclei | più bassa degli 1s |
| Distruttiva (le due onde si sottraggono) | σ*1s, di antilegame | diminuisce, con un piano nodale fra i nuclei | più alta degli 1s |

I due elettroni di H₂ vanno entrambi nel σ1s, con spin opposti: la loro energia è più bassa di quella che avevano negli atomi separati, e la molecola è stabile.

### 2.2 L'ordine di legame

!!! tip "Da ricordare: la definizione"
    $$
    \text{ordine di legame} = \tfrac12\,(\text{elettroni di legame} - \text{elettroni di antilegame})
    $$

    Ordine 1 = legame singolo, 2 = doppio, 3 = triplo. Nelle specie con un numero dispari di elettroni si ottengono ordini frazionari. Con ordine 0 la molecola non si forma.

| Specie | Elettroni | Configurazione | Ordine di legame |
| --- | --- | --- | --- |
| H₂⁺ | 1 | σ1s¹ | ½ |
| H₂ | 2 | σ1s² | 1 |
| He₂⁺ | 3 | σ1s² σ*1s¹ | ½ |
| He₂ | 4 | σ1s² σ*1s² | 0 |

He₂ non esiste: i due elettroni di antilegame annullano l'effetto dei due di legame, e non c'è guadagno di energia. È la spiegazione MO del fatto che i gas nobili siano monoatomici. Lo ione He₂⁺ invece, con ordine ½, esiste ed è stato osservato.

---

## 3. Le molecole biatomiche del secondo periodo

Con gli orbitali 2p si formano due tipi di orbitali molecolari, come nel legame di valenza:

- **σ2p** e **σ*2p**, dalla sovrapposizione coassiale dei due $2p_z$, diretti lungo l'asse della molecola;
- **π2p** e **π*2p**, dalla sovrapposizione laterale dei $2p_x$ e dei $2p_y$: due π di uguale energia e due π* di uguale energia.

L'ordine delle energie degli orbitali molecolari di valenza dipende dall'elemento.

| Molecole | Ordine dei livelli, dal basso |
| --- | --- |
| O₂, F₂ (e Ne₂) | σ2s < σ*2s < **σ2p < π2p** < π*2p < σ*2p |
| Li₂, B₂, C₂, N₂ | σ2s < σ*2s < **π2p < σ2p** < π*2p < σ*2p |

!!! info "Approfondimento: perché σ2p e π2p si scambiano"
    Negli elementi a sinistra del periodo, fino all'azoto, i livelli 2s e 2p hanno energie vicine e si mescolano: l'interazione fra 2s e 2p spinge il σ2p sopra i π2p. In ossigeno e fluoro il 2s è molto più basso del 2p, il mescolamento è trascurabile e vale l'ordine «normale». Per l'ordine di legame lo scambio non cambia nulla; può cambiare invece quali elettroni sono spaiati, come mostra il boro.

### 3.1 Azoto, ossigeno e fluoro

Si contano gli elettroni di valenza e si riempiono gli orbitali molecolari in ordine di energia.

| Molecola | Elettroni di valenza | Configurazione di valenza | Ordine | Elettroni spaiati | Magnetismo |
| --- | --- | --- | --- | --- | --- |
| N₂ | 10 | σ2s² σ*2s² π2p⁴ σ2p² | 3 | 0 | diamagnetica |
| O₂ | 12 | σ2s² σ*2s² σ2p² π2p⁴ π*2p² | 2 | 2 | paramagnetica |
| F₂ | 14 | σ2s² σ*2s² σ2p² π2p⁴ π*2p⁴ | 1 | 0 | diamagnetica |

Nell'ossigeno gli ultimi due elettroni entrano nei due orbitali π* degeneri: per la regola di Hund uno per orbitale, con spin paralleli. Ecco i due elettroni spaiati.

- **Paramagnetismo**: una sostanza con elettroni spaiati è attratta da un campo magnetico. L'ossigeno liquido versato fra i poli di una calamita vi resta sospeso.
- **Diamagnetismo**: una sostanza con tutti gli elettroni appaiati è debolmente **respinta** da un campo magnetico. L'azoto liquido versato fra gli stessi poli scorre via.

Il magnetismo si misura per esempio con la **bilancia di Gouy**: il campione è appeso fra i poli di un elettromagnete; se è paramagnetico viene attirato nel campo e sembra pesare di più, se è diamagnetico sembra pesare un po' meno. Il diamagnetismo, quindi, non è solo «non essere attratti»: è un debole effetto di repulsione, comune alla maggior parte delle sostanze.

!!! tip "Da ricordare: che cosa aggiunge la teoria MO"
    Per N₂ (ordine 3) e F₂ (ordine 1) la teoria conferma le strutture di Lewis. Per O₂ conferma il doppio legame e in più spiega il paramagnetismo, che nessuna delle teorie precedenti spiegava. L'ordine di legame è coerente con forza e lunghezza: N≡N 941 kJ/mol e 1,10 Å, O=O 495 kJ/mol e 1,21 Å, F–F 155 kJ/mol e 1,42 Å.

### Esempio svolto

**Testo.** Prevedi ordine di legame e magnetismo della molecola B₂ (il boro ha 3 elettroni di valenza). Il dato sperimentale è che B₂ è paramagnetica: quale ordine dei livelli lo spiega?

**Svolgimento.**

1. Elettroni di valenza: 2 × 3 = 6.
2. Con l'ordine valido fino all'azoto (π2p sotto σ2p): σ2s² σ*2s² π2p². I due elettroni π vanno nei due π2p degeneri, uno per orbitale: **due elettroni spaiati**.
3. Con l'ordine di O₂ e F₂ (σ2p sotto π2p): σ2s² σ*2s² σ2p². I due elettroni sarebbero appaiati nel σ2p: **nessun elettrone spaiato**.
4. In entrambi i casi l'ordine di legame è $\tfrac12(4 - 2) = 1$.

**Risultato.** Ordine di legame 1. Il paramagnetismo osservato si spiega solo con l'ordine in cui i π2p stanno sotto il σ2p: è proprio una delle prove sperimentali dello scambio dei livelli.

### 3.2 HOMO e LUMO

- **HOMO** (*Highest Occupied Molecular Orbital*): l'orbitale molecolare occupato a energia più alta.
- **LUMO** (*Lowest Unoccupied Molecular Orbital*): l'orbitale molecolare vuoto a energia più bassa.

La differenza di energia fra HOMO e LUMO è legata alla minima energia necessaria per eccitare un elettrone della molecola, e quindi a quale luce la molecola assorbe. In N₂ l'HOMO è il σ2p e il LUMO il π*2p.

### 3.3 Il metodo in breve

1. Individuare gli orbitali atomici di valenza dei due atomi.
2. Combinarli in coppie di orbitali di legame e di antilegame, con l'ordine dei livelli adatto (quello «dell'azoto» fino a N, quello «dell'ossigeno» da O in poi).
3. Contare gli elettroni di valenza, aggiungendone uno per ogni carica negativa e togliendone uno per ogni carica positiva.
4. Riempire gli orbitali in ordine di energia, con Pauli e Hund.
5. Calcolare l'ordine di legame e contare gli elettroni spaiati.

---

## 4. Le molecole eteronucleari

Per una molecola formata da due elementi diversi il ragionamento è lo stesso. La differenza è che i due atomi hanno livelli di energia diversi.

- Gli orbitali atomici dell'atomo **più elettronegativo** stanno a energia **più bassa**: il suo nucleo trattiene di più gli elettroni.
- Un orbitale molecolare riceve un contributo maggiore dall'orbitale atomico di energia più vicina. Gli orbitali di legame hanno quindi più «carattere» dell'atomo più elettronegativo, quelli di antilegame dell'altro: è la versione MO della polarità del legame.

### Esempio svolto

**Testo.** Il monossido di carbonio CO ha lo stesso numero di elettroni di valenza di N₂. Ricava l'ordine di legame e il magnetismo.

**Svolgimento.**

1. Elettroni di valenza: 4 + 6 = 10, come N₂ (le due molecole sono **isoelettroniche**).
2. Gli orbitali dell'ossigeno stanno più in basso di quelli del carbonio, ma lo schema dei livelli è quello dell'azoto: σ2s² σ*2s² π2p⁴ σ2p².
3. Ordine di legame: $\tfrac12(8 - 2) = 3$. Tutti gli elettroni appaiati.

**Risultato.** Ordine 3, un triplo legame come nella struttura di Lewis :C≡O:; molecola diamagnetica. Con 1072 kJ/mol, il legame C≡O è fra i più forti che si conoscano.

---

## 5. Dai livelli energetici alle bande

Che cosa succede se invece di due atomi se ne legano moltissimi, in un cristallo? Ogni atomo non è legato a uno solo ma a molti vicini, e il numero di orbitali da combinare cresce enormemente.

| Atomi di litio | Orbitali 2s combinati | Orbitali molecolari |
| --- | --- | --- |
| 2 | 2 | 1 di legame + 1 di antilegame |
| 4 | 4 | 4, più ravvicinati |
| $N$ (un cristallo, $N \approx 10^{23}$) | $N$ | $N$ livelli così fitti da formare una **banda** continua |

Una **banda** è un insieme praticamente continuo di livelli energetici. Si forma una banda per ogni tipo di orbitale atomico (una banda 1s, una 2s, una 2p…). Fra una banda e l'altra può restare un intervallo di energie non permesse: la **banda proibita**, o *band gap*.

### 5.1 Il livello di Fermi

Gli elettroni si distribuiscono nelle bande come negli orbitali molecolari: due per livello, a partire dal basso. Nel litio, con un elettrone 2s per atomo, $N$ atomi portano $N$ elettroni, che occupano $N/2$ livelli: la metà inferiore della banda 2s è piena, la metà superiore vuota.

!!! tip "Da ricordare: il livello di Fermi"
    Il livello più alto che sarebbe occupato allo zero assoluto si chiama **livello di Fermi**, e la sua energia **energia di Fermi**.

A temperatura maggiore di zero, dato che i livelli di una banda sono vicinissimi, una piccola frazione degli elettroni appena sotto il livello di Fermi viene eccitata termicamente in livelli vuoti appena sopra.

### 5.2 Banda di valenza e banda di conduzione

| Orbitali atomici di origine | Banda | Riempimento |
| --- | --- | --- |
| interni | bande interne | piene, come gli orbitali da cui derivano |
| di valenza | **banda di valenza** | piena o parzialmente piena |
| vuoti, a energia più alta | **banda di conduzione** | vuota |

Perché un elettrone conduca, deve poter passare a un livello vuoto vicino: solo così acquista energia dal campo elettrico e si muove. Un'immagine utile è un parcheggio: un'auto può spostarsi solo se ci sono posti liberi. In una banda **parzialmente piena** gli elettroni hanno livelli liberi a portata di mano e si muovono facilmente; in una banda **completamente piena** non possono muoversi, finché qualcuno non salta nella banda vuota successiva.

---

## 6. Conduttori, isolanti e semiconduttori

| Materiale | Situazione delle bande | Gap | Esempio |
| --- | --- | --- | --- |
| **Conduttore** | banda di valenza parzialmente piena, oppure piena ma sovrapposta a una vuota | nullo | litio, berillio, rame |
| **Semiconduttore** | banda di valenza piena, banda di conduzione vuota ma vicina | piccolo, fino a circa 3 eV | silicio 1,12 eV, germanio 0,67 eV |
| **Isolante** | banda di valenza piena, banda di conduzione lontana | grande | diamante 5,5 eV |

**Conduttori.** Ci sono due possibilità.

- La banda di valenza è **semipiena** perché gli orbitali di valenza erano semipieni: il litio, 1s² 2s¹, occupa metà della banda 2s.
- La banda di valenza è **piena**, ma si **sovrappone** alla banda vuota successiva: il berillio, 1s² 2s², ha la banda 2s piena, ma questa si sovrappone alla banda 2p vuota, e gli elettroni passano dall'una all'altra senza spendere energia. Per questo conducono anche i metalli alcalino-terrosi.

**Isolanti.** L'ultima banda occupata è piena e la successiva è troppo lontana: né l'agitazione termica né la luce visibile bastano a far saltare gli elettroni.

**Semiconduttori.** Banda di valenza piena, ma banda di conduzione abbastanza vicina perché alcuni elettroni la raggiungano. I più importanti sono silicio e germanio.

| Materiale | Gap (eV) |
| --- | --- |
| Germanio | 0,67 |
| Silicio | 1,12 |
| Arseniuro di gallio | 1,42 |
| Solfuro di cadmio | 2,4 |
| Diamante | 5,5 |

!!! tip "Da ricordare"
    I confini fra semiconduttori e isolanti non sono netti, e testi diversi usano soglie diverse. Conta l'ordine: **conduttore** (gap nullo) < **semiconduttore** (gap piccolo) < **isolante** (gap grande).

### 6.1 Semiconduttori intrinseci

Un **semiconduttore intrinseco** conduce per le sue proprietà, senza aggiunte. Gli elettroni passano dalla banda di valenza a quella di conduzione assorbendo energia:

- **termica** (termoconduzione);
- **luminosa** (fotoconduzione): un fotone con energia almeno pari al gap promuove un elettrone.

Quando un elettrone salta nella banda di conduzione, nella banda di valenza lascia un posto vuoto, una **lacuna** (o buca) positiva. Un elettrone vicino occupa la lacuna e ne lascia un'altra al suo posto, che viene colmata da un altro elettrone, e così via: gli elettroni si spostano in un verso, la lacuna nel verso opposto, come una carica positiva. Nei semiconduttori la conduzione ha quindi **due portatori di carica**: gli elettroni nella banda di conduzione e le lacune nella banda di valenza.

Il colore del **solfuro di cadmio**, CdS, è un esempio di questo meccanismo. Il gap è 2,4 eV, che corrisponde a una lunghezza d'onda di circa 520 nm: la luce violetta e blu, più energetica, viene assorbita e promuove elettroni nella banda di conduzione (fotoconduzione); la luce di lunghezza d'onda maggiore non ha energia sufficiente e viene riflessa. Il CdS appare giallo.

### Esempio svolto

**Testo.** Qual è la lunghezza d'onda massima della luce capace di provocare fotoconduzione nel silicio (gap 1,12 eV)? 1 eV = 1,602 × 10⁻¹⁹ J.

**Svolgimento.**

1. Energia del gap: $E = 1{,}12 \times 1{,}602 \times 10^{-19} = 1{,}79 \times 10^{-19}$ J.
2. $\lambda_\text{max} = hc/E = (6{,}626 \times 10^{-34} \times 3{,}00 \times 10^{8}) / 1{,}79 \times 10^{-19} = 1{,}11 \times 10^{-6}$ m.

**Risultato.** Circa 1110 nm, nel vicino infrarosso: tutta la luce visibile ha energia sufficiente. È per questo che il silicio funziona bene nelle celle fotovoltaiche e nei sensori delle fotocamere.

### 6.2 L'effetto della temperatura

| | Metalli | Semiconduttori e isolanti |
| --- | --- | --- |
| Resistenza elettrica al crescere di T | **aumenta**, in modo circa lineare | **diminuisce**, in modo esponenziale |
| Perché | gli ioni del reticolo vibrano di più e ostacolano il moto degli elettroni | più elettroni vengono promossi nella banda di conduzione: più portatori di carica |

Un filo di rame scaldato conduce quindi **peggio**, un cristallo di silicio scaldato **meglio**. Nel semiconduttore intrinseco la conduzione diventa apprezzabile solo sopra una certa temperatura, quando l'agitazione termica basta a superare il gap per un numero sufficiente di elettroni.

### 6.3 Semiconduttori estrinseci: il drogaggio

Il silicio puro conduce poco. Il silicio sta sotto il carbonio e cristallizza con la struttura del diamante: ogni atomo forma quattro legami covalenti con quattro vicini, e tutti gli elettroni di valenza sono impegnati. Per aumentarne la conducibilità si aggiungono piccolissime quantità di impurezze: è il **drogaggio**, che crea livelli di energia nuovi dentro il gap.

| | Drogaggio di tipo n | Drogaggio di tipo p |
| --- | --- | --- |
| Drogante | elemento del gruppo 15: fosforo, arsenico | elemento del gruppo 13: boro, gallio |
| Che cosa succede | il drogante ha 5 elettroni di valenza: 4 formano i legami con i silicio vicini, il quinto resta libero | il drogante ha 3 elettroni di valenza: per legarsi a quattro silicio ne manca uno, e si crea una lacuna |
| Nel modello a bande | **livello donatore** appena sotto la banda di conduzione | **livello accettore** appena sopra la banda di valenza |
| Portatori di carica | **elettroni**, negativi | **lacune**, positive |

!!! tip "Da ricordare: due condizioni per un buon semiconduttore drogato"
    - **Drogante in quantità minime** (dell'ordine di un atomo ogni milione): l'atomo drogante ha dimensioni diverse dal silicio e deforma il reticolo, e un reticolo deformato ostacola proprio la conduzione. Se ne mette quanto basta per avere portatori liberi.
    - **Monocristallo**: tutti gli atomi orientati allo stesso modo in tutto il volume, senza bordi fra grani diversi che ostacolerebbero il moto degli elettroni.

Accostando una zona di tipo n e una di tipo p si ottiene una **giunzione p-n**, alla base di diodi, transistor e celle solari.

---

## Esercizi

### Orbitali molecolari

1. Calcola l'ordine di legame e prevedi il comportamento magnetico di H₂⁺, H₂, He₂⁺, He₂, N₂, O₂, F₂.

    ??? question "Soluzione"
        H₂⁺ ½, paramagnetico · H₂ 1, diamagnetico · He₂⁺ ½, paramagnetico · He₂ 0, non si forma · N₂ 3, diamagnetico · O₂ 2, paramagnetico · F₂ 1, diamagnetico.

2. Perché la molecola He₂ non esiste?

    ??? question "Soluzione"
        Due elettroni di legame e due di antilegame: ordine di legame 0, nessun guadagno di energia rispetto agli atomi separati.

3. Calcola l'ordine di legame di O₂⁺ e O₂⁻. Ordina O₂⁺, O₂, O₂⁻ per lunghezza di legame crescente.

    ??? question "Soluzione"
        O₂⁺ (11 elettroni di valenza): $\tfrac12(8 - 3) = 2{,}5$. O₂⁻ (13): $\tfrac12(8 - 5) = 1{,}5$. Ordine più alto, legame più corto: O₂⁺ < O₂ < O₂⁻.

4. Che cosa spiega la teoria MO per l'ossigeno che il legame di valenza non spiega?

    ??? question "Soluzione"
        Il paramagnetismo: i due elettroni negli orbitali π* degeneri sono spaiati, per la regola di Hund.

5. Che cosa sono HOMO e LUMO? Quali sono per N₂?

    ??? question "Soluzione"
        L'orbitale molecolare occupato a energia più alta e quello vuoto a energia più bassa. Per N₂: HOMO σ2p, LUMO π*2p.

6. In NO, gli orbitali atomici di quale atomo sono a energia più bassa? Qual è l'ordine di legame? La molecola è paramagnetica?

    ??? question "Soluzione"
        Quelli dell'ossigeno, più elettronegativo. 11 elettroni di valenza: σ2s² σ*2s² π2p⁴ σ2p² π*2p¹, ordine $\tfrac12(8 - 3) = 2{,}5$. Un elettrone spaiato: paramagnetica, è un radicale.

7. Lo ione N₂⁺ si forma togliendo un elettrone a N₂. Calcola l'ordine di legame: il legame è più forte o più debole che in N₂?

    ??? question "Soluzione"
        L'elettrone si toglie dall'HOMO, il σ2p, di legame: σ2s² σ*2s² π2p⁴ σ2p¹, ordine $\tfrac12(7 - 2) = 2{,}5$. Il legame è più debole e più lungo che in N₂, e lo ione è paramagnetico.

8. Lo ione CN⁻ è isoelettronico con N₂ e CO. Qual è il suo ordine di legame?

    ??? question "Soluzione"
        4 + 5 + 1 = 10 elettroni di valenza, come N₂: ordine di legame 3.

### Bande

1. Il litio ha la banda 2s semipiena, il berillio piena. Perché sono entrambi conduttori?

    ??? question "Soluzione"
        Nel litio la banda semipiena ha livelli vuoti subito sopra quelli occupati. Nel berillio la banda 2s piena si sovrappone alla 2p vuota, e gli elettroni passano dall'una all'altra senza spesa di energia.

2. Classifica come conduttore, semiconduttore o isolante un materiale con gap di 0 eV, 1,1 eV, 6 eV.

    ??? question "Soluzione"
        Conduttore, semiconduttore (come il silicio), isolante (come il diamante).

3. Perché un filo di rame conduce peggio se scaldato, mentre il silicio conduce meglio?

    ??? question "Soluzione"
        Nel rame l'energia termica fa vibrare di più gli ioni, che ostacolano gli elettroni. Nel silicio fa saltare più elettroni nella banda di conduzione: più portatori di carica.

4. Perché il CdS è giallo? Che cos'è la fotoconduzione?

    ??? question "Soluzione"
        Il CdS assorbe la luce violetta e blu, che ha energia sufficiente a superare il gap, e riflette il resto: appare giallo. La fotoconduzione è la conduzione dovuta agli elettroni promossi nella banda di conduzione dall'assorbimento di luce.

5. Silicio drogato con arsenico: tipo n o p? E con gallio? Quali sono i portatori di carica nei due casi?

    ??? question "Soluzione"
        Arsenico (gruppo 15): tipo n, portatori elettroni. Gallio (gruppo 13): tipo p, portatori lacune.

6. Perché il drogante si aggiunge in quantità minime? Perché il silicio dev'essere un monocristallo?

    ??? question "Soluzione"
        Il drogante deforma il reticolo, e un reticolo deformato ostacola la conduzione: se ne mette il minimo necessario. Nel monocristallo non ci sono bordi fra grani diversi che ostacolino il moto degli elettroni.

7. Calcola la lunghezza d'onda massima della luce che provoca fotoconduzione nel germanio (gap 0,67 eV).

    ??? question "Soluzione"
        $E = 0{,}67 \times 1{,}602 \times 10^{-19} = 1{,}07 \times 10^{-19}$ J; $\lambda = 1{,}988 \times 10^{-25} / 1{,}07 \times 10^{-19} = 1{,}85 \times 10^{-6}$ m, circa 1850 nm, nell'infrarosso.

---

!!! note "Vedi anche"
    - [Legami multipli e idrocarburi](../chimica/12-legami-multipli-e-idrocarburi.md) — legami σ e π nel legame di valenza.
    - [Legame metallico e solidi](../chimica/14-legame-metallico-e-solidi.md) — il modello a mare di elettroni e la classificazione dei solidi.
    - [Orbitali e numeri quantici](../chimica/06-orbitali-e-numeri-quantici.md) — l'effetto fotoelettrico, parente della fotoconduzione.
