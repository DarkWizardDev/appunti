# Proprietà periodiche

Gli elementi sono ordinati per numero atomico, e la tavola periodica ha la forma che ha perché alcune proprietà variano in modo **periodico**: si ripetono, con lo stesso andamento, a ogni periodo. Le proprietà fondamentali sono quattro: le dimensioni di atomi e ioni, l'energia di ionizzazione, l'affinità elettronica e l'elettronegatività. Tutte si spiegano con lo stesso concetto, la carica nucleare effettiva, e conviene ricostruirne gli andamenti ragionando invece di impararli a memoria.

!!! note "Prerequisiti"
    - [Configurazione elettronica](../chimica/07-configurazione-elettronica.md): guscio di valenza, effetto di penetrazione, regola di Hund.
    - [Nomenclatura](../chimica/01-nomenclatura.md): la struttura della tavola periodica (gruppi, periodi, blocchi).

---

## 1. Le quattro proprietà

| Proprietà | Che cosa misura |
| --- | --- |
| Raggio atomico e ionico | Le dimensioni di atomi e ioni. |
| Energia di ionizzazione | L'energia necessaria per strappare un elettrone a un atomo. |
| Affinità elettronica | L'energia in gioco quando un atomo acquista un elettrone. |
| Elettronegatività | La tendenza di un atomo legato ad attrarre a sé gli elettroni di legame. |

---

## 2. La carica nucleare effettiva

Un elettrone esterno risente di due effetti opposti: l'attrazione del nucleo, con carica $+Z$, e la repulsione degli elettroni interni, che si frappongono fra lui e il nucleo. Il bilancio è la **carica nucleare effettiva**:

$$
Z_\text{eff} = Z - S
$$

dove $S$ è la **costante di schermo**. La differenza fra $Z$ e $Z_\text{eff}$ è l'**effetto schermo**. Una prima stima, grossolana, si ottiene ponendo $S$ uguale al numero di elettroni interni.

### Esempio svolto

**Testo.** Stima la carica nucleare effettiva sull'elettrone esterno del sodio e del magnesio.

**Svolgimento.**

1. Na: Z = 11, [Ne] 3s¹. Sotto l'elettrone 3s ci sono 10 elettroni (1s² 2s² 2p⁶): $Z_\text{eff} \approx 11 - 10 = 1$.
2. Mg: Z = 12, [Ne] 3s². Gli elettroni interni sono ancora 10: $Z_\text{eff} \approx 12 - 10 = 2$.

**Risultato.** Passando da Na a Mg la carica nucleare effettiva sull'elettrone esterno aumenta. Il numero in sé conta poco: conta il ragionamento.

!!! warning "Attenzione: è solo una stima"
    Il conto «Z meno elettroni interni» suppone una schermatura perfetta, che non esiste mai. Con metodi più raffinati il valore per il sodio risulta circa 2,5, e anche gli elettroni dello stesso guscio schermano un po'. La stima serve a capire il meccanismo e a fare confronti, non a produrre numeri da usare nei calcoli.

Non tutti gli elettroni interni schermano allo stesso modo. Schermano meglio gli **elettroni s**, che per l'effetto di penetrazione stanno mediamente più vicini al nucleo: gli 1s, vicinissimi al nucleo, schermano molto efficacemente gli elettroni di valenza. Per lo stesso motivo un elettrone 2s risente di un'attrazione maggiore di un 2p.

---

## 3. Il raggio atomico

### 3.1 Dove finisce un atomo?

Nel modello di Bohr la domanda avrebbe una risposta immediata: il raggio dell'atomo è quello dell'orbita. Con gli orbitali, invece, non c'è un confine netto: la probabilità di trovare l'elettrone cala allontanandosi dal nucleo ma non si annulla mai. A rigore l'elettrone smette di appartenere all'atomo solo quando lo si porta a $n = \infty$, cioè quando lo si ionizza.

Il raggio va quindi definito in modo **operativo**: non come «dove finisce l'atomo», ma attraverso qualcosa di misurabile. Ciò che si misura sono le **distanze fra i nuclei**.

### 3.2 I tre raggi

