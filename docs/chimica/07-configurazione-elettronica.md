# Configurazione elettronica

La **configurazione elettronica** di un atomo dice come i suoi elettroni sono distribuiti negli orbitali. Tre regole bastano a costruirla per quasi tutti gli elementi, e la tavola periodica stessa è uno schema già pronto per leggerla. Conoscerla serve soprattutto per capire il **guscio di valenza**, cioè gli elettroni più esterni: da lì dipendono i legami, gli ioni che un elemento forma e la sua reattività.

!!! note "Prerequisiti"
    - [Orbitali e numeri quantici](../chimica/06-orbitali-e-numeri-quantici.md): i quattro numeri quantici, quanti orbitali ci sono in ogni sottolivello, la forma degli orbitali s e p.

---

## 1. Il quadro di partenza

Ogni livello $n$ contiene $n$ sottolivelli, e ogni sottolivello un numero fisso di orbitali: s uno, p tre, d cinque, f sette.

| Sottolivello | Orbitali | Elettroni al massimo |
| --- | --- | --- |
| s | 1 | 2 |
| p | 3 | 6 |
| d | 5 | 10 |
| f | 7 | 14 |

Una configurazione si scrive elencando i sottolivelli occupati, con il numero di elettroni ad esponente: l'ossigeno, con 8 elettroni, è 1s² 2s² 2p⁴. In alternativa si usa la **rappresentazione a caselle**: ogni orbitale è una casella e ogni elettrone una freccia, ↑ o ↓ secondo lo spin.

---

## 2. Le tre regole di riempimento

### 2.1 Il principio di esclusione di Pauli

!!! tip "Da ricordare"
    In un atomo non possono esistere due elettroni con tutti e quattro i numeri quantici uguali.

Un orbitale è individuato da $n$, $l$ e $m$: due elettroni nello stesso orbitale possono differire solo per $m_s$. Quindi in un orbitale ci sono **al massimo due elettroni, con spin opposti** (↑↓, detti **appaiati**). Una freccia da sola indica un elettrone **spaiato**.

### 2.2 La regola di Hund

Due o più orbitali con la stessa energia si dicono **degeneri**: i tre 2p fra loro, i cinque 3d fra loro.

!!! tip "Da ricordare: la regola di Hund"
    Quando si riempie un gruppo di orbitali degeneri, si mette prima un elettrone in ciascun orbitale, tutti con lo stesso spin; solo quando sono tutti occupati si comincia ad appaiare.

La ragione è intuitiva: due elettroni nello stesso orbitale si respingono più che se stanno in orbitali diversi. La regola si vede bene nel sottolivello 2p di carbonio, azoto e ossigeno:

| Elemento | Configurazione | 2p | Elettroni spaiati |
| --- | --- | --- | --- |
| C (Z = 6) | 1s² 2s² 2p² | [↑] [↑] [ ] | 2 |
| N (Z = 7) | 1s² 2s² 2p³ | [↑] [↑] [↑] | 3 |
| O (Z = 8) | 1s² 2s² 2p⁴ | [↑↓] [↑] [↑] | 2 |

Ne discende un corollario che tornerà spesso: un sottolivello con gli orbitali **tutti semipieni** o **tutti pieni** è particolarmente stabile. È la chiave delle eccezioni di cromo e rame (sezione 5) e della stabilità dello ione Fe³⁺ (sezione 6).

### 2.3 Il principio di Aufbau

Il nome viene dal tedesco *aufbauen*, «costruire»: si costruisce la configurazione aggiungendo un elettrone alla volta.

!!! tip "Da ricordare"
    Gli elettroni occupano per primi i sottolivelli a energia più bassa disponibili.

Il problema è sapere quale sia l'ordine delle energie, e per gli atomi con più elettroni non è semplicemente l'ordine di $n$.

---

## 3. Perché l'ordine non è quello di n

### 3.1 L'idrogeno

L'atomo di idrogeno ha un solo elettrone, ma possiede comunque tutti i livelli e i sottolivelli: sono vuoti, e l'elettrone vi salta quando viene eccitato. Con un solo elettrone l'energia dipende **solo da $n$**: 2s e 2p hanno la stessa energia, e così 3s, 3p e 3d.

### 3.2 Gli atomi con più elettroni

Quando gli elettroni sono più di uno, ciascuno risente di due effetti:

- l'**attrazione** del nucleo, positivo;
- la **repulsione** degli altri elettroni, che hanno tutti carica negativa.

