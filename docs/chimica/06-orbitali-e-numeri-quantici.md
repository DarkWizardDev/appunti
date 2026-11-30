# Orbitali e numeri quantici

Il modello di Bohr spiega lo spettro dell'idrogeno ma si regge ancora su un'idea classica: l'elettrone che percorre una traiettoria precisa. All'inizio del Novecento due fenomeni costringono a rivedere che cosa siano la luce e la materia, e da lì nasce la meccanica quantistica. Il risultato, per il chimico, è un oggetto nuovo, l'**orbitale**, descritto da quattro **numeri quantici**. Sono questi numeri a spiegare la forma della tavola periodica.

!!! note "Prerequisiti"
    - [I modelli atomici](../chimica/05-modelli-atomici.md): l'ipotesi di Planck ($E = h\nu$), il modello di Bohr e il numero quantico $n$.

---

## 1. La luce si comporta da particella

### 1.1 I corpi caldi

Un pezzo di metallo scaldato emette radiazione: prima diventa rosso scuro, poi arancione, infine bianco. All'aumentare della temperatura la radiazione si sposta verso frequenze più alte. La fisica classica non riusciva a riprodurre la forma di questa emissione; ci riuscì Planck nel 1900 supponendo che l'energia venga scambiata solo per quanti, $E = h\nu$. È la stessa ipotesi che Bohr usò poi per i salti fra orbite.

### 1.2 L'effetto fotoelettrico

Se si illumina la superficie di certi metalli, questa emette elettroni. Il fenomeno fu osservato da Heinrich Hertz nel 1888, ma due fatti sperimentali restavano inspiegabili:

| Osservazione | Che cosa si aspettava la fisica classica |
| --- | --- |
| Esiste una **frequenza di soglia**: sotto un certo valore di $\nu$ non esce nessun elettrone, qualunque sia l'intensità della luce. | Un'onda più intensa porta più energia, quindi prima o poi dovrebbe strappare gli elettroni. |
| Sopra la soglia, l'**intensità** cambia solo *quanti* elettroni escono, la **frequenza** cambia *con quanta energia* escono. | L'energia degli elettroni dovrebbe dipendere dall'intensità. |

La spiegazione la diede Albert Einstein nel 1905: la luce è fatta di particelle, i **fotoni**, ciascuno di energia $h\nu$. Ogni fotone urta un solo elettrone. Se la sua energia è minore dell'energia che lega l'elettrone al metallo, la **funzione lavoro** $W$, l'elettrone resta dov'è, e mandare più fotoni non serve: sono tanti urti singoli, tutti insufficienti. Se invece $h\nu > W$, l'energia in più diventa energia cinetica dell'elettrone:

$$
E_\text{cin} = h\nu - W
$$

!!! tip "Da ricordare"
    Nell'effetto fotoelettrico conta la **frequenza** della luce, non la sua intensità. La frequenza decide se un elettrone esce e con quanta energia; l'intensità decide quanti ne escono.

Einstein ricevette il Nobel nel 1921 proprio per questo lavoro, non per la relatività. Sullo stesso principio funzionano le fotocellule e molti sensori di luce.

### Esempio svolto

**Testo.** Un metallo ha funzione lavoro $W = 3{,}6 \times 10^{-19}$ J. Qual è la lunghezza d'onda di soglia? Che cosa succede illuminandolo con luce a 400 nm e con luce a 650 nm?

**Svolgimento.**

1. Alla soglia $h\nu = W$, quindi $\lambda_0 = hc/W = (6{,}626 \times 10^{-34} \times 3{,}00 \times 10^{8}) / 3{,}6 \times 10^{-19} = 5{,}52 \times 10^{-7}$ m = 552 nm.
2. A 400 nm: $E = hc/\lambda = 1{,}988 \times 10^{-25} / 4{,}00 \times 10^{-7} = 4{,}97 \times 10^{-19}$ J, maggiore di $W$. Gli elettroni escono con $E_\text{cin} = 4{,}97 \times 10^{-19} - 3{,}6 \times 10^{-19} = 1{,}4 \times 10^{-19}$ J.
3. A 650 nm: $E = 1{,}988 \times 10^{-25} / 6{,}50 \times 10^{-7} = 3{,}06 \times 10^{-19}$ J, minore di $W$. Non esce nessun elettrone, anche con una luce fortissima.