| Raggio | Definizione | Dove si usa |
| --- | --- | --- |
| Di van der Waals | Metà della distanza minima a cui si avvicinano due atomi **non legati**, quando le loro nuvole elettroniche cominciano a respingersi. | Gas nobili, contatti fra molecole diverse. |
| Covalente | Metà della distanza fra i nuclei di due atomi **uguali legati** da un legame covalente. | Non metalli nelle molecole. |
| Ionico | La distanza fra catione e anione in un cristallo, ripartita fra i due ioni. | Composti ionici. |

Il raggio covalente è sempre minore di quello di van der Waals, perché due atomi legati si compenetrano. Nella molecola H₂ i due elettroni sono attratti da entrambi i nuclei, la configurazione è più stabile e i nuclei si avvicinano finché non prevale la repulsione fra loro: la distanza è 74 pm, quindi il raggio covalente dell'idrogeno è 37 pm.

Nel caso ionico serve un raggio a parte perché c'è stato un trasferimento di elettroni: catione e anione non hanno le stesse dimensioni, a differenza dei due atomi di H₂.

### 3.3 Gli andamenti

**Lungo un periodo, da sinistra a destra, il raggio diminuisce.** Una casella a destra c'è un protone in più nel nucleo e un elettrone in più. Ma l'elettrone aggiunto va nello stesso guscio, non in uno più interno, quindi non aggiunge schermatura per gli altri elettroni esterni. Il bilancio è a favore dell'attrazione: $Z_\text{eff}$ aumenta e il guscio viene tirato verso l'interno. In una frase: a parità di guscio, più protoni ci sono, più l'atomo è piccolo.

**Lungo un gruppo, dall'alto in basso, il raggio aumenta.** Scendendo di un periodo $n$ cresce di uno: il guscio di valenza è un livello più esterno, l'elettrone è mediamente più lontano dal nucleo e trattenuto con meno forza.

**Nei metalli di transizione il raggio varia poco.** Lungo una serie di transizione l'elettrone aggiunto va nel sottolivello (n − 1)d, interno, e scherma gli elettroni ns esterni compensando in buona parte l'aumento di carica nucleare. Le dimensioni dei metalli di transizione sono quindi abbastanza simili fra loro.

!!! tip "Da ricordare: due domande per qualunque confronto"
    1. **L'elettrone in più finisce nel guscio esterno o in un sottolivello interno?** Esterno (blocchi s e p): schermatura invariata, il raggio cala lungo il periodo. Interno (blocco d): schermatura che aumenta, raggio quasi costante.
    2. **Sto cambiando periodo?** Se sì, cambia $n$ e il raggio aumenta.

L'aumento di raggio scendendo lungo un gruppo è forte nei primi periodi e si attenua in quelli più bassi. Il motivo è che, dal quarto periodo in poi, sotto il guscio esterno ci sono sottolivelli d (e dal sesto anche f) pieni, i cui elettroni schermano poco: la carica effettiva sugli elettroni esterni è più alta del previsto e compensa in parte l'aumento di $n$. È la cosiddetta **contrazione** dei blocchi d e f: l'afnio, per esempio, ha quasi le stesse dimensioni dello zirconio che gli sta sopra.

---

## 4. Il raggio ionico

### 4.1 Cationi e anioni

| Ione | Rispetto all'atomo | Perché |
| --- | --- | --- |
| Catione | **Più piccolo** | Ci sono più protoni che elettroni, quindi ciascun elettrone rimasto è attratto di più. Spesso, inoltre, il catione ha perso tutto il guscio esterno, e i suoi elettroni più esterni stanno in un guscio con $n$ minore. |
| Anione | **Più grande** | Gli elettroni aggiunti aumentano la repulsione fra elettroni, mentre la carica del nucleo resta la stessa. |

Gli anioni si formano dai non metalli, che acquistano uno, due o tre elettroni: −1 gli alogeni, −2 il gruppo 16, −3 il gruppo 15.

**Lungo un gruppo** il raggio ionico aumenta, come quello atomico: anche dopo aver perso elettroni, gli elettroni più esterni del catione stanno in un guscio con $n$ via via maggiore. **Lungo un periodo** diminuisce, per le stesse ragioni di carica effettiva.

!!! warning "Attenzione: il salto fra cationi e anioni"
    L'andamento decrescente lungo il periodo vale per i cationi finché si resta a sinistra della linea a gradini che separa metalli e non metalli. Attraversata la linea il raggio fa un salto in su, perché si passa agli anioni, molto più grandi; poi lo stesso andamento decrescente riprende fra gli anioni. Per ordinare atomi e ioni bisogna quindi considerare insieme la posizione in tavola e il tipo di specie.

