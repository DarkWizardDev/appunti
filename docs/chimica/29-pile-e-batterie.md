# Pile e batterie

La serie elettrochimica non serve solo a calcolare la f.e.m. di una cella: dice quali reazioni redox possono avvenire e quali no, quali metalli si sciolgono negli acidi e perché il rame resiste all'acido cloridrico ma non all'acido nitrico. Questo capitolo usa la serie per fare previsioni, e poi descrive le pile e le batterie di uso comune, dalle pile alcaline alle batterie a ioni litio, fino alle celle a combustibile.

!!! note "Prerequisiti"
    - [Celle galvaniche](../chimica/28-celle-galvaniche.md#42-la-serie-elettrochimica): la serie dei potenziali standard di riduzione.
    - [Celle galvaniche](../chimica/28-celle-galvaniche.md#5-calcolare-la-fem-di-una-cella): il calcolo della f.e.m. di una cella.

---

## 1. Prevedere il verso di una reazione redox

### 1.1 La regola

Una reazione redox, scritta come combinazione di due semireazioni, è spontanea in condizioni standard se la sua f.e.m. è positiva, cioè se la specie che si riduce ha un potenziale di riduzione maggiore di quella che si ossida.

!!! tip "Da ricordare"
    La forma ossidata di una coppia può ossidare soltanto le forme ridotte delle coppie che hanno un potenziale di riduzione **minore**, cioè che stanno più in basso nella serie. Il metallo più nobile è quello con $E^\circ$ più alto.

### Esempio svolto

**Testo.** Si immerge una lamina di nichel in una soluzione 1 M di nitrato di piombo(II) e un'altra in una soluzione 1 M di nitrato di zinco. In quale dei due casi la lamina si scioglie?

**Svolgimento.** Si ipotizza in ciascun caso che il nichel si ossidi e lo ione metallico si riduca, e si calcola $E^\circ = E^\circ_{catodo} - E^\circ_{anodo}$:

| Soluzione | Reazione ipotizzata | $E^\circ$ | Esito |
|---|---|---|---|
| Pb(NO₃)₂ | **Ni(s) + Pb²⁺(aq) → Ni²⁺(aq) + Pb(s)** | $-0{,}13 - (-0{,}26) = +0{,}13$ V | avviene: il piombo si deposita sul nichel |
| Zn(NO₃)₂ | **Ni(s) + Zn²⁺(aq) → Ni²⁺(aq) + Zn(s)** | $-0{,}76 - (-0{,}26) = -0{,}50$ V | non avviene |

**Risultato.** La lamina si scioglie solo nella soluzione di piombo. Pb²⁺ sta sopra Ni²⁺ nella serie e lo ossida; Zn²⁺ sta sotto e non può. È la cementazione vista in [Celle galvaniche](../chimica/28-celle-galvaniche.md#22-la-cementazione-la-reazione-senza-la-pila), resa quantitativa.

La stessa regola vale per qualunque coppia, non solo per i metalli. Lo ione Fe³⁺ ($E^\circ = +0{,}77$ V) ossida lo ioduro a iodio ($E^\circ = +0{,}54$ V): **2 Fe³⁺(aq) + 2 I⁻(aq) → 2 Fe²⁺(aq) + I₂(s)**, con $E^\circ = +0{,}23$ V. Non ossida invece il bromuro, perché la coppia Br₂/Br⁻ ha un potenziale più alto (+1,09 V).

!!! warning "Attenzione"
    La serie elettrochimica dice se una reazione **può** avvenire, non quanto è veloce né se qualcosa la ostacola. Una reazione con $E^\circ$ positivo può essere lentissima, o bloccata da uno strato protettivo sulla superficie del metallo (§2.2).

## 2. I metalli e gli acidi

### 2.1 Gli acidi non ossidanti

In un acido come HCl o H₂SO₄ diluito l'unico ossidante disponibile è lo ione H⁺, la cui coppia H⁺/H₂ ha $E^\circ = 0{,}00$ V. Tutto dipende quindi dal segno del potenziale del metallo:

| Metallo | $E^\circ$ (V) | In HCl 1 M | Perché |
|---|---|---|---|
| Magnesio | −2,37 | si scioglie vivacemente, con sviluppo di H₂ | $E^\circ < 0$: H⁺ lo ossida |
| Zinco | −0,76 | **Zn + 2 HCl → ZnCl₂ + H₂** | $E^\circ < 0$ |
| Ferro | −0,45 | **Fe + 2 HCl → FeCl₂ + H₂** | $E^\circ < 0$ |
| Rame | +0,34 | nessuna reazione | $E^\circ > 0$: H⁺ non è abbastanza ossidante |
| Argento | +0,80 | nessuna reazione | $E^\circ > 0$ |
| Oro | +1,50 | nessuna reazione | $E^\circ > 0$ |

!!! tip "Da ricordare"
    Un metallo si scioglie in un acido non ossidante, sviluppando idrogeno, solo se il suo potenziale standard di riduzione è negativo. I metalli con potenziale positivo (rame, argento, oro, platino) sono detti **nobili** e resistono a questi acidi.

### 2.2 L'alluminio: anfotero e passivato

L'alluminio si scioglie sia negli acidi sia nelle basi forti, sviluppando idrogeno in entrambi i casi:

**2 Al(s) + 6 H⁺(aq) → 2 Al³⁺(aq) + 3 H₂(g)**

**2 Al(s) + 2 OH⁻(aq) + 6 H₂O(l) → 2 [Al(OH)₄]⁻(aq) + 3 H₂(g)**

Con $E^\circ = -1{,}66$ V l'alluminio dovrebbe reagire perfino con l'acqua. Le pentole e gli infissi di alluminio però non si sciolgono, perché all'aria il metallo si ricopre all'istante di uno strato sottilissimo, compatto e aderente di ossido, Al₂O₃, che lo isola dall'ambiente. È la **passivazione**. Acidi e basi forti sciolgono lo strato di ossido, e solo allora il metallo reagisce. Si passivano allo stesso modo il titanio e il cromo, e il cromo contenuto negli acciai inossidabili protegge così anche il ferro.

### 2.3 L'acido nitrico

Il rame non reagisce con HCl, ma si scioglie nell'acido nitrico. Non c'è contraddizione: nell'acido nitrico l'ossidante non è lo ione H⁺, è lo ione nitrato, la cui coppia ha un potenziale più alto di quello del rame.

Con l'acido **diluito** il nitrato si riduce a monossido di azoto:

**NO₃⁻(aq) + 4 H⁺(aq) + 3 e⁻ → NO(g) + 2 H₂O(l)** $\qquad E^\circ = +0{,}96$ V

$$E^\circ = 0{,}96 - 0{,}34 = +0{,}62\ \text{V}$$

**3 Cu(s) + 8 HNO₃(aq) → 3 Cu(NO₃)₂(aq) + 2 NO(g) + 4 H₂O(l)**

Con l'acido **concentrato** il prodotto è il diossido di azoto, un gas bruno, e la coppia NO₃⁻/NO₂ ha $E^\circ \approx +0{,}80$ V:

**Cu(s) + 4 HNO₃(aq) → Cu(NO₃)₂(aq) + 2 NO₂(g) + 2 H₂O(l)**

In entrambi i casi il potenziale dell'ossidante supera quello del rame, e la reazione è spontanea. L'oro ($E^\circ = +1{,}50$ V) resiste anche all'acido nitrico. Si scioglie invece nell'**acqua regia**, una miscela di acido nitrico e acido cloridrico concentrati: gli ioni cloruro legano gli ioni Au³⁺ appena formati in un complesso molto stabile, [AuCl₄]⁻, abbassano la loro concentrazione e, per l'equazione di Nernst, rendono l'ossidazione dell'oro possibile.

## 3. Le batterie

### 3.1 Celle primarie e secondarie

Una **batteria** è una sorgente portatile di energia elettrica, formata da una o più celle galvaniche collegate in serie.

| Tipo | Reazione di cella | Conseguenza |
|---|---|---|
| **Celle primarie** | non reversibile | non si ricaricano: esauriti i reagenti, si buttano (o meglio, si riciclano) |
| **Celle secondarie** | si può invertire facendo passare corrente in senso opposto | si ricaricano, per centinaia o migliaia di cicli |

Durante la ricarica una cella secondaria funziona da cella elettrolitica (vedi [Elettrolisi](../chimica/30-elettrolisi.md)): una sorgente esterna spinge gli elettroni in verso opposto e rigenera i reagenti. Perché sia possibile, i prodotti della scarica devono restare sugli elettrodi, in forma solida e aderente, pronti a essere ritrasformati. Se un prodotto se ne va, come un gas, o si deposita altrove, la reazione non si può invertire.

### 3.2 La pila Leclanché e la pila alcalina

Sono celle primarie con f.e.m. di circa 1,5 V, le comuni «stilo» e «ministilo». In entrambe l'anodo è zinco e il catodo è diossido di manganese, MnO₂, mescolato a grafite, che lo rende conduttore.

La **pila Leclanché** (zinco-carbone), la più antica, ha un elettrolita acido, una pasta umida di cloruro d'ammonio; l'involucro di zinco fa da anodo e una barretta di grafite al centro raccoglie la corrente:

- Anodo: **Zn(s) → Zn²⁺(aq) + 2 e⁻**
- Catodo: **2 MnO₂(s) + 2 NH₄⁺(aq) + 2 e⁻ → Mn₂O₃(s) + 2 NH₃(aq) + H₂O(l)**

La **pila alcalina** ha un elettrolita basico, una soluzione concentrata di KOH; l'anodo è polvere di zinco in un gel, separata dal catodo da una membrana porosa. Le semireazioni si scrivono con ioni OH⁻:

- Anodo: **Zn(s) + 2 OH⁻(aq) → ZnO(s) + H₂O(l) + 2 e⁻**
- Catodo: **2 MnO₂(s) + H₂O(l) + 2 e⁻ → Mn₂O₃(s) + 2 OH⁻(aq)**
- Complessiva: **Zn(s) + 2 MnO₂(s) → ZnO(s) + Mn₂O₃(s)**

La pila alcalina dura di più e mantiene meglio la tensione, perché la polvere di zinco offre una superficie maggiore e l'elettrolita basico non corrode lo zinco.

!!! warning "Attenzione"
    In un elettrolita basico le semireazioni si bilanciano con OH⁻ e H₂O, non con H⁺: ioni H⁺ liberi in una soluzione concentrata di KOH non ce ne sono (vedi [Reazioni redox](../chimica/04-reazioni-redox.md)).

### 3.3 Le batterie al nichel

Sono celle secondarie con f.e.m. di circa 1,3 V per cella, con elettrolita basico (KOH). Il catodo è lo stesso nelle due versioni; cambia l'anodo.

| | Nichel-cadmio (Ni-Cd) | Nichel-metallo idruro (Ni-MH) |
|---|---|---|
| Catodo | **NiO(OH)(s) + H₂O(l) + e⁻ → Ni(OH)₂(s) + OH⁻(aq)** | uguale |
| Anodo | **Cd(s) + 2 OH⁻(aq) → Cd(OH)₂(s) + 2 e⁻** | **MH(s) + OH⁻(aq) → M(s) + H₂O(l) + e⁻** |

Nella Ni-MH, M è una lega metallica capace di assorbire idrogeno nel proprio reticolo, di solito del tipo AB₅ derivato da LaNi₅ (lantanio e nichel). Durante la carica l'acqua si riduce sull'elettrodo negativo (che in carica fa da catodo) e gli atomi di idrogeno prodotti entrano nella lega; durante la scarica escono e si riossidano ad acqua. In entrambe le batterie i prodotti di reazione sono solidi aderenti agli elettrodi, ed è questo che le rende ricaricabili. Le Ni-MH hanno in gran parte sostituito le Ni-Cd perché il cadmio è tossico.

### 3.4 Le pile a bottone

Sono celle primarie miniaturizzate, con anodo di zinco ed elettrolita basico. Nella **pila a ossido d'argento** il catodo è:

**Ag₂O(s) + H₂O(l) + 2 e⁻ → 2 Ag(s) + 2 OH⁻(aq)**, f.e.m. circa 1,6 V

Una versione più vecchia, la pila a ossido di mercurio (catodo **HgO(s) + H₂O(l) + 2 e⁻ → Hg(l) + 2 OH⁻(aq)**, 1,35 V), è stata ritirata dal commercio per la tossicità del mercurio.

Il pregio di queste pile è una tensione molto costante durante tutta la scarica. Reagenti e prodotti sono tutti solidi o liquidi puri, con attività 1: nel quoziente dell'equazione di Nernst non compare nessuna concentrazione che cambia. Per questo si usano in orologi, apparecchi acustici e strumenti di misura. Una pila Daniell, al contrario, perde tensione man mano che [Cu²⁺] cala e [Zn²⁺] cresce.

### 3.5 La batteria al piombo

È la batteria delle automobili, inventata da Gaston Planté nel 1859: una cella secondaria con piastre di piombo e di diossido di piombo immerse in acido solforico. Le reazioni lette da sinistra a destra sono la scarica, lette al contrario la carica:

- Piastra positiva (catodo): **PbO₂(s) + 3 H⁺(aq) + HSO₄⁻(aq) + 2 e⁻ → PbSO₄(s) + 2 H₂O(l)**
- Piastra negativa (anodo): **Pb(s) + HSO₄⁻(aq) → PbSO₄(s) + H⁺(aq) + 2 e⁻**
- Complessiva: **Pb(s) + PbO₂(s) + 2 H₂SO₄(aq) ⇌ 2 PbSO₄(s) + 2 H₂O(l)**

Ogni elemento dà 2,05 V; sei elementi in serie danno i 12 V di una batteria d'automobile.

!!! info "Approfondimento"
    Tre cose da notare. Un solo elemento compare in tre stati di ossidazione: il piombo passa da 0 e da +4 a +2, ed entrambe le piastre si ricoprono di solfato di piombo, solido e aderente, che durante la carica si ritrasforma. L'acido si consuma: scaricandosi, la batteria consuma H₂SO₄ e produce acqua, la densità dell'elettrolita cala, e misurarla con un densimetro è il modo classico di conoscere lo stato di carica. Non c'è ponte salino: reagenti e prodotti sono solidi attaccati alle piastre, e le due semicelle possono condividere lo stesso elettrolita.

### 3.6 Le batterie a ioni litio

Sono le batterie di telefoni, computer portatili e auto elettriche. Si basano sulla capacità degli ioni Li⁺ di inserirsi fra gli strati di certi solidi e di uscirne. L'elettrodo negativo è grafite, fatta di strati di carbonio ibridato sp² (vedi [Legame metallico e solidi](../chimica/14-legame-metallico-e-solidi.md)); l'elettrodo positivo è un ossido a strati, come l'ossido di litio e cobalto, LiCoO₂. L'elettrolita è un sale di litio sciolto in un solvente organico, perché il litio reagirebbe con l'acqua. La f.e.m. è di circa 3,7 V per cella.

<figure>
<svg viewBox="0 0 440 250" width="440" role="img" aria-label="Schema di una cella a ioni litio durante la scarica" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <rect x="40" y="70" width="360" height="140"/>
    <rect x="40" y="70" width="110" height="140" fill="currentColor" fill-opacity="0.25"/>
    <rect x="290" y="70" width="110" height="140" fill="currentColor" fill-opacity="0.10"/>
    <line x1="220" y1="70" x2="220" y2="210" stroke-dasharray="4 3"/>
    <g stroke-width="1">
      <line x1="50" y1="100" x2="140" y2="100"/>
      <line x1="50" y1="125" x2="140" y2="125"/>
      <line x1="50" y1="150" x2="140" y2="150"/>
      <line x1="50" y1="175" x2="140" y2="175"/>
      <line x1="300" y1="100" x2="390" y2="100"/>
      <line x1="300" y1="125" x2="390" y2="125"/>
      <line x1="300" y1="150" x2="390" y2="150"/>
      <line x1="300" y1="175" x2="390" y2="175"/>
    </g>
    <path d="M 95 70 L 95 30 L 345 30 L 345 70"/>
    <polyline points="210,24 222,30 210,36"/>
    <line x1="165" y1="140" x2="270" y2="140" stroke-width="1.5"/>
    <polyline points="262,134 272,140 262,146"/>
  </g>
  <g fill="currentColor" font-family="sans-serif" font-size="12">
    <text x="220" y="22" text-anchor="middle">e⁻</text>
    <text x="190" y="132" text-anchor="middle">Li⁺</text>
    <text x="185" y="195" text-anchor="middle" font-size="11">elettrolita</text>
    <text x="95" y="228" text-anchor="middle">anodo (−): grafite con Li</text>
    <text x="345" y="228" text-anchor="middle">catodo (+): LiCoO₂</text>
    <text x="220" y="246" text-anchor="middle" font-size="11">separatore</text>
  </g>
</svg>
<figcaption>Una cella a ioni litio durante la scarica. Gli ioni Li⁺ lasciano gli strati di grafite, attraversano l'elettrolita e il separatore e si inseriscono fra gli strati dell'ossido di cobalto; gli elettroni fanno lo stesso percorso nel circuito esterno. Durante la carica tutto si inverte.</figcaption>
</figure>


Durante la scarica:

- Anodo (grafite): **LiₓC₆ → 6 C + x Li⁺ + x e⁻**
- Catodo (ossido): **Li₁₋ₓCoO₂ + x Li⁺ + x e⁻ → LiCoO₂**

Il litio non compare mai come metallo: resta ione, ospite ora dell'uno ora dell'altro solido. A ossidarsi e ridursi sono il reticolo della grafite e il cobalto, che passa fra +4 e +3. In scarica gli ioni Li⁺ vanno dall'anodo al catodo attraverso l'elettrolita, mentre gli elettroni fanno lo stesso percorso nel filo esterno; in carica entrambi tornano indietro.

!!! warning "Attenzione"
    In scarica gli ioni Li⁺ migrano **dall'anodo (grafite) al catodo (ossido)**: seguono gli elettroni, come i cationi nel ponte salino di una pila. Il verso dal catodo all'anodo, cioè dall'ossido alla grafite, è quello della carica.

La tensione è alta perché la coppia del litio è la più negativa della serie (−3,04 V), e l'energia accumulata per chilogrammo è alta perché il litio è anche il metallo più leggero. L'**energia specifica**, in wattora per chilogrammo, permette di confrontare le diverse tecnologie:

| Batteria | Energia specifica (Wh/kg, ordine di grandezza) |
|---|---|
| Zinco-carbone (Leclanché) | 30-50 |
| Alcalina | 100-150 |
| Piombo-acido | 30-40 |
| Nichel-cadmio | 40-60 |
| Nichel-metallo idruro | 60-120 |
| Ioni litio | 150-270 |

## 4. Le celle a combustibile

In una **cella a combustibile** i reagenti non sono immagazzinati nel dispositivo, ma vengono forniti dall'esterno in continuo. Nella cella a idrogeno a membrana a scambio protonico (PEM, *proton-exchange membrane*), i due comparti sono separati da una membrana polimerica che lascia passare solo gli ioni H⁺:

- Anodo: **H₂(g) → 2 H⁺(aq) + 2 e⁻**
- Catodo: **½ O₂(g) + 2 H⁺(aq) + 2 e⁻ → H₂O(l)**
- Complessiva: **H₂(g) + ½ O₂(g) → H₂O(l)**

Dalla serie elettrochimica: $E^\circ = 1{,}23 - 0{,}00 = 1{,}23$ V, che corrisponde a $\Delta G^\circ = -2 \times 96\,500 \times 1{,}23 = -237$ kJ per mole di acqua. È la combustione dell'idrogeno, ma condotta senza fiamma: l'energia esce come lavoro elettrico invece che come calore, e l'unico prodotto è acqua. La membrana fa la parte del ponte salino: gli ioni H⁺ prodotti all'anodo la attraversano verso il catodo, mentre gli elettroni passano nel circuito esterno.

!!! info "Approfondimento"
    Bruciando una mole di idrogeno si liberano 286 kJ di calore ($\Delta H^\circ$), ma al massimo 237 kJ ($\Delta G^\circ$) si possono trasformare in lavoro elettrico: il rendimento teorico di una cella a idrogeno è $237/286 = 83$ %. Un motore termico che bruciasse lo stesso idrogeno sarebbe limitato dal rendimento delle macchine termiche, molto più basso.

!!! tip "Da ricordare"
    Una batteria si esaurisce quando finiscono i reagenti che contiene; una cella a combustibile funziona finché le si forniscono combustibile e ossigeno.

## 5. Riepilogo

| Batteria | Anodo (si ossida) | Catodo (si riduce) | Elettrolita | f.e.m. per cella | Ricaricabile |
|---|---|---|---|---|---|
| Leclanché | Zn | MnO₂ | NH₄Cl | 1,5 V | no |
| Alcalina | Zn | MnO₂ | KOH | 1,5 V | no |
| A ossido d'argento | Zn | Ag₂O | KOH | 1,6 V | no |
| Nichel-cadmio | Cd | NiO(OH) | KOH | 1,3 V | sì |
| Nichel-metallo idruro | idrogeno nella lega | NiO(OH) | KOH | 1,3 V | sì |
| Piombo-acido | Pb | PbO₂ | H₂SO₄ | 2,05 V | sì |
| Ioni litio | grafite con litio | LiCoO₂ | sale di litio in solvente organico | 3,7 V | sì |
| Cella a combustibile | H₂ | O₂ | membrana PEM | 1,23 V (standard) | si alimenta |

---

## Esercizi

### Prevedere le reazioni

1. Il ferro riduce gli ioni Cu²⁺? L'argento si scioglie in HCl?

    ??? question "Soluzione"
        Sì: $E^\circ = +0{,}34 - (-0{,}45) = +0{,}79$ V; è la ramatura di un chiodo di ferro immerso in una soluzione di solfato di rame. No: $E^\circ = 0{,}00 - 0{,}80 = -0{,}80$ V.

2. Fra magnesio, piombo, nichel, argento, cromo e oro, quali si sciolgono in acido cloridrico 1 M con sviluppo di idrogeno?

    ??? question "Soluzione"
        Quelli con potenziale standard negativo: magnesio (−2,37 V), cromo (−0,74 V), nichel (−0,26 V) e piombo (−0,13 V). Il piombo reagisce molto lentamente, perché si ricopre di PbCl₂ poco solubile. Argento e oro no.

3. Lo ione Fe³⁺ può ossidare il rame metallico? E lo ione Sn⁴⁺?

    ??? question "Soluzione"
        Fe³⁺: $E^\circ = 0{,}77 - 0{,}34 = +0{,}43$ V, sì (**2 Fe³⁺ + Cu → 2 Fe²⁺ + Cu²⁺**; si usa per incidere i circuiti stampati). Sn⁴⁺: $E^\circ = 0{,}15 - 0{,}34 = -0{,}19$ V, no.

4. Il permanganato in ambiente acido può ossidare gli ioni cloruro a cloro?

    ??? question "Soluzione"
        Sì: $E^\circ = 1{,}51 - 1{,}36 = +0{,}15$ V. È per questo che le titolazioni con permanganato non si fanno in acido cloridrico.

5. Bilancia la reazione del rame con l'acido nitrico diluito, sapendo che si forma NO, e calcola quanti litri di NO (a 25 °C e 1 atm) si formano sciogliendo 5,00 g di rame.

    ??? question "Soluzione"
        **3 Cu + 8 HNO₃ → 3 Cu(NO₃)₂ + 2 NO + 4 H₂O**. Moli di Cu: $5{,}00/63{,}55 = 0{,}0787$; moli di NO: $0{,}0787 \times 2/3 = 0{,}0525$. $V = nRT/P = 0{,}0525 \times 0{,}08206 \times 298{,}15 = 1{,}28$ L.

### Pile in funzione

1. In una pila **Zn(s) | Zn²⁺(aq, 0,50 M) || Ag⁺(aq, 1,00 M) | Ag(s)** i due elettrodi pesano inizialmente 20,0 g ciascuno. Calcola la f.e.m. iniziale e le masse degli elettrodi dopo che la pila ha erogato 0,250 A per 10,0 ore.

    ??? question "Soluzione"
        $E = 1{,}56 - 0{,}0296\log(0{,}50/1{,}00^2) = 1{,}57$ V. Carica: $0{,}250 \times 36\,000 = 9000$ C, cioè $0{,}0933$ mol di elettroni. Lo zinco perde $0{,}0466$ mol, cioè 3,05 g: pesa 16,95 g. L'argento guadagna $0{,}0933$ mol, cioè 10,06 g: pesa 30,06 g.

2. Una pila nichel-argento ha un anodo di nichel da 150 g. Quanto pesa l'anodo dopo che la pila ha erogato 2,40 F (cioè 2,40 mol di elettroni)?

    ??? question "Soluzione"
        Il nichel cede 2 elettroni per atomo: si consumano 1,20 mol di Ni, cioè $1{,}20 \times 58{,}69 = 70{,}4$ g. Restano 79,6 g.

3. In una pila standard magnesio-rame il catodo pesa all'inizio 40,0 g. Scrivi la notazione della pila e calcola di quanto è diminuita la massa dell'anodo quando il catodo pesa 46,35 g.

    ??? question "Soluzione"
        **Mg(s) | Mg²⁺(aq, 1 M) || Cu²⁺(aq, 1 M) | Cu(s)**. Sul catodo si sono depositati 6,35 g di rame, cioè 0,0999 mol. Si ossida la stessa quantità di magnesio (entrambi scambiano 2 elettroni): $0{,}0999 \times 24{,}31 = 2{,}43$ g.

### Batterie e celle a combustibile

1. Quanti elementi piombo-acido servono per una batteria da 24 V? Che cosa succede alla concentrazione dell'acido durante la scarica?

    ??? question "Soluzione"
        $24/2{,}05 \approx 12$ elementi in serie. L'acido solforico si consuma e si forma acqua: la concentrazione e la densità dell'elettrolita calano.

2. In una batteria a ioni litio in scarica, in che verso si muovono gli ioni Li⁺ nell'elettrolita e gli elettroni nel circuito esterno?

    ??? question "Soluzione"
        Entrambi dall'anodo (grafite) al catodo (ossido di cobalto): gli ioni all'interno, gli elettroni all'esterno.

3. Scrivi le semireazioni di una pila alcalina e la reazione complessiva.

    ??? question "Soluzione"
        **Zn + 2 OH⁻ → ZnO + H₂O + 2 e⁻**; **2 MnO₂ + H₂O + 2 e⁻ → Mn₂O₃ + 2 OH⁻**; complessiva **Zn + 2 MnO₂ → ZnO + Mn₂O₃**.

4. Perché una pila a ossido d'argento mantiene la tensione costante fino quasi alla fine, e una pila Daniell no?

    ??? question "Soluzione"
        Nella pila a ossido d'argento reagenti e prodotti sono solidi, con attività costante: $Q$ non cambia. Nella Daniell cambiano le concentrazioni degli ioni in soluzione, e con esse $Q$ ed $E$.

5. Qual è la differenza essenziale fra una batteria e una cella a combustibile? Da dove vengono gli 1,23 V della cella a idrogeno?

    ??? question "Soluzione"
        La batteria contiene i propri reagenti e si esaurisce; la cella a combustibile li riceve dall'esterno e funziona finché è alimentata. $E^\circ = E^\circ(\text{O}_2/\text{H}_2\text{O}) - E^\circ(\text{H}^+/\text{H}_2) = 1{,}23 - 0{,}00$ V.

---

!!! note "Vedi anche"
    - [Celle galvaniche](../chimica/28-celle-galvaniche.md) — f.e.m., potenziali standard ed equazione di Nernst.
    - [Elettrolisi](../chimica/30-elettrolisi.md) — le celle elettrolitiche, la ricarica e la corrosione dei metalli.
    - [Reazioni redox](../chimica/04-reazioni-redox.md) — il bilanciamento delle redox in ambiente acido e basico.
