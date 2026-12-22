# Cinetica chimica

La termodinamica dice se una reazione può avvenire e fin dove arriva; non dice quanto tempo ci mette. Alcune reazioni spontanee sono istantanee, altre sono così lente da non vedersi mai. La **cinetica chimica** studia la velocità delle reazioni: come la si misura, come dipende dalle concentrazioni e dalla temperatura, attraverso quali passaggi le molecole si trasformano e perché un catalizzatore la cambia così tanto.

!!! note "Prerequisiti"
    - [Teoria cinetica dei gas](../chimica/16-teoria-cinetica-dei-gas.md#5-la-distribuzione-delle-velocita): la distribuzione di Maxwell-Boltzmann.
    - [Termodinamica chimica](../chimica/22-termodinamica-chimica.md#8-la-spontaneita): spontaneità e entalpia di reazione.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#2-lequilibrio-dinamico): l'equilibrio come uguaglianza di due velocità.

---

## 1. Termodinamica e cinetica

Lo studio di una reazione ha due facce:

- la **termodinamica chimica** stabilisce se la reazione è spontanea e qual è la composizione finale, cioè l'equilibrio;
- la **cinetica chimica** stabilisce in quanto tempo la reazione ci arriva e attraverso quali passaggi.

Le due risposte sono indipendenti. Un foglio di carta all'aria è termodinamicamente instabile: la sua combustione ha ΔG fortemente negativo. Eppure un libro dura secoli, perché a temperatura ambiente la reazione è lentissima; basta una fiamma per farla partire. Lo stesso vale per una miscela di idrogeno e ossigeno, che resta inerte finché una scintilla non la innesca, e per il diamante, che è meno stabile della grafite ma non si trasforma in tempi umani.

!!! tip "Da ricordare"
    La termodinamica dice **se** una reazione può avvenire, la cinetica dice **quanto in fretta** avviene. Una reazione spontanea può essere lentissima, e la velocità dipende dal **meccanismo** con cui la reazione procede.

## 2. Che cosa cambia la velocità di una reazione

| Fattore | Perché conta | Un esempio |
|---|---|---|
| Natura dei reagenti | Durante la reazione si rompono e si formano legami, e legami diversi richiedono energie diverse | Il sodio reagisce con l'acqua in modo violento, il ferro arrugginisce in anni |
| Concentrazione | Più molecole per unità di volume vuol dire più urti | Un ceppo brucia molto più in fretta in ossigeno puro che in aria |
| Temperatura | A temperatura più alta le molecole hanno più energia e gli urti efficaci sono molti di più | Il cibo in frigorifero si conserva più a lungo |
| Catalizzatori | Offrono un percorso più facile alla reazione | Gli enzimi della digestione; la marmitta catalitica |
| Superficie di contatto | Nelle reazioni fra fasi diverse reagisce solo la superficie | La polvere di farina sospesa in aria può esplodere, un sacco di farina no |
| Agitazione | Rinnova il contatto fra i reagenti | Lo zucchero si scioglie prima se si mescola |

Nel resto del capitolo questi fattori vengono resi quantitativi: la concentrazione con la legge cinetica (§4-5), la temperatura con l'equazione di Arrhenius (§8), il catalizzatore con l'energia di attivazione (§9).

## 3. La velocità di reazione

### 3.1 Definizione

La **velocità di reazione** è la variazione della concentrazione molare di un reagente o di un prodotto nell'unità di tempo, presa in valore assoluto:

$$v = \left|\frac{\Delta c}{\Delta t}\right|$$

Per un reagente $\Delta c$ è negativo, perché la concentrazione diminuisce; per un prodotto è positivo. Si misura di solito in mol/(L·s), cioè M/s. In un grafico concentrazione-tempo le curve dei reagenti scendono e quelle dei prodotti salgono.

### 3.2 Velocità media e velocità istantanea

Si segue la decomposizione dell'acqua ossigenata in soluzione, in presenza di una piccola quantità di catalizzatore:

**2 H₂O₂(aq) → 2 H₂O(l) + O₂(g)**

| t (s) | 0 | 600 | 1200 | 1800 | 2400 |
|---|---|---|---|---|---|
| [H₂O₂] (M) | 0,500 | 0,349 | 0,243 | 0,170 | 0,118 |

La **velocità media** in un intervallo è la variazione di concentrazione divisa per la durata dell'intervallo. Nei primi 600 s:

$$v_{media} = -\frac{\Delta[\text{H}_2\text{O}_2]}{\Delta t} = -\frac{0{,}349 - 0{,}500}{600\ \text{s}} = 2{,}5\cdot10^{-4}\ \text{M/s}$$

Fra 1800 e 2400 s la stessa operazione dà $8{,}7\cdot10^{-5}$ M/s: la reazione rallenta via via che il reagente si consuma. Per ottenere la stessa variazione di concentrazione servono intervalli di tempo sempre più lunghi.

La **velocità istantanea** è la velocità in un singolo istante: è la pendenza della retta tangente alla curva concentrazione-tempo in quel punto, cambiata di segno se si guarda un reagente. Al tempo zero è la **velocità iniziale**. In termini di derivate, $v = -\,d[\text{H}_2\text{O}_2]/dt$.

### 3.3 Una velocità unica per tutta la reazione

Le specie che partecipano a una reazione non cambiano tutte alla stessa velocità. Nella reazione con cui si ossida l'ammoniaca per produrre acido nitrico,

**4 NH₃(g) + 5 O₂(g) → 4 NO(g) + 6 H₂O(g)**

per ogni 5 molecole di ossigeno consumate se ne formano 6 di acqua. Per avere un solo numero che descrive la reazione si divide ogni variazione per il proprio coefficiente stechiometrico. Per una reazione generica $a\,A + b\,B \rightarrow c\,C + d\,D$:

$$v = -\frac{1}{a}\frac{\Delta[A]}{\Delta t} = -\frac{1}{b}\frac{\Delta[B]}{\Delta t} = +\frac{1}{c}\frac{\Delta[C]}{\Delta t} = +\frac{1}{d}\frac{\Delta[D]}{\Delta t}$$

!!! warning "Attenzione"
    I reagenti hanno il segno meno, perché la loro concentrazione diminuisce; i prodotti hanno il segno più. Con questa scelta la velocità è positiva qualunque specie si guardi.

### Esempio svolto

**Testo.** Nella reazione dell'ammoniaca con l'ossigeno scritta sopra, in un certo istante l'ossigeno si consuma a 0,25 M/s. Con che velocità si consuma l'ammoniaca e si formano NO e H₂O? Quanto vale la velocità della reazione?

**Svolgimento.** La velocità della reazione è la velocità di consumo dell'ossigeno divisa per il suo coefficiente: $v = 0{,}25/5 = 0{,}050$ M/s. Ogni altra specie cambia alla velocità $v$ moltiplicata per il proprio coefficiente: NH₃ $4 \times 0{,}050 = 0{,}20$ M/s, NO $0{,}20$ M/s, H₂O $6 \times 0{,}050 = 0{,}30$ M/s.

**Risultato.** NH₃ si consuma a 0,20 M/s; NO si forma a 0,20 M/s e H₂O a 0,30 M/s. La velocità della reazione è 0,050 M/s.

## 4. La legge cinetica

### 4.1 Velocità e concentrazioni

Per moltissime reazioni la velocità, misurata sperimentalmente, è proporzionale al prodotto delle concentrazioni dei reagenti, ciascuna elevata a un esponente. Per $a\,A + b\,B \rightarrow$ prodotti:

$$v = k\,[A]^m\,[B]^n$$

Questa è la **legge cinetica** (o legge della velocità) della reazione.

- $k$ è la **costante di velocità**. Dipende dalla natura dei reagenti, dalla temperatura e dall'eventuale catalizzatore, non dalle concentrazioni. Più $k$ è grande, più la reazione è veloce.
- $m$ e $n$ sono di solito numeri interi piccoli (0, 1, 2), a volte frazionari. $m$ è l'**ordine di reazione rispetto ad A**, $n$ l'ordine rispetto a B.
- La somma $m + n$ è l'**ordine globale** della reazione.

### 4.2 Gli ordini si misurano, non si leggono

Gli esponenti della legge cinetica **non** hanno relazione con i coefficienti stechiometrici: si ricavano solo dagli esperimenti. Alcuni casi reali lo mostrano bene:

| Reazione | Legge cinetica sperimentale | Ordine globale |
|---|---|---|
| **2 N₂O₅(g) → 4 NO₂(g) + O₂(g)** | $v = k[\text{N}_2\text{O}_5]$ | 1 |
| **H₂(g) + I₂(g) → 2 HI(g)** | $v = k[\text{H}_2][\text{I}_2]$ | 2 |
| **H₂(g) + Br₂(g) → 2 HBr(g)** | $v = k[\text{H}_2][\text{Br}_2]^{1/2}$ | 3/2 |
| **NO₂(g) + CO(g) → NO(g) + CO₂(g)** (sotto 225 °C) | $v = k[\text{NO}_2]^2$ | 2 |

Le reazioni di H₂ con I₂ e con Br₂ si scrivono nello stesso modo, ma hanno leggi cinetiche diverse: avvengono attraverso passaggi diversi (§6). Nell'ultima reazione la concentrazione di CO non compare affatto: la reazione è di ordine zero rispetto a CO.

### 4.3 Il metodo delle velocità iniziali

Per trovare gli ordini si fanno più esperimenti cambiando la concentrazione di **un solo** reagente alla volta, e si misura ogni volta la velocità iniziale. Se raddoppiando [A] la velocità:

- non cambia, l'ordine in A è 0;
- raddoppia, l'ordine è 1;
- quadruplica, l'ordine è 2.

In generale, se moltiplicando [A] per un fattore $f$ la velocità si moltiplica per $f^m$, l'ordine è $m$.

### Esempio svolto

**Testo.** Per la reazione **2 NO(g) + 2 H₂(g) → N₂(g) + 2 H₂O(g)**, a una certa temperatura si misurano queste velocità iniziali:

| Esperimento | [NO] (M) | [H₂] (M) | v iniziale (M/s) |
|---|---|---|---|
| 1 | 0,10 | 0,10 | 2,4·10⁻³ |
| 2 | 0,20 | 0,10 | 9,6·10⁻³ |
| 3 | 0,10 | 0,30 | 7,2·10⁻³ |

Trovare la legge cinetica e la costante di velocità.

**Svolgimento.** Dal primo al secondo esperimento [NO] raddoppia e [H₂] resta uguale; la velocità passa da 2,4·10⁻³ a 9,6·10⁻³, cioè quadruplica: l'ordine rispetto a NO è 2. Dal primo al terzo [H₂] triplica e la velocità triplica: l'ordine rispetto a H₂ è 1. La legge è $v = k[\text{NO}]^2[\text{H}_2]$, di ordine globale 3. Dal primo esperimento:

$$k = \frac{v}{[\text{NO}]^2[\text{H}_2]} = \frac{2{,}4\cdot10^{-3}\ \text{M/s}}{(0{,}10\ \text{M})^2 (0{,}10\ \text{M})} = 2{,}4\ \text{M}^{-2}\,\text{s}^{-1}$$

**Risultato.** $v = 2{,}4\ \text{M}^{-2}\text{s}^{-1}\,[\text{NO}]^2[\text{H}_2]$. Gli esponenti (2 e 1) non coincidono con i coefficienti dell'equazione (2 e 2).

### 4.4 Le unità della costante di velocità

La velocità si misura sempre in M/s; le unità di $k$ cambiano quindi con l'ordine, in modo che il prodotto $k\,[A]^m[B]^n$ dia M/s.

| Ordine globale | Unità di k |
|---|---|
| 0 | M·s⁻¹ |
| 1 | s⁻¹ |
| 2 | M⁻¹·s⁻¹ |
| 3 | M⁻²·s⁻¹ |

Leggere le unità di una costante di velocità basta quindi a capire l'ordine della reazione.

## 5. Concentrazione e tempo: le leggi integrate

La legge cinetica lega la velocità alle concentrazioni. Spesso però interessa altro: quanto reagente resta dopo un certo tempo, o quanto tempo serve per consumarne una certa parte. Per una reazione del tipo A → prodotti con un solo reagente, la legge cinetica si può integrare e dà la concentrazione in funzione del tempo. Il risultato cambia con l'ordine.

!!! warning "Attenzione"
    In questa sezione $v$ è la velocità con cui si consuma A, $v = -\Delta[A]/\Delta t$, e $k$ si riferisce a quella. Se la reazione è scritta 2 A → prodotti e si usa la velocità unica del §3.3, divisa per il coefficiente, la costante $k$ risulta la metà e nelle formule integrate va messo $2k$ al posto di $k$. Quando un testo dà il valore di $k$, conviene controllare a quale velocità si riferisce.

### 5.1 Ordine zero

La velocità non dipende dalla concentrazione del reagente: $v = k[A]^0 = k$. La concentrazione cala allo stesso ritmo dall'inizio alla fine, in linea retta:

$$[A]_t = [A]_0 - kt \qquad t_{1/2} = \frac{[A]_0}{2k}$$

Il **tempo di dimezzamento** $t_{1/2}$ (o semivita) è il tempo necessario perché la concentrazione si riduca alla metà del valore iniziale.

Le reazioni di ordine zero sono quelle limitate da qualcosa che non è la concentrazione del reagente: per esempio una reazione su una superficie solida, quando tutti i punti della superficie sono già occupati. Un caso noto è lo smaltimento dell'alcol nel corpo: gli enzimi del fegato lavorano al massimo già a concentrazioni basse, e il tasso alcolemico scende a velocità quasi costante, intorno a 0,15 g/L all'ora. Da 0,8 g/L servono circa $0{,}8/0{,}15 \approx 5$ ore per tornare a zero, che si sia bevuto poco prima o molto prima.

### 5.2 Primo ordine

Per A → prodotti con $v = k[A]$, la velocità è proporzionale alla concentrazione: raddoppiando [A], la velocità raddoppia. Scrivendo la velocità come derivata, $-d[A]/dt = k[A]$, e integrando fra il tempo 0 e il tempo $t$ si ottiene:

$$\ln\frac{[A]_t}{[A]_0} = -kt \qquad\text{cioè}\qquad \ln[A]_t = \ln[A]_0 - kt \qquad\text{oppure}\qquad [A]_t = [A]_0\,e^{-kt}$$

Il grafico di $\ln[A]$ contro il tempo è una **retta** con pendenza $-k$ e intercetta $\ln[A]_0$. Dalla pendenza si ricava $k$, dall'intercetta la concentrazione iniziale.

Il tempo di dimezzamento si ottiene ponendo $[A]_t = [A]_0/2$:

$$\ln\frac{1}{2} = -k\,t_{1/2} \quad\Rightarrow\quad t_{1/2} = \frac{\ln 2}{k} = \frac{0{,}693}{k}$$

Nel primo ordine il tempo di dimezzamento **non dipende dalla concentrazione iniziale**: dopo ogni $t_{1/2}$ resta la metà di quanto c'era prima. Allo stesso modo, in intervalli di tempo uguali si consuma sempre la stessa frazione del reagente rimasto.

<figure>
<svg viewBox="0 0 440 275" width="440" role="img" aria-label="Concentrazione del reagente nel tempo per una reazione del primo ordine e una del secondo ordine" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="60" y1="20" x2="60" y2="230"/>
    <line x1="60" y1="230" x2="420" y2="230"/>
    <path stroke-width="2.5" d="M 60.0 30.0 L 68.8 43.4 L 77.5 55.9 L 86.2 67.5 L 95.0 78.4 L 103.8 88.6 L 112.5 98.0 L 121.2 106.9 L 130.0 115.1 L 138.8 122.8 L 147.5 130.0 L 156.2 136.7 L 165.0 142.9 L 173.8 148.8 L 182.5 154.2 L 191.2 159.3 L 200.0 164.0 L 208.8 168.4 L 217.5 172.6 L 226.2 176.4 L 235.0 180.0 L 243.8 183.3 L 252.5 186.5 L 261.2 189.4 L 270.0 192.1 L 278.8 194.6 L 287.5 197.0 L 296.2 199.2 L 305.0 201.3 L 313.8 203.2 L 322.5 205.0 L 331.2 206.7 L 340.0 208.2 L 348.8 209.7 L 357.5 211.1 L 366.2 212.3 L 375.0 213.5 L 383.8 214.6 L 392.5 215.6 L 401.2 216.6 L 410.0 217.5"/>
    <path stroke-width="2.5" stroke-dasharray="7 4" d="M 60.0 30.0 L 68.8 48.2 L 77.5 63.3 L 86.2 76.2 L 95.0 87.1 L 103.8 96.7 L 112.5 105.0 L 121.2 112.4 L 130.0 118.9 L 138.8 124.7 L 147.5 130.0 L 156.2 134.8 L 165.0 139.1 L 173.8 143.0 L 182.5 146.7 L 191.2 150.0 L 200.0 153.1 L 208.8 155.9 L 217.5 158.6 L 226.2 161.0 L 235.0 163.3 L 243.8 165.5 L 252.5 167.5 L 261.2 169.4 L 270.0 171.2 L 278.8 172.9 L 287.5 174.4 L 296.2 175.9 L 305.0 177.4 L 313.8 178.7 L 322.5 180.0 L 331.2 181.2 L 340.0 182.4 L 348.8 183.5 L 357.5 184.5 L 366.2 185.6 L 375.0 186.5 L 383.8 187.4 L 392.5 188.3 L 401.2 189.2 L 410.0 190.0"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="60,130.0 147.5,130.0 147.5,230"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="60,180.0 235.0,180.0 235.0,230"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="60,205.0 322.5,205.0 322.5,230"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="147.5,180.0 322.5,180.0"/>
    <line x1="290" y1="34" x2="320" y2="34" stroke-width="2.5"/>
    <line x1="290" y1="54" x2="320" y2="54" stroke-width="2.5" stroke-dasharray="7 4"/>
  </g>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="6" y="16">[A]/[A]₀</text>
    <text x="54" y="34.0" text-anchor="end">1</text>
    <text x="54" y="134.0" text-anchor="end">0,5</text>
    <text x="54" y="184.0" text-anchor="end">0,25</text>
    <text x="54" y="209.0" text-anchor="end">0,125</text>
    <text x="147.5" y="246" text-anchor="middle">t½</text>
    <text x="235.0" y="246" text-anchor="middle">2 t½</text>
    <text x="322.5" y="246" text-anchor="middle">3 t½</text>
    <text x="410.0" y="246" text-anchor="middle">4 t½</text>
    <text x="60" y="246" text-anchor="middle">0</text>
    <text x="328" y="38">primo ordine</text>
    <text x="328" y="58">secondo ordine</text>
    <text x="420" y="264" text-anchor="end">tempo</text>
  </g>
</svg>
<figcaption>Due reazioni con lo stesso primo tempo di dimezzamento. Nel primo ordine (linea continua) la concentrazione si dimezza a intervalli sempre uguali; nel secondo ordine (tratteggio) il secondo dimezzamento, da 0,5 a 0,25, dura il doppio del primo.</figcaption>
</figure>

!!! warning "Attenzione"
    La pendenza della retta $\ln[A]$-$t$ è $-k$: la costante di velocità è l'**opposto** della pendenza, non il suo inverso. Una pendenza di $-0{,}02\ \text{s}^{-1}$ corrisponde a $k = 0{,}02\ \text{s}^{-1}$, non a $50$.

### Esempio svolto

**Testo.** Dai dati della decomposizione dell'acqua ossigenata del §3.2, verificare che la reazione è del primo ordine, trovare $k$ e il tempo di dimezzamento, e calcolare dopo quanto tempo resta il 10 % dell'acqua ossigenata iniziale.

**Svolgimento.** Si calcolano i logaritmi delle concentrazioni: −0,693; −1,053; −1,415; −1,772; −2,137. A ogni intervallo di 600 s il logaritmo cala sempre di circa 0,36: i punti stanno su una retta, quindi la reazione è del primo ordine. La pendenza è $-0{,}36/600\ \text{s} = -6{,}0\cdot10^{-4}\ \text{s}^{-1}$, quindi $k = 6{,}0\cdot10^{-4}\ \text{s}^{-1}$.

$$t_{1/2} = \frac{0{,}693}{6{,}0\cdot10^{-4}\ \text{s}^{-1}} = 1{,}16\cdot10^{3}\ \text{s}$$

Perché resti il 10 %, $[A]_t/[A]_0 = 0{,}10$:

$$t = \frac{-\ln 0{,}10}{k} = \frac{2{,}303}{6{,}0\cdot10^{-4}\ \text{s}^{-1}} = 3{,}8\cdot10^{3}\ \text{s}$$

**Risultato.** Primo ordine con $k = 6{,}0\cdot10^{-4}$ s⁻¹; $t_{1/2} \approx 19$ minuti; il 10 % resta dopo circa 64 minuti, poco più di tre tempi di dimezzamento.

### 5.3 Il decadimento radioattivo

Il decadimento dei nuclei radioattivi è un processo del primo ordine: ogni nucleo ha la stessa probabilità di decadere in un certo intervallo, e il numero di nuclei che decadono è proporzionale a quanti ce ne sono. Per questo gli isotopi radioattivi si descrivono con il loro tempo di dimezzamento, che non dipende dalla quantità iniziale.

- Lo iodio-131, usato in medicina nucleare per la tiroide, ha $t_{1/2} = 8{,}0$ giorni. Dopo 30 giorni ne resta $e^{-(0{,}693/8{,}0)\times30} \approx 0{,}074$, cioè il 7,4 %.
- Il carbonio-14 ha $t_{1/2} \approx 5730$ anni. Gli organismi viventi ne hanno una frazione costante, scambiando carbonio con l'ambiente; dopo la morte il ¹⁴C decade senza essere rimpiazzato. Misurando la frazione rimasta si data il reperto: è la **datazione al radiocarbonio**. Un legno che conserva il 40 % del ¹⁴C iniziale ha $t = 5730 \times \ln(1/0{,}40)/\ln 2 \approx 7600$ anni.

### 5.4 Secondo ordine

Per 2 A → prodotti, o per A → prodotti con $v = k[A]^2$, raddoppiando [A] la velocità quadruplica. Integrando:

$$\frac{1}{[A]_t} = \frac{1}{[A]_0} + kt \qquad t_{1/2} = \frac{1}{k\,[A]_0}$$

Il grafico di $1/[A]$ contro il tempo è una retta con pendenza $+k$ e intercetta $1/[A]_0$.

Qui il tempo di dimezzamento **dipende dalla concentrazione iniziale**. Ogni dimezzamento parte da una concentrazione che è la metà di quella da cui partiva il precedente, quindi dura il doppio: nel grafico del §5.2 la curva tratteggiata scende sempre più piano.

### Esempio svolto

**Testo.** Ad alta temperatura il diossido di azoto si decompone con una cinetica del secondo ordine, **2 NO₂(g) → 2 NO(g) + O₂(g)**, con $k = 0{,}60\ \text{M}^{-1}\text{s}^{-1}$ in certe condizioni. Partendo da $[\text{NO}_2]_0 = 0{,}050$ M, quanto durano il primo e il secondo dimezzamento? Quanto NO₂ resta dopo 100 s?

**Svolgimento.** Primo dimezzamento:

$$t_{1/2} = \frac{1}{(0{,}60\ \text{M}^{-1}\text{s}^{-1})(0{,}050\ \text{M})} = 33\ \text{s}$$

Il secondo parte da 0,025 M e dura $1/(0{,}60 \times 0{,}025) = 67$ s. Dopo 100 s:

$$\frac{1}{[\text{NO}_2]} = \frac{1}{0{,}050} + 0{,}60 \times 100 = 20 + 60 = 80\ \text{M}^{-1} \quad\Rightarrow\quad [\text{NO}_2] = 0{,}0125\ \text{M}$$

**Risultato.** 33 s e 67 s. Dopo 100 s, cioè dopo i due dimezzamenti, resta un quarto dell'NO₂ iniziale: 0,0125 M.

### 5.5 Riepilogo

| Ordine | Legge cinetica | Legge integrata | Grafico lineare | t½ | Unità di k |
|---|---|---|---|---|---|
| 0 | $v = k$ | $[A] = [A]_0 - kt$ | [A] contro t, pendenza −k | $[A]_0/(2k)$ | M·s⁻¹ |
| 1 | $v = k[A]$ | $\ln[A] = \ln[A]_0 - kt$ | ln[A] contro t, pendenza −k | $0{,}693/k$, costante | s⁻¹ |
| 2 | $v = k[A]^2$ | $1/[A] = 1/[A]_0 + kt$ | 1/[A] contro t, pendenza +k | $1/(k[A]_0)$ | M⁻¹·s⁻¹ |

!!! tip "Da ricordare"
    Per riconoscere l'ordine da una serie di misure si riportano i dati in tre grafici: [A], ln[A] e 1/[A] contro il tempo. Quello che dà una retta indica l'ordine: 0, 1 o 2. Un controllo rapido è il tempo di dimezzamento: costante nel primo ordine, sempre più lungo nel secondo, sempre più corto nell'ordine zero.

## 6. I meccanismi di reazione

### 6.1 Processi elementari

L'equazione chimica dice da dove si parte e dove si arriva, non come. Quasi tutte le reazioni avvengono in una serie di passaggi semplici, i **processi elementari** (o stadi elementari), in ciascuno dei quali poche molecole si urtano e si trasformano. La successione dei processi elementari è il **meccanismo di reazione**. Sommando gli stadi si deve ritrovare l'equazione complessiva.

Le specie che si formano in uno stadio e si consumano in uno successivo sono **intermedi di reazione**: non compaiono nell'equazione complessiva e di solito hanno vita breve e concentrazione piccola.

### 6.2 La molecolarità

La **molecolarità** è il numero di particelle che si urtano in un singolo processo elementare.

| Molecolarità | Forma del processo elementare | Legge cinetica dello stadio |
|---|---|---|
| Monomolecolare | X → prodotti | $v = k[X]$ |
| Bimolecolare | X + X → prodotti; X + Y → prodotti | $v = k[X]^2$; $v = k[X][Y]$ |
| Trimolecolare | X + X + X, X + X + Y, X + Y + Z → prodotti | $v = k[X]^2[Y]$, ecc. |

Gli stadi trimolecolari sono rari: è molto improbabile che tre molecole si urtino nello stesso istante. Stadi con più di tre molecole in pratica non esistono.

Solo per un **processo elementare** gli esponenti della legge cinetica coincidono con i coefficienti, perché la velocità dello stadio è proporzionale al numero di urti fra le particelle coinvolte. Per la reazione complessiva no: la sua legge cinetica dipende da tutto il meccanismo.

!!! warning "Attenzione"
    **Ordine** e **molecolarità** non sono la stessa cosa. L'ordine è una grandezza sperimentale e riguarda la reazione complessiva; può essere zero o frazionario. La molecolarità riguarda un singolo processo elementare ed è sempre un numero intero, 1, 2 o raramente 3.

### 6.3 Lo stadio lento

In un meccanismo a più stadi, di solito uno è molto più lento degli altri, e la velocità complessiva non può superare la sua: è lo **stadio cineticamente determinante**. Succede come a un casello autostradale con una sola porta aperta: le auto ci arrivano in fretta e ripartono in fretta, ma quante ne passano in un'ora lo decide il casello.

Un esempio è la reazione fra NO₂ e CO, che sotto i 225 °C ha legge cinetica $v = k[\text{NO}_2]^2$. Il meccanismo proposto ha due stadi:

- stadio 1, lento: **NO₂(g) + NO₂(g) → NO₃(g) + NO(g)**
- stadio 2, veloce: **NO₃(g) + CO(g) → NO₂(g) + CO₂(g)**

Sommando, NO₃ e una molecola di NO₂ si semplificano e resta **NO₂(g) + CO(g) → NO(g) + CO₂(g)**. La velocità è quella del primo stadio, bimolecolare in NO₂: $v = k_1[\text{NO}_2]^2$. CO entra solo nello stadio veloce, e per questo non compare nella legge cinetica.

### 6.4 Uno stadio veloce all'equilibrio

A volte lo stadio lento non è il primo. La reazione **2 NO(g) + Br₂(g) → 2 NOBr(g)** ha legge cinetica sperimentale $v = k[\text{NO}]^2[\text{Br}_2]$, di ordine 3. Un urto simultaneo di tre molecole è improbabile; il meccanismo proposto ha invece due stadi bimolecolari:

- stadio 1, equilibrio veloce: **NO(g) + Br₂(g) ⇌ NOBr₂(g)**
- stadio 2, lento: **NOBr₂(g) + NO(g) → 2 NOBr(g)**

La velocità è quella dello stadio lento, $v = k_2[\text{NOBr}_2][\text{NO}]$. Ma NOBr₂ è un intermedio, e nella legge cinetica finale non può comparire. Poiché il primo stadio è veloce in entrambi i versi, NOBr₂ è sempre in equilibrio con NO e Br₂, e la sua concentrazione è fissata dalla costante di quell'equilibrio: $[\text{NOBr}_2] = K_1[\text{NO}][\text{Br}_2]$. Sostituendo:

$$v = k_2 K_1 [\text{NO}]^2[\text{Br}_2]$$

che è proprio la legge osservata, con $k = k_2K_1$. La stessa struttura spiega la reazione **2 NO(g) + O₂(g) → 2 NO₂(g)**, anch'essa di ordine 3 con $v = k[\text{NO}]^2[\text{O}_2]$, attraverso l'intermedio NO₃.

!!! warning "Attenzione"
    In questi meccanismi è il **secondo** stadio a essere lento. Se il lento fosse il primo, la velocità sarebbe $v = k_1[\text{NO}][\text{Br}_2]$, di ordine 2, e non si spiegherebbe l'ordine 3 osservato. L'intermedio è poco abbondante non perché si consuma subito, ma perché si riforma e si decompone rapidamente nell'equilibrio del primo stadio.

!!! info "Approfondimento"
    La legge cinetica di H₂ + Br₂, con esponente 1/2 per il bromo, rivela un meccanismo **a catena**. Gli stadi sono:

    - inizio: **Br₂ → 2 Br·**
    - propagazione: **Br· + H₂ → HBr + H·** e **H· + Br₂ → HBr + Br·**
    - inibizione: **H· + HBr → H₂ + Br·**
    - terminazione: **Br· + Br· → Br₂**

    Gli atomi di Br e di H sono intermedi molto reattivi, i radicali. Ogni atomo di bromo prodotto all'inizio innesca una lunga serie di stadi di propagazione, ognuno dei quali forma HBr e rigenera un radicale. L'esponente 1/2 viene dall'equilibrio fra Br₂ e i due atomi di bromo. La reazione H₂ + I₂, che si scrive allo stesso modo, non segue questo meccanismo.

## 7. Urti ed energia di attivazione

### 7.1 La teoria delle collisioni

Perché due molecole reagiscano, devono urtarsi. In un gas a temperatura ambiente e a 1 atm ogni molecola subisce miliardi di urti al secondo (vedi [Teoria cinetica dei gas](../chimica/16-teoria-cinetica-dei-gas.md#7-urti-fra-molecole-e-cammino-libero-medio)): se ogni urto desse una reazione, tutte le reazioni fra gas sarebbero istantanee. Non è così, perché solo una piccola frazione degli urti è **efficace**. Secondo la **teoria delle collisioni** la velocità di reazione dipende da tre fattori:

1. la **frequenza degli urti**, che cresce con le concentrazioni e con la temperatura;
2. la frazione di urti con **energia sufficiente** a rompere i legami da rompere;
3. l'**orientazione** delle molecole nell'urto.

Sull'orientazione: nella reazione **NO(g) + O₃(g) → NO₂(g) + O₂(g)** l'atomo di azoto di NO deve colpire un atomo di ossigeno terminale dell'ozono. Un urto che avvicina invece l'ossigeno di NO all'ozono non porta a nulla, anche se è energetico.

### 7.2 Energia di attivazione e complesso attivato

L'**energia di attivazione** $E_a$ è l'energia minima che le molecole devono portare nell'urto perché la reazione avvenga. Serve per allungare e indebolire i legami dei reagenti prima che si formino quelli dei prodotti.

Secondo la **teoria dello stato di transizione**, nel passaggio da reagenti a prodotti le molecole attraversano una configurazione instabile, il **complesso attivato** (o stato di transizione), in cui i vecchi legami sono in parte rotti e i nuovi in parte formati. Il complesso attivato ha un'energia più alta sia dei reagenti sia dei prodotti: fra le due situazioni c'è una barriera, la cui altezza è l'energia di attivazione.

<figure>
<svg viewBox="0 0 440 270" width="440" role="img" aria-label="Profilo energetico di una reazione esotermica con e senza catalizzatore" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="50" y1="20" x2="50" y2="235"/>
    <line x1="50" y1="235" x2="420" y2="235"/>
    <path stroke-width="2.5" d="M 70 150 L 120 150 C 170 150 190 50 230 50 C 270 50 290 200 340 200 L 400 200"/>
    <path stroke-width="2" stroke-dasharray="7 4" d="M 120 150 C 165 150 190 108 230 108 C 270 108 290 200 340 200"/>
    <g stroke-width="1" stroke-dasharray="2 3">
      <line x1="80" y1="50" x2="230" y2="50"/>
      <line x1="120" y1="150" x2="392" y2="150"/>
      <line x1="104" y1="108" x2="230" y2="108"/>
    </g>
    <g stroke-width="1.2">
      <line x1="90" y1="54" x2="90" y2="146"/>
      <polyline points="86,60 90,52 94,60"/>
      <polyline points="86,140 90,148 94,140"/>
      <line x1="110" y1="112" x2="110" y2="146"/>
      <polyline points="106,118 110,110 114,118"/>
      <polyline points="106,140 110,148 114,140"/>
      <line x1="385" y1="154" x2="385" y2="196"/>
      <polyline points="381,160 385,152 389,160"/>
      <polyline points="381,190 385,198 389,190"/>
    </g>
  </g>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="10" y="14">energia</text>
    <text x="420" y="254" text-anchor="end">avanzamento della reazione</text>
    <text x="62" y="104">Eₐ</text>
    <text x="115" y="128">Eₐ′</text>
    <text x="230" y="40" text-anchor="middle">complesso attivato</text>
    <text x="72" y="168">reagenti</text>
    <text x="345" y="218">prodotti</text>
    <text x="392" y="179">ΔH</text>
    <text x="226" y="142" text-anchor="middle" font-size="10">con catalizzatore</text>
  </g>
</svg>
<figcaption>Profilo energetico di una reazione esotermica. Per arrivare ai prodotti le molecole devono superare la barriera Eₐ, che ha in cima il complesso attivato. Il catalizzatore (tratteggio) offre un percorso con una barriera più bassa, Eₐ′; reagenti, prodotti e ΔH restano gli stessi.</figcaption>
</figure>

- In una reazione **esotermica** i prodotti stanno più in basso dei reagenti, e il dislivello è l'energia liberata.
- In una reazione **endotermica** i prodotti stanno più in alto, e il dislivello è l'energia assorbita.

La reazione inversa deve superare la stessa barriera partendo dai prodotti. Le due energie di attivazione sono quindi legate dall'entalpia di reazione:

$$\Delta H = E_{a,\,diretta} - E_{a,\,inversa}$$

Per esempio, una reazione con $E_{a,diretta} = 75$ kJ/mol e ΔH = −40 kJ/mol ha $E_{a,inversa} = 115$ kJ/mol: tornare indietro è più difficile che andare avanti.

!!! warning "Attenzione"
    L'energia di attivazione e ΔH sono indipendenti: una reazione molto esotermica può avere una barriera altissima, come la combustione della carta a temperatura ambiente. ΔH decide quanta energia si libera alla fine, $E_a$ decide quanto è difficile partire.

### 7.3 Quante molecole superano la barriera

Le molecole di un campione non hanno tutte la stessa energia: la temperatura fissa solo l'energia media. Le energie si distribuiscono secondo la curva di [Maxwell-Boltzmann](../chimica/16-teoria-cinetica-dei-gas.md#5-la-distribuzione-delle-velocita), e possono reagire solo le molecole nella coda della curva, oltre $E_a$. La frazione di queste molecole è proporzionale a $e^{-E_a/RT}$.

<figure>
<svg viewBox="0 0 440 265" width="440" role="img" aria-label="Distribuzione delle energie cinetiche delle molecole a due temperature con la soglia dell'energia di attivazione" style="max-width:100%;height:auto">
  <path fill="currentColor" fill-opacity="0.15" stroke="none" d="M 230.0 191.1 L 234.5 192.7 L 239.0 194.3 L 243.5 195.8 L 248.0 197.3 L 252.5 198.7 L 257.0 200.0 L 261.5 201.3 L 266.0 202.5 L 270.5 203.6 L 275.0 204.7 L 279.5 205.7 L 284.0 206.7 L 288.5 207.7 L 293.0 208.6 L 297.5 209.4 L 302.0 210.2 L 306.5 211.0 L 311.0 211.7 L 315.5 212.4 L 320.0 213.1 L 324.5 213.7 L 329.0 214.3 L 333.5 214.9 L 338.0 215.4 L 342.5 215.9 L 347.0 216.4 L 351.5 216.9 L 356.0 217.3 L 360.5 217.7 L 365.0 218.1 L 369.5 218.5 L 374.0 218.8 L 378.5 219.2 L 383.0 219.5 L 387.5 219.8 L 392.0 220.1 L 396.5 220.3 L 401.0 220.6 L 405.5 220.8 L 410.0 221.1 L 410.0 225 L 230.0 225 Z"/>
  <path fill="currentColor" fill-opacity="0.35" stroke="none" d="M 230.0 209.7 L 234.5 211.0 L 239.0 212.1 L 243.5 213.2 L 248.0 214.2 L 252.5 215.1 L 257.0 216.0 L 261.5 216.8 L 266.0 217.5 L 270.5 218.1 L 275.0 218.7 L 279.5 219.2 L 284.0 219.7 L 288.5 220.2 L 293.0 220.6 L 297.5 221.0 L 302.0 221.3 L 306.5 221.7 L 311.0 222.0 L 315.5 222.2 L 320.0 222.5 L 324.5 222.7 L 329.0 222.9 L 333.5 223.1 L 338.0 223.2 L 342.5 223.4 L 347.0 223.5 L 351.5 223.7 L 356.0 223.8 L 360.5 223.9 L 365.0 224.0 L 369.5 224.1 L 374.0 224.2 L 378.5 224.2 L 383.0 224.3 L 387.5 224.4 L 392.0 224.4 L 396.5 224.5 L 401.0 224.5 L 405.5 224.6 L 410.0 224.6 L 410.0 225 L 230.0 225 Z"/>
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="50" y1="20" x2="50" y2="225"/>
    <line x1="50" y1="225" x2="420" y2="225"/>
    <path stroke-width="2.5" d="M 50.0 225.0 L 54.5 105.3 L 59.0 71.8 L 63.5 55.3 L 68.0 47.7 L 72.5 45.6 L 77.0 47.2 L 81.5 51.2 L 86.0 56.9 L 90.5 63.7 L 95.0 71.1 L 99.5 79.0 L 104.0 87.0 L 108.5 95.0 L 113.0 102.9 L 117.5 110.7 L 122.0 118.2 L 126.5 125.4 L 131.0 132.2 L 135.5 138.8 L 140.0 144.9 L 144.5 150.8 L 149.0 156.3 L 153.5 161.4 L 158.0 166.2 L 162.5 170.7 L 167.0 174.9 L 171.5 178.8 L 176.0 182.4 L 180.5 185.8 L 185.0 188.9 L 189.5 191.8 L 194.0 194.5 L 198.5 197.0 L 203.0 199.3 L 207.5 201.4 L 212.0 203.3 L 216.5 205.1 L 221.0 206.8 L 225.5 208.3 L 230.0 209.7 L 234.5 211.0 L 239.0 212.1 L 243.5 213.2 L 248.0 214.2 L 252.5 215.1 L 257.0 216.0 L 261.5 216.8 L 266.0 217.5 L 270.5 218.1 L 275.0 218.7 L 279.5 219.2 L 284.0 219.7 L 288.5 220.2 L 293.0 220.6 L 297.5 221.0 L 302.0 221.3 L 306.5 221.7 L 311.0 222.0 L 315.5 222.2 L 320.0 222.5 L 324.5 222.7 L 329.0 222.9 L 333.5 223.1 L 338.0 223.2 L 342.5 223.4 L 347.0 223.5 L 351.5 223.7 L 356.0 223.8 L 360.5 223.9 L 365.0 224.0 L 369.5 224.1 L 374.0 224.2 L 378.5 224.2 L 383.0 224.3 L 387.5 224.4 L 392.0 224.4 L 396.5 224.5 L 401.0 224.5 L 405.5 224.6 L 410.0 224.6"/>
    <path stroke-width="2.5" stroke-dasharray="7 4" d="M 50.0 225.0 L 54.5 163.6 L 59.0 143.4 L 63.5 131.1 L 68.0 123.2 L 72.5 118.1 L 77.0 115.0 L 81.5 113.4 L 86.0 112.9 L 90.5 113.3 L 95.0 114.4 L 99.5 116.0 L 104.0 118.0 L 108.5 120.4 L 113.0 123.1 L 117.5 125.9 L 122.0 128.8 L 126.5 131.9 L 131.0 135.0 L 135.5 138.1 L 140.0 141.3 L 144.5 144.4 L 149.0 147.5 L 153.5 150.5 L 158.0 153.6 L 162.5 156.5 L 167.0 159.4 L 171.5 162.2 L 176.0 164.9 L 180.5 167.5 L 185.0 170.1 L 189.5 172.6 L 194.0 175.0 L 198.5 177.3 L 203.0 179.5 L 207.5 181.6 L 212.0 183.7 L 216.5 185.6 L 221.0 187.5 L 225.5 189.3 L 230.0 191.1 L 234.5 192.7 L 239.0 194.3 L 243.5 195.8 L 248.0 197.3 L 252.5 198.7 L 257.0 200.0 L 261.5 201.3 L 266.0 202.5 L 270.5 203.6 L 275.0 204.7 L 279.5 205.7 L 284.0 206.7 L 288.5 207.7 L 293.0 208.6 L 297.5 209.4 L 302.0 210.2 L 306.5 211.0 L 311.0 211.7 L 315.5 212.4 L 320.0 213.1 L 324.5 213.7 L 329.0 214.3 L 333.5 214.9 L 338.0 215.4 L 342.5 215.9 L 347.0 216.4 L 351.5 216.9 L 356.0 217.3 L 360.5 217.7 L 365.0 218.1 L 369.5 218.5 L 374.0 218.8 L 378.5 219.2 L 383.0 219.5 L 387.5 219.8 L 392.0 220.1 L 396.5 220.3 L 401.0 220.6 L 405.5 220.8 L 410.0 221.1"/>
    <line x1="230.0" y1="60" x2="230.0" y2="225" stroke-width="1.2" stroke-dasharray="4 3"/>
  </g>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="6" y="14">frazione di molecole</text>
    <text x="420" y="243" text-anchor="end">energia cinetica</text>
    <text x="230.0" y="54" text-anchor="middle">Eₐ</text>
    <text x="83.8" y="39.6">T₁</text>
    <text x="149.0" y="139.5">T₂ &gt; T₁</text>
  </g>
</svg>
<figcaption>Distribuzione delle energie cinetiche delle molecole a due temperature (schematica). Solo le molecole oltre l'energia di attivazione Eₐ possono reagire: l'area colorata oltre Eₐ è molto più grande alla temperatura più alta T₂ (tratteggio) che a T₁ (linea continua).</figcaption>
</figure>

Quando la temperatura sale la curva si allarga verso energie più alte, e la coda oltre $E_a$ cresce molto più dell'energia media. Per una reazione con $E_a = 50$ kJ/mol, passando da 25 °C a 35 °C:

- l'energia cinetica media aumenta in proporzione alla temperatura assoluta, da 298 K a 308 K: solo del 3 %;
- la frazione $e^{-E_a/RT}$ passa da $1{,}7\cdot10^{-9}$ a $3{,}3\cdot10^{-9}$: quasi raddoppia.

È l'origine della regola pratica per cui, vicino alla temperatura ambiente, molte reazioni raddoppiano di velocità ogni 10 °C.

## 8. L'equazione di Arrhenius

La dipendenza della costante di velocità dalla temperatura è descritta dall'**equazione di Arrhenius**:

$$k = A\,e^{-E_a/RT} \qquad\text{cioè}\qquad \ln k = \ln A - \frac{E_a}{R}\cdot\frac{1}{T}$$

- $A$ è il **fattore di frequenza** (o fattore pre-esponenziale): tiene conto della frequenza degli urti e della loro orientazione, ed è caratteristico della reazione.
- $E_a$ è l'energia di attivazione, in J/mol.
- $R = 8{,}314$ J/(mol·K) è la costante dei gas, $T$ la temperatura assoluta.

Il grafico di $\ln k$ contro $1/T$ è una retta con pendenza $-E_a/R$. Misurando $k$ a più temperature e riportando i punti in questo grafico si ricava l'energia di attivazione. Con due sole misure si usa la forma:

$$\ln\frac{k_2}{k_1} = \frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)$$

### Esempio svolto

**Testo.** Una reazione del primo ordine ha $k = 2{,}0\cdot10^{-5}$ s⁻¹ a 25 °C e $k = 2{,}5\cdot10^{-4}$ s⁻¹ a 45 °C. Calcolare l'energia di attivazione e la costante di velocità a 60 °C.

**Svolgimento.** Con $T_1 = 298{,}15$ K e $T_2 = 318{,}15$ K:

$$E_a = \frac{R\,\ln(k_2/k_1)}{1/T_1 - 1/T_2} = \frac{8{,}314 \times \ln 12{,}5}{2{,}108\cdot10^{-4}\ \text{K}^{-1}} = 9{,}96\cdot10^{4}\ \text{J/mol}$$

A 60 °C ($T_3 = 333{,}15$ K), partendo dal valore a 25 °C:

$$\ln\frac{k_3}{k_1} = \frac{9{,}96\cdot10^{4}}{8{,}314}\left(\frac{1}{298{,}15} - \frac{1}{333{,}15}\right) = 4{,}22 \quad\Rightarrow\quad k_3 = 2{,}0\cdot10^{-5} \times 68 = 1{,}4\cdot10^{-3}\ \text{s}^{-1}$$

**Risultato.** $E_a \approx 100$ kJ/mol; a 60 °C $k \approx 1{,}4\cdot10^{-3}$ s⁻¹, circa 70 volte più che a 25 °C.

La stessa equazione spiega due fatti di cucina. In una pentola a pressione l'acqua bolle a circa 120 °C invece che a 100 °C; per un processo con $E_a$ intorno a 60 kJ/mol la velocità aumenta di $e^{(60\,000/8{,}314)(1/373 - 1/393)} \approx 2{,}7$ volte, e i tempi di cottura si riducono a circa un terzo. Al contrario, in frigorifero a 4 °C le reazioni che guastano il cibo, con energie di attivazione simili, vanno da quattro a sei volte più piano che a temperatura ambiente (20-25 °C).

## 9. La catalisi

### 9.1 Che cosa fa un catalizzatore

Un **catalizzatore** è una sostanza che aumenta la velocità di una reazione e alla fine si ritrova inalterata. Lo fa offrendo un meccanismo diverso, con un'energia di attivazione più bassa (il tratteggio nel profilo del §7.2). Con una barriera più bassa la frazione di molecole che la supera cresce in modo esponenziale: abbassare $E_a$ di 20 kJ/mol rende la reazione circa 3000 volte più veloce a 25 °C.

Il catalizzatore **partecipa** al meccanismo: si lega ai reagenti in uno stadio e viene liberato in uno stadio successivo. Per questo non compare nell'equazione complessiva e alla fine se ne ritrova la stessa quantità. Un esempio è la decomposizione dell'acqua ossigenata catalizzata dagli ioni ioduro:

- stadio 1, lento: **H₂O₂(aq) + I⁻(aq) → H₂O(l) + IO⁻(aq)**
- stadio 2, veloce: **H₂O₂(aq) + IO⁻(aq) → H₂O(l) + O₂(g) + I⁻(aq)**

Sommando si ottiene **2 H₂O₂(aq) → 2 H₂O(l) + O₂(g)**: lo ione I⁻ consumato nel primo stadio viene restituito nel secondo. La legge cinetica è quella dello stadio lento, $v = k[\text{H}_2\text{O}_2][\text{I}^-]$: il catalizzatore compare nella legge cinetica anche se non compare nell'equazione.

!!! tip "Da ricordare"
    Un catalizzatore abbassa l'energia di attivazione cambiando il meccanismo. Prende parte alla reazione, ma viene rigenerato e non si consuma.

### 9.2 Catalisi omogenea ed eterogenea

Nella **catalisi omogenea** il catalizzatore è nella stessa fase dei reagenti, di solito in soluzione. Oltre allo ioduro nella decomposizione dell'acqua ossigenata, è tipica la catalisi acida: lo ione H⁺ accelera molte reazioni di composti organici. Nella decomposizione dell'acido formico, **HCOOH → CO + H₂O**, lo ione H⁺ si lega alla molecola di acido nel primo stadio (HCOOH₂⁺), la molecola perde acqua (HCO⁺) e nell'ultimo stadio H⁺ si stacca di nuovo lasciando CO.

Nella **catalisi eterogenea** il catalizzatore è in una fase diversa, di solito un solido a contatto con gas o liquidi. La reazione avviene sulla superficie, in quattro tappe:

1. **adsorbimento**: i reagenti si legano alla superficie, e i loro legami si indeboliscono;
2. **diffusione** dei reagenti sulla superficie, fino a incontrarsi;
3. **reazione** in un sito attivo, con formazione del prodotto;
4. **desorbimento**: il prodotto si stacca e libera il sito.

Esempi:

- l'idrogenazione degli oli vegetali e degli alcheni su nichel, platino o palladio;
- la sintesi dell'ammoniaca, **N₂(g) + 3 H₂(g) → 2 NH₃(g)**, sul catalizzatore a base di ferro del processo Haber-Bosch;
- la marmitta catalitica delle auto, dove platino, palladio e rodio trasformano CO, ossidi di azoto e idrocarburi incombusti in CO₂, N₂ e H₂O.

Poiché la reazione avviene sulla superficie, i catalizzatori eterogenei si preparano finemente suddivisi o porosi, per offrire la superficie più grande possibile. Quando tutti i siti attivi sono occupati, la velocità non cresce più con la concentrazione dei reagenti: è un caso di cinetica di ordine zero (§5.1).

Gli **enzimi** sono i catalizzatori dei viventi: proteine che accelerano una reazione specifica anche di milioni di volte, a temperatura corporea. Le bollicine che si formano versando acqua ossigenata su una ferita sono ossigeno prodotto dalla catalasi, l'enzima che decompone H₂O₂ nelle cellule.

### 9.3 Catalizzatore ed equilibrio

Il catalizzatore abbassa la barriera di energia sia per la reazione diretta sia per quella inversa, perché il percorso fra reagenti e prodotti è lo stesso nei due versi. Le due reazioni accelerano dello stesso fattore. Quindi un catalizzatore:

- **non sposta l'equilibrio**: non cambia la costante di equilibrio né la composizione finale;
- **non cambia ΔH**, che dipende solo dagli stati iniziale e finale;
- fa raggiungere l'equilibrio **più in fretta**: la reazione catalizzata e quella non catalizzata arrivano alla stessa miscela, la prima molto prima.

È lo stesso risultato visto dal lato dell'equilibrio in [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#86-il-catalizzatore).

---

## Esercizi

### Velocità e leggi cinetiche

1. Per la reazione **N₂O₅(g) → 2 NO₂(g) + ½ O₂(g)**, in un certo istante [N₂O₅] diminuisce di 0,010 M/s. Con che velocità si formano NO₂ e O₂?

    ??? question "Soluzione"
        NO₂ si forma a $2 \times 0{,}010 = 0{,}020$ M/s; O₂ a $0{,}5 \times 0{,}010 = 0{,}0050$ M/s.

2. Per la reazione **N₂(g) + 3 H₂(g) → 2 NH₃(g)**, in un istante l'ammoniaca si forma a 0,040 M/s. Con che velocità si consumano N₂ e H₂? Quanto vale la velocità della reazione?

    ??? question "Soluzione"
        $v = 0{,}040/2 = 0{,}020$ M/s. N₂ si consuma a 0,020 M/s, H₂ a $3 \times 0{,}020 = 0{,}060$ M/s.

3. Per la reazione A + B → prodotti si misurano queste velocità iniziali: con [A] = 0,10 M e [B] = 0,10 M, v = 2,0·10⁻³ M/s; con [A] = 0,20 M e [B] = 0,10 M, v = 4,0·10⁻³ M/s; con [A] = 0,10 M e [B] = 0,20 M, v = 8,0·10⁻³ M/s. Trova la legge cinetica, l'ordine globale e k.

    ??? question "Soluzione"
        Raddoppiando [A] la velocità raddoppia: ordine 1 in A. Raddoppiando [B] la velocità quadruplica: ordine 2 in B. $v = k[A][B]^2$, ordine globale 3.

        $$k = \frac{2{,}0\cdot10^{-3}}{0{,}10 \times 0{,}10^2} = 2{,}0\ \text{M}^{-2}\text{s}^{-1}$$

4. Che cosa significa che gli esponenti della legge cinetica non hanno relazione con i coefficienti stechiometrici?

    ??? question "Soluzione"
        Che vanno misurati sperimentalmente e non si possono leggere dall'equazione bilanciata. Per esempio H₂ + Br₂ → 2 HBr ha ordine 3/2, e 2 N₂O₅ → 4 NO₂ + O₂ è del primo ordine.

5. Quali sono le unità di k per una reazione di ordine 0, 1 e 2?

    ??? question "Soluzione"
        M·s⁻¹; s⁻¹; M⁻¹·s⁻¹.

### Leggi integrate e tempo di dimezzamento

1. Una reazione del primo ordine ha $t_{1/2}$ = 30 min. Quanto vale k? Che frazione di reagente resta dopo 90 min? E dopo 45 min?

    ??? question "Soluzione"
        $k = 0{,}693/30 = 0{,}0231$ min⁻¹. Dopo 90 min, cioè tre tempi di dimezzamento, resta 1/8 = 12,5 %. Dopo 45 min resta $e^{-0{,}0231 \times 45} \approx 0{,}354$, cioè il 35,4 %.

2. Una reazione del secondo ordine ha k = 0,50 M⁻¹s⁻¹ e [A]₀ = 0,20 M. Quanto dura il primo dimezzamento? E il secondo?

    ??? question "Soluzione"
        $t_{1/2} = 1/(0{,}50 \times 0{,}20) = 10$ s. Il secondo parte da 0,10 M e dura $1/(0{,}50 \times 0{,}10) = 20$ s.

3. Un reperto contiene il 25 % del ¹⁴C iniziale ($t_{1/2}$ = 5730 anni). Quanti anni ha?

    ??? question "Soluzione"
        Il 25 % è un quarto: sono passati due tempi di dimezzamento, circa 11 460 anni.

4. Il tecnezio-99m, usato per le scintigrafie, ha un tempo di dimezzamento di 6,0 ore. Che frazione di una dose ne resta dopo 24 ore?

    ??? question "Soluzione"
        24 ore sono 4 tempi di dimezzamento: resta $(1/2)^4 = 1/16$, cioè il 6,25 %.

5. Per la decomposizione di un composto X si misurano: [X] = 0,100 M a t = 0; 0,0667 M a 100 s; 0,0500 M a 200 s; 0,0400 M a 300 s. Stabilisci l'ordine della reazione e calcola k.

    ??? question "Soluzione"
        I valori di 1/[X] sono 10,0; 15,0; 20,0; 25,0 M⁻¹: crescono di 5,0 ogni 100 s, quindi stanno su una retta e la reazione è del secondo ordine. La pendenza è $k = 5{,}0/100 = 0{,}050$ M⁻¹s⁻¹. Lo conferma il tempo di dimezzamento: da 0,100 a 0,050 M servono 200 s, e il dimezzamento successivo, fino a 0,025 M, ne richiede 400.

6. Dopo una cena una persona ha un tasso alcolemico di 1,2 g/L, che il corpo smaltisce a velocità costante di 0,15 g/L all'ora. Dopo quanto tempo scende a 0,5 g/L? Di che ordine è il processo?

    ??? question "Soluzione"
        Il processo è di ordine zero, perché la velocità non dipende dalla concentrazione. $t = (1{,}2 - 0{,}5)/0{,}15 = 4{,}7$ ore, cioè circa 4 ore e 40 minuti.

### Meccanismi, energia di attivazione e catalisi

1. Per una reazione k raddoppia passando da 300 K a 310 K. Stima l'energia di attivazione.

    ??? question "Soluzione"
        $$E_a = \frac{R\ln 2}{1/300 - 1/310} = \frac{8{,}314 \times 0{,}693}{1{,}075\cdot10^{-4}} \approx 54\ \text{kJ/mol}$$

2. Perché la reazione 2 NO + O₂ → 2 NO₂ è di ordine 3, anche se nessuno stadio del suo meccanismo è trimolecolare?

    ??? question "Soluzione"
        Il primo stadio, NO + O₂ ⇌ NO₃, è un equilibrio veloce, quindi $[\text{NO}_3] = K_1[\text{NO}][\text{O}_2]$. Lo stadio lento è NO₃ + NO → 2 NO₂, con $v = k_2[\text{NO}_3][\text{NO}] = k_2K_1[\text{NO}]^2[\text{O}_2]$: ordine 3 con due soli stadi bimolecolari.

3. Disegna il profilo energetico di una reazione endotermica e indica l'energia di attivazione diretta, quella inversa e ΔH.

    ??? question "Soluzione"
        I prodotti stanno più in alto dei reagenti. La barriera vista dai reagenti è più alta di quella vista dai prodotti: $E_{a,diretta} > E_{a,inversa}$, e $\Delta H = E_{a,diretta} - E_{a,inversa} > 0$.

4. Una reazione ha energia di attivazione diretta di 120 kJ/mol e inversa di 85 kJ/mol. È esotermica o endotermica? Quanto vale ΔH?

    ??? question "Soluzione"
        $\Delta H = 120 - 85 = +35$ kJ/mol: è endotermica.

5. Un catalizzatore cambia: a) l'energia di attivazione; b) ΔH; c) la costante di equilibrio; d) la velocità della reazione inversa; e) il tempo per arrivare all'equilibrio?

    ??? question "Soluzione"
        a) Sì, la abbassa. b) No. c) No. d) Sì, la aumenta quanto la diretta. e) Sì, lo accorcia.