Gli elettroni interni si frappongono fra il nucleo e quelli esterni e ne riducono l'attrazione: è l'**effetto schermo**. L'energia dei livelli continua a crescere con $n$, ma all'interno di un livello i sottolivelli non sono più degeneri, e fra livelli vicini compaiono delle inversioni.

### 3.3 L'effetto di penetrazione

La differenza fra i sottolivelli dipende dalla forma della loro distribuzione radiale.

- Un orbitale s, oltre al picco principale, ha piccoli picchi secondari **molto vicini al nucleo**: l'elettrone s «penetra» all'interno degli elettroni più interni, sente di più l'attrazione del nucleo e scende di energia.
- Un orbitale p ha un piano nodale che passa per il nucleo: l'elettrone p non ci arriva mai, è più schermato e ha energia più alta.
- Per d e f l'effetto è ancora minore.

A parità di $n$ la capacità di penetrare segue l'ordine **s > p > d > f**, e l'energia l'ordine opposto: ns < np < nd < nf. Quando due sottolivelli di livelli diversi hanno energie vicine, la penetrazione può invertirli: il caso più noto è il **4s, che si riempie prima del 3d**.

---

## 4. L'ordine di riempimento

L'ordine con cui si riempiono i sottolivelli è:

**1s → 2s → 2p → 3s → 3p → 4s → 3d → 4p → 5s → 4d → 5p → 6s → 4f → 5d → 6p → 7s → 5f → 6d → 7p**

### 4.1 La regola n + l

L'ordine non va imparato a memoria: lo genera una regola semplice, detta regola di Madelung (o di Klechkowski).

!!! tip "Da ricordare: la regola n + l"
    Si riempie prima il sottolivello con il valore più basso di $n + l$. A parità di $n + l$, si riempie prima quello con $n$ più basso.

| $n + l$ | Sottolivelli, nell'ordine |
| --- | --- |
| 1 | 1s |
| 2 | 2s |
| 3 | 2p, 3s |
| 4 | 3p, 4s |
| 5 | 3d, 4p, 5s |
| 6 | 4d, 5p, 6s |
| 7 | 4f, 5d, 6p, 7s |
| 8 | 5f, 6d, 7p |

Per il 4s, $n + l = 4 + 0 = 4$; per il 3d, $3 + 2 = 5$: ecco perché il 4s viene prima. Il classico schema «a diagonali», in cui si scrivono i sottolivelli in righe e si leggono lungo frecce oblique, non è altro che questa tabella disegnata in un altro modo: ogni diagonale raccoglie i sottolivelli con lo stesso $n + l$.

### 4.2 Leggere l'ordine dalla tavola periodica

Il metodo più comodo, però, è la tavola periodica stessa, che è già uno schema di riempimento.

- **Una casella a destra:** il numero atomico aumenta di 1, quindi c'è un protone in più nel nucleo e un elettrone in più, che va nel sottolivello che si sta riempiendo.
- **Una riga più in basso:** aumenta $n$, si comincia a riempire un guscio più esterno. Il numero del periodo è il valore di $n$ del guscio più esterno, da 1 a 7.
- **Il blocco** dice quale sottolivello si sta riempiendo, e la sua larghezza è esattamente la capienza di quel sottolivello.

