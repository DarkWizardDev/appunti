# Celle galvaniche

Una reazione redox spontanea libera energia. Se ossidante e riducente si toccano, quell'energia diventa calore; se invece li si tiene separati e si costringono gli elettroni a passare in un filo, diventa lavoro elettrico. È il principio delle pile. Questo capitolo spiega come è fatta una cella galvanica, come si misura e si calcola la sua forza elettromotrice, come questa è legata all'energia libera e alla costante di equilibrio, e come cambia con le concentrazioni secondo l'equazione di Nernst.

!!! note "Prerequisiti"
    - [Reazioni redox](../chimica/04-reazioni-redox.md): numero di ossidazione, ossidazione e riduzione, bilanciamento.
    - [Termodinamica chimica](../chimica/22-termodinamica-chimica.md#10-lenergia-libera-di-gibbs): l'energia libera di Gibbs.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#6-il-quoziente-di-reazione-e-lenergia-libera): il quoziente di reazione e la relazione fra ΔG° e K.

---

## 1. Che cos'è l'elettrochimica

L'**elettrochimica** studia le reazioni in cui particelle cariche, elettroni o ioni, attraversano l'interfaccia fra un conduttore metallico, l'**elettrodo**, e una soluzione che conduce, l'**elettrolita**. Le trasformazioni fra energia chimica ed energia elettrica vanno in due versi:

| Verso | Dispositivo | Che cosa fa | Esempi |
|---|---|---|---|
| Energia chimica → energia elettrica | Cella galvanica (o voltaica) | Una reazione redox spontanea produce corrente | Pile, batterie, celle a combustibile; la corrosione; la misura del pH |
| Energia elettrica → energia chimica | Cella elettrolitica | La corrente forza una reazione non spontanea | Elettrolisi dell'acqua, dei sali fusi, delle soluzioni; ricarica delle batterie |

Il termine «galvanico» ricorda Luigi Galvani (1737-1798), che studiò gli effetti elettrici sui muscoli delle rane. Questo capitolo e il successivo riguardano le celle galvaniche; le celle elettrolitiche e la corrosione sono in [Elettrolisi](../chimica/30-elettrolisi.md).

### 1.1 Ossidanti e riducenti

Tutto poggia sulle reazioni redox (vedi [Reazioni redox](../chimica/04-reazioni-redox.md)). L'**ossidazione** è la perdita di elettroni, con aumento del numero di ossidazione; la **riduzione** è l'acquisto di elettroni, con diminuzione del numero di ossidazione. Le due avvengono sempre insieme.

- L'**ossidante** è la specie che toglie elettroni a un'altra, e così facendo si riduce.
- Il **riducente** è la specie che cede elettroni a un'altra, e così facendo si ossida.

Se si immerge una lamina di zinco in una soluzione azzurra di solfato di rame, la lamina si ricopre di uno strato rossiccio di rame e il colore azzurro sbiadisce:

**Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s)**

Lo zinco passa da 0 a +2: si ossida ed è il riducente. Lo ione rame passa da +2 a 0: si riduce ed è l'ossidante.

## 2. Dalla reazione alla cella

### 2.1 La semicella

Una lamina di metallo immersa in una soluzione dei suoi ioni forma una **semicella** (o semielemento). Alcuni atomi della superficie passano in soluzione come ioni, lasciando sulla lamina i loro elettroni; altri ioni si depositano sulla lamina. Si stabilisce un equilibrio:

**Zn(s) ⇌ Zn²⁺(aq) + 2 e⁻**

Gli elettroni restano nel metallo e gli ioni vanno in soluzione: ai due lati dell'interfaccia si accumulano cariche opposte, e fra metallo e soluzione si crea una differenza di potenziale, il **potenziale di elettrodo**. Dipende dal metallo, perché ogni metallo ha una tendenza diversa a passare in soluzione, e dalla concentrazione dei suoi ioni. Da solo non si può misurare: si misurano solo differenze fra due elettrodi (§6.2).

Se si collegano con un filo due semicelle separate, zinco in una soluzione di Zn(NO₃)₂ e rame in una di Cu(NO₃)₂, non succede quasi nulla. Appena qualche elettrone passa dallo zinco al rame, nella soluzione dello zinco resta un eccesso di carica positiva (ioni Zn²⁺ in più) e in quella del rame un eccesso di carica negativa (ioni NO₃⁻ rimasti senza il loro Cu²⁺). Questo accumulo di cariche blocca subito il processo. Manca un collegamento fra le due soluzioni.

### 2.2 La cementazione: la reazione senza la pila

Quando invece il metallo è immerso direttamente nella soluzione degli ioni dell'altro, come nell'esempio dello zinco nel solfato di rame, la reazione avviene da sola. Lo stesso succede con un filo di rame in una soluzione di nitrato d'argento: in poche ore il filo si copre di cristalli d'argento ramificati, l'«albero d'argento», e la soluzione diventa azzurra per gli ioni Cu²⁺ che passano in soluzione:

**Cu(s) + 2 Ag⁺(aq) → Cu²⁺(aq) + 2 Ag(s)**

Il metallo più **nobile**, cioè quello con minore tendenza a ossidarsi, si deposita («cementa») sulla superficie di quello meno nobile, che si scioglie. È la **cementazione**. La reazione avviene in un verso e non nell'altro: un filo d'argento in una soluzione di ioni rame resta com'è.

Nella cementazione gli elettroni passano direttamente da un atomo all'altro, nel punto di contatto, e l'energia liberata si disperde tutta come calore. Per ricavarne lavoro elettrico bisogna separare fisicamente l'ossidazione dalla riduzione e far passare gli elettroni da un filo: è l'idea della pila.

### 2.3 La cella galvanica

In una **cella galvanica** l'energia di una reazione redox spontanea si trasforma per la maggior parte in energia elettrica e solo in piccola parte in calore. Le caratteristiche che la definiscono sono tre:

1. le due semireazioni avvengono in zone diverse della cella;
2. gli elettroni passano da una zona all'altra attraverso un conduttore esterno, il filo;
3. il circuito è chiuso da un elettrolita, che permette agli ioni di spostarsi fra le due soluzioni.

