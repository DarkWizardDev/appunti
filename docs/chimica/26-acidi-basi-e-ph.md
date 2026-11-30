# Acidi, basi e pH

Acidi e basi sono ovunque: nel succo di limone e nei detersivi, nello stomaco e nel sangue, nelle piogge acide e nell'acqua del mare. Questo capitolo parte dall'acqua, che anche pura contiene una piccolissima quantità di ioni, introduce la scala del pH e le tre definizioni di acido e di base, e spiega come si calcola il pH di una soluzione di acido o base forte, debole o poliprotico. Chiude con le titolazioni, il metodo con cui si misura la concentrazione di un acido o di una base.

!!! note "Prerequisiti"
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#7-calcolare-la-composizione-allequilibrio): costanti di equilibrio e tabelle Inizio-Variazione-Equilibrio.
    - [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md#6-i-modi-di-esprimere-la-concentrazione): molarità e percentuale in massa.
    - [Solubilità e Kps](../chimica/25-solubilita-e-kps.md#1-elettroliti-forti-e-deboli): elettroliti forti e deboli.

---

## 1. L'autoionizzazione dell'acqua

### 1.1 Il prodotto ionico dell'acqua

L'acqua pura conduce pochissimo la corrente, ma non zero: una piccolissima parte delle sue molecole si scambia un protone, formando ioni:

**H₂O(l) + H₂O(l) ⇌ H₃O⁺(aq) + OH⁻(aq)**

È l'**autoionizzazione** (o autoprotolisi) dell'acqua. L'equilibrio è spostatissimo a sinistra: a 25 °C, su circa 550 milioni di molecole d'acqua, una sola è ionizzata. La concentrazione dell'acqua, circa 55,5 M, resta praticamente costante e si ingloba nella costante di equilibrio. Si ottiene il **prodotto ionico dell'acqua**:

$$K_w = [\text{H}_3\text{O}^+][\text{OH}^-] = 1{,}0\cdot10^{-14} \quad \text{a 25 °C}$$

!!! tip "Da ricordare"
    $K_w$ vale in **ogni** soluzione acquosa, non solo nell'acqua pura. Se in una soluzione aumenta $[\text{H}_3\text{O}^+]$, diminuisce $[\text{OH}^-]$, in modo che il prodotto resti $1{,}0\cdot10^{-14}$ a 25 °C.

### 1.2 Lo ione ossonio

Un protone, cioè un nucleo di idrogeno senza elettroni, non può esistere libero in acqua: si lega subito al doppietto libero di una molecola d'acqua e forma lo ione **ossonio** (o idrossonio), H₃O⁺. A sua volta H₃O⁺ è circondato da altre molecole d'acqua legate con legami idrogeno, che si formano e si rompono di continuo, come tutti gli ioni in soluzione. Per brevità si scrive spesso H⁺(aq) al posto di H₃O⁺(aq): le due scritture indicano la stessa cosa.

!!! warning "Attenzione"
    H₃O⁺ è lo ione **ossonio**; OH⁻ è lo ione **idrossido**. I nomi si somigliano ma indicano due ioni opposti. NH₄⁺ è lo ione **ammonio**.

## 2. Il pH

### 2.1 Definizione

Nell'acqua pura a 25 °C $[\text{H}_3\text{O}^+] = [\text{OH}^-] = 1{,}0\cdot10^{-7}$ M. Per non lavorare con potenze di dieci si usa il logaritmo decimale cambiato di segno:

$$\text{pH} = -\log[\text{H}_3\text{O}^+] \qquad \text{pOH} = -\log[\text{OH}^-]$$

Applicando il logaritmo a $K_w$:

$$\text{pH} + \text{pOH} = \text{p}K_w = 14{,}00 \quad \text{a 25 °C}$$

Per tornare dalla scala del pH alle concentrazioni: $[\text{H}_3\text{O}^+] = 10^{-\text{pH}}$. Un'acqua di mare con pH 8,20 ha $[\text{H}_3\text{O}^+] = 10^{-8{,}20} = 6{,}3\cdot10^{-9}$ M e $[\text{OH}^-] = 10^{-5{,}80} = 1{,}6\cdot10^{-6}$ M.

| pH a 25 °C | La soluzione è | Confronto |
|---|---|---|
| < 7 | acida | $[\text{H}_3\text{O}^+] > [\text{OH}^-]$ |
| = 7 | neutra | $[\text{H}_3\text{O}^+] = [\text{OH}^-]$ |
| > 7 | basica (o alcalina) | $[\text{H}_3\text{O}^+] < [\text{OH}^-]$ |

!!! tip "Da ricordare"
    La scala del pH è logaritmica: un'unità di pH corrisponde a un fattore 10 nella concentrazione di H₃O⁺. Una soluzione a pH 2 è dieci volte più acida di una a pH 3 e centomila volte più acida di una a pH 7.

Nel logaritmo, le cifre significative stanno solo dopo la virgola: la parte intera dice la potenza di dieci. $[\text{H}_3\text{O}^+] = 6{,}3\cdot10^{-9}$ M ha due cifre significative, e il pH si scrive con due decimali, 8,20.

### 2.2 Il pH di alcune sostanze comuni

| Sostanza | pH circa |
|---|---|
| Acido delle batterie al piombo | 0 |
| Succo gastrico | 1,5-2 |
| Succo di limone, aceto | 2-3 |
| Bibite gassate | 2,5-3,5 |
| Pomodoro, vino | 3,5-4,5 |
| Caffè | 5 |
| Pioggia non inquinata | 5,6 |
| Latte | 6,5 |
| Acqua pura a 25 °C | 7 |
| Sangue | 7,4 |
| Acqua di mare | 8,1 |
| Bicarbonato in acqua | 8,5 |
| Sapone | 9-10 |
| Ammoniaca per pulizie | 11-12 |
| Candeggina | 12-13 |
| Soda caustica in soluzione concentrata | 14 |

### 2.3 Neutro non vuol dire sempre pH 7

$K_w$ è una costante di equilibrio, e cambia con la temperatura. L'autoionizzazione è endotermica: scaldando, l'equilibrio si sposta verso gli ioni e $K_w$ aumenta.

| Temperatura | $K_w$ | pH dell'acqua pura |
|---|---|---|
| 0 °C | 1,1·10⁻¹⁵ | 7,47 |
| 25 °C | 1,0·10⁻¹⁴ | 7,00 |
| 37 °C | 2,4·10⁻¹⁴ | 6,81 |
| 50 °C | 5,5·10⁻¹⁴ | 6,63 |
| 100 °C | 5,1·10⁻¹³ | 6,14 |

!!! warning "Attenzione"
    Una soluzione è neutra quando $[\text{H}_3\text{O}^+] = [\text{OH}^-]$, non quando il pH è 7. L'acqua pura a 100 °C ha pH 6,14 ed è perfettamente neutra. Il valore 7 e la relazione pH + pOH = 14 valgono a 25 °C.

## 3. Che cos'è un acido: tre definizioni

### 3.1 Arrhenius

La prima definizione moderna è quella di Arrhenius:

- un **acido** è una sostanza che in acqua libera ioni H⁺: **HNO₃(aq) → H⁺(aq) + NO₃⁻(aq)**
- una **base** è una sostanza che in acqua libera ioni OH⁻: **KOH(aq) → K⁺(aq) + OH⁻(aq)**

In senso più largo, è acida una sostanza che aumenta $[\text{H}^+]$ in acqua e basica una che aumenta $[\text{OH}^-]$, anche se non ha atomi di H o gruppi OH da cedere. Il diossido di carbonio è acido perché reagisce con l'acqua:

**CO₂(aq) + H₂O(l) ⇌ H₂CO₃(aq) ⇌ HCO₃⁻(aq) + H⁺(aq)**

Per questo l'acqua piovana, che scioglie la CO₂ dell'aria, ha pH intorno a 5,6 anche senza inquinamento. L'ammoniaca è basica perché strappa un protone all'acqua:

**NH₃(aq) + H₂O(l) ⇌ NH₄⁺(aq) + OH⁻(aq)**

### 3.2 Brønsted e Lowry

La definizione di Brønsted e Lowry mette al centro il passaggio del protone:

!!! tip "Da ricordare"
    Un **acido** è un donatore di protoni (H⁺). Una **base** è un accettore di protoni. Una reazione acido-base è il trasferimento di un protone da un acido a una base.

Quando un acido cede il protone, ciò che resta è la sua **base coniugata**; quando una base lo accetta, diventa il suo **acido coniugato**. Le due specie che differiscono per un protone formano una **coppia coniugata**.

**HF(aq) + H₂O(l) ⇌ F⁻(aq) + H₃O⁺(aq)**

| HF | H₂O | F⁻ | H₃O⁺ |
|---|---|---|---|
| acido | base | base coniugata di HF | acido coniugato di H₂O |

**CO₃²⁻(aq) + H₂O(l) ⇌ HCO₃⁻(aq) + OH⁻(aq)**

| CO₃²⁻ | H₂O | HCO₃⁻ | OH⁻ |
|---|---|---|---|
| base | acido | acido coniugato di CO₃²⁻ | base coniugata di H₂O |

La definizione non richiede l'acqua. Il cloruro di idrogeno gassoso e l'ammoniaca gassosa reagiscono formando un fumo bianco di cloruro d'ammonio: **HCl(g) + NH₃(g) → NH₄Cl(s)**. È una reazione acido-base di Brønsted, con il protone che passa da HCl a NH₃, anche se non c'è acqua e non si formano né H⁺ né OH⁻ liberi.

!!! tip "Da ricordare"
    Più un acido è forte, più la sua base coniugata è debole, e viceversa. HCl cede il protone con grande facilità, e Cl⁻ non ha quasi alcuna tendenza a riprenderlo.

**Sostanze anfotere.** Alcune specie possono comportarsi da acido o da base a seconda di chi hanno davanti. L'acqua è l'esempio tipico: con HF fa da base e diventa H₃O⁺, con CO₃²⁻ fa da acido e diventa OH⁻. Anche lo ione idrogenocarbonato è anfotero: può cedere un protone e diventare CO₃²⁻, o accettarlo e diventare H₂CO₃. Di solito sono anfotere le specie che hanno un atomo di H legato a un atomo molto elettronegativo e, insieme, una coppia di elettroni libera.

### 3.3 Lewis

La definizione più generale è quella di G. N. Lewis (1875-1946), che guarda agli elettroni invece che ai protoni:

- un **acido di Lewis** è una specie che può accettare una coppia di elettroni;
- una **base di Lewis** è una specie che può cedere una coppia di elettroni non impegnata in legami.

Reagendo, acido e base formano un legame covalente **dativo**, in cui tutti e due gli elettroni vengono dalla base. Il trifluoruro di boro, con il boro che ha solo sei elettroni di valenza, accetta un doppietto dallo ione fluoruro: **BF₃ + F⁻ → BF₄⁻**. Lo ione argento lega due molecole di ammoniaca attraverso i doppietti liberi dell'azoto: **Ag⁺(aq) + 2 NH₃(aq) → [Ag(NH₃)₂]⁺(aq)**. In nessuna delle due reazioni passa un protone.

Le tre definizioni sono sempre più larghe. Ogni acido di Arrhenius è un acido di Brønsted. Ogni base di Brønsted è una base di Lewis, perché per legare un protone serve un doppietto libero. Lewis include in più reazioni senza protoni, come quelle degli ioni metallici con le molecole che li circondano. La definizione di Lewis vale anche nei solventi diversi dall'acqua e senza solvente.

## 4. Acidi e basi forti

### 4.1 Quali sono

Un acido o una base **forte** in acqua si dissocia in modo praticamente completo: l'equilibrio è così spostato a destra che si scrive con una freccia sola.

| Acidi forti | Basi forti |
|---|---|
| HCl, acido cloridrico | NaOH, idrossido di sodio |
| HBr, acido bromidrico | KOH, idrossido di potassio |
| HI, acido iodidrico | LiOH, idrossido di litio |
| HNO₃, acido nitrico | Ca(OH)₂, idrossido di calcio |
| HClO₄, acido perclorico | Ba(OH)₂, idrossido di bario |
| H₂SO₄, acido solforico (prima dissociazione) | Mg(OH)₂, idrossido di magnesio |

Gli idrossidi dei metalli alcalino-terrosi sono completamente dissociati nella parte che si scioglie, ma alcuni si sciolgono poco. L'idrossido di magnesio è il caso estremo: la sua sospensione in acqua, il «latte di magnesia» usato come antiacido, è solo debolmente basica (pH circa 10), perché la quantità disciolta è minima (vedi [Solubilità e Kps](../chimica/25-solubilita-e-kps.md#22-la-forma-generale)).

### 4.2 Il calcolo del pH

Per un acido forte monoprotico di concentrazione $C_a$, $[\text{H}_3\text{O}^+] = C_a$: gli ioni prodotti dall'acqua sono trascurabili. Per una base forte, $[\text{OH}^-]$ è la concentrazione della base moltiplicata per il numero di OH⁻ che libera ogni unità di formula; si calcola il pOH e poi il pH.

| Soluzione | Calcolo | pH |
|---|---|---|
| HNO₃ 0,0050 M | $[\text{H}_3\text{O}^+] = 0{,}0050$ M | 2,30 |
| KOH 0,025 M | $[\text{OH}^-] = 0{,}025$ M, pOH = 1,60 | 12,40 |
| Ba(OH)₂ 0,0150 M | $[\text{OH}^-] = 2 \times 0{,}0150 = 0{,}0300$ M, pOH = 1,52 | 12,48 |

### Esempio svolto

**Testo.** Si diluiscono 10,0 mL di acido nitrico concentrato al 65,0 % in massa (densità 1,39 g/mL) fino a 500 mL. Calcolare il pH.

**Svolgimento.** Massa della soluzione concentrata: $10{,}0\ \text{mL} \times 1{,}39\ \text{g/mL} = 13{,}9$ g. Massa di HNO₃: $13{,}9 \times 0{,}650 = 9{,}04$ g. Moli: $9{,}04/63{,}01 = 0{,}143$ mol. Nella diluizione le moli non cambiano:

$$[\text{H}_3\text{O}^+] = [\text{HNO}_3] = \frac{0{,}143\ \text{mol}}{0{,}500\ \text{L}} = 0{,}287\ \text{M} \qquad \text{pH} = -\log 0{,}287 = 0{,}54$$

**Risultato.** pH = 0,54.

Il pH può anche essere negativo: una soluzione con $[\text{H}_3\text{O}^+] = 2{,}0$ M ha pH = −0,30. Per concentrazioni così alte, però, il pH calcolato dalla molarità è solo indicativo, perché gli ioni non si comportano più in modo ideale.

!!! warning "Attenzione"
    Per un acido forte **molto diluito** non si può trascurare l'acqua. HCl $1{,}0\cdot10^{-8}$ M non ha pH 8, che sarebbe basico: gli H₃O⁺ dell'acido sono meno di quelli che l'acqua produce da sola. Tenendo conto di entrambi, $[\text{H}_3\text{O}^+] = 1{,}05\cdot10^{-7}$ M e il pH è 6,98, appena acido.

### 4.3 La neutralizzazione

Un acido e una base reagiscono formando un sale e acqua. Con un acido e una base forti, al di là degli ioni spettatori la reazione è sempre la stessa, l'inverso dell'autoionizzazione dell'acqua:

**H₃O⁺(aq) + OH⁻(aq) → 2 H₂O(l)**

Così agiscono gli antiacidi a base di idrossido di magnesio, che neutralizzano l'eccesso di acido cloridrico nello stomaco: **Mg(OH)₂(s) + 2 HCl(aq) → MgCl₂(aq) + 2 H₂O(l)**. Se il sale che si forma è poco solubile, precipita: l'idrossido di calcio neutralizza l'acido carbonico formando carbonato di calcio solido, **Ca(OH)₂(aq) + H₂CO₃(aq) → CaCO₃(s) + 2 H₂O(l)**.

### Esempio svolto

**Testo.** Si mescolano 40,0 mL di HCl 0,100 M con 30,0 mL di NaOH 0,120 M. Calcolare il pH.

**Svolgimento.** Moli di H₃O⁺: $0{,}0400 \times 0{,}100 = 4{,}00\cdot10^{-3}$. Moli di OH⁻: $0{,}0300 \times 0{,}120 = 3{,}60\cdot10^{-3}$. Gli OH⁻ si consumano tutti, e restano $4{,}0\cdot10^{-4}$ mol di H₃O⁺ in un volume di 70,0 mL:

$$[\text{H}_3\text{O}^+] = \frac{4{,}0\cdot10^{-4}\ \text{mol}}{0{,}0700\ \text{L}} = 5{,}7\cdot10^{-3}\ \text{M} \qquad \text{pH} = 2{,}24$$

**Risultato.** pH = 2,24: l'acido era in eccesso.

## 5. Acidi e basi deboli

### 5.1 Le costanti di dissociazione

Un acido **debole** in acqua si dissocia solo in parte, e la soluzione contiene un equilibrio fra l'acido indissociato e i suoi ioni. Per un acido generico HA:

**HA(aq) + H₂O(l) ⇌ H₃O⁺(aq) + A⁻(aq)**

$$K_a = \frac{[\text{H}_3\text{O}^+][\text{A}^-]}{[\text{HA}]}$$

$K_a$ è la **costante di dissociazione acida** (o costante di acidità). Allo stesso modo, per una base debole B:

**B(aq) + H₂O(l) ⇌ BH⁺(aq) + OH⁻(aq)**

$$K_b = \frac{[\text{BH}^+][\text{OH}^-]}{[\text{B}]}$$

Come per $K_w$, la concentrazione dell'acqua è inglobata nella costante.

Un esempio tipico è l'acido acetico, CH₃COOH, l'acido dell'aceto. È un acido carbossilico: dei suoi quattro atomi di idrogeno, solo quello del gruppo –COOH è acido. Si mescola con l'acqua in ogni proporzione, ma si dissocia pochissimo.

Per comodità si usano anche i logaritmi delle costanti:

$$\text{p}K_a = -\log K_a \qquad \text{p}K_b = -\log K_b$$

Più $K_a$ è grande, cioè più p$K_a$ è piccolo, più l'acido è forte.

| Forza | $K_a$ (o $K_b$) |
|---|---|
| forte | > 1 |
| moderatamente forte | da 10⁻³ a 1 |
| debole | < 10⁻³ |

| Acido | $K_a$ a 25 °C | p$K_a$ | Base | $K_b$ a 25 °C | p$K_b$ |
|---|---|---|---|---|---|
| HSO₄⁻ | 1,2·10⁻² | 1,92 | metilammina, CH₃NH₂ | 4,4·10⁻⁴ | 3,36 |
| H₃PO₄ | 7,5·10⁻³ | 2,12 | ammoniaca, NH₃ | 1,79·10⁻⁵ | 4,75 |
| HF | 6,8·10⁻⁴ | 3,17 | piridina, C₅H₅N | 1,7·10⁻⁹ | 8,77 |
| HNO₂ | 4,5·10⁻⁴ | 3,35 | anilina, C₆H₅NH₂ | 4,3·10⁻¹⁰ | 9,37 |
| HCOOH, acido formico | 1,8·10⁻⁴ | 3,74 | | | |
| CH₃COOH, acido acetico | 1,76·10⁻⁵ | 4,75 | | | |
| H₂CO₃ | 4,3·10⁻⁷ | 6,37 | | | |
| HClO | 3,0·10⁻⁸ | 7,52 | | | |
| NH₄⁺ | 5,6·10⁻¹⁰ | 9,25 | | | |
| HCN | 4,9·10⁻¹⁰ | 9,31 | | | |

### 5.2 Ka e Kb di una coppia coniugata

Per un acido e la sua base coniugata, per esempio NH₄⁺ e NH₃, moltiplicando le due costanti si ottiene:

$$K_a \cdot K_b = \frac{[\text{NH}_3][\text{H}_3\text{O}^+]}{[\text{NH}_4^+]}\cdot\frac{[\text{NH}_4^+][\text{OH}^-]}{[\text{NH}_3]} = [\text{H}_3\text{O}^+][\text{OH}^-] = K_w$$

cioè p$K_a$ + p$K_b$ = 14,00 a 25 °C. È la regola «più forte l'acido, più debole la base coniugata» scritta in numeri. Dalla tabella: $K_a$ di NH₄⁺ è $1{,}0\cdot10^{-14}/1{,}79\cdot10^{-5} = 5{,}6\cdot10^{-10}$. Questa relazione è la chiave dell'idrolisi dei sali (vedi [Idrolisi, tamponi e indicatori](../chimica/27-idrolisi-tamponi-indicatori.md)).

## 6. Il pH di un acido o di una base debole

### 6.1 Il metodo

Si imposta una tabella Inizio-Variazione-Equilibrio. Per un acido HA di concentrazione iniziale $C_a$, se all'equilibrio se ne sono dissociate $x$ mol/L:

| | HA | H₃O⁺ | A⁻ |
|---|---|---|---|
| Inizio | $C_a$ | ≈ 0 | 0 |
| Variazione | $-x$ | $+x$ | $+x$ |
| Equilibrio | $C_a - x$ | $x$ | $x$ |

$$K_a = \frac{x^2}{C_a - x}$$

Si trascurano gli H₃O⁺ prodotti dall'acqua, che sono molto meno di quelli dell'acido.

### 6.2 L'approssimazione

Se l'acido è debole e non troppo diluito, $x$ è molto più piccolo di $C_a$, e al denominatore si può scrivere $C_a - x \approx C_a$:

$$[\text{H}_3\text{O}^+] \approx \sqrt{K_a\,C_a} \qquad\qquad [\text{OH}^-] \approx \sqrt{K_b\,C_b}$$

!!! tip "Da ricordare"
    L'approssimazione si controlla alla fine: regge se $x$ è minore del 5 % della concentrazione iniziale. Se è maggiore, si risolve l'equazione di secondo grado $x^2 + K_a x - K_a C_a = 0$ e si prende la radice positiva.

### Esempio svolto

**Testo.** Calcolare il pH di una soluzione di acido ipocloroso, HClO, 0,050 M ($K_a = 3{,}0\cdot10^{-8}$).

**Svolgimento.** Con l'approssimazione:

$$x = \sqrt{3{,}0\cdot10^{-8} \times 0{,}050} = 3{,}9\cdot10^{-5}\ \text{M}$$

$x$ è lo 0,08 % di 0,050: l'approssimazione è ottima. pH $= -\log(3{,}9\cdot10^{-5}) = 4{,}41$.

**Risultato.** pH = 4,41.

### Esempio svolto

**Testo.** Calcolare il pH di una soluzione di acido fluoridrico 0,10 M ($K_a = 6{,}8\cdot10^{-4}$).

**Svolgimento.** Con l'approssimazione, $x = \sqrt{6{,}8\cdot10^{-4} \times 0{,}10} = 8{,}2\cdot10^{-3}$ M, che è l'8 % di 0,10: troppo. Si risolve l'equazione completa:

$$x^2 + 6{,}8\cdot10^{-4}\,x - 6{,}8\cdot10^{-5} = 0 \quad\Rightarrow\quad x = \frac{-6{,}8\cdot10^{-4} + \sqrt{(6{,}8\cdot10^{-4})^2 + 4 \times 6{,}8\cdot10^{-5}}}{2} = 7{,}9\cdot10^{-3}\ \text{M}$$

**Risultato.** pH $= -\log(7{,}9\cdot10^{-3}) = 2{,}10$. Con l'approssimazione si sarebbe trovato 2,08: la differenza è piccola sul pH, ma la concentrazione di H₃O⁺ sarebbe sbagliata del 4 %.

### Esempio svolto

**Testo.** Calcolare il pH di una soluzione di metilammina 0,20 M ($K_b = 4{,}4\cdot10^{-4}$).

**Svolgimento.** **CH₃NH₂(aq) + H₂O(l) ⇌ CH₃NH₃⁺(aq) + OH⁻(aq)**. Con l'approssimazione, $[\text{OH}^-] = \sqrt{4{,}4\cdot10^{-4} \times 0{,}20} = 9{,}4\cdot10^{-3}$ M, il 4,7 % di 0,20: al limite, ma accettabile (l'equazione completa dà $9{,}2\cdot10^{-3}$ M). pOH = 2,03.

**Risultato.** pH = 14,00 − 2,03 = 11,97.

### 6.3 La percentuale di ionizzazione

Una misura di quanto è dissociato un acido debole è la **percentuale di ionizzazione**:

$$\%\ \text{ionizzazione} = \frac{[\text{H}_3\text{O}^+]_{eq}}{[\text{HA}]_{iniziale}} \times 100$$

A parità di concentrazione, più l'acido è forte, più la percentuale è grande. Ma per uno stesso acido la percentuale **cresce diluendo**: è il principio di Le Chatelier, perché nella dissociazione da una particella se ne formano due. Per l'acido formico:

| Concentrazione | pH | % ionizzazione |
|---|---|---|
| 1,0 M | 1,88 | 1,3 % |
| 0,10 M | 2,38 | 4,2 % |
| 0,010 M | 2,90 | 13 % |
| 0,0010 M | 3,46 | 34 % |

!!! warning "Attenzione"
    Non ha senso dire che un certo acido debole «è dissociato al 5 %» senza dire a quale concentrazione. La percentuale di ionizzazione non è una proprietà dell'acido: lo è $K_a$.

## 7. Gli acidi poliprotici

Gli acidi che possono cedere un solo protone sono **monoprotici** (HCl, HNO₃, CH₃COOH); quelli che ne possono cedere più di uno sono **poliprotici**: diprotici con due (H₂SO₄, H₂CO₃, H₂S), triprotici con tre (H₃PO₄). I protoni si staccano uno alla volta, ognuno con la sua costante:

**H₃PO₄ + H₂O ⇌ H₂PO₄⁻ + H₃O⁺** $\quad K_{a1} = 7{,}5\cdot10^{-3}$

**H₂PO₄⁻ + H₂O ⇌ HPO₄²⁻ + H₃O⁺** $\quad K_{a2} = 6{,}2\cdot10^{-8}$

**HPO₄²⁻ + H₂O ⇌ PO₄³⁻ + H₃O⁺** $\quad K_{a3} = 4{,}8\cdot10^{-13}$

Sempre $K_{a1} > K_{a2} > K_{a3}$: togliere un protone a uno ione già negativo è più difficile che toglierlo a una molecola neutra.

| Acido | Prima dissociazione | Seconda dissociazione | Da che cosa dipende il pH |
|---|---|---|---|
| H₂SO₄ | forte | $K_{a2} = 1{,}2\cdot10^{-2}$, moderatamente forte | da entrambe |
| H₂CO₃ | $K_{a1} = 4{,}3\cdot10^{-7}$ | $K_{a2} = 4{,}8\cdot10^{-11}$ | solo dalla prima |
| H₂S | $K_{a1} = 1{,}0\cdot10^{-7}$ | piccolissima | solo dalla prima |

Quando $K_{a1}$ è molto più grande di $K_{a2}$, la seconda dissociazione aggiunge una quantità trascurabile di H₃O⁺, e il pH si calcola come per un acido monoprotico. Per H₂CO₃ 0,020 M: $[\text{H}_3\text{O}^+] = \sqrt{4{,}3\cdot10^{-7} \times 0{,}020} = 9{,}3\cdot10^{-5}$ M, pH = 4,03. La concentrazione di CO₃²⁻ che si forma nella seconda dissociazione risulta circa uguale a $K_{a2}$, $4{,}8\cdot10^{-11}$ M.

### Esempio svolto

**Testo.** Calcolare il pH dell'acido solforico 0,010 M.

**Svolgimento.** La prima dissociazione è completa: $[\text{H}_3\text{O}^+] = [\text{HSO}_4^-] = 0{,}010$ M. La seconda, **HSO₄⁻ + H₂O ⇌ SO₄²⁻ + H₃O⁺**, parte da questi valori; se si dissociano $y$ mol/L di HSO₄⁻:

$$K_{a2} = \frac{(0{,}010 + y)\,y}{0{,}010 - y} = 0{,}012 \quad\Rightarrow\quad y^2 + 0{,}022\,y - 1{,}2\cdot10^{-4} = 0 \quad\Rightarrow\quad y = 0{,}0045$$

$[\text{H}_3\text{O}^+] = 0{,}010 + 0{,}0045 = 0{,}0145$ M.

**Risultato.** pH = 1,84. Considerando solo la prima dissociazione si troverebbe 2,00; considerandole complete tutte e due, 1,70. Il valore vero sta in mezzo.

## 8. Normalità ed equivalenti

Nei calcoli sulle neutralizzazioni si usa a volte una unità di concentrazione che tiene conto di quanti H⁺ o OH⁻ può scambiare ogni unità di formula.

- Il **peso equivalente** (PE) è la massa molare divisa per $n$, il numero di H⁺ che l'acido può cedere o di OH⁻ che la base può liberare.
- Il numero di **equivalenti** è la massa divisa per il peso equivalente; vale $n$ volte il numero di moli.
- La **normalità** N è il numero di equivalenti in un litro di soluzione (eq/L): $N = n \cdot M$.

| Sostanza | n | Peso equivalente | Soluzione 0,10 M |
|---|---|---|---|
| HNO₃ | 1 | 63,01 g/eq | 0,10 N |
| H₂SO₄ | 2 | 49,04 g/eq | 0,20 N |
| H₃PO₄ (neutralizzato del tutto) | 3 | 32,66 g/eq | 0,30 N |
| KOH | 1 | 56,11 g/eq | 0,10 N |
| Ba(OH)₂ | 2 | 85,67 g/eq | 0,20 N |

Il vantaggio è che **un equivalente di acido neutralizza esattamente un equivalente di base**, qualunque essi siano. Alla neutralizzazione completa:

$$N_a \cdot V_a = N_b \cdot V_b$$

senza dover pensare ai coefficienti della reazione.

## 9. Le titolazioni

### 9.1 Come si fa

Una **titolazione** acido-base serve a trovare la concentrazione incognita di un acido o di una base. Per titolare un acido:

1. si misura con precisione un volume della soluzione acida e lo si mette in una beuta, con alcune gocce di indicatore;
2. si riempie una buretta con una soluzione di base a concentrazione nota, il **titolante**;
3. si aggiunge il titolante goccia a goccia, agitando, finché l'indicatore cambia colore;
4. si legge sulla buretta il volume di titolante usato.

Il **punto equivalente** è il momento in cui la base aggiunta ha neutralizzato esattamente l'acido: nessuno dei due è in eccesso. L'indicatore, cambiando colore, segnala il **punto finale**, che se l'indicatore è scelto bene coincide con il punto equivalente. Dal volume di titolante si ricava la concentrazione cercata.

### Esempio svolto

**Testo.** 25,0 mL di una soluzione di acido solforico sono neutralizzati da 18,6 mL di NaOH 0,200 M. Calcolare la normalità e la molarità dell'acido.

**Svolgimento.** NaOH 0,200 M è anche 0,200 N. Dalla relazione fra equivalenti:

$$N_a = \frac{N_b V_b}{V_a} = \frac{0{,}200 \times 18{,}6\ \text{mL}}{25{,}0\ \text{mL}} = 0{,}149\ \text{N}$$

L'acido solforico ha $n = 2$, quindi $M = N/2 = 0{,}0744$ M. Ragionando con le moli: $0{,}0186 \times 0{,}200 = 3{,}72\cdot10^{-3}$ mol di NaOH neutralizzano la metà di moli di H₂SO₄, $1{,}86\cdot10^{-3}$ mol, in 25,0 mL.

**Risultato.** 0,149 N, cioè 0,0744 M.

### 9.2 La curva di titolazione

Misurando il pH dopo ogni aggiunta di titolante si ottiene la **curva di titolazione**. Per un acido forte titolato con una base forte, il pH sale lentamente finché l'acido è in eccesso, poi intorno al punto equivalente fa un salto di molte unità, e infine si stabilizza quando la base è in eccesso.

<figure>
<svg viewBox="0 0 440 275" width="440" role="img" aria-label="Curva di titolazione di un acido forte con una base forte" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="60" y1="15" x2="60" y2="230"/>
    <line x1="60" y1="230" x2="420" y2="230"/>
    <line x1="56" y1="230.0" x2="60" y2="230.0"/>
    <line x1="56" y1="200.0" x2="60" y2="200.0"/>
    <line x1="56" y1="170.0" x2="60" y2="170.0"/>
    <line x1="56" y1="140.0" x2="60" y2="140.0"/>
    <line x1="56" y1="110.0" x2="60" y2="110.0"/>
    <line x1="56" y1="80.0" x2="60" y2="80.0"/>
    <line x1="56" y1="50.0" x2="60" y2="50.0"/>
    <line x1="56" y1="20.0" x2="60" y2="20.0"/>
    <line x1="147.5" y1="230" x2="147.5" y2="234"/>
    <line x1="235.0" y1="230" x2="235.0" y2="234"/>
    <line x1="322.5" y1="230" x2="322.5" y2="234"/>
    <line x1="410.0" y1="230" x2="410.0" y2="234"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="60,125.0 235.0,125.0 235.0,230"/>
    <path stroke-width="2.5" d="M 60.0 215.0 L 61.8 214.9 L 63.5 214.7 L 65.2 214.6 L 67.0 214.5 L 68.8 214.3 L 70.5 214.2 L 72.2 214.1 L 74.0 214.0 L 75.8 213.8 L 77.5 213.7 L 79.2 213.6 L 81.0 213.4 L 82.8 213.3 L 84.5 213.2 L 86.2 213.0 L 88.0 212.9 L 89.8 212.8 L 91.5 212.6 L 93.2 212.5 L 95.0 212.4 L 96.8 212.2 L 98.5 212.1 L 100.2 211.9 L 102.0 211.8 L 103.8 211.7 L 105.5 211.5 L 107.2 211.4 L 109.0 211.3 L 110.8 211.1 L 112.5 211.0 L 114.2 210.8 L 116.0 210.7 L 117.8 210.5 L 119.5 210.4 L 121.2 210.2 L 123.0 210.1 L 124.8 209.9 L 126.5 209.8 L 128.2 209.6 L 130.0 209.5 L 131.8 209.3 L 133.5 209.2 L 135.2 209.0 L 137.0 208.8 L 138.8 208.7 L 140.5 208.5 L 142.2 208.4 L 144.0 208.2 L 145.8 208.0 L 147.5 207.8 L 149.2 207.7 L 151.0 207.5 L 152.8 207.3 L 154.5 207.1 L 156.2 206.9 L 158.0 206.8 L 159.8 206.6 L 161.5 206.4 L 163.2 206.2 L 165.0 206.0 L 166.8 205.8 L 168.5 205.6 L 170.2 205.3 L 172.0 205.1 L 173.8 204.9 L 175.5 204.7 L 177.2 204.4 L 179.0 204.2 L 180.8 204.0 L 182.5 203.7 L 184.2 203.4 L 186.0 203.2 L 187.8 202.9 L 189.5 202.6 L 191.2 202.3 L 193.0 202.0 L 194.8 201.7 L 196.5 201.4 L 198.2 201.0 L 200.0 200.7 L 201.8 200.3 L 203.5 199.9 L 205.2 199.5 L 207.0 199.1 L 208.8 198.6 L 210.5 198.1 L 212.2 197.6 L 214.0 197.1 L 215.8 196.5 L 217.5 195.8 L 219.2 195.1 L 221.0 194.3 L 222.8 193.4 L 224.5 192.4 L 226.2 191.1 L 228.0 189.6 L 229.9 187.5 L 230.1 187.3 L 230.3 187.0 L 230.4 186.8 L 230.6 186.5 L 230.8 186.3 L 231.0 186.0 L 231.2 185.7 L 231.3 185.4 L 231.5 185.1 L 231.7 184.7 L 231.8 184.4 L 232.0 184.0 L 232.2 183.6 L 232.4 183.2 L 232.6 182.7 L 232.7 182.2 L 232.9 181.7 L 233.1 181.1 L 233.2 180.5 L 233.4 179.8 L 233.6 179.1 L 233.8 178.2 L 233.9 177.2 L 234.1 176.0 L 234.3 174.5 L 234.5 172.7 L 234.7 170.0 L 234.8 165.5 L 235.0 125.0 L 235.2 84.5 L 235.3 80.0 L 235.5 77.4 L 235.7 75.5 L 235.9 74.0 L 236.1 72.9 L 236.2 71.9 L 236.4 71.0 L 236.6 70.2 L 236.8 69.5 L 236.9 68.9 L 237.1 68.4 L 237.3 67.8 L 237.4 67.4 L 237.6 66.9 L 237.8 66.5 L 238.0 66.1 L 238.2 65.7 L 238.3 65.4 L 238.5 65.1 L 238.7 64.8 L 238.8 64.5 L 239.0 64.2 L 239.2 63.9 L 239.4 63.6 L 239.6 63.4 L 239.7 63.1 L 239.9 62.9 L 240.1 62.7 L 240.2 62.5 L 242.0 60.6 L 243.8 59.2 L 245.5 58.0 L 247.2 57.1 L 249.0 56.2 L 250.8 55.5 L 252.5 54.8 L 254.2 54.2 L 256.0 53.7 L 257.8 53.2 L 259.5 52.8 L 261.2 52.3 L 263.0 52.0 L 264.8 51.6 L 266.5 51.2 L 268.2 50.9 L 270.0 50.6 L 271.8 50.3 L 273.5 50.1 L 275.2 49.8 L 277.0 49.6 L 278.8 49.3 L 280.5 49.1 L 282.2 48.9 L 284.0 48.7 L 285.8 48.5 L 287.5 48.3 L 289.2 48.1 L 291.0 47.9 L 292.8 47.7 L 294.5 47.6 L 296.2 47.4 L 298.0 47.2 L 299.8 47.1 L 301.5 47.0 L 303.2 46.8 L 305.0 46.7 L 306.8 46.5 L 308.5 46.4 L 310.2 46.3 L 312.0 46.2 L 313.8 46.0 L 315.5 45.9 L 317.2 45.8 L 319.0 45.7 L 320.8 45.6 L 322.5 45.5 L 324.2 45.4 L 326.0 45.3 L 327.8 45.2 L 329.5 45.1 L 331.2 45.0 L 333.0 44.9 L 334.8 44.8 L 336.5 44.7 L 338.2 44.6 L 340.0 44.6 L 341.8 44.5 L 343.5 44.4 L 345.2 44.3 L 347.0 44.2 L 348.8 44.2 L 350.5 44.1 L 352.2 44.0 L 354.0 43.9 L 355.8 43.9 L 357.5 43.8 L 359.2 43.7 L 361.0 43.7 L 362.8 43.6 L 364.5 43.5 L 366.2 43.5 L 368.0 43.4 L 369.8 43.3 L 371.5 43.3 L 373.2 43.2 L 375.0 43.2 L 376.8 43.1 L 378.5 43.0 L 380.2 43.0 L 382.0 42.9 L 383.8 42.9 L 385.5 42.8 L 387.2 42.8 L 389.0 42.7 L 390.8 42.7 L 392.5 42.6 L 394.2 42.6 L 396.0 42.5 L 397.8 42.5 L 399.5 42.4 L 401.2 42.4 L 403.0 42.3 L 404.8 42.3 L 406.5 42.2 L 408.2 42.2 L 410.0 42.2"/>
  </g>
  <circle cx="235.0" cy="125.0" r="4" fill="currentColor"/>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="10" y="12">pH</text>
    <text x="52" y="234.0" text-anchor="end">0</text>
    <text x="52" y="204.0" text-anchor="end">2</text>
    <text x="52" y="174.0" text-anchor="end">4</text>
    <text x="52" y="144.0" text-anchor="end">6</text>
    <text x="52" y="114.0" text-anchor="end">8</text>
    <text x="52" y="84.0" text-anchor="end">10</text>
    <text x="52" y="54.0" text-anchor="end">12</text>
    <text x="52" y="24.0" text-anchor="end">14</text>
    <text x="60.0" y="247" text-anchor="middle">0</text>
    <text x="147.5" y="247" text-anchor="middle">25</text>
    <text x="235.0" y="247" text-anchor="middle">50</text>
    <text x="322.5" y="247" text-anchor="middle">75</text>
    <text x="410.0" y="247" text-anchor="middle">100</text>
    <text x="420" y="266" text-anchor="end">volume di NaOH aggiunto (mL)</text>
    <text x="245.0" y="129.0">punto equivalente, pH 7</text>
  </g>
</svg>
<figcaption>Titolazione di 50,0 mL di HCl 0,100 M con NaOH 0,100 M, calcolata punto per punto. Vicino al punto equivalente, una sola goccia di base fa saltare il pH di diverse unità.</figcaption>
</figure>

Al punto equivalente di una titolazione acido forte-base forte la soluzione contiene solo un sale neutro, come NaCl, e il pH è 7. Con un acido o una base deboli il punto equivalente cade a un pH diverso da 7, e la scelta dell'indicatore cambia: se ne parla in [Idrolisi, tamponi e indicatori](../chimica/27-idrolisi-tamponi-indicatori.md).

---

## Esercizi

### Acqua, pH e definizioni

1. Una soluzione ha pH 4,50. Calcola $[\text{H}_3\text{O}^+]$, $[\text{OH}^-]$ e pOH.

    ??? question "Soluzione"
        $[\text{H}_3\text{O}^+] = 10^{-4{,}50} = 3{,}2\cdot10^{-5}$ M; pOH = 9,50; $[\text{OH}^-] = 3{,}2\cdot10^{-10}$ M.

2. Calcola il pH di una soluzione in cui $[\text{H}_3\text{O}^+] = 2{,}0$ M.

    ??? question "Soluzione"
        pH $= -\log 2{,}0 = -0{,}30$. Un pH negativo è possibile per acidi forti concentrati.

3. Indica le coppie coniugate in **HCl + H₂O ⇌ Cl⁻ + H₃O⁺** e in **NH₃ + H₂O ⇌ NH₄⁺ + OH⁻**. Perché l'acqua è anfotera?

    ??? question "Soluzione"
        HCl/Cl⁻ e H₃O⁺/H₂O; NH₄⁺/NH₃ e H₂O/OH⁻. L'acqua fa da base con HCl (accetta un protone) e da acido con NH₃ (lo cede).

4. In **NH₃ + BF₃ → H₃N–BF₃**, chi è l'acido e chi la base di Lewis?

    ??? question "Soluzione"
        NH₃ è la base, perché dona il doppietto libero dell'azoto; BF₃ è l'acido, perché lo accetta sul boro, che ha solo sei elettroni di valenza.

5. A 37 °C $K_w = 2{,}4\cdot10^{-14}$. Una soluzione a quella temperatura ha pH 7,00: è acida, neutra o basica?

    ??? question "Soluzione"
        A 37 °C la neutralità è a pH 6,81 ($[\text{H}_3\text{O}^+] = \sqrt{2{,}4\cdot10^{-14}} = 1{,}55\cdot10^{-7}$ M). Con pH 7,00, $[\text{H}_3\text{O}^+] = 1{,}0\cdot10^{-7}$ M è minore di $[\text{OH}^-] = 2{,}4\cdot10^{-7}$ M: la soluzione è leggermente basica.

### Acidi e basi forti

1. Calcola il pH di: HCl 0,02 M; NaOH 0,04 M; Ca(OH)₂ 0,022 M; HNO₃ 1,0·10⁻³ M.

    ??? question "Soluzione"
        1,70; 12,60 (pOH 1,40); 12,64 ($[\text{OH}^-] = 0{,}044$ M, pOH 1,36); 3,00.

2. Calcola il pH di una soluzione di Ba(OH)₂ 0,0025 M.

    ??? question "Soluzione"
        $[\text{OH}^-] = 2 \times 0{,}0025 = 0{,}0050$ M; pOH = 2,30; pH = 11,70.

3. Si mescolano 60,0 mL di HBr 0,0200 M e 40,0 mL di NaOH 0,0350 M. Qual è il pH della soluzione finale?

    ??? question "Soluzione"
        H₃O⁺: $1{,}20\cdot10^{-3}$ mol; OH⁻: $1{,}40\cdot10^{-3}$ mol. Restano $2{,}0\cdot10^{-4}$ mol di OH⁻ in 100,0 mL: $[\text{OH}^-] = 2{,}0\cdot10^{-3}$ M, pOH = 2,70, pH = 11,30.

4. Si mescolano 150 mL di HCl 0,50 M e 350 mL di HCl 0,20 M. Calcola il pH.

    ??? question "Soluzione"
        Moli di HCl: $0{,}075 + 0{,}070 = 0{,}145$ mol in 0,500 L: 0,29 M. pH = 0,54.

5. Quanti millilitri di acido nitrico al 65,0 % in massa (d = 1,39 g/mL) servono per preparare 5,00 L di una soluzione a pH 1,50?

    ??? question "Soluzione"
        $[\text{H}_3\text{O}^+] = 10^{-1{,}50} = 0{,}0316$ M; in 5,00 L ci sono 0,158 mol di HNO₃, cioè $0{,}158 \times 63{,}01 = 9{,}96$ g. Massa di soluzione: $9{,}96/0{,}650 = 15{,}3$ g; volume: $15{,}3/1{,}39 = 11{,}0$ mL.

### Acidi e basi deboli

1. Calcola il pH dell'acido acetico 0,10 M ($K_a$ = 1,76·10⁻⁵) e la sua percentuale di ionizzazione. Confrontala con quella a 1,00 M.

    ??? question "Soluzione"
        A 0,10 M: $x \approx 1{,}32\cdot10^{-3}$ M, pH ≈ 2,88, ionizzazione 1,3 %. A 1,00 M: $x = 4{,}19\cdot10^{-3}$ M, pH 2,38, ionizzazione 0,42 %. Diluendo, la percentuale cresce.

2. Calcola il pH dell'ammoniaca 1,00 M e 0,100 M ($K_b$ = 1,79·10⁻⁵).

    ??? question "Soluzione"
        1,00 M: $[\text{OH}^-] = 4{,}2\cdot10^{-3}$ M, pOH 2,37, pH 11,63. 0,100 M: $[\text{OH}^-] = 1{,}34\cdot10^{-3}$ M, pOH 2,87, pH 11,13.

3. Quale acido è più forte: quello con p$K_a$ = 3,2 o quello con p$K_a$ = 4,8?

    ??? question "Soluzione"
        Quello con p$K_a$ = 3,2: p$K_a$ più basso vuol dire $K_a$ più grande.

4. Che concentrazione deve avere una soluzione di acido acetico ($K_a$ = 1,76·10⁻⁵) per avere pH 3,00?

    ??? question "Soluzione"
        $x = [\text{H}_3\text{O}^+] = 1{,}0\cdot10^{-3}$ M. Da $K_a = x^2/(C - x)$: $C = x^2/K_a + x = 1{,}0\cdot10^{-6}/1{,}76\cdot10^{-5} + 1{,}0\cdot10^{-3} = 0{,}058$ M.

5. Una soluzione di acido nitroso 0,050 M ha pH 2,35. Calcola $K_a$ e la percentuale di ionizzazione.

    ??? question "Soluzione"
        $x = 10^{-2{,}35} = 4{,}47\cdot10^{-3}$ M. $K_a = x^2/(0{,}050 - x) = 2{,}0\cdot10^{-5}/0{,}0455 = 4{,}4\cdot10^{-4}$. Ionizzazione: $4{,}47\cdot10^{-3}/0{,}050 = 8{,}9$ %.

### Normalità e titolazioni

1. Che normalità ha una soluzione 0,10 M di H₂SO₄? E una 0,050 M di Ca(OH)₂?

    ??? question "Soluzione"
        0,20 N; 0,10 N.

2. 25,0 mL di HCl sono neutralizzati da 20,0 mL di NaOH 0,100 M. Qual è la molarità dell'HCl?

    ??? question "Soluzione"
        Moli di NaOH $= 2{,}00\cdot10^{-3}$ = moli di HCl. $2{,}00\cdot10^{-3}/0{,}0250 = 0{,}0800$ M.

3. Quanti millilitri di Ba(OH)₂ 0,0500 M servono per neutralizzare 30,0 mL di HNO₃ 0,120 M?

    ??? question "Soluzione"
        Ba(OH)₂ 0,0500 M è 0,100 N. $V_b = N_a V_a/N_b = 0{,}120 \times 30{,}0/0{,}100 = 36{,}0$ mL.

---

!!! note "Vedi anche"
    - [Idrolisi, tamponi e indicatori](../chimica/27-idrolisi-tamponi-indicatori.md) — il pH delle soluzioni dei sali, le soluzioni tampone e la scelta dell'indicatore.
    - [Solubilità e Kps](../chimica/25-solubilita-e-kps.md#63-solubilita-e-ph) — come il pH cambia la solubilità dei sali.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md) — le costanti di equilibrio e le tabelle di calcolo.
