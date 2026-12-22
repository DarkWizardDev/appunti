# Passaggi di stato e diagrammi di fase

Ghiaccio, acqua e vapore sono la stessa sostanza in tre stati diversi, e si passa dall'uno all'altro cambiando temperatura o pressione. Questo capitolo misura l'energia in gioco nei passaggi di stato, la segue in una curva di riscaldamento e poi riassume tutto in un'unica mappa, il diagramma di stato, che dice in quale stato si trova una sostanza per ogni coppia di temperatura e pressione. I due diagrammi più importanti, quello dell'acqua e quello della CO₂, spiegano fenomeni come il ghiaccio secco, la liofilizzazione, il caffè decaffeinato e il sale sulle strade.

!!! note "Prerequisiti"
    - [Stato liquido](../chimica/18-stato-liquido.md#5-la-tensione-di-vapore): tensione di vapore ed ebollizione.
    - [Forze intermolecolari](../chimica/17-forze-intermolecolari.md#53-il-ghiaccio-galleggia): legame idrogeno e struttura del ghiaccio.
    - [Proprietà colligative](../chimica/20-proprieta-colligative.md#7-crioscopia-ed-ebullioscopia): crioscopia ed ebullioscopia.

---

## 1. I passaggi di stato

Un **passaggio di stato** (o transizione di fase) è la trasformazione di una sostanza da uno stato di aggregazione a un altro. I passaggi sono sei, a coppie opposte:

| Da → a | Passaggio | Inverso |
| --- | --- | --- |
| solido → liquido | **fusione** | **solidificazione** |
| liquido → gas | **evaporazione** (o vaporizzazione) | **condensazione** |
| solido → gas | **sublimazione** | **brinamento** |

Fornendo calore si favoriscono i passaggi verso stati meno ordinati, in cui le particelle sono meno legate fra loro (solido → liquido → gas). Sottraendo calore avvengono i passaggi inversi. La **pressione** agisce al contrario della temperatura: aumentandola si favoriscono i passaggi verso gli stati più compatti (gas → liquido → solido), diminuendola quelli opposti.

## 2. Le entalpie di transizione

### 2.1 Quanta energia serve

Per fondere un solido o far evaporare un liquido bisogna vincere le forze intermolecolari, e questo richiede energia. A pressione costante, il calore assorbito si chiama **entalpia** del passaggio di stato, $\Delta H$, e si esprime di solito per mole. Per l'acqua:

| Passaggio | Trasformazione | $\Delta H$ (kJ/mol) |
| --- | --- | --- |
| fusione | H₂O(s) → H₂O(l) | $\Delta H_{fus} = +6{,}01$ |
| evaporazione (a 100 °C) | H₂O(l) → H₂O(g) | $\Delta H_{vap} = +40{,}7$ |
| sublimazione (a 0 °C) | H₂O(s) → H₂O(g) | $\Delta H_{sub} \approx +51$ |

Il segno positivo indica che il sistema **assorbe** calore. I passaggi inversi hanno la stessa entalpia con il segno opposto: condensando, il vapore restituisce all'ambiente tutta l'energia che aveva assorbito evaporando.

### 2.2 Che cosa dicono i numeri

- **$\Delta H_{vap}$ è molto più grande di $\Delta H_{fus}$**, quasi sette volte. Quando il ghiaccio fonde si rompe solo una parte dei legami idrogeno e le molecole restano a contatto; quando l'acqua evapora le molecole devono separarsi del tutto.
- **$\Delta H_{sub} \approx \Delta H_{fus} + \Delta H_{vap}$** alla stessa temperatura. A 0 °C $\Delta H_{vap}$ vale 45,0 kJ/mol, più che a 100 °C, e la somma è $6{,}01 + 45{,}0 \approx 51$ kJ/mol. Passare da solido a gas in un colpo solo o in due tappe, passando dal liquido, richiede la stessa energia, perché il punto di partenza e quello di arrivo sono gli stessi. È un primo esempio della legge di Hess (vedi [Termodinamica chimica](../chimica/22-termodinamica-chimica.md)).
- **Il vapore scotta più dell'acqua bollente.** Una goccia d'acqua a 100 °C cede alla pelle solo il calore del raffreddamento; il vapore a 100 °C, condensando sulla pelle, cede in più i 40,7 kJ/mol dell'evaporazione. Per la stessa ragione, al contrario, il sudore che evapora sottrae molto calore al corpo e lo raffredda.

Le entalpie di transizione crescono con l'intensità delle forze intermolecolari: per l'etere dietilico $\Delta H_{vap}$ è 27 kJ/mol, per l'etanolo 39 kJ/mol, per l'acqua 40,7 kJ/mol.

## 3. Le curve di riscaldamento

### 3.1 Soste termiche

Se si scalda un solido a pressione costante, fornendo calore a velocità costante, e si registra la temperatura, si ottiene una **curva di riscaldamento**. Questa è quella di una mole d'acqua (18,0 g) da −20 °C a 120 °C, a 1 atm, disegnata in scala:

<figure>
<svg viewBox="0 0 440 260" width="440" role="img" aria-label="Curva di riscaldamento di una mole d'acqua da -20 a 120 gradi a 1 atm" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="60" y1="15" x2="60" y2="225"/>
    <line x1="60" y1="225" x2="410" y2="225"/>
    <path stroke-width="2.5" d="M 60 220 L 64.6 191.4 L 101.1 191.4 L 146.8 48.6 L 393.9 48.6 L 398.3 20"/>
    <line x1="60" y1="191.4" x2="410" y2="191.4" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="60" y1="48.6" x2="146.8" y2="48.6" stroke-width="1" stroke-dasharray="2 3"/>
    <g stroke-width="1">
      <line x1="120.7" y1="225" x2="120.7" y2="230"/>
      <line x1="181.4" y1="225" x2="181.4" y2="230"/>
      <line x1="242.1" y1="225" x2="242.1" y2="230"/>
      <line x1="302.8" y1="225" x2="302.8" y2="230"/>
      <line x1="363.5" y1="225" x2="363.5" y2="230"/>
    </g>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="4" y="24">T (°C)</text>
    <text x="38" y="196">0</text>
    <text x="28" y="53">100</text>
    <text x="30" y="224">−20</text>
    <text x="54" y="242">0</text>
    <text x="113" y="242">10</text>
    <text x="174" y="242">20</text>
    <text x="235" y="242">30</text>
    <text x="296" y="242">40</text>
    <text x="356" y="242">50</text>
    <text x="230" y="257">calore fornito (kJ)</text>
    <text x="62" y="186" font-size="11">fusione</text>
    <text x="230" y="42" font-size="11">evaporazione</text>
    <text x="68" y="214" font-size="11">ghiaccio</text>
    <text x="128" y="140" font-size="11">acqua</text>
    <text x="400" y="38" font-size="11">vapore</text>
  </g>
</svg>
<figcaption>Curva di riscaldamento di 1 mol d'acqua a 1 atm. I tratti orizzontali sono le soste termiche di fusione (0 °C) ed evaporazione (100 °C).</figcaption>
</figure>

La curva ha due tipi di tratti.

- **Tratti inclinati**: si scalda una sola fase (ghiaccio, acqua o vapore). Tutto il calore aumenta l'energia cinetica delle particelle e la temperatura sale secondo

    $$Q = m \cdot c \cdot \Delta T$$

    dove $c$ è il **calore specifico**, il calore necessario per alzare di 1 °C la temperatura di 1 g di sostanza. Per l'acqua liquida $c = 4{,}184$ J/(g·K), per il ghiaccio 2,09 J/(g·K), per il vapore 2,01 J/(g·K). La pendenza dei tratti è diversa perché il calore specifico è diverso: l'acqua liquida, con il calore specifico più alto, si scalda più lentamente.

- **Tratti orizzontali**: due fasi coesistono e una si trasforma nell'altra. Sono le **soste termiche**: la temperatura resta costante finché tutto il solido non è fuso, o tutto il liquido evaporato. Il calore serve a rompere le forze fra le molecole, non ad aumentarne l'energia cinetica media. Il calore assorbito è $Q = n \cdot \Delta H$.

La sosta di evaporazione è lunga quasi sette volte quella di fusione, come il rapporto fra $\Delta H_{vap}$ e $\Delta H_{fus}$. In tutto, portare una mole di ghiaccio da −20 °C a vapore a 120 °C richiede circa 56 kJ, e i tre quarti servono per la sola evaporazione.

### 3.2 Sostanze che non bollono

Quasi tutte le sostanze possono esistere come solido, liquido e gas, a seconda di temperatura e pressione. Alcune però si decompongono prima di arrivare all'ebollizione. Lo zucchero da tavola fonde intorno a 160-180 °C e subito comincia a decomporsi: diventa caramello, prima chiaro e poi scuro, e scaldando ancora brucia e diventa amaro. Non ha una temperatura di ebollizione, perché le sue molecole si rompono prima di potersi separare intatte.

### Esempio svolto

**Testo.** Quanto ghiaccio a 0 °C bisogna mettere in 300 g di bibita a 25 °C per portarla a 5 °C? Si tratti la bibita come acqua e si trascurino gli scambi di calore con l'ambiente.

**Svolgimento.**

Calore che la bibita cede raffreddandosi da 25 a 5 °C:

$$Q = 300 \times 4{,}184 \times 20 = 2{,}51 \cdot 10^4 \text{ J}$$

Ogni grammo di ghiaccio assorbe il calore di fusione, $6010 / 18{,}02 = 333{,}5$ J/g, e poi quello per scaldare l'acqua di fusione da 0 a 5 °C, $4{,}184 \times 5 = 20{,}9$ J/g:

$$m_{ghiaccio} = \frac{2{,}51 \cdot 10^4}{333{,}5 + 20{,}9} = 70{,}8 \text{ g}$$

**Risultato.** Circa 71 g di ghiaccio. Il grosso dell'effetto viene dalla fusione: 71 g di acqua a 0 °C, da soli, non basterebbero a raffreddare la bibita fino a 5 °C.

## 4. I diagrammi di stato

### 4.1 Una mappa pressione-temperatura

Lo stato di una sostanza pura dipende da temperatura e pressione. Il **diagramma di stato** (o diagramma di fase) è un grafico pressione-temperatura diviso in zone, i **campi di esistenza** del solido, del liquido e del vapore. Un punto all'interno di un campo dice che in quelle condizioni la sostanza si trova in quello stato.

Le zone sono separate da tre **curve di equilibrio**, lungo le quali coesistono due fasi:

- la **curva di sublimazione**, fra solido e vapore: dà la tensione di vapore del solido a ogni temperatura;
- la **curva di evaporazione**, fra liquido e vapore: dà la tensione di vapore del liquido (vedi [Stato liquido](../chimica/18-stato-liquido.md#5-la-tensione-di-vapore));
- la **curva di fusione**, fra solido e liquido: dice come cambia la temperatura di fusione con la pressione.

Il diagramma è la proiezione sul piano P-T di una superficie più completa nello spazio pressione-volume-temperatura. Una sezione di quella superficie a temperatura costante sono le isoterme dei gas reali (vedi [Lo stato gassoso](../chimica/15-stato-gassoso.md#83-le-isoterme-della-co2)).

### 4.2 Punti speciali

- **Punto triplo**: le tre curve si incontrano in un punto, l'unico in cui solido, liquido e vapore coesistono in equilibrio.
- **Punti normali di fusione e di ebollizione**: le intersezioni delle curve di fusione e di evaporazione con la retta orizzontale a 1 atm.
- **Punto critico**: la curva di evaporazione non prosegue all'infinito ma finisce in un punto, alla **temperatura critica** $T_c$ e alla **pressione critica** $P_c$.

La temperatura critica è la temperatura più alta alla quale il liquido può esistere. Sotto $T_c$ un gas si può liquefare comprimendolo; sopra $T_c$ nessuna pressione basta, e bisogna prima raffreddarlo (vedi [Lo stato gassoso](../chimica/15-stato-gassoso.md#84-liquefazione-e-temperatura-critica)).

### 4.3 Il fluido supercritico

Scaldando un liquido in un contenitore aperto, a un certo punto bolle. In un contenitore chiuso e robusto non può bollire: il vapore che si forma non sfugge, e temperatura e tensione di vapore crescono insieme. Avvicinandosi al punto critico si osservano tre cose:

- la densità del liquido diminuisce, perché si dilata, e quella del vapore aumenta, perché si comprime: le due densità si avvicinano;
- la tensione superficiale del liquido tende a zero e il menisco che separa liquido e vapore si fa sempre più sottile;
- al punto critico il menisco scompare e resta una sola fase.

Una sostanza oltre il punto critico è un **fluido supercritico**. Come un gas si espande fino a occupare tutto il volume disponibile e si muove con facilità attraverso i materiali porosi; come un liquido ha molecole vicine fra loro e può sciogliere altre sostanze.

!!! warning "Attenzione"
    Per avere un fluido supercritico bisogna superare **sia** la temperatura critica **sia** la pressione critica. Una CO₂ a 40 °C ma a 60 atm, per esempio, è sopra $T_c$ (31,0 °C) ma sotto $P_c$ (72,8 atm): è semplicemente un gas compresso.

## 5. Il diagramma di stato dell'acqua

<figure>
<svg viewBox="0 0 420 250" width="420" role="img" aria-label="Diagramma di stato schematico dell'acqua" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="30" y1="15" x2="30" y2="225"/>
    <line x1="30" y1="225" x2="400" y2="225"/>
    <path stroke-width="2.5" d="M 45 215 Q 100 200 130 170"/>
    <path stroke-width="2.5" d="M 130 170 Q 250 120 360 40"/>
    <path stroke-width="2.5" d="M 130 170 L 116 20"/>
    <line x1="30" y1="112" x2="400" y2="112" stroke-width="1" stroke-dasharray="5 4"/>
  </g>
  <g fill="currentColor" font-family="sans-serif">
    <circle cx="130" cy="170" r="3.5"/>
    <circle cx="360" cy="40" r="3.5"/>
    <circle cx="124.6" cy="112" r="3.5"/>
    <circle cx="247.5" cy="112" r="3.5"/>
    <g font-size="12">
      <text x="10" y="24">P</text>
      <text x="390" y="242">T</text>
      <text x="36" y="108">1 atm</text>
      <text x="50" y="60" font-weight="bold">SOLIDO</text>
      <text x="175" y="65" font-weight="bold">LIQUIDO</text>
      <text x="300" y="205" font-weight="bold">VAPORE</text>
    </g>
    <g font-size="11">
      <text x="138" y="182">punto triplo: 0,01 °C; 4,58 torr</text>
      <text x="200" y="30">punto critico: 374 °C; 218 atm</text>
      <text x="100" y="130">0 °C</text>
      <text x="254" y="128">100 °C</text>
      <text x="40" y="200">sublimazione</text>
      <text x="290" y="96">evaporazione</text>
      <text x="122" y="35">fusione</text>
    </g>
  </g>
</svg>
<figcaption>Diagramma di stato dell'acqua (schematico, non in scala). La linea tratteggiata è la pressione di 1 atm; i punti su di essa sono la fusione normale (0 °C) e l'ebollizione normale (100 °C).</figcaption>
</figure>

| Punto | Temperatura | Pressione | Significato |
| --- | --- | --- | --- |
| punto triplo | 0,01 °C | 4,58 torr (0,006 atm) | ghiaccio, acqua e vapore in equilibrio |
| fusione normale | 0 °C | 1 atm | il ghiaccio fonde a pressione atmosferica |
| ebollizione normale | 100 °C | 1 atm | l'acqua bolle a pressione atmosferica |
| punto critico | 374 °C | 218 atm | oltre, non esiste acqua liquida |

### 5.1 L'anomalia della curva di fusione

Per quasi tutte le sostanze la curva di fusione pende verso destra: aumentando la pressione serve una temperatura più alta per fondere il solido. Per l'acqua pende **verso sinistra**: aumentando la pressione la temperatura di fusione del ghiaccio **diminuisce**, di circa 0,0074 °C per atmosfera. L'andamento continua fino a circa 2000 atm; a pressioni ancora più alte si formano altre forme cristalline di ghiaccio, più dense, e la temperatura di fusione torna a salire.

La ragione sta nella densità. Una pressione più alta favorisce sempre la fase più densa, quella che occupa meno volume. Per quasi tutte le sostanze la fase più densa è il solido, ma per l'acqua è il liquido: il ghiaccio, con la sua struttura aperta tenuta dai legami idrogeno, è meno denso dell'acqua (vedi [Forze intermolecolari](../chimica/17-forze-intermolecolari.md#53-il-ghiaccio-galleggia)). Comprimendo il ghiaccio lo si spinge quindi verso il liquido.

L'acqua liquida raggiunge la densità massima a 4 °C. Sotto i 4 °C diventa via via meno densa, e solidificando perde ancora densità. D'inverno, quindi, l'acqua a 4 °C scende sul fondo dei laghi e quella più fredda resta in superficie, dove gela per prima. Il fondo rimane liquido, a circa 4 °C, sotto uno strato di ghiaccio che lo isola.

!!! info "Approfondimento"
    Si sente spesso dire che si scivola sul ghiaccio perché la pressione della lama del pattino lo fa fondere. I numeri non tornano: anche la pressione sotto una lama sottile abbassa la temperatura di fusione di pochi gradi, eppure si pattina benissimo a −20 °C. Lo strato d'acqua che fa scivolare si deve soprattutto al calore prodotto dall'attrito e a un sottilissimo strato superficiale del ghiaccio che resta quasi liquido anche sotto zero.

### 5.2 I cristalli di neve

I cristalli di neve hanno sempre simmetria a sei punte, il riflesso a scala visibile del reticolo esagonale del ghiaccio. La forma precisa, invece, dipende da temperatura e umidità dell'aria in cui il cristallo cresce: piastrine, colonne, aghi o stelle ramificate. Il fisico giapponese Ukichiro Nakaya, negli anni Trenta, riuscì a far crescere cristalli di neve artificiali in laboratorio e raccolse queste corrispondenze in un diagramma che porta il suo nome.

### Esempio svolto

**Testo.** Un panno bagnato steso all'aperto a −10 °C prima gela, poi dopo qualche giorno è asciutto, pur senza che la temperatura salga mai sopra zero. A −10 °C la tensione di vapore del ghiaccio è 1,95 torr. Spiega con il diagramma di stato.

**Svolgimento.**

A −10 °C e 1 atm il punto sul diagramma è nel campo del solido: l'acqua del panno gela. Ma il ghiaccio ha una sua tensione di vapore, data dalla curva di sublimazione: a −10 °C vale 1,95 torr. Se nell'aria la pressione parziale del vapore acqueo è più bassa, come accade con l'aria fredda e secca, il ghiaccio sublima: le molecole passano direttamente da solido a vapore e se ne vanno con l'aria.

**Risultato.** Il panno si asciuga per sublimazione, senza passare per l'acqua liquida. È lo stesso principio della liofilizzazione.

### 5.3 La liofilizzazione

La **liofilizzazione** toglie l'acqua da alimenti, farmaci o campioni biologici rovinandone il meno possibile la struttura. Si svolge in due tappe:

1. **congelamento**: il prodotto viene congelato e l'acqua che contiene diventa ghiaccio;
2. **sublimazione sotto vuoto**: la pressione viene portata sotto quella del punto triplo, 4,58 torr, e il ghiaccio, scaldato leggermente, sublima. Il vapore viene aspirato e raccolto su una superficie molto fredda.

Sotto la pressione del punto triplo l'acqua liquida non può esistere: nel diagramma, sotto il punto triplo, c'è solo la curva di sublimazione. Il ghiaccio passa direttamente a vapore senza fondere, quindi senza che l'acqua liquida sciolga, sposti o danneggi i componenti del prodotto. I prodotti liofilizzati si conservano a temperatura ambiente, sono leggeri da trasportare e si reidratano in fretta e completamente, conservando quasi intatti sapore, odore, colore e nutrienti. Sono liofilizzati il caffè solubile di qualità, molti vaccini e antibiotici, il cibo degli astronauti.

## 6. Il diagramma di stato della CO₂

<figure>
<svg viewBox="0 0 420 250" width="420" role="img" aria-label="Diagramma di stato schematico della CO2" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="30" y1="15" x2="30" y2="225"/>
    <line x1="30" y1="225" x2="400" y2="225"/>
    <path stroke-width="2.5" d="M 40 215 Q 110 195 150 150"/>
    <path stroke-width="2.5" d="M 150 150 Q 250 120 330 40"/>
    <path stroke-width="2.5" d="M 150 150 L 178 20"/>
    <line x1="30" y1="200" x2="400" y2="200" stroke-width="1" stroke-dasharray="5 4"/>
  </g>
  <g fill="currentColor" font-family="sans-serif">
    <circle cx="150" cy="150" r="3.5"/>
    <circle cx="330" cy="40" r="3.5"/>
    <circle cx="80.5" cy="200" r="3.5"/>
    <g font-size="12">
      <text x="10" y="24">P</text>
      <text x="390" y="242">T</text>
      <text x="340" y="196">1 atm</text>
      <text x="60" y="80" font-weight="bold">SOLIDO</text>
      <text x="200" y="65" font-weight="bold">LIQUIDO</text>
      <text x="230" y="180" font-weight="bold">VAPORE</text>
    </g>
    <g font-size="11">
      <text x="158" y="162">punto triplo: −56,6 °C; 5,11 atm</text>
      <text x="250" y="34">punto critico: 31,0 °C; 72,8 atm</text>
      <text x="60" y="218">−78,5 °C</text>
    </g>
  </g>
</svg>
<figcaption>Diagramma di stato della CO₂ (schematico, non in scala). La retta di 1 atm passa sotto il punto triplo e incontra solo la curva di sublimazione.</figcaption>
</figure>

La CO₂ è il caso «normale»: il solido è più denso del liquido e la curva di fusione pende verso destra.

| Punto | Temperatura | Pressione |
| --- | --- | --- |
| sublimazione a 1 atm | −78,5 °C | 1 atm |
| punto triplo | −56,6 °C | 5,11 atm |
| punto critico | 31,0 °C | 72,8 atm |

### 6.1 Il ghiaccio secco

Il punto triplo della CO₂ è a 5,11 atm, molto sopra la pressione atmosferica. La retta di 1 atm passa quindi sotto il punto triplo e attraversa solo il campo del solido e quello del vapore: a pressione atmosferica la CO₂ liquida **non può esistere**. Scaldando la CO₂ solida a 1 atm, a −78,5 °C passa direttamente a gas. Per questo si chiama **ghiaccio secco**: raffredda come il ghiaccio, ma non lascia nessun liquido. Si usa per trasportare alimenti surgelati e campioni biologici e, insieme all'acqua calda, per gli effetti di nebbia a teatro.

Negli estintori a CO₂, invece, la CO₂ è liquida: a temperatura ambiente, sotto i 31 °C, basta una pressione di circa 60 atm per tenerla allo stato liquido.

### 6.2 La CO₂ supercritica

Sopra 31,0 °C e 72,8 atm la CO₂ è un fluido supercritico. La temperatura critica bassa la rende facile da raggiungere, ed è un ottimo solvente di estrazione:

- penetra facilmente nei materiali porosi, perché si muove come un gas;
- scioglie bene molte sostanze organiche, perché è densa come un liquido;
- non è tossica, non è infiammabile e costa poco;
- alla fine basta abbassare la pressione: la CO₂ torna gas e se ne va, senza lasciare residui di solvente nel prodotto.

L'applicazione più nota è la **decaffeinizzazione** del caffè. La CO₂ supercritica viene fatta passare attraverso i chicchi verdi inumiditi ed estrae il 97-99 % della caffeina, che viene poi recuperata pura. Lo stesso metodo si usa per estrarre la nicotina dal tabacco, il luppolo per la birra e molti aromi e profumi, al posto di solventi clorurati più pericolosi.

## 7. Il diagramma di stato di una soluzione

### 7.1 Le curve si spostano

Nel diagramma di stato di una soluzione acquosa la curva di evaporazione è **più bassa** di quella dell'acqua pura, perché il soluto abbassa la tensione di vapore (legge di Raoult). Di conseguenza anche il punto triplo si sposta in basso e a sinistra, e con lui la curva di fusione. A 1 atm la soluzione:

- **bolle più in alto** dell'acqua pura;
- **congela più in basso** dell'acqua pura.

È la lettura grafica dell'ebullioscopia e della crioscopia (vedi [Proprietà colligative](../chimica/20-proprieta-colligative.md#7-crioscopia-ed-ebullioscopia)).

### 7.2 Acqua e cloruro di sodio

Per un sistema acqua-sale si usa un diagramma diverso: temperatura contro composizione, a pressione atmosferica.

<figure>
<svg viewBox="0 0 440 260" width="440" role="img" aria-label="Diagramma temperatura-composizione del sistema acqua-cloruro di sodio" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="60" y1="15" x2="60" y2="220"/>
    <line x1="60" y1="220" x2="380" y2="220"/>
    <path stroke-width="2.5" d="M 60 70 L 113.3 85 L 166.7 103 L 220 124.5 L 273.3 152.5 L 308.5 175.5"/>
    <path stroke-width="2.5" d="M 308.5 175.5 L 340.5 70 L 341.6 20"/>
    <line x1="60" y1="175.5" x2="380" y2="175.5" stroke-width="2"/>
    <line x1="60" y1="70" x2="380" y2="70" stroke-width="1" stroke-dasharray="2 3"/>
    <g stroke-width="1">
      <line x1="166.7" y1="220" x2="166.7" y2="225"/>
      <line x1="273.3" y1="220" x2="273.3" y2="225"/>
      <line x1="380" y1="220" x2="380" y2="225"/>
    </g>
  </g>
  <g fill="currentColor" font-family="sans-serif">
    <circle cx="308.5" cy="175.5" r="3.5"/>
    <g font-size="12">
      <text x="4" y="24">T (°C)</text>
      <text x="44" y="74">0</text>
      <text x="26" y="180">−21,1</text>
      <text x="54" y="238">0</text>
      <text x="158" y="238">10</text>
      <text x="265" y="238">20</text>
      <text x="372" y="238">30</text>
      <text x="140" y="254">% in massa di NaCl</text>
    </g>
    <g font-size="11">
      <text x="160" y="50">salamoia (soluzione)</text>
      <text x="80" y="140">ghiaccio + salamoia</text>
      <text x="348" y="120">salamoia</text>
      <text x="348" y="133">+ sale</text>
      <text x="150" y="205">ghiaccio + sale (solido)</text>
      <text x="230" y="192">eutettico: 23,3 %</text>
    </g>
  </g>
</svg>
<figcaption>Diagramma acqua-NaCl a 1 atm (semplificato). La curva di sinistra è la temperatura a cui comincia a separarsi ghiaccio; quella di destra il limite di solubilità del sale. Si incontrano nel punto eutettico.</figcaption>
</figure>

Il diagramma ha quattro zone: la **salamoia** liquida in alto, due zone in cui la salamoia coesiste con ghiaccio (a sinistra) o con sale non disciolto (a destra), e in basso una zona tutta solida, ghiaccio più sale. La curva di sinistra scende man mano che aumenta la concentrazione del sale, come previsto dalla crioscopia. Le due curve si incontrano nel **punto eutettico**, a −21,1 °C e al 23,3 % in massa di NaCl: una soluzione di quella composizione congela tutta insieme a temperatura costante, come una sostanza pura, ed è la temperatura più bassa a cui una soluzione di NaCl può restare liquida.

### 7.3 Le miscele frigorifere e il sale sulle strade

Mescolando ghiaccio tritato e sale si ottiene una **miscela frigorifera**, che scende spontaneamente fino a temperature molto sotto zero, al limite fino alla temperatura eutettica. Il meccanismo è questo: il sale si scioglie nel velo d'acqua sul ghiaccio e forma una soluzione, che congela sotto 0 °C. Il ghiaccio a contatto con quella soluzione è sopra il suo punto di congelamento e fonde; ma per fondere assorbe il suo $\Delta H_{fus}$, e lo prende dalla miscela stessa, che si raffredda. Il processo continua finché la temperatura non scende al punto di congelamento della salamoia che si è formata.

Il raffreddamento viene quindi soprattutto dalla **fusione del ghiaccio**, non dalla dissoluzione del sale: per NaCl il calore di dissoluzione è piccolo. Con sali che si sciolgono con forte assorbimento di calore, come il nitrato d'ammonio, i due effetti si sommano e si scende ancora più in basso.

Lo stesso principio vale per il sale sulle strade, con un limite preciso: sotto −21 °C nessuna soluzione di NaCl resta liquida, e il sale non scioglie più il ghiaccio. Nei climi molto freddi si usa il cloruro di calcio, CaCl₂, che ha l'eutettico intorno a −50 °C.

---

## Esercizi

### Calore e passaggi di stato

1. Calcola il calore necessario per trasformare 18,0 g di ghiaccio a −10 °C in vapore a 110 °C ($c_{ghiaccio} = 2{,}09$ J/(g·K), $c_{acqua} = 4{,}184$ J/(g·K), $c_{vapore} = 2{,}01$ J/(g·K)). Quale tappa richiede più energia?

    ??? question "Soluzione"
        Ghiaccio da −10 a 0 °C: 376 J. Fusione (1,00 mol): 6010 J. Acqua da 0 a 100 °C: 7531 J. Evaporazione: 40 700 J. Vapore da 100 a 110 °C: 362 J. Totale ≈ 55,0 kJ; l'evaporazione da sola è il 74 %.

2. Quanto calore serve per scaldare 100 g d'acqua da 20 a 100 °C? E per farli poi evaporare tutti?

    ??? question "Soluzione"
        $100 \times 4{,}184 \times 80 \approx 33{,}5$ kJ; evaporazione: $(100 / 18{,}02) \times 40{,}7 \approx 226$ kJ, quasi sette volte di più.

3. Perché durante l'ebollizione la temperatura dell'acqua non sale, anche se si continua a fornire calore?

    ??? question "Soluzione"
        Il calore serve a rompere le forze intermolecolari e a far passare le molecole nel vapore, non ad aumentarne l'energia cinetica media: è una sosta termica.

4. Perché il vapore a 100 °C ustiona più dell'acqua a 100 °C?

    ??? question "Soluzione"
        Condensando sulla pelle cede anche l'entalpia di evaporazione, 40,7 kJ/mol, oltre al calore del raffreddamento.

5. Perché lo zucchero non ha una temperatura di ebollizione?

    ??? question "Soluzione"
        Si decompone (caramellizza) prima di poter bollire.

6. Confronta il calore ceduto alla pelle da 10,0 g di vapore a 100 °C e da 10,0 g di acqua a 100 °C, che in entrambi i casi finiscono come acqua a 37 °C.

    ??? question "Soluzione"
        Acqua: $10{,}0 \times 4{,}184 \times 63 = 2{,}64$ kJ. Vapore: condensazione $(10{,}0 / 18{,}02) \times 40{,}7 = 22{,}6$ kJ più lo stesso raffreddamento, in tutto 25,2 kJ: quasi dieci volte di più.

7. Quanto calore serve per fondere 1,00 kg di ghiaccio a 0 °C e portare l'acqua a 20 °C?

    ??? question "Soluzione"
        Fusione: $(1000 / 18{,}02) \times 6{,}01 = 334$ kJ. Riscaldamento: $1000 \times 4{,}184 \times 20 = 83{,}7$ kJ. Totale: circa 417 kJ.

### Diagrammi di stato

1. Può esistere acqua liquida a 2 torr? Perché?

    ??? question "Soluzione"
        No: 2 torr è sotto la pressione del punto triplo (4,58 torr), dove la fase liquida non ha campo di esistenza.

2. Perché la curva di fusione dell'acqua ha pendenza negativa e quella della CO₂ positiva?

    ??? question "Soluzione"
        Il ghiaccio è meno denso dell'acqua liquida, e la pressione favorisce la fase più densa, il liquido. La CO₂ solida è più densa della liquida, e la pressione favorisce il solido.

3. Perché a pressione atmosferica non si può avere CO₂ liquida?

    ??? question "Soluzione"
        Il suo punto triplo è a 5,11 atm: sotto quella pressione il solido sublima senza passare per il liquido.

4. Perché la liofilizzazione si fa sotto 4,58 torr?

    ??? question "Soluzione"
        Sotto la pressione del punto triplo il ghiaccio sublima senza passare per il liquido.

5. Che cos'è un fluido supercritico? Quali condizioni servono per la CO₂?

    ??? question "Soluzione"
        Una fase unica oltre la temperatura e la pressione critiche, che si espande come un gas ma ha molecole vicine come un liquido. Per la CO₂ servono $T > 31{,}0$ °C e $P > 72{,}8$ atm, tutte e due.

6. Perché il sale sulle strade non funziona più quando fa più freddo di circa −21 °C?

    ??? question "Soluzione"
        −21,1 °C è la temperatura eutettica acqua-NaCl: più in basso nessuna soluzione di NaCl resta liquida.

7. Che cosa succede, sul diagramma P/T, alle curve di una soluzione acquosa rispetto all'acqua pura?

    ??? question "Soluzione"
        La curva della tensione di vapore si abbassa: la soluzione bolle più in alto e congela più in basso.

8. In che stato si trova la CO₂ (a) a −60 °C e 10 atm, (b) a 25 °C e 80 atm, (c) a 50 °C e 100 atm, (d) a −40 °C e 1 atm? A 25 °C la tensione di vapore della CO₂ liquida è circa 63 atm.

    ??? question "Soluzione"
        (a) Solido: è sotto la temperatura del punto triplo e sopra la sua pressione, a sinistra della curva di fusione. (b) Liquido: è sotto $T_c$ e la pressione supera la tensione di vapore a quella temperatura. (c) Fluido supercritico: supera sia $T_c$ sia $P_c$. (d) Gas: a 1 atm la CO₂ è gassosa sopra −78,5 °C.

9. Un campione di ghiaccio a −5 °C viene portato da 1 atm a pressioni sempre più alte, a temperatura costante. Che cosa succede? E se lo stesso esperimento si fa con CO₂ solida a −60 °C?

    ??? question "Soluzione"
        Per l'acqua la curva di fusione pende a sinistra: comprimendo abbastanza (circa 600 atm a −5 °C) il ghiaccio fonde. Per la CO₂ la curva pende a destra: comprimendo il solido resta solido.

---

!!! note "Vedi anche"
    - [Termodinamica chimica](../chimica/22-termodinamica-chimica.md) — entalpia, legge di Hess ed entropia dei passaggi di stato.
    - [Proprietà colligative](../chimica/20-proprieta-colligative.md) — le formule di crioscopia ed ebullioscopia.
    - [Lo stato gassoso](../chimica/15-stato-gassoso.md#84-liquefazione-e-temperatura-critica) — liquefazione dei gas e temperatura critica.