**Risultato.** Soglia a 552 nm: la luce violetta strappa elettroni, quella rossa no.

---

## 2. La materia si comporta da onda

### 2.1 L'ipotesi di de Broglie

Se la luce, considerata un'onda, si comporta anche da particella, forse vale anche il contrario. Louis de Broglie lo propose nel 1924: a ogni corpo in moto si associa una lunghezza d'onda

$$
\lambda = \frac{h}{m\,v}
$$

dove $m\,v$ è la quantità di moto. Il confronto fra un oggetto quotidiano e un elettrone mostra perché ce ne accorgiamo solo nel mondo atomico:

| Oggetto | Massa | Velocità | $\lambda$ |
| --- | --- | --- | --- |
| Pallone da calcio | 0,43 kg | 25 m/s | $6{,}6 \times 10^{-34} / (0{,}43 \times 25) \approx 6 \times 10^{-35}$ m |
| Elettrone | $9{,}11 \times 10^{-31}$ kg | $2{,}0 \times 10^{6}$ m/s | $6{,}6 \times 10^{-34} / (9{,}11 \times 10^{-31} \times 2{,}0 \times 10^{6}) \approx 3{,}6 \times 10^{-10}$ m |

La lunghezza d'onda del pallone è incomparabilmente più piccola di qualunque cosa misurabile; quella dell'elettrone vale circa 3,6 Å, cioè le dimensioni di un atomo. Per l'elettrone, quindi, il comportamento ondulatorio è decisivo. Fu confermato nel 1927: un fascio di elettroni che attraversa un cristallo dà figure di diffrazione, proprio come la luce.

### 2.2 Il dualismo onda-particella

L'elettrone non è «un'onda» né «una particella»: mostra l'uno o l'altro aspetto a seconda dell'esperimento. Un'immagine utile è quella di un cilindro, che visto dall'alto sembra un cerchio e visto di lato un rettangolo: nessuna delle due viste è sbagliata, ma nessuna da sola descrive l'oggetto.

- Come **particella**, dell'elettrone interessa la probabilità di trovarlo in un certo punto.
- Come **onda**, interessa la distribuzione della sua carica nello spazio, cioè la densità di carica elettronica.

Le due descrizioni sono la stessa informazione letta in due modi: dove la probabilità di trovare l'elettrone è alta, lì la densità di carica è alta.

---

## 3. Il principio di indeterminazione

!!! tip "Da ricordare: il principio di Heisenberg"
    Non è possibile conoscere contemporaneamente, con precisione arbitraria, la posizione e la quantità di moto di una particella:

    $$
    \Delta x \cdot \Delta p \geq \frac{h}{4\pi}
    $$

    Più si restringe l'incertezza sulla posizione, più cresce quella sulla quantità di moto, e viceversa.

Il motivo si capisce con un esperimento ideale. Per «vedere» un elettrone bisogna colpirlo con almeno un fotone, ma nell'urto il fotone gli cede quantità di moto e lo sposta: misurarlo vuol dire perturbarlo. Non è un difetto degli strumenti, è una proprietà della natura. Werner Heisenberg lo formulò nel 1927 e ricevette il Nobel nel 1932.

La conseguenza per l'atomo è radicale: se la posizione e la velocità dell'elettrone non si possono conoscere insieme, non ha senso parlare di una sua **traiettoria**. Si può parlare solo della probabilità di trovarlo in una certa regione.

### Esempio svolto

**Testo.** Un elettrone è confinato in una regione larga $1{,}0 \times 10^{-10}$ m, circa le dimensioni di un atomo. Qual è l'incertezza minima sulla sua velocità?

