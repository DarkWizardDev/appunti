# Chimica organica

La chimica organica è la chimica dei composti del carbonio. Il nome viene dall'idea, abbandonata nell'Ottocento, che queste sostanze potessero essere prodotte solo dagli organismi viventi; oggi se ne conoscono decine di milioni, quasi tutte sintetizzate in laboratorio. Questo capitolo dà una mappa della materia: le famiglie di idrocarburi, i modi in cui due molecole con la stessa formula possono essere diverse, i principali gruppi funzionali con le loro proprietà e reazioni, e i polimeri.

!!! note "Prerequisiti"
    - [Legami multipli e idrocarburi](../chimica/12-legami-multipli-e-idrocarburi.md): legami σ e π, ibridazione del carbonio, alcani, etilene, acetilene, benzene.
    - [Forze intermolecolari](../chimica/17-forze-intermolecolari.md): legame a idrogeno, forze di London.
    - [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md): costanti di acidità e di basicità.

---

## 1. Perché proprio il carbonio

Il carbonio ha quattro elettroni di valenza e forma quattro legami covalenti, con altri atomi di carbonio e con idrogeno, ossigeno, azoto, alogeni, zolfo. Due caratteristiche lo rendono unico:

- i legami C–C sono forti e stabili, quindi il carbonio forma **catene** lunghe a piacere, ramificate o chiuse ad anello;
- può formare legami singoli, doppi e tripli, con ibridazioni sp³, sp² e sp (vedi [Legami multipli e idrocarburi](../chimica/12-legami-multipli-e-idrocarburi.md#41-il-quadro-del-carbonio)).

Non tutti i composti del carbonio sono considerati organici. Per tradizione si studiano con la chimica inorganica il monossido e il diossido di carbonio (CO, CO₂), i carbonati (CaCO₃) e gli idrogenocarbonati (NaHCO₃), i cianuri (KCN, velenosissimo, con un caratteristico odore di mandorle amare) e i carburi, come il carburo di silicio SiC e il carburo di calcio CaC₂.

I composti organici si dividono in due grandi gruppi.

```mermaid
flowchart TD
    O["Composti organici"] --> I["Idrocarburi<br/>solo C e H"]
    O --> D["Derivati degli idrocarburi<br/>con un gruppo funzionale"]
    I ---> AR["Aromatici<br/>benzene e derivati"]
    I --> AL["Alifatici<br/>senza anello benzenico"]
    AL --> A1["Alcani CₙH₂ₙ₊₂<br/>solo legami singoli"]
    AL --> A2["Alcheni CₙH₂ₙ<br/>un doppio legame"]
    AL --> A3["Alchini CₙH₂ₙ₋₂<br/>un triplo legame"]
    AL --> A4["Ciclici<br/>catene chiuse ad anello"]
    D ---> G["Alcoli, eteri, aldeidi,<br/>chetoni, acidi, esteri,<br/>ammine, ammidi…"]
```

---

## 2. Gli alcani

Gli **alcani** sono idrocarburi **saturi**: solo legami singoli, ogni carbonio ibridato sp³ con angoli di circa 109,5°, e libera rotazione intorno a ogni legame C–C. La formula generale è **CₙH₂ₙ₊₂**.

### 2.1 I nomi

Il nome di un alcano lineare è formato da un prefisso che indica il numero di atomi di carbonio e dal suffisso **-ano**.

| C | Nome | Formula | C | Nome | Formula |
| --- | --- | --- | --- | --- | --- |
| 1 | metano | CH₄ | 6 | esano | C₆H₁₄ |
| 2 | etano | C₂H₆ | 7 | eptano | C₇H₁₆ |
| 3 | propano | C₃H₈ | 8 | ottano | C₈H₁₈ |
| 4 | butano | C₄H₁₀ | 9 | nonano | C₉H₂₀ |
| 5 | pentano | C₅H₁₂ | 10 | decano | C₁₀H₂₂ |

Togliendo un idrogeno a un alcano si ottiene un **gruppo alchilico**, indicato in generale con R–, che prende il suffisso **-ile**: CH₃– è il **metile**, CH₃CH₂– l'**etile**, CH₃CH₂CH₂– il **propile**. Gli stessi prefissi si ritrovano in tutte le famiglie: metanolo, etene, propanone, acido butanoico.

!!! tip "Da ricordare: come si dà il nome a un alcano ramificato"
    1. Si trova la **catena più lunga**: dà il nome di base.
    2. Si numerano i carboni della catena partendo dall'estremità più vicina a una ramificazione, in modo che i numeri delle ramificazioni siano i più bassi possibile.
    3. Ogni ramificazione si indica con il numero del carbonio a cui è attaccata e il nome del gruppo alchilico; i gruppi uguali si raccolgono con di-, tri-, tetra-, quelli diversi si elencano in ordine alfabetico.

Per esempio CH₃–CH(CH₃)–CH(CH₃)–CH₂–CH₃ ha una catena di cinque carboni con due metili sui carboni 2 e 3: è il **2,3-dimetilpentano**. Numerando dall'altra parte si avrebbe 3,4: si sceglie la numerazione con i numeri più bassi.

### 2.2 Isomeri di struttura

Come visto per il pentano nel [capitolo sui legami multipli](../chimica/12-legami-multipli-e-idrocarburi.md#21-gli-isomeri-di-struttura), da quattro carboni in su gli stessi atomi si possono collegare in modi diversi. Il numero di isomeri cresce rapidamente: due per C₄H₁₀, tre per C₅H₁₂, cinque per C₆H₁₄, settantacinque per C₁₀H₂₂.

Le ramificazioni abbassano la temperatura di ebollizione: una molecola compatta, più vicina a una sfera, ha meno superficie di contatto con le vicine e forze di London più deboli. Fra i tre pentani, il lineare bolle a 36 °C, il 2-metilbutano a 28 °C, il 2,2-dimetilpropano a 10 °C.

### 2.3 Dal gas al solido

Allungando la catena crescono la massa e le forze di London, e lo stato fisico cambia.

| Alcani | Stato a temperatura ambiente | Dove si trovano |
| --- | --- | --- |
| da C₁ a C₄ | gas | gas naturale (metano), GPL (propano e butano) |
| da C₅ a circa C₁₇ | liquidi | benzina (circa C₅-C₁₀), cherosene (C₁₀-C₁₆), gasolio |
| oltre C₁₇ | solidi cerosi; liquidi densi le miscele con molte ramificazioni | oli lubrificanti, vaselina, paraffina, bitume |

Tutte queste miscele si ottengono dal petrolio per **distillazione frazionata**, separando gli alcani in base alla temperatura di ebollizione.

### 2.4 Le reazioni degli alcani

Gli alcani sono poco reattivi: non hanno legami π, né coppie solitarie, né legami molto polari. Danno solo poche reazioni, in condizioni drastiche, e spesso con miscele di prodotti.

**Combustione.** È la reazione per cui li si usa come combustibili:

**C₃H₈(g) + 5 O₂(g) → 3 CO₂(g) + 4 H₂O(l)** $\quad \Delta H = -2220$ kJ/mol

**C₄H₁₀(g) + 13/2 O₂(g) → 4 CO₂(g) + 5 H₂O(l)** $\quad \Delta H = -2878$ kJ/mol

**Sostituzione radicalica (alogenazione).** Con cloro o bromo, alla luce ultravioletta o a qualche centinaio di gradi, un atomo di idrogeno viene sostituito da un alogeno:

**CH₃–CH₃ + Cl₂ → CH₃–CH₂Cl + HCl**  (cloroetano)

La reazione avviene attraverso **radicali**, atomi o frammenti con un elettrone spaiato (indicato con un punto), con un meccanismo a catena.

| Fase | Che cosa succede | Con il metano |
| --- | --- | --- |
| **Inizio** | la luce o il calore spezzano la molecola di cloro in due radicali | **Cl₂ → 2 Cl·** |
| **Propagazione** | un radicale strappa un idrogeno, il radicale alchilico reagisce con altro cloro e rigenera Cl·, che ricomincia | **Cl· + CH₄ → HCl + ·CH₃**<br>**·CH₃ + Cl₂ → CH₃Cl + Cl·** |
| **Terminazione** | due radicali si incontrano e si uniscono: la catena si ferma | **Cl· + Cl· → Cl₂**<br>**·CH₃ + ·CH₃ → CH₃–CH₃**<br>**·CH₃ + Cl· → CH₃Cl** |

Ogni radicale Cl· prodotto all'inizio fa avvenire migliaia di sostituzioni prima che una terminazione lo blocchi. La reazione però non si ferma al primo prodotto: il clorometano può reagire ancora, e si ottiene una miscela di CH₃Cl, CH₂Cl₂ (diclorometano), CHCl₃ (triclorometano, o cloroformio) e CCl₄ (tetraclorometano, o tetracloruro di carbonio). Nella terminazione si forma anche un po' di etano.

---

## 3. Alcheni e alchini

Gli **alcheni** hanno un doppio legame C=C e formula **CₙH₂ₙ**; gli **alchini** un triplo legame C≡C e formula **CₙH₂ₙ₋₂**. Si dicono idrocarburi **insaturi**, perché possono ancora «saturarsi» addizionando idrogeno. I nomi prendono il suffisso **-ene** e **-ino**, con un numero che indica il primo carbonio del legame multiplo:

- CH₂=CH–CH₂–CH₃ è l'**1-butene**, CH₃–CH=CH–CH₃ il **2-butene**;
- HC≡C–CH₃ è il **propino**, HC≡C–CH₂–CH₂–CH₃ l'**1-pentino**.

Come gli alcani, gli idrocarburi insaturi sono apolari: **insolubili in acqua** e solubili nei solventi apolari, come altri idrocarburi. Le loro temperature di ebollizione crescono con la lunghezza della catena, come negli alcani.

### 3.1 L'acidità degli alchini

Un idrogeno legato a un carbonio del triplo legame, come in HC≡CH o in HC≡C–CH₃, è **debolmente acido**. Il carbonio sp ha il 50% di carattere s: i suoi elettroni stanno più vicini al nucleo, e il carbonio si comporta come se fosse più elettronegativo di un carbonio sp³. Con basi molto forti, o con il sodio metallico, l'idrogeno viene sostituito da un metallo e si forma un **acetiluro**, come l'acetiluro di sodio HC≡C⁻Na⁺. Il carburo di calcio, CaC₂, contiene lo ione C₂²⁻; con l'acqua libera acetilene:

**CaC₂(s) + 2 H₂O(l) → HC≡CH(g) + Ca(OH)₂(aq)**

È la reazione con cui si alimentavano le vecchie lampade ad acetilene dei minatori.

### 3.2 L'addizione elettrofila

Il legame π è una nuvola di elettroni esposta sopra e sotto il piano della molecola, meno trattenuta di quella σ: si comporta come una **base di Lewis**, una sorgente di elettroni. Le sostanze povere di elettroni, gli **elettrofili** (come H⁺ o il bromo polarizzato), la attaccano. Il risultato è un'**addizione**: il legame π si rompe e ciascuno dei due carboni forma un nuovo legame σ (vedi [Le reazioni di addizione](../chimica/12-legami-multipli-e-idrocarburi.md#6-le-reazioni-di-addizione)).

L'addizione di un acido HX a un alchene avviene in due tappe:

1. gli elettroni π attaccano H⁺, che si lega a uno dei due carboni; l'altro carbonio resta con solo tre legami e una carica positiva: si forma un **carbocatione**. Il legame π si è rotto in modo **eterolitico**, cioè entrambi gli elettroni sono andati allo stesso lato;
2. l'anione X⁻, ricco di elettroni, si lega al carbocatione.

**CH₂=CH–CH₃ + HBr → CH₃–CHBr–CH₃**  (2-bromopropano)

!!! info "Approfondimento: la regola di Markovnikov"
    Con un alchene non simmetrico, come il propene, i prodotti possibili sono due: 1-bromopropano e 2-bromopropano. Si forma quasi solo il secondo. Nella prima tappa H⁺ si lega al carbonio che ha già più idrogeni, così che la carica positiva finisce sul carbonio più sostituito, legato a più gruppi alchilici: un carbocatione secondario è più stabile di uno primario, perché i gruppi alchilici gli cedono un po' di densità elettronica. È la **regola di Markovnikov**: l'idrogeno va al carbonio che ha già più idrogeni.

Con lo stesso meccanismo l'acqua, in presenza di un acido come catalizzatore, si addiziona a un alchene e dà un alcol (**idratazione**):

**CH₂=CH₂ + H₂O → CH₃–CH₂OH**  (catalizzatore H⁺)

L'acqua che si addiziona a un **alchino** dà dapprima un **enolo**, un composto con un gruppo –OH legato a un carbonio del doppio legame (il nome unisce -ene e -olo). Gli enoli sono instabili: un idrogeno si sposta dall'ossigeno al carbonio vicino e il doppio legame si sposta da C=C a C=O. Dall'acetilene si ottiene così l'acetaldeide:

**HC≡CH + H₂O → [CH₂=CH–OH] → CH₃–CHO**

Due composti che si trasformano l'uno nell'altro spostando un idrogeno e un doppio legame si dicono **tautomeri**; l'enolo e la forma con C=O (forma «cheto») sono in equilibrio, ma l'equilibrio è quasi tutto spostato verso la seconda.

### 3.3 L'eliminazione

La reazione opposta all'addizione è l'**eliminazione**: da due carboni vicini si staccano due atomi o gruppi, e fra i carboni si forma un doppio legame. Scaldando un alcol con acido solforico concentrato si elimina una molecola d'acqua (**disidratazione**) e si ottiene un alchene:

**CH₃–CH₂OH → CH₂=CH₂ + H₂O**  (H₂SO₄, circa 170 °C)

### 3.4 I dieni

Una molecola può avere più di un doppio legame. I **dieni** ne hanno due, e si distinguono dalla loro posizione.

| Tipo | Disposizione | Esempio |
| --- | --- | --- |
| **Cumulati** | i due doppi legami partono dallo stesso carbonio | CH₂=C=CH₂ (propadiene) |
| **Coniugati** | separati da un legame singolo, alternati | CH₂=CH–CH=CH₂ (1,3-butadiene) |
| **Isolati** | separati da due o più legami singoli | CH₂=CH–CH₂–CH=CH₂ (1,4-pentadiene) |

Nei dieni coniugati i quattro orbitali p sono paralleli e adiacenti, e i quattro elettroni π si delocalizzano su tutta la catena, come in piccolo succede nel benzene. La molecola è un **ibrido di risonanza**: il legame centrale ha un parziale carattere di doppio legame, la molecola è più stabile e reagisce in modo diverso da due doppi legami indipendenti.

Il diene coniugato più importante in natura è l'**isoprene**, 2-metil-1,3-butadiene, CH₂=C(CH₃)–CH=CH₂. La **gomma naturale**, estratta dal lattice dell'albero della gomma, è una lunga catena di unità di isoprene unite fra loro (il *cis*-poliisoprene). La gomma naturale è appiccicosa d'estate e fragile d'inverno; scaldandola con zolfo si formano ponti di atomi di zolfo fra una catena e l'altra, che la rendono elastica e resistente in un ampio intervallo di temperature: è la **vulcanizzazione**, scoperta da Charles Goodyear nel 1839.

### 3.5 La polimerizzazione per addizione

Molti alcheni si legano fra loro a migliaia, aprendo il doppio legame, in lunghe catene chiamate **polimeri**; la piccola molecola di partenza è il **monomero**. Ogni unità si lega alla successiva con gli elettroni del legame π rotto, e nella reazione non si perde nessun atomo.

| Monomero | Polimero | Usi |
| --- | --- | --- |
| etilene, CH₂=CH₂ | polietilene, –(CH₂–CH₂)ₙ– | sacchetti, bottiglie, pellicole |
| propilene, CH₂=CH–CH₃ | polipropilene | contenitori, fibre, tappi |
| cloruro di vinile, CH₂=CHCl | polivinilcloruro (PVC) | tubi, infissi, isolanti per cavi |
| stirene, CH₂=CH–C₆H₅ | polistirene | imballaggi, polistirolo espanso |
| tetrafluoroetilene, CF₂=CF₂ | politetrafluoroetilene (PTFE) | rivestimenti antiaderenti |

---

## 4. Gli idrocarburi ciclici

Le catene di carbonio si possono chiudere ad anello. Gli **alcani ciclici** (o cicloalcani), come il ciclopentano C₅H₁₀ e il cicloesano C₆H₁₂, hanno formula **CₙH₂ₙ**: la stessa degli alcheni, perché chiudere l'anello costa due idrogeni come un doppio legame. Ciclopentano e 1-pentene sono quindi isomeri. Anche gli anelli possono contenere legami multipli: il **ciclopentene** e il **cicloesene** hanno un doppio legame nell'anello. Un triplo legame, che vorrebbe angoli di 180°, in un anello piccolo è troppo teso, e i cicloalchini stabili hanno almeno otto atomi di carbonio.

Il cicloesano non è piano: per avere angoli di 109,5° l'anello si piega nelle conformazioni **a sedia** e **a barca** (vedi [Il cicloesano](../chimica/12-legami-multipli-e-idrocarburi.md#81-il-cicloesano)).

---

## 5. L'isomeria

Due composti con la stessa formula molecolare ma diversi fra loro si chiamano **isomeri**. Possono differire in due modi.

```mermaid
flowchart TD
    I["Isomeri<br/>stessa formula molecolare"] --> C["Isomeri di costituzione<br/>atomi collegati in modo diverso"]
    I --> S["Stereoisomeri<br/>stessi collegamenti,<br/>diversa disposizione nello spazio"]
    C --> C1["di catena<br/>butano / 2-metilpropano"]
    C --> C2["di posizione<br/>1-butene / 2-butene"]
    C --> C3["di gruppo funzionale<br/>etanolo / dimetiletere"]
    S --> S1["geometrici (cis-trans)<br/>diastereoisomeri"]
    S --> S2["ottici<br/>enantiomeri"]
```

### 5.1 Isomeri di costituzione

Gli atomi sono collegati in un ordine diverso.

- **Di catena**: lo scheletro di carbonio è diverso, lineare o ramificato. Butano CH₃CH₂CH₂CH₃ e 2-metilpropano CH₃CH(CH₃)CH₃, entrambi C₄H₁₀.
- **Di posizione**: lo stesso gruppo o legame multiplo si trova in un punto diverso della catena. 1-propanolo CH₃CH₂CH₂OH e 2-propanolo CH₃CH(OH)CH₃.
- **Di gruppo funzionale**: gli stessi atomi formano gruppi funzionali diversi, quindi composti di famiglie diverse. C₂H₆O è sia l'etanolo, CH₃CH₂OH, un liquido che bolle a 78 °C, sia il dimetiletere, CH₃–O–CH₃, un gas che bolle a −24 °C.

### 5.2 Isomeria geometrica (cis-trans)

Intorno a un doppio legame non c'è rotazione libera. Se ciascuno dei due carboni del doppio legame porta due gruppi diversi, i gruppi possono stare dalla stessa parte (**cis**) o da parti opposte (**trans**), e le due forme sono composti diversi (vedi [La rotazione impedita](../chimica/12-legami-multipli-e-idrocarburi.md#31-la-rotazione-impedita)). Il *cis*-2-butene bolle a 3,7 °C, il *trans*-2-butene a 0,9 °C. L'1-butene invece non ha isomeri cis-trans: uno dei due carboni del doppio legame porta due idrogeni.

Gli isomeri cis e trans **non** sono uno l'immagine speculare dell'altro: sono **diastereoisomeri**, stereoisomeri che non sono immagini speculari.

### 5.3 Isomeria ottica e chiralità

Un oggetto è **chirale** se non è sovrapponibile alla sua immagine allo specchio, come una mano destra e una mano sinistra. Anche una molecola può esserlo.

!!! tip "Da ricordare"
    Un atomo di carbonio legato a **quattro atomi o gruppi tutti diversi** è un **carbonio chirale** (o stereocentro), indicato con C*. Una molecola con un solo carbonio chirale esiste in due forme, una l'immagine speculare dell'altra e non sovrapponibili: i due **enantiomeri**.

Il 2-butanolo, CH₃–C*H(OH)–CH₂–CH₃, ha un carbonio chirale: è legato a H, OH, CH₃ e CH₂CH₃. Il 2-propanolo, CH₃–CH(OH)–CH₃, no: due dei quattro gruppi sono metili uguali, e la molecola coincide con la sua immagine speculare.

Due enantiomeri hanno le stesse temperature di fusione e di ebollizione, la stessa densità e la stessa solubilità. Differiscono in due cose:

- ruotano il piano della **luce polarizzata** di angoli uguali e opposti, uno verso destra e uno verso sinistra; per questo si chiamano anche isomeri **ottici**;
- reagiscono in modo diverso con altre molecole chirali, come gli enzimi e i recettori del nostro corpo. Due enantiomeri possono avere odori diversi, o effetti diversi come farmaci.

---

## 6. Gli idrocarburi aromatici

Il **benzene**, C₆H₆, è un anello piano di sei carboni sp² con sei elettroni π delocalizzati su tutto l'anello: la sua struttura reale è un ibrido di risonanza fra le due strutture di Kekulé (vedi [Il benzene](../chimica/12-legami-multipli-e-idrocarburi.md#82-il-benzene)). La delocalizzazione lo rende molto stabile. È un liquido incolore e volatile a 25 °C, insolubile in acqua e solubile nei solventi organici; è un ottimo solvente per grassi, resine e vernici, ma è tossico e cancerogeno, e oggi lo si sostituisce dove si può.

Più anelli possono condividere un lato: il **naftalene**, C₁₀H₈, ha due anelli fusi (era la sostanza delle palline antitarme), l'**antracene** e il **fenantrene**, C₁₄H₁₀, ne hanno tre, in fila o ad angolo.

### 6.1 I derivati del benzene e i loro nomi

Sostituendo un idrogeno dell'anello con un gruppo si ottengono i derivati del benzene: il **toluene** (metilbenzene, C₆H₅–CH₃), il **clorobenzene**, il **nitrobenzene**. Il gruppo C₆H₅–, un benzene senza un idrogeno, si chiama **fenile**; il gruppo C₆H₅–CH₂– si chiama **benzile**. In generale un gruppo aromatico si indica con **Ar–**, come quello alchilico con R–.

Con due sostituenti sull'anello ci sono tre possibili posizioni relative, e tre isomeri di posizione:

| Prefisso | Posizioni | Esempio: dimetilbenzene (xilene) |
| --- | --- | --- |
| **orto** (o-) | 1,2: carboni adiacenti | *o*-xilene, 1,2-dimetilbenzene |
| **meta** (m-) | 1,3: separati da un carbonio | *m*-xilene, 1,3-dimetilbenzene |
| **para** (p-) | 1,4: carboni opposti | *p*-xilene, 1,4-dimetilbenzene |

Gli xileni sono liquidi incolori e infiammabili, usati come solventi.

### 6.2 La sostituzione elettrofila aromatica

Il benzene, pur avendo elettroni π, non dà facilmente addizioni: rompere l'anello delocalizzato costerebbe troppa energia. Reagisce invece per **sostituzione**: un elettrofilo, E⁺, viene attaccato dagli elettroni π e si lega a un carbonio; poi quel carbonio perde un H⁺, e l'anello aromatico si ricompone intatto.

**C₆H₆ + E⁺ → C₆H₅–E + H⁺**

Il meccanismo è sempre lo stesso; cambia l'elettrofilo.

| Reazione | Reagenti | Elettrofilo | Prodotto |
| --- | --- | --- | --- |
| **Nitrazione** | HNO₃ + H₂SO₄ concentrati | NO₂⁺ | nitrobenzene, C₆H₅–NO₂ |
| **Solfonazione** | H₂SO₄ concentrato, o SO₃ | SO₃ | acido benzensolfonico, C₆H₅–SO₃H |
| **Alogenazione** | Cl₂ o Br₂ con FeCl₃ o FeBr₃ come catalizzatore | Cl⁺ o Br⁺ (polarizzati dal catalizzatore) | clorobenzene, bromobenzene |

L'**acido benzensolfonico** è un solido cristallino incolore ed è un **acido forte**, come l'acido solforico da cui deriva.

Nitrando tre volte il toluene si ottiene il **2,4,6-trinitrotoluene**, il **TNT** o tritolo, un esplosivo: i tre gruppi –NO₂ sono in posizione orto e para rispetto al metile.

Il toluene ha anche un'altra reattività: alla luce o a caldo, con il bromo, dà la sostituzione **radicalica sul gruppo metile**, come un alcano, invece che sull'anello: C₆H₅–CH₃ + Br₂ → C₆H₅–CH₂Br + HBr. Le condizioni decidono quale delle due parti della molecola reagisce.

---

## 7. I gruppi funzionali

Un **gruppo funzionale** è un atomo o un gruppo di atomi, con una struttura precisa, che dà a una molecola una reattività caratteristica. Tutte le molecole con lo stesso gruppo funzionale formano una famiglia e reagiscono in modo simile, qualunque sia la lunghezza della catena: basta studiare il gruppo, non ogni singolo composto.

| Famiglia | Gruppo | Formula generale | Desinenza | Esempio |
| --- | --- | --- | --- | --- |
| Alogenuri alchilici | –X (F, Cl, Br, I) | R–X | (prefisso cloro-, bromo-…) | CH₃Cl, clorometano |
| Alcoli | –OH (ossidrile) su C sp³ | R–OH | **-olo** | CH₃CH₂OH, etanolo |
| Fenoli | –OH su un anello aromatico | Ar–OH | | C₆H₅OH, fenolo |
| Eteri | –O– fra due carboni | R–O–R′ | etere … | CH₃CH₂–O–CH₂CH₃, dietiletere |
| Tioli | –SH | R–SH | **-tiolo** | CH₃SH, metantiolo |
| Aldeidi | –CHO, carbonile in fondo alla catena | R–CHO | **-ale** | CH₃CHO, etanale |
| Chetoni | C=O fra due carboni | R–CO–R′ | **-one** | CH₃COCH₃, propanone |
| Acidi carbossilici | –COOH (carbossile) | R–COOH | acido **-oico** | CH₃COOH, acido etanoico |
| Esteri | –COO– | R–COO–R′ | **-ato** di …**-ile** | CH₃COOCH₂CH₃, etanoato di etile |
| Ammine | –NH₂, –NH–, –N< | R–NH₂ | **-ammina** | CH₃NH₂, metilammina |
| Ammidi | –CONH₂ | R–CONH₂ | **-ammide** | CH₃CONH₂, etanammide |

---

## 8. Gli alcoli

Gli **alcoli** si ottengono, sulla carta, sostituendo un idrogeno di un idrocarburo con un gruppo **ossidrile** (o idrossile), –OH. Quelli derivati dagli alcani hanno formula generale CₙH₂ₙ₊₁OH, cioè CₙH₂ₙ₊₂O. Il nome si forma con la desinenza **-olo** e un numero che indica il carbonio dell'ossidrile: CH₃OH **metanolo**, CH₃CH₂OH **etanolo**, CH₃CH₂CH₂CH₂OH **1-butanolo**, CH₃CH(OH)CH₂CH₃ **2-butanolo**. Se c'è anche un doppio legame, entrambe le desinenze compaiono: CH₂=CH–CH(OH)–CH₃ è il **3-buten-2-olo** (si numera dalla parte che dà il numero più basso all'ossidrile).

### 8.1 Primari, secondari e terziari

Il carbonio che porta l'ossidrile può essere legato a uno, due o tre altri carboni.

| Alcol | Il C dell'–OH è legato a | Esempio |
| --- | --- | --- |
| **Primario** | 1 carbonio | 1-propanolo, CH₃CH₂CH₂OH |
| **Secondario** | 2 carboni | 2-propanolo, CH₃CH(OH)CH₃ |
| **Terziario** | 3 carboni | 2-metil-2-propanolo, (CH₃)₃C–OH |

La distinzione conta, perché le tre classi reagiscono in modo diverso, soprattutto con gli ossidanti (sezione 12).

### 8.2 Proprietà

- **Legame a idrogeno.** L'ossidrile forma legami a idrogeno con le altre molecole di alcol. Per questo gli alcoli bollono molto più in alto degli idrocarburi di massa simile: il metanolo (M = 32 g/mol) bolle a 65 °C, l'etano (M = 30 g/mol) a −89 °C. I più leggeri sono liquidi a temperatura ambiente.
- **Solubilità in acqua.** L'ossidrile forma legami a idrogeno anche con l'acqua. Metanolo, etanolo e propanolo si mescolano con l'acqua in tutte le proporzioni; allungando la catena apolare la solubilità crolla: circa 8 g per 100 mL per il butanolo, 2 g per il pentanolo, meno di 1 g per l'esanolo. Gli alcoli a catena lunga si sciolgono invece nei solventi apolari.
- **Comportamento anfotero.** Come l'acqua, un alcol può cedere H⁺ o accettarlo. Come acido è debolissimo, con $K_a$ intorno a $10^{-16}$, simile all'acqua; perdendo H⁺ dà lo ione **alcossido** (o alcolato), R–O⁻. Con un metallo alcalino si forma l'alcossido e si sviluppa idrogeno, come con l'acqua ma più lentamente: **2 CH₃CH₂OH + 2 Na → 2 CH₃CH₂O⁻Na⁺ + H₂**. Con un acido forte l'ossigeno, che ha due coppie solitarie, accetta un protone: R–OH₂⁺.

### 8.3 Metanolo, etanolo e polialcoli

**Metanolo.** Si produce industrialmente per idrogenazione catalitica del monossido di carbonio, ad alta pressione:

**CO(g) + 2 H₂(g) → CH₃OH(l)**

Si usa come solvente, per esempio per diluire le vernici, come combustibile e come materia prima per altri composti. È molto tossico: anche piccole quantità ingerite possono causare cecità. In passato è stato usato illegalmente per aumentare la gradazione del vino, con conseguenze mortali.

**Etanolo.** Si ottiene per **fermentazione** degli zuccheri da parte dei lieviti, **C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂**, oppure industrialmente per **idratazione dell'etilene** (sezione 3.2). È infiammabile, è l'alcol delle bevande alcoliche e si usa come solvente, disinfettante e combustibile. Il **grado alcolico** di una bevanda è la percentuale in volume di etanolo: un vino a 12° contiene 12 mL di etanolo ogni 100 mL.

**Polialcoli.** Una molecola può avere più ossidrili. Il **glicole etilenico**, 1,2-etandiolo, HOCH₂–CH₂OH, è un liquido sciropposo e dolciastro, tossico se ingerito, usato come antigelo nei radiatori e nei liquidi per sghiacciare gli aerei. La **glicerina** (o glicerolo), 1,2,3-propantriolo, HOCH₂–CH(OH)–CH₂OH, è un liquido denso, dolce e non tossico.

Più ossidrili vuol dire più legami a idrogeno fra le molecole, che fanno più fatica a scorrere le une sulle altre: la **viscosità** cresce nettamente passando da etanolo (un –OH) a glicole etilenico (due) a glicerina (tre).

**La nitroglicerina.** Trattando la glicerina con acido nitrico e acido solforico si ottiene la nitroglicerina, un liquido che esplode al minimo urto. Alfred Nobel (1833-1896) la rese maneggiabile facendola assorbire da una polvere inerte, la farina fossile (terra di diatomee): nel 1867 brevettò la **dinamite**. Con il patrimonio accumulato fondò i premi che portano il suo nome. In medicina la nitroglicerina, in dosi minime, è un vasodilatatore usato contro l'angina: rilascia nell'organismo monossido di azoto, NO, che dilata le arterie coronarie.

---

## 9. I fenoli

Nei **fenoli** l'ossidrile è legato direttamente a un anello aromatico. Il capostipite, il **fenolo** C₆H₅OH (idrossibenzene), è un solido incolore che fonde a 41 °C.

- Come gli alcoli formano legami a idrogeno, e hanno temperature di ebollizione alte (il fenolo bolle a 182 °C). Il fenolo è poco solubile in acqua, circa 8 g in 100 g.
- Sono **molto più acidi degli alcoli**: per il fenolo $K_a \approx 10^{-10}$, un milione di volte più dell'etanolo. Con NaOH formano sali, i **fenati** (o fenossidi), solubili in acqua e insolubili nei solventi organici.

Il motivo dell'acidità è la risonanza. Nello ione fenato, C₆H₅O⁻, la carica negativa non resta sull'ossigeno: una coppia solitaria si delocalizza nell'anello, e la carica si distribuisce anche sui carboni in posizione orto e para. Uno ione con la carica sparsa su più atomi è più stabile, e l'equilibrio di dissociazione è più spostato verso destra. Nello ione etossido, CH₃CH₂O⁻, la carica è tutta sull'ossigeno.

Per lo stesso motivo l'anello di un fenolo è più ricco di elettroni di quello del benzene, soprattutto in orto e para, e dà la **sostituzione elettrofila molto più facilmente**: con acqua di bromo il fenolo dà subito, senza catalizzatore, il 2,4,6-tribromofenolo.

Il fenolo è stato uno dei primi disinfettanti usati in chirurgia; oggi serve soprattutto come materia prima per resine (la bachelite, la prima plastica sintetica), coloranti e farmaci, fra cui l'aspirina, acido acetilsalicilico.

---

## 10. Gli eteri

Negli **eteri** un atomo di ossigeno è legato a due gruppi carboniosi: R–O–R′. Si chiamano con i nomi dei due gruppi: CH₃CH₂–O–CH₂CH₃ è l'**etere dietilico** (o dietiletere, l'«etere» per antonomasia), CH₃–O–CH₂CH₃ l'**etere metiletilico**, CH₃–O–C₆H₅ l'**etere metilfenilico**, detto anisolo.

- L'ossigeno, con i suoi due legami a angolo, rende gli eteri **polari**.
- Non hanno idrogeni legati all'ossigeno, quindi **non formano legami a idrogeno fra loro**: bollono molto più in basso degli alcoli isomeri. Il dietiletere (C₄H₁₀O) bolle a 34,6 °C, il suo isomero 1-butanolo a 118 °C.
- L'ossigeno, con le sue coppie solitarie, può però **accettare** legami a idrogeno dall'acqua: la solubilità in acqua è simile a quella degli alcoli di pari massa.
- Sono **poco reattivi**, e per questo ottimi **solventi** per le reazioni organiche. Il dietiletere è molto volatile e i suoi vapori sono estremamente infiammabili; in passato era usato come anestetico.

Un etere simmetrico si prepara per **disidratazione intermolecolare** di un alcol, cioè eliminando una molecola d'acqua fra due molecole di alcol, con acido solforico:

**2 CH₃CH₂OH → CH₃CH₂–O–CH₂CH₃ + H₂O**  (H₂SO₄, circa 140 °C)

!!! warning "Attenzione"
    Gli stessi reagenti danno prodotti diversi a temperature diverse. Etanolo e acido solforico intorno ai 140 °C danno l'etere (l'acqua si elimina fra due molecole); oltre i 170 °C danno etilene (l'acqua si elimina da una sola molecola, sezione 3.3).

---

## 11. Tioli e solfuri

Lo zolfo sta sotto l'ossigeno nel gruppo 16 e forma composti analoghi.

- I **tioli** (o mercaptani), R–SH, sono gli analoghi degli alcoli. Hanno odori fortissimi e sgradevoli, percepibili anche in tracce: piccole quantità di tioli si aggiungono al gas naturale, che è inodore, perché una fuga si senta subito. Formano legami a idrogeno molto deboli, quindi bollono più in basso degli alcoli corrispondenti, e sono acidi più forti degli alcoli. Ossidandosi, due tioli si uniscono in un **disolfuro**, R–S–S–R: è il legame che, nelle proteine, unisce due residui di cisteina.
- I **solfuri** (o tioeteri), R–S–R′, sono gli analoghi degli eteri.

---

## 12. Aldeidi e chetoni

Aldeidi e chetoni contengono il **gruppo carbonilico**, >C=O. Il carbonio del carbonile è ibridato sp²: i suoi tre legami σ stanno su un piano a 120°, e un legame π lo unisce all'ossigeno. Poiché l'ossigeno è molto più elettronegativo, il legame è **fortemente polarizzato**: Cᵟ⁺=Oᵟ⁻. Il carbonio positivo attira le specie ricche di elettroni, i **nucleofili**: è il punto da cui partono quasi tutte le reazioni di questi composti.

- Nelle **aldeidi** il carbonile è in fondo alla catena e porta almeno un idrogeno: R–CHO. Desinenza **-ale**. Il metanale, HCHO, è la **formaldeide**; una sua soluzione acquosa al 37-40% (**formalina**) è un potente battericida, usato per conservare campioni biologici. L'etanale, CH₃CHO, è l'**acetaldeide**, un liquido incolore, volatile e infiammabile. Aldeidi a catena lunga, come il dodecanale CH₃(CH₂)₁₀CHO, sono ingredienti comuni dei profumi.
- Nei **chetoni** il carbonile è legato a due carboni: R–CO–R′. Desinenza **-one**. Il più semplice è il **propanone**, CH₃COCH₃, cioè l'**acetone** (o dimetilchetone), un liquido incolore e infiammabile, ottimo solvente, dall'odore caratteristico.

### 12.1 Come si preparano: l'ossidazione degli alcoli

Aldeidi e chetoni si ottengono **ossidando** gli alcoli, per esempio con dicromato in ambiente acido. Durante la reazione lo ione dicromato, arancione, diventa Cr³⁺, verde: un tempo era il principio dei test alcolemici.

| Alcol | Ossidazione | Prodotto |
| --- | --- | --- |
| Primario, R–CH₂OH | perde due H | **aldeide** R–CHO; ossidandosi ancora, **acido carbossilico** R–COOH |
| Secondario, R–CH(OH)–R′ | perde due H | **chetone** R–CO–R′ |
| Terziario, R₃C–OH | il carbonio dell'–OH non ha idrogeni da perdere | non si ossida in condizioni blande |

**CH₃CH₂OH → CH₃CHO**  (etanolo → etanale; Cr₂O₇²⁻, H⁺)

**CH₃CH(OH)CH₃ → CH₃COCH₃**  (2-propanolo → propanone)

Che si tratti di un'ossidazione si vede dal [numero di ossidazione](../chimica/01-nomenclatura.md) del carbonio che porta l'ossigeno. Nella serie del carbonio con un solo atomo:

| Composto | CH₄ | CH₃OH | HCHO | HCOOH | CO₂ |
| --- | --- | --- | --- | --- | --- |
| N.o. del carbonio | −4 | −2 | 0 | +2 | +4 |

Ogni passaggio verso destra toglie al carbonio due elettroni, sostituendo un legame con H (meno elettronegativo del carbonio) con un legame con O (più elettronegativo).

Un'aldeide si ossida più facilmente dell'alcol da cui deriva, e il rischio è ottenere direttamente l'acido. Si sfrutta il fatto che l'aldeide bolle molto più in basso dell'alcol e dell'acido: si conduce la reazione a una temperatura vicina all'ebollizione dell'aldeide, che distilla e lascia l'ambiente di reazione appena si forma. In condizioni più energiche si ottiene invece l'acido carbossilico.

Ossidando con delicatezza la glicerina si ottiene la **gliceraldeide** (2,3-diidrossipropanale), HOCH₂–CH(OH)–CHO, il più semplice degli zuccheri; il carbonio centrale è chirale.

### 12.2 Proprietà

- Sono **polari**, per il carbonile: bollono più in alto degli idrocarburi di massa simile.
- **Non formano legami a idrogeno fra loro** (non hanno H legati all'ossigeno): bollono più in basso degli alcoli e degli acidi carbossilici di massa simile.

| Composto (M ≈ 58-60 g/mol) | Famiglia | Ebollizione |
| --- | --- | --- |
| butano | alcano | −1 °C |
| propanale | aldeide | 48 °C |
| propanone (acetone) | chetone | 56 °C |
| 1-propanolo | alcol | 97 °C |
| acido acetico | acido carbossilico | 118 °C |

- Il carbonile accetta legami a idrogeno dall'acqua: sono solubili in acqua fino a circa quattro atomi di carbonio; con catene più lunghe si sciolgono solo nei solventi organici.

---

## 13. Gli acidi carbossilici

Gli **acidi carbossilici** contengono il gruppo **carbossile**, –COOH: un carbonile e un ossidrile sullo stesso carbonio. Il nome è «acido» seguito dalla desinenza **-oico**: HCOOH **acido metanoico**, CH₃COOH **acido etanoico**. Per molti si usano ancora i nomi tradizionali, legati a dove furono trovati.

| Nome sistematico | Nome comune | Formula | Dove si trova |
| --- | --- | --- | --- |
| acido metanoico | acido formico | HCOOH | nelle formiche e nei peli delle ortiche, che lo iniettano pungendo |
| acido etanoico | acido acetico | CH₃COOH | nell'aceto, al 4-6% |
| acido butanoico | acido butirrico | CH₃(CH₂)₂COOH | nel burro rancido, a cui dà l'odore |
| acido esanoico | acido caproico | CH₃(CH₂)₄COOH | nel grasso di capra, odore pungente |
| acido benzoico | — | C₆H₅COOH | in molte bacche; usato come conservante |

### 13.1 Perché sono acidi

Il carbonio del carbossile è sp² e il gruppo è planare. Una coppia solitaria dell'ossigeno dell'ossidrile può delocalizzarsi sul sistema π del carbonile. Quando l'acido cede H⁺, nello **ione carbossilato**, R–COO⁻, i due ossigeni diventano equivalenti: la carica negativa è distribuita a metà su ciascuno, e i due legami C–O hanno la stessa lunghezza, intermedia fra singolo e doppio.

**CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺** $\quad K_a = 1{,}8 \cdot 10^{-5}$

Lo ione acetato, stabilizzato dalla risonanza, si forma molto più volentieri dello ione etossido: l'acido acetico è un [acido debole](../chimica/26-acidi-basi-e-ph.md#5-acidi-e-basi-deboli), ma è circa $10^{11}$ volte più acido dell'etanolo. Anche l'acido benzoico ($K_a = 6{,}3 \cdot 10^{-5}$) è un acido debole. Con le basi gli acidi carbossilici formano sali: con NaOH l'acido acetico dà l'acetato di sodio.

!!! tip "Da ricordare: alcoli, fenoli, acidi carbossilici"
    Tutti hanno un –OH, ma l'acidità cresce di molti ordini di grandezza: alcol ($K_a \approx 10^{-16}$) < fenolo ($10^{-10}$) < acido carbossilico ($10^{-5}$). Più la carica dell'anione è delocalizzata dalla risonanza (su nessun atomo, sull'anello, su due ossigeni equivalenti), più l'acido è forte.

### 13.2 Proprietà

- Formano legami a idrogeno molto forti, spesso a coppie (**dimeri**): bollono più in alto di tutti i composti visti di massa simile (tabella della sezione 12.2).
- Fino a quattro carboni si mescolano con l'acqua; allungando la catena diventano insolubili.
- Quelli a pochi carboni sono liquidi dall'odore e dal sapore sgradevoli; quelli a catena lunga, da 12 a 18 carboni circa, sono solidi cerosi: sono gli **acidi grassi**, come l'acido palmitico (C₁₆) e lo stearico (C₁₈).
- Si ottengono ossidando energicamente alcoli primari o aldeidi.

---

## 14. Gli esteri

Gli **esteri** hanno formula R–COO–R′: il gruppo –OH dell'acido è sostituito da un gruppo –OR′ che viene da un alcol. Il nome si forma dall'acido, cambiando la desinenza -oico in **-ato**, seguito dal nome del gruppo dell'alcol: HCOOCH₃ è il **metanoato di metile** (o formiato di metile), CH₃COOCH₂CH₃ l'**etanoato di etile** (acetato di etile, il solvente dello smalto per unghie).

### 14.1 L'esterificazione

Un acido carbossilico e un alcol, scaldati con un po' di acido solforico come catalizzatore, formano un estere e acqua (**esterificazione di Fischer**, dal chimico Emil Fischer):

**CH₃COOH + CH₃CH₂OH ⇌ CH₃COOCH₂CH₃ + H₂O**

<figure>
<svg viewBox="0 0 660 215" width="660" role="img" aria-label="Esterificazione: l'ossidrile dell'acido acetico e l'idrogeno dell'ossidrile dell'etanolo si staccano e formano acqua; il carbonio del carbossile si lega all'ossigeno dell'alcol e si forma l'acetato di etile" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="54" y1="115" x2="74" y2="115"/>
    <line x1="80" y1="100" x2="80" y2="78"/>
    <line x1="86" y1="100" x2="86" y2="78"/>
    <line x1="92" y1="115" x2="112" y2="115"/>
    <line x1="131" y1="115" x2="145" y2="115"/>
    <line x1="213" y1="115" x2="229" y2="115"/>
    <line x1="245" y1="115" x2="261" y2="115"/>
    <rect x="111" y="97" width="52" height="26" rx="5" stroke-dasharray="4 3"/>
    <rect x="195" y="97" width="20" height="26" rx="5" stroke-dasharray="4 3"/>
    <line x1="140" y1="124" x2="160" y2="150" stroke-dasharray="2 3"/>
    <line x1="205" y1="124" x2="185" y2="150" stroke-dasharray="2 3"/>
    <line x1="335" y1="110" x2="375" y2="110"/>
    <polyline points="368,105 375,110"/>
    <line x1="375" y1="118" x2="335" y2="118"/>
    <polyline points="342,123 335,118"/>
    <line x1="424" y1="115" x2="444" y2="115"/>
    <line x1="450" y1="100" x2="450" y2="78"/>
    <line x1="456" y1="100" x2="456" y2="78"/>
    <line x1="462" y1="115" x2="482" y2="115" stroke-width="4"/>
    <line x1="501" y1="115" x2="517" y2="115"/>
    <line x1="472" y1="122" x2="472" y2="140" stroke-dasharray="2 3"/>
  </g>
  <g fill="currentColor" font-size="16" font-family="sans-serif">
    <text x="20" y="120">CH₃</text>
    <text x="78" y="120">C</text>
    <text x="77" y="72">O</text>
    <text x="116" y="120">O</text>
    <text x="148" y="120">H</text>
    <text x="174" y="120">+</text>
    <text x="200" y="120">H</text>
    <text x="232" y="120">O</text>
    <text x="264" y="120">CH₂CH₃</text>
    <text x="390" y="120">CH₃</text>
    <text x="448" y="120">C</text>
    <text x="447" y="72">O</text>
    <text x="486" y="120">O</text>
    <text x="520" y="120">CH₂CH₃</text>
    <text x="590" y="120">+</text>
    <text x="606" y="120">H₂O</text>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="345" y="98">H⁺</text>
    <text x="92" y="166">l'OH dell'acido e l'H dell'alcol</text>
    <text x="118" y="181">si staccano: H₂O</text>
    <text x="422" y="155">nuovo legame C–O</text>
    <text x="34" y="208">acido acetico</text>
    <text x="236" y="208">etanolo</text>
    <text x="430" y="208">acetato di etile</text>
    <text x="606" y="208">acqua</text>
  </g>
</svg>
<figcaption>L'esterificazione vista sulle formule di struttura. Le parti nei riquadri tratteggiati, l'–OH dell'acido e l'H dell'alcol, escono come acqua; il carbonio del carbossile si lega all'ossigeno dell'alcol (legame in grassetto). La doppia freccia ricorda che è un equilibrio, catalizzato da H⁺.</figcaption>
</figure>

!!! tip "Da ricordare: come si scrive un estere"
    1. Scrivi l'acido con il gruppo –OH ben visibile: R–CO**–OH**.
    2. Scrivi l'alcol con l'idrogeno dell'ossidrile in evidenza: **H–**O–R′.
    3. Togli –OH dall'acido e H dall'alcol: insieme formano H₂O.
    4. Unisci quello che resta: R–CO–O–R′. La parte R–CO– viene dall'acido, la parte –O–R′ dall'alcol.
    5. Il nome segue lo stesso ordine: «-ato» dall'acido, «-ile» dall'alcol. Acido acetico + etanolo → acetato di etile; acido metanoico + metanolo → metanoato di metile.

È una reazione di **condensazione**, in cui due molecole si uniscono perdendone una piccola, qui l'acqua. Esperimenti con ossigeno marcato (l'isotopo ¹⁸O nell'alcol) mostrano che l'ossigeno che finisce nell'acqua viene dall'ossidrile dell'**acido**, non dall'alcol: si stacca l'–OH dell'acido e l'H dell'alcol.

La reazione è un [equilibrio](../chimica/23-equilibrio-chimico.md), con costante vicina a 4 per acido acetico ed etanolo: partendo da quantità equimolari di acido e alcol, solo due terzi si trasformano in estere. Per spostare l'equilibrio a destra si usa un eccesso di alcol, o si allontana l'acqua man mano che si forma.

La reazione inversa, l'**idrolisi** dell'estere, riporta ad acido e alcol. In ambiente basico, con NaOH, l'idrolisi è completa, perché l'acido si trasforma subito nel suo sale e non può più reagire: è la **saponificazione**.

**CH₃COOCH₂CH₃ + NaOH → CH₃COO⁻Na⁺ + CH₃CH₂OH**

### 14.2 Proprietà e diffusione

- Sono debolmente polari e non hanno idrogeni legati all'ossigeno: bollono più in alto degli idrocarburi ma più in basso di alcoli e acidi di massa simile, perché fra loro non possono formare legami a idrogeno.
- Molti esteri volatili hanno odori gradevoli di frutta e sono i responsabili di molti aromi naturali e artificiali: l'acetato di isopentile sa di banana, il butanoato di etile di ananas, l'acetato di ottile, CH₃COO(CH₂)₇CH₃, di arancia.
- I **grassi e gli oli** sono **trigliceridi**: esteri della glicerina, che ha tre ossidrili, con tre molecole di acidi grassi. Nei grassi animali, solidi, prevalgono acidi grassi saturi; negli oli vegetali, liquidi, acidi grassi insaturi, le cui catene piegate dai doppi legami cis si impaccano peggio.

### 14.3 I saponi

Un **sapone** è il sale di sodio (o di potassio) di un acido grasso, come il palmitato di sodio, CH₃(CH₂)₁₄COO⁻Na⁺. Lo si può ottenere neutralizzando l'acido grasso con NaOH:

**CH₃(CH₂)₁₄COOH + NaOH → CH₃(CH₂)₁₄COO⁻Na⁺ + H₂O**

Industrialmente, e da secoli, si ottiene per saponificazione dei grassi: scaldando un trigliceride con NaOH si liberano glicerina e i sali dei tre acidi grassi.

!!! info "Approfondimento: come lava un sapone"
    Lo ione carbossilato di un sapone ha una «testa» carica, che ama l'acqua (idrofila), e una lunga «coda» di idrocarburo, che la evita (idrofoba) e si scioglie nei grassi. In acqua le code avvolgono le goccioline di unto e le teste restano rivolte verso l'esterno: si formano piccole sfere, le **micelle**, che restano disperse nell'acqua e vengono portate via con il risciacquo. È lo stesso principio di un'emulsione di olio in acqua stabilizzata.

---

## 15. Le ammine

Le **ammine** sono derivati organici dell'ammoniaca, NH₃, in cui uno o più idrogeni sono sostituiti da gruppi carboniosi. Si dicono **primarie**, **secondarie** o **terziarie** a seconda di quanti carboni sono legati all'**azoto**: CH₃NH₂ **metilammina** (primaria), (CH₃)₂NH **dimetilammina** (secondaria), (CH₃)₃N **trimetilammina** (terziaria). L'ammina aromatica più semplice è l'**anilina** (fenilammina), C₆H₅NH₂.

!!! warning "Attenzione"
    Per gli alcoli primario, secondario e terziario si riferiscono al **carbonio** che porta l'ossidrile; per le ammine al numero di carboni legati all'**azoto**. La (CH₃)₃C–NH₂ è un'ammina primaria, anche se il suo carbonio è terziario.

### 15.1 Basicità e nucleofilicità

Le proprietà chimiche delle ammine dipendono dalla **coppia solitaria** sull'azoto, che può fare due cose:

- **strappare un protone** a un acido: l'ammina si comporta da **base** di Brønsted. Le ammine sono basi deboli, come l'ammoniaca: **CH₃NH₂ + H₂O ⇌ CH₃NH₃⁺ + OH⁻**, $K_b = 4{,}4 \cdot 10^{-4}$. I gruppi alchilici cedono densità elettronica all'azoto e rendono la metilammina più basica dell'ammoniaca ($K_b = 1{,}8 \cdot 10^{-5}$). Nell'anilina, al contrario, la coppia solitaria si delocalizza nell'anello e la basicità crolla ($K_b = 4{,}3 \cdot 10^{-10}$);
- **attaccare un carbonio con carica parziale positiva**, come quello di un carbonile: l'ammina si comporta da **nucleofilo**. È il primo passo della formazione delle ammidi.

### 15.2 Proprietà

- Sono **polari**, come l'ammoniaca. Le primarie e le secondarie formano legami a idrogeno (N–H···N), più deboli di quelli degli alcoli perché l'azoto è meno elettronegativo dell'ossigeno: bollono più in alto degli idrocarburi di massa simile ma più in basso di alcoli e acidi carbossilici.
- Sono solubili in acqua fino a circa sei carboni, e nei solventi poco polari come etere, alcol e benzene.
- Le più leggere, gassose, hanno odore di ammoniaca; quelle liquide odore di pesce (la trimetilammina è la responsabile dell'odore del pesce non freschissimo). Dalla decomposizione delle proteine si formano diammine dall'odore sgradevole come la **putrescina**, H₂N–(CH₂)₄–NH₂. Le ammine aromatiche sono in genere molto tossiche.
- Molte molecole biologicamente attive sono ammine. Il termine «vitamina» fu coniato nel 1912 dal biochimico Casimir Funk come contrazione di «ammina vitale», perché si pensava che tutte queste sostanze lo fossero; non è così, ma il nome è rimasto.

---

## 16. Le ammidi

Le **ammidi** contengono il gruppo –CONH₂: l'–OH di un acido carbossilico è sostituito da un gruppo amminico. Il nome si forma dall'acido cambiando la desinenza -oico in **-ammide**: CH₃CONH₂ **etanammide** (acetammide), CH₃CH₂CONH₂ **propanammide**.

Si ottengono da un acido carbossilico e un'ammina (o ammoniaca), con eliminazione di acqua, come gli esteri da acido e alcol:

**R–COOH + H₂N–R′ → R–CO–NH–R′ + H₂O**

A differenza delle ammine, le ammidi **non sono basiche**: la coppia solitaria dell'azoto è delocalizzata sul carbonile vicino e non è disponibile per legare un protone.

---

## 17. Polimeri di condensazione e molecole della vita

Oltre ai polimeri di addizione (sezione 3.5) esistono i **polimeri di condensazione**: si formano da monomeri con **due** gruppi funzionali ciascuno, che reagiscono come un acido con un'ammina o con un alcol, liberando a ogni legame una piccola molecola, di solito acqua.

- Le **poliammidi**, come il **nylon**, si ottengono da un diacido (o un suo derivato) e una diammina: ogni molecola si lega con un'estremità alla precedente e con l'altra alla successiva, con legami ammidici. Il nylon si può preparare anche in modo spettacolare, versando una soluzione del cloruro del diacido sopra una della diammina, senza mescolarle: il polimero si forma all'interfaccia fra i due liquidi e se ne può tirare fuori un filo continuo (polimerizzazione interfacciale).
- I **poliesteri**, come il PET delle bottiglie, si ottengono da un diacido e un dialcol, con legami estere.

La stessa chimica costruisce le molecole dei viventi. Gli **amminoacidi** hanno sulla stessa molecola un gruppo amminico e un gruppo carbossilico: l'**alanina**, acido 2-amminopropanoico, CH₃–CH(NH₂)–COOH; la **cisteina**, HS–CH₂–CH(NH₂)–COOH, che con il suo gruppo tiolico forma i ponti disolfuro. Il carbonio centrale degli amminoacidi, tranne il più semplice, la glicina, è chirale. Unendosi con legami ammidici, che in biochimica si chiamano **legami peptidici**, gli amminoacidi formano le **proteine**, come l'emoglobina. Gli acidi nucleici, DNA e RNA, sono anch'essi polimeri di condensazione.

---

## Esercizi

### Idrocarburi

1. Scrivi le formule condensate dei due isomeri di C₄H₁₀ e dei cinque isomeri di C₆H₁₄, e dai a ciascuno il nome.

    ??? question "Soluzione"
        C₄H₁₀: butano CH₃CH₂CH₂CH₃ e 2-metilpropano CH₃CH(CH₃)CH₃.

        C₆H₁₄: esano CH₃(CH₂)₄CH₃; 2-metilpentano CH₃CH(CH₃)CH₂CH₂CH₃; 3-metilpentano CH₃CH₂CH(CH₃)CH₂CH₃; 2,2-dimetilbutano (CH₃)₃C–CH₂CH₃; 2,3-dimetilbutano CH₃CH(CH₃)CH(CH₃)CH₃.

2. Dai il nome a: (a) CH₃–CH₂–CH(CH₃)–CH₂–CH₂–CH₃; (b) CH₃–C(CH₃)₂–CH₂–CH(CH₃)–CH₃; (c) CH₃–CH=CH–CH₂–CH₃.

    ??? question "Soluzione"
        (a) 3-metilesano (catena di sei carboni, metile sul terzo). (b) 2,2,4-trimetilpentano: catena di cinque, numerando da sinistra i metili sono in 2, 2 e 4 (da destra sarebbero 2, 4, 4). È l'«isoottano» che definisce il numero di ottano delle benzine. (c) 2-pentene.

3. Scrivi le tappe del meccanismo radicalico della bromurazione dell'etano alla luce, e spiega perché si ottiene una miscela di prodotti.

    ??? question "Soluzione"
        Inizio: Br₂ → 2 Br·. Propagazione: Br· + CH₃CH₃ → HBr + ·CH₂CH₃; ·CH₂CH₃ + Br₂ → CH₃CH₂Br + Br·. Terminazione: due radicali qualsiasi si uniscono (Br₂, CH₃CH₂Br, butano CH₃CH₂CH₂CH₃). Il bromoetano può subire altre sostituzioni e dare prodotti con due o più bromi: si ottiene una miscela.

4. Scrivi il prodotto principale di: (a) propene + HCl; (b) 1-butene + H₂O (con catalizzatore acido); (c) 2-butene + Br₂; (d) propino + 2 H₂.

    ??? question "Soluzione"
        (a) 2-cloropropano, CH₃CHClCH₃ (regola di Markovnikov). (b) 2-butanolo, CH₃CH(OH)CH₂CH₃. (c) 2,3-dibromobutano, CH₃CHBrCHBrCH₃. (d) propano, CH₃CH₂CH₃: ogni legame π consuma una molecola di H₂.

5. Classifica come cumulato, coniugato o isolato: (a) CH₂=CH–CH=CH–CH₃; (b) CH₂=CH–CH₂–CH₂–CH=CH₂; (c) CH₃–CH=C=CH₂.

    ??? question "Soluzione"
        (a) Coniugato (1,3-pentadiene). (b) Isolato (1,5-esadiene). (c) Cumulato (1,2-butadiene).

6. Ciclobutano e 1-butene hanno la stessa formula? Sono isomeri?

    ??? question "Soluzione"
        Sì, entrambi C₄H₈. Sono isomeri di costituzione: nell'uno gli atomi formano un anello di legami singoli, nell'altro una catena aperta con un doppio legame.

### Isomeria

1. Quali di questi composti hanno isomeri cis-trans? (a) 1-pentene; (b) 2-pentene; (c) 2-metil-2-butene; (d) 1,2-dibromoetene.

    ??? question "Soluzione"
        (b) e (d). Nell'1-pentene un carbonio del doppio legame porta due H; nel 2-metil-2-butene, (CH₃)₂C=CH–CH₃, un carbonio porta due metili. In entrambi i casi scambiare i gruppi non cambia nulla.

2. Individua i carboni chirali: (a) 2-cloropropano; (b) 2-clorobutano; (c) acido 2-idrossipropanoico (acido lattico), CH₃–CH(OH)–COOH; (d) glicerina.

    ??? question "Soluzione"
        (a) Nessuno: il C2 porta due metili. (b) C2, legato a H, Cl, CH₃, CH₂CH₃. (c) C2, legato a H, OH, CH₃, COOH. (d) Nessuno: il carbonio centrale porta due gruppi CH₂OH uguali.

3. Etanolo e dimetiletere hanno la stessa formula C₂H₆O. Che tipo di isomeri sono, e perché uno è liquido e l'altro gas a temperatura ambiente?

    ??? question "Soluzione"
        Isomeri di gruppo funzionale. L'etanolo ha un idrogeno legato all'ossigeno e forma legami a idrogeno fra le molecole; il dimetiletere no, e le sue molecole sono tenute insieme solo da forze dipolo-dipolo e di London, più deboli.

### Aromatici

1. Scrivi le formule dei tre isomeri del diclorobenzene e dai il nome a ciascuno con i prefissi orto, meta e para.

    ??? question "Soluzione"
        Due atomi di cloro sull'anello in posizione 1,2 (*o*-diclorobenzene), 1,3 (*m*-diclorobenzene), 1,4 (*p*-diclorobenzene).

2. Perché il benzene non decolora l'acqua di bromo come fa il cicloesene, e con il bromo dà una sostituzione e non un'addizione?

    ??? question "Soluzione"
        L'addizione romperebbe l'anello di elettroni π delocalizzati, che dà al benzene una grande stabilità. Con un catalizzatore (FeBr₃) il benzene reagisce sostituendo un idrogeno: l'anello aromatico alla fine si ricompone intatto.

3. Che prodotto si ottiene dal toluene con bromo (a) alla luce, (b) al buio con FeBr₃?

    ??? question "Soluzione"
        (a) Sostituzione radicalica sul metile: bromuro di benzile, C₆H₅–CH₂Br. (b) Sostituzione elettrofila sull'anello: bromotolueni, soprattutto orto e para.

### Gruppi funzionali

1. Riconosci la famiglia e dai il nome: (a) CH₃CH₂CH₂OH; (b) CH₃CH₂CHO; (c) CH₃COCH₂CH₃; (d) CH₃CH₂COOH; (e) HCOOCH₂CH₃; (f) CH₃CH₂NH₂; (g) CH₃–O–CH₃; (h) CH₃CH₂CONH₂.

    ??? question "Soluzione"
        (a) alcol, 1-propanolo; (b) aldeide, propanale; (c) chetone, butanone; (d) acido carbossilico, acido propanoico; (e) estere, metanoato di etile; (f) ammina primaria, etilammina; (g) etere, dimetiletere; (h) ammide, propanammide.

2. Classifica come primario, secondario o terziario e scrivi il prodotto dell'ossidazione con dicromato in ambiente acido: (a) 1-butanolo; (b) 2-butanolo; (c) 2-metil-2-propanolo.

    ??? question "Soluzione"
        (a) Primario: butanale, e con ossidazione più spinta acido butanoico. (b) Secondario: butanone. (c) Terziario: non si ossida in condizioni blande.

3. Calcola il numero di ossidazione del carbonio funzionale in CH₃CH₂OH, CH₃CHO e CH₃COOH.

    ??? question "Soluzione"
        Per il carbonio che porta l'ossigeno: il legame con l'altro carbonio non conta, ogni H conta −1, ogni legame con O conta +1. Etanolo: 2 H (−2) e un O (+1) → −1. Etanale: 1 H (−1) e un doppio legame con O (+2) → +1. Acido acetico: nessun H, tre legami con O (+3) → +3. Il numero cresce di 2 a ogni ossidazione.

4. Metti in ordine di temperatura di ebollizione crescente, e spiega: 1-butanolo, pentano, dietiletere, acido propanoico, butanale. (Le masse molari sono tutte fra 72 e 74 g/mol.)

    ??? question "Soluzione"
        Dietiletere (35 °C) e pentano (36 °C) quasi alla pari: il pentano ha solo forze di London, l'etere è appena polare ma non forma legami a idrogeno fra le sue molecole. Poi butanale (75 °C, polare, senza legami a idrogeno fra molecole) < 1-butanolo (118 °C, legami a idrogeno) < acido propanoico (141 °C, legami a idrogeno forti e dimeri).

5. Metti in ordine di acidità crescente etanolo, acido acetico, fenolo, acqua, e spiega la posizione del fenolo.

    ??? question "Soluzione"
        Etanolo ≈ acqua < fenolo < acido acetico. Nello ione fenato la carica negativa è delocalizzata sull'anello, il che lo stabilizza rispetto all'etossido; nell'acetato la carica è divisa fra due ossigeni equivalenti, una stabilizzazione ancora maggiore.

6. Perché la metilammina è una base più forte dell'ammoniaca e l'anilina una base molto più debole?

    ??? question "Soluzione"
        Il metile cede densità elettronica all'azoto e rende la coppia solitaria più disponibile per legare H⁺. Nell'anilina la coppia solitaria si delocalizza nell'anello aromatico ed è meno disponibile.

### Esteri e polimeri

1. Scrivi l'equazione dell'esterificazione fra acido butanoico e metanolo, e dai il nome all'estere.

    ??? question "Soluzione"
        **CH₃CH₂CH₂COOH + CH₃OH ⇌ CH₃CH₂CH₂COOCH₃ + H₂O**. L'estere è il butanoato di metile; l'acqua contiene l'ossigeno dell'ossidrile dell'acido.

2. Per l'esterificazione di acido acetico ed etanolo $K = 4{,}0$. Quante moli di estere si ottengono all'equilibrio partendo da 1,00 mol di acido e (a) 1,00 mol di etanolo, (b) 3,00 mol di etanolo? (Il volume si semplifica.)

    ??? question "Soluzione"
        (a) $\dfrac{x^2}{(1-x)^2} = 4$, quindi $\dfrac{x}{1-x} = 2$ e $x = 0{,}667$ mol.

        (b) $\dfrac{x^2}{(1-x)(3-x)} = 4$, cioè $3x^2 - 16x + 12 = 0$; la soluzione minore di 1 è $x = \dfrac{16 - \sqrt{112}}{6} = 0{,}903$ mol. L'eccesso di alcol sposta l'equilibrio verso l'estere, come previsto dal principio di Le Chatelier.

3. Che differenza c'è fra un polimero di addizione e uno di condensazione? Classifica polietilene, nylon, PVC e PET.

    ??? question "Soluzione"
        Nella polimerizzazione per addizione i monomeri, con un doppio legame, si uniscono senza perdere atomi: polietilene e PVC. In quella per condensazione monomeri con due gruppi funzionali si uniscono liberando a ogni legame una piccola molecola, di solito acqua: nylon (legami ammidici) e PET (legami estere).

4. Scrivi la reazione fra due molecole di alanina che forma un legame peptidico.

    ??? question "Soluzione"
        Il carbossile di una molecola reagisce con il gruppo amminico dell'altra: **CH₃CH(NH₂)COOH + H₂NCH(CH₃)COOH → CH₃CH(NH₂)CO–NH–CH(CH₃)COOH + H₂O**. Il dipeptide ha ancora un gruppo amminico e un carbossile liberi, e la catena può continuare.

---

!!! note "Vedi anche"
    - [Legami multipli e idrocarburi](../chimica/12-legami-multipli-e-idrocarburi.md) — ibridazione del carbonio, benzene, energia di legame.
    - [Termodinamica chimica](../chimica/22-termodinamica-chimica.md) — entalpie di combustione degli idrocarburi.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md) — l'esterificazione come equilibrio, il principio di Le Chatelier.
    - [Acidi, basi e pH](../chimica/26-acidi-basi-e-ph.md) — costanti di acidità di acidi carbossilici e ammine.
    - [Reazioni di ossidoriduzione](../chimica/04-reazioni-redox.md) — l'ossidazione degli alcoli.
    - [Tabelle di dati](../chimica/tabelle-dati.md) — entalpie di formazione di molti composti organici.