6. Perché un aumento di 10 °C può raddoppiare la velocità di una reazione, se l'energia cinetica media delle molecole aumenta solo del 3 % circa?

    ??? question "Soluzione"
        Conta la frazione di molecole con energia superiore a $E_a$, che sta nella coda della distribuzione di Maxwell-Boltzmann. Questa frazione è proporzionale a $e^{-E_a/RT}$ e cresce in modo esponenziale con la temperatura, molto più dell'energia media.

7. Un catalizzatore abbassa l'energia di attivazione di una reazione da 75 a 56 kJ/mol. Di quanto aumenta la velocità a 25 °C, supponendo che il fattore di frequenza non cambi?

    ??? question "Soluzione"
        $$\frac{k_{cat}}{k} = e^{(75\,000 - 56\,000)/(8{,}314 \times 298{,}15)} = e^{7{,}66} \approx 2{,}1\cdot10^{3}$$

        Circa duemila volte.

8. In una pentola normale i legumi cuociono in 90 minuti a 100 °C. Quanto ci mettono in una pentola a pressione, dove l'acqua bolle a 118 °C, se il processo ha un'energia di attivazione di 60 kJ/mol?

    ??? question "Soluzione"
        $$\frac{k_{118}}{k_{100}} = e^{(60\,000/8{,}314)(1/373{,}15 - 1/391{,}15)} = e^{0{,}89} \approx 2{,}4$$

        Il tempo si riduce dello stesso fattore: circa $90/2{,}4 \approx 37$ minuti.

---

!!! note "Vedi anche"
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md) — l'equilibrio come uguaglianza delle velocità diretta e inversa.
    - [Termodinamica chimica](../chimica/22-termodinamica-chimica.md#10-lenergia-libera-di-gibbs) — l'energia libera, che dice se una reazione è spontanea.
    - [Teoria cinetica dei gas](../chimica/16-teoria-cinetica-dei-gas.md) — urti fra molecole e distribuzione delle energie.
