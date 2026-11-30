# Idrolisi, tamponi e indicatori

Sciogliere un sale in acqua non dà sempre una soluzione neutra: il bicarbonato rende l'acqua basica, il cloruro d'ammonio la rende acida. Questo capitolo spiega perché, introduce le soluzioni tampone, che mantengono il pH quasi costante anche quando si aggiunge un acido o una base, e mostra come funzionano gli indicatori che cambiano colore con il pH. Si chiude tornando alle titolazioni, con la scelta dell'indicatore giusto.

!!! note "Prerequisiti"
    - [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md#5-acidi-e-basi-deboli): Ka, Kb e la relazione Ka · Kb = Kw.
    - [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md#6-il-ph-di-un-acido-o-di-una-base-debole): il calcolo del pH di un acido o di una base debole.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md#82-concentrazioni): l'effetto di una variazione di concentrazione su un equilibrio.

---

## 1. L'idrolisi dei sali

### 1.1 Gli ioni possono essere acidi o basi

I sali sono elettroliti forti: in acqua si dissociano completamente nei loro ioni. Gli ioni però non sono sempre spettatori. Se uno di essi è la base coniugata di un acido debole, o l'acido coniugato di una base debole, reagisce con l'acqua scambiando un protone e cambia il pH. Questa reazione si chiama **idrolisi**.

| Il sale deriva da | Esempi | Che cosa reagisce con l'acqua | pH |
|---|---|---|---|
| acido forte e base forte | NaNO₃, KBr, NaCl | nessuno dei due ioni | neutro, 7 |
| acido debole e base forte | NaF, CH₃COONa, KCN, Na₂CO₃ | l'anione | basico, > 7 |
| acido forte e base debole | NH₄Cl, NH₄NO₃ | il catione | acido, < 7 |
| acido debole e base debole | CH₃COONH₄, NH₄F, NH₄CN | tutti e due | dipende dalle costanti |

Gli ioni dei metalli alcalini e alcalino-terrosi (Na⁺, K⁺, Ca²⁺) e gli anioni degli acidi forti (Cl⁻, Br⁻, NO₃⁻, ClO₄⁻) sono acidi o basi coniugati di specie fortissime: la loro tendenza a cedere o accettare protoni è nulla, e non idrolizzano.

### 1.2 Idrolisi basica

Nel fluoruro di sodio, Na⁺ non reagisce, mentre F⁻ è la base coniugata dell'acido fluoridrico, che è debole. F⁻ strappa protoni all'acqua e libera OH⁻:

**F⁻(aq) + H₂O(l) ⇌ HF(aq) + OH⁻(aq)**

$$K_h = \frac{[\text{HF}][\text{OH}^-]}{[\text{F}^-]}$$

La **costante di idrolisi** $K_h$ è semplicemente la $K_b$ dello ione fluoruro. Di solito non si trova nelle tabelle, ma si calcola: moltiplicando numeratore e denominatore per $[\text{H}_3\text{O}^+]$,

$$K_h = \frac{[\text{HF}]}{[\text{F}^-][\text{H}_3\text{O}^+]}\cdot[\text{H}_3\text{O}^+][\text{OH}^-] = \frac{K_w}{K_a}$$

### Esempio svolto

**Testo.** Calcolare il pH di una soluzione di fluoruro di sodio 0,10 M ($K_a$ di HF = 6,8·10⁻⁴).

**Svolgimento.** $K_h = 1{,}0\cdot10^{-14}/6{,}8\cdot10^{-4} = 1{,}5\cdot10^{-11}$. Lo ione fluoruro è una base debolissima, e si usa l'approssimazione delle basi deboli:

$$[\text{OH}^-] = \sqrt{K_h\,C} = \sqrt{1{,}5\cdot10^{-11} \times 0{,}10} = 1{,}2\cdot10^{-6}\ \text{M} \qquad \text{pOH} = 5{,}92$$

**Risultato.** pH = 14,00 − 5,92 = 8,08: la soluzione è debolmente basica.

### 1.3 Idrolisi acida

Nel nitrato d'ammonio, NO₃⁻ non reagisce, mentre NH₄⁺ è l'acido coniugato dell'ammoniaca e cede un protone all'acqua:

**NH₄⁺(aq) + H₂O(l) ⇌ NH₃(aq) + H₃O⁺(aq)**

$$K_h = \frac{[\text{NH}_3][\text{H}_3\text{O}^+]}{[\text{NH}_4^+]} = \frac{K_w}{K_b}$$

Per NH₄⁺, $K_h = 1{,}0\cdot10^{-14}/1{,}79\cdot10^{-5} = 5{,}6\cdot10^{-10}$. In una soluzione di NH₄NO₃ 0,20 M: $[\text{H}_3\text{O}^+] = \sqrt{5{,}6\cdot10^{-10} \times 0{,}20} = 1{,}06\cdot10^{-5}$ M, pH = 4,98. Il nitrato d'ammonio, usato come fertilizzante, acidifica leggermente il terreno.

!!! tip "Da ricordare"
    Per l'anione di un acido debole $K_h = K_w/K_a$; per il catione di una base debole $K_h = K_w/K_b$. Più debole è l'acido o la base di partenza, più forte è l'idrolisi del suo ione.

Il carbonato di sodio, la «soda» usata un tempo per il bucato, è un esempio di idrolisi forte. Lo ione carbonato è la base coniugata di HCO₃⁻, che è un acido debolissimo ($K_{a2} = 4{,}8\cdot10^{-11}$): $K_h = 2{,}1\cdot10^{-4}$, e una soluzione 0,10 M ha pH 11,7.

### 1.4 Gli ioni metallici

Anche le soluzioni di alcuni sali di metalli, come AlCl₃, FeCl₃, ZnCl₂ o Al₂(SO₄)₃, sono acide, ma per un motivo un po' diverso. Gli ioni metallici piccoli e con carica alta attirano fortemente le molecole d'acqua che li circondano, ne polarizzano i legami O–H e rendono più facile la cessione di un protone:

**[Al(H₂O)₆]³⁺(aq) + H₂O(l) ⇌ [Al(OH)(H₂O)₅]²⁺(aq) + H₃O⁺(aq)**

Lo ione idratato si comporta da acido debole, con una $K_a$ simile a quella dell'acido acetico. Per questo il solfato di alluminio si usa per abbassare il pH del terreno delle ortensie.

### 1.5 Sali di acido debole e base debole

Quando idrolizzano tutti e due gli ioni, il pH dipende da quale idrolisi prevale. Si confronta la $K_a$ del catione con la $K_b$ dell'anione:

| Sale | $K_a$ del catione | $K_b$ dell'anione | pH |
|---|---|---|---|
| CH₃COONH₄ | NH₄⁺: 5,6·10⁻¹⁰ | CH₃COO⁻: 5,7·10⁻¹⁰ | circa 7 |
| NH₄F | NH₄⁺: 5,6·10⁻¹⁰ | F⁻: 1,5·10⁻¹¹ | acido |
| NH₄CN | NH₄⁺: 5,6·10⁻¹⁰ | CN⁻: 2,0·10⁻⁵ | basico |

Nell'acetato d'ammonio le due costanti sono quasi uguali, perché l'acido acetico e l'ammoniaca hanno quasi la stessa forza ($K_a$ e $K_b$ entrambe circa 1,8·10⁻⁵): le due idrolisi si bilanciano.

!!! warning "Attenzione"
    Lo ione cianuro, CN⁻, è una base **debole** ($K_b = 2{,}0\cdot10^{-5}$), anche se è fra le basi coniugate più forti: l'acido cianidrico da cui deriva è molto debole. In acqua solo una piccola parte di CN⁻ è protonata.

!!! info "Approfondimento"
    Lo ione idrogenocarbonato del bicarbonato di sodio, HCO₃⁻, è anfotero: può cedere un protone (diventando CO₃²⁻) o accettarlo (diventando H₂CO₃). Per un anfolita di questo tipo il pH è circa la media dei due p$K_a$: $(6{,}37 + 10{,}32)/2 = 8{,}3$, quasi indipendente dalla concentrazione. È per questo che il bicarbonato sciolto in acqua è solo debolmente basico, molto meno del carbonato.

## 2. L'effetto dello ione comune sugli acidi deboli

Il principio di Le Chatelier vale anche per gli equilibri acido-base. Nell'equilibrio dell'acido acetico,

**CH₃COOH(aq) + H₂O(l) ⇌ CH₃COO⁻(aq) + H₃O⁺(aq)**

- aggiungendo un acido forte, cioè H₃O⁺, l'equilibrio si sposta a sinistra e si forma più acido indissociato;
- aggiungendo acetato di sodio, cioè uno ione **comune** con l'equilibrio, l'equilibrio si sposta ancora a sinistra: la dissociazione dell'acido arretra.

Lo stesso vale per una base debole: aggiungendo NH₄Cl a una soluzione di ammoniaca, lo ione ammonio fa arretrare la reazione **NH₃ + H₂O ⇌ NH₄⁺ + OH⁻**, e la soluzione diventa meno basica.

L'effetto è grande. L'acido acetico 0,10 M da solo ha pH 2,88. Se la stessa soluzione contiene anche acetato di sodio 0,10 M, in $K_a$ si può porre $[\text{CH}_3\text{COO}^-] \approx [\text{CH}_3\text{COOH}] \approx 0{,}10$ M, e resta $[\text{H}_3\text{O}^+] = K_a = 1{,}76\cdot10^{-5}$ M: pH 4,75. È lo stesso fenomeno visto per la solubilità dei sali (vedi [Solubilità e Kps](../chimica/25-solubilita-e-kps.md#5-leffetto-dello-ione-comune)), e porta direttamente alle soluzioni tampone.

## 3. Le soluzioni tampone

### 3.1 Che cosa sono

!!! tip "Da ricordare"
    Una **soluzione tampone** è una soluzione il cui pH cambia pochissimo quando si aggiungono piccole quantità di acido o di base, o quando la si diluisce. Contiene:

    - un acido debole e un suo sale, cioè l'acido e la sua base coniugata (HA e A⁻), come CH₃COOH e CH₃COONa; oppure
    - una base debole e un suo sale, cioè la base e il suo acido coniugato (B e BH⁺), come NH₃ e NH₄Cl.

### 3.2 L'equazione di Henderson-Hasselbalch

In un tampone formato da un acido HA di concentrazione $C_a$ e da un suo sale di concentrazione $C_s$, l'acido è debole e la sua dissociazione è ancora più ridotta dall'effetto dello ione comune. Si può quindi porre $[\text{HA}] \approx C_a$ e $[\text{A}^-] \approx C_s$. Dalla $K_a$:

$$[\text{H}_3\text{O}^+] = K_a\,\frac{C_a}{C_s} \qquad\qquad \text{pH} = \text{p}K_a + \log\frac{C_s}{C_a}$$

La seconda forma è l'**equazione di Henderson-Hasselbalch**. Quando le concentrazioni di acido e sale sono uguali, pH = p$K_a$.

Per un tampone fatto da una base debole e dal suo sale vale la stessa equazione, usando la p$K_a$ dell'acido coniugato: per NH₃/NH₄⁺, p$K_a$ = 14,00 − 4,75 = 9,25, e pH = 9,25 + log([NH₃]/[NH₄⁺]).

### 3.3 Come funziona

Il segreto del tampone è avere insieme, in quantità paragonabili, una specie che consuma gli acidi e una che consuma le basi.

- Se si aggiunge un acido forte, gli H₃O⁺ reagiscono con la base A⁻ e formano HA: **A⁻ + H₃O⁺ → HA + H₂O**. Gli H₃O⁺ aggiunti spariscono quasi tutti.
- Se si aggiunge una base forte, gli OH⁻ reagiscono con l'acido HA: **HA + OH⁻ → A⁻ + H₂O**.

In entrambi i casi cambia solo il rapporto $C_s/C_a$, e il pH ne dipende attraverso un logaritmo: cambia poco. Anche diluendo, il rapporto resta uguale, e il pH non cambia.

### Esempio svolto

**Testo.** Si prepara 1,00 L di tampone che contiene NH₃ 0,20 M e NH₄Cl 0,20 M. Calcolare il pH del tampone, e il pH dopo l'aggiunta di 0,020 mol di NaOH. Confrontare con l'aggiunta della stessa quantità di NaOH a 1,00 L di acqua pura.

**Svolgimento.** Con concentrazioni uguali, pH = p$K_a$(NH₄⁺) = 9,25. NaOH reagisce con lo ione ammonio: **NH₄⁺ + OH⁻ → NH₃ + H₂O**. Dopo la reazione NH₄⁺ è 0,18 M e NH₃ 0,22 M:

$$\text{pH} = 9{,}25 + \log\frac{0{,}22}{0{,}18} = 9{,}25 + 0{,}09 = 9{,}34$$

In acqua pura, 0,020 mol di NaOH in 1,00 L danno $[\text{OH}^-] = 0{,}020$ M, pOH = 1,70 e pH = 12,30.

**Risultato.** Il tampone passa da pH 9,25 a 9,34; l'acqua pura da 7,00 a 12,30.

### 3.4 Preparare un tampone e il potere tamponante

Per preparare un tampone a un pH desiderato si sceglie un acido debole con p$K_a$ vicina a quel pH, e poi si regola il rapporto fra sale e acido con l'equazione di Henderson-Hasselbalch. Per un tampone a pH 9,00 con ammoniaca: $\log([\text{NH}_3]/[\text{NH}_4^+]) = 9{,}00 - 9{,}25 = -0{,}25$, quindi il rapporto è 0,56.

Il **potere tamponante** è la quantità di acido o di base che il tampone può assorbire senza che il pH cambi molto. È tanto maggiore quanto più alte sono le concentrazioni di acido e sale, ed è massimo quando le due sono uguali, cioè a pH = p$K_a$. In pratica un tampone funziona bene entro circa un'unità di pH dalla sua p$K_a$; oltre, una delle due specie è troppo scarsa.

| Coppia | p$K_a$ | Zona utile di pH |
|---|---|---|
| CH₃COOH / CH₃COO⁻ | 4,75 | 3,8-5,8 |
| H₂PO₄⁻ / HPO₄²⁻ | 7,21 | 6,2-8,2 |
| NH₄⁺ / NH₃ | 9,25 | 8,3-10,3 |
| HCO₃⁻ / CO₃²⁻ | 10,32 | 9,3-11,3 |

## 4. Il tampone del sangue

Il pH del sangue arterioso è normalmente fra 7,35 e 7,45, con un valore tipico di 7,40. Sotto 7,35 si parla di **acidosi**, sopra 7,45 di **alcalosi**; valori sotto 7,0 o sopra 7,8 non sono compatibili con la vita. Tre sistemi tampone tengono il pH in questo intervallo:

1. la coppia acido carbonico-idrogenocarbonato, H₂CO₃/HCO₃⁻, la più importante nel plasma;
2. la coppia diidrogenofosfato-idrogenofosfato, H₂PO₄⁻/HPO₄²⁻, importante dentro le cellule;
3. le proteine, con i loro gruppi acidi e basici, in particolare l'emoglobina nei globuli rossi.

Il sistema dell'acido carbonico è collegato alla CO₂ disciolta:

**CO₂(aq) + H₂O(l) ⇌ H₂CO₃(aq) ⇌ HCO₃⁻(aq) + H⁺(aq)**

Nel sangue, a 37 °C, questo equilibrio si comporta come un acido con p$K_a$ efficace di circa 6,1. A pH 7,40 l'equazione di Henderson-Hasselbalch dà un rapporto $[\text{HCO}_3^-]/[\text{CO}_2] = 10^{7{,}40 - 6{,}1} \approx 20$. Il tampone è lontano dalla sua p$K_a$, eppure funziona benissimo, perché il corpo controlla le due concentrazioni: i **polmoni** regolano la CO₂, eliminandone di più o di meno con il respiro, e i **reni** regolano l'idrogenocarbonato.

Respirando a lungo la propria aria in un sacchetto, la CO₂ nel sangue aumenta: l'equilibrio si sposta a destra e il pH scende. Al contrario, respirando troppo in fretta (iperventilazione) si elimina troppa CO₂ e il pH sale: è un'alcalosi respiratoria, che dà formicolii e capogiri.

## 5. Gli indicatori

### 5.1 Come funzionano

Un **indicatore acido-base** è un acido debole (o una base debole) in cui la forma indissociata e quella dissociata hanno colori diversi. Scrivendo l'indicatore come HIn:

**HIn(aq) + H₂O(l) ⇌ H₃O⁺(aq) + In⁻(aq)**

- In ambiente acido, l'eccesso di H₃O⁺ sposta l'equilibrio a sinistra: prevale HIn e la soluzione ha il colore della forma acida.
- In ambiente basico, gli OH⁻ consumano gli H₃O⁺ e spostano l'equilibrio a destra: prevale In⁻ e la soluzione ha il colore della forma basica.

Bastano poche gocce: l'indicatore è così diluito che non influisce sul pH della soluzione, ma ne segue le variazioni.

### 5.2 Il viraggio

Dalla costante dell'indicatore, $K_{HIn} = [\text{H}_3\text{O}^+][\text{In}^-]/[\text{HIn}]$, si ottiene:

$$\frac{[\text{In}^-]}{[\text{HIn}]} = \frac{K_{HIn}}{[\text{H}_3\text{O}^+]}$$

Il **punto di viraggio**, in cui le due forme sono in quantità uguali, è a pH = p$K_{HIn}$. L'occhio però vede un colore netto solo quando una forma è almeno dieci volte più abbondante dell'altra: il colore di HIn se $[\text{HIn}]/[\text{In}^-] > 10$, quello di In⁻ se il rapporto è minore di 0,1. L'**intervallo di viraggio**, in cui il colore cambia, è quindi largo circa due unità di pH: da p$K_{HIn}$ − 1 a p$K_{HIn}$ + 1.

| Indicatore | p$K_{HIn}$ | Intervallo di viraggio | Colore acido → basico |
|---|---|---|---|
| Metilarancio | 3,5 | 3,1-4,4 | rosso → giallo-arancio |
| Rosso di metile | 5,0 | 4,4-6,2 | rosso → giallo |
| Blu di bromotimolo | 7,1 | 6,0-7,6 | giallo → blu |
| Fenolftaleina | 9,4 | 8,2-10,0 | incolore → rosa-fucsia |

Esistono anche indicatori naturali. Il succo di cavolo rosso contiene antocianine, pigmenti che cambiano colore con il pH: rosso in ambiente acido, viola vicino alla neutralità, blu-verde e poi giallo in ambiente basico. Lo stesso fanno, in misura minore, il tè nero (che schiarisce con il limone) e i petali di molti fiori.

## 6. Titolazioni con acidi e basi deboli

### 6.1 Il punto equivalente non è sempre a pH 7

Al punto equivalente di una titolazione la soluzione contiene il sale prodotto dalla neutralizzazione, e il suo pH è quello di quel sale. Titolando l'acido acetico con NaOH, al punto equivalente c'è acetato di sodio, che per idrolisi è basico.

| Titolazione | Sale al punto equivalente | pH al punto equivalente |
|---|---|---|
| acido forte con base forte | neutro (NaCl) | 7 |
| acido debole con base forte | basico (CH₃COONa) | > 7 |
| base debole con acido forte | acido (NH₄Cl) | < 7 |

Per 50,0 mL di acido acetico 0,100 M titolati con NaOH 0,100 M, al punto equivalente il volume è raddoppiato e l'acetato è 0,0500 M: $[\text{OH}^-] = \sqrt{5{,}7\cdot10^{-10} \times 0{,}0500} = 5{,}3\cdot10^{-6}$ M, e il pH è 8,73.

<figure>
<svg viewBox="0 0 440 275" width="440" role="img" aria-label="Curve di titolazione di un acido debole e di un acido forte con intervalli di viraggio di due indicatori" style="max-width:100%;height:auto">
  <rect x="60" y="164.0" width="350" height="19.5" fill="currentColor" fill-opacity="0.12"/>
  <rect x="60" y="80.0" width="350" height="27.0" fill="currentColor" fill-opacity="0.12"/>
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
    <path stroke-width="1.5" stroke-dasharray="6 4" d="M 60.0 215.0 L 61.8 214.9 L 63.5 214.7 L 65.2 214.6 L 67.0 214.5 L 68.8 214.3 L 70.5 214.2 L 72.2 214.1 L 74.0 214.0 L 75.8 213.8 L 77.5 213.7 L 79.2 213.6 L 81.0 213.4 L 82.8 213.3 L 84.5 213.2 L 86.2 213.0 L 88.0 212.9 L 89.8 212.8 L 91.5 212.6 L 93.2 212.5 L 95.0 212.4 L 96.8 212.2 L 98.5 212.1 L 100.2 211.9 L 102.0 211.8 L 103.8 211.7 L 105.5 211.5 L 107.2 211.4 L 109.0 211.3 L 110.8 211.1 L 112.5 211.0 L 114.2 210.8 L 116.0 210.7 L 117.8 210.5 L 119.5 210.4 L 121.2 210.2 L 123.0 210.1 L 124.8 209.9 L 126.5 209.8 L 128.2 209.6 L 130.0 209.5 L 131.8 209.3 L 133.5 209.2 L 135.2 209.0 L 137.0 208.8 L 138.8 208.7 L 140.5 208.5 L 142.2 208.4 L 144.0 208.2 L 145.8 208.0 L 147.5 207.8 L 149.2 207.7 L 151.0 207.5 L 152.8 207.3 L 154.5 207.1 L 156.2 206.9 L 158.0 206.8 L 159.8 206.6 L 161.5 206.4 L 163.2 206.2 L 165.0 206.0 L 166.8 205.8 L 168.5 205.6 L 170.2 205.3 L 172.0 205.1 L 173.8 204.9 L 175.5 204.7 L 177.2 204.4 L 179.0 204.2 L 180.8 204.0 L 182.5 203.7 L 184.2 203.4 L 186.0 203.2 L 187.8 202.9 L 189.5 202.6 L 191.2 202.3 L 193.0 202.0 L 194.8 201.7 L 196.5 201.4 L 198.2 201.0 L 200.0 200.7 L 201.8 200.3 L 203.5 199.9 L 205.2 199.5 L 207.0 199.1 L 208.8 198.6 L 210.5 198.1 L 212.2 197.6 L 214.0 197.1 L 215.8 196.5 L 217.5 195.8 L 219.2 195.1 L 221.0 194.3 L 222.8 193.4 L 224.5 192.4 L 226.2 191.1 L 228.0 189.6 L 229.9 187.5 L 230.1 187.3 L 230.3 187.0 L 230.4 186.8 L 230.6 186.5 L 230.8 186.3 L 231.0 186.0 L 231.2 185.7 L 231.3 185.4 L 231.5 185.1 L 231.7 184.7 L 231.8 184.4 L 232.0 184.0 L 232.2 183.6 L 232.4 183.2 L 232.6 182.7 L 232.7 182.2 L 232.9 181.7 L 233.1 181.1 L 233.2 180.5 L 233.4 179.8 L 233.6 179.1 L 233.8 178.2 L 233.9 177.2 L 234.1 176.0 L 234.3 174.5 L 234.5 172.7 L 234.7 170.0 L 234.8 165.5 L 235.0 125.0 L 235.2 84.5 L 235.3 80.0 L 235.5 77.4 L 235.7 75.5 L 235.9 74.0 L 236.1 72.9 L 236.2 71.9 L 236.4 71.0 L 236.6 70.2 L 236.8 69.5 L 236.9 68.9 L 237.1 68.4 L 237.3 67.8 L 237.4 67.4 L 237.6 66.9 L 237.8 66.5 L 238.0 66.1 L 238.2 65.7 L 238.3 65.4 L 238.5 65.1 L 238.7 64.8 L 238.8 64.5 L 239.0 64.2 L 239.2 63.9 L 239.4 63.6 L 239.6 63.4 L 239.7 63.1 L 239.9 62.9 L 240.1 62.7 L 240.2 62.5 L 242.0 60.6 L 243.8 59.2 L 245.5 58.0 L 247.2 57.1 L 249.0 56.2 L 250.8 55.5 L 252.5 54.8 L 254.2 54.2 L 256.0 53.7 L 257.8 53.2 L 259.5 52.8 L 261.2 52.3 L 263.0 52.0 L 264.8 51.6 L 266.5 51.2 L 268.2 50.9 L 270.0 50.6 L 271.8 50.3 L 273.5 50.1 L 275.2 49.8 L 277.0 49.6 L 278.8 49.3 L 280.5 49.1 L 282.2 48.9 L 284.0 48.7 L 285.8 48.5 L 287.5 48.3 L 289.2 48.1 L 291.0 47.9 L 292.8 47.7 L 294.5 47.6 L 296.2 47.4 L 298.0 47.2 L 299.8 47.1 L 301.5 47.0 L 303.2 46.8 L 305.0 46.7 L 306.8 46.5 L 308.5 46.4 L 310.2 46.3 L 312.0 46.2 L 313.8 46.0 L 315.5 45.9 L 317.2 45.8 L 319.0 45.7 L 320.8 45.6 L 322.5 45.5 L 324.2 45.4 L 326.0 45.3 L 327.8 45.2 L 329.5 45.1 L 331.2 45.0 L 333.0 44.9 L 334.8 44.8 L 336.5 44.7 L 338.2 44.6 L 340.0 44.6 L 341.8 44.5 L 343.5 44.4 L 345.2 44.3 L 347.0 44.2 L 348.8 44.2 L 350.5 44.1 L 352.2 44.0 L 354.0 43.9 L 355.8 43.9 L 357.5 43.8 L 359.2 43.7 L 361.0 43.7 L 362.8 43.6 L 364.5 43.5 L 366.2 43.5 L 368.0 43.4 L 369.8 43.3 L 371.5 43.3 L 373.2 43.2 L 375.0 43.2 L 376.8 43.1 L 378.5 43.0 L 380.2 43.0 L 382.0 42.9 L 383.8 42.9 L 385.5 42.8 L 387.2 42.8 L 389.0 42.7 L 390.8 42.7 L 392.5 42.6 L 394.2 42.6 L 396.0 42.5 L 397.8 42.5 L 399.5 42.4 L 401.2 42.4 L 403.0 42.3 L 404.8 42.3 L 406.5 42.2 L 408.2 42.2 L 410.0 42.2"/>
    <path stroke-width="2.5" d="M 60.0 186.8 L 61.8 184.3 L 63.5 182.1 L 65.2 180.3 L 67.0 178.7 L 68.8 177.4 L 70.5 176.3 L 72.2 175.3 L 74.0 174.4 L 75.8 173.6 L 77.5 172.9 L 79.2 172.2 L 81.0 171.6 L 82.8 171.0 L 84.5 170.4 L 86.2 169.9 L 88.0 169.4 L 89.8 169.0 L 91.5 168.5 L 93.2 168.1 L 95.0 167.7 L 96.8 167.3 L 98.5 166.9 L 100.2 166.5 L 102.0 166.2 L 103.8 165.8 L 105.5 165.5 L 107.2 165.1 L 109.0 164.8 L 110.8 164.5 L 112.5 164.2 L 114.2 163.9 L 116.0 163.6 L 117.8 163.3 L 119.5 163.0 L 121.2 162.7 L 123.0 162.4 L 124.8 162.1 L 126.5 161.9 L 128.2 161.6 L 130.0 161.3 L 131.8 161.0 L 133.5 160.8 L 135.2 160.5 L 137.0 160.2 L 138.8 160.0 L 140.5 159.7 L 142.2 159.5 L 144.0 159.2 L 145.8 158.9 L 147.5 158.7 L 149.2 158.4 L 151.0 158.2 L 152.8 157.9 L 154.5 157.6 L 156.2 157.4 L 158.0 157.1 L 159.8 156.8 L 161.5 156.6 L 163.2 156.3 L 165.0 156.0 L 166.8 155.8 L 168.5 155.5 L 170.2 155.2 L 172.0 154.9 L 173.8 154.6 L 175.5 154.4 L 177.2 154.1 L 179.0 153.8 L 180.8 153.5 L 182.5 153.2 L 184.2 152.8 L 186.0 152.5 L 187.8 152.2 L 189.5 151.9 L 191.2 151.5 L 193.0 151.2 L 194.8 150.8 L 196.5 150.4 L 198.2 150.0 L 200.0 149.6 L 201.8 149.2 L 203.5 148.8 L 205.2 148.4 L 207.0 147.9 L 208.8 147.4 L 210.5 146.9 L 212.2 146.3 L 214.0 145.7 L 215.8 145.1 L 217.5 144.4 L 219.2 143.6 L 221.0 142.8 L 222.8 141.8 L 224.5 140.8 L 226.2 139.5 L 228.0 138.0 L 229.9 135.8 L 230.1 135.6 L 230.3 135.3 L 230.4 135.1 L 230.6 134.8 L 230.8 134.5 L 231.0 134.3 L 231.2 134.0 L 231.3 133.7 L 231.5 133.3 L 231.7 133.0 L 231.8 132.6 L 232.0 132.2 L 232.2 131.8 L 232.4 131.4 L 232.6 131.0 L 232.7 130.5 L 232.9 129.9 L 233.1 129.4 L 233.2 128.7 L 233.4 128.1 L 233.6 127.3 L 233.8 126.4 L 233.9 125.4 L 234.1 124.2 L 234.3 122.7 L 234.5 120.9 L 234.7 118.2 L 234.8 113.8 L 235.0 99.1 L 235.2 84.4 L 235.3 80.0 L 235.5 77.4 L 235.7 75.5 L 235.9 74.0 L 236.1 72.9 L 236.2 71.9 L 236.4 71.0 L 236.6 70.2 L 236.8 69.5 L 236.9 68.9 L 237.1 68.4 L 237.3 67.8 L 237.4 67.4 L 237.6 66.9 L 237.8 66.5 L 238.0 66.1 L 238.2 65.7 L 238.3 65.4 L 238.5 65.1 L 238.7 64.8 L 238.8 64.5 L 239.0 64.2 L 239.2 63.9 L 239.4 63.6 L 239.6 63.4 L 239.7 63.1 L 239.9 62.9 L 240.1 62.7 L 240.2 62.5 L 242.0 60.6 L 243.8 59.2 L 245.5 58.0 L 247.2 57.1 L 249.0 56.2 L 250.8 55.5 L 252.5 54.8 L 254.2 54.2 L 256.0 53.7 L 257.8 53.2 L 259.5 52.8 L 261.2 52.3 L 263.0 52.0 L 264.8 51.6 L 266.5 51.2 L 268.2 50.9 L 270.0 50.6 L 271.8 50.3 L 273.5 50.1 L 275.2 49.8 L 277.0 49.6 L 278.8 49.3 L 280.5 49.1 L 282.2 48.9 L 284.0 48.7 L 285.8 48.5 L 287.5 48.3 L 289.2 48.1 L 291.0 47.9 L 292.8 47.7 L 294.5 47.6 L 296.2 47.4 L 298.0 47.2 L 299.8 47.1 L 301.5 47.0 L 303.2 46.8 L 305.0 46.7 L 306.8 46.5 L 308.5 46.4 L 310.2 46.3 L 312.0 46.2 L 313.8 46.0 L 315.5 45.9 L 317.2 45.8 L 319.0 45.7 L 320.8 45.6 L 322.5 45.5 L 324.2 45.4 L 326.0 45.3 L 327.8 45.2 L 329.5 45.1 L 331.2 45.0 L 333.0 44.9 L 334.8 44.8 L 336.5 44.7 L 338.2 44.6 L 340.0 44.6 L 341.8 44.5 L 343.5 44.4 L 345.2 44.3 L 347.0 44.2 L 348.8 44.2 L 350.5 44.1 L 352.2 44.0 L 354.0 43.9 L 355.8 43.9 L 357.5 43.8 L 359.2 43.7 L 361.0 43.7 L 362.8 43.6 L 364.5 43.5 L 366.2 43.5 L 368.0 43.4 L 369.8 43.3 L 371.5 43.3 L 373.2 43.2 L 375.0 43.2 L 376.8 43.1 L 378.5 43.0 L 380.2 43.0 L 382.0 42.9 L 383.8 42.9 L 385.5 42.8 L 387.2 42.8 L 389.0 42.7 L 390.8 42.7 L 392.5 42.6 L 394.2 42.6 L 396.0 42.5 L 397.8 42.5 L 399.5 42.4 L 401.2 42.4 L 403.0 42.3 L 404.8 42.3 L 406.5 42.2 L 408.2 42.2 L 410.0 42.2"/>
    <polyline stroke-width="1" stroke-dasharray="2 3" points="147.5,230 147.5,158.8 60,158.8"/>
  </g>
  <circle cx="235.0" cy="99.0" r="4" fill="currentColor"/>
  <circle cx="147.5" cy="158.8" r="3.5" fill="currentColor"/>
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
    <text x="245.0" y="103.0">punto equivalente, pH 8,73</text>
    <text x="155.5" y="174.8">pH = pKa</text>
    <g font-size="11"><text x="406" y="176.0" text-anchor="end">metilarancio</text>
    <text x="64" y="92.0">fenolftaleina</text></g>
  </g>
</svg>
<figcaption>Titolazione di 50,0 mL di acido acetico 0,100 M con NaOH 0,100 M (linea continua), confrontata con quella di HCl alla stessa concentrazione (tratteggio). Le bande sono gli intervalli di viraggio del metilarancio e della fenolftaleina.</figcaption>
</figure>

La curva dell'acido debole ha tre differenze rispetto a quella dell'acido forte:

- parte da un pH più alto (2,88 invece di 1,00), perché l'acido è poco dissociato;
- nella parte centrale sale lentamente: la soluzione contiene acido acetico e acetato, cioè è un **tampone**. A metà titolazione le due specie sono in quantità uguali e il pH è uguale alla p$K_a$, 4,75. Questo dà un modo semplice per misurare la p$K_a$ di un acido;
- il salto al punto equivalente è più piccolo e spostato verso l'alto, intorno a pH 8,7.

### 6.2 Scegliere l'indicatore

Si sceglie un indicatore il cui intervallo di viraggio contenga il pH del punto equivalente, o almeno cada dentro il salto verticale della curva.

- Acido forte con base forte: il salto va da circa 4 a circa 10, e vanno bene il blu di bromotimolo, la fenolftaleina e anche il metilarancio.
- Acido debole con base forte: serve la fenolftaleina. Il metilarancio cambierebbe colore all'inizio della titolazione, molto prima del punto equivalente.
- Base debole con acido forte: servono indicatori che virano in ambiente acido, come il metilarancio o il rosso di metile.

---

## Esercizi

### Idrolisi

1. Prevedi se è acida, basica o neutra la soluzione di: NaCl, KCN, NH₄NO₃, CH₃COONa, KNO₃, NaHCO₃.

    ??? question "Soluzione"
        Neutra; basica; acida; basica; neutra; basica.

2. Calcola il pH di CH₃COONa 0,10 M e di NH₄Cl 0,10 M ($K_a$ dell'acido acetico 1,76·10⁻⁵, $K_b$ dell'ammoniaca 1,79·10⁻⁵).

    ??? question "Soluzione"
        CH₃COONa: $K_h = 1{,}0\cdot10^{-14}/1{,}76\cdot10^{-5} = 5{,}7\cdot10^{-10}$; $[\text{OH}^-] = \sqrt{5{,}7\cdot10^{-11}} = 7{,}5\cdot10^{-6}$ M; pOH 5,12; pH ≈ 8,9. NH₄Cl: $K_h = 5{,}6\cdot10^{-10}$; $[\text{H}_3\text{O}^+] = 7{,}5\cdot10^{-6}$ M; pH ≈ 5,1.

3. Calcola il pH di una soluzione di nitrito di potassio, KNO₂, 0,20 M ($K_a$ di HNO₂ = 4,5·10⁻⁴).

    ??? question "Soluzione"
        $K_h = 1{,}0\cdot10^{-14}/4{,}5\cdot10^{-4} = 2{,}2\cdot10^{-11}$; $[\text{OH}^-] = \sqrt{2{,}2\cdot10^{-11} \times 0{,}20} = 2{,}1\cdot10^{-6}$ M; pOH 5,68; pH 8,32.

4. Una soluzione di ipoclorito di sodio, NaClO, 0,050 M ha pH 10,11. Calcola la $K_a$ dell'acido ipocloroso.

    ??? question "Soluzione"
        pOH = 3,89, $[\text{OH}^-] = 1{,}29\cdot10^{-4}$ M. Per **ClO⁻ + H₂O ⇌ HClO + OH⁻**: $K_h = (1{,}29\cdot10^{-4})^2/(0{,}050 - 1{,}29\cdot10^{-4}) = 3{,}3\cdot10^{-7}$. $K_a = K_w/K_h = 3{,}0\cdot10^{-8}$.

5. Calcola il pH di una soluzione di carbonato di sodio 0,10 M ($K_{a2}$ di H₂CO₃ = 4,8·10⁻¹¹).

    ??? question "Soluzione"
        $K_h = 1{,}0\cdot10^{-14}/4{,}8\cdot10^{-11} = 2{,}1\cdot10^{-4}$; $[\text{OH}^-] = \sqrt{2{,}1\cdot10^{-5}} = 4{,}6\cdot10^{-3}$ M (il 4,6 % di 0,10: l'approssimazione regge); pOH 2,34; pH 11,66.

6. La soluzione di cianuro d'ammonio, NH₄CN, è acida o basica? ($K_a$ di HCN = 4,9·10⁻¹⁰, $K_b$ di NH₃ = 1,79·10⁻⁵.)

    ??? question "Soluzione"
        $K_a$(NH₄⁺) $= K_w/K_b = 5{,}6\cdot10^{-10}$; $K_b$(CN⁻) $= K_w/K_a = 2{,}0\cdot10^{-5}$. L'idrolisi del cianuro è molto più forte di quella dell'ammonio: la soluzione è basica.

### Tamponi

1. Calcola il pH di un tampone CH₃COOH 0,10 M / CH₃COONa 0,10 M, e il pH dopo l'aggiunta di 0,010 mol di HCl a 1 L di tampone.

    ??? question "Soluzione"
        pH = p$K_a$ = 4,75. HCl trasforma 0,010 mol di acetato in acido acetico: l'acetato scende a 0,09 M, l'acido sale a 0,11 M. pH = 4,75 + log(0,09/0,11) ≈ 4,67. La stessa quantità di HCl in 1 L d'acqua pura porterebbe il pH da 7 a 2.

2. Al tampone NH₃ 0,20 M / NH₄Cl 0,20 M dell'esempio del §3.3 (1,00 L) si aggiungono 0,020 mol di HCl invece che di NaOH. Che pH si ottiene?

    ??? question "Soluzione"
        HCl trasforma 0,020 mol di NH₃ in NH₄⁺: NH₃ 0,18 M, NH₄⁺ 0,22 M. pH = 9,25 + log(0,18/0,22) = 9,16.

3. Quanti grammi di NH₄Cl (53,49 g/mol) bisogna sciogliere in 500 mL di NH₃ 0,15 M per avere un tampone a pH 9,00?

    ??? question "Soluzione"
        $\log([\text{NH}_3]/[\text{NH}_4^+]) = 9{,}00 - 9{,}25 = -0{,}25$, quindi $[\text{NH}_4^+] = 0{,}15 \times 10^{0{,}25} = 0{,}27$ M. In 0,500 L servono 0,133 mol, cioè $0{,}133 \times 53{,}49 = 7{,}1$ g.

4. Quale coppia sceglieresti per preparare un tampone a pH 7,0: acido acetico/acetato, diidrogenofosfato/idrogenofosfato o ammonio/ammoniaca? Perché?

    ??? question "Soluzione"
        Diidrogenofosfato/idrogenofosfato, con p$K_a$ = 7,21: è la sola che ha la p$K_a$ entro un'unità da 7,0, dove il potere tamponante è grande.

5. Nel sangue di un paziente il pH è 7,20. Qual è il rapporto fra idrogenocarbonato e CO₂ disciolta, se la p$K_a$ efficace è 6,1? Si tratta di acidosi o alcalosi?

    ??? question "Soluzione"
        $[\text{HCO}_3^-]/[\text{CO}_2] = 10^{7{,}20 - 6{,}1} = 10^{1{,}1} \approx 13$, contro circa 20 nel sangue normale. pH 7,20 è sotto 7,35: acidosi.

### Indicatori e titolazioni

1. Un indicatore ha p$K_{HIn}$ = 7,1. In che intervallo di pH cambia colore?

    ??? question "Soluzione"
        Circa da 6,1 a 8,1 (p$K$ ± 1): è il caso del blu di bromotimolo.

2. Si titola una soluzione di ammoniaca con acido cloridrico. Il pH al punto equivalente è maggiore, minore o uguale a 7? Va meglio la fenolftaleina o il rosso di metile?

    ??? question "Soluzione"
        Al punto equivalente c'è cloruro d'ammonio, che per idrolisi è acido: pH minore di 7. Va meglio il rosso di metile, che vira in ambiente acido; la fenolftaleina diventerebbe incolore molto prima del punto equivalente.

3. Nella titolazione di un acido debole HA con NaOH, il pH a metà del volume equivalente è 3,85. Quanto vale la $K_a$ dell'acido?

    ??? question "Soluzione"
        A metà titolazione $[\text{HA}] = [\text{A}^-]$ e pH = p$K_a$: $K_a = 10^{-3{,}85} = 1{,}4\cdot10^{-4}$.

---

!!! note "Vedi anche"
    - [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md#9-le-titolazioni) — le titolazioni acido forte-base forte e la normalità.
    - [Solubilità e Kps](../chimica/25-solubilita-e-kps.md) — l'altro grande equilibrio in soluzione acquosa.
    - [Celle galvaniche](../chimica/28-celle-galvaniche.md) — le reazioni di trasferimento di elettroni, dopo quelle di trasferimento di protoni.
