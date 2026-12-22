# La mole e le formule

Come si passa dalla massa che si pesa in laboratorio al numero di particelle che reagiscono, quanta precisione si può dichiarare in un risultato, e come si ricava la formula di un composto dalla sua composizione.

!!! note "Prerequisiti"
    [Nomenclatura e numero di ossidazione](../chimica/01-nomenclatura.md)

---

## 1. Massa molecolare e massa formula

La **massa molecolare** è la somma delle masse atomiche di tutti gli atomi della molecola, ciascuna moltiplicata per il numero di atomi presenti. Si esprime in unità di massa atomica (u).

$$
M_\text{NH₃} = 14{,}007\ \text{u} + 3 \times 1{,}008\ \text{u} = 17{,}031\ \text{u}
$$

Per un composto ionico si parla invece di **massa formula**, perché l'entità di riferimento è l'unità formula e non una molecola:

$$
M_\text{CaF₂} = 40{,}078\ \text{u} + 2 \times 18{,}998\ \text{u} = 78{,}074\ \text{u}
$$

In un composto ionico come CaF₂ formula minima e «formula molecolare» coincidono: il solido è un reticolo di ioni, gli indici sono già i più piccoli interi possibili e non esiste una molecola da moltiplicare.

---

## 2. La mole e il numero di Avogadro

### 2.1 Perché serve

Un cucchiaino d'acqua (5 mL) contiene circa 2 × 10²³ molecole. Serve un'unità di misura che descriva numeri così grandi e li colleghi a una quantità che si può pesare.

!!! tip "Da ricordare"
    La **mole** è l'unità di misura della quantità di sostanza nel Sistema Internazionale. Una mole contiene un numero di Avogadro di particelle:

    $$
    N_A = 6{,}022 \times 10^{23}\ \text{mol}^{-1}
    $$

    Le «particelle» possono essere atomi, ioni, molecole o unità formula: dipende dalla sostanza, e va sempre specificato.

Storicamente la mole è stata definita come la quantità di sostanza che contiene tante particelle quanti sono gli atomi in 12 g esatti di carbonio-12. Da questa definizione si ricava $N_A$ dividendo la massa molare del carbonio-12 per la massa di un suo atomo, misurata sperimentalmente:

$$
N_A = \frac{12\ \text{g/mol}}{1{,}9926 \times 10^{-23}\ \text{g}} \approx 6{,}022 \times 10^{23}\ \text{mol}^{-1}
$$

Il valore è stato misurato con più metodi indipendenti che danno lo stesso risultato: è questo che rende la costante affidabile.

!!! warning "Attenzione"
    Dal 2019 il Sistema Internazionale ha capovolto la definizione: il numero di Avogadro è fissato per definizione al valore esatto $N_A = 6{,}02214076 \times 10^{23}\ \text{mol}^{-1}$, e la mole è la quantità di sostanza che contiene esattamente quel numero di particelle. Con la nuova definizione 12 g di carbonio-12 contengono una mole solo con un'ottima approssimazione, non più per definizione. Negli esercizi non cambia nulla: si usa $6{,}022 \times 10^{23}$.

| Campione | Contiene |
| --- | --- |
| 1 mol di O₂(g) | 6,022 × 10²³ molecole di O₂ |
| 1 mol di H₂O(l) | 6,022 × 10²³ molecole di H₂O |
| 1 mol di NaCl(s) | 6,022 × 10²³ unità formula di NaCl |

### 2.2 Le due facce della mole

!!! tip "Da ricordare"
    1. Una mole è la quantità in grammi di una sostanza pari alla sua massa molecolare (o atomica, o formula).
    2. Una mole è la quantità di sostanza che contiene un numero di Avogadro di particelle.

Sono la stessa cosa vista da due lati, ed è questa doppia natura a fare della mole un ponte fra ciò che si misura (la massa) e ciò che reagisce (il numero di particelle).

| Sostanza | Massa atomica o molecolare | Una mole pesa |
| --- | --- | --- |
| idrogeno atomico, H | ≈ 1 | 1 g |
| idrogeno molecolare, H₂ | ≈ 2 | 2 g |
| ossigeno molecolare, O₂ | 16 × 2 = 32 | 32 g |

