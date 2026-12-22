# Legame ionico e covalente

Gli atomi isolati sono rari: quasi sempre stanno insieme, legati in molecole o in cristalli. Un legame si forma perché il sistema legato ha energia più bassa degli atomi separati, cioè è più stabile. Il modo in cui si forma, per trasferimento o per condivisione di elettroni, dipende dalle proprietà periodiche viste nel capitolo precedente: energia di ionizzazione, affinità elettronica ed elettronegatività.

!!! note "Prerequisiti"
    - [Proprietà periodiche](../chimica/08-proprieta-periodiche.md): energia di ionizzazione, affinità elettronica, elettronegatività, raggio ionico.

---

## 1. Perché si forma un legame

L'idrogeno atomico in natura praticamente non esiste: l'idrogeno è sempre H₂. Per capire perché, si segue l'energia potenziale di due atomi di idrogeno mentre i loro nuclei si avvicinano.

<figure>
<svg viewBox="0 0 420 230" width="420" role="img" aria-label="Energia potenziale di due atomi di idrogeno in funzione della distanza fra i nuclei" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="50" y1="15" x2="50" y2="210"/>
    <line x1="50" y1="70" x2="400" y2="70" stroke-dasharray="4 4"/>
    <line x1="50" y1="210" x2="400" y2="210"/>
    <path d="M 62 18 C 78 150, 100 182, 125 182 S 210 95, 395 72" stroke-width="2.5"/>
    <line x1="125" y1="70" x2="125" y2="182" stroke-dasharray="2 3"/>
    <line x1="125" y1="182" x2="125" y2="210" stroke-dasharray="2 3"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="8" y="20">E</text>
    <text x="8" y="74">0</text>
    <text x="360" y="226">distanza</text>
    <text x="108" y="226">74 pm</text>
    <text x="132" y="135">436 kJ/mol</text>
    <text x="250" y="62">atomi lontani</text>
    <text x="72" y="40">repulsione</text>
    <text x="150" y="196">minimo: molecola H₂</text>
  </g>
</svg>
<figcaption>Energia potenziale di due atomi di idrogeno in funzione della distanza fra i nuclei.</figcaption>
</figure>

| Zona della curva | Che cosa succede |
| --- | --- |
| Atomi lontani | Nessuna interazione: l'energia è quella dei due atomi separati, presa come zero. |
| Avvicinamento | L'elettrone di ciascun atomo è attratto anche dal nucleo dell'altro. L'energia scende fino a un minimo, alla **distanza di equilibrio**: per H₂ 74 pm, la **lunghezza di legame**. |
| Distanze ancora minori | Prevale la repulsione elettrostatica fra i due nuclei, entrambi positivi. L'energia risale bruscamente. |

La profondità del minimo è l'**energia di legame**: quella che si libera quando il legame si forma e che bisogna fornire per romperlo. Per H₂ vale 436 kJ/mol.

### 1.1 I tre tipi di legame

| Legame | Meccanismo | Dove si trova |
| --- | --- | --- |
| Ionico | Trasferimento completo di uno o più elettroni, poi attrazione elettrostatica fra ioni di segno opposto. | Nei solidi ionici, cioè nei sali. |
| Covalente | Messa in comune di una o più coppie di elettroni. | Nelle molecole. |
| Metallico | Elettroni delocalizzati, condivisi da tutto il reticolo. | Nei metalli: vedi [Legame metallico e solidi](../chimica/14-legame-metallico-e-solidi.md). |

---

## 2. Il legame ionico

Il legame ionico si forma fra elementi lontani nella tavola periodica: da una parte un **metallo**, con bassa energia di ionizzazione, che cede elettroni e diventa catione; dall'altra un **non metallo**, con affinità elettronica molto negativa, che li acquista e diventa anione.

### 2.1 Il bilancio energetico del cloruro di sodio

Si possono immaginare tre tappe, partendo da atomi gassosi di sodio e cloro. Sono tappe ipotetiche, che servono solo a fare il conto.