### 4.2 L'effetto della carica

A parità di elemento, **più alta è la carica positiva, più piccolo è il catione**: Ti⁴⁺ è più piccolo di Ti²⁺, Fe³⁺ più piccolo di Fe²⁺. Ogni elettrone tolto lascia gli altri sotto l'azione della stessa carica nucleare.

### 4.3 Le serie isoelettroniche

Una **serie isoelettronica** è un insieme di specie con lo stesso numero di elettroni, e quindi la stessa configurazione. Per esempio, con 10 elettroni e la configurazione del neon:

| Specie | Protoni | Elettroni | Raggio ionico |
| --- | --- | --- | --- |
| O²⁻ | 8 | 10 | 1,26 Å |
| F⁻ | 9 | 10 | 1,19 Å |
| Na⁺ | 11 | 10 | 1,16 Å |
| Mg²⁺ | 12 | 10 | 0,86 Å |
| Al³⁺ | 13 | 10 | 0,68 Å |

Gli elettroni sono gli stessi; cambia solo il numero di protoni. Più carica nucleare a parità di elettroni significa elettroni attratti più forte: **lungo una serie isoelettronica il raggio diminuisce al crescere di Z**. Allo stesso modo, fra anioni isoelettronici, più cariche negative vogliono dire uno ione più grande: N³⁻ > O²⁻ > F⁻.

!!! info "Approfondimento: perché tabelle diverse danno raggi diversi"
    I raggi ionici non si misurano direttamente: si misura la distanza fra i nuclei di catione e anione, e la si ripartisce fra i due secondo una convenzione. Tabelle costruite con convenzioni diverse riportano valori diversi per lo stesso ione (per O²⁻ si trovano per esempio 1,26 Å e 1,40 Å). L'**ordine** però è lo stesso in tutte, ed è quello che conta nei confronti.

### Esempio svolto

**Testo.** Ordina per raggio crescente Na, Na⁺, Mg²⁺, Al³⁺; poi confronta Cl, Cl⁻ e K⁺.

**Svolgimento.**

1. Na⁺, Mg²⁺ e Al³⁺ sono isoelettronici (10 elettroni): il raggio cala al crescere di Z, quindi Al³⁺ < Mg²⁺ < Na⁺.
2. Na è più grande di Na⁺: ha ancora il guscio 3, che il catione ha perso.
3. Cl⁻ e K⁺ sono isoelettronici (18 elettroni): K⁺ ha due protoni in più ed è più piccolo.
4. Cl⁻ è più grande di Cl: un elettrone in più a parità di protoni.

**Risultato.** Al³⁺ < Mg²⁺ < Na⁺ < Na; K⁺ < Cl⁻ e Cl < Cl⁻. Per confrontare direttamente un atomo neutro con uno ione di un altro elemento, come Cl e K⁺, il ragionamento qualitativo non basta: servono i valori numerici.

### 4.4 Un'applicazione: il vetro temprato chimicamente

Le dimensioni degli ioni hanno conseguenze molto concrete. Il vetro comune contiene ioni sodio. Se lo si immerge in un bagno di nitrato di potassio fuso, intorno ai 400 °C, una parte degli ioni Na⁺ della superficie viene sostituita da ioni K⁺: è uno **scambio ionico**. K⁺ è più grande di Na⁺, perché sta un periodo più in basso; infilato nel posto lasciato dal sodio, mette in **compressione** lo strato superficiale. Una crepa, per propagarsi, deve prima vincere quella compressione, e il vetro diventa molto più resistente. È il trattamento usato per gli schermi di molti telefoni.

!!! warning "Attenzione"
    È un trattamento **chimico** di scambio ionico, non termico. La tempra termica tradizionale ottiene un effetto simile raffreddando bruscamente la superficie del vetro caldo.

---

## 5. L'energia di ionizzazione

!!! tip "Da ricordare: la definizione"
    L'**energia di ionizzazione** è l'energia minima necessaria per strappare l'elettrone più debolmente legato a un atomo isolato, cioè allo stato gassoso, portandolo a distanza infinita ($n = \infty$).

    - Prima ionizzazione, $I_1$: X(g) → X⁺(g) + e⁻
    - Seconda ionizzazione, $I_2$: X⁺(g) → X²⁺(g) + e⁻