!!! warning "Attenzione"
    Se non si specifica altro, «idrogeno» e «ossigeno» indicano la forma molecolare in cui esistono in condizioni ambientali, H₂ e O₂. «Una mole di ossigeno» pesa 32 g, non 16 g.

Nei testi più datati si incontra il **grammo atomo**: la quantità in grammi di un elemento pari alla sua massa atomica, cioè quella che contiene un numero di Avogadro di atomi di quell'elemento. È una mole di atomi con un altro nome.

---

## 3. Massa molare e conversioni

### 3.1 La massa molare

!!! tip "Da ricordare"
    La **massa molare** $M$ è la massa di una mole di sostanza, in g/mol. Coincide numericamente con la massa atomica, molecolare o formula espressa in u: per questo basta la tavola periodica per calcolarla.

Una mole di mercurio, per esempio, ha massa atomica 200,6 u, pesa 200,6 g e contiene $N_A$ atomi di Hg.

Le conversioni sono due, e bastano per quasi tutto:

$$
n = \frac{m}{M} \qquad\qquad N = n \cdot N_A
$$

dove $n$ è il numero di moli, $m$ la massa in grammi, $M$ la massa molare in g/mol e $N$ il numero di particelle.

```mermaid
flowchart LR
    m["massa (g)"] -- "÷ M" --> n["moli"]
    n -- "× M" --> m
    n -- "× N<sub>A</sub>" --> N["particelle"]
    N -- "÷ N<sub>A</sub>" --> n
```

La massa molare serve per passare dalla bilancia ai calcoli; il numero di Avogadro per passare dai calcoli al numero di particelle che reagiscono davvero.

!!! tip "Da ricordare: lo stato fisico"
    Nelle reazioni va sempre indicato lo stato fisico di ogni sostanza nelle condizioni in cui la reazione avviene: (s) solido, (l) liquido, (g) gassoso, (aq) in soluzione acquosa. Senza altre indicazioni ci si riferisce alle condizioni ambiente, per convenzione 25 °C.

### Esempio svolto: dai grammi agli atomi

**Testo.** Quante moli e quanti atomi ci sono in 50,0 g di rame?

**Svolgimento.**

