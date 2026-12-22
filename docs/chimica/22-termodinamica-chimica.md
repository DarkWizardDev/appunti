# Termodinamica chimica

Ogni reazione chimica scambia energia con l'ambiente: una combustione scalda, una busta di ghiaccio istantaneo raffredda, una pila produce lavoro elettrico. La termodinamica studia questi scambi e risponde a due domande. Quanta energia si libera o si assorbe in una trasformazione? E la trasformazione può avvenire da sola, o bisogna spingerla? La prima domanda porta all'energia interna e all'entalpia, la seconda all'entropia e all'energia libera. Un vantaggio della termodinamica è che non ha bisogno di sapere nulla di atomi e molecole: lavora solo con grandezze misurabili, e le sue conclusioni restano valide qualunque sia il modello della materia.

!!! note "Prerequisiti"
    - [Equazioni e stechiometria](../chimica/03-equazioni-e-stechiometria.md): rapporti stechiometrici, combustioni.
    - [Lo stato gassoso](../chimica/15-stato-gassoso.md#5-lequazione-di-stato-dei-gas-ideali): equazione di stato dei gas ideali.
    - [Passaggi di stato e diagrammi di fase](../chimica/21-passaggi-di-stato-e-diagrammi-di-fase.md#2-le-entalpie-di-transizione): calore specifico, entalpie di transizione.

---

## 1. Calore e lavoro: due modi di scambiare energia

Alla fine del Settecento si pensava che il calore fosse un fluido invisibile contenuto nei corpi. Benjamin Thompson, conte di Rumford (1753-1814), notò che durante la foratura delle canne dei cannoni si produceva calore in quantità apparentemente illimitata, finché la punta continuava a girare: il calore non usciva dal metallo, ma veniva dal **lavoro meccanico** della foratura.

Mezzo secolo dopo James Prescott Joule (1818-1889) misurò il rapporto preciso. In un recipiente isolato pieno d'acqua, un sistema di pale veniva fatto ruotare da pesi in discesa: il lavoro fatto dai pesi scaldava l'acqua, e il calore prodotto era sempre proporzionale al lavoro speso. Calore e lavoro, quindi, non sono sostanze diverse ma due modi diversi di trasferire la stessa cosa, l'**energia**.

- Il **lavoro** è energia trasferita con uno spostamento contro una forza. In meccanica vale forza per spostamento: sollevare una massa $m$ di un'altezza $\Delta h$ richiede un lavoro $m g \Delta h$. Tenere fermo un peso sopra la testa, per quanto faticoso, non è lavoro in senso fisico, perché non c'è spostamento.
- Il **calore** è energia trasferita a causa di una differenza di temperatura: passa spontaneamente dal corpo più caldo a quello più freddo.

L'unità SI dell'energia è il **joule** (J). Si usa ancora la **caloria** (cal), il calore che alza di 1 °C la temperatura di 1 g d'acqua: 1 cal = 4,184 J. Le «calorie» delle etichette alimentari sono in realtà chilocalorie.

## 2. Il linguaggio della termodinamica

### 2.1 Sistema e ambiente

Il **sistema** è la parte di universo che si studia, per esempio i reagenti e i prodotti di una reazione. Tutto il resto è l'**ambiente**. Insieme formano l'**universo**.

| Sistema | Che cosa scambia con l'ambiente | Esempio |
| --- | --- | --- |
| **aperto** | materia ed energia | una pentola d'acqua che bolle senza coperchio |
| **chiuso** | solo energia | una lattina di bibita sigillata in frigorifero |
| **isolato** | niente | (idealmente) un thermos perfetto |

Un sistema chiuso si dice **diatermico** se le sue pareti lasciano passare il calore, **adiabatico** se lo bloccano e permettono di scambiare solo lavoro. Una reazione in un recipiente chiuso è un sistema chiuso: la massa non cambia, l'energia sì.

### 2.2 Grandezze estensive e intensive

Si divida un campione in due metà uguali. Le grandezze che si dimezzano, come massa, volume, quantità di sostanza ed energia, si dicono **estensive**: dipendono dalla quantità di materia. Quelle che restano uguali, come temperatura, pressione e densità, si dicono **intensive**. Il rapporto fra due grandezze estensive è intensivo: la massa divisa per il volume dà la densità, l'energia divisa per le moli dà un'energia molare.

### 2.3 Funzioni di stato

Una **funzione di stato** è una grandezza che dipende solo dallo stato in cui il sistema si trova, e non dal percorso con cui ci è arrivato. Il saldo di un conto corrente è una funzione di stato: a fine mese conta quanto c'è sul conto, non quali spese e quali entrate lo hanno prodotto. Il numero di operazioni fatte, invece, dipende dal percorso.

Temperatura, pressione, volume, energia interna, entalpia, entropia ed energia libera sono funzioni di stato. Calore e lavoro **non** lo sono: per andare dallo stesso stato iniziale allo stesso stato finale si possono scambiare quantità diverse di calore e di lavoro. Il glucosio bruciato in un fornello e il glucosio «bruciato» nelle cellule durante la respirazione partono dagli stessi reagenti e arrivano agli stessi prodotti:

**C₆H₁₂O₆(s) + 6 O₂(g) → 6 CO₂(g) + 6 H₂O(l)**

L'energia complessiva liberata è la stessa, circa 2800 kJ per mole di glucosio, ma nel fornello esce tutta come calore, nella cellula circa il 40 % diventa lavoro chimico e il resto è calore.

Per le funzioni di stato conta solo la **variazione** fra stato finale e iniziale, indicata con $\Delta$: $\Delta X = X_{finale} - X_{iniziale}$.

### 2.4 I principi della termodinamica

La termodinamica poggia su pochi principi, generalizzazioni dell'esperienza che non sono mai state smentite.

- **Principio zero.** Se due corpi sono ciascuno in equilibrio termico con un terzo, sono in equilibrio termico anche fra loro. È ciò che permette di definire la temperatura e di misurarla con un termometro.
- **Primo principio.** L'energia si conserva: non si crea e non si distrugge, si trasferisce o si trasforma. Introduce l'energia interna.
- **Secondo principio.** I processi naturali hanno una direzione e non si invertono da soli. Introduce l'entropia e dice quali trasformazioni sono spontanee.
- **Terzo principio.** L'entropia di un cristallo perfetto allo zero assoluto è nulla. Fissa un riferimento per le entropie assolute.

## 3. Il primo principio

### 3.1 Energia interna

L'**energia interna** $U$ di un sistema è la somma di tutte le energie delle sue particelle: energia cinetica di traslazione, rotazione e vibrazione, ed energia potenziale delle interazioni fra nuclei ed elettroni, compresa quella immagazzinata nei legami chimici. Il suo valore assoluto non si può misurare, ma le sue variazioni sì. In una reazione chimica i legami si riorganizzano, l'energia interna cambia, e la differenza si manifesta come calore e lavoro scambiati con l'ambiente.

!!! tip "Da ricordare"
    **Primo principio.** La variazione di energia interna di un sistema chiuso è la somma del calore e del lavoro scambiati con l'ambiente:

    $$\Delta U = Q + W$$

    Convenzione dei segni: $Q$ e $W$ sono **positivi** quando l'energia **entra** nel sistema (calore assorbito, lavoro fatto sul sistema) e **negativi** quando **esce** (calore ceduto, lavoro fatto dal sistema).

!!! warning "Attenzione"
    Alcuni testi, soprattutto di fisica e di ingegneria, scrivono $\Delta U = Q - W$ e contano positivo il lavoro **fatto dal** sistema. Le due forme descrivono la stessa fisica con convenzioni diverse: prima di usare una formula bisogna controllare quale convenzione adotta il testo. Qui si usa sempre $\Delta U = Q + W$.

Due conseguenze immediate.

- In un **sistema isolato** $Q = 0$ e $W = 0$, quindi $\Delta U = 0$: l'energia interna di un sistema isolato è costante. L'universo è il sistema isolato per eccellenza, e la sua energia è costante.
- Poiché $U$ è una funzione di stato, la stessa variazione $\Delta U$ si può ottenere con combinazioni diverse di calore e lavoro. Una certa quantità di benzina bruciata in un piatto all'aperto produce solo calore; la stessa quantità bruciata in un motore produce anche lavoro, e quindi meno calore. Se stati iniziali e finali sono gli stessi, $\Delta U$ è identico nei due casi.

### 3.2 Calore specifico e capacità termica

Per scaldare un corpo serve tanto più calore quanto più è grande la sua massa e quanto più si vuole alzarne la temperatura. La **capacità termica** $C$ di un oggetto è il calore necessario per alzarne la temperatura di 1 K (o di 1 °C, che è lo stesso intervallo):

$$C = \frac{Q}{\Delta T} \qquad \text{in J/K}$$

Riferita a un grammo di sostanza si chiama **calore specifico** $c$, in J/(g·K); riferita a una mole, **capacità termica molare**, in J/(mol·K). Il calore scambiato da una massa $m$ che cambia temperatura di $\Delta T$, senza cambiare stato, è:

$$Q = m \cdot c \cdot \Delta T$$

| Sostanza | $c$ (J/(g·K)) |
| --- | --- |
| acqua liquida | 4,184 |
| etanolo | 2,44 |
| aria | 1,00 |
| alluminio | 0,900 |
| granito | 0,79 |
| ferro | 0,449 |
| rame | 0,385 |

L'acqua ha uno dei calori specifici più alti fra le sostanze comuni: serve molta energia per scaldarla, ma poi la trattiene a lungo. Per questo le città sul mare hanno estati meno calde e inverni meno freddi di quelle nell'entroterra, e l'acqua è il fluido usato negli impianti di riscaldamento e nei circuiti di raffreddamento. I metalli, con calori specifici bassi, si scaldano e si raffreddano in fretta: un radiatore di metallo cede rapidamente all'aria il calore che riceve.

### Esempio svolto

**Testo.** Una pentola d'alluminio da 2,00 kg contiene 1,50 L d'acqua. Quanto calore serve per portare pentola e acqua da 20 °C a 100 °C? Quale frazione va alla pentola?

**Svolgimento.**

$$Q_{Al} = 2000 \times 0{,}900 \times 80 = 1{,}44 \cdot 10^5 \text{ J} \qquad Q_{acqua} = 1500 \times 4{,}184 \times 80 = 5{,}02 \cdot 10^5 \text{ J}$$

$$Q_{tot} = 6{,}46 \cdot 10^5 \text{ J} = 646 \text{ kJ}$$

**Risultato.** Servono 646 kJ; il 22 % va a scaldare la pentola, pur essendo questa più pesante dell'acqua.

## 4. La calorimetria

Il calore scambiato in una reazione si misura con un **calorimetro**: un recipiente isolato in cui la reazione scalda o raffredda una quantità nota di materiale, di solito acqua. Dalla variazione di temperatura e dalla capacità termica del calorimetro si risale al calore. Se la reazione libera calore, il calorimetro lo assorbe, e viceversa:

$$Q_{reazione} = -C_{cal} \cdot \Delta T$$

### 4.1 La bomba calorimetrica: calore a volume costante

Nella **bomba calorimetrica** il campione brucia in ossigeno sotto pressione, dentro un contenitore d'acciaio chiuso e immerso in acqua. Il volume non può cambiare, quindi il sistema non compie lavoro di espansione ($W = 0$) e tutto il cambiamento di energia interna esce come calore:

$$\Delta U = Q_V$$

La capacità termica del calorimetro, acqua compresa, si determina prima bruciando una sostanza di riferimento di cui si conosce il calore di combustione.

### Esempio svolto

**Testo.** In una bomba calorimetrica con capacità termica 10,0 kJ/°C si bruciano 0,500 g di naftalene, C₁₀H₈ (128,17 g/mol). La temperatura sale di 2,01 °C. Calcola $\Delta U$ di combustione per mole di naftalene.

**Svolgimento.**

$$Q_{reazione} = -10{,}0 \times 2{,}01 = -20{,}1 \text{ kJ} \qquad n = \frac{0{,}500}{128{,}17} = 3{,}90 \cdot 10^{-3} \text{ mol}$$

$$\Delta U = \frac{-20{,}1}{3{,}90 \cdot 10^{-3}} = -5{,}15 \cdot 10^3 \text{ kJ/mol}$$

**Risultato.** $\Delta U_{comb} \approx -5150$ kJ/mol. Il segno negativo indica che l'energia esce dal sistema.

### 4.2 Il calorimetro a pressione costante

Per le reazioni in soluzione basta un recipiente isolato aperto, anche due bicchieri di polistirolo uno dentro l'altro. La pressione resta quella atmosferica, e il calore misurato è il calore a pressione costante, che come si vedrà nel paragrafo seguente è la variazione di entalpia.

### Esempio svolto

**Testo.** In un calorimetro di polistirolo si mescolano 50,0 mL di HCl 1,00 M e 50,0 mL di NaOH 1,00 M, entrambi a 22,0 °C. La temperatura sale a 28,8 °C. Calcola il calore di neutralizzazione per mole d'acqua formata. (Si assuma che la soluzione abbia massa 100 g e calore specifico 4,184 J/(g·K), e si trascuri la capacità termica del recipiente.)

**H⁺(aq) + OH⁻(aq) → H₂O(l)**

**Svolgimento.**

$$Q_{assorbito} = 100 \times 4{,}184 \times 6{,}8 = 2{,}85 \cdot 10^3 \text{ J}$$

Si formano 0,0500 mol d'acqua, e la reazione ha ceduto il calore assorbito dalla soluzione:

$$\Delta H = \frac{-2{,}85 \text{ kJ}}{0{,}0500 \text{ mol}} = -57 \text{ kJ/mol}$$

**Risultato.** Circa −57 kJ per mole d'acqua. Il valore è lo stesso per qualunque coppia di acido forte e base forte, perché la reazione è sempre H⁺ + OH⁻ → H₂O.

## 5. L'entalpia

### 5.1 Il lavoro di volume

La maggior parte delle reazioni non avviene in una bomba chiusa, ma in recipienti aperti, a pressione costante. Se la reazione produce gas, il sistema si espande e deve spingere indietro l'atmosfera: compie un **lavoro di volume**. Si pensi allo zinco che reagisce con l'acido cloridrico in un cilindro chiuso da un pistone mobile:

**Zn(s) + 2 HCl(aq) → ZnCl₂(aq) + H₂(g)**

L'idrogeno prodotto solleva il pistone contro la pressione esterna. A pressione costante il lavoro vale:

$$W = -P \Delta V$$

Il segno meno segue la convenzione del §3: quando il sistema si espande ($\Delta V > 0$) compie lavoro sull'ambiente e $W < 0$; quando si contrae, $W > 0$. Per solidi e liquidi le variazioni di volume sono piccolissime e il lavoro di volume è trascurabile. Per i gas, con l'equazione dei gas ideali a temperatura costante, $P\Delta V = \Delta n_{gas} RT$, dove $\Delta n_{gas}$ è la variazione delle moli di gas nella reazione.

### 5.2 Una nuova funzione di stato

A pressione costante il primo principio diventa $\Delta U = Q_P - P\Delta V$, cioè $Q_P = \Delta U + P\Delta V$. Conviene allora definire una nuova funzione di stato, l'**entalpia**:

$$H = U + PV$$

A pressione costante la sua variazione è $\Delta H = \Delta U + P\Delta V$, e quindi:

!!! tip "Da ricordare"
    $$\Delta H = Q_P$$

    La variazione di entalpia è il calore scambiato a pressione costante, così come la variazione di energia interna è il calore scambiato a volume costante ($\Delta U = Q_V$).

Visto che quasi tutte le reazioni di laboratorio, industriali e biologiche avvengono a pressione costante, l'entalpia è la grandezza che si usa per descriverne il bilancio termico. Si parla di entalpia di reazione, di combustione, di formazione, di transizione di fase.

La differenza fra $\Delta H$ e $\Delta U$ conta solo se cambiano le moli di gas:

$$\Delta H = \Delta U + \Delta n_{gas} RT$$

### Esempio svolto

**Testo.** Per la combustione del propano a 25 °C, con formazione di acqua liquida, $\Delta H = -2220$ kJ. Calcola $\Delta U$.

**C₃H₈(g) + 5 O₂(g) → 3 CO₂(g) + 4 H₂O(l)**

**Svolgimento.**

Moli di gas: 6 a sinistra (1 + 5), 3 a destra (l'acqua è liquida). $\Delta n_{gas} = 3 - 6 = -3$.

$$\Delta U = \Delta H - \Delta n_{gas} RT = -2220 - (-3)(8{,}314 \cdot 10^{-3})(298{,}15) = -2220 + 7{,}4 = -2213 \text{ kJ}$$

**Risultato.** $\Delta U = -2213$ kJ. La differenza è meno dello 0,4 %: il volume diminuisce e l'atmosfera compie un piccolo lavoro sul sistema.

### 5.3 Reazioni esotermiche ed endotermiche

$$\Delta H = H_{prodotti} - H_{reagenti}$$

- **Reazione esotermica**: i prodotti hanno entalpia minore dei reagenti, il sistema **cede** calore all'ambiente, $\Delta H < 0$. Esempio: la combustione del carbonio, C(grafite) + O₂(g) → CO₂(g), $\Delta H° = -393{,}5$ kJ.
- **Reazione endotermica**: i prodotti hanno entalpia maggiore, il sistema **assorbe** calore, $\Delta H > 0$. Esempio: la formazione dell'ossido di azoto dall'aria, N₂(g) + O₂(g) → 2 NO(g), $\Delta H° = +180{,}6$ kJ, che avviene solo ad altissima temperatura, nei fulmini e nei motori.

### 5.4 Le equazioni termochimiche

Un'**equazione termochimica** è un'equazione bilanciata accompagnata dal suo $\Delta H$. Il valore si riferisce alle quantità indicate dai coefficienti, e valgono tre regole.

1. **L'entalpia è estensiva.** Raddoppiando i coefficienti raddoppia $\Delta H$:

    **H₂(g) + ½ O₂(g) → H₂O(l)** $\quad \Delta H° = -285{,}8$ kJ

    **2 H₂(g) + O₂(g) → 2 H₂O(l)** $\quad \Delta H° = -571{,}6$ kJ

2. **La reazione inversa ha $\Delta H$ opposto.** Per decomporre 2 mol d'acqua in idrogeno e ossigeno servono +571,6 kJ.

3. **Lo stato fisico conta.** Se l'acqua si forma come vapore, una parte dell'energia resta nel vapore, e se ne libera meno:

    **H₂(g) + ½ O₂(g) → H₂O(g)** $\quad \Delta H° = -241{,}8$ kJ

    La differenza, 44,0 kJ, è l'entalpia di evaporazione dell'acqua a 25 °C. Per questo nelle equazioni termochimiche lo stato fisico va sempre indicato.

## 6. Entalpie standard di formazione

### 6.1 Lo stato standard

Il $\Delta H$ di una reazione dipende dalle condizioni: natura e quantità delle sostanze, stato fisico, temperatura e, poco, pressione. Per confrontare i dati si fissa uno **stato standard**: la forma pura e più stabile della sostanza alla pressione di 1 bar e alla temperatura considerata, di solito 25 °C (298,15 K). Per le sostanze in soluzione lo stato standard è la concentrazione 1 M. Le grandezze standard si indicano con il simbolo °: $\Delta H°$. Tabelle meno recenti usano come pressione standard 1 atm; la differenza sui valori è trascurabile.

### 6.2 L'entalpia di formazione

L'**entalpia standard di formazione**, $\Delta H°_f$, di un composto è la variazione di entalpia della reazione in cui **una mole** del composto, nel suo stato standard, si forma dagli **elementi** nei loro stati standard. Per il metano:

**C(grafite) + 2 H₂(g) → CH₄(g)** $\quad \Delta H°_f = -74{,}8$ kJ/mol

Per definizione, l'entalpia standard di formazione di un **elemento nella sua forma più stabile** è **zero**: formare O₂(g) da O₂(g) non comporta alcuna trasformazione. Vale zero per O₂(g), N₂(g), H₂(g), C(grafite), Fe(s), Br₂(l), ma non per O₃(g) o C(diamante), che non sono le forme più stabili.

| Sostanza | $\Delta H°_f$ (kJ/mol) | Sostanza | $\Delta H°_f$ (kJ/mol) |
| --- | --- | --- | --- |
| H₂O(l) | −285,8 | NH₃(g) | −45,9 |
| H₂O(g) | −241,8 | NO(g) | +90,3 |
| CO(g) | −110,5 | NO₂(g) | +33,2 |
| CO₂(g) | −393,5 | SO₂(g) | −296,8 |
| CH₄(g) | −74,8 | SO₃(g) | −395,7 |
| C₂H₆(g) | −84,7 | CaCO₃(s) | −1206,9 |
| C₃H₈(g) | −103,8 | CaO(s) | −635,1 |
| C₂H₅OH(l) | −277,7 | NaCl(s) | −411,2 |
| C₆H₁₂O₆(s) | −1273,3 | Fe₂O₃(s) | −824,2 |
| C(diamante) | +1,9 | Al₂O₃(s) | −1675,7 |

### 6.3 Calcolare l'entalpia di una reazione

Con le entalpie di formazione si calcola il $\Delta H°$ di qualunque reazione:

!!! tip "Da ricordare"
    $$\Delta H°_{reazione} = \sum \nu \, \Delta H°_f(\text{prodotti}) - \sum \nu \, \Delta H°_f(\text{reagenti})$$

    dove $\nu$ sono i coefficienti stechiometrici.

Il motivo è che la reazione si può immaginare in due tappe: prima si decompongono i reagenti negli elementi (con $\Delta H$ uguale a meno le loro entalpie di formazione), poi si formano i prodotti dagli elementi. Siccome l'entalpia è una funzione di stato, il percorso immaginario dà lo stesso risultato di quello reale.

### Esempio svolto

**Testo.** Calcola l'entalpia standard di combustione dell'etanolo liquido, con formazione di acqua liquida.

**C₂H₅OH(l) + 3 O₂(g) → 2 CO₂(g) + 3 H₂O(l)**

**Svolgimento.**

$$\Delta H° = [2(-393{,}5) + 3(-285{,}8)] - [(-277{,}7) + 3(0)]$$

$$\Delta H° = -787{,}0 - 857{,}4 + 277{,}7 = -1366{,}7 \text{ kJ}$$

**Risultato.** −1367 kJ per mole di etanolo. L'ossigeno, elemento nella sua forma stabile, non contribuisce.

### Esempio svolto

**Testo.** La reazione della termite, usata per saldare le rotaie, è:

**2 Al(s) + Fe₂O₃(s) → Al₂O₃(s) + 2 Fe(s)**

Calcola $\Delta H°$.

**Svolgimento.**

$$\Delta H° = [(-1675{,}7) + 2(0)] - [2(0) + (-824{,}2)] = -851{,}5 \text{ kJ}$$

**Risultato.** −851,5 kJ per mole di Fe₂O₃. Il calore è così tanto che il ferro prodotto esce fuso, oltre 2000 °C, e cola nella giunzione da saldare.

## 7. La legge di Hess

Siccome l'entalpia è una funzione di stato, vale la **legge di Hess**, formulata da Germain Hess (1802-1850) nel 1840:

!!! tip "Da ricordare"
    **Legge di Hess.** Se una reazione si può scrivere come somma di più reazioni, il suo $\Delta H$ è la somma dei $\Delta H$ di quelle reazioni.

La legge serve a ottenere il $\Delta H$ di reazioni difficili o impossibili da misurare direttamente. Si combinano equazioni termochimiche note, eventualmente rovesciandole (cambiando il segno di $\Delta H$) o moltiplicandole per un numero (moltiplicando anche $\Delta H$), in modo che la loro somma dia la reazione cercata.

### Esempio svolto

**Testo.** Bruciando carbonio con poco ossigeno si forma monossido di carbonio, ma è impossibile evitare che una parte diventi CO₂: il $\Delta H$ della reazione C(grafite) + ½ O₂(g) → CO(g) non si può misurare direttamente. Calcolalo da queste due combustioni, che si misurano facilmente:

(1) **C(grafite) + O₂(g) → CO₂(g)** $\quad \Delta H_1 = -393{,}5$ kJ

(2) **CO(g) + ½ O₂(g) → CO₂(g)** $\quad \Delta H_2 = -283{,}0$ kJ

**Svolgimento.**

Serve C a sinistra e CO a destra. Si tiene la (1) com'è e si rovescia la (2):

(1) **C(grafite) + O₂(g) → CO₂(g)** $\quad -393{,}5$ kJ

(2 rovesciata) **CO₂(g) → CO(g) + ½ O₂(g)** $\quad +283{,}0$ kJ

Sommando, CO₂ si elimina e di O₂ resta mezza mole a sinistra:

**C(grafite) + ½ O₂(g) → CO(g)** $\quad \Delta H = -393{,}5 + 283{,}0 = -110{,}5$ kJ

**Risultato.** $\Delta H°_f(\text{CO}) = -110{,}5$ kJ/mol, il valore della tabella.

La legge di Hess è già comparsa con i passaggi di stato: l'entalpia di sublimazione del ghiaccio è la somma di quelle di fusione e di evaporazione (vedi [Passaggi di stato e diagrammi di fase](../chimica/21-passaggi-di-stato-e-diagrammi-di-fase.md#22-che-cosa-dicono-i-numeri)). Con lo stesso ragionamento si stimano le entalpie di reazione dalle energie di legame (vedi [Legami multipli e idrocarburi](../chimica/12-legami-multipli-e-idrocarburi.md#5-ordine-energia-e-lunghezza-di-legame)).

## 8. La spontaneità

### 8.1 Processi spontanei e irreversibili

Molte trasformazioni avvengono da sole in un verso e mai nell'altro: l'acqua scende da una cascata e non risale; un oggetto di ferro lasciato all'aria umida arrugginisce, e la ruggine non torna ferro; il calore passa dalla tazza di tè calda alla mano fredda; un gas si espande nel vuoto e non si raccoglie da solo in un angolo. Sono **processi spontanei**: avvengono senza un intervento esterno continuo.

Un processo spontaneo si può invertire solo intervenendo dall'esterno e spendendo energia: una pompa riporta l'acqua in alto, un altoforno riduce gli ossidi di ferro a metallo. L'inversione però lascia sempre una traccia nell'ambiente. I processi naturali si dicono per questo **irreversibili**.

Un processo **reversibile**, al contrario, è un'idealizzazione: una trasformazione condotta così lentamente che il sistema passa per una serie di stati di equilibrio, e che basta una variazione infinitesima delle condizioni per invertire. L'evaporazione dell'acqua in un recipiente chiuso, alla temperatura in cui liquido e vapore sono in equilibrio, si avvicina a questo comportamento: raffreddando appena un po', il vapore torna liquido e il sistema ritorna allo stato iniziale. In un recipiente aperto, invece, il vapore si disperde e il processo è irreversibile.

### 8.2 L'energia non basta

Viene spontaneo pensare che i processi spontanei siano quelli che liberano energia, come una palla che rotola in discesa. Molte reazioni esotermiche sono effettivamente spontanee. Ma non tutte le reazioni spontanee sono esotermiche: il ghiaccio fonde da solo a 25 °C assorbendo calore, il nitrato d'ammonio si scioglie in acqua raffreddandola (vedi [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md#23-dissoluzioni-che-scaldano-e-dissoluzioni-che-raffreddano)). Serve un secondo criterio: l'entropia.

!!! warning "Attenzione"
    «Spontaneo» in termodinamica non vuol dire «veloce». Una miscela di idrogeno e ossigeno può restare indisturbata per anni, anche se la reazione che forma acqua è fortemente spontanea; il diamante è meno stabile della grafite, ma non si trasforma in grafite in tempi umani. La termodinamica dice se una reazione può avvenire; quanto in fretta avviene è il campo della [cinetica chimica](../chimica/24-cinetica-chimica.md).

## 9. L'entropia

### 9.1 Che cos'è

L'**entropia**, $S$, è una funzione di stato che misura in quanti modi diversi possono essere distribuite le particelle di un sistema, e la loro energia, senza che dall'esterno si noti differenza. Con un'immagine semplice, misura il **disordine** del sistema, o meglio la dispersione della sua energia.

- Un gas ha entropia molto maggiore di un liquido, e un liquido maggiore di un solido: le particelle di un gas possono occupare moltissime posizioni diverse.
- Una sostanza ha entropia maggiore ad alta temperatura: le particelle hanno più energia da distribuire in più modi.
- Una miscela ha entropia maggiore delle sostanze separate.

!!! info "Approfondimento"
    Ludwig Boltzmann diede all'entropia una formula microscopica: $S = k_B \ln W$, dove $W$ è il numero di disposizioni microscopiche (microstati) compatibili con lo stato del sistema e $k_B$ la costante di Boltzmann. La formula è incisa sulla sua tomba a Vienna. Un cristallo perfetto a 0 K ha una sola disposizione possibile, $W = 1$, e quindi $S = 0$: è il terzo principio.

### 9.2 Il secondo principio

L'entropia cambia in due modi.

- **Nel sistema**, per come si riorganizzano le particelle: $\Delta S_{sistema}$.
- **Nell'ambiente**, per il calore che il sistema gli cede o gli toglie. Se il sistema cede calore all'ambiente a temperatura $T$, l'ambiente si scalda e la sua entropia aumenta. Per una trasformazione a pressione costante:

    $$\Delta S_{ambiente} = \frac{Q_{ambiente}}{T} = -\frac{\Delta H_{sistema}}{T}$$

!!! tip "Da ricordare"
    **Secondo principio.** In ogni processo spontaneo l'entropia dell'universo aumenta:

    $$\Delta S_{universo} = \Delta S_{sistema} + \Delta S_{ambiente} > 0$$

    In un processo reversibile, all'equilibrio, $\Delta S_{universo} = 0$. Non esistono processi in cui $\Delta S_{universo} < 0$.

L'entropia di un sistema può anche diminuire, purché l'aumento nell'ambiente sia maggiore. Quando l'acqua congela, le molecole si ordinano in un cristallo e $\Delta S_{sistema} < 0$; ma il calore ceduto aumenta l'entropia dell'ambiente, e sotto 0 °C questo aumento prevale.

### 9.3 Entropie standard e entropia di reazione

A differenza dell'energia interna e dell'entalpia, per l'entropia esiste uno zero assoluto (terzo principio), e si possono misurare con metodi calorimetrici i valori **assoluti** delle entropie molari standard, $S°$, in J/(mol·K). Per tutte le sostanze, elementi compresi, $S° > 0$.

| Sostanza | $S°$ (J/(mol·K)) | Sostanza | $S°$ (J/(mol·K)) |
| --- | --- | --- | --- |
| C(diamante) | 2,4 | H₂(g) | 130,7 |
| C(grafite) | 5,7 | CH₄(g) | 186,3 |
| Fe(s) | 27,3 | H₂O(g) | 188,8 |
| CaO(s) | 38,1 | N₂(g) | 191,6 |
| H₂O(l) | 69,9 | NH₃(g) | 192,8 |
| NaCl(s) | 72,1 | CO(g) | 197,7 |
| CaCO₃(s) | 92,9 | O₂(g) | 205,2 |
| | | CO₂(g) | 213,8 |

I solidi rigidi hanno le entropie più basse (il diamante più di tutti), i gas le più alte. L'entropia standard di una reazione si calcola come quella dell'entalpia:

$$\Delta S°_{reazione} = \sum \nu\, S°(\text{prodotti}) - \sum \nu\, S°(\text{reagenti})$$

Il segno di $\Delta S$ si prevede spesso senza calcoli. L'entropia del sistema **aumenta** quando:

- da reagenti solidi o liquidi si formano prodotti gassosi;
- aumenta il numero di moli di gas;
- aumenta, in generale, il numero di particelle;
- una soluzione viene diluita o un solido si scioglie.

Diminuisce nei processi opposti.

### Esempio svolto

**Testo.** Calcola $\Delta S°$ per la sintesi dell'ammoniaca e per la decomposizione del carbonato di calcio, e spiega il segno.

**N₂(g) + 3 H₂(g) → 2 NH₃(g)**

**CaCO₃(s) → CaO(s) + CO₂(g)**

**Svolgimento.**

$$\Delta S°_{NH_3} = 2(192{,}8) - [191{,}6 + 3(130{,}7)] = 385{,}6 - 583{,}7 = -198{,}1 \text{ J/K}$$

$$\Delta S°_{CaCO_3} = (38{,}1 + 213{,}8) - 92{,}9 = +159{,}0 \text{ J/K}$$

**Risultato.** Nella sintesi dell'ammoniaca tutte le sostanze sono gassose, ma 4 mol di gas diventano 2: l'entropia diminuisce. Nella decomposizione del carbonato un solido produce un gas: l'entropia aumenta molto.

## 10. L'energia libera di Gibbs

### 10.1 Un unico criterio

Per decidere se una reazione è spontanea con il secondo principio bisognerebbe calcolare anche l'entropia dell'ambiente. Josiah Willard Gibbs (1839-1903) definì una funzione di stato che contiene tutte e due le informazioni guardando solo il sistema, l'**energia libera**:

$$G = H - TS$$

A temperatura e pressione costanti:

$$\Delta G = \Delta H - T\Delta S$$

Si può dimostrare che $\Delta G = -T\,\Delta S_{universo}$: un aumento dell'entropia dell'universo corrisponde a una diminuzione dell'energia libera del sistema.

!!! tip "Da ricordare"
    A temperatura e pressione costanti:

    - $\Delta G < 0$: la reazione è **spontanea** nel verso in cui è scritta;
    - $\Delta G > 0$: la reazione non è spontanea; è spontanea la reazione inversa;
    - $\Delta G = 0$: il sistema è all'**equilibrio**.

    Le reazioni con $\Delta G < 0$ si dicono anche **esoergoniche**, quelle con $\Delta G > 0$ **endoergoniche**.

### 10.2 Entalpia, entropia e temperatura

Il segno di $\Delta G$ dipende dalla competizione fra il termine entalpico $\Delta H$ e quello entropico $T\Delta S$, che pesa sempre di più all'aumentare della temperatura.

| $\Delta H$ | $\Delta S$ | $\Delta G = \Delta H - T\Delta S$ | Esempio |
| --- | --- | --- | --- |
| < 0 | > 0 | sempre < 0: spontanea a ogni temperatura | combustioni |
| > 0 | < 0 | sempre > 0: mai spontanea | 3 O₂ → 2 O₃ |
| < 0 | < 0 | < 0 solo a **bassa** T | sintesi di NH₃, congelamento dell'acqua |
| > 0 | > 0 | < 0 solo ad **alta** T | decomposizione di CaCO₃, fusione del ghiaccio |

Negli ultimi due casi esiste una temperatura di inversione in cui $\Delta G = 0$:

$$T = \frac{\Delta H}{\Delta S}$$

Per la fusione del ghiaccio, con $\Delta H = +6{,}01$ kJ/mol e $\Delta S = +22{,}0$ J/(mol·K), si trova $T = 6010 / 22{,}0 = 273$ K: proprio 0 °C, dove ghiaccio e acqua sono in equilibrio. Sopra prevale il termine entropico e il ghiaccio fonde; sotto prevale quello entalpico e l'acqua congela.

### Esempio svolto

**Testo.** Sopra quale temperatura la decomposizione del carbonato di calcio diventa spontanea a 1 bar? Si assuma che $\Delta H°$ e $\Delta S°$ non cambino con la temperatura.

**CaCO₃(s) → CaO(s) + CO₂(g)**

**Svolgimento.**

$$\Delta H° = [(-635{,}1) + (-393{,}5)] - (-1206{,}9) = +178{,}3 \text{ kJ}$$

Dall'esempio precedente, $\Delta S° = +159{,}0$ J/K. A 25 °C:

$$\Delta G° = 178{,}3 - 298{,}15 \times 0{,}1590 = 178{,}3 - 47{,}4 = +130{,}9 \text{ kJ}$$

La reazione non è spontanea. Diventa spontanea quando $T\Delta S > \Delta H$:

$$T = \frac{178\,300 \text{ J}}{159{,}0 \text{ J/K}} = 1121 \text{ K}$$

**Risultato.** Sopra circa 1120 K (850 °C). È il motivo per cui la calce viva, CaO, si produce cuocendo il calcare nelle fornaci a circa 900 °C.

### Esempio svolto

**Testo.** La sintesi dell'ammoniaca è spontanea a 25 °C? Fino a quale temperatura?

**N₂(g) + 3 H₂(g) → 2 NH₃(g)** $\quad \Delta H° = -91{,}8$ kJ; $\Delta S° = -198{,}1$ J/K

**Svolgimento.**

$$\Delta G° = -91{,}8 - 298{,}15 \times (-0{,}1981) = -91{,}8 + 59{,}1 = -32{,}7 \text{ kJ}$$

Spontanea a 25 °C. Il termine entropico è sfavorevole e cresce con $T$; la reazione resta spontanea finché $T < \Delta H / \Delta S$:

$$T = \frac{-91\,800}{-198{,}1} = 463 \text{ K}$$

**Risultato.** Spontanea a 25 °C e fino a circa 460 K (190 °C) in condizioni standard. Eppure l'industria la conduce intorno a 450 °C: a temperatura ambiente è troppo lenta. Il compromesso fra resa e velocità è discusso in [Equilibrio chimico](../chimica/23-equilibrio-chimico.md) e in [Cinetica chimica](../chimica/24-cinetica-chimica.md).

### 10.3 Energie libere standard di formazione

Come per l'entalpia, si definisce l'**energia libera standard di formazione**, $\Delta G°_f$, per la formazione di una mole di composto dagli elementi nei loro stati standard; per gli elementi nella forma più stabile vale zero. Allora:

$$\Delta G°_{reazione} = \sum \nu\, \Delta G°_f(\text{prodotti}) - \sum \nu\, \Delta G°_f(\text{reagenti})$$

Per esempio $\Delta G°_f(\text{NH}_3) = -16{,}4$ kJ/mol, e per la sintesi di 2 mol di ammoniaca si ottiene −32,8 kJ, come nell'esempio sopra.

### 10.4 Energia libera, equilibrio e pile

L'energia libera collega la termodinamica a due argomenti dei capitoli successivi.

- **L'equilibrio chimico.** Il $\Delta G°$ di una reazione determina la sua costante di equilibrio: $\Delta G° = -RT \ln K$. Un $\Delta G°$ molto negativo corrisponde a una $K$ molto grande, cioè a un equilibrio spostato verso i prodotti (vedi [Equilibrio chimico](../chimica/23-equilibrio-chimico.md)).
- **Le pile.** In una reazione redox l'energia libera può essere convertita in lavoro elettrico, e $\Delta G = -nFE$, dove $E$ è la forza elettromotrice della pila, $n$ il numero di elettroni scambiati e $F$ la costante di Faraday. Un $\Delta G$ negativo corrisponde a una f.e.m. positiva: tutti e due indicano una reazione spontanea (vedi [Celle galvaniche](../chimica/28-celle-galvaniche.md)).

---

## Esercizi

### Calore, lavoro, calorimetria

1. Un sistema assorbe 250 J di calore e compie sull'ambiente un lavoro di 90 J. Quanto vale $\Delta U$?

    ??? question "Soluzione"
        $Q = +250$ J, $W = -90$ J: $\Delta U = 250 - 90 = +160$ J.

2. Quanto calore serve per scaldare 8,00 L d'acqua da 15,0 °C a 38,0 °C? Quanto calore cede un blocco di rame da 3,20 kg che si raffredda di 45,0 °C?

    ??? question "Soluzione"
        Acqua: $8000 \times 4{,}184 \times 23{,}0 = 7{,}70 \cdot 10^5$ J = 770 kJ. Rame: $3200 \times 0{,}385 \times (-45{,}0) = -5{,}54 \cdot 10^4$ J, cioè cede 55,4 kJ.

3. Un pezzo di metallo da 50,0 g a 100,0 °C viene immerso in 100 g d'acqua a 20,0 °C in un calorimetro isolato. La temperatura finale è 24,0 °C. Qual è il calore specifico del metallo? Di quale metallo potrebbe trattarsi?

    ??? question "Soluzione"
        Calore assorbito dall'acqua: $100 \times 4{,}184 \times 4{,}0 = 1674$ J, uguale a quello ceduto dal metallo, che si raffredda di 76,0 °C: $c = 1674 / (50{,}0 \times 76{,}0) = 0{,}44$ J/(g·K). È compatibile con il ferro.

4. Per la reazione N₂(g) + 3 H₂(g) → 2 NH₃(g) a 25 °C, $\Delta H° = -91{,}8$ kJ. Calcola $\Delta U$.

    ??? question "Soluzione"
        $\Delta n_{gas} = 2 - 4 = -2$. $\Delta U = \Delta H - \Delta n RT = -91{,}8 + 2 \times 8{,}314 \cdot 10^{-3} \times 298{,}15 = -91{,}8 + 5{,}0 = -86{,}8$ kJ.

### Entalpia e legge di Hess

1. Con le entalpie di formazione della tabella calcola $\Delta H°$ per la combustione del metano, una volta con acqua liquida e una volta con acqua vapore. Da che cosa dipende la differenza?

    ??? question "Soluzione"
        Acqua liquida: $(-393{,}5) + 2(-285{,}8) - (-74{,}8) = -890{,}3$ kJ. Acqua vapore: $(-393{,}5) + 2(-241{,}8) - (-74{,}8) = -802{,}3$ kJ. La differenza, 88,0 kJ, è l'entalpia di evaporazione di 2 mol d'acqua.

2. Calcola $\Delta H°$ della combustione completa del glucosio, C₆H₁₂O₆(s) + 6 O₂(g) → 6 CO₂(g) + 6 H₂O(l). Quanta energia libera, in kJ, l'ossidazione di 10,0 g di glucosio?

    ??? question "Soluzione"
        $\Delta H° = 6(-393{,}5) + 6(-285{,}8) - (-1273{,}3) = -2802{,}5$ kJ per mole. 10,0 g sono $10{,}0 / 180{,}16 = 0{,}0555$ mol: si liberano $0{,}0555 \times 2802{,}5 = 156$ kJ.

3. Calcola $\Delta H°$ per 2 SO₂(g) + O₂(g) → 2 SO₃(g).

    ??? question "Soluzione"
        $2(-395{,}7) - 2(-296{,}8) = -197{,}8$ kJ.

4. Le entalpie di combustione dell'etilene (C₂H₄), dell'idrogeno e dell'etano sono −1411,0, −285,8 e −1560,7 kJ/mol. Calcola con la legge di Hess $\Delta H$ dell'idrogenazione C₂H₄(g) + H₂(g) → C₂H₆(g).

    ??? question "Soluzione"
        Si sommano la combustione dell'etilene e quella dell'idrogeno e si toglie (cioè si rovescia) quella dell'etano: $\Delta H = -1411{,}0 - 285{,}8 + 1560{,}7 = -136{,}1$ kJ.

5. Sapendo che C(grafite) → C(diamante) ha $\Delta H° = +1{,}9$ kJ, quale delle due forme libera più calore bruciando? Di quanto?

    ??? question "Soluzione"
        Il diamante, che ha entalpia maggiore: bruciando una mole libera 1,9 kJ in più della grafite (−395,4 contro −393,5 kJ).

### Entropia ed energia libera

1. Prevedi il segno di $\Delta S$ per: (a) H₂O(g) → H₂O(l); (b) 2 KClO₃(s) → 2 KCl(s) + 3 O₂(g); (c) NaCl(s) → Na⁺(aq) + Cl⁻(aq); (d) 2 NO₂(g) → N₂O₄(g).

    ??? question "Soluzione"
        (a) Negativo: un gas condensa. (b) Positivo: da un solido si forma un gas. (c) Positivo: il cristallo si disperde in ioni in soluzione. (d) Negativo: diminuiscono le moli di gas.

2. Calcola l'entropia di evaporazione dell'acqua al suo punto di ebollizione normale ($\Delta H_{vap} = 40{,}7$ kJ/mol). Perché in quel punto $\Delta G = 0$?

    ??? question "Soluzione"
        All'ebollizione normale liquido e vapore sono in equilibrio a 1 atm, quindi $\Delta G = 0$ e $\Delta S = \Delta H / T = 40\,700 / 373{,}15 = 109$ J/(mol·K).

3. Per 2 SO₂(g) + O₂(g) → 2 SO₃(g), $\Delta H° = -197{,}8$ kJ e $\Delta S° = -188{,}0$ J/K. La reazione è spontanea a 25 °C? Fino a quale temperatura?

    ??? question "Soluzione"
        $\Delta G° = -197{,}8 + 298{,}15 \times 0{,}1880 = -141{,}7$ kJ: spontanea. Resta spontanea fino a $T = 197\,800 / 188{,}0 = 1052$ K, circa 780 °C.

4. La reazione C(grafite) + CO₂(g) → 2 CO(g) ha $\Delta H° = +172{,}5$ kJ e $\Delta S° = +175{,}9$ J/K. A che temperatura diventa spontanea? Perché negli altiforni, molto caldi, il carbone produce soprattutto CO?

    ??? question "Soluzione"
        $T = 172\,500 / 175{,}9 = 981$ K, circa 710 °C. Negli altiforni la temperatura è molto più alta: la CO₂ formata reagisce con altro carbone e si trasforma in CO, che è il vero riducente degli ossidi di ferro.

5. Una reazione ha $\Delta H > 0$ e $\Delta S < 0$. Può diventare spontanea cambiando la temperatura?

    ??? question "Soluzione"
        No: $\Delta G = \Delta H - T\Delta S$ è la somma di due termini positivi a qualunque temperatura. È spontanea solo la reazione inversa.

---

!!! note "Vedi anche"
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md) — il legame fra $\Delta G°$ e costante di equilibrio.
    - [Cinetica chimica](../chimica/24-cinetica-chimica.md) — perché una reazione spontanea può essere lentissima.
    - [Celle galvaniche](../chimica/28-celle-galvaniche.md) — energia libera e forza elettromotrice.
