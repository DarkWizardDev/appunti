# Equilibrio chimico

Non tutte le reazioni arrivano in fondo. In molte, mentre i reagenti si trasformano in prodotti, una parte dei prodotti torna a formare i reagenti, e dopo un po' la composizione della miscela smette di cambiare: la reazione ha raggiunto l'**equilibrio**. Questo capitolo spiega che cosa succede a livello molecolare in un equilibrio, come lo si descrive con una costante, come si calcola la composizione di una miscela all'equilibrio e come l'equilibrio risponde quando si cambiano concentrazioni, pressione o temperatura. Sono gli strumenti che servono per tutti i capitoli seguenti su solubilità, acidi e basi.

!!! note "Prerequisiti"
    - [Equazioni e stechiometria](../chimica/03-equazioni-e-stechiometria.md): rapporti stechiometrici, reagente limitante.
    - [Lo stato gassoso](../chimica/15-stato-gassoso.md#6-le-miscele-di-gas): pressioni parziali e frazioni molari.
    - [Termodinamica chimica](../chimica/22-termodinamica-chimica.md#10-lenergia-libera-di-gibbs): energia libera e spontaneità.

---

## 1. Reazioni complete e reazioni all'equilibrio

### 1.1 Reazioni che vanno a completamento

Alcune reazioni procedono da reagenti a prodotti finché uno dei reagenti, il limitante, non è esaurito, e non tornano indietro in modo apprezzabile. Sono di questo tipo le combustioni, le reazioni dei metalli alcalini con l'acqua, la dissociazione dei sali solubili in acqua:

**CH₄(g) + 2 O₂(g) → CO₂(g) + 2 H₂O(l)**

**2 Na(s) + 2 H₂O(l) → 2 NaOH(aq) + H₂(g)**

**CaCl₂(s) → Ca²⁺(aq) + 2 Cl⁻(aq)**

Si scrivono con la freccia singola →. Il simbolo (aq) indica una specie disciolta in acqua.

### 1.2 Reazioni reversibili

In molte altre reazioni, invece, i prodotti reagiscono fra loro e riformano i reagenti. Avvengono contemporaneamente due reazioni opposte, la **diretta** (da sinistra a destra) e l'**inversa** (da destra a sinistra), e si scrive la doppia freccia ⇌. Un esempio industriale è la sintesi del metanolo:

**CO(g) + 2 H₂(g) ⇌ CH₃OH(g)**

Una reazione si dice **omogenea** se reagenti e prodotti sono tutti nella stessa fase (tutti gas, o tutti in soluzione), **eterogenea** se sono presenti fasi diverse, per esempio un solido e un gas.

## 2. L'equilibrio dinamico

### 2.1 Velocità uguali, concentrazioni costanti

Si chiuda in un recipiente del tetraossido di diazoto, N₂O₄, un gas incolore. Una parte si decompone in diossido di azoto, NO₂, un gas bruno:

**N₂O₄(g) ⇌ 2 NO₂(g)**

All'inizio c'è solo N₂O₄: la reazione diretta è veloce, quella inversa non può avvenire perché di NO₂ non ce n'è. Man mano che si forma NO₂ la miscela diventa bruna, la reazione diretta rallenta (c'è meno N₂O₄) e quella inversa accelera (c'è più NO₂). A un certo punto le due velocità diventano uguali: da quel momento ogni secondo si formano tante molecole di NO₂ quante se ne ricombinano, e le concentrazioni non cambiano più. Il colore resta fisso.

<figure>
<svg viewBox="0 0 420 260" width="420" role="img" aria-label="Concentrazioni di N2O4 e NO2 in funzione del tempo fino all'equilibrio" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="60" y1="15" x2="60" y2="220"/>
    <line x1="60" y1="220" x2="390" y2="220"/>
    <path stroke-width="2.5" d="M 60.0 42.2 L 70.0 47.7 L 80.0 52.2 L 90.0 55.7 L 100.0 58.5 L 110.0 60.8 L 120.0 62.6 L 130.0 64.1 L 140.0 65.3 L 150.0 66.2 L 160.0 66.9 L 170.0 67.5 L 180.0 68.0 L 190.0 68.4 L 200.0 68.7 L 210.0 69.0 L 220.0 69.2 L 230.0 69.3 L 240.0 69.4 L 250.0 69.5 L 260.0 69.6 L 270.0 69.7 L 280.0 69.7 L 290.0 69.8 L 300.0 69.8 L 320.0 69.9 L 380.0 69.9"/>
    <path stroke-width="2.5" stroke-dasharray="7 4" d="M 60.0 220.0 L 70.0 209.0 L 80.0 200.1 L 90.0 193.0 L 100.0 187.3 L 110.0 182.8 L 120.0 179.2 L 130.0 176.3 L 140.0 173.9 L 150.0 172.1 L 160.0 170.6 L 170.0 169.4 L 180.0 168.4 L 190.0 167.6 L 200.0 167.0 L 210.0 166.5 L 220.0 166.1 L 230.0 165.8 L 240.0 165.6 L 250.0 165.4 L 260.0 165.2 L 270.0 165.1 L 280.0 165.0 L 290.0 164.9 L 300.0 164.8 L 320.0 164.7 L 380.0 164.6"/>
    <line x1="260" y1="20" x2="260" y2="220" stroke-width="1" stroke-dasharray="2 3"/>
  </g>
  <g fill="currentColor" font-family="sans-serif">
    <g font-size="12">
      <text x="4" y="24">conc. (M)</text>
      <text x="20" y="46">0,040</text>
      <text x="20" y="135">0,020</text>
      <text x="44" y="224">0</text>
      <text x="320" y="240">tempo</text>
      <text x="300" y="60">N₂O₄</text>
      <text x="300" y="156">NO₂</text>
    </g>
    <g font-size="11">
      <text x="120" y="240">verso l'equilibrio</text>
      <text x="266" y="110">equilibrio</text>
    </g>
  </g>
</svg>
<figcaption>Decomposizione di 0,0400 M di N₂O₄ a 25 °C. Dopo un certo tempo le concentrazioni diventano costanti: 0,0338 M di N₂O₄ e 0,0125 M di NO₂.</figcaption>
</figure>

!!! tip "Da ricordare"
    Un sistema è in **equilibrio chimico** quando la velocità della reazione diretta è uguale a quella della reazione inversa. Le due reazioni continuano ad avvenire, ma le concentrazioni di reagenti e prodotti non cambiano più nel tempo: è un **equilibrio dinamico**.

!!! warning "Attenzione"
    All'equilibrio sono uguali le **velocità** delle due reazioni, non le **concentrazioni** di reagenti e prodotti. Nell'esempio del grafico, all'equilibrio c'è quasi il triplo di N₂O₄ rispetto a NO₂.

### 2.2 Lo stesso equilibrio da tutte e due le parti

Se si parte dal solo NO₂, si forma N₂O₄ finché le velocità non si uguagliano, e si arriva a una miscela con le stesse proprietà di quella ottenuta partendo da N₂O₄. Lo stesso vale per la sintesi dell'ammoniaca: partendo da azoto e idrogeno o partendo dalla sola ammoniaca, alla stessa temperatura si arriva a miscele che rispettano la stessa relazione fra le concentrazioni. Questa relazione è la costante di equilibrio.

### 2.3 Un cenno alla velocità di reazione

La **velocità di reazione** è la variazione della concentrazione di un reagente o di un prodotto nell'unità di tempo. Per i reagenti la concentrazione diminuisce, e si mette un segno meno perché la velocità risulti positiva; ogni variazione si divide per il coefficiente stechiometrico, così la velocità è la stessa qualunque specie si guardi. Per N₂O₄ ⇌ 2 NO₂, nella fase iniziale:

$$v = -\frac{\Delta[\text{N}_2\text{O}_4]}{\Delta t} = \frac{1}{2}\frac{\Delta[\text{NO}_2]}{\Delta t}$$

La velocità si misura sperimentalmente e dipende dalle concentrazioni secondo una **legge cinetica**. L'argomento è sviluppato in [Cinetica chimica](../chimica/24-cinetica-chimica.md).

## 3. La costante di equilibrio

### 3.1 Dalle velocità alla costante

Nel caso di N₂O₄ ⇌ 2 NO₂, ciascuna delle due reazioni avviene in un solo passaggio, e le loro velocità sono:

$$v_{diretta} = k_d[\text{N}_2\text{O}_4] \qquad v_{inversa} = k_i[\text{NO}_2]^2$$

dove $k_d$ e $k_i$ sono costanti che dipendono solo dalla temperatura. All'equilibrio le due velocità sono uguali:

$$k_d[\text{N}_2\text{O}_4] = k_i[\text{NO}_2]^2 \quad\Rightarrow\quad \frac{[\text{NO}_2]^2}{[\text{N}_2\text{O}_4]} = \frac{k_d}{k_i} = K_c$$

Un rapporto preciso fra le concentrazioni all'equilibrio è uguale a una costante. Questo ragionamento funziona solo perché qui ciascuna reazione avviene in un passaggio unico, in cui gli esponenti della velocità coincidono con i coefficienti. La relazione però vale **sempre**, qualunque sia il meccanismo della reazione: la si dimostra in generale con la termodinamica (§6).

### 3.2 La legge dell'azione di massa

!!! tip "Da ricordare"
    **Legge dell'azione di massa.** Per una reazione all'equilibrio

    $$a\text{A} + b\text{B} \rightleftharpoons c\text{C} + d\text{D}$$

    vale, a una data temperatura:

    $$K_c = \frac{[\text{C}]^c\,[\text{D}]^d}{[\text{A}]^a\,[\text{B}]^b}$$

    Prodotti al numeratore, reagenti al denominatore, ogni concentrazione molare **all'equilibrio** elevata al proprio coefficiente stechiometrico.

La costante dipende **solo dalla temperatura**. Non dipende dalle concentrazioni iniziali, né dal fatto che si parta dai reagenti o dai prodotti, né dalla presenza di un catalizzatore.

### 3.3 Che cosa dice il valore di K

| Valore | All'equilibrio |
| --- | --- |
| $K \gg 1$ | prevalgono i prodotti: l'equilibrio è spostato a destra |
| $K \approx 1$ | reagenti e prodotti in quantità confrontabili |
| $K \ll 1$ | prevalgono i reagenti: l'equilibrio è spostato a sinistra |

I valori coprono un intervallo enorme. Per la formazione di ossido di azoto dall'aria,

**N₂(g) + O₂(g) ⇌ 2 NO(g)**

$K_c = 4{,}5 \cdot 10^{-31}$ a 25 °C: azoto e ossigeno dell'aria non reagiscono in modo apprezzabile. A 2000 K la costante sale a circa $4 \cdot 10^{-4}$, ed è per questo che i motori e i fulmini producono ossidi di azoto. All'estremo opposto, per 2 H₂(g) + O₂(g) ⇌ 2 H₂O(l) a 25 °C la costante è dell'ordine di $10^{83}$: l'acqua non si decompone spontaneamente in idrogeno e ossigeno.

Una reazione con $K$ molto grande è in pratica completa e si scrive con la freccia singola; una con $K$ molto piccola in pratica non avviene.

### 3.4 Come cambia K quando si riscrive la reazione

La costante si riferisce all'equazione così come è scritta.

- **Reazione inversa**: la costante è il reciproco. Se per N₂O₄ ⇌ 2 NO₂ vale $K$, per 2 NO₂ ⇌ N₂O₄ vale $1/K$.
- **Coefficienti moltiplicati per $n$**: la costante va elevata alla $n$. Per ½ N₂O₄ ⇌ NO₂ vale $K^{1/2}$.
- **Somma di due reazioni**: le costanti si moltiplicano.

### Esempio svolto

**Testo.** A una certa temperatura, per N₂(g) + O₂(g) ⇌ 2 NO(g) è $K_1 = 1{,}0 \cdot 10^{-5}$ e per 2 NO(g) + O₂(g) ⇌ 2 NO₂(g) è $K_2 = 4{,}0 \cdot 10^{2}$. Calcola la costante di ½ N₂(g) + O₂(g) ⇌ NO₂(g).

**Svolgimento.**

Sommando le due reazioni, NO si elimina: N₂ + 2 O₂ ⇌ 2 NO₂, con $K = K_1 K_2 = 4{,}0 \cdot 10^{-3}$. La reazione cercata ha tutti i coefficienti dimezzati:

$$K = (4{,}0 \cdot 10^{-3})^{1/2} = 0{,}063$$

**Risultato.** $K = 0{,}063$.

## 4. Kc, Kp e Kχ

Quando nell'equilibrio ci sono gas, al posto delle concentrazioni si possono usare le pressioni parziali o le frazioni molari:

$$K_p = \frac{p_C^c\, p_D^d}{p_A^a\, p_B^b} \qquad\qquad K_\chi = \frac{\chi_C^c\, \chi_D^d}{\chi_A^a\, \chi_B^b}$$

Le tre costanti sono legate dalla legge dei gas e dalla legge di Dalton. Per ogni gas $p_i = \frac{n_i}{V}RT = [i]\,RT$ e $p_i = \chi_i P$, dove $P$ è la pressione totale. Ne segue:

!!! tip "Da ricordare"
    $$K_p = K_c\,(RT)^{\Delta\nu} \qquad\qquad K_\chi = K_p\,P^{-\Delta\nu}$$

    dove $\Delta\nu = (c + d) - (a + b)$ è la variazione del numero di moli **gassose**, $R = 0{,}0821$ L·atm/(mol·K), $T$ in kelvin e $P$ in atm.

Se le moli di gas non cambiano ($\Delta\nu = 0$), le tre costanti coincidono. È il caso di H₂(g) + I₂(g) ⇌ 2 HI(g), dove ci sono 2 moli di gas da tutte e due le parti. Per la sintesi dell'ammoniaca, invece, $\Delta\nu = 2 - 4 = -2$ e $K_p = K_c\,(RT)^{-2}$.

$K_c$ e $K_p$ dipendono solo dalla temperatura; $K_\chi$, se $\Delta\nu \neq 0$, dipende anche dalla pressione totale.

### Esempio svolto

**Testo.** Per N₂O₄(g) ⇌ 2 NO₂(g) a 25 °C, $K_c = 4{,}61 \cdot 10^{-3}$. Calcola $K_p$.

**Svolgimento.**

$\Delta\nu = 2 - 1 = 1$.

$$K_p = 4{,}61 \cdot 10^{-3} \times (0{,}0821 \times 298{,}15)^1 = 0{,}113$$

**Risultato.** $K_p = 0{,}113$ (con le pressioni in atm).

## 5. Equilibri eterogenei

### 5.1 Solidi e liquidi puri non compaiono

Si consideri la decomposizione del carbonato di calcio in un recipiente chiuso:

**CaCO₃(s) ⇌ CaO(s) + CO₂(g)**

La concentrazione di un solido puro non cambia durante la reazione: cambia la sua quantità, ma non la quantità per unità di volume del solido stesso. Lo stesso vale per un liquido puro. Questi termini costanti si inglobano nella costante, e nell'espressione di $K$ restano solo le specie gassose e quelle in soluzione:

$$K_c = [\text{CO}_2] \qquad\qquad K_p = p_{CO_2}$$

Ne segue un risultato che può sorprendere: a una data temperatura la pressione della CO₂ all'equilibrio è sempre la stessa, **qualunque sia la quantità** di CaCO₃ e di CaO presenti, purché ci siano tutti e due.

Lo stesso vale per l'acqua quando è il solvente di una soluzione diluita: la sua concentrazione resta praticamente costante e non compare nella costante. È quello che si farà con gli equilibri acido-base.

### 5.2 Attività e unità di K

A rigore, nella costante di equilibrio non compaiono concentrazioni o pressioni, ma **attività**: grandezze adimensionali che indicano quanto «pesa» ciascuna specie nell'equilibrio. In una miscela ideale l'attività di un soluto è la sua concentrazione divisa per la concentrazione standard (1 M), quella di un gas la sua pressione parziale divisa per la pressione standard (1 bar, o 1 atm nelle tabelle meno recenti), e quella di un solido o un liquido puro vale 1. Per questo le costanti di equilibrio sono, a rigore, adimensionali.

Se però si calcola $K$ direttamente con concentrazioni in mol/L o pressioni in atm, rimane un'unità, (mol/L)$^{\Delta\nu}$ o atm$^{\Delta\nu}$, che si semplifica solo quando $\Delta\nu = 0$. Molti testi e molti esercizi la riportano. Le due scritture danno lo stesso numero: basta essere coerenti e usare sempre le stesse unità (mol/L per $K_c$, atm o bar per $K_p$).

## 6. Il quoziente di reazione e l'energia libera

### 6.1 Il quoziente di reazione

Se nell'espressione di $K$ si mettono le concentrazioni in un istante qualsiasi, non necessariamente all'equilibrio, si ottiene il **quoziente di reazione** $Q$. Confrontando $Q$ con $K$ si capisce in che verso evolverà il sistema.

| Confronto | Che cosa succede |
| --- | --- |
| $Q = K$ | il sistema è all'equilibrio |
| $Q < K$ | troppi reagenti rispetto all'equilibrio: la reazione procede verso destra |
| $Q > K$ | troppi prodotti: la reazione procede verso sinistra |

### Esempio svolto

**Testo.** A 25 °C un recipiente contiene N₂O₄ e NO₂, entrambi 0,0200 M. ($K_c = 4{,}61 \cdot 10^{-3}$.) Il sistema è all'equilibrio? Se no, in che verso evolve?

**Svolgimento.**

$$Q = \frac{[\text{NO}_2]^2}{[\text{N}_2\text{O}_4]} = \frac{(0{,}0200)^2}{0{,}0200} = 0{,}0200$$

$Q > K_c$: c'è troppo NO₂.

**Risultato.** Non è all'equilibrio: una parte di NO₂ si ricombina a N₂O₄ e il colore bruno si attenua.

### 6.2 Il legame con l'energia libera

La termodinamica dà la ragione profonda della legge dell'azione di massa. La variazione di energia libera di una reazione, in condizioni qualsiasi, è:

$$\Delta G = \Delta G° + RT \ln Q$$

dove $\Delta G°$ è il valore standard (vedi [Termodinamica chimica](../chimica/22-termodinamica-chimica.md#104-energia-libera-equilibrio-e-pile)). Quando $Q < K$ si ha $\Delta G < 0$ e la reazione procede verso destra; quando $Q > K$, $\Delta G > 0$ e procede verso sinistra. All'equilibrio $\Delta G = 0$ e $Q = K$, quindi:

!!! tip "Da ricordare"
    $$\Delta G° = -RT \ln K \qquad\Longleftrightarrow\qquad K = e^{-\Delta G°/RT}$$

    con $R = 8{,}314$ J/(mol·K). Un $\Delta G°$ negativo dà $K > 1$, un $\Delta G°$ positivo dà $K < 1$.

### Esempio svolto

**Testo.** Nel capitolo di termodinamica si è trovato, a 25 °C, $\Delta G° = -32{,}7$ kJ per N₂ + 3 H₂ ⇌ 2 NH₃ e $\Delta G° = +130{,}9$ kJ per CaCO₃ ⇌ CaO + CO₂. Calcola le costanti di equilibrio.

**Svolgimento.**

$$K_{NH_3} = \exp\left(\frac{32\,700}{8{,}314 \times 298{,}15}\right) = e^{13{,}19} = 5{,}4 \cdot 10^5$$

$$K_{CaCO_3} = \exp\left(-\frac{130\,900}{8{,}314 \times 298{,}15}\right) = e^{-52{,}8} = 1{,}2 \cdot 10^{-23}$$

**Risultato.** La sintesi dell'ammoniaca ha a 25 °C una costante grande, $5{,}4 \cdot 10^5$: è favorita. La decomposizione del carbonato ha $K_p = p_{CO_2} \approx 10^{-23}$ bar: a temperatura ambiente il calcare non si decompone affatto, e serve scaldarlo sopra gli 800 °C circa.

## 7. Calcolare la composizione all'equilibrio

### 7.1 La tabella Inizio-Variazione-Equilibrio

Gli esercizi chiedono di solito di trovare le concentrazioni all'equilibrio conoscendo $K$ e le quantità iniziali, oppure di ricavare $K$ da dati sperimentali. Il metodo è la tabella **I-V-E**:

1. **Inizio**: si scrivono le concentrazioni (o le moli, o le pressioni) iniziali di ogni specie.
2. **Variazione**: si chiama $x$ la quantità che reagisce. Ogni specie varia di $x$ moltiplicato per il suo coefficiente stechiometrico, con segno − se si consuma e + se si forma.
3. **Equilibrio**: si sommano le prime due righe, si sostituisce nell'espressione di $K$ e si risolve in $x$.

I coefficienti della riga V vengono dalla stechiometria. In A + B ⇌ 2 C, A e B variano di $-x$ e C di $+2x$: il 2 è il coefficiente di C, non la somma dei due $-x$.

Se dall'equazione escono due soluzioni, va presa quella **fisicamente accettabile**, cioè quella che non porta a concentrazioni negative. Non basta che $x$ sia positivo: deve anche essere minore della quantità iniziale dei reagenti che si consumano.

### Esempio svolto

**Testo.** A 25 °C l'isomerizzazione del butano in isobutano ha $K_c = 2{,}5$. In un recipiente da 1,00 L si introducono 0,500 mol di butano con un catalizzatore. Calcola le concentrazioni all'equilibrio.

**butano(g) ⇌ isobutano(g)**

**Svolgimento.**

| | butano | isobutano |
| --- | --- | --- |
| I | 0,500 | 0 |
| V | $-x$ | $+x$ |
| E | $0{,}500 - x$ | $x$ |

$$\frac{x}{0{,}500 - x} = 2{,}5 \quad\Rightarrow\quad x = 1{,}25 - 2{,}5x \quad\Rightarrow\quad x = \frac{1{,}25}{3{,}5} = 0{,}357$$

**Risultato.** [isobutano] = 0,357 M, [butano] = 0,143 M. Il rapporto fra le due è proprio 2,5.

### Esempio svolto

**Testo.** A 448 °C, per H₂(g) + I₂(g) ⇌ 2 HI(g), $K_c = 50{,}5$. In un recipiente si introducono H₂ 0,200 M e I₂ 0,100 M. Calcola le concentrazioni all'equilibrio.

**Svolgimento.**

| | H₂ | I₂ | HI |
| --- | --- | --- | --- |
| I | 0,200 | 0,100 | 0 |
| V | $-x$ | $-x$ | $+2x$ |
| E | $0{,}200 - x$ | $0{,}100 - x$ | $2x$ |

$$\frac{(2x)^2}{(0{,}200 - x)(0{,}100 - x)} = 50{,}5$$

Sviluppando: $4x^2 = 50{,}5\,(0{,}0200 - 0{,}300x + x^2)$, cioè $46{,}5x^2 - 15{,}15x + 1{,}01 = 0$.

$$x = \frac{15{,}15 \pm \sqrt{15{,}15^2 - 4 \times 46{,}5 \times 1{,}01}}{2 \times 46{,}5} = \frac{15{,}15 \pm 6{,}45}{93{,}0}$$

Le soluzioni sono $x = 0{,}0935$ e $x = 0{,}232$. La seconda è positiva ma maggiore di 0,100, e darebbe una concentrazione di I₂ negativa: si scarta.

**Risultato.** [HI] = 0,187 M, [H₂] = 0,107 M, [I₂] = 0,0065 M. Quasi tutto lo iodio, il reagente in difetto, si è trasformato.

### Esempio svolto

**Testo.** Si introducono 0,0400 mol di N₂O₄ in un recipiente da 1,00 L a 25 °C ($K_c = 4{,}61 \cdot 10^{-3}$). Calcola le concentrazioni all'equilibrio, il grado di dissociazione di N₂O₄ e la pressione totale.

**Svolgimento.**

| | N₂O₄ | NO₂ |
| --- | --- | --- |
| I | 0,0400 | 0 |
| V | $-x$ | $+2x$ |
| E | $0{,}0400 - x$ | $2x$ |

$$\frac{(2x)^2}{0{,}0400 - x} = 4{,}61 \cdot 10^{-3} \quad\Rightarrow\quad 4x^2 + 4{,}61 \cdot 10^{-3}\,x - 1{,}844 \cdot 10^{-4} = 0$$

La radice positiva è $x = 6{,}24 \cdot 10^{-3}$.

Il **grado di dissociazione** $\alpha$ è la frazione di N₂O₄ che si è dissociata: $\alpha = x / 0{,}0400 = 0{,}156$.

La concentrazione totale dei gas è $0{,}0400 - x + 2x = 0{,}0400 + x = 0{,}0462$ M, quindi:

$$P = 0{,}0462 \times 0{,}0821 \times 298{,}15 = 1{,}13 \text{ atm}$$

**Risultato.** [N₂O₄] = 0,0338 M, [NO₂] = 0,0125 M (i valori del grafico del §2); il 15,6 % di N₂O₄ è dissociato; la pressione è 1,13 atm, più di quella che avrebbe il solo N₂O₄ (0,978 atm), perché la dissociazione aumenta il numero di molecole.

### 7.2 Quando K è molto piccola

Se $K$ è molto piccola, all'equilibrio si forma pochissimo prodotto e $x$ è trascurabile rispetto alle concentrazioni iniziali dei reagenti. Si può allora sostituire $c_0 - x$ con $c_0$ e risolvere un'equazione molto più semplice. Alla fine si controlla che $x$ sia davvero piccolo: per convenzione l'approssimazione si accetta se $x$ è meno del 5 % della concentrazione a cui è stato sottratto.

### Esempio svolto

**Testo.** A 2000 K, per N₂(g) + O₂(g) ⇌ 2 NO(g) è $K_c = 4{,}1 \cdot 10^{-4}$. In un recipiente ci sono inizialmente N₂ 0,0400 M e O₂ 0,0100 M. Calcola [NO] all'equilibrio.

**Svolgimento.**

All'equilibrio: [N₂] = $0{,}0400 - x$, [O₂] = $0{,}0100 - x$, [NO] = $2x$. Con $K$ così piccola si approssima $0{,}0400 - x \approx 0{,}0400$ e $0{,}0100 - x \approx 0{,}0100$:

$$\frac{(2x)^2}{0{,}0400 \times 0{,}0100} = 4{,}1 \cdot 10^{-4} \quad\Rightarrow\quad x = \sqrt{\frac{4{,}1 \cdot 10^{-4} \times 4{,}00 \cdot 10^{-4}}{4}} = 2{,}0 \cdot 10^{-4}$$

Controllo: $2{,}0 \cdot 10^{-4}$ è il 2 % di 0,0100, sotto il 5 %. L'approssimazione regge.

**Risultato.** [NO] = $4{,}0 \cdot 10^{-4}$ M. La soluzione esatta dell'equazione completa dà lo stesso valore entro l'1 %.

## 8. Il principio di Le Chatelier

### 8.1 L'equilibrio si oppone alle perturbazioni

!!! tip "Da ricordare"
    **Principio di Le Chatelier** (Henry Louis Le Chatelier, 1850-1936). Se un sistema all'equilibrio viene perturbato dall'esterno, l'equilibrio si sposta nel verso che tende a ridurre l'effetto della perturbazione.

Le perturbazioni possibili sono quattro: cambiare la concentrazione di una specie, cambiare il volume (e quindi la pressione), aggiungere un gas inerte, cambiare la temperatura. Solo l'ultima cambia il valore di $K$.

### 8.2 Concentrazioni

Se si aggiunge un reagente, il sistema ne consuma una parte reagendo verso destra; se si aggiunge un prodotto, reagisce verso sinistra. Allo stesso modo, togliere un prodotto sposta l'equilibrio verso destra e togliere un reagente verso sinistra.

| Perturbazione su aA + bB ⇌ cC + dD | Spostamento |
| --- | --- |
| si aggiunge A o B, oppure si toglie C o D | verso destra → |
| si toglie A o B, oppure si aggiunge C o D | verso sinistra ← |

Si vede bene in soluzione con l'equilibrio fra ione ferro(III), giallo pallido, e ione tiocianato, incolore, che formano un complesso rosso sangue:

**Fe³⁺(aq) + SCN⁻(aq) ⇌ FeSCN²⁺(aq)**

Aggiungendo qualche goccia di una soluzione di Fe³⁺ o di SCN⁻ il rosso si intensifica; togliendo Fe³⁺ con un reattivo che lo lega, il colore si schiarisce.

Lo spostamento si spiega anche con $Q$: aggiungere un reagente fa diminuire $Q$ sotto $K$, e la reazione procede verso destra finché $Q$ torna uguale a $K$. Il nuovo equilibrio ha concentrazioni diverse ma **la stessa** costante. Nell'industria si sfrutta spesso questo effetto: togliendo continuamente un prodotto man mano che si forma, $Q$ resta sotto $K$ e la reazione va avanti fino a consumare quasi tutti i reagenti.

### 8.3 Volume e pressione

Diminuendo il volume di una miscela gassosa, tutte le pressioni parziali aumentano. Il sistema reagisce spostandosi verso il lato con **meno moli di gas**, che occupano meno spazio e fanno meno pressione. Aumentando il volume avviene il contrario. Il valore di $K$ non cambia.

| Reazione fra gas aA + bB ⇌ cC + dD | Effetto di un aumento di pressione (volume ridotto) |
| --- | --- |
| $a + b > c + d$ | spostamento verso destra → |
| $a + b < c + d$ | spostamento verso sinistra ← |
| $a + b = c + d$ | nessun effetto |

Comprimendo di colpo una siringa che contiene N₂O₄ e NO₂, il colore prima si scurisce, perché tutto si concentra, poi in pochi secondi si schiarisce in parte: l'equilibrio si sposta verso N₂O₄, che ha meno moli di gas. Per la sintesi dell'ammoniaca (4 moli di gas a sinistra, 2 a destra) una pressione alta favorisce i prodotti; per H₂ + I₂ ⇌ 2 HI (2 moli da tutte e due le parti) la pressione non conta. Sui solidi e i liquidi la pressione non ha effetto apprezzabile.

### 8.4 Un gas inerte

Aggiungere un gas che non partecipa alla reazione, come l'argon:

- **a volume costante** aumenta la pressione totale, ma non cambia né le concentrazioni né le pressioni parziali dei gas che reagiscono: **nessun effetto** sull'equilibrio;
- **a pressione costante** fa aumentare il volume, e le pressioni parziali dei gas che reagiscono diminuiscono, come in una diluizione: l'equilibrio si sposta verso il lato con **più** moli di gas.

### 8.5 Temperatura

Una variazione di temperatura cambia il valore della costante. Per prevedere il verso conviene trattare il calore come un reagente (reazione endotermica) o come un prodotto (reazione esotermica):

| Reazione | Se si alza T | Se si abbassa T | K al crescere di T |
| --- | --- | --- | --- |
| esotermica: A + B ⇌ C + D + calore | verso sinistra | verso destra | diminuisce |
| endotermica: A + B + calore ⇌ C + D | verso destra | verso sinistra | aumenta |

La dissociazione di N₂O₄ è endotermica: una provetta con la miscela immersa in acqua calda diventa bruno scuro (più NO₂), immersa in ghiaccio diventa quasi incolore (più N₂O₄).

!!! info "Approfondimento"
    La dipendenza quantitativa di $K$ dalla temperatura è data dall'**equazione di van 't Hoff**, che si ricava da $\Delta G° = -RT \ln K$ e $\Delta G° = \Delta H° - T\Delta S°$:

    $$\ln\frac{K_2}{K_1} = -\frac{\Delta H°}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)$$

    Ha la stessa forma dell'equazione di Clausius-Clapeyron per la tensione di vapore, che in effetti ne è un caso particolare: l'evaporazione è un equilibrio liquido ⇌ vapore con $K = p_{vap}$.

### 8.6 Il catalizzatore

Un **catalizzatore** accelera allo stesso modo la reazione diretta e quella inversa. Fa raggiungere l'equilibrio più in fretta, ma **non lo sposta** e non cambia $K$ (vedi [Cinetica chimica](../chimica/24-cinetica-chimica.md)).

!!! tip "Da ricordare"
    Concentrazioni, pressione e gas inerte spostano l'equilibrio senza cambiare $K$. La temperatura è l'unico fattore che cambia il valore di $K$. Il catalizzatore non sposta l'equilibrio.

### 8.7 Il dilemma della sintesi dell'ammoniaca

La sintesi dell'ammoniaca,

**N₂(g) + 3 H₂(g) ⇌ 2 NH₃(g)** $\quad \Delta H° = -91{,}8$ kJ

è la base della produzione dei fertilizzanti azotati. Le Chatelier suggerisce come aumentare la resa: pressione alta (4 moli di gas diventano 2) e temperatura bassa (la reazione è esotermica). Ma a bassa temperatura la reazione è lentissima. Il **processo Haber-Bosch** risolve il dilemma con un compromesso:

- pressione elevata, fra 150 e 300 atm;
- temperatura intorno a 400-450 °C, dove la resa all'equilibrio è minore ma la velocità accettabile;
- un catalizzatore a base di ferro, che accelera il raggiungimento dell'equilibrio;
- l'ammoniaca viene condensata e tolta man mano che si forma, e i gas non reagiti vengono rimandati nel reattore.

---

## Esercizi

### Costanti di equilibrio

1. Scrivi $K_c$ per 2 SO₂(g) + O₂(g) ⇌ 2 SO₃(g) e per CaCO₃(s) ⇌ CaO(s) + CO₂(g), e $K_p$ per N₂(g) + 3 H₂(g) ⇌ 2 NH₃(g).

    ??? question "Soluzione"
        $K_c = [\text{SO}_3]^2 / ([\text{SO}_2]^2[\text{O}_2])$; $K_c = [\text{CO}_2]$; $K_p = p_{NH_3}^2 / (p_{N_2}\, p_{H_2}^3)$.

2. Per N₂ + 3 H₂ ⇌ 2 NH₃ a 500 K, $K_c = 6{,}0 \cdot 10^{-2}$. Calcola $K_p$.

    ??? question "Soluzione"
        $\Delta\nu = -2$: $K_p = 6{,}0 \cdot 10^{-2} \times (0{,}0821 \times 500)^{-2} \approx 3{,}6 \cdot 10^{-5}$.

3. Se per A ⇌ B $K_c = 0{,}80$, quanto vale la costante di B ⇌ A? E quella di 2 A ⇌ 2 B?

    ??? question "Soluzione"
        $1 / 0{,}80 = 1{,}25$; $0{,}80^2 = 0{,}64$.

4. Perché nella costante di CaCO₃ ⇌ CaO + CO₂ non compaiono i solidi? Che cosa succede alla pressione di CO₂ se si aggiunge altro CaCO₃?

    ??? question "Soluzione"
        I solidi puri hanno attività costante, uguale a 1, che è inglobata nella costante. La pressione di CO₂ all'equilibrio non cambia.

5. Per H₂ + I₂ ⇌ 2 HI, $K_c = 50$ a una certa temperatura. In un istante [H₂] = [I₂] = 0,10 M e [HI] = 0,50 M. Il sistema è all'equilibrio? In che verso evolve?

    ??? question "Soluzione"
        $Q = 0{,}50^2 / (0{,}10 \times 0{,}10) = 25 < 50$: non è all'equilibrio, evolve verso destra formando HI.

6. In un recipiente si trova all'equilibrio una miscela gassosa che, in volume, contiene il 15 % di CO₂, il 15 % di H₂, il 35 % di CO e il 35 % di H₂O. Calcola $K_p$ per CO₂(g) + H₂(g) ⇌ CO(g) + H₂O(g).

    ??? question "Soluzione"
        Le percentuali in volume sono frazioni molari. Siccome $\Delta\nu = 0$, $K_p = K_\chi = (0{,}35 \times 0{,}35) / (0{,}15 \times 0{,}15) = 5{,}4$.

### Calcoli all'equilibrio

1. A ⇌ B, [A] iniziale 1,00 M, $K_c = 0{,}50$. Concentrazioni all'equilibrio?

    ??? question "Soluzione"
        $x / (1 - x) = 0{,}5 \Rightarrow x = 0{,}33$: [B] = 0,33 M, [A] = 0,67 M.

2. A + B ⇌ 2 C, [A] e [B] iniziali 1,00 M, $K_c = 0{,}50$. Concentrazioni all'equilibrio?

    ??? question "Soluzione"
        $(2x)^2 / (1 - x)^2 = 0{,}5 \Rightarrow 2x / (1 - x) = 0{,}707 \Rightarrow x \approx 0{,}26$: [C] ≈ 0,52 M, [A] = [B] ≈ 0,74 M.

3. H₂ + I₂ ⇌ 2 HI, $K_c = 49$, [H₂] e [I₂] iniziali 1,00 M. Concentrazioni all'equilibrio?

    ??? question "Soluzione"
        $2x / (1 - x) = 7 \Rightarrow x = 7/9 \approx 0{,}78$: [HI] ≈ 1,56 M, [H₂] = [I₂] ≈ 0,22 M.

4. In un recipiente da 2,00 L a 500 K si introducono 0,500 mol di NOCl. All'equilibrio 2 NOCl(g) ⇌ 2 NO(g) + Cl₂(g) si trovano 0,100 mol di Cl₂. Calcola $K_c$, la massa di NOCl rimasta e la percentuale in volume di Cl₂.

    ??? question "Soluzione"
        Si formano 0,100 mol di Cl₂ e 0,200 mol di NO, e si consumano 0,200 mol di NOCl: restano 0,300 mol. Concentrazioni: [NOCl] = 0,150 M, [NO] = 0,100 M, [Cl₂] = 0,0500 M. $K_c = (0{,}100)^2 (0{,}0500) / (0{,}150)^2 = 0{,}0222$. Massa di NOCl: $0{,}300 \times 65{,}46 = 19{,}6$ g. Moli totali: 0,600; Cl₂ in volume: $0{,}100 / 0{,}600 = 16{,}7$ %.

5. A + B ⇌ 2 C in 1,00 L di soluzione, $K_c = 2{,}00$. Si parte da 0,100 mol di A e da una quantità ignota di B; all'equilibrio ci sono 0,150 mol di C. Quante moli di B erano state messe?

    ??? question "Soluzione"
        Per formare 0,150 mol di C reagiscono 0,075 mol di A e 0,075 mol di B. All'equilibrio [A] = 0,025 M, [C] = 0,150 M, e $[\text{B}] = (0{,}150)^2 / (2{,}00 \times 0{,}025) = 0{,}45$ M. Moli iniziali di B: $0{,}45 + 0{,}075 = 0{,}525$ mol.

6. In un reattore si introduce HI gassoso alla pressione di 5,0 atm. Per 2 HI(g) ⇌ H₂(g) + I₂(g) alla temperatura dell'esperienza $K_p = 1/64$. Calcola le pressioni parziali all'equilibrio.

    ??? question "Soluzione"
        All'equilibrio $p_{H_2} = p_{I_2} = x$ e $p_{HI} = 5{,}0 - 2x$. $x^2 / (5{,}0 - 2x)^2 = 1/64 \Rightarrow x / (5{,}0 - 2x) = 1/8 \Rightarrow x = 0{,}50$ atm. $p_{H_2} = p_{I_2} = 0{,}50$ atm, $p_{HI} = 4{,}0$ atm.

7. In un recipiente da 1,00 L a 375 K si introducono 0,100 mol di SO₂Cl₂. All'equilibrio SO₂Cl₂(g) ⇌ SO₂(g) + Cl₂(g) la pressione totale è 4,00 atm. Calcola $K_p$.

    ??? question "Soluzione"
        Moli totali all'equilibrio: $n = PV/RT = 4{,}00 / (0{,}0821 \times 375) = 0{,}130$ mol, quindi $x = 0{,}030$ mol. Con $RT/V = 30{,}8$ atm/mol: $p_{SO_2} = p_{Cl_2} = 0{,}92$ atm, $p_{SO_2Cl_2} = 0{,}070 \times 30{,}8 = 2{,}15$ atm. $K_p = 0{,}92^2 / 2{,}15 \approx 0{,}40$.

8. Per CO₂(g) + H₂(g) ⇌ CO(g) + H₂O(g), a una certa temperatura, $K_p = 1{,}00$. In un reattore c'è CO₂ a 1,00 atm. Quale pressione iniziale di H₂ serve perché all'equilibrio la pressione di CO sia 0,80 atm?

    ??? question "Soluzione"
        All'equilibrio $p_{CO} = p_{H_2O} = 0{,}80$ atm, $p_{CO_2} = 0{,}20$ atm, $p_{H_2} = p_0 - 0{,}80$. $(0{,}80)^2 / [0{,}20\,(p_0 - 0{,}80)] = 1{,}00 \Rightarrow p_0 - 0{,}80 = 3{,}2 \Rightarrow p_0 = 4{,}0$ atm.

9. Per N₂O₄ ⇌ 2 NO₂ a 25 °C, $K_p = 0{,}113$. Calcola il grado di dissociazione di N₂O₄ quando la pressione totale all'equilibrio è 1,00 atm, e la densità della miscela.

    ??? question "Soluzione"
        Partendo da 1 mol di N₂O₄: all'equilibrio $1 - \alpha$ mol di N₂O₄ e $2\alpha$ di NO₂, in tutto $1 + \alpha$. $K_p = \dfrac{(2\alpha/(1+\alpha))^2 P}{(1-\alpha)/(1+\alpha)} = \dfrac{4\alpha^2 P}{1 - \alpha^2}$, quindi $\alpha^2 = K_p / (4P + K_p) = 0{,}0275$ e $\alpha = 0{,}166$. Massa molare media: $92{,}01 / 1{,}166 = 78{,}9$ g/mol. Densità: $d = PM/RT = 78{,}9 / (0{,}0821 \times 298{,}15) = 3{,}23$ g/L.

10. Ad alta temperatura l'ossido di ferro(II) è ridotto dal monossido di carbonio: **FeO(s) + CO(g) ⇌ Fe(s) + CO₂(g)**, con $K_c = 0{,}40$. In un recipiente da 10,0 L contenente FeO in eccesso si introduce 1,00 mol di CO. Calcola le concentrazioni all'equilibrio e la massa di ferro che si forma.

    ??? question "Soluzione"
        FeO e Fe sono solidi e non compaiono in $K_c$: $K_c = [\text{CO}_2]/[\text{CO}] = 0{,}40$. Con $[\text{CO}]_0 = 0{,}100$ M: $x/(0{,}100 - x) = 0{,}40$, quindi $x = 0{,}0286$ M di CO₂ e $0{,}0714$ M di CO. Le moli di CO₂, e quindi di Fe, sono $0{,}0286 \times 10{,}0 = 0{,}286$ mol, cioè $0{,}286 \times 55{,}85 = 16{,}0$ g di ferro.

11. L'idrogenosolfuro di ammonio si decompone secondo **NH₄HS(s) ⇌ NH₃(g) + H₂S(g)**, con $K_p = 0{,}11$ a 25 °C. Si mettono 5,00 g di NH₄HS in un recipiente vuoto da 2,00 L a 25 °C. Calcola la pressione totale all'equilibrio e la massa di solido che resta.

    ??? question "Soluzione"
        I due gas si formano in quantità uguali: $K_p = p_{NH_3}\,p_{H_2S} = p^2 = 0{,}11$, quindi $p = 0{,}332$ atm per ciascuno e $P_{tot} = 0{,}663$ atm. Le moli di ciascun gas sono $n = pV/RT = 0{,}332 \times 2{,}00/(0{,}08206 \times 298{,}15) = 0{,}0271$ mol, e altrettante sono le moli di NH₄HS decomposte: $0{,}0271 \times 51{,}11 = 1{,}39$ g. Restano $5{,}00 - 1{,}39 = 3{,}61$ g di solido.

### Le Chatelier

1. Per N₂(g) + 3 H₂(g) ⇌ 2 NH₃(g), $\Delta H = -92$ kJ, prevedi lo spostamento dell'equilibrio e l'effetto su $K$ se: (a) si aggiunge N₂; (b) si sottrae NH₃; (c) si dimezza il volume; (d) si alza la temperatura; (e) si aggiunge Ar a volume costante.

    ??? question "Soluzione"
        (a) Destra, $K$ invariata. (b) Destra, $K$ invariata. (c) Destra (4 moli di gas → 2), $K$ invariata. (d) Sinistra, $K$ diminuisce. (e) Nessun effetto.

2. Per CaCO₃(s) ⇌ CaO(s) + CO₂(g), endotermica, che effetto ha un aumento di pressione? E un aumento di temperatura?

    ??? question "Soluzione"
        Pressione: verso sinistra, dove non ci sono gas. Temperatura: verso destra, e $K$ aumenta.

3. Perché la pressione non sposta l'equilibrio H₂ + I₂ ⇌ 2 HI? Se in una miscela all'equilibrio con $p_{H_2} = p_{I_2} = 0{,}111$ atm e $p_{HI} = 0{,}778$ atm si dimezza il volume, quali sono le nuove pressioni?

    ??? question "Soluzione"
        Il numero di moli gassose è uguale nei due membri ($\Delta\nu = 0$). Dimezzando il volume tutte le pressioni raddoppiano: 0,222, 0,222 e 1,556 atm. Il quoziente resta uguale a $K$, e la composizione in moli non cambia.

4. Un catalizzatore aggiunto a una miscela all'equilibrio ne cambia la composizione? Perché allora si usa nell'industria?

    ??? question "Soluzione"
        No: accelera allo stesso modo le due reazioni e non sposta l'equilibrio. Si usa perché fa raggiungere l'equilibrio molto più in fretta, e quindi permette di produrre di più nello stesso tempo.

---

!!! note "Vedi anche"
    - [Cinetica chimica](../chimica/24-cinetica-chimica.md) — velocità di reazione, energia di attivazione, catalizzatori.
    - [Solubilità e Kps](../chimica/25-solubilita-e-kps.md) — gli equilibri fra un sale poco solubile e i suoi ioni.
    - [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md) — gli equilibri acido-base e la costante del prodotto ionico dell'acqua.
