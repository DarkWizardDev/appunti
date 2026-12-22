# Elettrolisi

In una pila una reazione spontanea produce corrente. In una cella elettrolitica succede il contrario: una corrente fornita dall'esterno costringe a avvenire una reazione che da sola non andrebbe. Così si producono sodio, alluminio, cloro e idrossido di sodio, si ricaricano le batterie, si ricoprono oggetti di cromo o d'argento. Il capitolo si chiude con la corrosione, che è il fenomeno inverso e indesiderato: il metallo che si ossida da solo, come in una pila in cortocircuito.

!!! note "Prerequisiti"
    - [Celle galvaniche](../chimica/28-celle-galvaniche.md#42-la-serie-elettrochimica): la serie dei potenziali standard di riduzione.
    - [Celle galvaniche](../chimica/28-celle-galvaniche.md#32-il-lavoro-elettrico-e-il-faraday): la costante di Faraday e la carica di una mole di elettroni.
    - [Stato gassoso](../chimica/15-stato-gassoso.md): l'equazione di stato dei gas ideali, per i volumi dei gas prodotti.

---

## 1. La cella elettrolitica

### 1.1 Galvanica ed elettrolitica a confronto

Una cella elettrochimica trasforma energia chimica in energia elettrica o viceversa. Nella **cella galvanica** la reazione è spontanea ($\Delta G < 0$, $E > 0$) e la cella fornisce lavoro elettrico. Nella **cella elettrolitica** la reazione non è spontanea ($\Delta G > 0$, $E < 0$): un generatore esterno deve spingere gli elettroni nel verso opposto a quello naturale. Il processo si chiama **elettrolisi**, letteralmente «scissione per mezzo dell'elettricità».

| | Cella galvanica | Cella elettrolitica |
|---|---|---|
| Energia | da chimica a elettrica | da elettrica a chimica |
| Reazione | spontanea, $E > 0$ | non spontanea, $E < 0$ |
| Anodo | ossidazione, polo **negativo** | ossidazione, polo **positivo** |
| Catodo | riduzione, polo **positivo** | riduzione, polo **negativo** |
| Chi fissa la polarità | la reazione stessa | il generatore esterno |

!!! tip "Da ricordare"
    Anodo vuol dire sempre ossidazione e catodo sempre riduzione, in qualunque cella. Quello che cambia è il segno: nell'elettrolisi il catodo è collegato al polo negativo del generatore, che gli manda gli elettroni, e l'anodo al polo positivo, che glieli toglie.

I cationi migrano verso il catodo e gli anioni verso l'anodo, come in una pila: i cationi vanno dove si consumano cariche positive, cioè dove avviene la riduzione.

### 1.2 Com'è fatta

Una cella elettrolitica è più semplice di una pila. Le due semireazioni non vanno separate in due comparti, perché non sono loro a decidere il verso: lo impone il generatore. Bastano un recipiente con un elettrolita, cioè un sale fuso oppure una soluzione, e due elettrodi collegati a una sorgente di corrente continua.

Gli elettrodi sono spesso **inerti**, come platino o grafite: portano gli elettroni senza partecipare alla reazione. Un elettrodo di metallo comune collegato come anodo, invece, può ossidarsi a sua volta (§5.4).

---

## 2. L'elettrolisi dei sali fusi

### 2.1 Il cloruro di sodio fuso

Un sale fuso contiene soltanto i suoi ioni, senza acqua: per il cloruro di sodio fuso le uniche specie che possono reagire sono Na⁺ e Cl⁻.

<figure>
<svg viewBox="0 0 440 280" width="440" role="img" aria-label="Schema di una cella per l'elettrolisi del cloruro di sodio fuso" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <rect x="180" y="18" width="80" height="34"/>
    <path d="M 180 35 L 120 35 L 120 90"/>
    <path d="M 260 35 L 320 35 L 320 90"/>
    <polyline points="114,56 120,66 126,56"/>
    <polyline points="314,66 320,56 326,66"/>
    <path d="M 60 80 L 60 230 L 380 230 L 380 80"/>
    <line x1="60" y1="100" x2="380" y2="100" stroke-dasharray="5 3" stroke-width="1"/>
    <rect x="110" y="90" width="20" height="110" fill="currentColor" fill-opacity="0.35"/>
    <rect x="310" y="90" width="20" height="110" fill="currentColor" fill-opacity="0.15"/>
    <line x1="215" y1="150" x2="142" y2="150"/>
    <polyline points="150,144 140,150 150,156"/>
    <line x1="225" y1="185" x2="298" y2="185"/>
    <polyline points="290,179 300,185 290,191"/>
    <circle cx="340" cy="118" r="3"/>
    <circle cx="344" cy="134" r="3"/>
    <circle cx="339" cy="150" r="3"/>
    <circle cx="345" cy="166" r="3"/>
  </g>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="220" y="40" text-anchor="middle" font-size="11">generatore</text>
    <text x="192" y="68" text-anchor="middle" font-size="14">−</text>
    <text x="248" y="68" text-anchor="middle" font-size="14">+</text>
    <text x="104" y="64" text-anchor="end">e⁻</text>
    <text x="336" y="64">e⁻</text>
    <text x="180" y="142" text-anchor="middle">Na⁺</text>
    <text x="262" y="177" text-anchor="middle">Cl⁻</text>
    <text x="354" y="140">Cl₂</text>
    <text x="220" y="218" text-anchor="middle" font-size="11">NaCl fuso</text>
    <text x="120" y="250" text-anchor="middle">catodo (−)</text>
    <text x="120" y="268" text-anchor="middle" font-size="11">Na⁺ + e⁻ → Na</text>
    <text x="320" y="250" text-anchor="middle">anodo (+)</text>
    <text x="320" y="268" text-anchor="middle" font-size="11">2 Cl⁻ → Cl₂ + 2 e⁻</text>
  </g>
</svg>
<figcaption>Elettrolisi del cloruro di sodio fuso. Il generatore spinge elettroni nel catodo, dove gli ioni Na⁺ si riducono a sodio, e li sottrae all'anodo, dove gli ioni Cl⁻ si ossidano a cloro gassoso. I cationi migrano verso il catodo, gli anioni verso l'anodo.</figcaption>
</figure>


- Catodo (−), riduzione: **Na⁺ + e⁻ → Na(l)**, con $E^\circ = -2{,}71$ V
- Anodo (+), ossidazione: **2 Cl⁻ → Cl₂(g) + 2 e⁻**, con $E^\circ(\text{Cl}_2/\text{Cl}^-) = +1{,}36$ V
- Complessiva: **2 NaCl(l) → 2 Na(l) + Cl₂(g)**

$$E^\circ_{cella} = E^\circ_{catodo} - E^\circ_{anodo} = -2{,}71 - 1{,}36 = -4{,}07\ \text{V}$$

Il segno negativo dice che la reazione non è spontanea: il generatore deve applicare almeno 4,1 V circa, e in pratica di più (§2.3).

!!! warning "Attenzione"
    I potenziali standard della tabella valgono per soluzioni acquose a 25 °C. Un sale fuso è un ambiente diverso e molto più caldo, quindi $-4{,}07$ V è una stima dell'ordine di grandezza della tensione necessaria, non un valore esatto.

### 2.2 La produzione industriale dei metalli attivi

I metalli più reattivi, come sodio, litio, magnesio e calcio, non si possono ottenere riducendo i loro composti con il carbonio o con un altro metallo: hanno potenziali così negativi che quasi niente è un riducente abbastanza forte. Per loro l'elettrolisi dei sali fusi è la via industriale, e come sottoprodotto dà gli alogeni.

Il sodio si produce nella **cella di Downs**. Al cloruro di sodio si aggiunge cloruro di calcio, che abbassa la temperatura di fusione da 801 °C a circa 600 °C. L'anodo di grafite sta al centro, circondato dal catodo di ferro; fra i due c'è una rete di ferro che tiene separati i prodotti. Il sodio è liquido e più leggero del sale fuso, quindi sale in superficie e si raccoglie. Il cloro esce dall'alto della camera anodica. Se i due prodotti si incontrassero, reagirebbero subito di nuovo a dare cloruro di sodio.

!!! info "Approfondimento"
    L'alluminio si produce con un'elettrolisi a sale fuso, ma non dal cloruro. Si usa l'ossido Al₂O₃, sciolto in criolite fusa (Na₃AlF₆) intorno ai 950 °C, perché l'ossido da solo fonde sopra i 2000 °C. L'alluminio liquido si raccoglie sul fondo della cella, che fa da catodo; gli anodi di carbonio reagiscono con l'ossigeno e si consumano, formando CO₂. Il processo assorbe moltissima energia elettrica: per questo riciclare l'alluminio, che richiede solo di rifonderlo, costa una piccola frazione dell'energia necessaria a produrlo.

### 2.3 Tensione minima e sovratensione

Il valore $|E_{cella}|$ è la **tensione minima** per far avvenire l'elettrolisi, calcolata come se il processo fosse reversibile. La tensione da applicare davvero è sempre maggiore, per due motivi:

- la soluzione o il sale fuso hanno una resistenza elettrica, e una parte della tensione si perde per far passare la corrente;
- le reazioni agli elettrodi hanno una propria lentezza, che va vinta con un potenziale in più. Questo extra si chiama **sovratensione**.

La sovratensione dipende dal materiale dell'elettrodo, dalla densità di corrente e soprattutto dalla specie che reagisce. È grande quando si sviluppano gas, in particolare ossigeno, perché le molecole di gas devono formarsi sulla superficie e staccarsene sotto forma di bolle. Per l'idrogeno è piccola sul platino e grande su zinco, piombo e mercurio. Come si vedrà nel §4, la sovratensione può cambiare i prodotti di un'elettrolisi rispetto alla previsione fatta con i soli potenziali standard.

---

## 3. L'elettrolisi dell'acqua

L'acqua si decompone in idrogeno e ossigeno:

- Catodo (−): **2 H₂O(l) + 2 e⁻ → H₂(g) + 2 OH⁻(aq)**, da moltiplicare per 2
- Anodo (+): **2 H₂O(l) → O₂(g) + 4 H⁺(aq) + 4 e⁻**
- Complessiva: **2 H₂O(l) → 2 H₂(g) + O₂(g)**

Al catodo la soluzione diventa basica, all'anodo acida; mescolando, H⁺ e OH⁻ si neutralizzano e il bilancio netto è solo la scomposizione dell'acqua. I volumi dei gas stanno nel rapporto 2 : 1, come le moli: per ogni molecola di ossigeno si formano due molecole di idrogeno. È esattamente la reazione inversa di quella che avviene nella [cella a combustibile a idrogeno](../chimica/29-pile-e-batterie.md#4-le-celle-a-combustibile).

L'acqua pura conduce pochissimo, perché contiene pochissimi ioni. Per elettrolizzarla si aggiunge un elettrolita i cui ioni non reagiscono agli elettrodi, come solfato di sodio, acido solforico diluito o idrossido di potassio: serve solo a far passare la corrente. In laboratorio si usa il **voltametro di Hofmann**, un apparecchio a tre bracci di vetro in cui i due gas si raccolgono separati sopra gli elettrodi e i loro volumi si leggono su una scala graduata.

La tensione minima è 1,23 V a qualunque pH. A pH 7, con l'equazione di Nernst, il catodo vale $-0{,}0592 \times 7 = -0{,}41$ V e l'anodo $1{,}23 - 0{,}0592 \times 7 = +0{,}82$ V: la differenza è sempre 1,23 V, perché i due potenziali scendono insieme all'aumentare del pH. Per via della sovratensione dell'ossigeno, in pratica servono 1,8-2 V.

!!! warning "Attenzione"
    Per la riduzione dell'acqua si trova spesso il valore $-0{,}83$ V, che è il potenziale standard **a pH 14** (OH⁻ 1 M); per l'ossidazione si trova $+1{,}23$ V, che è il potenziale standard **a pH 0** (H⁺ 1 M). I due valori si riferiscono a soluzioni diverse e non vanno combinati fra loro: la loro differenza, 2,06 V, non è la tensione minima di nessuna elettrolisi dell'acqua. Per confrontare le semireazioni bisogna riferirle allo stesso pH.

---

## 4. L'elettrolisi delle soluzioni acquose

### 4.1 La regola

In una soluzione acquosa, oltre agli ioni del sale, c'è sempre l'acqua, che può ridursi al catodo e ossidarsi all'anodo. Bisogna quindi elencare tutte le specie che possono reagire su ciascun elettrodo e scegliere fra loro.

- Al **catodo** si riduce la specie con il potenziale di riduzione **più alto**, cioè quella che accetta più facilmente gli elettroni.
- All'**anodo** si ossida la specie con il potenziale di riduzione **più basso**, cioè quella che cede più facilmente gli elettroni.

Per una soluzione neutra i termini di confronto dell'acqua sono $-0{,}41$ V al catodo e $+0{,}82$ V all'anodo (§3). Ne viene uno schema che vale nella maggior parte dei casi:

| Ione in soluzione | Che cosa si forma | Perché |
|---|---|---|
| Li⁺, Na⁺, K⁺, Mg²⁺, Ca²⁺, Al³⁺ | H₂ al catodo | potenziali molto più negativi di quello dell'acqua |
| Ag⁺, Cu²⁺, Ni²⁺, Pb²⁺, Zn²⁺ | il metallo al catodo | potenziale più alto, oppure sovratensione dell'idrogeno sul metallo |
| F⁻, SO₄²⁻, NO₃⁻ | O₂ all'anodo | ossidarli è più difficile che ossidare l'acqua |
| Cl⁻ (concentrato), Br⁻, I⁻ | l'alogeno all'anodo | potenziale basso, o sovratensione dell'ossigeno |
| OH⁻ (soluzione basica) | O₂ all'anodo | **4 OH⁻ → O₂ + 2 H₂O + 4 e⁻** |

!!! warning "Attenzione"
    La regola dei potenziali standard è il punto di partenza, ma la sovratensione può rovesciarla. Lo zinco ha $E^\circ = -0{,}76$ V, più basso dell'acqua a pH 7, eppure da una soluzione di solfato di zinco si deposita zinco metallico: l'idrogeno sullo zinco ha una sovratensione così alta che la sua formazione resta indietro. Lo stesso succede con il cloruro all'anodo (§4.2).

### Esempio svolto

**Testo.** Una soluzione di solfato di rame(II) viene elettrolizzata con elettrodi di platino. Che cosa si forma agli elettrodi? Qual è la tensione minima in condizioni standard?

**Svolgimento.** In soluzione ci sono Cu²⁺, SO₄²⁻ e acqua.

- Catodo: competono Cu²⁺ ($+0{,}34$ V) e acqua ($-0{,}41$ V). Ha il potenziale più alto il rame: **Cu²⁺(aq) + 2 e⁻ → Cu(s)**.
- Anodo: lo ione solfato non si ossida, perché lo zolfo è già al numero di ossidazione massimo (+6). Si ossida l'acqua: **2 H₂O(l) → O₂(g) + 4 H⁺(aq) + 4 e⁻**.
- Complessiva, moltiplicando la prima per 2: **2 Cu²⁺(aq) + 2 H₂O(l) → 2 Cu(s) + O₂(g) + 4 H⁺(aq)**

$$E^\circ_{cella} = 0{,}34 - 1{,}23 = -0{,}89\ \text{V}$$

**Risultato.** Il catodo si ricopre di rame e all'anodo si sviluppa ossigeno; la soluzione perde il colore azzurro degli ioni rame e diventa acida, perché al posto di Cu²⁺ restano ioni H⁺. Servono almeno 0,89 V, più la sovratensione dell'ossigeno.

### 4.2 Il cloruro di sodio in soluzione

Il confronto con il sale fuso mostra quanto conta l'acqua.

- Catodo: Na⁺ ($-2{,}71$ V) contro acqua ($-0{,}83$ V in ambiente basico). Si riduce l'acqua: **2 H₂O(l) + 2 e⁻ → H₂(g) + 2 OH⁻(aq)**. Dalla soluzione non si ottiene sodio metallico.
- Anodo: Cl⁻ ($+1{,}36$ V) contro acqua ($+1{,}23$ V, o meno in soluzione neutra). In base ai soli potenziali dovrebbe formarsi ossigeno. Ma la differenza è piccola, la sovratensione dell'ossigeno è molto maggiore di quella del cloro, e in una soluzione concentrata di cloruro il potenziale della coppia Cl₂/Cl⁻ scende un po'. Il risultato è che all'anodo si forma praticamente solo cloro: **2 Cl⁻(aq) → Cl₂(g) + 2 e⁻**.

La reazione complessiva è:

**2 H₂O(l) + 2 Cl⁻(aq) → Cl₂(g) + H₂(g) + 2 OH⁻(aq)**

È la base del **processo cloro-soda**, uno dei più grandi dell'industria chimica: con la sola elettrolisi di acqua salata produce tre sostanze utili, cloro, idrogeno e, evaporando la soluzione catodica che contiene Na⁺ e OH⁻, idrossido di sodio (la soda caustica). Nelle celle moderne una membrana lascia passare solo gli ioni Na⁺ e tiene separati il cloro e gli ioni OH⁻. Se si incontrassero, darebbero ipoclorito: **Cl₂ + 2 NaOH → NaCl + NaClO + H₂O**, che è il principio attivo della candeggina.

| Elettrolisi del cloruro di sodio | Catodo | Anodo |
|---|---|---|
| Fuso | sodio metallico | cloro |
| In soluzione concentrata | idrogeno (e OH⁻ in soluzione) | cloro |

---

## 5. Le leggi di Faraday

### 5.1 Carica e moli di elettroni

Ogni semireazione dice quanti elettroni servono per trasformare una mole di sostanza. Basta quindi sapere quanti elettroni sono passati nel circuito per sapere quanta sostanza si è formata.

La carica che attraversa il circuito è il prodotto dell'intensità di corrente per il tempo:

$$Q = i \cdot t$$

con $Q$ in coulomb, $i$ in ampere (1 A = 1 C/s) e $t$ in secondi. La carica di una mole di elettroni è la **costante di Faraday**, prodotto della carica elementare per il numero di Avogadro: $F = 1{,}602\cdot10^{-19} \times 6{,}022\cdot10^{23} = 96\,485$ C/mol, che nei calcoli si arrotonda a 96 500 C/mol. Le moli di elettroni passate sono quindi $Q/F$.

### 5.2 Le due leggi

Michael Faraday enunciò due leggi sperimentali, che oggi si leggono come conseguenze della stechiometria delle semireazioni.

1. La massa di sostanza che si trasforma a un elettrodo è **proporzionale alla carica** che passa nella cella.
2. A parità di carica, le masse delle diverse sostanze trasformate sono **proporzionali alle loro masse equivalenti** (§5.3).

Se la semireazione scambia $z$ elettroni per ogni particella che si forma, le moli e la massa di sostanza sono:

$$n = \frac{Q}{z \cdot F} = \frac{i \cdot t}{z \cdot F} \qquad m = \frac{M \cdot i \cdot t}{z \cdot F}$$

!!! tip "Da ricordare"
    Il percorso di ogni esercizio sull'elettrolisi è sempre lo stesso: corrente e tempo → carica ($Q = i \cdot t$) → moli di elettroni ($Q/F$) → moli di sostanza (dividendo per gli elettroni della semireazione) → massa, oppure volume con l'equazione dei gas. Si può percorrere in entrambi i sensi.

### 5.3 La massa equivalente

La **massa equivalente** di una sostanza in una reazione redox è la massa che scambia una mole di elettroni: la massa molare divisa per il numero di elettroni della semireazione, $M/z$. Una quantità di sostanza pari a una massa equivalente si chiama un **equivalente** (eq), e la massa equivalente si misura in g/eq. La seconda legge di Faraday si può allora dire così: **il passaggio di un faraday trasforma a ogni elettrodo un equivalente di ciascuna sostanza.**

| Semireazione | $z$ | Massa prodotta da 1 F |
|---|---|---|
| Ag⁺ + e⁻ → Ag | 1 | 107,87 g (1 mol) |
| Cu²⁺ + 2 e⁻ → Cu | 2 | 31,78 g (½ mol) |
| Al³⁺ + 3 e⁻ → Al | 3 | 8,99 g (⅓ mol) |
| 2 H⁺ + 2 e⁻ → H₂ | 2 | 1,008 g (½ mol di H₂) |
| 2 H₂O → O₂ + 4 H⁺ + 4 e⁻ | 4 | 8,00 g (¼ mol di O₂) |
| 2 Cl⁻ → Cl₂ + 2 e⁻ | 2 | 35,45 g (½ mol di Cl₂) |

L'esempio più chiaro della seconda legge sono più celle collegate **in serie**: la stessa corrente le attraversa tutte, quindi in ciascuna passa la stessa carica e si depositano masse proporzionali alle masse equivalenti. Una cella con nitrato d'argento in serie con una con solfato di rame deposita, per ogni 107,87 g di argento, 31,78 g di rame.

### Esempio svolto

**Testo.** Il cloruro di magnesio fuso viene elettrolizzato con una corrente di 8,00 A per 2,50 ore. Scrivere le reazioni agli elettrodi e calcolare la massa di magnesio depositata e il volume di cloro sviluppato, misurato a 25 °C e 1,00 atm.

**Svolgimento.** Nel sale fuso ci sono soltanto Mg²⁺ e Cl⁻.

- Catodo (−): **Mg²⁺ + 2 e⁻ → Mg**
- Anodo (+): **2 Cl⁻ → Cl₂(g) + 2 e⁻**

$$Q = i \cdot t = 8{,}00 \times 2{,}50 \times 3600 = 7{,}20\cdot10^4\ \text{C} \qquad n_{e^-} = \frac{7{,}20\cdot10^4}{96\,500} = 0{,}746\ \text{mol}$$

Entrambe le semireazioni scambiano 2 elettroni, quindi si formano $0{,}746/2 = 0{,}373$ mol di magnesio e 0,373 mol di cloro.

$$m_{\text{Mg}} = 0{,}373 \times 24{,}31 = 9{,}07\ \text{g} \qquad V_{\text{Cl}_2} = \frac{nRT}{P} = \frac{0{,}373 \times 0{,}08206 \times 298{,}15}{1{,}00} = 9{,}13\ \text{L}$$

**Risultato.** 9,07 g di magnesio e 9,13 L di cloro. Le moli di magnesio e di cloro sono uguali perché i due prodotti scambiano lo stesso numero di elettroni.

### 5.4 Elettrolisi con anodo solubile

Se l'anodo non è inerte, la specie più facile da ossidare può essere il metallo dell'anodo stesso. Un anodo di rame in una soluzione di solfato di rame si ossida a Cu²⁺ ($+0{,}34$ V) molto prima che si ossidi l'acqua ($+0{,}82$ V a pH 7): l'anodo si consuma, il catodo si ricopre di rame, e la concentrazione di Cu²⁺ in soluzione resta costante. Su questo principio si basano diverse applicazioni.

- **Raffinazione elettrolitica del rame.** L'anodo è rame impuro, il catodo una lamina di rame puro. Le impurezze più facili da ossidare del rame, come zinco e ferro, passano in soluzione e lì restano, perché al catodo si deposita solo il rame. Quelle più nobili, come argento e oro, non si ossidano: cadono sotto l'anodo formando i **fanghi anodici**, da cui si recuperano. Si ottiene rame puro al 99,99 %, necessario per i conduttori elettrici.
- **Galvanostegia** (o elettrodeposizione). L'oggetto da ricoprire fa da catodo in una soluzione di ioni del metallo di rivestimento: così si cromano, nichelano, argentano e dorano oggetti metallici, per proteggerli o per estetica. Spesso l'anodo è fatto dello stesso metallo, che si scioglie e rimpiazza gli ioni depositati.
- **Anodizzazione dell'alluminio.** Qui l'oggetto fa da anodo: l'alluminio si ossida in superficie e lo strato protettivo di ossido diventa molto più spesso di quello naturale (§6.5). Lo strato è poroso e si può colorare.

---

## 6. La corrosione

### 6.1 Una pila in cortocircuito

La **corrosione** è il lento deterioramento di un metallo per reazione con l'ambiente; quando la reazione è rapida, come un metallo che si scioglie in un acido, si parla piuttosto di attacco chimico. La forma più comune è la **corrosione a umido**, che avviene in presenza di acqua e ossigeno ed è un processo elettrochimico:

- processo anodico, l'ossidazione del metallo: **Me → Meⁿ⁺ + n e⁻**
- processo catodico, la riduzione dell'ossigeno sciolto nell'acqua: **O₂(g) + 2 H₂O(l) + 4 e⁻ → 4 OH⁻(aq)**, oppure in ambiente acido la riduzione degli ioni H⁺ a idrogeno.

Le due reazioni avvengono in punti diversi della stessa superficie: zone **anodiche**, dove il metallo si scioglie, e zone **catodiche**, dove l'ossigeno si riduce. Il metallo stesso porta gli elettroni dalle une alle altre, e il velo d'acqua che lo bagna fa da elettrolita. È come una pila con anodo e catodo collegati direttamente, cioè in cortocircuito: la reazione procede senza produrre lavoro utile, e l'energia si disperde come calore. Una superficie che si comporta così si chiama **elettrodo misto**. I sali sciolti nell'acqua, come il sale sparso sulle strade d'inverno o quello dell'acqua di mare, aumentano la conducibilità dell'elettrolita e accelerano molto la corrosione.

### 6.2 La ruggine

Per il ferro il processo anodico è **Fe(s) → Fe²⁺(aq) + 2 e⁻** ($E^\circ = -0{,}45$ V). Gli ioni Fe²⁺ incontrano gli ioni OH⁻ prodotti nelle zone catodiche e precipitano come idrossido di ferro(II), che l'ossigeno ossida ulteriormente a ferro(III):

**Fe²⁺(aq) + 2 OH⁻(aq) → Fe(OH)₂(s)**

**4 Fe(OH)₂(s) + O₂(g) → 2 Fe₂O₃·H₂O(s) + 2 H₂O(l)**

La **ruggine** è una miscela di ossidi di ferro(III) più o meno idratati, che si indica con Fe₂O₃·xH₂O, con $x$ fra 0 e 3. È porosa, friabile e poco aderente: si stacca e lascia scoperto il metallo sottostante, che continua a corrodersi. Per questo un oggetto di ferro può consumarsi completamente: reperti archeologici in ferro rimasti per secoli nel terreno umido arrivano spesso ridotti a frammenti di ruggine.

### 6.3 L'aerazione differenziale

Dove l'ossigeno arriva più facilmente, cioè vicino alla superficie libera dell'acqua, si concentra la reazione catodica. Le zone meno aerate diventano anodiche, ed è lì che il metallo si consuma. Lo mostra bene una goccia d'acqua appoggiata su una lamiera di ferro.

<figure>
<svg viewBox="0 0 440 220" width="440" role="img" aria-label="Corrosione del ferro sotto una goccia d'acqua per aerazione differenziale" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <rect x="20" y="150" width="400" height="36" fill="currentColor" fill-opacity="0.2"/>
    <path d="M 80 150 Q 220 20 360 150" fill="currentColor" fill-opacity="0.06"/>
    <path d="M 200 150 Q 220 162 240 150" fill="currentColor" fill-opacity="0.5"/>
    <line x1="220" y1="146" x2="220" y2="124"/>
    <polyline points="215,131 220,122 225,131"/>
    <line x1="108" y1="96" x2="114" y2="132"/>
    <polyline points="108,126 114,135 118,125"/>
    <line x1="332" y1="96" x2="326" y2="132"/>
    <polyline points="322,125 326,135 332,126"/>
    <line x1="196" y1="168" x2="130" y2="168"/>
    <polyline points="138,163 128,168 138,173"/>
    <line x1="244" y1="168" x2="310" y2="168"/>
    <polyline points="302,163 312,168 302,173"/>
  </g>
  <g fill="currentColor">
    <rect x="150" y="144" width="22" height="6" fill-opacity="0.75"/>
    <rect x="268" y="144" width="22" height="6" fill-opacity="0.75"/>
  </g>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="220" y="114" text-anchor="middle" font-size="11">Fe → Fe²⁺ + 2 e⁻</text>
    <text x="100" y="90" text-anchor="middle">O₂</text>
    <text x="340" y="90" text-anchor="middle">O₂</text>
    <text x="161" y="136" text-anchor="middle" font-size="10">ruggine</text>
    <text x="279" y="136" text-anchor="middle" font-size="10">ruggine</text>
    <text x="220" y="182" text-anchor="middle" font-size="11">ferro</text>
    <text x="150" y="162" text-anchor="middle" font-size="11">e⁻</text>
    <text x="290" y="162" text-anchor="middle" font-size="11">e⁻</text>
    <text x="90" y="204" text-anchor="middle">zona catodica</text>
    <text x="220" y="204" text-anchor="middle">zona anodica</text>
    <text x="350" y="204" text-anchor="middle">zona catodica</text>
  </g>
</svg>
<figcaption>Una goccia d'acqua su una lamiera di ferro. Al bordo, dove arriva più ossigeno, si riduce l'ossigeno: O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻. Al centro, meno aerato, il ferro si ossida e si scava. Gli elettroni passano nel metallo dal centro al bordo, e la ruggine si deposita in un anello intermedio, dove Fe²⁺ incontra gli ioni OH⁻ e l'ossigeno.</figcaption>
</figure>


La **corrosione per aerazione differenziale** spiega perché i danni peggiori compaiono dove non si vedono: nelle fessure, sotto le giunzioni e i rivetti, sotto i depositi di sporco, nella parte interrata di un palo. In strutture come gli aerei, dove la corrosione nascosta fra le lamiere sovrapposte può indebolire parti portanti, le ispezioni periodiche servono proprio a cercarla.

Un caso simile è il contatto fra due metalli diversi in presenza di un elettrolita (**corrosione galvanica**): si forma una vera pila, e il metallo con il potenziale più basso fa da anodo e si corrode più in fretta. Una vite di ferro in una lamiera di rame si consuma, mentre il rame resta intatto.

### 6.4 La protezione dalla corrosione

- **Rivestimenti.** Vernici, smalti, plastiche e oli isolano il metallo da acqua e ossigeno. Funzionano finché sono integri.
- **Protezione catodica con anodo sacrificale.** Si collega elettricamente all'oggetto di ferro un blocco di un metallo più attivo, come zinco o magnesio. Il metallo attivo fa da anodo e si ossida al posto del ferro, che diventa tutto zona catodica. Così si proteggono scafi di navi, tubazioni interrate, serbatoi e strutture in acqua di mare; i blocchi si consumano e vanno sostituiti periodicamente.
- **Protezione catodica a corrente impressa.** Invece del metallo sacrificale, un generatore mantiene la struttura a un potenziale abbastanza negativo da impedirle di ossidarsi.
- **Zincatura.** Il ferro ricoperto di zinco (lamiera zincata) è protetto due volte: lo zinco fa da barriera e, se si graffia, da anodo sacrificale, perché ha un potenziale più basso del ferro ($-0{,}76$ contro $-0{,}45$ V).

!!! warning "Attenzione"
    Non ogni rivestimento metallico protegge allo stesso modo. Lo stagno ($E^\circ = -0{,}14$ V) è più nobile del ferro: la latta, cioè il ferro stagnato, è protetta finché lo strato è intatto, ma dove si graffia il ferro diventa l'anodo della coppia e si corrode **più in fretta** che se fosse nudo. Il rivestimento sacrificale deve essere di un metallo con potenziale più basso di quello da proteggere.

### 6.5 La passivazione

Alcuni metalli, pur avendo potenziali molto negativi, resistono bene alla corrosione: alluminio, cromo e titanio. All'aria si ricoprono di uno strato di ossido sottilissimo, compatto, aderente e impermeabile, che separa il metallo dall'ambiente e riduce la velocità di corrosione a valori trascurabili. Il fenomeno si chiama **passivazione** (vedi anche [Pile e batterie](../chimica/29-pile-e-batterie.md#22-lalluminio-anfotero-e-passivato)).

A differenza della ruggine, lo strato passivo si riforma da solo se viene graffiato. È il segreto degli acciai inossidabili, leghe di ferro con almeno il 10,5 % circa di cromo, il cui ossido protegge l'intera superficie. Il titanio, quasi immune alla corrosione atmosferica, si usa anche come rivestimento esterno di edifici, oltre che per protesi e componenti aeronautici.

### 6.6 L'annerimento dell'argento

L'argento non reagisce con l'ossigeno dell'aria, ma con il tempo si scurisce lo stesso. A causarlo sono i composti dello zolfo presenti in tracce nell'aria, soprattutto l'acido solfidrico, con cui l'argento forma un sottile strato nero di solfuro d'argento:

**4 Ag(s) + 2 H₂S(g) + O₂(g) → 2 Ag₂S(s) + 2 H₂O(l)**

Le leghe d'argento contengono quasi sempre rame, che con lo zolfo forma a sua volta solfuri scuri (Cu₂S e CuS). Lo strato si può togliere senza asportare metallo con un metodo elettrochimico: l'oggetto, immerso in una soluzione calda di bicarbonato a contatto con un foglio di alluminio, forma una pila in cui l'alluminio si ossida e gli ioni argento del solfuro tornano argento metallico.

---

## 7. Riepilogo

| Concetto | In breve |
|---|---|
| Cella elettrolitica | reazione non spontanea forzata da un generatore; anodo (+) ossidazione, catodo (−) riduzione |
| Sale fuso | reagiscono solo i suoi ioni: si ottengono il metallo e il non metallo |
| Soluzione acquosa | compete anche l'acqua: H₂ al posto dei metalli attivi, O₂ al posto degli anioni difficili da ossidare |
| Sovratensione | potenziale in più da applicare, grande per i gas; può cambiare i prodotti |
| Leggi di Faraday | $Q = i \cdot t$; $n = Q/(zF)$; un faraday trasforma un equivalente di ogni sostanza |
| Corrosione a umido | pila in cortocircuito: il metallo si ossida, l'ossigeno si riduce |
| Protezione | rivestimenti, anodo sacrificale, corrente impressa, zincatura, passivazione |

---

## Esercizi

### Prodotti dell'elettrolisi

1. In una cella galvanica l'anodo è il polo negativo; in una cella elettrolitica è il positivo. Eppure in entrambe all'anodo avviene un'ossidazione. Come si spiega?

    ??? question "Soluzione"
        Nella pila l'ossidazione avviene da sola e lascia elettroni sull'anodo, che diventa negativo. Nell'elettrolisi è il generatore a sottrarre elettroni all'anodo, che è collegato al suo polo positivo, e così vi forza l'ossidazione. Il nome dipende dalla reazione, il segno da chi la fa avvenire.

2. Quali prodotti si formano agli elettrodi (inerti) nell'elettrolisi di una soluzione di bromuro di magnesio?

    ??? question "Soluzione"
        Catodo: Mg²⁺ ha $E^\circ = -2{,}37$ V, molto più basso dell'acqua, quindi si riduce l'acqua: **2 H₂O + 2 e⁻ → H₂ + 2 OH⁻**. Anodo: Br⁻ ($+1{,}09$ V) si ossida più facilmente dell'acqua: **2 Br⁻ → Br₂ + 2 e⁻**. Si formano idrogeno e bromo, e la soluzione intorno al catodo diventa basica; si può anche formare un po' di Mg(OH)₂ poco solubile.

3. Quali prodotti si formano nell'elettrolisi di una soluzione diluita di acido solforico?

    ??? question "Soluzione"
        Catodo: **2 H⁺ + 2 e⁻ → H₂**. Anodo: lo ione solfato non si ossida, si ossida l'acqua: **2 H₂O → O₂ + 4 H⁺ + 4 e⁻**. Il bilancio netto è la decomposizione dell'acqua, e l'acido non si consuma: serve solo a far condurre la soluzione.

4. Una soluzione contiene Ag⁺, H⁺, Pb²⁺, Ni²⁺ e Na⁺, tutti 1,00 M. In che ordine si scaricano al catodo all'aumentare della tensione applicata?

    ??? question "Soluzione"
        Per potenziale di riduzione decrescente: Ag⁺ (+0,80 V), poi H⁺ (0,00 V), Pb²⁺ (−0,13 V), Ni²⁺ (−0,26 V). Na⁺ (−2,71 V) non si riduce mai in soluzione acquosa. Per primo si deposita l'argento. Nella pratica la sovratensione dell'idrogeno sul piombo permette di depositare il piombo prima che si sviluppi molto idrogeno.

5. Perché per produrre sodio metallico si elettrolizza il cloruro di sodio fuso e non una sua soluzione?

    ??? question "Soluzione"
        In soluzione al catodo si riduce l'acqua ($-0{,}83$ V) molto prima di Na⁺ ($-2{,}71$ V): si ottiene idrogeno. Anche se si formasse, il sodio reagirebbe subito con l'acqua. Nel sale fuso l'acqua non c'è e Na⁺ è l'unico catione che può ridursi.

6. Nella raffinazione elettrolitica il rame impuro contiene zinco, argento e oro. Dove finisce ciascuna impurezza?

    ??? question "Soluzione"
        Lo zinco si ossida all'anodo insieme al rame (il suo potenziale è più basso) e resta in soluzione come Zn²⁺, perché al catodo non si riduce. Argento e oro, più nobili del rame, non si ossidano: si staccano dall'anodo che si scioglie e finiscono nei fanghi anodici.

### Leggi di Faraday

1. Quanto tempo serve per ottenere 0,500 g di alluminio dall'elettrolisi di ossido di alluminio sciolto in criolite fusa, con anodi di carbonio e una corrente di 1,50 A? Scrivi le reazioni agli elettrodi.

    ??? question "Soluzione"
        Catodo: **Al³⁺ + 3 e⁻ → Al**; anodo: **C + 2 O²⁻ → CO₂ + 4 e⁻** (è il carbonio degli anodi a ossidarsi, e si consuma). Moli di Al: $0{,}500/26{,}98 = 0{,}0185$; moli di elettroni: $3 \times 0{,}0185 = 0{,}0556$; $Q = 0{,}0556 \times 96\,500 = 5{,}37\cdot10^3$ C; $t = Q/i = 3{,}58\cdot10^3$ s, circa 59,6 minuti.

2. In una soluzione di nitrato d'argento, fra due elettrodi d'argento, passa una corrente costante. Dopo 20,0 minuti il catodo è aumentato di 3,020 g. Quanta carica è passata, e con quale corrente? Che cosa succede all'anodo?

    ??? question "Soluzione"
        Moli di Ag: $3{,}020/107{,}87 = 0{,}0280$, uguali alle moli di elettroni ($z = 1$). $Q = 0{,}0280 \times 96\,500 = 2{,}70\cdot10^3$ C; $i = 2{,}70\cdot10^3/1200 = 2{,}25$ A. L'anodo d'argento si ossida (**Ag → Ag⁺ + e⁻**) e perde 3,020 g, quanti ne guadagna il catodo: la concentrazione di Ag⁺ resta costante.

3. Una soluzione diluita di solfato di sodio viene elettrolizzata per 90,0 minuti e al catodo si raccolgono 3,50 L di idrogeno a 25 °C e 1,00 atm. Scrivi le reazioni agli elettrodi e calcola la corrente e il volume di ossigeno nelle stesse condizioni.

    ??? question "Soluzione"
        Catodo: **2 H₂O + 2 e⁻ → H₂ + 2 OH⁻**; anodo: **2 H₂O → O₂ + 4 H⁺ + 4 e⁻**. Moli di H₂: $3{,}50/(0{,}08206 \times 298{,}15) = 0{,}143$; moli di elettroni: 0,286; $Q = 2{,}76\cdot10^4$ C; $i = 2{,}76\cdot10^4/5400 = 5{,}11$ A. L'ossigeno è la metà in moli, quindi in volume: 1,75 L.

4. Quanto tempo serve per depositare tutto il nichel contenuto in 250 mL di una soluzione 0,200 M di nitrato di nichel(II), con una corrente di 1,50 A?

    ??? question "Soluzione"
        Moli di Ni²⁺: $0{,}250 \times 0{,}200 = 0{,}0500$; moli di elettroni: 0,100; $Q = 9650$ C; $t = 9650/1{,}50 = 6{,}43\cdot10^3$ s, circa 1 ora e 47 minuti.

5. Che corrente serve per depositare 1,20 g di cromo all'ora da una soluzione di ioni Cr³⁺?

    ??? question "Soluzione"
        Moli di Cr: $1{,}20/52{,}00 = 0{,}0231$; moli di elettroni: $3 \times 0{,}0231 = 0{,}0692$; $Q = 6{,}68\cdot10^3$ C in 3600 s: $i = 1{,}86$ A.

6. Il cloruro di potassio fuso viene elettrolizzato per 2 ore e 30 minuti con una corrente di 12,0 A. Calcola la massa di potassio prodotta e il volume di cloro a 25 °C e 1,00 atm.

    ??? question "Soluzione"
        $Q = 12{,}0 \times 9000 = 1{,}08\cdot10^5$ C; moli di elettroni: 1,12. Potassio ($z = 1$): $1{,}12 \times 39{,}10 = 43{,}8$ g. Cloro ($z = 2$): 0,560 mol, $V = 0{,}560 \times 0{,}08206 \times 298{,}15 = 13{,}7$ L.

7. Quanta carica serve per produrre 10,0 L di ossigeno (a 25 °C e 1 atm) per elettrolisi dell'acqua? Quanto idrogeno si forma nelle stesse condizioni?

    ??? question "Soluzione"
        Moli di O₂: $10{,}0/(0{,}08206 \times 298{,}15) = 0{,}409$; ogni O₂ richiede 4 elettroni: 1,63 mol; $Q = 1{,}58\cdot10^5$ C. L'idrogeno è il doppio in moli: 20,0 L.

8. Due celle, una con nitrato d'argento e una con solfato di rame(II), sono collegate in serie. Nella prima si depositano 1,079 g di argento. Quanto rame si deposita nella seconda?

    ??? question "Soluzione"
        La carica è la stessa: moli di elettroni $= 1{,}079/107{,}87 = 0{,}0100$. Il rame ne richiede 2 per atomo: 0,00500 mol, cioè $0{,}00500 \times 63{,}55 = 0{,}318$ g. Le masse stanno come le masse equivalenti: 107,87 : 31,78.

### Corrosione

1. Una goccia d'acqua resta a lungo su una lamiera di ferro. Dove si corrode il ferro e dove si forma la ruggine?

    ??? question "Soluzione"
        Al centro, sotto la goccia, arriva meno ossigeno: è la zona anodica, dove il ferro si ossida a Fe²⁺ e si scava una piccola cavità. Al bordo, più aerato, l'ossigeno si riduce a OH⁻. La ruggine si forma in un anello intermedio, dove gli ioni Fe²⁺ incontrano gli OH⁻ e l'ossigeno.

2. Quali di questi metalli possono fare da anodo sacrificale per proteggere un tubo d'acciaio: magnesio, rame, zinco, stagno?

    ??? question "Soluzione"
        Magnesio ($-2{,}37$ V) e zinco ($-0{,}76$ V), che hanno un potenziale più basso del ferro ($-0{,}45$ V). Rame e stagno sono più nobili: accoppiati al ferro ne accelererebbero la corrosione.

3. Perché una lamiera zincata graffiata non arrugginisce, mentre una lamiera stagnata graffiata arrugginisce più in fretta di una lamiera nuda?

    ??? question "Soluzione"
        Nel graffio si forma una pila fra il ferro e il metallo di rivestimento. Lo zinco ha il potenziale più basso, fa da anodo e si consuma al posto del ferro. Lo stagno è più nobile: l'anodo diventa il ferro, che si corrode concentrando la reazione sulla piccola superficie scoperta.

4. Un anodo sacrificale di zinco da 5,00 kg protegge lo scafo di una nave e si consuma erogando una corrente media di 0,150 A. Quanto dura?

    ??? question "Soluzione"
        Moli di Zn: $5000/65{,}38 = 76{,}5$; moli di elettroni: 153; $Q = 153 \times 96\,500 = 1{,}48\cdot10^7$ C; $t = 1{,}48\cdot10^7/0{,}150 = 9{,}84\cdot10^7$ s, circa 3,1 anni.

5. Perché l'alluminio, che ha un potenziale molto più negativo del ferro, in pratica si corrode molto meno?

    ??? question "Soluzione"
        Perché si passiva: lo strato di Al₂O₃ che si forma all'aria è sottile, compatto e aderente, e si riforma se graffiato. La ruggine del ferro invece è porosa e si stacca, quindi non protegge. Il potenziale dice se la corrosione può avvenire, non quanto è veloce.

---

!!! note "Vedi anche"
    - [Celle galvaniche](../chimica/28-celle-galvaniche.md) — f.e.m., potenziali standard ed equazione di Nernst.
    - [Pile e batterie](../chimica/29-pile-e-batterie.md) — le celle secondarie, che si ricaricano per elettrolisi, e la cella a combustibile.
    - [Reazioni redox](../chimica/04-reazioni-redox.md) — il bilanciamento delle semireazioni.