| Tappa | Processo | Energia (kJ/mol) |
| --- | --- | --- |
| 1. Ionizzazione del sodio | Na(g) → Na⁺(g) + e⁻ | +496 |
| 2. Cattura dell'elettrone da parte del cloro | Cl(g) + e⁻ → Cl⁻(g) | −349 |
| Somma: formazione di una coppia di ioni gassosi | Na(g) + Cl(g) → Na⁺(g) + Cl⁻(g) | **+147** |
| 3. Aggregazione degli ioni nel cristallo | Na⁺(g) + Cl⁻(g) → NaCl(s) | −788 |
| Totale | Na(g) + Cl(g) → NaCl(s) | **−641** |

Le prime due tappe, da sole, costano energia: cedere un elettrone costa più di quanto renda acquistarlo. Quello che rende conveniente il processo è la terza tappa, l'attrazione fra gli ioni nel solido. Ne seguono due conclusioni:

- la voce di costo più grande è l'energia di ionizzazione, ed è per questo che i legami ionici si formano quasi solo con i **metalli**, che l'hanno bassa;
- il guadagno viene soprattutto dall'**energia reticolare**.

### 2.2 L'energia reticolare

Un solido ionico non è fatto di coppie di ioni isolate. L'attrazione elettrostatica agisce in tutte le direzioni, e nel cristallo ogni ione è circondato da ioni di carica opposta: da questa disposizione tridimensionale deriva un enorme guadagno di stabilità.

!!! tip "Da ricordare: la definizione"
    L'**energia reticolare** (o entalpia reticolare, $\Delta H_L$) è l'energia necessaria per separare completamente una mole di solido ionico nei suoi ioni gassosi:

    NaCl(s) → Na⁺(g) + Cl⁻(g)  $\Delta H_L = +788$ kJ/mol

    È sempre positiva: separare gli ioni costa energia. Il processo inverso, gli ioni che si aggregano nel cristallo, è quindi fortemente esotermico.

L'energia reticolare dipende dall'energia di interazione fra due cariche, data dalla legge di Coulomb:

$$
E_\text{el} = k\,\frac{Q_1\,Q_2}{d} \qquad k = 8{,}99 \times 10^{9}\ \text{J·m/C}^2
$$

dove $Q_1$ e $Q_2$ sono le cariche in coulomb e $d$ la distanza fra i loro centri. Quindi l'energia reticolare **aumenta con la carica degli ioni** e **aumenta al diminuire dei loro raggi**. La distanza di equilibrio fra catione e anione nel cristallo è anche quella da cui si ricavano i raggi ionici.

| Composto | Cariche | $\Delta H_L$ (kJ/mol) |
| --- | --- | --- |
| LiCl | +1 / −1 | 853 |
| NaCl | +1 / −1 | 788 |
| KCl | +1 / −1 | 715 |
| RbCl | +1 / −1 | 689 |
| CsCl | +1 / −1 | 659 |
| LiF | +1 / −1 | 1046 |
| NaF | +1 / −1 | 929 |
| MgCl₂ | +2 / −1 | 2528 |
| CaO | +2 / −2 | 3461 |
| MgO | +2 / −2 | 3850 |

!!! tip "Da ricordare: conta di più la carica"
    Le dimensioni degli ioni variano relativamente poco; la carica invece moltiplica l'attrazione. Lungo i cloruri alcalini, tutti +1/−1, l'energia reticolare cala solo un po' man mano che il catione si ingrandisce. MgO, con ioni +2/−2, ha un'energia reticolare quasi cinque volte quella di NaCl.

### 2.3 Il ciclo di Born-Haber

L'energia reticolare non si misura direttamente. La si ricava con il **ciclo di Born-Haber**: si va dagli elementi al solido ionico per due strade diverse, una diretta (la formazione del composto, misurabile) e una a tappe, passando per atomi e ioni gassosi. Poiché l'entalpia è una funzione di stato (vedi [Termodinamica chimica](../chimica/22-termodinamica-chimica.md)), le due strade danno lo stesso risultato, e l'unica incognita si ricava per differenza.