| Blocco | Gruppi | Sottolivello che si riempie | Larghezza |
| --- | --- | --- | --- |
| s | 1-2 (più l'elio) | ns | 2 |
| p | 13-18 | np | 6 |
| d | 3-12 | (n − 1)d | 10 |
| f | lantanidi e attinidi | (n − 2)f | 14 |

Il secondo periodo lo mostra bene: litio (1s² 2s¹) e berillio (1s² 2s²) riempiono il 2s, che ha posto per due elettroni, e sono i due elementi del blocco s; dal boro (1s² 2s² 2p¹) al neon (1s² 2s² 2p⁶) si riempie il 2p, sei elementi del blocco p.

!!! tip "Da ricordare: perché la tavola è fatta così"
    Gli elementi dello stesso gruppo hanno la stessa configurazione elettronica esterna, cioè lo stesso guscio di valenza. Per questo hanno proprietà chimiche simili, ed è questa la ragione per cui la tavola periodica è organizzata in colonne.

### 4.3 La notazione condensata

Per gli elementi pesanti la configurazione completa è lunghissima. Nella **notazione condensata** si sostituisce la parte interna con il simbolo del gas nobile che precede, fra parentesi quadre, e si scrive solo quello che viene dopo:

Fe: 1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s² → **[Ar] 3d⁶ 4s²**

La parte fra parentesi è il **nocciolo** (o *core*); quello che segue contiene gli elettroni di valenza. Nelle reazioni entrano solo questi ultimi, perché gli elettroni del nocciolo sono legati troppo fortemente: il litio forma Li⁺, mai Li²⁺.

!!! info "Approfondimento: in che ordine si scrivono 3d e 4s"
    Qui i sottolivelli si scrivono in ordine di $n$, quindi 3d prima di 4s anche se il 4s si riempie prima. Alcuni testi scrivono invece nell'ordine di riempimento, [Ar] 4s² 3d⁶. Le due scritture indicano la stessa configurazione. L'ordine per $n$ ha un vantaggio: una volta occupati, gli orbitali 3d stanno effettivamente sotto il 4s in energia (vedi la sezione 6).

### Esempio svolto

**Testo.** Scrivi la configurazione del selenio (Z = 34) leggendola dalla tavola periodica, e indica quanti elettroni spaiati ha.

**Svolgimento.**

1. Il selenio è nel quarto periodo, gruppo 16. Il gas nobile che precede è l'argon (Z = 18): restano $34 - 18 = 16$ elettroni da collocare.
2. Percorrendo il quarto periodo da sinistra: blocco s, 4s² (2 elettroni); blocco d, 3d¹⁰ (10); blocco p fino alla quarta casella, 4p⁴ (4). Totale 16.
3. Configurazione: [Ar] 3d¹⁰ 4s² 4p⁴.
4. Nel 4p, per la regola di Hund: [↑↓] [↑] [↑].

**Risultato.** [Ar] 3d¹⁰ 4s² 4p⁴, con due elettroni spaiati: la stessa configurazione esterna dell'ossigeno e dello zolfo, che stanno nello stesso gruppo.

### 4.4 Stato fondamentale e stati eccitati

La configurazione prevista dalle regole è lo **stato fondamentale**, quello a energia più bassa. Ogni altra distribuzione degli elettroni è uno **stato eccitato**: per esempio 1s² 2s¹ 2p³ per il carbonio, in cui un elettrone 2s è salito nel 2p. Uno stato eccitato è instabile e torna allo stato fondamentale emettendo un fotone, come si è visto per gli [spettri atomici](../chimica/05-modelli-atomici.md).

---

## 5. Le eccezioni: cromo e rame

Applicando meccanicamente le regole, il cromo dovrebbe riempire il 4s e poi mettere quattro elettroni nel 3d. Non è così.

| Elemento | Configurazione attesa | Configurazione reale | Che cosa si guadagna |
| --- | --- | --- | --- |
| Cromo (Z = 24) | [Ar] 3d⁴ 4s² | [Ar] 3d⁵ 4s¹ | i cinque orbitali d tutti semipieni |
| Rame (Z = 29) | [Ar] 3d⁹ 4s² | [Ar] 3d¹⁰ 4s¹ | i cinque orbitali d tutti pieni |

È il corollario della regola di Hund. 3d e 4s hanno energie molto vicine, e un sottolivello d tutto semipieno o tutto pieno è abbastanza stabilizzato da rendere conveniente spostare un elettrone dal 4s al 3d. Con cinque orbitali d semipieni, gli elettroni sono distribuiti in modo simmetrico, si respingono il meno possibile e risentono tutti allo stesso modo dell'attrazione del nucleo.

La stessa eccezione si ripete per alcuni elementi che stanno sotto cromo e rame:

| Gruppo del cromo | Gruppo del rame |
| --- | --- |
| Molibdeno: [Kr] 4d⁵ 5s¹ | Argento: [Kr] 4d¹⁰ 5s¹ |
| | Oro: [Xe] 4f¹⁴ 5d¹⁰ 6s¹ |

!!! warning "Attenzione: non è una legge"
    Il ragionamento spiega questi casi, ma non va esteso a tutta la colonna. Il tungsteno, sotto il molibdeno, ha la configurazione «attesa» [Xe] 4f¹⁴ 5d⁴ 6s²: nei periodi più bassi il bilancio energetico cambia. Conviene conoscere cromo, rame, molibdeno, argento e oro come i casi che si incontrano, capendone il motivo.

---

## 6. Gli ioni dei metalli di transizione

!!! tip "Da ricordare"
    Un atomo che diventa catione perde per primi gli elettroni del guscio più esterno, cioè quelli con $n$ più alto. Per un metallo di transizione: prima gli elettroni ns, poi eventualmente quelli (n − 1)d.

Sembra un paradosso: il 4s si riempie prima del 3d, ma si svuota per primo. In realtà, una volta che il 3d è occupato, la schermatura cambia e il 4s si ritrova a energia più alta del 3d; è quindi da lì che si strappa il primo elettrone. In pratica: **si riempie secondo la regola n + l, si ionizza dal guscio con n più alto**.

| Atomo | Configurazione | Ioni | Configurazione degli ioni |
| --- | --- | --- | --- |
| Titanio | [Ar] 3d² 4s² | Ti²⁺ (perde i due 4s) | [Ar] 3d² |
| | | Ti⁴⁺ (perde anche i due 3d), il più comune | [Ar] |
| Ferro | [Ar] 3d⁶ 4s² | Fe²⁺, ione ferroso | [Ar] 3d⁶ |
| | | Fe³⁺, ione ferrico | [Ar] 3d⁵ |

Il ferro arriva facilmente a +3 perché lo ione ferrico ha i cinque orbitali d tutti semipieni, una configurazione particolarmente stabile: è lo stesso principio dell'eccezione del cromo, applicato a uno ione. Per questo lo ione ferroso si ossida facilmente a ferrico, per esempio all'aria. Allo stesso modo Ti⁴⁺ è favorito perché raggiunge la configurazione dell'argon.

Non è una regola matematica, ma ragionando sulla configurazione si può prevedere quali stati di ossidazione siano favoriti, invece di impararli a memoria.

### Esempio svolto

**Testo.** Scrivi la configurazione del manganese (Z = 25) e dello ione Mn²⁺. Quanti elettroni spaiati ha lo ione?

**Svolgimento.**

1. Mn: $25 - 18 = 7$ elettroni dopo l'argon. Si riempie il 4s (2), poi il 3d (5): [Ar] 3d⁵ 4s².
2. Mn²⁺: si tolgono i due elettroni 4s, che hanno $n$ più alto: [Ar] 3d⁵.
3. Cinque elettroni in cinque orbitali d degeneri: per la regola di Hund uno per orbitale, tutti spaiati.

**Risultato.** Mn²⁺ è [Ar] 3d⁵, con 5 elettroni spaiati: come Fe³⁺, ha il sottolivello d semipieno, ed è infatti lo ione più stabile del manganese in soluzione.

---

## 7. Le famiglie di elementi

### 7.1 Metalli alcalini e alcalino-terrosi

I **metalli alcalini** (gruppo 1: litio, sodio, potassio, rubidio, cesio, francio) hanno configurazione esterna ns¹. Perdono facilmente quell'unico elettrone e formano cationi monovalenti: Li⁺, Na⁺, K⁺. Reagiscono violentemente con l'acqua liberando idrogeno:

**2 Na(s) + 2 H₂O(l) → 2 NaOH(aq) + H₂(g)**

La reattività cresce scendendo nel gruppo, perché l'elettrone esterno è sempre più lontano dal nucleo e si strappa più facilmente: il litio reagisce vivacemente, il potassio prende fuoco, il cesio esplode. Per isolarli dall'umidità dell'aria si conservano sotto olio di paraffina o in atmosfera inerte.

I **metalli alcalino-terrosi** (gruppo 2: berillio, magnesio, calcio, stronzio, bario, radio) hanno configurazione esterna ns²: [He] 2s², [Ne] 3s², [Ar] 4s², [Kr] 5s², [Xe] 6s². Sono molto reattivi e formano ioni bivalenti: Be²⁺, Mg²⁺, Ca²⁺.

### 7.2 I metalli di transizione

Gli elementi del blocco d hanno orbitali d parzialmente occupati, e da questa struttura comune del guscio di valenza discendono proprietà comuni.

| Proprietà | Origine o esempio |
| --- | --- |
| Molti stati di ossidazione | Gli elettroni ns e (n − 1)d hanno energie vicine, quindi se ne può cedere un numero variabile: il manganese va da +2 a +7. |
| Composti colorati | Le transizioni degli elettroni fra orbitali d cadono nel visibile. Esempi: Co(NO₃)₂ rosa, NiCl₂ verde, CuSO₄ azzurro, K₂CrO₄ giallo, K₂Cr₂O₇ arancione, KMnO₄ viola. |
| Buoni catalizzatori | Sulla loro superficie le molecole gassose si **adsorbono** facilmente, grazie all'interazione con gli elettroni del metallo. Nichel e cobalto sono esempi classici (vedi [Cinetica chimica](../chimica/24-cinetica-chimica.md)). |
| Elevata resistenza meccanica | Molti sono metalli strutturali: ferro, titanio, cromo nelle leghe. |
| Alte temperature di fusione | Il tungsteno fonde a oltre 3400 °C. |

!!! warning "Attenzione: adsorbimento e assorbimento"
    **Adsorbimento**, con la d, è un fenomeno di superficie: le molecole aderiscono allo strato più esterno del solido. **Assorbimento** è la penetrazione nel volume, come l'acqua in una spugna. Nella catalisi eterogenea conta l'adsorbimento.

!!! info "Approfondimento: il colore di KMnO₄ e K₂Cr₂O₇"
    In questi due composti il manganese (+7) e il cromo (+6) non hanno più elettroni d, quindi il colore non può venire da transizioni fra orbitali d. Nasce invece da un trasferimento di carica dall'ossigeno al metallo. Per gli altri esempi della tabella vale la spiegazione delle transizioni d-d.

### 7.3 Lantanidi e attinidi

Gli elementi del blocco f sono detti **di transizione interna**: riempiono un sottolivello f che sta due livelli sotto quello più esterno. Il riempimento del 4f comincia con i **lantanidi**: cerio, praseodimio, neodimio, promezio, samario, europio, gadolinio, terbio, disprosio, olmio, erbio, tulio, itterbio, lutezio. Il 5f si riempie negli **attinidi**, che comprendono torio, uranio e plutonio.

I lantanidi sono metalli molto elettropositivi, bianco-argentei, teneri, duttili e malleabili. Insieme a scandio e ittrio formano le **terre rare**. Il nome è storico: non sono particolarmente scarse, ma sono difficilissime da separare l'una dall'altra, perché differiscono solo per gli elettroni in un sottolivello f interno, che incide poco sulla reattività.

Sono strategiche per l'elettronica: il neodimio è nei magneti permanenti di motori elettrici, generatori eolici e altoparlanti, europio e terbio nei materiali luminescenti degli schermi.

### 7.4 Metalli, non metalli, semimetalli

| | Metalli | Non metalli |
| --- | --- | --- |
| Quanti e dove | La grande maggioranza, a sinistra e al centro della tavola | Una minoranza, in alto a destra |
| Aspetto | Lucentezza caratteristica | Opachi |
| Lavorabilità | Duttili e malleabili | Fragili allo stato solido |
| Conducibilità | Buoni conduttori di calore ed elettricità | Cattivi conduttori, tranne il carbonio come grafite |
| Comportamento | Cedono facilmente elettroni e formano cationi | Acquistano facilmente elettroni e formano anioni |
| Stato fisico | Solidi, tranne il mercurio | Molti sono gassosi; il bromo è liquido |
| Struttura | Cristalli compatti | Strutture poco compatte o molecole |

Metallo e non metallo reagiscono dando un **sale**, due non metalli danno **molecole** (vedi [Legame ionico e covalente](../chimica/09-legame-ionico-e-covalente.md)).

I **semimetalli** (o metalloidi), boro, silicio, germanio, arsenico, antimonio, tellurio e astato, stanno lungo la linea diagonale che separa metalli e non metalli nel blocco p, hanno proprietà intermedie e sono tutti solidi a temperatura ambiente. Il silicio è il caso più importante: è un semiconduttore, e drogato con piccole quantità di altri elementi è la base dell'elettronica e del fotovoltaico.

Resta da spiegare perché i metalli conducano: la risposta è il [legame metallico](../chimica/14-legame-metallico-e-solidi.md), con i suoi elettroni liberi di muoversi. Vale la pena notare l'ordine del ragionamento: non si parte dalla teoria per dedurre la proprietà, ma si osserva la proprietà e si cerca un modello che la giustifichi. È lo stesso metodo che ha prodotto i modelli atomici.

---

## Esercizi

### Configurazioni

1. Scrivi la configurazione condensata di zolfo (Z = 16), calcio (Z = 20) e nichel (Z = 28).

    ??? question "Soluzione"
        S [Ne] 3s² 3p⁴ · Ca [Ar] 4s² · Ni [Ar] 3d⁸ 4s².

2. Perché il cromo è [Ar] 3d⁵ 4s¹ e non [Ar] 3d⁴ 4s²?

    ??? question "Soluzione"
        Con i cinque orbitali d tutti semipieni il sottolivello è stabilizzato, e il guadagno compensa lo spostamento di un elettrone dal 4s al 3d, che hanno energie vicine.

3. Un elemento ha configurazione esterna 3s² 3p⁴. A quale periodo e gruppo appartiene?

    ??? question "Soluzione"
        Terzo periodo ($n = 3$), gruppo 16: è lo zolfo.

4. Usando la regola $n + l$, stabilisci quale si riempie prima fra 5s e 4d, e fra 4f e 6s.

    ??? question "Soluzione"
        5s: $5 + 0 = 5$; 4d: $4 + 2 = 6$, quindi prima il 5s.

        4f: $4 + 3 = 7$; 6s: $6 + 0 = 6$, quindi prima il 6s.

5. Quanti elettroni spaiati hanno, allo stato fondamentale, fosforo (Z = 15), ferro (Z = 26) e cromo (Z = 24)?

    ??? question "Soluzione"
        P [Ne] 3s² 3p³: 3 spaiati. Fe [Ar] 3d⁶ 4s²: nel 3d [↑↓][↑][↑][↑][↑], 4 spaiati. Cr [Ar] 3d⁵ 4s¹: 5 nel 3d più 1 nel 4s, 6 spaiati.

6. Quale di queste configurazioni del sodio (Z = 11) è uno stato eccitato, e quale è impossibile? (a) 1s² 2s² 2p⁶ 3s¹ · (b) 1s² 2s² 2p⁶ 3p¹ · (c) 1s² 2s² 2p⁷

    ??? question "Soluzione"
        (a) è lo stato fondamentale. (b) è uno stato eccitato: l'elettrone esterno è nel 3p invece che nel 3s. (c) è impossibile: un sottolivello p contiene al massimo 6 elettroni.

### Ioni

1. Scrivi la configurazione di Fe²⁺ e Fe³⁺. Quale dei due è particolarmente stabile e perché?

    ??? question "Soluzione"
        Fe²⁺ [Ar] 3d⁶, Fe³⁺ [Ar] 3d⁵. Il ferrico, perché ha i cinque orbitali d tutti semipieni.

2. Perché il titanio forma Ti⁴⁺?

    ??? question "Soluzione"
        Perde i due elettroni 4s e i due 3d e resta con la configurazione dell'argon.

3. Da quale orbitale perde il primo elettrone lo zinco ([Ar] 3d¹⁰ 4s²)?

    ??? question "Soluzione"
        Dal 4s, che ha $n$ maggiore: si ionizza sempre dal guscio più esterno.

4. Scrivi la configurazione del cobalto (Z = 27) e degli ioni Co²⁺ e Co³⁺.

    ??? question "Soluzione"
        Co [Ar] 3d⁷ 4s². Co²⁺ perde i due 4s: [Ar] 3d⁷. Co³⁺ perde anche un 3d: [Ar] 3d⁶.

5. Lo ione Cu⁺ ha configurazione [Ar] 3d¹⁰. Spiega da quale orbitale ha perso l'elettrone e perché questa configurazione è stabile.

    ??? question "Soluzione"
        Il rame è [Ar] 3d¹⁰ 4s¹: Cu⁺ perde l'unico elettrone 4s, quello con $n$ più alto. Resta un sottolivello d tutto pieno, configurazione stabilizzata.

### Famiglie

1. Perché sodio e potassio hanno proprietà chimiche così simili, e perché il potassio reagisce con l'acqua più violentemente del sodio?

    ??? question "Soluzione"
        Hanno la stessa configurazione esterna ns¹. Nel potassio l'elettrone esterno è nel livello 4 invece che nel 3, più lontano dal nucleo e più schermato: si cede più facilmente.

2. Perché lantanidi diversi sono così difficili da separare?

    ??? question "Soluzione"
        Differiscono solo per il numero di elettroni nel sottolivello 4f, interno, che incide poco sulla reattività: chimicamente sono quasi identici.

---

!!! note "Vedi anche"
    - [Orbitali e numeri quantici](../chimica/06-orbitali-e-numeri-quantici.md) — da dove vengono s, p, d, f e i loro numeri.
    - [Proprietà periodiche](../chimica/08-proprieta-periodiche.md) — raggi, energia di ionizzazione, affinità elettronica ed elettronegatività lungo la tavola.
    - [Nomenclatura](../chimica/01-nomenclatura.md) — valenze e numeri di ossidazione dei metalli di transizione nei composti.