Si misura in kJ/mol ed è sempre positiva: per strappare un elettrone bisogna fornire energia. Vale sempre $I_1 < I_2 < I_3 < \dots$, perché ogni elettrone successivo va strappato a uno ione sempre più positivo, che lo trattiene di più.

### 5.1 Gli andamenti

Seguono lo stesso ragionamento del raggio, rovesciato: un elettrone vicino al nucleo e sotto una forte carica effettiva è difficile da strappare.

- **Lungo un gruppo** l'energia di ionizzazione **aumenta dal basso verso l'alto**: in alto gli elettroni esterni sono più vicini al nucleo.
- **Lungo un periodo** **aumenta da sinistra a destra**: il guscio è lo stesso, ma $Z_\text{eff}$ cresce.
- I valori più alti di ogni periodo sono quelli dei **gas nobili**, i più bassi quelli dei **metalli alcalini**.

| Periodo | Prima energia di ionizzazione (kJ/mol) |
| --- | --- |
| 1 | H 1312 · He 2372 |
| 2 | Li 520 · Be 899 · B 801 · C 1086 · N 1402 · O 1314 · F 1681 · Ne 2081 |
| 3 | Na 496 · Mg 738 · Al 578 · Si 786 · P 1012 · S 1000 · Cl 1251 · Ar 1521 |
| 4 (inizio) | K 419 · Ca 590 |

Leggendo i valori di seguito si vede la periodicità: un picco su ogni gas nobile, un crollo sul metallo alcalino successivo, e in ogni periodo due piccole «rientranze», fra Be e B e fra N e O (nel terzo periodo fra Mg e Al e fra P e S).

### 5.2 Le due anomalie

**Azoto e ossigeno.** È più facile strappare un elettrone all'azoto o all'ossigeno? L'andamento generale direbbe all'azoto, che sta più a sinistra. È il contrario.

- L'azoto ha 2p³: tre elettroni, uno per orbitale (regola di Hund). Il sottolivello è semipieno e stabilizzato.
- L'ossigeno ha 2p⁴: un orbitale contiene due elettroni appaiati, che si respingono. Quell'elettrone è più facile da staccare.

Risultato: $I_1$(N) = 1402 kJ/mol > $I_1$(O) = 1314 kJ/mol. È lo stesso principio delle eccezioni di cromo e rame.

**Berillio e boro.** Il berillio ha il 2s² pieno; il boro ha l'elettrone più esterno nel 2p¹, che ha energia più alta ed è schermato dal 2s. Risultato: $I_1$(Be) = 899 kJ/mol > $I_1$(B) = 801 kJ/mol.

### 5.3 Il salto: perché non esiste Na²⁺

Le energie di ionizzazione successive di un elemento crescono gradualmente finché si tolgono elettroni del guscio di valenza. Quando si arriva a un elettrone interno, l'aumento è enorme, quasi un ordine di grandezza.

| kJ/mol | $I_1$ | $I_2$ | $I_3$ |
| --- | --- | --- | --- |
| Sodio | 496 | **4562** | 6910 |
| Magnesio | 738 | 1451 | **7733** |

Per il sodio il salto arriva alla seconda ionizzazione, perché il secondo elettrone va strappato al 2p interno; per il magnesio arriva alla terza. È la ragione numerica per cui il sodio forma solo Na⁺ e il magnesio solo Mg²⁺: togliere gli elettroni di valenza porta alla configurazione del gas nobile precedente, andare oltre significa intaccarla.

!!! tip "Da ricordare"
    Dalla posizione del salto nelle energie di ionizzazione successive si ricava il numero di elettroni di valenza, e quindi il gruppo.

!!! warning "Attenzione: prima e seconda ionizzazione danno classifiche diverse"
    Per sodio, calcio e zolfo le energie di **prima** ionizzazione sono Na 496, Ca 590, S 1000 kJ/mol: vince lo zolfo, il più a destra. Le energie di **seconda** ionizzazione sono Ca 1145, S 2252, Na 4562 kJ/mol: vince il sodio, perché il suo secondo elettrone appartiene al guscio interno. Prima di confrontare valori in una tabella, controlla sempre di quale ionizzazione si tratta.

---

## 6. L'affinità elettronica