```mermaid
flowchart TD
    A["K(s) + ½ Cl₂(g)"] -->|"sublimazione di K: +89"| B["K(g) + ½ Cl₂(g)"]
    B -->|"½ energia di legame di Cl₂: +122"| C["K(g) + Cl(g)"]
    C -->|"ionizzazione di K: +419"| D["K⁺(g) + e⁻ + Cl(g)"]
    D -->|"cattura elettronica di Cl: −349"| E["K⁺(g) + Cl⁻(g)"]
    E -->|"−ΔH<sub>L</sub>"| F["KCl(s)"]
    A -->|"formazione, misurata: −437"| F
```

### Esempio svolto

**Testo.** Con i dati dello schema (kJ/mol), calcola l'energia reticolare del cloruro di potassio.

**Svolgimento.**

1. Le due strade da K(s) + ½ Cl₂(g) a KCl(s) devono dare la stessa variazione di entalpia:

    $$
    89 + 122 + 419 - 349 - \Delta H_L = -437
    $$

2. $281 - \Delta H_L = -437$, quindi $\Delta H_L = 281 + 437 = 718$ kJ/mol.

**Risultato.** $\Delta H_L \approx 718$ kJ/mol, in accordo con il valore della tabella (715): le tabelle differiscono di qualche kJ/mol a seconda dei dati di partenza.

!!! note "Il segno della cattura elettronica"
    Nel ciclo l'acquisto dell'elettrone da parte del cloro compare con segno negativo, −349 kJ/mol, perché libera energia: è l'affinità elettronica con la convenzione termodinamica (vedi [Proprietà periodiche](../chimica/08-proprieta-periodiche.md#6-laffinita-elettronica)). Alcuni testi la chiamano **entalpia di cattura elettronica** proprio per distinguerla dall'affinità elettronica con il segno rovesciato.

---

## 3. Quali ioni si formano, e quali no

I metalli alcalini e alcalino-terrosi perdono elettroni fino a raggiungere la configurazione del gas nobile che li precede; i non metalli ne acquistano fino a raggiungere quella del gas nobile che li segue. Uno ione si forma se il guadagno di energia reticolare compensa il costo della sua formazione.

| Specie | Configurazione | Si forma? |
| --- | --- | --- |
| Na | [Ne] 3s¹ | |
| Na⁺ | [Ne] | sì: configurazione del gas nobile |
| Na²⁺ | 1s² 2s² 2p⁵ | no: bisognerebbe strappare un elettrone al guscio interno, e l'energia reticolare in più non compensa |
| Cl | [Ne] 3s² 3p⁵ | |
| Cl⁻ | [Ne] 3s² 3p⁶ = [Ar] | sì: configurazione del gas nobile |
| Cl²⁻ | | no: il secondo elettrone dovrebbe entrare nel guscio successivo |

!!! tip "Da ricordare: il principio generale per i blocchi s e p"
    Il bilancio fra energia di ionizzazione e affinità elettronica non basta da solo: bisogna considerare anche l'energia reticolare. Ma l'energia reticolare **non compensa mai** l'intaccamento di un guscio completo, né per togliere un elettrone interno, né per aggiungerne uno in un guscio nuovo.

### 3.1 I gas nobili

| Elemento | Configurazione |
| --- | --- |
| Elio | 1s² |
| Neon | [He] 2s² 2p⁶ |
| Argon | [Ne] 3s² 3p⁶ |
| Kripton | [Ar] 3d¹⁰ 4s² 4p⁶ |
| Xenon | [Kr] 4d¹⁰ 5s² 5p⁶ |

Hanno il guscio esterno completo (l'**ottetto**, per l'elio il doppietto) e quindi una reattività bassissima, ma non sono del tutto inerti. Perché un gas nobile formi un composto deve cedere, almeno in parte, qualche elettrone, e gli elettroni meno trattenuti sono quelli dei gas nobili più pesanti, che hanno energia di ionizzazione più bassa. Lo xenon, con gli elettroni esterni nel guscio $n = 5$, è infatti il gas nobile con più composti noti. Il primo fu preparato da Neil Bartlett nel 1962; oggi si conoscono fra gli altri XeF₂, XeF₄, XeF₆ e XeO₃, tutti con fluoro o ossigeno, gli elementi che attraggono gli elettroni con più forza.