1. Dalla tavola periodica, la massa atomica del rame è 63,55: una mole di atomi di rame pesa 63,55 g.
2. Moli: $n = 50{,}0\ \text{g} \,/\, 63{,}55\ \text{g/mol} = 0{,}7868\ \text{mol}$.
3. Atomi: $N = 0{,}7868\ \text{mol} \times 6{,}022 \times 10^{23}\ \text{mol}^{-1} = 4{,}738 \times 10^{23}$.
4. Il dato meno preciso è 50,0 (3 cifre significative), quindi il risultato va scritto con 3 cifre (vedi [§ 4](#4-le-cifre-significative)).

**Risultato.** 0,787 mol, cioè 4,74 × 10²³ atomi di rame. È meno di un numero di Avogadro, perché è una frazione di mole, ma resta un numero enorme di atomi.

### Esempio svolto: ordinare senza calcolatrice

**Testo.** Metti in ordine crescente di numero di atomi di carbonio: (1) 16 g di metano CH₄; (2) 0,5 mol di propano C₃H₈; (3) 1,2 × 10²⁴ molecole di monossido di carbonio CO.

**Svolgimento.**

| # | Campione | Ragionamento | Atomi di C |
| --- | --- | --- | --- |
| 1 | 16 g di CH₄ | $M$ = 16 g/mol, quindi 1 mol di CH₄; un C per molecola | 1 $N_A$ |
| 2 | 0,5 mol di C₃H₈ | tre C per molecola: 3 × 0,5 = 1,5 mol di C | 1,5 $N_A$ |
| 3 | 1,2 × 10²⁴ molecole di CO | 1,2 × 10²⁴ ≈ 2 $N_A$; un C per molecola | 2 $N_A$ |

**Risultato.** 1 < 2 < 3. Basta ragionare in multipli di $N_A$: la calcolatrice non serve.

### Esempio svolto: dai grammi alle molecole

**Testo.** A quante moli e a quante molecole corrispondono 22,00 g di CO₂?

**Svolgimento.**

1. $M_\text{CO₂} = 12{,}01 + 2 \times 16{,}00 = 44{,}01\ \text{g/mol}$.
2. $n = 22{,}00 / 44{,}01 = 0{,}4999\ \text{mol}$.
3. $N = 0{,}4999 \times 6{,}022 \times 10^{23} = 3{,}010 \times 10^{23}$ molecole.

**Risultato.** 0,4999 mol, cioè 3,010 × 10²³ molecole. Il risultato non è esattamente 0,5 perché la massa molare della CO₂ non è 44 tondo ma 44,01: con quattro cifre significative nei dati, la differenza si vede. È un buon esempio di quando arrotondare è innocuo e quando conviene portarsi dietro le cifre.

### Esempio svolto: leggere una formula

**Testo.** L'etanolo ha formula C₂H₆O e massa molare 46,07 g/mol. Che cosa dice la formula sul carbonio?

**Svolgimento.** La stessa informazione si legge in sei modi:

1. 2 atomi di C in ogni molecola di etanolo;
2. 2 moli di atomi di C in ogni mole di etanolo;
3. 2 × 6,022 × 10²³ = 1,204 × 10²⁴ atomi di C in ogni mole di etanolo;
4. 2 × 12,01 u = 24,02 u di carbonio in ogni molecola;
5. 24,02 g di C in ogni mole di etanolo, cioè il 52,14% della massa;
6. 12 protoni «di carbonio» in ogni molecola, perché ogni atomo di C ha *Z* = 6.

---

## 4. Le cifre significative

Ogni volta che si divide per ricavare le moli bisogna sapere quanta precisione si può tenere nel risultato. Le cifre significative servono a questo.

### 4.1 Il concetto

!!! tip "Da ricordare"
    **35 e 35,0 non sono la stessa cosa.** Scrivere 35 vuol dire che il valore vero può stare fra 34,5 e 35,5. Scrivere 35,0 vuol dire che anche lo zero è stato misurato: lo strumento era in grado di dire qualcosa di affidabile su quella cifra. Lo zero finale non è un riempitivo, è un'informazione sulla precisione.

### 4.2 Quali cifre contano

| # | Regola | Esempio |
| --- | --- | --- |
| 1 | Le cifre da 1 a 9 sono sempre significative, ovunque si trovino. | 382 → 3 cifre |
| 2 | Uno zero fra due cifre non nulle è sempre significativo. | 405 → 3 cifre |
| 3 | Gli zeri iniziali non sono significativi: servono solo a collocare la prima cifra nell'ordine di grandezza giusto. | 0,0047 → 2 cifre, non 5 |
| 4 | In un numero decimale, gli zeri dopo la prima cifra significativa sono significativi: sono stati misurati come zero. | 2,50 → 3 cifre; 35,0 → 3 cifre |
| 5 | Gli zeri finali di un numero intero sono ambigui. | 4500 → 2, 3 o 4 cifre? Non si sa. |

### 4.3 La notazione esponenziale risolve l'ambiguità

Scrivendo 4500 non c'è modo di dire se gli zeri sono stati misurati o servono solo a dare l'ordine di grandezza; e non si possono togliere, perché il numero diventerebbe 45. La soluzione è la **notazione esponenziale**: una sola cifra prima della virgola, moltiplicata per una potenza di 10. Così sono scritte tutte e sole le cifre significative.

| Notazione esponenziale | Cifre significative | Per esteso |
| --- | --- | --- |
| 2,07 × 10⁵ | 3 | |
| 2,070 × 10⁵ | 4 | sempre 207000, che non distingue i tre casi |
| 2,0700 × 10⁵ | 5 | |

La notazione esponenziale porta quindi un'informazione in più rispetto alla scrittura per esteso, e in più evita errori grossolani di ordine di grandezza: non è poco, in una materia dove si maneggiano abitualmente numeri come 10²³ e 10⁻¹⁹.

### 4.4 Le operazioni

!!! tip "Da ricordare"
    - **Moltiplicazione e divisione**: il risultato ha tante cifre significative quante ne ha il fattore che ne ha di meno.
    - **Addizione e sottrazione**: non si contano le cifre significative ma i **decimali**: il risultato ha tanti decimali quanti ne ha l'addendo che ne ha di meno.

Nel prodotto conta la misura meno certa, perché è quella che limita la certezza del risultato. Nell'esempio del rame, 50,0 ha 3 cifre significative e 63,55 ne ha 4: il risultato si scrive 0,787 e non 0,786782…; più cifre sarebbero precisione inventata.

Nelle somme la regola è diversa:

- 4,25 + 10,1 + 0,362 = 14,712 → si scrive **14,7** (10,1 ha un solo decimale).
- 5678 + 3,4 = 5681,4 → si scrive **5681** (il primo addendo non ha decimali), e non 5,7 × 10³, che si otterrebbe applicando per errore la regola del prodotto.

!!! warning "Attenzione"
    La regola delle cifre significative vale per prodotti e quozienti; per somme e differenze vale quella dei decimali. Confonderle è uno degli errori più comuni.

**Somme con ordini di grandezza diversi.** Conviene portare tutti i numeri allo stesso esponente prima di sommare, così da sommare direttamente le mantisse:

$$
3{,}12 \times 10^{2} + 2{,}64 \times 10^{3} = 0{,}312 \times 10^{3} + 2{,}64 \times 10^{3} = 2{,}952 \times 10^{3} \;\rightarrow\; 2{,}95 \times 10^{3}
$$

**Arrotondamento.** Si arrotonda per eccesso dal 5 compreso: se la prima cifra da scartare è 5 o più, l'ultima cifra tenuta sale di uno.

!!! info "Approfondimento: quando il numero comincia per 1"
    Se il risultato comincia con la cifra 1, spesso si tollera una cifra significativa in più. Il motivo è che l'incertezza relativa cambia molto con la prima cifra: un'unità sulla prima cifra significativa vale il 100% quando la cifra è 1, ma solo l'11% circa quando è 9. È una prassi, non una regola formale.

### 4.5 La regola d'oro: non arrotondare a metà strada

!!! tip "Da ricordare"
    Un esercizio non è mai una sola operazione: è una catena. Nei passaggi intermedi tieni qualche cifra in più e arrotonda **una volta sola, alla fine**, al numero di cifre significative permesso dal dato meno preciso.

Se si arrotonda a ogni passaggio, gli errori di arrotondamento si accumulano: basta che capiti più volte di arrotondare per eccesso perché l'ultima cifra del risultato finale ne risenta. Sapere fin dall'inizio che il dato meno preciso ha, per esempio, 3 cifre significative dice già quale sarà la precisione finale; il resto del calcolo va fatto senza buttare via informazione lungo la strada.

### 4.6 Da dove vengono le cifre: gli strumenti

Il numero di cifre significative di un dato non è una convenzione: viene dallo strumento. Una bilancia analitica da laboratorio arriva a quattro decimali in grammi (il decimo di milligrammo); una bilancia da cucina a uno o due. Le bilance a pesi dei chimici del Settecento e dell'Ottocento erano molto meno precise. Le cifre significative non sono formalismo: sono il modo onesto di dichiarare quanto si sa.

### 4.7 Precisione e accuratezza

Sono due qualità diverse di una misura, che nel linguaggio comune si confondono.

- **Precisione**: quanto i valori di misure ripetute sono vicini fra loro.
- **Accuratezza**: quanto la loro media è vicina al valore vero.

Una serie di misure può essere precisa ma non accurata. È il caso dell'**errore sistematico**, che si ripete uguale in ogni misura, per esempio una bilancia tarata male che sbaglia sempre nello stesso verso: ripetere la misura non serve, bisogna trovarne la causa. L'**errore casuale**, invece, cambia entità e segno da una misura all'altra e si riduce facendo la media di più misure.

!!! warning "Attenzione"
    Le cifre significative dicono quanto è precisa una misura, non garantiscono che sia accurata.

---

## 5. Le leggi ponderali

Sono le tre leggi sperimentali su cui poggia tutto il calcolo stechiometrico.

### 5.1 Conservazione della massa (Lavoisier)

!!! tip "Da ricordare"
    In una reazione chimica la somma delle masse dei reagenti è uguale alla somma delle masse dei prodotti. La materia non si crea e non si distrugge: si trasforma.

Lavoisier lo verificò alla fine del Settecento pesando con cura reagenti e prodotti in recipienti chiusi, per esempio nella decomposizione dell'acqua: H₂O(l) → H₂(g) + ½ O₂(g). È il motivo per cui le equazioni chimiche vanno bilanciate: lo stesso numero di atomi di ogni elemento fra reagenti e prodotti.

### 5.2 Proporzioni definite (Proust)

!!! tip "Da ricordare"
    In un dato composto gli elementi sono sempre combinati nello stesso rapporto di massa, qualunque sia la provenienza del campione.

Verifica su due campioni di diossido di carbonio di massa diversa:

| | Campione A | Campione B | Percentuale |
| --- | --- | --- | --- |
| Massa totale | 5,000 g | 12,000 g | |
| Carbonio | 1,364 g | 3,275 g | 27,29% in entrambi |
| Ossigeno | 3,636 g | 8,725 g | 72,71% in entrambi |

È esattamente il principio che rende lecito ricavare una formula dalle percentuali in massa ([§ 7](#7-dalla-composizione-alla-formula-minima)).

### 5.3 Proporzioni multiple (Dalton)

!!! tip "Da ricordare"
    Quando due elementi formano più composti, le masse di uno che si combinano con una stessa massa dell'altro stanno fra loro in rapporti di numeri interi piccoli.

Esempio: tre ossidi dell'azoto.

| Composto | Ossigeno combinato con 1,000 g di azoto | Rapporto rispetto a N₂O |
| --- | --- | --- |
| N₂O | 0,571 g | 1 |
| NO | 1,142 g | 2 |
| NO₂ | 2,284 g | 4 |

Fu proprio questa regolarità a suggerire a Dalton che la materia è fatta di atomi indivisibili: se gli elementi si combinassero con continuità, non ci sarebbe motivo di osservare rapporti interi.

---

## 6. Dalla formula alla composizione percentuale

È il primo dei tre esercizi tipici sulle formule. Ha un significato molto concreto: in un impianto industriale interessa sapere quanta massa di un certo elemento si ricava da una data quantità di materia prima.

### Esempio svolto

**Testo.** Qual è la percentuale in massa di calcio e di fosforo nel fosfato di calcio? (Ca 40,08; P 30,97; O 16,00)

**Svolgimento.**

1. Costruisci la formula: il catione è Ca²⁺, l'anione è il fosfato PO₄³⁻. Per bilanciare le cariche servono 3 calci (carica +6) e 2 fosfati (carica −6): Ca₃(PO₄)₂.
2. Calcola la massa di ciascun elemento in una mole:

    | Elemento | Moli | Calcolo | Massa (g) |
    | --- | --- | --- | --- |
    | Ca | 3 | 3 × 40,08 | 120,24 |
    | P | 2 | 2 × 30,97 | 61,94 |
    | O | 8 | 8 × 16,00 | 128,00 |
    | | | **Massa molare** | **310,18 g/mol** |

3. Dividi: % Ca = 120,24 / 310,18 = 0,3876; % P = 61,94 / 310,18 = 0,1997.

**Risultato.** 38,76% di calcio e 19,97% di fosforo. I dati hanno 4 cifre significative, quindi anche il risultato si ferma a 4.

---

## 7. Dalla composizione alla formula minima

L'esercizio inverso: si è analizzato un materiale sconosciuto (per esempio con uno spettrometro di massa) e si vuole risalire alla sostanza. È un lavoro da investigatore: dagli indizi si ricostruisce la molecola.

La **formula minima** (o empirica) dà il numero relativo di atomi di ogni elemento. Il principio: il rapporto fra le moli di ciascun elemento nel composto dà i pedici della formula minima. H₂O significa 2 atomi di H per ogni atomo di O, e quindi anche 2 mol di H per 1 mol di O.

!!! tip "Da ricordare: la procedura"
    1. Prendi 100 g di campione, così le percentuali diventano grammi.
    2. Dividi ciascuna massa per la massa atomica dell'elemento → moli.
    3. Dividi tutte le moli per la più piccola → rapporti relativi.
    4. Scrivi la formula ordinando gli elementi dal più elettropositivo al più elettronegativo (metallo, non metallo, ossigeno).

### Esempio svolto

**Testo.** Un sale bianco contiene il 43,38% di sodio, l'11,33% di carbonio e il 45,29% di ossigeno. Qual è la sua formula minima?

**Svolgimento.**

| Elemento | g su 100 g | Moli | ÷ 0,9434 |
| --- | --- | --- | --- |
| Na | 43,38 | 43,38 / 22,99 = 1,887 | 2,00 |
| C | 11,33 | 11,33 / 12,01 = 0,9434 (la più piccola) | 1,00 |
| O | 45,29 | 45,29 / 16,00 = 2,831 | 3,00 |

**Risultato.** Na₂CO₃, carbonato di sodio.

### Quando i rapporti non vengono interi

Dopo aver diviso per il numero di moli più piccolo, i rapporti possono uscire frazionari. Non si arrotonda a forza: si riconosce la frazione e si moltiplica tutto per il fattore che la rende intera.

| Rapporto | Frazione | Moltiplica per |
| --- | --- | --- |
| 1,5 | 3/2 | 2 |
| 1,33 / 1,67 | 4/3 / 5/3 | 3 |
| 1,25 / 1,75 | 5/4 / 7/4 | 4 |

Esempio: un ossido di ferro contiene il 72,36% di Fe e il 27,64% di O. Le moli sono 72,36 / 55,85 = 1,296 per il ferro e 27,64 / 16,00 = 1,728 per l'ossigeno: il rapporto è 1 : 1,333. Moltiplicando per 3 si ottiene 3 : 4, cioè **Fe₃O₄** (la magnetite). Arrotondare 1,33 a 1 avrebbe dato FeO, un composto diverso.

!!! warning "Attenzione"
    Si arrotondano solo gli scarti piccoli dovuti alle misure (3,99 ≈ 4; 2,01 ≈ 2). Uno scarto come 1,33 non è un errore di misura: è una frazione.

---

## 8. Dalla formula minima alla formula molecolare

La formula minima da sola non basta a identificare un composto molecolare: serve anche la massa molecolare, misurata sperimentalmente.

$$
\text{formula molecolare} = (\text{formula minima})_n \qquad n = \frac{\text{massa molecolare}}{\text{massa della formula minima}}
$$

Esempio: il glucosio ha formula minima CH₂O (massa 30,03 u) e massa molecolare 180,16 u; 180,16 / 30,03 = 6, quindi C₆H₁₂O₆.

### Esempio svolto

**Testo.** Un gas combustibile contiene l'82,66% di carbonio e il 17,34% di idrogeno. La sua massa molecolare è 58. Di che sostanza si tratta?

**Svolgimento.**

1. Moli in 100 g: C = 82,66 / 12,01 = 6,883; H = 17,34 / 1,008 = 17,20.
2. Rapporto H/C = 17,20 / 6,883 = 2,50. È una frazione (5/2): moltiplicando per 2 si ottiene C₂H₅.
3. Massa della formula minima: 2 × 12,01 + 5 × 1,008 = 29,06 u.
4. $n = 58 / 29{,}06 = 2$, quindi la formula molecolare è C₄H₁₀.

**Risultato.** C₄H₁₀, il butano.

!!! info "Il controllo che dà senso all'esercizio"
    C₂H₅ da solo non potrebbe essere una molecola stabile: sarebbe un **radicale**, il radicale etile CH₃CH₂•, cioè ciò che resta dell'etano se gli si toglie un atomo di idrogeno. L'elettrone che partecipava a quel legame resta spaiato, e una specie del genere è estremamente reattiva. Un chimico avrebbe quindi sospettato che la formula minima non fosse quella molecolare ancora prima di usare il dato sulla massa.

!!! info "Approfondimento: i radicali nella combustione"
    I radicali spiegano perché le combustioni reali non sono mai pulite. In una fiamma a gas il metano CH₄ e l'ossigeno non si trasformano direttamente in CO₂ e acqua: negli urti il metano perde un idrogeno e diventa un radicale, molto più reattivo, che a sua volta reagisce. Dentro la fiamma si formano radicali di ogni tipo, e solo alla fine di una lunga catena si arriva ai prodotti finali. Per questo la combustione non è mai completa: si producono sempre un po' di monossido di carbonio e di particolato. È lo stesso tipo di chimica che sta dietro allo [smog fotochimico](../chimica/01-nomenclatura.md#73-ossidi-di-azoto-e-smog-fotochimico).

---

## 9. Perché la formula molecolare non basta

Anche la formula molecolare non dice ancora di che sostanza si tratta, perché non dice come sono disposti gli atomi nello spazio, cioè dove si trovano i gruppi funzionali. Per quello serve la **formula di struttura**, e da lì si entra nella chimica organica.

**Una formula minima, molte sostanze.** CH₂O è la formula minima di composti diversissimi: la formaldeide (formula molecolare CH₂O), l'acido acetico (C₂H₄O₂), l'acido lattico (C₃H₆O₃) e il glucosio (C₆H₁₂O₆). Hanno tutti la stessa composizione percentuale (40,0% C, 6,7% H, 53,3% O): l'analisi elementare da sola non li distingue. La massa molare porta alla formula molecolare; la struttura distingue gli isomeri.

**Una formula molecolare, molte sostanze.** La formula C₄H₆O₂ corrisponde ad almeno cinque molecole stabili, completamente diverse fra loro:

| Composto | Struttura | A che cosa serve |
| --- | --- | --- |
| acetato di vinile | CH₃COOCH=CH₂ | monomero del polivinilacetato, cioè della colla vinilica |
| 2,3-butandione (diacetile) | CH₃COCOCH₃ | dichetone usato come aromatizzante: dà l'aroma di burro, per esempio ai popcorn industriali |
| acido metacrilico | CH₂=C(CH₃)COOH | il suo estere metilico è il monomero del plexiglass |
| γ-butirrolattone | estere ciclico a cinque atomi | solvente industriale |
| acido crotonico | CH₃CH=CHCOOH | acido carbossilico insaturo |

!!! info "Approfondimento: dose e via di esposizione"
    L'esposizione prolungata ai vapori di diacetile negli impianti di aromatizzazione è stata associata a una grave malattia polmonare, la bronchiolite obliterante, nota proprio come *popcorn lung*. Nelle quantità che si ingeriscono è innocuo; il problema è l'inalazione cronica in fabbrica. È un buon esempio di come la dose e la via di esposizione contino più della sostanza in sé.

---

## Esercizi

### Cifre significative

1. Quante cifre significative hanno: 0,0450; 1200; 3,00; 703; 1,20 × 10³?

    ??? question "Soluzione"
        3; ambiguo (2, 3 o 4); 3; 3; 3.

2. Esegui e scrivi correttamente: 4,52 × 1,7.

    ??? question "Soluzione"
        7,684 → 7,7 (1,7 ha 2 cifre significative).

3. Esegui e scrivi correttamente: 128,4 + 6,23.

    ??? question "Soluzione"
        134,63 → 134,6 (128,4 ha un solo decimale).

4. Perché 1,50 × 10³ è più informativo di 1500?

    ??? question "Soluzione"
        Perché dichiara che le cifre significative sono tre, cioè che lo zero dopo il 5 è stato misurato; 1500 non lo dice.

### Mole e conversioni

1. Quante moli sono 88 g di CO₂?

    ??? question "Soluzione"
        $M$ = 44 g/mol → 2 mol.

2. Quanti atomi di ossigeno ci sono in 0,5 mol di H₂SO₄?

    ??? question "Soluzione"
        0,5 × 4 = 2 mol di atomi di O → 2 × 6,022 × 10²³ ≈ 1,2 × 10²⁴ atomi.

3. Quanto pesa una mole di O₂? E una mole di atomi di O?

    ??? question "Soluzione"
        32 g e 16 g.

4. Quante unità formula ci sono in 117 g di NaCl?

    ??? question "Soluzione"
        $M$ = 58,5 g/mol → 2 mol → 1,2 × 10²⁴ unità formula.

5. A quanti grammi corrispondono 3 grammoatomi di magnesio?

    ??? question "Soluzione"
        3 × 24,31 = 72,93 g.

6. Quanto pesano 0,250 mol di cloruro di potassio?

    ??? question "Soluzione"
        $M_\text{KCl}$ = 74,55 g/mol → 0,250 × 74,55 = 18,6 g.

7. Quante moli di zinco ci sono in 7,40 g di Zn?

    ??? question "Soluzione"
        7,40 / 65,38 = 0,113 mol.

8. Quante moli di **atomi** di ossigeno ci sono in 8,0 g di nitrato di calcio?

    ??? question "Soluzione"
        Ca(NO₃)₂, $M$ = 164,1 g/mol → 8,0 / 164,1 = 0,0488 mol di sale; ogni unità formula contiene 6 atomi di O → 0,29 mol di atomi di O (2 cifre significative, come 8,0).

9. Quanti atomi di ossigeno ci sono in 4,00 g di nitrato di alluminio?

    ??? question "Soluzione"
        Al(NO₃)₃, $M$ = 213,0 g/mol → 4,00 / 213,0 = 0,01878 mol; × 9 atomi di O = 0,1690 mol; × $N_A$ = 1,02 × 10²³ atomi.

10. Quante moli sono 50,0 g di CaCO₃? (Ca 40,08; C 12,01; O 16,00)

    ??? question "Soluzione"
        $M$ = 100,09 g/mol → 0,500 mol.

### Composizione e formule

1. Qual è la percentuale in massa di ossigeno nel solfato di alluminio, Al₂(SO₄)₃?

    ??? question "Soluzione"
        $M$ = 2 × 26,98 + 3 × 32,06 + 12 × 16,00 = 342,14 g/mol; % O = 192,00 / 342,14 = 56,12%.

2. Un composto contiene il 34,43% di ferro e il 65,57% di cloro. Qual è la formula minima?

    ??? question "Soluzione"
        Fe: 34,43 / 55,85 = 0,6165; Cl: 65,57 / 35,45 = 1,850; rapporto 1 : 3,00 → FeCl₃, cloruro di ferro(III).

3. Un composto organico contiene il 59,96% di C, il 13,42% di H e il 26,62% di O. Trova la formula minima.

    ??? question "Soluzione"
        C: 4,993; H: 13,31; O: 1,664 mol. Dividendo per 1,664: 3,00 : 8,00 : 1,00 → C₃H₈O.

4. Un composto contiene il 54,53% di C, il 9,15% di H e il 36,32% di O; la sua massa molecolare è 88. Trova la formula molecolare.

    ??? question "Soluzione"
        C: 4,540; H: 9,077; O: 2,270 mol → 2 : 4 : 1 → formula minima C₂H₄O (44,05 u); 88 / 44,05 = 2 → C₄H₈O₂.

5. Un composto contiene il 40,0% di C, il 6,7% di H e il 53,3% di O. Trova la formula minima e, sapendo che la massa molecolare è 180 u, la formula molecolare. Che cosa cambia se la massa molecolare è 60?

    ??? question "Soluzione"
        C: 40/12 = 3,33; H: 6,7/1 = 6,7; O: 53,3/16 = 3,33 → dividendo per 3,33 si ottiene CH₂O (30 u).

        Con 180 u: n = 6 → C₆H₁₂O₆. Con 60 u: n = 2 → C₂H₄O₂, l'acido acetico.

6. La caffeina contiene C, H, N e O nelle percentuali in massa C 49,47%, H 5,19%, N 28,86%, O 16,48%. La massa molecolare è 194,2 u. Trova la formula molecolare.

    ??? question "Soluzione"
        C: 4,119; H: 5,149; N: 2,060; O: 1,030 mol. Dividendo per 1,030: 4 : 5 : 2 : 1 → formula minima C₄H₅N₂O (97,1 u); 194,2 / 97,1 = 2 → C₈H₁₀N₄O₂.

7. Un sale contiene il 21,20% di azoto, il 6,10% di idrogeno, il 24,26% di zolfo e il 48,43% di ossigeno. Trova la formula minima e il nome.

    ??? question "Soluzione"
        N: 1,513; H: 6,05; S: 0,7567; O: 3,027 mol. Dividendo per 0,7567: 2 : 8 : 1 : 4 → H₈N₂SO₄, cioè (NH₄)₂SO₄, solfato di ammonio.

8. Zolfo e ossigeno formano SO₂ e SO₃. Verifica la legge delle proporzioni multiple sulle masse di ossigeno che si combinano con 1,000 g di zolfo.

    ??? question "Soluzione"
        In SO₂: 32/32 = 1,000 g di O per 1,000 g di S; in SO₃: 48/32 = 1,500 g. Rapporto 1,500 / 1,000 = 3/2: numeri interi piccoli.

---

!!! note "Vedi anche"
    - [Equazioni chimiche e stechiometria](../chimica/03-equazioni-e-stechiometria.md) — la mole al lavoro nelle reazioni.
    - [Stato gassoso](../chimica/15-stato-gassoso.md) — moli e volumi per i gas.