<figure>
<svg viewBox="0 0 460 300" width="460" role="img" aria-label="Schema della pila Daniell con ponte salino" style="max-width:100%;height:auto">
  <g fill="currentColor" fill-opacity="0.10" stroke="none">
    <rect x="41" y="150" width="138" height="109"/>
    <rect x="281" y="150" width="138" height="109"/>
  </g>
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <path d="M 40 120 L 40 260 L 180 260 L 180 120"/>
    <path d="M 280 120 L 280 260 L 420 260 L 420 120"/>
    <path d="M 140 195 L 140 85 L 320 85 L 320 195"/>
    <path d="M 160 195 L 160 105 L 300 105 L 300 195"/>
    <line x1="140" y1="195" x2="160" y2="195"/>
    <line x1="300" y1="195" x2="320" y2="195"/>
    <path d="M 88 70 L 88 35 L 216 35"/>
    <path d="M 244 35 L 372 35 L 372 70"/>
    <circle cx="230" cy="35" r="14"/>
    <polyline points="150,22 162,22"/>
    <polyline points="157,18 163,22 157,26"/>
    <polyline points="300,22 312,22"/>
    <polyline points="307,18 313,22 307,26"/>
  </g>
  <rect x="80" y="70" width="16" height="160" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/>
  <rect x="364" y="70" width="16" height="160" fill="currentColor" fill-opacity="0.20" stroke="currentColor" stroke-width="1.2"/>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="230" y="40" text-anchor="middle">V</text>
    <text x="124" y="26" text-anchor="middle">e⁻</text>
    <text x="336" y="26" text-anchor="middle">e⁻</text>
    <text x="230" y="78" text-anchor="middle">ponte salino (KNO₃)</text>
    <text x="58" y="112">Zn</text>
    <text x="388" y="112">Cu</text>
    <text x="104" y="240">Zn²⁺(aq)</text>
    <text x="356" y="240" text-anchor="end">Cu²⁺(aq)</text>
    <g font-size="11">
      <text x="230" y="130" text-anchor="middle">← anioni</text>
      <text x="230" y="150" text-anchor="middle">cationi →</text>
      <text x="110" y="280" text-anchor="middle">anodo (−): Zn → Zn²⁺ + 2 e⁻</text>
      <text x="350" y="280" text-anchor="middle">catodo (+): Cu²⁺ + 2 e⁻ → Cu</text>
    </g>
  </g>
</svg>
<figcaption>La pila Daniell. Gli elettroni percorrono il filo dallo zinco (anodo) al rame (catodo); nel ponte salino gli anioni migrano verso l'anodo e i cationi verso il catodo, e le due soluzioni restano neutre.</figcaption>
</figure>

| Elettrodo | Che cosa vi avviene | Nella pila zinco-rame |
|---|---|---|
| **Anodo** | l'ossidazione | Zinco, polo negativo: **Zn(s) → Zn²⁺(aq) + 2 e⁻**. Un atomo dell'elettrodo cede elettroni ed entra in soluzione come ione |
| **Catodo** | la riduzione | Rame, polo positivo: **Cu²⁺(aq) + 2 e⁻ → Cu(s)**. Uno ione urta l'elettrodo, acquista elettroni e si deposita come metallo |
| **Ponte salino** (o setto poroso) | chiude il circuito | Lascia passare gli ioni e mantiene neutre le due soluzioni |

!!! tip "Da ricordare"
    **Anodo = ossidazione. Catodo = riduzione.** Vale per qualunque cella. In una pila l'anodo è il polo negativo e il catodo il polo positivo; nel filo gli elettroni vanno dall'anodo al catodo.

Il **ponte salino** è di solito un tubo a U pieno di un gel che contiene un sale inerte, come KNO₃ o KCl. Mentre la pila lavora, nel comparto dell'anodo compaiono cariche positive (gli ioni Zn²⁺ prodotti) e in quello del catodo ne spariscono (gli ioni Cu²⁺ consumati). Gli anioni del ponte migrano verso l'anodo e i cationi verso il catodo, e le due soluzioni restano neutre. Senza ponte la corrente si fermerebbe subito, come nel caso del §2.1. Al posto del ponte si può usare un setto poroso fra le due soluzioni.

!!! warning "Attenzione"
    I segni dei poli valgono per le pile. In una cella elettrolitica l'anodo è il polo **positivo**, ma resta l'elettrodo dove avviene l'ossidazione. Conviene ricordare la definizione (anodo = ossidazione), non il segno.

### 2.4 Conduttori di prima e di seconda specie

| Conduttore | Chi trasporta la carica | Nella cella |
|---|---|---|
| Di prima specie | gli elettroni | gli elettrodi metallici e il filo esterno |
| Di seconda specie | gli ioni: cationi in un verso, anioni nell'altro | le soluzioni e il ponte salino |

!!! warning "Attenzione"
    In una soluzione elettrolitica non circolano elettroni liberi: la carica è portata solo dagli ioni, positivi e negativi. Gli elettroni compaiono e scompaiono soltanto sulla superficie degli elettrodi, dove avvengono le semireazioni. Le ragioni per cui un materiale conduce, elettroni liberi o ioni liberi di muoversi, sono le stesse viste per i [solidi](../chimica/14-legame-metallico-e-solidi.md).

### 2.5 La pila di Volta e la pila Daniell

La **pila di Volta**, costruita da Alessandro Volta intorno al 1800, fu il primo generatore di corrente continua: una colonna di dischi di zinco e di rame alternati, separati da dischi di cartone imbevuti di acqua salata o acidulata. Al disco di rame non si riducevano ioni rame, che nella soluzione non c'erano, ma gli ioni H⁺ della soluzione, che diventavano idrogeno. Le bollicine di idrogeno ricoprivano il rame e la tensione calava rapidamente.

La **pila Daniell**, ideata da John Frederic Daniell nel 1836, è la cella zinco-rame vista finora: zinco in una soluzione di ioni Zn²⁺, rame in una soluzione di ioni Cu²⁺, con le due soluzioni separate. Al catodo si deposita rame, che non disturba l'elettrodo, e la tensione resta stabile: per decenni fu la pila delle reti telegrafiche.

- Anodo (−), ossidazione: **Zn(s) → Zn²⁺(aq) + 2 e⁻**
- Catodo (+), riduzione: **Cu²⁺(aq) + 2 e⁻ → Cu(s)**
- Reazione complessiva: **Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s)**

A circuito aperto ciascuna semicella è in equilibrio e le semireazioni si scrivono con la doppia freccia. Quando si chiude il circuito gli elettroni possono scorrere: le semireazioni procedono in un verso solo, l'ossidazione sullo zinco e la riduzione sul rame.

### 2.6 La notazione convenzionale

Una cella si descrive con una riga di simboli:

**Zn(s) | Zn²⁺(aq, 1 M) || Cu²⁺(aq, 1 M) | Cu(s)**

| Simbolo | Significato |
|---|---|
| A sinistra | l'anodo, con la sua soluzione |
| A destra | il catodo, con la sua soluzione |
| Barra singola \| | un'interfaccia fra due fasi, per esempio metallo e soluzione |
| Barra doppia \|\| | il ponte salino |
| Fra parentesi | lo stato fisico e la concentrazione (o la pressione) |

