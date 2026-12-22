# Proprietà colligative

Sciogliere qualcosa in un liquido ne cambia il comportamento in modi che si notano anche in cucina: l'acqua salata bolle a una temperatura un po' più alta, il sale sparso sulle strade scioglie il ghiaccio, le verdure in salamoia avvizziscono. Questi effetti hanno una caratteristica sorprendente: non dipendono da che cosa si è sciolto, ma solo da **quante particelle** di soluto ci sono. Il capitolo parte dalla tensione di vapore di una soluzione, passa alle miscele di due liquidi volatili e alla distillazione, e arriva a crioscopia, ebullioscopia e osmosi, con la correzione necessaria per i soluti che si dissociano in ioni.

!!! note "Prerequisiti"
    - [Stato liquido](../chimica/18-stato-liquido.md#5-la-tensione-di-vapore): tensione di vapore ed ebollizione.
    - [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md#6-i-modi-di-esprimere-la-concentrazione): frazione molare, molalità, molarità.
    - [Lo stato gassoso](../chimica/15-stato-gassoso.md#6-le-miscele-di-gas): legge di Dalton.

---

## 1. Che cosa sono le proprietà colligative

Una proprietà si dice **colligativa** quando dipende dal **numero** di particelle di soluto presenti in una data quantità di solvente, e non dalla loro natura chimica. Una mole di glucosio e una mole di urea sciolte nella stessa quantità d'acqua producono lo stesso effetto. Le proprietà colligative sono quattro:

1. l'**abbassamento della tensione di vapore** del solvente;
2. l'**abbassamento della temperatura di congelamento** (crioscopia);
3. l'**innalzamento della temperatura di ebollizione** (ebullioscopia);
4. la comparsa di una **pressione osmotica**.

Le formule che seguono valgono per soluzioni diluite di soluti **non volatili**, che non passano nella fase vapore. Fanno eccezione i §3-6, dove anche il secondo componente è volatile.

## 2. L'abbassamento della tensione di vapore

### 2.1 La legge di Raoult

La tensione di vapore di una soluzione con un soluto non volatile è sempre **minore** di quella del solvente puro alla stessa temperatura. Il motivo è statistico: le particelle di soluto occupano una parte della superficie del liquido e «diluiscono» il solvente, così in ogni istante sono meno le molecole di solvente in posizione per sfuggire. La condensazione invece continua come prima, e l'equilibrio si sposta verso una pressione di vapore più bassa.

!!! tip "Da ricordare"
    **Legge di Raoult.** In una soluzione ideale la tensione di vapore del solvente è proporzionale alla sua frazione molare:

    $$p = \chi_{solvente} \cdot p^\circ_{solvente}$$

    dove $p^\circ$ è la tensione di vapore del solvente puro. L'abbassamento è proporzionale alla frazione molare del soluto:

    $$\Delta p = p^\circ - p = \chi_{soluto} \cdot p^\circ_{solvente}$$

La legge, trovata da François-Marie Raoult (1830-1901), vale esattamente per una **soluzione ideale**: una soluzione in cui le interazioni fra molecole diverse sono uguali a quelle fra molecole uguali e il soluto non reagisce con il solvente. Le soluzioni diluite si avvicinano molto a questo comportamento.

Nella formula di $\Delta p$ compare solo $\chi_{soluto}$, cioè il numero relativo di particelle: per questo la proprietà è colligativa.

### Esempio svolto

**Testo.** Si sciolgono 46,0 g di glicerina, C₃H₈O₃ (92,09 g/mol), in 180 g d'acqua a 30 °C, temperatura a cui l'acqua pura ha tensione di vapore 31,8 mmHg. Calcola la tensione di vapore della soluzione. La glicerina ha tensione di vapore trascurabile.

**Svolgimento.**

$$n_{glic} = \frac{46{,}0}{92{,}09} = 0{,}500 \text{ mol} \qquad n_{acqua} = \frac{180}{18{,}02} = 9{,}99 \text{ mol}$$

$$\chi_{acqua} = \frac{9{,}99}{9{,}99 + 0{,}500} = 0{,}952 \qquad p = 0{,}952 \times 31{,}8 = 30{,}3 \text{ mmHg}$$

**Risultato.** 30,3 mmHg, con un abbassamento di 1,5 mmHg.

## 3. Miscele di due liquidi volatili

Se anche il secondo componente è volatile, ciascuno dei due contribuisce alla pressione del vapore secondo la legge di Raoult, e la pressione totale è la somma delle pressioni parziali (legge di Dalton):

$$p_A = \chi_A\, p^\circ_A \qquad p_B = \chi_B\, p^\circ_B \qquad p_{tot} = \chi_A\, p^\circ_A + \chi_B\, p^\circ_B$$

In un grafico della pressione contro la composizione del liquido, a temperatura costante, le tre pressioni sono tre rette. Ecco il caso della miscela esano-eptano a 25 °C, molto vicina all'idealità perché le due molecole sono simili (due idrocarburi apolari):

<figure>
<svg viewBox="0 0 420 260" width="420" role="img" aria-label="Tensioni di vapore parziali e totale di una miscela ideale esano-eptano in funzione della frazione molare dell'esano" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="60" y1="20" x2="60" y2="220"/>
    <line x1="60" y1="220" x2="380" y2="220"/>
    <line x1="380" y1="20" x2="380" y2="220"/>
    <line x1="60" y1="165.6" x2="380" y2="40.7" stroke-width="2.5"/>
    <line x1="60" y1="220" x2="380" y2="40.7" stroke-width="2" stroke-dasharray="7 4"/>
    <line x1="60" y1="165.6" x2="380" y2="220" stroke-width="2" stroke-dasharray="2 3"/>
    <line x1="188" y1="220" x2="188" y2="115.6" stroke-width="1" stroke-dasharray="2 3"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="4" y="30">p (mmHg)</text>
    <text x="30" y="169">45,8</text>
    <text x="386" y="44">151</text>
    <text x="54" y="236">0</text>
    <text x="182" y="236">0,4</text>
    <text x="374" y="236">1</text>
    <text x="150" y="254">frazione molare dell'esano</text>
    <text x="200" y="88">totale</text>
    <text x="285" y="120">esano</text>
    <text x="290" y="197">eptano</text>
  </g>
</svg>
<figcaption>Miscela ideale esano-eptano a 25 °C: pressione parziale dell'esano (tratteggio lungo), dell'eptano (puntini) e pressione totale (linea continua). La linea verticale segna la composizione dell'esempio svolto.</figcaption>
</figure>

### 3.1 Il vapore è più ricco del componente più volatile

La composizione del vapore non è uguale a quella del liquido. Per la legge di Dalton, la frazione molare di A nel vapore, che si indica con $y_A$, è il rapporto fra la sua pressione parziale e la pressione totale:

$$y_A = \frac{p_A}{p_{tot}}$$

### Esempio svolto

**Testo.** Una miscela liquida ideale contiene esano ($p^\circ = 151$ mmHg) ed eptano ($p^\circ = 45{,}8$ mmHg) con $\chi_{esano} = 0{,}400$, a 25 °C. Calcola la tensione di vapore della miscela e la composizione del vapore.

**Svolgimento.**

$$p_{esano} = 0{,}400 \times 151 = 60{,}4 \text{ mmHg} \qquad p_{eptano} = 0{,}600 \times 45{,}8 = 27{,}5 \text{ mmHg}$$

$$p_{tot} = 60{,}4 + 27{,}5 = 87{,}9 \text{ mmHg} \qquad y_{esano} = \frac{60{,}4}{87{,}9} = 0{,}687$$

**Risultato.** La miscela ha tensione di vapore 87,9 mmHg. Il liquido contiene il 40 % di esano, ma il vapore il 69 %: il vapore è più ricco del componente più volatile. È il principio su cui si basa la distillazione.

## 4. Le deviazioni dalla legge di Raoult

Nelle soluzioni reali le attrazioni fra molecole diverse (A–B) possono essere diverse da quelle fra molecole uguali (A–A e B–B). Allora le tensioni di vapore non stanno più sulle rette di Raoult.

| | Deviazione positiva | Deviazione negativa |
| --- | --- | --- |
| Attrazioni A–B | più deboli di A–A e B–B | più forti di A–A e B–B |
| Tensione di vapore | più alta di quella prevista: le molecole sfuggono più facilmente | più bassa di quella prevista: le molecole si trattengono a vicenda |
| Mescolamento | endotermico: la miscela si raffredda | esotermico: la miscela si scalda |
| Esempi | acetone e solfuro di carbonio (CS₂); etanolo ed esano | acetone e cloroformio (CHCl₃); acqua e acido nitrico |

L'esempio acetone-cloroformio si spiega con un debole legame idrogeno. L'idrogeno del cloroformio è reso positivo dai tre atomi di cloro legati allo stesso carbonio e viene attratto dall'ossigeno del gruppo C=O dell'acetone. Fra due molecole di acetone, o fra due di cloroformio, questa attrazione non c'è. Il cloroformio, CHCl₃ (triclorometano), non va confuso con il tetracloruro di carbonio, CCl₄, che non ha idrogeni e non dà questo effetto.

## 5. La distillazione frazionata

Siccome il vapore è più ricco del componente più volatile, condensandolo si ottiene un liquido più ricco di quel componente. Ripetendo più volte evaporazione e condensazione ci si avvicina al componente puro.

Il processo si segue sul **diagramma temperatura-composizione** a pressione costante. Le curve sono due: quella in basso (curva di ebollizione) dà la temperatura a cui un liquido di quella composizione comincia a bollire; quella in alto (curva di condensazione) dà la composizione del vapore che si forma.

<figure>
<svg viewBox="0 0 440 270" width="440" role="img" aria-label="Diagramma temperatura-composizione della miscela esano-eptano a 1 atm, con due stadi di distillazione" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="60" y1="20" x2="60" y2="220"/>
    <line x1="60" y1="220" x2="380" y2="220"/>
    <line x1="380" y1="20" x2="380" y2="220"/>
    <path stroke-width="2.5" d="M 60.0 49.3 L 76.0 59.1 L 92.0 68.4 L 108.0 77.2 L 124.0 85.6 L 140.0 93.7 L 156.0 101.3 L 172.0 108.6 L 188.0 115.6 L 204.0 122.3 L 220.0 128.7 L 236.0 134.9 L 252.0 140.8 L 268.0 146.5 L 284.0 152.0 L 300.0 157.4 L 316.0 162.5 L 332.0 167.4 L 348.0 172.2 L 364.0 176.8 L 380.0 181.3"/>
    <path stroke-width="2.5" stroke-dasharray="7 4" d="M 60.0 49.3 L 94.1 59.1 L 124.7 68.4 L 152.1 77.2 L 176.9 85.6 L 199.3 93.7 L 219.7 101.3 L 238.2 108.6 L 255.1 115.6 L 270.6 122.3 L 284.9 128.7 L 298.0 134.9 L 310.0 140.8 L 321.2 146.5 L 331.5 152.0 L 341.1 157.4 L 350.0 162.5 L 358.3 167.4 L 366.0 172.2 L 373.2 176.8 L 380.0 181.3"/>
    <g stroke-width="1.2">
      <line x1="188" y1="220" x2="188" y2="115.6" stroke-dasharray="2 3"/>
      <line x1="188" y1="115.6" x2="255.1" y2="115.6"/>
      <line x1="255.1" y1="115.6" x2="255.1" y2="141.9"/>
      <line x1="255.1" y1="141.9" x2="312" y2="141.9"/>
      <line x1="312" y1="141.9" x2="312" y2="220" stroke-dasharray="2 3"/>
    </g>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="4" y="30">T (°C)</text>
    <text x="30" y="223">60</text>
    <text x="30" y="135">80</text>
    <text x="30" y="46">100</text>
    <text x="64" y="44">98,4 (eptano)</text>
    <text x="384" y="180">68,7</text>
    <text x="384" y="194">(esano)</text>
    <text x="54" y="236">0</text>
    <text x="182" y="236">0,4</text>
    <text x="374" y="236">1</text>
    <text x="150" y="252">frazione molare dell'esano</text>
    <text x="110" y="128">liquido</text>
    <text x="235" y="90">vapore</text>
  </g>
</svg>
<figcaption>Miscela esano-eptano a 1 atm. Linea continua: curva di ebollizione del liquido; tratteggio: curva di condensazione del vapore. La scaletta mostra due stadi di evaporazione e condensazione partendo da un liquido con il 40 % di esano. Le curve sono calcolate assumendo la miscela ideale.</figcaption>
</figure>

Partendo da un liquido con $\chi_{esano} = 0{,}40$, che bolle a circa 83 °C, il primo vapore contiene circa il 61 % di esano (segmento orizzontale). Condensato, dà un liquido di quella composizione, che bolle a una temperatura più bassa e produce un vapore con circa l'80 % di esano. Ogni gradino della scaletta è uno stadio di evaporazione e condensazione.

Nella **colonna di frazionamento** questi stadi avvengono uno sopra l'altro, in continuo. Il vapore sale lungo la colonna, riempita di piatti o di corpi di riempimento, e incontra il liquido che ricade: a ogni contatto si arricchisce del componente più volatile, mentre il liquido che scende si arricchisce del meno volatile. In cima alla colonna si raccoglie esano quasi puro, nel pallone resta eptano quasi puro. Le raffinerie separano il petrolio greggio con lo stesso principio, in colonne alte decine di metri.

## 6. Gli azeotropi

Quando le deviazioni dalla legge di Raoult sono forti, le curve del diagramma temperatura-composizione presentano un massimo o un minimo. In quel punto le due curve si toccano: liquido e vapore hanno la **stessa composizione**. Una miscela con quella composizione si chiama **azeotropo**: bolle a temperatura costante, come una sostanza pura, e il vapore che produce non è più ricco di nessuno dei due componenti. Per distillazione non si può andare oltre l'azeotropo.

| Azeotropo | Composizione | Temperatura di ebollizione | Tipo |
| --- | --- | --- | --- |
| etanolo-acqua | 95,6 % di etanolo in massa | 78,2 °C (sotto l'etanolo puro, 78,4 °C) | di minimo, da deviazione positiva |
| acido cloridrico-acqua | 20,2 % di HCl in massa | 108,6 °C (sopra l'acqua) | di massimo, da deviazione negativa |

Per questo distillando un fermentato non si ottiene mai alcol più puro del 95-96 % circa. L'**alcol assoluto** si prepara con altri metodi, per esempio aggiungendo un terzo componente che cambia le volatilità relative, o assorbendo l'acqua residua con setacci molecolari.

## 7. Crioscopia ed ebullioscopia

### 7.1 Perché il soluto sposta i punti di congelamento e di ebollizione

Una soluzione con un soluto non volatile ha una tensione di vapore più bassa del solvente puro. Per farla bollire bisogna quindi scaldarla un po' di più, fino a che la sua tensione di vapore raggiunge la pressione esterna: la temperatura di ebollizione **sale**. Al congelamento, se il solido che si separa è solvente puro (come succede quasi sempre), le particelle di soluto ostacolano la formazione del reticolo, e bisogna raffreddare di più: la temperatura di congelamento **scende**. Sul diagramma di stato le curve del liquido si spostano, e il campo del liquido si allarga sia verso l'alto sia verso il basso (vedi [Passaggi di stato e diagrammi di fase](../chimica/21-passaggi-di-stato-e-diagrammi-di-fase.md)).

Per soluzioni diluite tutte e due le variazioni sono proporzionali alla **molalità** del soluto:

$$\Delta T_{cr} = k_{cr} \cdot m \qquad\qquad \Delta T_{eb} = k_{eb} \cdot m$$

$\Delta T_{cr}$ è l'abbassamento crioscopico e $\Delta T_{eb}$ l'innalzamento ebullioscopico, tutti e due positivi. Le costanti crioscopica ($k_{cr}$) ed ebullioscopica ($k_{eb}$) dipendono solo dal **solvente**:

| Solvente | $T_{cong}$ (°C) | $k_{cr}$ (°C·kg/mol) | $T_{eb}$ (°C) | $k_{eb}$ (°C·kg/mol) |
| --- | --- | --- | --- | --- |
| acqua | 0,0 | 1,86 | 100,0 | 0,512 |
| acido acetico | 16,6 | 3,90 | 117,9 | 3,07 |
| benzene | 5,5 | 5,12 | 80,1 | 2,53 |
| cicloesano | 6,5 | 20,0 | 80,7 | 2,79 |
| canfora | 179 | 37,7 | — | — |

Si usa la molalità, e non la molarità, perché le due misure si fanno a temperature diverse: il volume della soluzione cambia con la temperatura, la massa del solvente no.

### 7.2 Applicazioni

- **Il sale sulle strade.** Il cloruro di sodio sparso sul ghiaccio si scioglie nel velo d'acqua sempre presente sulla superficie, e la soluzione congela più in basso di 0 °C: il ghiaccio fonde anche sotto zero. Il metodo smette di funzionare se fa troppo freddo (vedi [Passaggi di stato e diagrammi di fase](../chimica/21-passaggi-di-stato-e-diagrammi-di-fase.md)).
- **L'antigelo dei radiatori.** Il glicole etilenico abbassa il punto di congelamento del liquido di raffreddamento e ne alza anche il punto di ebollizione.
- **La massa molare di un soluto sconosciuto.** Misurando $\Delta T$ si ricava la molalità e quindi le moli di soluto. Si preferiscono solventi con $k_{cr}$ grande, come la canfora o il cicloesano, che danno abbassamenti più facili da misurare.

### Esempio svolto

**Testo.** Quanto glicole etilenico, C₂H₆O₂ (62,07 g/mol), bisogna aggiungere a 5,00 kg d'acqua perché la miscela non congeli fino a −20,0 °C? A che temperatura bolle la miscela, a 1 atm?

**Svolgimento.**

$$m = \frac{\Delta T_{cr}}{k_{cr}} = \frac{20{,}0}{1{,}86} = 10{,}75 \text{ mol/kg}$$

$$n = 10{,}75 \times 5{,}00 = 53{,}8 \text{ mol} \qquad m_{glicole} = 53{,}8 \times 62{,}07 = 3{,}34 \cdot 10^3 \text{ g}$$

$$\Delta T_{eb} = 0{,}512 \times 10{,}75 = 5{,}5 \text{ °C}$$

**Risultato.** Servono circa 3,3 kg di glicole; la miscela bolle intorno a 105,5 °C. Una soluzione così concentrata non è più davvero diluita e le formule danno solo una stima, ma l'ordine di grandezza è giusto.

### Esempio svolto

**Testo.** Si sciolgono 1,20 g di un composto organico non volatile e non dissociato in 50,0 g di benzene. Il punto di congelamento scende di 0,750 °C. Qual è la massa molare del composto?

**Svolgimento.**

$$m = \frac{0{,}750}{5{,}12} = 0{,}1465 \text{ mol/kg} \qquad n = 0{,}1465 \times 0{,}0500 = 7{,}32 \cdot 10^{-3} \text{ mol}$$

$$M = \frac{1{,}20 \text{ g}}{7{,}32 \cdot 10^{-3} \text{ mol}} = 164 \text{ g/mol}$$

**Risultato.** Circa 164 g/mol.

## 8. Osmosi e pressione osmotica

### 8.1 L'osmosi

Una **membrana semipermeabile** lascia passare le molecole del solvente ma non le particelle del soluto. Le membrane delle cellule, la pellicola sotto il guscio dell'uovo e alcune membrane sintetiche si comportano così.

Se una membrana del genere separa due soluzioni di concentrazione diversa, il solvente passa spontaneamente dalla soluzione **più diluita** a quella **più concentrata**. Il flusso tende a diluire la soluzione concentrata e a ridurre la differenza di concentrazione fra i due lati. Il fenomeno si chiama **osmosi**.

### 8.2 La pressione osmotica

Il passaggio di solvente si può fermare applicando una pressione sul lato più concentrato. La pressione minima necessaria si chiama **pressione osmotica**, $\pi$. Le misure di Wilhelm Pfeffer e l'interpretazione di Jacobus van 't Hoff mostrarono che, per soluzioni diluite, segue una legge con la stessa forma dell'equazione dei gas:

$$\pi V = n R T \qquad\text{cioè}\qquad \pi = M\, R\, T$$

dove $M$ è la molarità del soluto, $R = 0{,}0821$ L·atm/(mol·K) e $T$ la temperatura assoluta.

Anche soluzioni molto diluite hanno pressioni osmotiche grandi. Una soluzione 0,10 M di glucosio a 37 °C ha $\pi = 0{,}10 \times 0{,}0821 \times 310 \approx 2{,}5$ atm, abbastanza da sostenere una colonna d'acqua di 25 m. Per questo l'osmometria è il metodo più sensibile per misurare la massa molare di molecole molto grandi, come proteine e polimeri: anche concentrazioni minime danno una pressione misurabile, mentre l'abbassamento crioscopico corrispondente sarebbe di pochi millesimi di grado.

### Esempio svolto

**Testo.** Una soluzione contiene 2,50 g di una proteina in 100,0 mL d'acqua. A 25 °C la sua pressione osmotica è 7,10 mmHg. Qual è la massa molare della proteina?

**Svolgimento.**

$$\pi = \frac{7{,}10}{760} = 9{,}34 \cdot 10^{-3} \text{ atm}$$

$$n = \frac{\pi V}{RT} = \frac{9{,}34 \cdot 10^{-3} \times 0{,}1000}{0{,}0821 \times 298{,}15} = 3{,}82 \cdot 10^{-5} \text{ mol} \qquad M = \frac{2{,}50}{3{,}82 \cdot 10^{-5}} \approx 6{,}5 \cdot 10^4 \text{ g/mol}$$

**Risultato.** Circa 65 000 g/mol, un valore tipico per una proteina come l'emoglobina. La stessa soluzione abbasserebbe il punto di congelamento di appena 0,0007 °C.

### 8.3 Soluzioni isotoniche, ipertoniche, ipotoniche

Due soluzioni con la stessa pressione osmotica si dicono **isotoniche**. Le flebo si fanno con soluzioni isotoniche con il plasma sanguigno, come la **soluzione fisiologica**, NaCl allo 0,9 % (m/V). Un globulo rosso si comporta in modo diverso secondo la soluzione in cui si trova:

| Soluzione esterna | Flusso d'acqua | Effetto sul globulo rosso |
| --- | --- | --- |
| **ipertonica** (più concentrata del citoplasma) | esce dalla cellula | si raggrinzisce |
| **isotonica** | nessun flusso netto | resta normale |
| **ipotonica** (più diluita) | entra nella cellula | si gonfia e può scoppiare (emolisi) |

Lo stesso principio spiega perché il sale e lo zucchero conservano i cibi: in un ambiente fortemente ipertonico i batteri perdono acqua e non riescono a moltiplicarsi.

### 8.4 L'osmosi inversa

Se sul lato più concentrato si applica una pressione **maggiore** della pressione osmotica, il solvente è costretto a passare nel verso opposto, dalla soluzione concentrata verso quella diluita. È l'**osmosi inversa**: una membrana trattiene il soluto da un lato e lascia passare solvente quasi puro dall'altro. Si usa per:

- **dissalare l'acqua di mare**, che ha una pressione osmotica di circa 27 atm: gli impianti lavorano a 50-80 atm;
- togliere metalli pesanti e altri inquinanti dall'acqua potabile;
- concentrare succhi di frutta e latte senza scaldarli.

## 9. Gli elettroliti e il coefficiente di van 't Hoff

### 9.1 Più particelle del previsto

Una soluzione 0,0100 m di urea congela a −0,0186 °C, come previsto da $k_{cr} \cdot m$. Una soluzione 0,0100 m di NaCl congela invece a −0,0361 °C, quasi il doppio. Il motivo è che NaCl è un **elettrolita**: in acqua si dissocia in ioni, e ogni unità formula produce due particelle, Na⁺ e Cl⁻. Le proprietà colligative contano le particelle, quindi l'effetto raddoppia.

Secondo la definizione di Arrhenius, gli **elettroliti** sono sostanze che in soluzione, o allo stato fuso, si dissociano in ioni di carica opposta. Un **elettrolita forte** in soluzione esiste solo come ioni; un **elettrolita debole** in parte come ioni e in parte come molecole indissociate.

### 9.2 Il coefficiente di van 't Hoff

Per tenere conto della dissociazione si moltiplica la concentrazione per il **coefficiente di van 't Hoff**, $i$, che dice quante moli di particelle si ottengono davvero sciogliendo una mole di soluto:

$$\Delta T_{cr} = i \cdot k_{cr} \cdot m \qquad \Delta T_{eb} = i \cdot k_{eb} \cdot m \qquad \pi = i \cdot M R T \qquad \Delta p = p^\circ \chi_{soluto} \text{ (con le moli di particelle)}$$

Il coefficiente si calcola da due numeri:

$$i = 1 + \alpha(\nu - 1)$$

dove $\alpha$ è il **grado di dissociazione** (la frazione delle unità che si dissociano, da 0 a 1) e $\nu$ il numero di ioni prodotti dalla dissociazione completa di un'unità formula. Per un non elettrolita $\alpha = 0$ e $i = 1$; per un elettrolita forte $\alpha = 1$ e $i = \nu$.

| Soluto | Dissociazione | $\nu$ | $i$ (dissociazione completa) |
| --- | --- | --- | --- |
| saccarosio | non si dissocia | — | 1 |
| KNO₃ | K⁺ + NO₃⁻ | 2 | 2 |
| Na₂SO₄ | 2 Na⁺ + SO₄²⁻ | 3 | 3 |
| K₃PO₄ | 3 K⁺ + PO₄³⁻ | 4 | 4 |
| Fe₂(SO₄)₃ | 2 Fe³⁺ + 3 SO₄²⁻ | 5 | 5 |

Nella soluzione di NaCl del §9.1 il valore misurato è $i = 0{,}0361 / 0{,}0186 = 1{,}94$, un po' meno di 2. Una piccola parte degli ioni di carica opposta resta associata in **coppie ioniche**, che si comportano come una particella sola. Lo scarto cresce con la concentrazione e con la carica degli ioni: per MgSO₄, con ioni di carica 2, il coefficiente misurato già a 0,05 m è circa 1,3 invece di 2. Negli esercizi, salvo indicazioni diverse, per i sali si usa $i = \nu$.

### Esempio svolto

**Testo.** Una soluzione di acido fluoridrico, HF, 0,100 m congela a −0,201 °C. Calcola il coefficiente di van 't Hoff e il grado di dissociazione dell'acido.

**Svolgimento.**

HF è un elettrolita debole: HF ⇌ H⁺ + F⁻, con $\nu = 2$.

$$i = \frac{\Delta T_{cr}}{k_{cr}\, m} = \frac{0{,}201}{1{,}86 \times 0{,}100} = 1{,}08$$

$$\alpha = \frac{i - 1}{\nu - 1} = \frac{1{,}08 - 1}{2 - 1} = 0{,}08$$

**Risultato.** $i = 1{,}08$: solo l'8 % delle molecole di HF è dissociato.

### Esempio svolto

**Testo.** La soluzione fisiologica è NaCl allo 0,9 % (m/V). Calcola la sua pressione osmotica a 37 °C.

**Svolgimento.**

0,9 g in 100 mL corrispondono a 9,0 g/L, cioè $9{,}0 / 58{,}44 = 0{,}154$ M. Con $i = 2$:

$$\pi = 2 \times 0{,}154 \times 0{,}0821 \times 310{,}15 = 7{,}8 \text{ atm}$$

**Risultato.** Circa 7,8 atm, molto vicino alla pressione osmotica del sangue (7,7 atm circa): per questo la soluzione è isotonica.

---

## Esercizi

### Tensione di vapore, miscele, distillazione

1. Si sciolgono 18,0 g di glucosio (180,16 g/mol) in 90,0 g d'acqua a 20 °C ($p^\circ = 17{,}5$ torr). Calcola la tensione di vapore della soluzione e l'abbassamento $\Delta p$.

    ??? question "Soluzione"
        $n_{glu} = 0{,}0999$ mol, $n_{acqua} = 4{,}994$ mol, $\chi_{acqua} = 0{,}980$; $p = 0{,}980 \times 17{,}5 \approx 17{,}2$ torr; $\Delta p \approx 0{,}34$ torr.

2. Una miscela ideale contiene benzene ($p^\circ = 91{,}5$ mmHg) e toluene ($p^\circ = 28{,}4$ mmHg) con $\chi_{benzene} = 0{,}500$. Calcola la tensione di vapore totale e la frazione molare del benzene nel vapore.

    ??? question "Soluzione"
        $p_{tot} = 45{,}8 + 14{,}2 \approx 59{,}9$ mmHg; $y_{benzene} = 45{,}8 / 59{,}9 \approx 0{,}76$.

3. Acetone e CS₂ danno deviazioni positive dalla legge di Raoult. Che cosa si osserva mescolandoli: la soluzione si scalda o si raffredda?

    ??? question "Soluzione"
        Si raffredda: le attrazioni fra molecole diverse sono più deboli, e la formazione della soluzione è endotermica.

4. Che cos'è un azeotropo? Perché distillando non si ottiene etanolo puro?

    ??? question "Soluzione"
        È una miscela che bolle producendo un vapore della stessa composizione del liquido. Per etanolo-acqua è al 95-96 % di etanolo: oltre quel punto la distillazione non separa più.

5. Sciogliendo 50,0 g di uno zucchero non volatile in 200 g d'acqua a 25 °C ($p^\circ = 23{,}76$ mmHg) la tensione di vapore si abbassa di 0,520 mmHg. Qual è la massa molare dello zucchero?

    ??? question "Soluzione"
        $\chi_{soluto} = 0{,}520 / 23{,}76 = 0{,}0219$. Con $n_{acqua} = 200 / 18{,}02 = 11{,}10$ mol: $n_s = \chi_s\, n_{acqua} / (1 - \chi_s) = 0{,}248$ mol. $M = 50{,}0 / 0{,}248 \approx 201$ g/mol.

6. Sciogliendo 3,20 g di un soluto non volatile e non dissociato in 60,0 mL di toluene, C₇H₈ (d = 0,867 g/mL), l'abbassamento relativo della tensione di vapore, $\Delta p / p^\circ$, è 0,0250. Calcola la massa molare del soluto e la molarità della soluzione, che ha densità 0,875 g/mL.

    ??? question "Soluzione"
        $\Delta p / p^\circ = \chi_s = 0{,}0250$. Toluene: $60{,}0 \times 0{,}867 = 52{,}0$ g, cioè 0,565 mol. $n_s = 0{,}0250 \times 0{,}565 / 0{,}975 = 0{,}0145$ mol; $M = 3{,}20 / 0{,}0145 \approx 221$ g/mol. Massa della soluzione: 55,2 g; volume: $55{,}2 / 0{,}875 = 63{,}1$ mL; molarità: $0{,}0145 / 0{,}0631 = 0{,}229$ M.

### Crioscopia, ebullioscopia, osmosi

1. Calcola il punto di ebollizione di una soluzione 1,0 m di saccarosio in acqua.

    ??? question "Soluzione"
        $\Delta T_{eb} = 0{,}512 \times 1{,}0 = 0{,}51$ °C: bolle a circa 100,51 °C.

2. 2,00 g di una sostanza non elettrolita sciolti in 50,0 g d'acqua abbassano il punto di congelamento di 0,413 °C. Massa molare della sostanza?

    ??? question "Soluzione"
        $m = 0{,}413 / 1{,}86 = 0{,}222$ mol/kg; $n = 0{,}222 \times 0{,}0500 = 0{,}0111$ mol; $M = 2{,}00 / 0{,}0111 \approx 180$ g/mol (potrebbe essere glucosio).

3. Una soluzione di 25,0 g di un non elettrolita in 400 g d'acqua comincia a congelare a −0,93 °C. Qual è la massa molare del soluto?

    ??? question "Soluzione"
        $m = 0{,}93 / 1{,}86 = 0{,}50$ mol/kg; $n = 0{,}50 \times 0{,}400 = 0{,}20$ mol; $M = 25{,}0 / 0{,}20 = 125$ g/mol.

4. Quanti grammi di urea, CO(NH₂)₂ (60,06 g/mol), vanno sciolti in 250 mL d'acqua (d = 0,997 g/mL) per alzarne il punto di ebollizione di 0,200 °C?

    ??? question "Soluzione"
        $m = 0{,}200 / 0{,}512 = 0{,}391$ mol/kg. Massa d'acqua: 249,3 g. $n = 0{,}391 \times 0{,}2493 = 0{,}0974$ mol, cioè 5,85 g.

5. Calcola la pressione osmotica a 37 °C di una soluzione 0,10 M di glucosio.

    ??? question "Soluzione"
        $\pi = 0{,}10 \times 0{,}0821 \times 310 \approx 2{,}5$ atm.

6. Che cosa succede a un globulo rosso messo in acqua distillata? E in una soluzione di NaCl al 5 %?

    ??? question "Soluzione"
        In acqua distillata (ipotonica) l'acqua entra nella cellula, che si gonfia e può scoppiare. Nel NaCl al 5 % (ipertonica) la cellula perde acqua e si raggrinzisce.

7. Una soluzione di 1,00 g di un polimero in 100,0 mL di toluene ha pressione osmotica 2,30 mmHg a 25 °C. Qual è la massa molare del polimero?

    ??? question "Soluzione"
        $\pi = 2{,}30 / 760 = 3{,}03 \cdot 10^{-3}$ atm. $n = \pi V / RT = 3{,}03 \cdot 10^{-3} \times 0{,}1000 / (0{,}0821 \times 298{,}15) = 1{,}24 \cdot 10^{-5}$ mol. $M = 1{,}00 / 1{,}24 \cdot 10^{-5} \approx 8{,}1 \cdot 10^4$ g/mol.

### Elettroliti

1. Calcola il punto di congelamento di soluzioni acquose 0,50 m di glucosio, di NaCl e di CaCl₂.

    ??? question "Soluzione"
        Glucosio ($i = 1$): −0,93 °C. NaCl ($i = 2$): −1,86 °C. CaCl₂ ($i = 3$): −2,79 °C.

2. Calcola la pressione osmotica a 37 °C di una soluzione 0,15 M di NaCl.

    ??? question "Soluzione"
        $\pi = 2 \times 0{,}15 \times 0{,}0821 \times 310 \approx 7{,}6$ atm, circa la pressione osmotica del sangue.

3. Ordina per punto di ebollizione crescente: glucosio 0,1 m, NaCl 0,1 m, CaCl₂ 0,1 m.

    ??? question "Soluzione"
        Glucosio ($i = 1$) < NaCl ($i = 2$) < CaCl₂ ($i = 3$).

4. Un elettrolita debole del tipo AB è dissociato al 10 %. Quanto vale $i$?

    ??? question "Soluzione"
        $i = 1 + 0{,}10 \times (2 - 1) = 1{,}1$.

5. Si sciolgono 3,00 g di KOH in 150 mL d'acqua (d = 0,997 g/mL). Una soluzione 0,200 m di urea, nello stesso solvente, congela a −0,372 °C. A che temperatura congela la soluzione di KOH, che è completamente dissociato?

    ??? question "Soluzione"
        Dalla soluzione di urea: $k_{cr} = 0{,}372 / 0{,}200 = 1{,}86$ °C·kg/mol. KOH: $n = 3{,}00 / 56{,}11 = 0{,}0535$ mol in 0,1496 kg d'acqua, $m = 0{,}358$ mol/kg. Con $i = 2$: $\Delta T = 2 \times 1{,}86 \times 0{,}358 = 1{,}33$ °C. Congela a −1,33 °C.

6. Si sciolgono 2,00 g di un elettrolita forte (342,15 g/mol) in 250 g d'acqua, e il punto di congelamento si abbassa di 0,218 °C. In quanti ioni si dissocia ogni unità formula? Di che sale potrebbe trattarsi?

    ??? question "Soluzione"
        $m = (2{,}00 / 342{,}15) / 0{,}250 = 0{,}0234$ mol/kg. $i = 0{,}218 / (1{,}86 \times 0{,}0234) = 5{,}0$: cinque ioni. La massa molare è quella di Al₂(SO₄)₃, che dà 2 Al³⁺ + 3 SO₄²⁻.

7. Un acido debole HA (46,03 g/mol): 4,60 g sciolti in 100 g d'acqua a 25 °C danno una soluzione con tensione di vapore 23,30 mmHg ($p^\circ = 23{,}76$ mmHg). Calcola il grado di dissociazione.

    ??? question "Soluzione"
        $\chi_{acqua} = 23{,}30 / 23{,}76 = 0{,}9806$. Con $n_{acqua} = 5{,}549$ mol, le moli totali sono $5{,}549 / 0{,}9806 = 5{,}659$ e le moli di particelle di soluto $0{,}110$. Le moli di acido sciolte sono $4{,}60 / 46{,}03 = 0{,}0999$, quindi $i = 0{,}110 / 0{,}0999 = 1{,}10$ e $\alpha = (1{,}10 - 1)/(2 - 1) \approx 0{,}10$.

8. Una soluzione 0,500 M di un acido debole HA ha pressione osmotica 12,50 atm a 25 °C. Calcola il grado di dissociazione.

    ??? question "Soluzione"
        $i = \pi / (MRT) = 12{,}50 / (0{,}500 \times 0{,}08206 \times 298{,}15) = 1{,}022$, quindi $\alpha = 0{,}022$: è dissociato per il 2,2 %.

---

!!! note "Vedi anche"
    - [Passaggi di stato e diagrammi di fase](../chimica/21-passaggi-di-stato-e-diagrammi-di-fase.md) — il diagramma di stato di una soluzione e le miscele frigorifere.
    - [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md) — molalità, molarità e frazione molare.
    - [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md) — il grado di dissociazione degli acidi deboli in termini di equilibrio.