!!! tip "Da ricordare: la definizione"
    L'**affinità elettronica** è l'energia in gioco quando un atomo neutro isolato, allo stato gassoso, acquista un elettrone:

    X(g) + e⁻ → X⁻(g)

    Per esempio Cl(g) + e⁻ → Cl⁻(g), −349 kJ/mol. Per la maggior parte degli atomi il processo libera energia: il valore è negativo.

!!! warning "Attenzione: il segno"
    Qui si usa la convenzione termodinamica: energia liberata = valore negativo, quindi per il cloro −349 kJ/mol. Molti testi e tabelle usano la convenzione opposta e definiscono l'affinità elettronica come energia liberata, positiva: per il cloro +349 kJ/mol. La grandezza è la stessa, il segno è rovesciato. Prima di usare una tabella, controlla quale convenzione segue.

L'affinità elettronica è la proprietà speculare dell'energia di ionizzazione: un guscio che perde facilmente un elettrone ha poca attrazione per un elettrone in più, uno che trattiene forte i suoi elettroni può trattenerne anche uno aggiuntivo.

- L'affinità elettronica **diventa più negativa** (si libera più energia) **dal basso verso l'alto e da sinistra verso destra**.
- I valori più negativi sono quelli degli **alogeni**: con un elettrone in più completano il sottolivello p.
- Nei **metalli di transizione** varia poco, perché l'elettrone aggiunto va negli orbitali d, il cui effetto schermante è simile da un elemento all'altro.
- **Lungo il gruppo degli alogeni** cambia poco: scendendo l'elettrone aggiunto è più lontano dal nucleo (meno attrazione), ma l'orbitale che lo ospita è più grande (meno repulsione). I due effetti quasi si compensano.

### 6.1 Quando acquistare un elettrone non conviene

| Elementi | Affinità elettronica | Perché |
| --- | --- | --- |
| Gas nobili | positiva | Il guscio è completo: l'elettrone dovrebbe entrare nel guscio successivo, a energia molto più alta. |
| Berillio, magnesio | positiva | Il sottolivello s è pieno: l'elettrone dovrebbe andare nel p vuoto (2p per Be, 3p per Mg), più alto in energia. Non cambia il guscio, ma il sottolivello. |
| Azoto | circa zero o positiva | Il 2p³ è semipieno: l'elettrone dovrebbe appaiarsi in un orbitale già occupato. In generale gli elementi con p semipieno hanno affinità meno negativa dei vicini. |

### 6.2 Fluoro e cloro

Contro l'andamento atteso, l'affinità elettronica più negativa di tutta la tavola non è quella del fluoro (−328 kJ/mol) ma quella del cloro (−349 kJ/mol). Il fluoro è così piccolo che l'elettrone aggiunto entra in un 2p già affollato, e la repulsione con gli altri elettroni riduce l'energia liberata. Nel cloro il 3p è più grande e c'è più spazio.

---

## 7. L'elettronegatività

L'**elettronegatività** $\chi$ è la tendenza di un atomo, in un legame, ad attrarre su di sé la carica elettronica di legame. L'andamento segue quello di energia di ionizzazione e affinità elettronica: chi acquista facilmente un elettrone attrae fortemente gli elettroni di legame, chi lo cede facilmente ha bassa elettronegatività. Cresce quindi **dal basso verso l'alto e da sinistra verso destra**: il fluoro è l'elemento più elettronegativo, i metalli alcalini pesanti (cesio, francio) i meno.

!!! warning "Attenzione"
    L'elettronegatività **non si misura direttamente**: si ricavano solo le **differenze** di elettronegatività fra atomi, e i valori assoluti dipendono dalla scala scelta. Per questo esistono scale diverse, costruite in modi diversi. I valori sono adimensionali.

### 7.1 La scala di Pauling

È la scala più usata, quella riportata di solito sulla tavola periodica. Linus Pauling la propose nel 1932, partendo dalle energie di legame. In un legame fra due atomi uguali il doppietto condiviso è distribuito in modo simmetrico. Fra due atomi diversi no, e il legame A–B risulta più forte della media dei legami A–A e B–B: l'energia in più, $\Delta$, misura quanto i due atomi differiscono nell'attrarre gli elettroni.

$$
|\chi_A - \chi_B| = \sqrt{\Delta} \qquad \Delta = E(\text{A–B}) - \tfrac12\left[E(\text{A–A}) + E(\text{B–B})\right]
$$