**Svolgimento.**

1. $\Delta p \geq h / (4\pi\,\Delta x) = 6{,}626 \times 10^{-34} / (4\pi \times 1{,}0 \times 10^{-10}) = 5{,}3 \times 10^{-25}$ kg·m/s.
2. $\Delta v = \Delta p / m = 5{,}3 \times 10^{-25} / 9{,}11 \times 10^{-31} = 5{,}8 \times 10^{5}$ m/s.

**Risultato.** L'incertezza sulla velocità è di circa 600 km/s: dentro un atomo la velocità dell'elettrone è praticamente indeterminata, e con essa la sua traiettoria.

---

## 4. L'equazione di Schrödinger

Nel 1926 Erwin Schrödinger trasformò l'idea di de Broglie in un'equazione. L'elettrone legato al nucleo è trattato come un'**onda stazionaria**; la soluzione dell'equazione è una **funzione d'onda** $\psi$, che dipende dalle coordinate dello spazio. Nell'equazione compaiono la costante di Planck, la massa dell'elettrone, la sua energia potenziale $V$ (l'attrazione del nucleo) e la sua energia totale $E$. Schrödinger ricevette il Nobel nel 1933.

!!! info "Approfondimento: la forma dell'equazione"
    In una sola dimensione l'equazione si scrive

    $$
    -\frac{h^2}{8\pi^2 m}\,\frac{d^2\psi}{dx^2} + V\,\psi = E\,\psi
    $$

    Il primo termine rappresenta l'energia cinetica, il secondo l'energia potenziale. Per l'atomo si usa la versione in tre dimensioni. Non serve saperla risolvere: conta che le sue soluzioni accettabili esistono solo per certi valori di $E$.

### 4.1 Da dove viene la quantizzazione

Si pensi a una corda di chitarra fissata ai due estremi. Pizzicandola non vibra con una lunghezza d'onda qualsiasi, ma solo con quelle per cui un numero intero di mezze onde sta esattamente fra i due estremi. Le onde stazionarie sono quantizzate per il solo fatto di essere confinate.

Lo stesso vale per l'elettrone, confinato dall'attrazione del nucleo: l'equazione ammette solo certe soluzioni, ciascuna con la sua energia. Bohr aveva dovuto *imporre* la quantizzazione; nella meccanica quantistica *viene fuori da sola*.

### 4.2 Che cosa deve essere una funzione d'onda

Perché una soluzione abbia senso fisico, la funzione d'onda deve essere:

- **continua e finita** in ogni punto;
- **a un solo valore**: in ogni punto, un solo valore di $\psi$;
- **nulla all'infinito**: lontanissimo dal nucleo l'elettrone non c'è.

Queste condizioni si possono soddisfare solo introducendo nella funzione d'onda alcuni numeri interi, legati fra loro da regole precise: sono i **numeri quantici**. Ogni funzione d'onda accettabile corrisponde a un valore preciso di energia.

### 4.3 Il significato di ψ²

La funzione d'onda $\psi$ in sé non ha un significato fisico diretto, e può anche essere negativa. Il significato ce l'ha il suo quadrato: $\psi^2\,dV$ è la probabilità di trovare l'elettrone nel volumetto $dV$. Quindi $\psi^2$ è una **densità di probabilità**, sempre positiva. È l'interpretazione proposta da Max Born nel 1926.

!!! info "Approfondimento: il gatto di Schrödinger"
    Schrödinger stesso propose un esperimento mentale per mostrare quanto la descrizione quantistica sia lontana dall'intuizione: un gatto chiuso in una scatola, la cui sorte dipende da un singolo evento quantistico, andrebbe descritto come «vivo e morto insieme» finché nessuno apre la scatola. Non è un esperimento reale, è un modo di sottolineare il problema della misura.

---

## 5. Dall'orbita all'orbitale

!!! tip "Da ricordare: orbita e orbitale"
    - **Orbita** (Bohr): una traiettoria precisa, una linea su cui l'elettrone si muove.
    - **Orbitale** (meccanica quantistica): una soluzione dell'equazione di Schrödinger, cioè una regione di spazio in cui è alta la probabilità di trovare l'elettrone, o in modo equivalente alta la densità di carica elettronica. Non c'è traiettoria.

Ogni orbitale ha una **grandezza**, una **forma** e un **orientamento** nello spazio. Nel modello di Bohr bastava un numero, $n$, per dire quanto un'orbita fosse lontana dal nucleo. L'elettrone però si muove in tre dimensioni, e per descrivere un orbitale servono tre numeri quantici: $n$, $l$ e $m$.

---

## 6. I quattro numeri quantici

| Numero quantico | Simbolo | Valori permessi | Che cosa descrive |
| --- | --- | --- | --- |
| principale | $n$ | 1, 2, 3, … | Il **livello** (o guscio): energia e distanza media dal nucleo. Più $n$ è grande, più l'elettrone è lontano e ha energia alta. I livelli si indicano anche con le lettere K, L, M, N, … |
| azimutale (o secondario) | $l$ | da 0 a $n-1$ | Il **sottolivello**, cioè la forma dell'orbitale: $l = 0, 1, 2, 3$ si indicano con le lettere s, p, d, f. |
| magnetico | $m$ (o $m_l$) | da $-l$ a $+l$, interi | L'**orientamento** dell'orbitale nello spazio. |
| di spin | $m_s$ | $+\tfrac12$ oppure $-\tfrac12$ | Lo **spin** dell'elettrone; si indica con le frecce ↑ e ↓. |

I primi tre descrivono l'orbitale, il quarto descrive l'elettrone che lo occupa. Le lettere s, p, d, f vengono dalla spettroscopia ottocentesca, dall'aspetto delle righe corrispondenti: *sharp*, *principal*, *diffuse*, *fundamental*. Dopo la f si prosegue in ordine alfabetico (g, h, …), ma negli atomi allo stato fondamentale questi sottolivelli non sono mai occupati.

!!! warning "Attenzione: lo spin non è una rotazione"
    Spesso lo spin si descrive come «l'elettrone che ruota su sé stesso». È un'immagine storica, comoda per ricordarlo, ma lo spin è una proprietà intrinseca dell'elettrone, come la carica o la massa, e non corrisponde a una trottola che gira. Si osserva per esempio facendo passare un fascio di atomi d'argento in un campo magnetico non uniforme: il fascio si divide in due, uno per ciascun valore di $m_s$.

### 6.1 Le regole che seguono dai valori permessi

Tutto il conteggio degli orbitali discende dalle due righe centrali della tabella.

- Il livello $n$ contiene **$n$ sottolivelli** ($l$ va da 0 a $n-1$). Per questo non esistono 1p né 2d: con $n = 1$ l'unico valore di $l$ è 0, con $n = 2$ si arriva al massimo a $l = 1$.
- Un sottolivello $l$ contiene **$2l + 1$ orbitali**, uno per ogni valore di $m$: s 1, p 3, d 5, f 7.
- Il livello $n$ contiene in tutto **$n^2$ orbitali**.

Il principio di esclusione di Pauli, che si vedrà con la [configurazione elettronica](../chimica/07-configurazione-elettronica.md), dice che due elettroni nello stesso atomo non possono avere tutti e quattro i numeri quantici uguali. In un orbitale $n$, $l$ e $m$ sono già fissati: resta libero solo $m_s$, che ha due valori. Quindi ogni orbitale ospita al massimo **due elettroni, con spin opposti**, e un livello ne ospita al massimo **$2n^2$**.

| $n$ | Valori di $l$ | Sottolivelli | Orbitali ($n^2$) | Elettroni ($2n^2$) |
| --- | --- | --- | --- | --- |
| 1 | 0 | 1s | 1 | 2 |
| 2 | 0, 1 | 2s, 2p | 1 + 3 = 4 | 8 |
| 3 | 0, 1, 2 | 3s, 3p, 3d | 1 + 3 + 5 = 9 | 18 |
| 4 | 0, 1, 2, 3 | 4s, 4p, 4d, 4f | 1 + 3 + 5 + 7 = 16 | 32 |

### Esempio svolto

**Testo.** Elenca tutti gli orbitali del livello $n = 3$ con i rispettivi numeri quantici.

**Svolgimento.**

1. Con $n = 3$, $l$ può valere 0, 1 o 2: sottolivelli 3s, 3p, 3d.
2. Per $l = 0$: $m = 0$, un orbitale 3s.
3. Per $l = 1$: $m = -1, 0, +1$, tre orbitali 3p.
4. Per $l = 2$: $m = -2, -1, 0, +1, +2$, cinque orbitali 3d.

**Risultato.** 1 + 3 + 5 = 9 orbitali, cioè $3^2$, per un massimo di 18 elettroni.

---

## 7. Le forme degli orbitali

### 7.1 Gli orbitali s

Gli orbitali s ($l = 0$) sono **sferici**: la probabilità di trovare l'elettrone dipende solo dalla distanza dal nucleo, non dalla direzione. Poiché la nuvola elettronica non ha un confine netto, per disegnare un orbitale si sceglie convenzionalmente la superficie che racchiude il 90% della probabilità di trovare l'elettrone. 1s, 2s e 3s hanno la stessa forma e dimensioni crescenti.

### 7.2 Densità di probabilità e distribuzione radiale

Ci sono due modi di chiedersi «dove si trova» l'elettrone 1s, e danno risposte diverse.

- La **densità di probabilità** $\psi^2$ risponde a: quanto è probabile trovarlo in un volumetto fissato, in un certo punto? Per l'1s è **massima proprio sul nucleo** e cala allontanandosi.
- La **distribuzione radiale** risponde a: quanto è probabile trovarlo a una certa distanza $r$, in qualunque direzione? Bisogna sommare su tutto un guscio sferico di raggio $r$, e il volume del guscio cresce con $r^2$. Al nucleo il guscio ha volume zero, quindi la distribuzione radiale è **nulla al nucleo**, sale a un massimo e poi decresce senza annullarsi mai del tutto.

Un'analogia: un bersaglio colpito da molte freccette tirate mirando al centro. I fori sono più fitti al centro (densità massima), ma l'anello fra 5 e 6 cm è molto più largo del cerchietto centrale e può contenere più fori in tutto (distribuzione radiale massima lontano dal centro).

!!! tip "Da ricordare"
    Per l'1s dell'idrogeno il massimo della distribuzione radiale cade a 0,529 Å, esattamente il raggio della prima orbita di Bohr. Bohr aveva trovato la **distanza più probabile**, non una traiettoria.

### 7.3 Gli orbitali p

Gli orbitali p ($l = 1$) hanno forma a **due lobi**, uno da una parte e uno dall'altra del nucleo. Sono tre, uno per ogni valore di $m$, con la stessa energia (si dicono **degeneri**), e si indicano con $p_x$, $p_y$, $p_z$.

!!! warning "Attenzione"
    Ogni orbitale p è allungato **lungo** uno dei tre assi: $p_x$ lungo l'asse x, $p_y$ lungo y, $p_z$ lungo z. È il suo **piano nodale** a essere perpendicolare a quell'asse: il piano passa per il nucleo e separa i due lobi.

Sul piano nodale $\psi = 0$: la probabilità di trovarvi l'elettrone è nulla. Di conseguenza un elettrone p non si trova mai sul nucleo, mentre un elettrone s sì. Questa differenza spiega l'effetto di penetrazione e l'ordine di riempimento dei sottolivelli, che si vedranno con la [configurazione elettronica](../chimica/07-configurazione-elettronica.md).

### 7.4 Gli orbitali d e f

I cinque orbitali d ($l = 2$) e i sette f ($l = 3$) hanno forme più complesse. Quattro dei cinque orbitali d hanno quattro lobi disposti a quadrifoglio; il quinto, $d_{z^2}$, ha due lobi lungo l'asse z e un anello intorno al nucleo. Anche gli orbitali d sono degeneri fra loro nell'atomo isolato, e così gli f.

### 7.5 Contare i nodi

Le superfici in cui $\psi = 0$ si chiamano **nodi**, e il loro numero cresce con l'energia, proprio come i nodi di una corda che vibra a frequenze più alte.

| Tipo di nodo | Forma | Quanti sono |
| --- | --- | --- |
| angolare | piano (o cono) passante per il nucleo | $l$ |
| radiale | sfera centrata sul nucleo | $n - l - 1$ |
| totale | | $n - 1$ |

Per esempio l'1s non ha nodi, il 2s ha un nodo radiale (una sfera interna), il 2p ha un piano nodale e nessun nodo radiale, il 3d ha due nodi angolari.

---

## 8. Numeri quantici e tavola periodica

La tavola periodica si legge in termini di numeri quantici.

- Il **periodo** indica il valore di $n$ del livello più esterno. I periodi sono sette, quindi negli atomi noti allo stato fondamentale $n$ arriva a 7.
- Il **blocco** indica il valore di $l$ del sottolivello che si sta riempiendo: blocco s ($l = 0$), p ($l = 1$), d ($l = 2$), f ($l = 3$). Il valore massimo di $l$ che compare nella tavola è quindi 3.
- Nel blocco d il sottolivello che si riempie appartiene al livello precedente, $(n-1)$d; nel blocco f a quello di due posti prima, $(n-2)$f. Per esempio nel quarto periodo si riempie il 3d.

Nel quinto periodo, per esempio, si riempiono 5s, 4d e 5p: il massimo di $l$ è 2, e di conseguenza il massimo di $m$ è +2.

All'interno di uno stesso livello, negli atomi con più elettroni l'energia dei sottolivelli cresce con $l$: 4s < 4p < 4d < 4f. Le regole con cui gli elettroni occupano gli orbitali sono l'argomento del [capitolo successivo](../chimica/07-configurazione-elettronica.md).

---

## Esercizi

### Luce e materia

1. Una luce rossa molto intensa non provoca emissione di elettroni da un metallo, una luce violetta debole sì. Perché?

    ??? question "Soluzione"
        Conta la frequenza, non l'intensità: ogni fotone rosso ha energia $h\nu$ minore della funzione lavoro, ogni fotone violetto maggiore. Aumentare l'intensità aumenta solo il numero di fotoni, non l'energia di ciascuno.

2. Un metallo ha funzione lavoro $4{,}0 \times 10^{-19}$ J. Qual è la lunghezza d'onda di soglia? Con quale energia cinetica escono gli elettroni se lo si illumina con luce a 250 nm?

    ??? question "Soluzione"
        $\lambda_0 = hc/W = 1{,}988 \times 10^{-25} / 4{,}0 \times 10^{-19} = 4{,}97 \times 10^{-7}$ m ≈ 497 nm.

        A 250 nm: $E = 1{,}988 \times 10^{-25} / 2{,}50 \times 10^{-7} = 7{,}95 \times 10^{-19}$ J, quindi $E_\text{cin} = 7{,}95 \times 10^{-19} - 4{,}0 \times 10^{-19} = 4{,}0 \times 10^{-19}$ J.

3. A quale velocità deve muoversi un elettrone perché la sua lunghezza d'onda di de Broglie sia 1,5 Å?

    ??? question "Soluzione"
        $v = h / (m\lambda) = 6{,}626 \times 10^{-34} / (9{,}11 \times 10^{-31} \times 1{,}5 \times 10^{-10}) = 4{,}8 \times 10^{6}$ m/s.

4. Perché l'effetto ondulatorio è importante per l'elettrone e non per una palla da tennis?

    ??? question "Soluzione"
        Perché $\lambda = h/mv$: con la massa minuscola dell'elettrone la lunghezza d'onda è confrontabile con le dimensioni di un atomo, con la massa di una palla è incomparabilmente più piccola di qualunque cosa misurabile.

5. Un granello di polvere di $1{,}0 \times 10^{-9}$ kg è localizzato entro 1,0 μm. Qual è l'incertezza minima sulla sua velocità? Confrontala con quella dell'elettrone nell'esempio della sezione 3.

    ??? question "Soluzione"
        $\Delta v \geq h / (4\pi\,m\,\Delta x) = 6{,}626 \times 10^{-34} / (4\pi \times 1{,}0 \times 10^{-9} \times 1{,}0 \times 10^{-6}) = 5{,}3 \times 10^{-20}$ m/s.

        È del tutto trascurabile, mentre per l'elettrone in un atomo era di centinaia di km/s: l'indeterminazione conta solo per oggetti di massa piccolissima.

### Numeri quantici

1. Quali valori può assumere $l$ per $n = 3$? E $m$ per $l = 2$?

    ??? question "Soluzione"
        $l = 0, 1, 2$; $m = -2, -1, 0, +1, +2$.

2. Quale di queste combinazioni ($n$, $l$, $m$) è impossibile, e perché: (2, 1, 0) · (3, 3, 1) · (4, 2, −2) · (1, 0, 0)?

    ??? question "Soluzione"
        (3, 3, 1): $l$ può valere al massimo $n - 1 = 2$.

3. Quanti orbitali ci sono nel livello $n = 5$? Quanti elettroni può contenere?

    ??? question "Soluzione"
        $5^2 = 25$ orbitali, $2 \times 25 = 50$ elettroni.

4. Perché non esiste un orbitale 2d?

    ??? question "Soluzione"
        d significa $l = 2$, ma con $n = 2$ $l$ può valere solo 0 o 1.

5. Scrivi tutte le combinazioni di numeri quantici ($n$, $l$, $m$, $m_s$) possibili per un elettrone in un orbitale 4p.

    ??? question "Soluzione"
        $n = 4$, $l = 1$, $m = -1, 0, +1$, e per ciascuno $m_s = +\tfrac12$ o $-\tfrac12$: sei combinazioni, quante sono gli elettroni che un sottolivello p può contenere.

6. Quanti nodi radiali e quanti nodi angolari hanno un orbitale 3p e un orbitale 4d?

    ??? question "Soluzione"
        3p: $l = 1$ nodo angolare, $3 - 1 - 1 = 1$ nodo radiale.

        4d: $l = 2$ nodi angolari, $4 - 2 - 1 = 1$ nodo radiale. In entrambi i casi il totale è $n - 1$.

### Concetti

1. Qual è la differenza fra orbita e orbitale?

    ??? question "Soluzione"
        L'orbita è una traiettoria precisa; l'orbitale è una regione di spazio in cui è probabile trovare l'elettrone. Il principio di indeterminazione impedisce di conoscere la traiettoria.

2. Che cosa rappresenta $\psi^2$?

    ??? question "Soluzione"
        La densità di probabilità di trovare l'elettrone in un punto: $\psi^2\,dV$ è la probabilità di trovarlo nel volumetto $dV$.

3. La densità di probabilità dell'orbitale 1s è massima sul nucleo, eppure la distanza più probabile dell'elettrone dal nucleo è 0,529 Å. Come si conciliano le due affermazioni?

    ??? question "Soluzione"
        La distanza più probabile si ottiene sommando la probabilità su tutto un guscio sferico di raggio $r$. Il volume del guscio cresce con $r^2$ mentre $\psi^2$ cala: il prodotto è zero al nucleo e massimo a 0,529 Å.

---

!!! note "Vedi anche"
    - [I modelli atomici](../chimica/05-modelli-atomici.md) — Planck, Bohr e gli spettri dell'idrogeno.
    - [Configurazione elettronica](../chimica/07-configurazione-elettronica.md) — come gli elettroni occupano gli orbitali.