---

## 4. Le proprietà dei solidi ionici

Il cloruro di sodio e il cloruro di cesio sono esempi tipici di solidi ionici. Ne è un altro esempio, meno ovvio, la parte minerale delle ossa e dei denti.

### 4.1 Duri ma fragili

Un cristallo ionico è duro, ma se lo si colpisce si spezza invece di deformarsi. Basta che un piano di ioni scorra di una posizione rispetto a quello sottostante perché si trovino affacciati ioni con la stessa carica: le repulsioni prendono il sopravvento e il cristallo si rompe lungo quel piano.

| Prima dello scorrimento | Dopo lo scorrimento di un piano |
| --- | --- |
| `+ − + − + −` | `+ − + − + −` |
| `− + − + − +` | `+ − + − + −` ← cariche uguali affacciate |

In un metallo, invece, gli elettroni delocalizzati continuano a tenere insieme il reticolo anche dopo lo scorrimento, e il metallo si deforma senza rompersi.

!!! info "Approfondimento: le ossa"
    La parte minerale delle ossa è un solido ionico, l'idrossiapatite, Ca₁₀(PO₄)₆(OH)₂ (si trova anche scritta Ca₅(PO₄)₃(OH): la prima formula descrive la cella elementare, la seconda è la formula minima). È ciò che rende le ossa dure e capaci di sostenere il corpo. Non si spezzano come un cristallo di sale grazie alla componente organica, il collagene, che fa da matrice flessibile: un materiale composito, come il cemento armato.

### 4.2 Alte temperature di fusione

Per fondere un solido ionico bisogna vincere l'attrazione elettrostatica fra gli ioni, che è forte: servono temperature alte. NaCl fonde a 801 °C, MgO, con ioni di carica doppia, a circa 2850 °C.

### 4.3 Conducono solo fusi o in soluzione

Allo stato solido i composti ionici sono isolanti: gli ioni sono bloccati nel reticolo. Fusi o disciolti in acqua diventano conduttori, perché cationi e anioni sono liberi di muoversi, ciascuno con la sua carica.

!!! tip "Da ricordare: le due ragioni per cui un materiale conduce"
    - **Elettroni liberi di muoversi**: i metalli.
    - **Ioni liberi di muoversi**: i composti ionici fusi o in soluzione.

---

## 5. Il legame covalente polare

Nel legame covalente gli atomi raggiungono l'ottetto mettendo in comune elettroni (vedi [Strutture di Lewis](../chimica/10-strutture-di-lewis.md)). L'attrazione dei due nuclei sugli elettroni condivisi addensa la carica negativa fra i nuclei. Se i due atomi sono uguali, come in H₂ o Cl₂, la condivisione è simmetrica: è un legame **covalente puro** (o apolare).

Se gli atomi sono diversi, il più elettronegativo attira di più gli elettroni di legame. Nel fluoruro di idrogeno gli elettroni passano più tempo vicino al fluoro:

$$
\overset{\delta+}{\text{H}}\!-\!\overset{\delta-}{\text{F}}
$$

Sull'idrogeno resta una **carica parziale positiva** δ+, sul fluoro una **carica parziale negativa** δ−. La molecola è un dipolo e il legame è **covalente polare**.

### 5.1 Dal covalente puro allo ionico

Non c'è un confine netto fra legame covalente e ionico: il carattere ionico cresce con continuità al crescere della differenza di elettronegatività $\Delta\chi$.

| Legame | $\Delta\chi$ (Pauling) | Tipo |
| --- | --- | --- |
| F–F | 4,0 − 4,0 = 0 | covalente puro |
| C–O | 3,4 − 2,6 = 0,8 | covalente polare |
| H–F | 4,0 − 2,2 = 1,8 | covalente polare, molto |
| Li–F | 4,0 − 1,0 = 3,0 | ionico |