con le energie di legame espresse in elettronvolt. Fissato un valore di riferimento (4,0 per il fluoro), si ricavano tutti gli altri.

| Elemento | H | Li | C | N | O | F | Na | Mg | Cl | Br | K | Cs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\chi$ (Pauling) | 2,2 | 1,0 | 2,6 | 3,0 | 3,4 | 4,0 | 0,9 | 1,3 | 3,2 | 3,0 | 0,8 | 0,8 |

### Esempio svolto

**Testo.** Le energie di legame sono E(H–H) = 4,52 eV, E(Br–Br) = 1,97 eV, E(H–Br) = 3,79 eV. Ricava la differenza di elettronegatività fra bromo e idrogeno.

**Svolgimento.**

1. Media dei legami omonucleari: $\tfrac12(4{,}52 + 1{,}97) = 3{,}25$ eV.
2. $\Delta = 3{,}79 - 3{,}25 = 0{,}54$ eV.
3. $|\chi_\text{Br} - \chi_\text{H}| = \sqrt{0{,}54} = 0{,}73$.

**Risultato.** Circa 0,7, in buon accordo con la differenza dei valori in tabella (3,0 − 2,2 = 0,8). Il legame H–Br è più forte della media perché è polare.

### 7.2 La scala di Mulliken

Robert Mulliken propose nel 1934 una definizione più diretta: l'elettronegatività come media fra la tendenza a trattenere i propri elettroni (energia di ionizzazione) e quella ad acquistarne (affinità elettronica):

$$
\chi = \frac{EI + AE}{2}
$$

dove l'affinità elettronica $AE$ è presa come energia liberata, quindi positiva. Con la convenzione di segno usata qui (energia liberata negativa) la stessa formula si scrive $\chi = (EI - AE)/2$. I valori sono diversi da quelli di Pauling, ma le due scale sono proporzionali e danno lo stesso ordine.

A che cosa servono questi valori: a prevedere se due atomi si legano e in che modo, con un legame covalente puro, polare o ionico. È l'argomento del [capitolo sui legami](../chimica/09-legame-ionico-e-covalente.md).

---

## 8. Riepilogo degli andamenti

| Proprietà | Lungo un periodo (→) | Lungo un gruppo (↓) | Causa |
| --- | --- | --- | --- |
| Raggio atomico | diminuisce | aumenta | $Z_\text{eff}$ cresce lungo il periodo; $n$ cresce lungo il gruppo |
| Energia di ionizzazione | aumenta | diminuisce | elettroni più vicini e più attratti sono più difficili da strappare |
| Affinità elettronica | più negativa | meno negativa | stessa ragione; eccezioni con sottolivelli pieni o semipieni |
| Elettronegatività | aumenta | diminuisce | combina le due precedenti |

In sintesi: raggio piccolo, energia di ionizzazione alta, affinità elettronica molto negativa ed elettronegatività alta vanno insieme, e si trovano **in alto a destra** nella tavola (gas nobili esclusi per affinità ed elettronegatività).

---

## Esercizi

### Dimensioni

1. Chi è più grande: Na o Mg? Na o K?

    ??? question "Soluzione"
        Na > Mg: stesso periodo, $Z_\text{eff}$ maggiore nel magnesio. K > Na: $n$ maggiore.

2. Chi è più grande: Na o Na⁺? Cl o Cl⁻?

    ??? question "Soluzione"
        Na > Na⁺: il catione ha perso un guscio. Cl⁻ > Cl: l'anione ha più repulsione fra elettroni a parità di carica nucleare.

3. Perché i raggi dei metalli di transizione lungo una serie variano così poco?

    ??? question "Soluzione"
        Perché l'elettrone aggiunto va nel sottolivello d, interno, e scherma gli elettroni esterni compensando l'aumento di carica nucleare.

4. Calcola la $Z_\text{eff}$ approssimata dell'elettrone esterno del cloro (Z = 17).

    ??? question "Soluzione"
        [Ne] 3s² 3p⁵: 10 elettroni interni, quindi $Z_\text{eff} \approx 17 - 10 = 7$. Il valore reale è più basso, circa 6, perché schermano in parte anche gli elettroni dello stesso guscio.

5. Ordina per raggio crescente: Na, Na⁺, Mg²⁺, K.

    ??? question "Soluzione"
        Mg²⁺ < Na⁺ < Na < K.