La riga segue il percorso della carica: lo zinco si ossida, i suoi ioni vanno in soluzione, si attraversa il ponte, gli ioni rame si riducono sul rame. Quando nessuna delle due forme della coppia è un metallo solido, per esempio per l'idrogeno gassoso o per la coppia Fe³⁺/Fe²⁺, si usa un **elettrodo inerte** di platino o di grafite, che fa solo da supporto e da conduttore: **Pt | H₂(g) | H⁺(aq)**, **Pt | Fe³⁺(aq), Fe²⁺(aq)**. La virgola separa specie che stanno nella stessa fase.

## 3. La forza elettromotrice

### 3.1 La f.e.m. di una cella

La differenza di potenziale fra i due elettrodi è la **forza elettromotrice** (f.e.m.) della cella. Si misura in **volt**: 1 V = 1 J/C, un joule di energia per ogni coulomb di carica che attraversa il circuito. Per la pila Daniell in condizioni standard vale 1,10 V. La si calcola dai potenziali dei due elettrodi:

$$E_{cella} = E_{catodo} - E_{anodo}$$

dove **entrambi** sono potenziali di riduzione (§5). La f.e.m. è la differenza di potenziale a circuito aperto, misurata senza far passare una corrente apprezzabile. Quando la pila eroga corrente, la tensione ai suoi capi è un po' più bassa.

### 3.2 Il lavoro elettrico e il faraday

Spostare una carica $Q$ attraverso una differenza di potenziale $\Delta V$ richiede un lavoro $W = Q \cdot \Delta V$, con $Q = i \cdot t$ (coulomb = ampere × secondo). Quando la cella fa da pila cede lavoro all'ambiente, e nella convenzione dei segni della termodinamica il lavoro si scrive negativo.

Per passare dalle cariche alle moli serve la **costante di Faraday**, la carica di una mole di elettroni:

$$F = N_A \cdot e = 6{,}022\cdot10^{23}\ \text{mol}^{-1} \times 1{,}602\cdot10^{-19}\ \text{C} = 96\,485\ \text{C/mol} \approx 96\,500\ \text{C/mol}$$

Se nella reazione bilanciata passano $n$ moli di elettroni, la carica è $Q = nF$ e il lavoro elettrico massimo è:

$$W_{max} = -nFE$$

Per la pila Daniell, con $n = 2$: $W_{max} = -2 \times 96\,500 \times 1{,}10 = -2{,}12\cdot10^5$ J, cioè −212 kJ per mole di zinco che reagisce con una mole di ioni Cu²⁺.

!!! info "Approfondimento"
    Il faraday è il ponte fra elettricità e stechiometria. Una corrente di 1 A per un'ora trasporta 3600 C, cioè $3600/96\,500 = 0{,}0373$ mol di elettroni. Una batteria da 2000 mAh, come quella di un telefono, ne può far passare 0,075 mol in tutto.

### 3.3 F.e.m., energia libera e costante di equilibrio