!!! tip "Da ricordare: la regola pratica"
    Con $\Delta\chi$ intorno a 2 o più il legame si tratta come **ionico**; con $\Delta\chi$ piccolo ma diverso da zero come **covalente polare**; con $\Delta\chi = 0$ come **covalente puro**. La soglia esatta è una convenzione: testi diversi usano 1,7, 1,9 o 2, e nella zona intermedia il legame ha carattere misto.

### 5.2 Anche il legame ionico è un po' covalente

Nessun legame è ionico al 100%. Un catione piccolo e molto carico attira la nuvola elettronica di un anione vicino e la deforma: la nuvola si sposta verso il catione, e una parte degli elettroni risulta di fatto condivisa. Il carattere covalente di un composto ionico è tanto maggiore quanto più il catione è **piccolo e carico** (alto **potere polarizzante**) e l'anione è **grande** (molto **polarizzabile**). Per questo, per esempio, LiI ha un carattere covalente molto più marcato di CsF.

---

## 6. Il momento di dipolo

Un **dipolo elettrico** è un sistema neutro formato da due cariche opposte, $+q$ e $-q$, a distanza $d$. Il suo **momento di dipolo** è

$$
\mu = |q| \cdot d
$$

Nel Sistema Internazionale si misura in coulomb per metro (C·m); per le molecole si usa il **debye**: 1 D = 3,34 × 10⁻³⁰ C·m.

Il momento di dipolo è una grandezza **vettoriale**: a ogni legame polare si associa un vettore, e per sapere se un'intera molecola è polare bisogna sommarli tenendo conto della direzione. In chimica la freccia si disegna dal polo positivo al negativo, con una crocetta sulla coda (+→); in fisica si usa spesso il verso opposto.

Il momento di dipolo si verifica sperimentalmente mettendo la sostanza in un campo elettrico, per esempio fra le armature di un condensatore: le molecole polari si orientano con l'estremità positiva verso l'armatura negativa e viceversa, e l'allineamento modifica in modo misurabile la capacità del condensatore.

### 6.1 Gli acidi alogenidrici

Da HF a HI si ha una serie di molecole biatomiche simili, tutte polari. Scendendo nel gruppo degli alogeni la differenza di elettronegatività con l'idrogeno diminuisce, e con essa il momento di dipolo.

| Molecola | $\Delta\chi$ | $\mu$ (D) | Lunghezza di legame (pm) |
| --- | --- | --- | --- |
| HF | 1,8 | 1,82 | 92 |
| HCl | 1,0 | 1,08 | 127 |
| HBr | 0,8 | 0,82 | 141 |
| HI | 0,5 | 0,44 | 161 |

La lunghezza di legame aumenta, ma le cariche parziali calano molto di più: il momento di dipolo **diminuisce da HF a HI**.

### Esempio svolto

**Testo.** Il legame H–Cl è lungo 127 pm e il momento di dipolo di HCl è 1,08 D. Che percentuale di carattere ionico ha il legame?

**Svolgimento.**

1. Se il legame fosse ionico al 100%, le cariche sarebbero $\pm e$: $\mu_\text{ionico} = 1{,}602 \times 10^{-19} \times 127 \times 10^{-12} = 2{,}03 \times 10^{-29}$ C·m.
2. In debye: $2{,}03 \times 10^{-29} / 3{,}34 \times 10^{-30} = 6{,}09$ D.
3. Carattere ionico: $1{,}08 / 6{,}09 = 0{,}18$.

**Risultato.** Circa 18%: HCl è un legame covalente polare, ben lontano dall'essere ionico.

Per una molecola biatomica la differenza di elettronegatività basta a dire se è polare. Per una molecola con più atomi no: i momenti dei singoli legami si sommano come vettori, e conta la geometria. CO₂ ha due legami polari ma è apolare, perché i due dipoli sono opposti e si annullano. È l'argomento di [Geometria e ibridazione](../chimica/11-geometria-e-ibridazione.md).