6. Ordina per raggio crescente la serie isoelettronica S²⁻, Cl⁻, K⁺, Ca²⁺.

    ??? question "Soluzione"
        Ca²⁺ < K⁺ < Cl⁻ < S²⁻: tutti con 18 elettroni, il raggio cala al crescere di Z.

7. Chi è più grande, Fe²⁺ o Fe³⁺? Perché?

    ??? question "Soluzione"
        Fe²⁺: a parità di protoni ha un elettrone in più.

8. Perché il vetro trattato con ioni potassio è più resistente?

    ??? question "Soluzione"
        K⁺, più grande di Na⁺, occupa i posti del sodio e mette in compressione lo strato superficiale, che ostacola la propagazione delle crepe.

### Energia di ionizzazione e affinità elettronica

1. Ordina per energia di prima ionizzazione crescente: Na, K, Cl, Ar.

    ??? question "Soluzione"
        K < Na < Cl < Ar.

2. Le energie di ionizzazione successive di un elemento sono (kJ/mol): 578 · 1817 · 2745 · 11 577. A quale gruppo appartiene?

    ??? question "Soluzione"
        Il salto arriva al quarto elettrone: tre elettroni di valenza, gruppo 13. È l'alluminio.

3. Un elemento del quarto periodo ha energie di ionizzazione successive 590 · 1145 · 4912 kJ/mol. Di quale elemento si tratta?

    ??? question "Soluzione"
        Il salto arriva al terzo elettrone: due elettroni di valenza, gruppo 2, quarto periodo. È il calcio.

4. Fra Na, Ca e S, chi ha l'energia di seconda ionizzazione più alta? E di prima?

    ??? question "Soluzione"
        Seconda: il sodio, che deve cedere un elettrone del guscio interno. Prima: lo zolfo, il più a destra.

5. Perché l'azoto ha energia di prima ionizzazione maggiore dell'ossigeno?

    ??? question "Soluzione"
        Il 2p³ semipieno dell'azoto è stabilizzato; nell'ossigeno il quarto elettrone p è appaiato e, respinto dal compagno di orbitale, è più facile da staccare.

6. Ordina per energia di prima ionizzazione crescente: Li, Be, B. Spiega perché l'ordine non è quello della posizione.

    ??? question "Soluzione"
        Li (520) < B (801) < Be (899). Il boro ha l'elettrone esterno nel 2p, più alto in energia e schermato dal 2s pieno: si strappa più facilmente di un elettrone 2s del berillio.

7. Perché i gas nobili hanno affinità elettronica positiva?

    ??? question "Soluzione"
        L'elettrone dovrebbe entrare in un guscio con $n$ maggiore, a energia molto più alta.

8. Una tabella riporta per il fluoro un'affinità elettronica di +328 kJ/mol, un'altra −328 kJ/mol. Quale delle due è sbagliata?

    ??? question "Soluzione"
        Nessuna: usano convenzioni di segno opposte. La prima riporta l'energia liberata come positiva, la seconda segue la convenzione termodinamica (energia liberata negativa).

### Elettronegatività

1. Con la formula di Pauling: se E(H–H) = 4,52 eV, E(Cl–Cl) = 2,51 eV, E(H–Cl) = 4,47 eV, quanto vale |χ(Cl) − χ(H)|?

    ??? question "Soluzione"
        $\Delta = 4{,}47 - \tfrac12(4{,}52 + 2{,}51) = 4{,}47 - 3{,}515 = 0{,}955$ eV, quindi $\sqrt{0{,}955} \approx 0{,}98$, vicino alla differenza fra i valori tabulati (3,2 − 2,2 = 1,0).

2. Senza tabelle, ordina per elettronegatività crescente: K, N, O, Al, S.

    ??? question "Soluzione"
        K < Al < S < N < O. Il potassio è in basso a sinistra; fra i non metalli, l'ossigeno e l'azoto sono nel secondo periodo e più in alto dello zolfo.

---

!!! note "Vedi anche"
    - [Configurazione elettronica](../chimica/07-configurazione-elettronica.md) — penetrazione, schermo e sottolivelli semipieni.
    - [Legame ionico e covalente](../chimica/09-legame-ionico-e-covalente.md) — come si usano energia di ionizzazione, affinità elettronica ed elettronegatività per prevedere i legami.