A temperatura e pressione costanti, la variazione di energia libera di un processo è uguale al massimo lavoro diverso da quello di espansione che se ne può ricavare (vedi [Termodinamica chimica](../chimica/22-termodinamica-chimica.md#104-energia-libera-equilibrio-e-pile)). Il lavoro elettrico è proprio di questo tipo, quindi:

$$\Delta G = -nFE \qquad\qquad \Delta G^\circ = -nFE^\circ$$

La seconda vale con reagenti e prodotti nei loro stati standard. Poiché $\Delta G^\circ = -RT\ln K$ (vedi [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#62-il-legame-con-lenergia-libera)):

$$E^\circ = \frac{RT}{nF}\ln K \qquad\text{a 25 °C:}\qquad \log K = \frac{n\,E^\circ}{0{,}0592\ \text{V}}$$

| $E^\circ$ | $\Delta G^\circ$ | $K$ | La reazione, in condizioni standard |
|---|---|---|---|
| > 0 | < 0 | > 1 | è spontanea nel verso scritto |
| = 0 | = 0 | = 1 | è all'equilibrio |
| < 0 | > 0 | < 1 | è spontanea nel verso opposto |

Per la pila Daniell: $\log K = 2 \times 1{,}10/0{,}0592 = 37{,}2$, quindi $K \approx 10^{37}$. Bastano 1,10 V perché la reazione sia completa a tutti gli effetti: all'equilibrio di ioni Cu²⁺ non ne resta praticamente nessuno.

!!! tip "Da ricordare"
    La f.e.m. misura la tendenza di una reazione redox ad avvenire, come ΔG. Differenze di potenziale di pochi decimi di volt corrispondono già a costanti di equilibrio enormi.

### 3.4 Le condizioni standard

Per confrontare celle diverse e costruire tabelle ci si riferisce a condizioni fissate. La **f.e.m. standard** $E^\circ$ è quella misurata con:

- concentrazione di tutti i soluti pari a 1 M;
- pressione parziale di tutti i gas pari a 1 atm;
- temperatura di 25 °C, metalli e solidi puri.

## 4. I potenziali standard di riduzione

### 4.1 Una scala con uno zero convenzionale

Il potenziale di un singolo elettrodo non si può misurare: un voltmetro ha due puntali e misura sempre una differenza fra due elettrodi. Per assegnare un valore a ciascuno si sceglie un elettrodo di riferimento, gli si attribuisce per convenzione il valore zero e si misurano tutti gli altri rispetto a quello.

!!! tip "Da ricordare"
    L'**elettrodo standard a idrogeno** (SHE, o elettrodo normale a idrogeno, NHE) è una lamina di platino ricoperta di platino finemente suddiviso, immersa in una soluzione 1 M di ioni H⁺, nella quale gorgoglia idrogeno gassoso a 1 atm, a 25 °C. La sua semireazione, **2 H⁺(aq) + 2 e⁻ → H₂(g)**, ha per convenzione $E^\circ = 0{,}00$ V.

Si costruisce una cella con l'elettrodo a idrogeno da una parte e la semicella da studiare, in condizioni standard, dall'altra. La f.e.m. letta sul voltmetro è il potenziale standard cercato, con il segno che dipende da quale dei due elettrodi fa da catodo.

| Coppia | Che cosa succede | Cella | $E^\circ$ |
|---|---|---|---|
| Cu²⁺/Cu | il rame fa da catodo: Cu²⁺ si riduce, H₂ si ossida | **Pt \| H₂(g) \| H⁺ \|\| Cu²⁺ \| Cu(s)** | +0,34 V |
| Zn²⁺/Zn | lo zinco fa da anodo: Zn si ossida, H⁺ si riduce | **Zn(s) \| Zn²⁺ \|\| H⁺ \| H₂(g) \| Pt** | −0,76 V |

Per convenzione si tabulano i **potenziali di riduzione**: tutte le semireazioni sono scritte come riduzioni. Un potenziale positivo vuol dire che la specie si riduce più facilmente di H⁺, uno negativo che si riduce più difficilmente. Il potenziale della semireazione scritta al contrario, come ossidazione, ha lo stesso valore e segno opposto.

### 4.2 La serie elettrochimica

| Semireazione di riduzione | $E^\circ$ (V) |
|---|---|
| F₂(g) + 2 e⁻ → 2 F⁻(aq) | +2,87 |
| H₂O₂(aq) + 2 H⁺(aq) + 2 e⁻ → 2 H₂O(l) | +1,78 |
| MnO₄⁻(aq) + 8 H⁺(aq) + 5 e⁻ → Mn²⁺(aq) + 4 H₂O(l) | +1,51 |
| Au³⁺(aq) + 3 e⁻ → Au(s) | +1,50 |
| Cl₂(g) + 2 e⁻ → 2 Cl⁻(aq) | +1,36 |
| Cr₂O₇²⁻(aq) + 14 H⁺(aq) + 6 e⁻ → 2 Cr³⁺(aq) + 7 H₂O(l) | +1,33 |
| O₂(g) + 4 H⁺(aq) + 4 e⁻ → 2 H₂O(l) | +1,23 |
| Br₂(l) + 2 e⁻ → 2 Br⁻(aq) | +1,09 |
| NO₃⁻(aq) + 4 H⁺(aq) + 3 e⁻ → NO(g) + 2 H₂O(l) | +0,96 |
| Ag⁺(aq) + e⁻ → Ag(s) | +0,80 |
| Fe³⁺(aq) + e⁻ → Fe²⁺(aq) | +0,77 |
| O₂(g) + 2 H⁺(aq) + 2 e⁻ → H₂O₂(aq) | +0,70 |
| I₂(s) + 2 e⁻ → 2 I⁻(aq) | +0,54 |
| O₂(g) + 2 H₂O(l) + 4 e⁻ → 4 OH⁻(aq) | +0,40 |
| Cu²⁺(aq) + 2 e⁻ → Cu(s) | +0,34 |
| Sn⁴⁺(aq) + 2 e⁻ → Sn²⁺(aq) | +0,15 |
| 2 H⁺(aq) + 2 e⁻ → H₂(g) | 0,00 |
| Pb²⁺(aq) + 2 e⁻ → Pb(s) | −0,13 |
| Sn²⁺(aq) + 2 e⁻ → Sn(s) | −0,14 |
| Ni²⁺(aq) + 2 e⁻ → Ni(s) | −0,26 |
| Cd²⁺(aq) + 2 e⁻ → Cd(s) | −0,40 |
| Fe²⁺(aq) + 2 e⁻ → Fe(s) | −0,45 |
| Cr³⁺(aq) + 3 e⁻ → Cr(s) | −0,74 |
| Zn²⁺(aq) + 2 e⁻ → Zn(s) | −0,76 |
| 2 H₂O(l) + 2 e⁻ → H₂(g) + 2 OH⁻(aq) | −0,83 |
| Al³⁺(aq) + 3 e⁻ → Al(s) | −1,66 |
| Mg²⁺(aq) + 2 e⁻ → Mg(s) | −2,37 |
| Na⁺(aq) + e⁻ → Na(s) | −2,71 |
| Li⁺(aq) + e⁻ → Li(s) | −3,04 |

Come si legge:

- più $E^\circ$ è positivo, più la forma ossidata tende a ridursi: è un **ossidante** forte;
- più $E^\circ$ è negativo, più la forma ridotta tende a ossidarsi: è un **riducente** forte.

!!! tip "Da ricordare"
    I migliori ossidanti sono le forme ossidate delle coppie in cima alla serie: F₂, H₂O₂, MnO₄⁻, Cl₂. I migliori riducenti sono le forme ridotte delle coppie in fondo: Li, Na, Mg, Al. Bisogna guardare la forma giusta: il riducente è il litio metallico, non lo ione Li⁺; l'ossidante è il fluoro F₂, non lo ione F⁻.

<figure>
<svg viewBox="0 0 440 320" width="440" role="img" aria-label="Scala dei potenziali standard di riduzione" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="200" y1="22.0" x2="200" y2="290.1"/>
    <line x1="194" y1="33.4" x2="206" y2="33.4"/>
    <line x1="194" y1="96.8" x2="206" y2="96.8"/>
    <line x1="194" y1="120.3" x2="206" y2="120.3"/>
    <line x1="194" y1="139.6" x2="206" y2="139.6"/>
    <line x1="194" y1="153.9" x2="206" y2="153.9"/>
    <line x1="194" y1="172.8" x2="206" y2="172.8"/>
    <line x1="194" y1="185.8" x2="206" y2="185.8"/>
    <line x1="194" y1="223.6" x2="206" y2="223.6"/>
    <line x1="194" y1="267.7" x2="206" y2="267.7"/>
    <line x1="194" y1="281.6" x2="206" y2="281.6"/>
    <line x1="300" y1="142.6" x2="300" y2="182.8" stroke-width="1.2"/>
    <polyline stroke-width="1.2" points="296,148.6 300,140.6 304,148.6"/>
    <polyline stroke-width="1.2" points="296,176.8 300,184.8 304,176.8"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="264,139.6 300,139.6"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="264,185.8 300,185.8"/>
  </g>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="188" y="37.4" text-anchor="end">F₂ / F⁻</text>
    <text x="212" y="37.4">+2,87 V</text>
    <text x="188" y="100.8" text-anchor="end">Cl₂ / Cl⁻</text>
    <text x="212" y="100.8">+1,36 V</text>
    <text x="188" y="124.3" text-anchor="end">Ag⁺ / Ag</text>
    <text x="212" y="124.3">+0,80 V</text>
    <text x="188" y="143.6" text-anchor="end">Cu²⁺ / Cu</text>
    <text x="212" y="143.6">+0,34 V</text>
    <text x="188" y="157.9" text-anchor="end">H⁺ / H₂</text>
    <text x="212" y="157.9">0,00 V</text>
    <text x="188" y="176.8" text-anchor="end">Fe²⁺ / Fe</text>
    <text x="212" y="176.8">−0,45 V</text>
    <text x="188" y="189.8" text-anchor="end">Zn²⁺ / Zn</text>
    <text x="212" y="189.8">−0,76 V</text>
    <text x="188" y="227.6" text-anchor="end">Al³⁺ / Al</text>
    <text x="212" y="227.6">−1,66 V</text>
    <text x="188" y="271.7" text-anchor="end">Na⁺ / Na</text>
    <text x="212" y="271.7">−2,71 V</text>
    <text x="188" y="285.6" text-anchor="end">Li⁺ / Li</text>
    <text x="212" y="285.6">−3,04 V</text>
    <text x="308" y="166.7">1,10 V</text>
    <text x="308" y="182.7" font-size="11">pila Daniell</text>
    <text x="20" y="16" font-size="11">ossidanti più forti ↑</text>
    <text x="20" y="304.1" font-size="11">riducenti più forti ↓</text>
  </g>
</svg>
<figcaption>Alcune coppie della serie elettrochimica su una scala di potenziali standard di riduzione. La distanza fra due coppie è la f.e.m. standard della pila che se ne ricava: fra rame e zinco, 1,10 V.</figcaption>
</figure>

### 4.3 Il potenziale non si moltiplica

Quando si inverte una semireazione il potenziale cambia segno; quando la si moltiplica per un numero, il potenziale **non cambia**:

| Semireazione | $E^\circ$ |
|---|---|
| **Al³⁺(aq) + 3 e⁻ → Al(s)** | −1,66 V |
| **Al(s) → Al³⁺(aq) + 3 e⁻** (invertita) | +1,66 V |
| **2 Al³⁺(aq) + 6 e⁻ → 2 Al(s)** (raddoppiata) | −1,66 V |

Il potenziale è un'energia per unità di carica: raddoppiando la reazione raddoppiano sia l'energia sia la carica trasferita, e il rapporto resta lo stesso. A raddoppiare è $\Delta G^\circ = -nFE^\circ$, perché raddoppia $n$.

!!! warning "Attenzione"
    È l'errore più frequente negli esercizi: moltiplicare $E^\circ$ per i coefficienti usati per pareggiare gli elettroni. I potenziali si prendono dalla tabella così come sono.

## 5. Calcolare la f.e.m. di una cella

Con la tabella si calcola la f.e.m. standard di tutte le celle che si possono costruire con due delle sue coppie:

$$E^\circ_{cella} = E^\circ_{catodo} - E^\circ_{anodo}$$

con entrambi i valori presi come potenziali di riduzione. Una cella galvanica ha sempre f.e.m. positiva: la reazione di cella è spontanea. Per la pila Daniell, $E^\circ = +0{,}34 - (-0{,}76) = 1{,}10$ V.

!!! tip "Da ricordare"
    La procedura in quattro passi:

    1. si cercano in tabella i due potenziali di riduzione;
    2. la coppia con il potenziale maggiore fa da catodo e si riduce, l'altra fa da anodo e si ossida;
    3. si sottrae, $E^\circ_{catodo} - E^\circ_{anodo}$, senza moltiplicare per i coefficienti;
    4. si pareggiano gli elettroni solo per scrivere la reazione complessiva e per conoscere $n$.

### Esempio svolto

**Testo.** Una cella è formata da un elettrodo standard di nichel e da uno standard di argento. Scrivere le semireazioni, la reazione complessiva e la notazione; calcolare $E^\circ$, $\Delta G^\circ$ e $K$ a 25 °C.

**Svolgimento.** $E^\circ(\text{Ag}^+/\text{Ag}) = +0{,}80$ V è maggiore di $E^\circ(\text{Ni}^{2+}/\text{Ni}) = -0{,}26$ V: l'argento è il catodo, il nichel l'anodo.

- Anodo (−): **Ni(s) → Ni²⁺(aq) + 2 e⁻**
- Catodo (+): **Ag⁺(aq) + e⁻ → Ag(s)**, da moltiplicare per 2 per pareggiare gli elettroni
- Complessiva: **Ni(s) + 2 Ag⁺(aq) → Ni²⁺(aq) + 2 Ag(s)**, con $n = 2$

Notazione: **Ni(s) | Ni²⁺(aq, 1 M) || Ag⁺(aq, 1 M) | Ag(s)**.

$$E^\circ = +0{,}80 - (-0{,}26) = 1{,}06\ \text{V}$$

$$\Delta G^\circ = -nFE^\circ = -2 \times 96\,500 \times 1{,}06 = -2{,}05\cdot10^5\ \text{J} \qquad \log K = \frac{2 \times 1{,}06}{0{,}0592} = 35{,}8$$

**Risultato.** $E^\circ = 1{,}06$ V; $\Delta G^\circ = -205$ kJ; $K \approx 6\cdot10^{35}$. Il potenziale dell'argento è usato così com'è, anche se la sua semireazione è stata moltiplicata per 2.

!!! warning "Attenzione"
    C'è un secondo modo di fare il conto: si cambia segno al potenziale dell'anodo, che diventa un potenziale di ossidazione, e si **somma**: $E^\circ = E^\circ_{rid}(\text{catodo}) + E^\circ_{oss}(\text{anodo}) = 0{,}80 + 0{,}26$. I due metodi sono equivalenti. L'errore è mescolarli, cambiando segno all'anodo **e** poi sottraendo.

## 6. Gli elettrodi di riferimento

L'elettrodo a idrogeno è il riferimento di principio, ma è scomodo: serve idrogeno gassoso e il platino si «avvelena» facilmente. In laboratorio si usano elettrodi con un potenziale noto e stabile:

| Elettrodo | Semireazione | Soluzione | $E$ rispetto all'SHE |
|---|---|---|---|
| A calomelano saturo (SCE) | **Hg₂Cl₂(s) + 2 e⁻ ⇌ 2 Hg(l) + 2 Cl⁻(aq)** | KCl satura | +0,241 V |
| Argento/cloruro d'argento | **AgCl(s) + e⁻ ⇌ Ag(s) + Cl⁻(aq)** | Cl⁻ 1,0 M | +0,22 V |

In entrambi un metallo è a contatto con un suo sale poco solubile e con una soluzione a concentrazione fissa di cloruro: la concentrazione dello ione metallico è bloccata dal prodotto di solubilità (vedi [Solubilità e Kps](../chimica/25-solubilita-e-kps.md)), e con essa il potenziale. «Calomelano» è il nome tradizionale del cloruro di mercurio(I), Hg₂Cl₂.

Un potenziale misurato rispetto a uno di questi elettrodi si riporta alla scala dell'idrogeno sommando il potenziale del riferimento: $E(\text{vs SHE}) = E(\text{vs SCE}) + 0{,}241$ V. Un elettrodo che misura −0,450 V rispetto al calomelano ha −0,209 V rispetto all'idrogeno.

## 7. L'equazione di Nernst

### 7.1 Quando le condizioni non sono standard

Il potenziale di un elettrodo dipende dalle concentrazioni delle specie che partecipano alla semireazione. Per una semireazione generica **Ox + n e⁻ ⇌ Red**, e allo stesso modo per una reazione di cella, vale l'**equazione di Nernst** (Walther Nernst, 1864-1941):

$$E = E^\circ - \frac{RT}{nF}\ln Q \qquad\text{a 25 °C:}\qquad E = E^\circ - \frac{0{,}0592}{n}\log Q$$

| Simbolo | Significato |
|---|---|
| $E$ | potenziale dell'elettrodo, o f.e.m. della cella, nelle condizioni effettive |
| $E^\circ$ | potenziale (o f.e.m.) standard |
| $R$ | costante dei gas, 8,314 J/(mol·K) |
| $T$ | temperatura assoluta |
| $n$ | numero di elettroni scambiati |
| $F$ | costante di Faraday, 96 485 C/mol |
| $Q$ | quoziente di reazione, con le concentrazioni del momento |

Il numero 0,0592 viene dal passaggio dal logaritmo naturale a quello decimale: $RT\ln 10/F = 8{,}314 \times 298{,}15 \times 2{,}303/96\,485 = 0{,}0592$ V a 25 °C. A un'altra temperatura cambia, e si usa la forma generale.

Nel quoziente $Q$ valgono le stesse regole della costante di equilibrio: i solidi e i liquidi puri non compaiono, i soluti entrano con la concentrazione molare, i gas con la pressione parziale in atmosfere.

### 7.2 Nernst per un elettrodo

Per un elettrodo metallico, scritto come riduzione, il metallo solido ha attività 1:

**Cu²⁺(aq) + 2 e⁻ ⇌ Cu(s)** $\qquad E = 0{,}34 - \dfrac{0{,}0592}{2}\log\dfrac{1}{[\text{Cu}^{2+}]}$

Diluendo gli ioni di un metallo, il potenziale del suo elettrodo si abbassa di $0{,}0592/n$ volt per ogni fattore dieci: 29,6 mV per uno ione con carica 2+.

### 7.3 Nernst per una cella

Per la pila Daniell, con $n = 2$:

$$E = 1{,}10 - \frac{0{,}0592}{2}\log\frac{[\text{Zn}^{2+}]}{[\text{Cu}^{2+}]}$$

È il principio di Le Chatelier scritto in volt: aumentare la concentrazione di Cu²⁺, un reagente, o diminuire quella di Zn²⁺, un prodotto, favorisce la reazione diretta, e la f.e.m. supera 1,10 V.

### Esempio svolto

**Testo.** Calcolare la f.e.m. a 25 °C della cella **Zn(s) | Zn²⁺(aq, 0,20 M) || Ag⁺(aq, 0,050 M) | Ag(s)**.

**Svolgimento.** $E^\circ = 0{,}80 - (-0{,}76) = 1{,}56$ V. La reazione è **Zn(s) + 2 Ag⁺(aq) → Zn²⁺(aq) + 2 Ag(s)**, con $n = 2$:

$$Q = \frac{[\text{Zn}^{2+}]}{[\text{Ag}^+]^2} = \frac{0{,}20}{(0{,}050)^2} = 80 \qquad E = 1{,}56 - \frac{0{,}0592}{2}\log 80 = 1{,}56 - 0{,}056 = 1{,}50\ \text{V}$$

**Risultato.** $E = 1{,}50$ V. Lo stesso risultato si ottiene applicando Nernst ai due elettrodi separatamente e sottraendo: $E_{Ag} = 0{,}80 + 0{,}0592\log 0{,}050 = 0{,}723$ V, $E_{Zn} = -0{,}76 + 0{,}0296\log 0{,}20 = -0{,}781$ V, $E = 0{,}723 - (-0{,}781) = 1{,}50$ V.

### 7.4 Perché una pila si scarica

Mentre la pila lavora, i reagenti si consumano e i prodotti si accumulano: $Q$ cresce e $E$ diminuisce. Quando la reazione arriva all'equilibrio, $Q = K$ e $E = 0$: la pila non può più compiere lavoro, è **scarica**. Ponendo $E = 0$ nell'equazione di Nernst si ritrova la relazione del §3.3, $E^\circ = (0{,}0592/n)\log K$.

<figure>
<svg viewBox="0 0 440 270" width="440" role="img" aria-label="F.e.m. della pila Daniell in funzione del logaritmo di Q" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="60.0" y1="20" x2="60.0" y2="220"/>
    <line x1="60.0" y1="220" x2="420" y2="220"/>
    <line x1="98.9" y1="220" x2="98.9" y2="224"/>
    <line x1="176.7" y1="220" x2="176.7" y2="224"/>
    <line x1="254.4" y1="220" x2="254.4" y2="224"/>
    <line x1="332.2" y1="220" x2="332.2" y2="224"/>
    <line x1="410.0" y1="220" x2="410.0" y2="224"/>
    <line x1="56.0" y1="146.9" x2="60.0" y2="146.9"/>
    <line x1="56.0" y1="73.8" x2="60.0" y2="73.8"/>
    <line stroke-width="2.5" x1="60.0" y1="37.6" x2="388.2" y2="220.0"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="60.0,59.2 98.9,59.2 98.9,220"/>
  </g>
  <circle cx="98.9" cy="59.2" r="3.5" fill="currentColor"/>
  <circle cx="388.2" cy="220.0" r="3.5" fill="currentColor"/>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="10" y="16">E (V)</text>
    <text x="52.0" y="150.9" text-anchor="end">0,5</text>
    <text x="52.0" y="77.8" text-anchor="end">1,0</text>
    <text x="52.0" y="224" text-anchor="end">0</text>
    <text x="98.9" y="237" text-anchor="middle">0</text>
    <text x="176.7" y="237" text-anchor="middle">10</text>
    <text x="254.4" y="237" text-anchor="middle">20</text>
    <text x="332.2" y="237" text-anchor="middle">30</text>
    <text x="410.0" y="237" text-anchor="middle">40</text>
    <text x="420" y="254" text-anchor="end">log Q</text>
    <text x="106.9" y="51.2">Q = 1: E = E° = 1,10 V</text>
    <text x="168.9" y="212.0">Q = K: E = 0, pila scarica →</text>
  </g>
</svg>
<figcaption>F.e.m. della pila Daniell in funzione di log Q. Mentre la pila lavora [Zn²⁺] cresce e [Cu²⁺] cala: Q aumenta e la f.e.m. scende, fino ad annullarsi quando Q diventa uguale a K, circa 10³⁷.</figcaption>
</figure>

Poiché $K$ è enorme, $\log Q$ deve cambiare di molte unità perché la tensione cali in modo sensibile: la f.e.m. resta quasi costante per gran parte della vita della pila e crolla solo verso la fine, quando uno dei reagenti è quasi esaurito.

## 8. Le pile a concentrazione

L'equazione di Nernst dice che si può avere una f.e.m. anche quando $E^\circ = 0$, sfruttando solo una differenza di concentrazione. Una **pila a concentrazione** ha la stessa coppia redox nei due comparti, con soluzioni di concentrazione diversa:

**Ag(s) | Ag⁺(aq, 0,0020 M) || Ag⁺(aq, 0,40 M) | Ag(s)**

- Catodo, nel comparto concentrato: **Ag⁺(aq, 0,40 M) + e⁻ → Ag(s)**, gli ioni si depositano;
- Anodo, nel comparto diluito: **Ag(s) → Ag⁺(aq, 0,0020 M) + e⁻**, il metallo passa in soluzione.

$$E = 0 - \frac{0{,}0592}{1}\log\frac{[\text{Ag}^+]_{diluita}}{[\text{Ag}^+]_{concentrata}} = -0{,}0592\log\frac{0{,}0020}{0{,}40} = 0{,}136\ \text{V}$$

!!! tip "Da ricordare"
    In una pila a concentrazione il processo spontaneo tende a pareggiare le concentrazioni: la soluzione concentrata si impoverisce di ioni (riduzione, catodo), quella diluita se ne arricchisce (ossidazione, anodo). In generale $E = (0{,}0592/n)\log(c_{concentrata}/c_{diluita})$: 59 mV per ogni fattore dieci con uno ione monovalente. Quando le concentrazioni diventano uguali, $E = 0$.

Pile a concentrazione si trovano anche nei viventi: le differenze di concentrazione di Na⁺ e K⁺ ai due lati della membrana delle cellule nervose producono il potenziale di membrana, di qualche decina di millivolt, su cui si basa la trasmissione degli impulsi.

## 9. Misurare il pH con un elettrodo

### 9.1 L'elettrodo a idrogeno come misuratore di pH

Applicando l'equazione di Nernst alla semireazione **2 H⁺(aq) + 2 e⁻ → H₂(g)**, con idrogeno a 1 atm:

$$E = 0 - \frac{0{,}0592}{2}\log\frac{1}{[\text{H}^+]^2} = 0{,}0592\log[\text{H}^+] = -0{,}0592\cdot\text{pH}$$

Il potenziale dell'elettrodo a idrogeno dipende solo dal pH: a pH 2,50 vale −0,148 V, in acqua neutra a pH 7 vale −0,41 V. Misurandolo rispetto a un riferimento si ricava il pH.

### 9.2 L'elettrodo a vetro

In pratica il pH si misura con l'**elettrodo a vetro**: un bulbo di vetro speciale, molto sottile, che contiene una soluzione di HCl a concentrazione nota e un elettrodo di riferimento (Ag/AgCl). Immerso nella soluzione da misurare, il bulbo sviluppa una differenza di potenziale fra le due facce della membrana, che dipende dalla differenza di concentrazione di H⁺ fra dentro e fuori: è una pila a concentrazione sugli ioni H⁺. A 25 °C:

$$E = \text{costante} + 0{,}0592\cdot\text{pH}$$

Il segno più vale quando si misura il potenziale del riferimento esterno rispetto all'elettrodo a vetro; collegando i due elettrodi al contrario il segno si inverte, perché il potenziale dell'elettrodo a vetro in sé diminuisce al crescere del pH, come quello dell'elettrodo a idrogeno. La costante raccoglie i potenziali dei riferimenti e della membrana, cambia da uno strumento all'altro e anche nel tempo. Per questo il pH-metro si **tara** ogni volta con due o tre soluzioni tampone di pH noto. Ciò che conta è la pendenza: 59 mV per ogni unità di pH.

---

## Esercizi

### Celle e notazione

1. Nella pila Daniell, quale elettrodo è l'anodo? In che verso vanno gli elettroni nel filo? Verso quale comparto migrano gli anioni del ponte salino?

    ??? question "Soluzione"
        L'anodo è lo zinco. Gli elettroni vanno dallo zinco al rame. Gli anioni migrano verso il comparto dello zinco, l'anodo.

2. Scrivi la notazione convenzionale di una cella cadmio-argento in condizioni standard.

    ??? question "Soluzione"
        **Cd(s) | Cd²⁺(aq, 1 M) || Ag⁺(aq, 1 M) | Ag(s)**: il cadmio ($E^\circ = -0{,}40$ V) è l'anodo.

3. Perché due semicelle collegate solo da un filo non danno corrente?

    ??? question "Soluzione"
        Nelle due soluzioni si accumulano cariche di segno opposto che fermano subito il processo: serve un ponte salino che mantenga neutre le soluzioni.

4. Qual è la differenza fra la cementazione del rame sullo zinco e la pila Daniell, visto che la reazione è la stessa?

    ??? question "Soluzione"
        Nella cementazione gli elettroni passano direttamente da Zn a Cu²⁺ e l'energia va in calore. Nella pila le due semireazioni sono separate e gli elettroni attraversano il circuito esterno, compiendo lavoro.

### Serie elettrochimica e f.e.m. standard

1. Calcola $E^\circ$ della cella **Zn | Zn²⁺ || Ag⁺ | Ag** e scrivi la reazione complessiva.

    ??? question "Soluzione"
        $E^\circ = +0{,}80 - (-0{,}76) = 1{,}56$ V. **Zn + 2 Ag⁺ → Zn²⁺ + 2 Ag**.

2. In una cella fatta con nichel e piombo, quale metallo fa da anodo? Quanto vale $E^\circ$?

    ??? question "Soluzione"
        Il nichel, che ha il potenziale minore (−0,26 contro −0,13 V). $E^\circ = -0{,}13 - (-0{,}26) = 0{,}13$ V.

3. Ordina per potere ossidante crescente: Cu²⁺, Cl₂, Zn²⁺, Ag⁺.

    ??? question "Soluzione"
        Zn²⁺ < Cu²⁺ < Ag⁺ < Cl₂ ($E^\circ$ crescente: −0,76; +0,34; +0,80; +1,36 V).

4. La semireazione dell'argento nell'esercizio 1 va moltiplicata per 2. Quanto vale il suo potenziale dopo la moltiplicazione?

    ??? question "Soluzione"
        Sempre +0,80 V: il potenziale non dipende dai coefficienti.

5. Qual è la f.e.m. standard di una pila rame-argento? Quale metallo è il catodo?

    ??? question "Soluzione"
        Catodo l'argento: $E^\circ = 0{,}80 - 0{,}34 = 0{,}46$ V. La reazione è **Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag**.

6. Un elettrodo misura −0,450 V rispetto al calomelano saturo. Quanto vale il suo potenziale rispetto all'elettrodo a idrogeno?

    ??? question "Soluzione"
        $-0{,}450 + 0{,}241 = -0{,}209$ V.

### Lavoro, energia libera e costante di equilibrio

1. Calcola $\Delta G^\circ$ per la cella cadmio-argento ($E^\circ = 1{,}20$ V).

    ??? question "Soluzione"
        $n = 2$: $\Delta G^\circ = -2 \times 96\,500 \times 1{,}20 = -2{,}32\cdot10^5$ J = −232 kJ.

2. Stima la costante di equilibrio della stessa reazione a 25 °C.

    ??? question "Soluzione"
        $\log K = 2 \times 1{,}20/0{,}0592 = 40{,}5$, quindi $K \approx 3\cdot10^{40}$.

3. Una pila Daniell eroga 1,00 A per un'ora. Quanta carica è passata? Quanti grammi di zinco si sono consumati? (Zn = 65,38 g/mol)

    ??? question "Soluzione"
        $Q = 1{,}00\ \text{A} \times 3600\ \text{s} = 3600$ C, cioè $3600/96\,500 = 0{,}0373$ mol di elettroni. Lo zinco ne cede 2 per atomo: $0{,}0187$ mol $\times 65{,}38 = 1{,}22$ g.

4. Che segno hanno $\Delta G^\circ$ ed $E^\circ$ per la reazione **Cu + Zn²⁺ → Cu²⁺ + Zn**? $K$ è maggiore o minore di 1?

    ??? question "Soluzione"
        È la reazione Daniell al contrario: $E^\circ = -1{,}10$ V, $\Delta G^\circ = +212$ kJ, $K \approx 10^{-37}$.

### Equazione di Nernst

1. Calcola la f.e.m. della pila Daniell con [Zn²⁺] = 1,0 M e [Cu²⁺] = 0,010 M.

    ??? question "Soluzione"
        $Q = 1{,}0/0{,}010 = 100$; $E = 1{,}10 - (0{,}0592/2) \times 2 = 1{,}04$ V.

2. Calcola la f.e.m. di una pila Daniell con [Zn²⁺] = 0,25 M e [Cu²⁺] = 2,0 M.

    ??? question "Soluzione"
        $Q = 0{,}25/2{,}0 = 0{,}125$; $E = 1{,}10 - 0{,}0296 \log 0{,}125 = 1{,}10 + 0{,}027 = 1{,}13$ V.

3. Una pila a concentrazione ha due elettrodi di rame in soluzioni 0,10 M e 0,0010 M di Cu²⁺. Qual è il catodo? Quanto vale $E$?

    ??? question "Soluzione"
        Il catodo è l'elettrodo nella soluzione più concentrata, 0,10 M. $E = (0{,}0592/2)\log(0{,}10/0{,}0010) = 0{,}0296 \times 2 = 0{,}059$ V.

4. Quanto vale il potenziale dell'elettrodo a idrogeno (H₂ a 1 atm) in una soluzione a pH 3? E se l'elettrodo misura −0,207 V, qual è il pH?

    ??? question "Soluzione"
        $E = -0{,}0592 \times 3 = -0{,}18$ V. Per $E = -0{,}207$ V: pH $= 0{,}207/0{,}0592 = 3{,}50$.

5. Di quanto cambia la lettura di un elettrodo a vetro passando da pH 4 a pH 7?

    ??? question "Soluzione"
        Tre unità di pH: $3 \times 59$ mV ≈ 0,18 V.

6. Perché la tensione di una pila Daniell cala mentre la si usa?

    ??? question "Soluzione"
        [Zn²⁺] aumenta e [Cu²⁺] diminuisce: $Q$ cresce e il termine $(0{,}0592/n)\log Q$ sottrae sempre di più, fino a $E = 0$ quando $Q = K$.

7. Calcola la f.e.m. a 25 °C della cella **Al(s) | Al³⁺(aq, 0,020 M) || Pb²⁺(aq, 0,10 M) | Pb(s)**, prima con la reazione complessiva e poi con i due elettrodi separati.

    ??? question "Soluzione"
        $E^\circ = -0{,}13 - (-1{,}66) = 1{,}53$ V. Reazione: **2 Al + 3 Pb²⁺ → 2 Al³⁺ + 3 Pb**, $n = 6$. $Q = (0{,}020)^2/(0{,}10)^3 = 0{,}40$; $E = 1{,}53 - (0{,}0592/6)\log 0{,}40 = 1{,}53 + 0{,}004 = 1{,}534$ V.

        Con gli elettrodi: $E_{Pb} = -0{,}13 + 0{,}0296\log 0{,}10 = -0{,}160$ V; $E_{Al} = -1{,}66 + (0{,}0592/3)\log 0{,}020 = -1{,}694$ V; $E = -0{,}160 - (-1{,}694) = 1{,}534$ V. I due metodi danno lo stesso risultato.

8. Si sciolgono 12,5 g di CuSO₄·5H₂O (249,7 g/mol) in acqua fino a 1,00 L e vi si immerge una lamina di rame. Calcola il potenziale dell'elettrodo e la f.e.m. della pila che si ottiene collegandolo a una lamina di zinco in ZnSO₄ 0,10 M.

    ??? question "Soluzione"
        $[\text{Cu}^{2+}] = 12{,}5/249{,}7 = 0{,}0501$ M. $E_{Cu} = 0{,}34 + 0{,}0296\log 0{,}0501 = 0{,}302$ V. $E_{Zn} = -0{,}76 + 0{,}0296\log 0{,}10 = -0{,}790$ V. f.e.m. $= 0{,}302 - (-0{,}790) = 1{,}09$ V.

9. Due elettrodi a idrogeno (H₂ a 1 atm) sono immersi uno in HCl 0,10 M e l'altro in acido formico 0,10 M ($K_a = 1{,}8\cdot10^{-4}$). Quale fa da anodo? Quanto vale la f.e.m.?

    ??? question "Soluzione"
        Nell'acido formico $[\text{H}^+] = 4{,}2\cdot10^{-3}$ M (equazione di secondo grado). L'elettrodo con meno H⁺ ha il potenziale più basso ed è l'anodo: quello nell'acido formico. $E = 0{,}0592\log(0{,}10/4{,}2\cdot10^{-3}) = 0{,}082$ V.

---

!!! note "Vedi anche"
    - [Pile e batterie](../chimica/29-pile-e-batterie.md) — usare la serie elettrochimica per prevedere le reazioni, e le pile di uso comune.
    - [Elettrolisi](../chimica/30-elettrolisi.md) — le celle elettrolitiche, le leggi di Faraday e la corrosione.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#62-il-legame-con-lenergia-libera) — la relazione fra ΔG° e K.
