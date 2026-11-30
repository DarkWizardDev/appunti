# Solubilità e prodotto di solubilità

Molti sali si sciolgono in acqua in quantità grandi, altri pochissimo. Per questi ultimi, la soluzione satura è in equilibrio con il solido sul fondo, e la costante di questo equilibrio, il **prodotto di solubilità**, permette di calcolare quanto sale si scioglie, di prevedere se mescolando due soluzioni si forma un precipitato e di separare ioni diversi facendone precipitare uno alla volta. È il primo dei tre grandi equilibri in soluzione acquosa; gli altri due, acido-base e tamponi, sono nei capitoli seguenti.

!!! note "Prerequisiti"
    - [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md#3-solubilita-e-saturazione): solubilità, soluzioni sature e sovrasature, molarità.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#5-equilibri-eterogenei): equilibri eterogenei, quoziente di reazione, principio di Le Chatelier.

---

## 1. Elettroliti forti e deboli

Gli **elettroliti** sono sostanze che, sciolte in acqua o fuse, si separano in ioni di carica opposta, e per questo conducono la corrente.

- Un **elettrolita forte** in soluzione esiste solo sotto forma di ioni: la dissociazione è completa.
- Un **elettrolita debole** è in parte dissociato in ioni e in parte presente come molecole intere.

I sali sono elettroliti forti. Sciolti in un solvente molto polare come l'acqua, che ha un'alta costante dielettrica e indebolisce l'attrazione fra gli ioni, si dissociano completamente:

**KNO₃(s) → K⁺(aq) + NO₃⁻(aq)**

Gli acidi e le basi possono invece essere forti o deboli, e sono l'argomento di [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md). Il numero di particelle che un elettrolita libera in soluzione è misurato dal coefficiente di van 't Hoff, che conta nelle proprietà colligative (vedi [Proprietà colligative](../chimica/20-proprieta-colligative.md#9-gli-elettroliti-e-il-coefficiente-di-van-t-hoff)).

!!! warning "Attenzione"
    **Forte** non vuol dire **solubile**. «Elettrolita forte» dice che la parte disciolta è tutta in ioni, non quanta se ne scioglie. Il solfato di bario si scioglie pochissimo, ma quel poco che passa in soluzione è completamente dissociato in Ba²⁺ e SO₄²⁻. L'acido acetico, al contrario, si mescola con l'acqua in tutte le proporzioni, ma è un elettrolita debole.

## 2. Il prodotto di solubilità

### 2.1 L'equilibrio di solubilità

Se si aggiunge un sale poco solubile all'acqua finché una parte resta sul fondo, la soluzione diventa satura. A livello molecolare non si ferma nulla: gli ioni continuano a staccarsi dal cristallo e altri ioni continuano a depositarsi su di esso, alla stessa velocità. È un equilibrio dinamico fra il solido e i suoi ioni in soluzione. Per il bromuro d'argento:

**AgBr(s) ⇌ Ag⁺(aq) + Br⁻(aq)**

È un equilibrio eterogeneo: il solido ha attività 1 e non compare nella costante. Resta il prodotto delle concentrazioni degli ioni:

$$K_{ps} = [\text{Ag}^+][\text{Br}^-]$$

### 2.2 La forma generale

Per un sale di formula $A_mB_n$ che si scioglie dando $m$ cationi e $n$ anioni,

**AₘBₙ(s) ⇌ m Aⁿ⁺(aq) + n Bᵐ⁻(aq)**

il **prodotto di solubilità** è:

$$K_{ps} = [A^{n+}]^m\,[B^{m-}]^n$$

Ogni concentrazione è elevata al proprio coefficiente, come in ogni costante di equilibrio. Qualche esempio:

| Sale | Equilibrio | $K_{ps}$ |
|---|---|---|
| PbI₂ | **PbI₂(s) ⇌ Pb²⁺(aq) + 2 I⁻(aq)** | $[\text{Pb}^{2+}][\text{I}^-]^2$ |
| Ag₂CrO₄ | **Ag₂CrO₄(s) ⇌ 2 Ag⁺(aq) + CrO₄²⁻(aq)** | $[\text{Ag}^+]^2[\text{CrO}_4^{2-}]$ |
| Ca₃(PO₄)₂ | **Ca₃(PO₄)₂(s) ⇌ 3 Ca²⁺(aq) + 2 PO₄³⁻(aq)** | $[\text{Ca}^{2+}]^3[\text{PO}_4^{3-}]^2$ |

Come tutte le costanti di equilibrio, $K_{ps}$ dipende dalla temperatura. Alcuni valori a 25 °C:

| Sale | $K_{ps}$ | Sale | $K_{ps}$ |
|---|---|---|---|
| AgCl | 1,8·10⁻¹⁰ | CaCO₃ (calcite) | 3,4·10⁻⁹ |
| AgBr | 5,0·10⁻¹³ | CaSO₄ | 4,9·10⁻⁵ |
| AgI | 8,3·10⁻¹⁷ | BaSO₄ | 1,1·10⁻¹⁰ |
| Ag₂CrO₄ | 1,1·10⁻¹² | PbI₂ | 9,8·10⁻⁹ |
| BaCO₃ | 2,6·10⁻⁹ | Mg(OH)₂ | 5,6·10⁻¹² |
| Ag₂CO₃ | 8,5·10⁻¹² | Fe(OH)₃ | 2,8·10⁻³⁹ |

### 2.3 Dalla costante alla solubilità

La **solubilità molare** $s$ è il numero di moli di sale che si sciolgono in un litro di soluzione satura. Dalla stechiometria dell'equilibrio si ricavano le concentrazioni degli ioni in funzione di $s$, e da queste la relazione con $K_{ps}$.

Per un sale del tipo AB, come AgBr, si sciolgono $s$ mol/L di sale e si formano $s$ mol/L di ciascuno ione:

$$K_{ps} = s \cdot s = s^2 \quad\Rightarrow\quad s = \sqrt{K_{ps}} = \sqrt{5{,}0\cdot10^{-13}} = 7{,}1\cdot10^{-7}\ \text{M}$$

Per un sale del tipo A₂B o AB₂ gli ioni non hanno la stessa concentrazione. Per Ag₂CrO₄, ogni mole di sale disciolto libera due moli di Ag⁺ e una di CrO₄²⁻: $[\text{Ag}^+] = 2s$, $[\text{CrO}_4^{2-}] = s$.

$$K_{ps} = (2s)^2 \cdot s = 4s^3 \quad\Rightarrow\quad s = \sqrt[3]{\frac{K_{ps}}{4}} = \sqrt[3]{\frac{1{,}1\cdot10^{-12}}{4}} = 6{,}5\cdot10^{-5}\ \text{M}$$

In generale, per $A_mB_n$ si ha $[A] = ms$, $[B] = ns$ e $K_{ps} = m^m n^n s^{m+n}$.

!!! warning "Attenzione"
    Le solubilità di sali di tipo diverso **non** si confrontano guardando solo i $K_{ps}$. Ag₂CrO₄ ha un $K_{ps}$ più piccolo di AgCl (1,1·10⁻¹² contro 1,8·10⁻¹⁰), ma è più solubile: 6,5·10⁻⁵ M contro 1,3·10⁻⁵ M. Il confronto diretto dei $K_{ps}$ vale solo fra sali con la stessa stechiometria, per esempio AgCl, AgBr e AgI.

### Esempio svolto

**Testo.** Calcolare la solubilità dello ioduro di piombo(II) in mol/L e in g/L ($K_{ps} = 9{,}8\cdot10^{-9}$, massa molare 461,0 g/mol).

**Svolgimento.** **PbI₂(s) ⇌ Pb²⁺(aq) + 2 I⁻(aq)**, con $[\text{Pb}^{2+}] = s$ e $[\text{I}^-] = 2s$:

$$K_{ps} = s\,(2s)^2 = 4s^3 \quad\Rightarrow\quad s = \sqrt[3]{\frac{9{,}8\cdot10^{-9}}{4}} = 1{,}35\cdot10^{-3}\ \text{M}$$

In massa: $1{,}35\cdot10^{-3}\ \text{mol/L} \times 461{,}0\ \text{g/mol} = 0{,}62$ g/L.

**Risultato.** $s = 1{,}35\cdot10^{-3}$ M, cioè 0,62 g/L. In soluzione satura $[\text{Pb}^{2+}] = 1{,}35\cdot10^{-3}$ M e $[\text{I}^-] = 2{,}7\cdot10^{-3}$ M.

## 3. Prevedere un precipitato

### 3.1 Il prodotto ionico

Quando si mescolano due soluzioni che contengono gli ioni di un sale poco solubile, si calcola il **prodotto ionico** $Q$: la stessa espressione di $K_{ps}$, ma con le concentrazioni del momento. È il quoziente di reazione dell'equilibrio di solubilità (vedi [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#61-il-quoziente-di-reazione)).

| Confronto | La soluzione è | Che cosa succede |
|---|---|---|
| $Q > K_{ps}$ | sovrasatura | si forma un precipitato, finché $Q$ scende a $K_{ps}$ |
| $Q = K_{ps}$ | satura | equilibrio fra solido e soluzione |
| $Q < K_{ps}$ | insatura | non precipita nulla; un eventuale solido si scioglie |

### Esempio svolto

**Testo.** Si mescolano 100 mL di Pb(NO₃)₂ 0,0020 M e 100 mL di KI 0,0040 M. Si forma un precipitato di PbI₂?

**Svolgimento.** Il volume raddoppia, e ogni concentrazione si dimezza: $[\text{Pb}^{2+}] = 0{,}0010$ M, $[\text{I}^-] = 0{,}0020$ M.

$$Q = [\text{Pb}^{2+}][\text{I}^-]^2 = 0{,}0010 \times (0{,}0020)^2 = 4{,}0\cdot10^{-9}$$

$Q = 4{,}0\cdot10^{-9}$ è minore di $K_{ps} = 9{,}8\cdot10^{-9}$.

**Risultato.** Non si forma precipitato: la soluzione è insatura di PbI₂. Con concentrazioni doppie, $Q$ sarebbe otto volte più grande e il precipitato giallo comparirebbe.

!!! warning "Attenzione"
    Prima di calcolare $Q$ bisogna tener conto della diluizione dovuta al mescolamento. Usare le concentrazioni delle due soluzioni di partenza porta a sovrastimare $Q$.

### 3.2 Precipitazione e soluzioni sovrasature

Quando $Q$ supera $K_{ps}$ il sale in eccesso di solito precipita subito. Non sempre, però: per cominciare a formarsi un cristallo ha bisogno di un primo nucleo, e in una soluzione molto pulita la formazione dei nuclei può essere lenta. Una soluzione satura a caldo e raffreddata con cura può restare per un po' **sovrasatura** (vedi [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md#32-soluzioni-sature-insature-sovrasature)). Basta poi un granello di polvere, un graffio sul vetro o un cristallino dello stesso sale perché l'eccesso cristallizzi e la soluzione torni satura. È così che, in laboratorio, si fanno crescere cristalli grandi e regolari di solfato di rame appendendo un cristallino «seme» in una soluzione appena sovrasatura.

In natura lo stesso processo, rallentato moltissimo, produce cristalli enormi. In alcune grotte ci sono cristalli di gesso, CaSO₄·2H₂O, lunghi più di dieci metri: sono cresciuti nel corso di centinaia di migliaia di anni da acqua calda appena sovrasatura, che li alimentava pochissimo alla volta.

## 4. Due sali poco solubili nella vita quotidiana

### 4.1 Il solfato di bario in radiologia

Lo ione bario è tossico, ma il solfato di bario si beve come mezzo di contrasto per le radiografie dello stomaco e dell'intestino. Il bario, con tanti elettroni, assorbe bene i raggi X e rende visibile il tubo digerente. Il trucco sta nel $K_{ps}$: con $K_{ps} = 1{,}1\cdot10^{-10}$, la solubilità è $s = \sqrt{1{,}1\cdot10^{-10}} = 1{,}0\cdot10^{-5}$ M, e la quantità di Ba²⁺ che passa in soluzione è minima. Nelle preparazioni si aggiunge di solito un solfato solubile, che per l'effetto dello ione comune (§5) abbassa ancora di più la concentrazione di Ba²⁺.

### 4.2 Le piogge acide e il marmo

Il marmo e il calcare sono carbonato di calcio. L'acido solforico delle piogge acide li trasforma in solfato di calcio:

**CaCO₃(s) + H₂SO₄(aq) → CaSO₄(s) + CO₂(g) + H₂O(l)**

Il solfato di calcio ha $K_{ps} = 4{,}9\cdot10^{-5}$ e solubilità $7\cdot10^{-3}$ M; il carbonato ha $K_{ps} = 3{,}4\cdot10^{-9}$ e solubilità $5{,}8\cdot10^{-5}$ M. Il solfato è circa cento volte più solubile del carbonato, e la pioggia lo porta via un po' alla volta: le statue e le facciate di marmo esposte all'aria inquinata perdono i dettagli e si coprono di croste.

!!! info "Approfondimento"
    Il carbonato di calcio si scioglie anche nell'acqua ricca di CO₂, perché diventa idrogenocarbonato solubile: **CaCO₃(s) + CO₂(aq) + H₂O(l) ⇌ Ca²⁺(aq) + 2 HCO₃⁻(aq)**. L'acqua piovana che filtra nel terreno si carica di CO₂ e scioglie la roccia calcarea, scavando le grotte. Quando la stessa acqua gocciola dal soffitto di una grotta perde CO₂ nell'aria, l'equilibrio si sposta a sinistra e il carbonato si rideposita: nascono stalattiti e stalagmiti. È lo stesso equilibrio che, al contrario, forma il calcare nelle pentole e negli scaldabagni quando l'acqua dura si scalda e perde CO₂.

## 5. L'effetto dello ione comune

Se alla soluzione satura di un sale poco solubile si aggiunge un sale solubile che ha uno ione in comune, l'equilibrio di solubilità si sposta verso il solido, come previsto dal principio di Le Chatelier. $K_{ps}$ non cambia, perché la temperatura è la stessa: se uno ione aumenta, l'altro deve diminuire, e una parte del sale precipita.

!!! tip "Da ricordare"
    La presenza di uno **ione comune** diminuisce la solubilità di un sale poco solubile. Il prodotto di solubilità resta lo stesso; cambia il modo in cui si divide fra i due ioni.

### Esempio svolto

**Testo.** Calcolare la solubilità di PbI₂ ($K_{ps} = 9{,}8\cdot10^{-9}$) in una soluzione di KI 0,10 M, e confrontarla con quella in acqua pura.

**Svolgimento.** KI è un sale solubile e completamente dissociato: porta $[\text{I}^-] = 0{,}10$ M. Se si sciolgono $s$ mol/L di PbI₂, $[\text{Pb}^{2+}] = s$ e $[\text{I}^-] = 0{,}10 + 2s$. Poiché $s$ sarà molto piccolo rispetto a 0,10, si approssima $[\text{I}^-] \approx 0{,}10$:

$$K_{ps} = s\,(0{,}10)^2 \quad\Rightarrow\quad s = \frac{9{,}8\cdot10^{-9}}{0{,}010} = 9{,}8\cdot10^{-7}\ \text{M}$$

L'approssimazione regge: $2s = 2\cdot10^{-6}$ è trascurabile rispetto a 0,10.

**Risultato.** In KI 0,10 M la solubilità è $9{,}8\cdot10^{-7}$ M, circa 1400 volte meno che in acqua pura ($1{,}35\cdot10^{-3}$ M, §2.3).

Lo ione comune è particolarmente efficace quando compare al quadrato nel $K_{ps}$, come qui I⁻. Aggiungere Pb²⁺ alla stessa concentrazione abbasserebbe la solubilità molto meno: con Pb(NO₃)₂ 0,10 M, $4s^2 \times 0{,}10 = K_{ps}$ dà $s = 1{,}6\cdot10^{-4}$ M.

## 6. Quali sali precipitano e come separarli

### 6.1 I sali poco solubili

Qualche regola pratica aiuta a prevedere quali sali sono poco solubili in acqua:

| Di solito solubili | Eccezioni poco solubili |
|---|---|
| Sali dei metalli alcalini e dell'ammonio | pochi |
| Nitrati, acetati | pochi |
| Cloruri, bromuri, ioduri | di Ag⁺, Pb²⁺, Hg₂²⁺ |
| Solfati | di Ba²⁺, Sr²⁺, Pb²⁺; CaSO₄ è poco solubile |

| Di solito poco solubili | Eccezioni solubili |
|---|---|
| Solfuri (S²⁻) | dei metalli alcalini, dell'ammonio, dei metalli alcalino-terrosi |
| Carbonati (CO₃²⁻), fosfati (PO₄³⁻), ossalati (C₂O₄²⁻) | dei metalli alcalini e dell'ammonio |
| Idrossidi | dei metalli alcalini; Ca(OH)₂, Sr(OH)₂ e Ba(OH)₂ moderatamente |

### 6.2 La precipitazione frazionata

Se una soluzione contiene due ioni che precipitano con lo stesso reagente, si possono separare facendo precipitare prima uno e poi l'altro: è la **precipitazione frazionata** (o selettiva). Funziona se:

- i due sali hanno $K_{ps}$ abbastanza diversi;
- la precipitazione del sale meno solubile è praticamente completa prima che cominci quella dell'altro.

### Esempio svolto

**Testo.** Una soluzione contiene I⁻ e Cl⁻, entrambi 0,010 M. Si aggiunge lentamente AgNO₃. Quale sale precipita per primo? Quanto ioduro è rimasto in soluzione quando comincia a precipitare AgCl? ($K_{ps}$ di AgI 8,3·10⁻¹⁷, di AgCl 1,8·10⁻¹⁰.)

**Svolgimento.** Ogni sale comincia a precipitare quando $[\text{Ag}^+]$ raggiunge il valore che rende $Q = K_{ps}$:

$$\text{AgI: } [\text{Ag}^+] = \frac{8{,}3\cdot10^{-17}}{0{,}010} = 8{,}3\cdot10^{-15}\ \text{M} \qquad \text{AgCl: } [\text{Ag}^+] = \frac{1{,}8\cdot10^{-10}}{0{,}010} = 1{,}8\cdot10^{-8}\ \text{M}$$

AgI precipita per primo, perché serve molto meno argento. AgCl comincia a precipitare quando $[\text{Ag}^+] = 1{,}8\cdot10^{-8}$ M; in quel momento lo ioduro ancora in soluzione è:

$$[\text{I}^-] = \frac{8{,}3\cdot10^{-17}}{1{,}8\cdot10^{-8}} = 4{,}6\cdot10^{-9}\ \text{M}$$

**Risultato.** Precipita prima AgI. Quando comincia AgCl, in soluzione resta meno di un milionesimo dello ioduro iniziale: la separazione è praticamente completa.

Lo stesso principio si usa con gli idrossidi, regolando il pH: gli idrossidi meno solubili precipitano a pH più bassi. Fe(OH)₃, con $K_{ps} = 2{,}8\cdot10^{-39}$, precipita quasi completamente già a pH 3, quando molti altri ioni metallici restano in soluzione. Il legame fra pH e concentrazione di OH⁻ è in [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md).

!!! info "Approfondimento"
    La precipitazione frazionata si sfrutta anche per «vedere» la fine di una reazione. Per misurare i cloruri in un campione d'acqua si aggiunge AgNO₃ da una buretta, con un po' di cromato di potassio come indicatore. Finché c'è cloruro, precipita AgCl bianco; appena il cloruro è finito, [Ag⁺] sale abbastanza da far precipitare il cromato d'argento, rosso mattone. Il cambio di colore segnala il punto finale.

### 6.3 Solubilità e pH

Se l'anione di un sale poco solubile è una base, come OH⁻, CO₃²⁻, S²⁻ o PO₄³⁻, la solubilità del sale aumenta in ambiente acido: gli ioni H₃O⁺ catturano l'anione e spostano l'equilibrio di solubilità verso destra. Per questo il carbonato di calcio si scioglie nell'aceto, gli idrossidi metallici si sciolgono negli acidi e lo smalto dei denti, fatto di un fosfato di calcio, è attaccato dagli acidi prodotti dai batteri della placca. I sali con anioni che non sono basi, come i cloruri o i solfati, non risentono del pH.

---

## Esercizi

### Prodotto di solubilità e solubilità

1. Calcola la solubilità molare di AgCl ($K_{ps}$ = 1,82·10⁻¹⁰) e di BaSO₄ ($K_{ps}$ = 1,1·10⁻¹⁰).

    ??? question "Soluzione"
        Per entrambi $s = \sqrt{K_{ps}}$: AgCl $1{,}35\cdot10^{-5}$ M; BaSO₄ $1{,}05\cdot10^{-5}$ M.

2. Calcola la solubilità di CaF₂ ($K_{ps}$ = 3,9·10⁻¹¹).

    ??? question "Soluzione"
        $K_{ps} = s(2s)^2 = 4s^3$, quindi $s = (3{,}9\cdot10^{-11}/4)^{1/3} \approx 2{,}1\cdot10^{-4}$ M.

3. In 250 mL di soluzione satura di fluoruro di bario a 25 °C sono sciolti 0,157 g di BaF₂ (massa molare 175,3 g/mol). Calcola il prodotto di solubilità.

    ??? question "Soluzione"
        $s = 0{,}157/175{,}3/0{,}250 = 3{,}58\cdot10^{-3}$ M. Con $[\text{Ba}^{2+}] = s$ e $[\text{F}^-] = 2s$: $K_{ps} = 4s^3 = 1{,}8\cdot10^{-7}$.

4. Il carbonato d'argento ha $K_{ps}$ = 8,5·10⁻¹², il carbonato di bario 2,6·10⁻⁹. Quale dei due è più solubile in mol/L?

    ??? question "Soluzione"
        Ag₂CO₃: $s = (8{,}5\cdot10^{-12}/4)^{1/3} = 1{,}3\cdot10^{-4}$ M. BaCO₃: $s = \sqrt{2{,}6\cdot10^{-9}} = 5{,}1\cdot10^{-5}$ M. È più solubile il carbonato d'argento, anche se ha il $K_{ps}$ più piccolo: i due sali hanno stechiometria diversa.

5. Il fosfato di calcio ha $K_{ps}$ = 2,1·10⁻³³. Calcola la sua solubilità in mol/L e in g/L (massa molare 310,2 g/mol).

    ??? question "Soluzione"
        $K_{ps} = (3s)^3(2s)^2 = 108\,s^5$, quindi $s = (2{,}1\cdot10^{-33}/108)^{1/5} = 1{,}1\cdot10^{-7}$ M, cioè $1{,}1\cdot10^{-7} \times 310{,}2 = 3{,}5\cdot10^{-5}$ g/L.

### Precipitazione e ione comune

1. Qual è la solubilità di AgCl in NaCl 0,010 M? Di quante volte è diminuita rispetto all'acqua pura?

    ??? question "Soluzione"
        $[\text{Ag}^+] = 1{,}82\cdot10^{-10}/0{,}010 = 1{,}8\cdot10^{-8}$ M: circa 750 volte meno che in acqua pura.

2. Si mescolano volumi uguali di AgNO₃ 2,0·10⁻⁴ M e NaCl 2,0·10⁻⁴ M. Precipita AgCl?

    ??? question "Soluzione"
        Dopo il mescolamento entrambi gli ioni sono 1,0·10⁻⁴ M. $Q = 1{,}0\cdot10^{-8}$, maggiore di $1{,}82\cdot10^{-10}$: sì, precipita.

3. Si mescolano 100 mL di CaCl₂ 0,0020 M e 100 mL di Na₂SO₄ 0,0040 M. Precipita CaSO₄ ($K_{ps}$ = 4,9·10⁻⁵)?

    ??? question "Soluzione"
        Dopo il mescolamento $[\text{Ca}^{2+}] = 0{,}0010$ M e $[\text{SO}_4^{2-}] = 0{,}0020$ M. $Q = 2{,}0\cdot10^{-6}$, minore di $K_{ps}$: non precipita.

4. Calcola la solubilità del cromato d'argento ($K_{ps}$ = 1,1·10⁻¹²) in acqua pura, in K₂CrO₄ 0,10 M e in AgNO₃ 0,10 M. Quale ione comune è più efficace?

    ??? question "Soluzione"
        In acqua $s = (K_{ps}/4)^{1/3} = 6{,}5\cdot10^{-5}$ M. In K₂CrO₄ 0,10 M: $(2s)^2 \times 0{,}10 = K_{ps}$, $s = \sqrt{1{,}1\cdot10^{-12}/0{,}40} = 1{,}7\cdot10^{-6}$ M. In AgNO₃ 0,10 M: $(0{,}10)^2 \cdot s = K_{ps}$, $s = 1{,}1\cdot10^{-10}$ M. È molto più efficace Ag⁺, che nel $K_{ps}$ compare al quadrato.

5. Quanti grammi di AgBr ($K_{ps}$ = 5,0·10⁻¹³, massa molare 187,8 g/mol) si sciolgono in 500 mL di acqua? E in 500 mL di KBr 0,050 M?

    ??? question "Soluzione"
        In acqua $s = 7{,}1\cdot10^{-7}$ M: $7{,}1\cdot10^{-7} \times 0{,}500 \times 187{,}8 = 6{,}6\cdot10^{-5}$ g. In KBr: $s = 5{,}0\cdot10^{-13}/0{,}050 = 1{,}0\cdot10^{-11}$ M, cioè $9{,}4\cdot10^{-10}$ g.

### Precipitazione frazionata

1. Una soluzione contiene Cu²⁺ e Mn²⁺, entrambi 0,010 M. A che pH comincia a precipitare ciascun idrossido? ($K_{ps}$ di Cu(OH)₂ 1,5·10⁻¹⁹, di Mn(OH)₂ 4,0·10⁻¹⁴.)

    ??? question "Soluzione"
        Ciascun idrossido comincia a precipitare quando $[\text{OH}^-] = \sqrt{K_{ps}/0{,}010}$. Cu(OH)₂: $[\text{OH}^-] = 3{,}9\cdot10^{-9}$ M, pOH 8,4, pH ≈ 5,6. Mn(OH)₂: $[\text{OH}^-] = 2{,}0\cdot10^{-6}$ M, pOH 5,7, pH ≈ 8,3. Fra pH 5,6 e 8,3 precipita solo il rame: tenendo il pH intorno a 7 i due ioni si separano.

2. Una soluzione contiene Ba²⁺ e Ca²⁺, entrambi 0,050 M. Si aggiunge lentamente Na₂SO₄. Quale solfato precipita per primo? Quanto Ba²⁺ resta in soluzione quando comincia a precipitare CaSO₄?

    ??? question "Soluzione"
        BaSO₄ comincia a $[\text{SO}_4^{2-}] = 1{,}1\cdot10^{-10}/0{,}050 = 2{,}2\cdot10^{-9}$ M, CaSO₄ a $4{,}9\cdot10^{-5}/0{,}050 = 9{,}8\cdot10^{-4}$ M. Precipita prima BaSO₄. Quando comincia CaSO₄, $[\text{Ba}^{2+}] = 1{,}1\cdot10^{-10}/9{,}8\cdot10^{-4} = 1{,}1\cdot10^{-7}$ M: è rimasto lo 0,0002 % del bario iniziale.

3. Perché il carbonato di calcio si scioglie nell'aceto e il solfato di calcio no?

    ??? question "Soluzione"
        Lo ione carbonato è una base: l'acido acetico lo trasforma in HCO₃⁻ e poi in CO₂ e acqua, e la sua concentrazione scende. Per riportare $Q$ al valore di $K_{ps}$ si scioglie altro carbonato. Lo ione solfato è una base debolissima, non viene sottratto dall'acido e la solubilità di CaSO₄ non cambia.

---

!!! note "Vedi anche"
    - [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md) — il prodotto ionico dell'acqua e il pH, che controllano la solubilità degli idrossidi.
    - [Idrolisi, tamponi e indicatori](../chimica/27-idrolisi-tamponi-indicatori.md) — altri equilibri in soluzione acquosa e l'effetto dello ione comune sugli acidi deboli.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#8-il-principio-di-le-chatelier) — il principio di Le Chatelier, che spiega l'effetto dello ione comune.