---

## Esercizi

### Legame ionico

1. Quale ha energia reticolare maggiore, NaCl o MgO? Perché?

    ??? question "Soluzione"
        MgO: le cariche sono +2/−2 invece di +1/−1, e la carica pesa più del raggio.

2. Perché non esiste NaCl₂?

    ??? question "Soluzione"
        Richiederebbe Na²⁺, cioè strappare un elettrone al guscio interno 2p: l'energia reticolare in più non compensa il costo.

3. Perché un cristallo di sale si spezza se colpito, mentre il rame si deforma?

    ??? question "Soluzione"
        Nel cristallo ionico lo scorrimento di un piano affianca cariche uguali, che si respingono. Nel metallo gli elettroni delocalizzati tengono insieme il reticolo anche dopo lo scorrimento.

4. Calcola l'energia reticolare del fluoruro di sodio con questi dati (kJ/mol): sublimazione di Na +107; metà dell'energia di legame di F₂ +79; ionizzazione di Na +496; cattura elettronica di F −328; formazione di NaF(s) −576.

    ??? question "Soluzione"
        $107 + 79 + 496 - 328 - \Delta H_L = -576$, quindi $354 - \Delta H_L = -576$ e $\Delta H_L = 930$ kJ/mol.

5. Ordina per energia reticolare crescente: KF, CaO, KBr, NaF.

    ??? question "Soluzione"
        KBr < KF < NaF < CaO. Le prime tre hanno cariche +1/−1 e si ordinano per dimensione (Br⁻ più grande di F⁻, K⁺ più grande di Na⁺); CaO, con cariche +2/−2, è di gran lunga la più alta.

6. Un composto ionico conduce la corrente allo stato solido? E fuso?

    ??? question "Soluzione"
        Solido no, perché gli ioni sono bloccati nel reticolo. Fuso sì, perché gli ioni sono liberi di muoversi.

### Polarità

1. Ordina per momento di dipolo crescente: HCl, HF, HBr.

    ??? question "Soluzione"
        HBr < HCl < HF.

2. Cl₂ ha momento di dipolo? E ClF?

    ??? question "Soluzione"
        Cl₂ no, gli atomi sono uguali. ClF sì, perché il fluoro è più elettronegativo del cloro.

3. Converti in C·m il momento di dipolo di HF.

    ??? question "Soluzione"
        $1{,}82 \times 3{,}34 \times 10^{-30} = 6{,}08 \times 10^{-30}$ C·m.

4. Usando i valori di elettronegatività di Pauling, classifica come covalente puro, covalente polare o ionico: KBr, N–H, O₂, CaF₂.

    ??? question "Soluzione"
        KBr: 3,0 − 0,8 = 2,2, ionico. N–H: 3,0 − 2,2 = 0,8, covalente polare. O₂: 0, covalente puro. CaF₂: 4,0 − 1,0 = 3,0, ionico.

5. Il legame H–F è lungo 92 pm e il momento di dipolo di HF è 1,82 D. Calcola la percentuale di carattere ionico e confrontala con quella di HCl.

    ??? question "Soluzione"
        $\mu_\text{ionico} = 1{,}602 \times 10^{-19} \times 92 \times 10^{-12} = 1{,}47 \times 10^{-29}$ C·m = 4,41 D. Carattere ionico $1{,}82 / 4{,}41 \approx 41\%$, più del doppio di HCl (18%), coerente con la maggiore differenza di elettronegatività.

---

!!! note "Vedi anche"
    - [Proprietà periodiche](../chimica/08-proprieta-periodiche.md) — energia di ionizzazione, affinità elettronica ed elettronegatività.
    - [Strutture di Lewis](../chimica/10-strutture-di-lewis.md) — come si rappresentano i legami covalenti.
    - [Geometria e ibridazione](../chimica/11-geometria-e-ibridazione.md) — quando una molecola con legami polari è polare.
    - [Legame metallico e solidi](../chimica/14-legame-metallico-e-solidi.md) — il terzo tipo di legame.
