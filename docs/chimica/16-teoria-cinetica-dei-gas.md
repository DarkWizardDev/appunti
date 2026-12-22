# Teoria cinetica dei gas

Le leggi dei gas del capitolo precedente sono state trovate misurando pressioni, volumi e temperature, senza sapere nulla delle molecole. La teoria cinetica fa il percorso inverso: parte da un modello semplice di particelle in moto e ne ricava quelle stesse leggi. In cambio dà un significato preciso a due grandezze che finora erano solo numeri letti su uno strumento: la pressione è l'effetto degli urti delle molecole sulle pareti, la temperatura è la misura della loro energia cinetica media. Il capitolo si chiude con due conseguenze pratiche del moto molecolare, l'effusione e la diffusione, e con il loro uso più famoso: la separazione degli isotopi dell'uranio.

!!! note "Prerequisiti"
    - [Lo stato gassoso](../chimica/15-stato-gassoso.md): leggi dei gas, equazione di stato, gas reali.
    - [Mole e formule](../chimica/02-mole-e-formule.md): massa molare, costante di Avogadro.

---

## 1. Dal comportamento delle molecole alle grandezze misurabili

Un litro d'aria contiene circa 2,5·10²² molecole. Seguirle una per una con le leggi della meccanica, calcolando posizione e velocità di ciascuna dopo ogni urto, è impossibile e anche inutile: uno strumento non misura mai la velocità di una singola molecola, ma solo l'effetto complessivo di tutte.

Nella seconda metà dell'Ottocento James Clerk Maxwell (1831-1879) e Ludwig Boltzmann (1844-1906) svilupparono la **meccanica statistica**, che descrive un sistema di moltissime particelle attraverso i **valori medi** delle grandezze microscopiche. Il risultato centrale è che le grandezze macroscopiche (pressione, volume, temperatura) sono legate a quelle microscopiche (energia cinetica media, frequenza degli urti).

La parte della meccanica statistica dedicata al moto disordinato delle particelle di un gas si chiama **teoria cinetico-molecolare**.

## 2. I postulati del modello

Il modello cinetico del gas ideale si regge su cinque ipotesi.

1. **Moto casuale.** Le particelle si muovono continuamente in tutte le direzioni, in linea retta fra un urto e l'altro. La traiettoria di una singola molecola è una spezzata di tratti rettilinei, che cambia direzione a ogni collisione.
2. **Volume proprio trascurabile.** Le particelle hanno massa ma il loro volume (il **covolume**) è trascurabile rispetto al volume del recipiente: si trattano come punti.
3. **Nessuna interazione a distanza.** Le forze fra le particelle sono trascurabili, tranne nel brevissimo istante dell'urto.
4. **Urti elastici.** Negli urti l'energia può passare da una particella all'altra, ma l'energia cinetica totale si conserva: a temperatura costante l'energia cinetica media non cambia nel tempo.
5. **Energia e temperatura.** L'energia cinetica media delle particelle è proporzionale alla temperatura assoluta ed è la stessa per tutti i gas alla stessa temperatura.

Le ipotesi 2 e 3 sono esattamente quelle che cadono nei gas reali ad alta pressione e bassa temperatura (vedi [Lo stato gassoso](../chimica/15-stato-gassoso.md#8-i-gas-reali)): il fattore $b$ di van der Waals corregge la 2, il fattore $a$ corregge la 3.

## 3. Da dove viene la pressione

Una molecola che colpisce la parete rimbalza indietro e la spinge. La pressione è la somma di questi colpi, distribuita sulla superficie. Il calcolo si può fare con un ragionamento semplice.

Si immagini un recipiente cubico di lato $L$ con dentro $N$ molecole di massa $m$. Si guardi una sola molecola e la componente $v_x$ della sua velocità, perpendicolare a una delle due pareti opposte.

1. In un urto elastico con la parete la componente $v_x$ cambia segno: la quantità di moto della molecola passa da $+mv_x$ a $-mv_x$ e cambia quindi di $2mv_x$.
2. Dopo il rimbalzo la molecola deve attraversare il cubo, colpire la parete opposta e tornare: fra due urti sulla stessa parete passa un tempo $2L/v_x$.
3. La forza media che la molecola esercita sulla parete è la variazione di quantità di moto divisa per quel tempo:

    $$F = \frac{2mv_x}{2L/v_x} = \frac{m v_x^2}{L}$$

4. Sommando su tutte le molecole e dividendo per l'area $L^2$ della parete:

    $$P = \frac{N m \overline{v_x^2}}{L^3} = \frac{N m \overline{v_x^2}}{V}$$

    dove $\overline{v_x^2}$ è il valor medio di $v_x^2$.

5. Il moto è casuale, quindi nessuna direzione è privilegiata: $\overline{v_x^2} = \overline{v_y^2} = \overline{v_z^2}$, e poiché $v^2 = v_x^2 + v_y^2 + v_z^2$ ognuna vale un terzo di $\overline{v^2}$. Si ottiene:

    $$PV = \frac{1}{3} N m \overline{v^2}$$

Questa è l'equazione fondamentale della teoria cinetica. Dice che la pressione cresce con il **numero di molecole per unità di volume** ($N/V$) e con la loro **energia cinetica media** ($\tfrac12 m\overline{v^2}$). Un cubo non ha nulla di speciale: lo stesso risultato vale per un recipiente di forma qualunque.

## 4. Temperatura ed energia cinetica

### 4.1 Il significato della temperatura

Riscrivendo l'equazione del §3 con l'energia cinetica media di una molecola, $\overline{E_c} = \tfrac12 m \overline{v^2}$:

$$PV = \frac{2}{3} N \overline{E_c}$$

Il confronto con l'equazione di stato $PV = nRT$ dà subito il legame fra energia e temperatura. Per una mole di molecole ($N = N_A$, $m N_A = M$):

$$\overline{E_c}\,(\text{per mole}) = \frac{1}{2} M \overline{v^2} = \frac{3}{2} RT$$

e per una singola molecola, con la **costante di Boltzmann** $k_B = R/N_A = 1{,}381 \cdot 10^{-23}$ J/K:

$$\overline{E_c}\,(\text{per molecola}) = \frac{3}{2} k_B T$$

Ne seguono tre conseguenze.

- La **temperatura assoluta** è una misura dell'energia cinetica media di traslazione delle molecole: le due grandezze sono direttamente proporzionali.
- L'energia cinetica media **dipende solo da $T$**, non dal tipo di gas: a 25 °C una mole di elio e una mole di esafluoruro di zolfo hanno la stessa energia cinetica media, circa 3,72 kJ.
- A **0 K** l'agitazione termica sarebbe nulla. È il motivo per cui lo zero della scala Kelvin non può essere superato verso il basso.

!!! warning "Attenzione"
    Il fattore davanti a $RT$ è $\tfrac32$: ogni molecola si muove in tre direzioni indipendenti e ciascuna contribuisce con $\tfrac12 RT$ per mole. Scrivere $\tfrac12 RT$ significa contare una sola direzione, e tutte le velocità calcolate risultano $\sqrt3$ volte troppo basse: per H₂ a 25 °C si troverebbero circa 1100 m/s invece di 1920 m/s.

!!! info "Approfondimento"
    Lo zero assoluto non si raggiunge, ma ci si può avvicinare moltissimo. Nel 1995, raffreddando con il laser un gas di atomi di rubidio, si scese a circa 10⁻⁷ K e si ottenne il primo condensato di Bose-Einstein, uno stato in cui migliaia di atomi si comportano come un'unica onda. Nel 2003 un condensato di sodio arrivò a 450 picokelvin (4,5·10⁻¹⁰ K) ed esperimenti successivi sono scesi a qualche decina di picokelvin.

### 4.2 La velocità quadratica media

Dall'energia cinetica di una mole si ricava la **velocità quadratica media** $u_{rms}$, cioè la velocità di una molecola che avesse esattamente l'energia cinetica media:

$$u_{rms} = \sqrt{\overline{v^2}} = \sqrt{\frac{3RT}{M}}$$

Per avere il risultato in m/s si usano $R = 8{,}314$ J/(mol·K) e la massa molare $M$ in **kg/mol**: 28,0 g/mol diventano 0,0280 kg/mol. Con $M$ in g/mol la velocità risulterebbe sbagliata di un fattore $\sqrt{1000} \approx 31{,}6$.

La formula dice che, alla stessa temperatura, le molecole leggere si muovono più veloci di quelle pesanti, in proporzione a $1/\sqrt M$: tutte hanno la stessa energia, ma con una massa minore la stessa energia richiede una velocità maggiore.

| Gas | $M$ (g/mol) | $u_{rms}$ a 25 °C (m/s) |
| --- | --- | --- |
| H₂ | 2,02 | 1920 |
| He | 4,00 | 1360 |
| H₂O | 18,0 | 642 |
| N₂ | 28,0 | 515 |
| O₂ | 32,0 | 482 |
| CO₂ | 44,0 | 411 |

Sono velocità enormi: già l'azoto dell'aria si muove più veloce del suono (circa 346 m/s a 25 °C) e l'idrogeno corre a quasi 7000 km/h.

### Esempio svolto

**Testo.** Calcola la velocità quadratica media delle molecole di CO₂ nell'aria espirata, a 37 °C.

**Svolgimento.**

$T = 37 + 273{,}15 = 310{,}15$ K; $M = 44{,}01$ g/mol $= 0{,}04401$ kg/mol.

$$u_{rms} = \sqrt{\frac{3 \times 8{,}314 \times 310{,}15}{0{,}04401}} = \sqrt{1{,}758 \cdot 10^5} \approx 419 \text{ m/s}$$

**Risultato.** $u_{rms} \approx 419$ m/s, circa 1500 km/h.

### Esempio svolto

**Testo.** A quale temperatura le molecole di O₂ hanno la stessa velocità quadratica media degli atomi di elio a 25 °C?

**Svolgimento.**

Perché le due velocità siano uguali deve essere uguale il rapporto $T/M$:

$$\frac{T_{O_2}}{M_{O_2}} = \frac{T_{He}}{M_{He}} \quad\Rightarrow\quad T_{O_2} = 298{,}15 \times \frac{32{,}00}{4{,}003} \approx 2383 \text{ K}$$

**Risultato.** Circa 2380 K, cioè più di 2100 °C. Un gas otto volte più pesante va scaldato otto volte tanto (in kelvin) per muoversi alla stessa velocità.

## 5. La distribuzione delle velocità

### 5.1 La curva di Maxwell-Boltzmann

L'energia cinetica media è fissata dalla temperatura, ma le singole molecole non vanno tutte alla stessa velocità. Gli urti ridistribuiscono continuamente l'energia: in ogni istante alcune molecole sono quasi ferme, la maggior parte ha velocità intermedie, poche sono molto veloci. La curva che dice quante molecole hanno ciascuna velocità è la **distribuzione di Maxwell-Boltzmann**.

<figure>
<svg viewBox="0 0 440 250" width="440" role="img" aria-label="Distribuzione di Maxwell-Boltzmann delle velocità dell'azoto a 300 K e a 1000 K" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <line x1="50" y1="15" x2="50" y2="210"/>
    <line x1="50" y1="210" x2="410" y2="210"/>
    <path stroke-width="2.5" d="M 50.0 210.0 L 55.5 208.3 L 60.9 203.4 L 66.4 195.4 L 71.9 184.6 L 77.3 171.6 L 82.8 156.7 L 88.3 140.7 L 93.8 124.2 L 99.2 107.7 L 104.7 91.8 L 110.2 77.2 L 115.6 64.2 L 121.1 53.2 L 126.6 44.6 L 132.0 38.5 L 137.5 35.0 L 143.0 34.1 L 148.4 35.6 L 153.9 39.3 L 159.4 45.1 L 164.8 52.6 L 170.3 61.4 L 175.8 71.3 L 181.2 82.0 L 186.7 93.1 L 192.2 104.2 L 197.7 115.3 L 203.1 126.1 L 208.6 136.3 L 214.1 145.9 L 219.5 154.7 L 225.0 162.8 L 230.5 170.0 L 235.9 176.5 L 241.4 182.1 L 246.9 187.0 L 252.3 191.2 L 257.8 194.8 L 263.3 197.7 L 268.8 200.2 L 274.2 202.3 L 279.7 203.9 L 285.2 205.3 L 290.6 206.4 L 296.1 207.2 L 301.6 207.9 L 307.0 208.4 L 312.5 208.8 L 318.0 209.1 L 323.4 209.4 L 328.9 209.5 L 334.4 209.7 L 339.8 209.8 L 345.3 209.8 L 356.2 209.9 L 372.7 210.0 L 400.0 210.0"/>
    <path stroke-width="2.5" stroke-dasharray="7 4" d="M 50.0 210.0 L 55.5 209.7 L 60.9 208.9 L 66.4 207.5 L 71.9 205.7 L 77.3 203.3 L 82.8 200.4 L 88.3 197.2 L 93.8 193.5 L 99.2 189.5 L 104.7 185.2 L 110.2 180.6 L 115.6 175.9 L 121.1 171.0 L 126.6 166.0 L 132.0 161.0 L 137.5 156.1 L 143.0 151.2 L 148.4 146.5 L 153.9 141.9 L 159.4 137.6 L 164.8 133.5 L 170.3 129.8 L 175.8 126.4 L 181.2 123.4 L 186.7 120.7 L 192.2 118.5 L 197.7 116.7 L 203.1 115.3 L 208.6 114.3 L 214.1 113.8 L 219.5 113.6 L 225.0 113.9 L 230.5 114.6 L 235.9 115.6 L 241.4 117.0 L 246.9 118.7 L 252.3 120.7 L 257.8 122.9 L 263.3 125.4 L 268.8 128.2 L 274.2 131.0 L 279.7 134.1 L 285.2 137.2 L 290.6 140.5 L 296.1 143.8 L 301.6 147.1 L 307.0 150.5 L 312.5 153.9 L 318.0 157.2 L 323.4 160.4 L 328.9 163.6 L 334.4 166.8 L 339.8 169.8 L 345.3 172.7 L 350.8 175.5 L 356.2 178.2 L 361.7 180.7 L 367.2 183.2 L 372.7 185.4 L 378.1 187.6 L 383.6 189.6 L 389.1 191.5 L 394.5 193.3 L 400.0 194.9"/>
    <g stroke-width="1" stroke-dasharray="2 3">
      <line x1="142.3" y1="34.1" x2="142.3" y2="210"/>
      <line x1="154.1" y1="39.6" x2="154.1" y2="210"/>
      <line x1="163.0" y1="49.9" x2="163.0" y2="210"/>
    </g>
    <g stroke-width="1">
      <line x1="137.5" y1="210" x2="137.5" y2="215"/>
      <line x1="225.0" y1="210" x2="225.0" y2="215"/>
      <line x1="312.5" y1="210" x2="312.5" y2="215"/>
      <line x1="400.0" y1="210" x2="400.0" y2="215"/>
    </g>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="56" y="20">frazione di molecole</text>
    <text x="46" y="228">0</text>
    <text x="127" y="228">400</text>
    <text x="215" y="228">800</text>
    <text x="300" y="228">1200</text>
    <text x="388" y="228">1600</text>
    <text x="300" y="246">velocità (m/s)</text>
    <text x="182" y="40">300 K</text>
    <text x="232" y="104">1000 K</text>
    <text x="112" y="196" font-size="10">u<tspan dy="3" font-size="8">mp</tspan></text>
    <text x="166" y="196" font-size="10">u<tspan dy="3" font-size="8">rms</tspan></text>
  </g>
</svg>
<figcaption>Distribuzione delle velocità delle molecole di N₂ a 300 K (linea continua) e a 1000 K (tratteggio). Le linee verticali sottili segnano, a 300 K, la velocità più probabile, quella media e quella quadratica media.</figcaption>
</figure>

### 5.2 Tre velocità caratteristiche

Dalla curva si leggono tre velocità diverse, tutte proporzionali a $\sqrt{RT/M}$.

| Simbolo | Nome | Che cosa indica | Formula |
| --- | --- | --- | --- |
| $u_{mp}$ | velocità più probabile | il massimo della curva: la velocità posseduta dal maggior numero di molecole | $\sqrt{2RT/M}$ |
| $u_{av}$ | velocità media | la media aritmetica delle velocità di tutte le molecole | $\sqrt{8RT/(\pi M)}$ |
| $u_{rms}$ | velocità quadratica media | la radice della media dei quadrati: la velocità che corrisponde all'energia cinetica media | $\sqrt{3RT/M}$ |

La curva non è simmetrica: sale ripida da zero e scende lentamente, con una lunga coda verso le alte velocità. Le poche molecole molto veloci pesano di più nella media dei quadrati che nella media semplice, e per questo vale sempre:

$$u_{mp} < u_{av} < u_{rms}$$

I tre valori stanno nel rapporto fisso 1 : 1,13 : 1,22. Per l'azoto a 300 K sono circa 422, 476 e 517 m/s.

### 5.3 L'effetto della temperatura e della massa molare

- **Al crescere di $T$** la curva si abbassa, si allarga e si sposta verso destra. Diminuiscono le molecole lente, aumentano quelle veloci e crescono tutte e tre le velocità caratteristiche. L'area sotto la curva resta la stessa, perché il numero totale di molecole non cambia.
- **Al crescere di $M$**, a temperatura fissata, la curva si stringe e si sposta verso sinistra: un gas pesante ha velocità più basse e meno disperse. Per dare all'ossigeno la stessa distribuzione dell'idrogeno bisogna moltiplicare la temperatura per il rapporto delle masse molari, cioè per 16.

La coda ad alta velocità conta più di quanto sembri. Molti fenomeni chimici dipendono non dalla molecola media ma dalla frazione di molecole che superano una certa soglia di energia: è il caso della velocità delle reazioni (vedi [Cinetica chimica](../chimica/24-cinetica-chimica.md)) e dell'evaporazione dei liquidi (vedi [Stato liquido](../chimica/18-stato-liquido.md)).

## 6. Le leggi dei gas viste dalle molecole

L'equazione $PV = \tfrac13 N m \overline{v^2}$ spiega ciascuna legge empirica con il comportamento delle molecole.

- **Boyle (T costante, V aumenta).** L'energia cinetica media non cambia, quindi ogni urto è forte come prima. Ma le molecole devono percorrere più strada per raggiungere le pareti e le pareti sono più grandi: ogni centimetro quadrato riceve meno colpi al secondo, e la pressione cala.
- **Gay-Lussac (V costante, T aumenta).** Le molecole vanno più veloci: colpiscono le pareti più spesso e ogni colpo trasferisce più quantità di moto. Tutti e due gli effetti fanno salire la pressione.
- **Charles (P costante, T aumenta).** Gli urti diventano più frequenti e più forti. L'unico modo per mantenere la stessa pressione è che il gas si espanda, diradando i colpi sulle pareti.
- **Avogadro (T e P costanti, aumenta n).** Più molecole significano più urti. Per tenere la pressione costante il volume deve crescere in proporzione al numero di molecole.
- **Dalton (miscele).** Nel modello le molecole non si attraggono e non si respingono: ciascun gas colpisce le pareti come se gli altri non ci fossero, e le pressioni parziali si sommano.

## 7. Urti fra molecole e cammino libero medio

Le molecole non viaggiano indisturbate da una parete all'altra: si urtano di continuo fra loro. La distanza media percorsa fra due urti successivi si chiama **cammino libero medio**. Per l'azoto a 25 °C e 1 atm è circa 70 nm, poco meno di 200 volte il diametro di una molecola, e ogni molecola subisce circa 7·10⁹ urti al secondo.

Il cammino libero medio cresce quando la pressione diminuisce, perché le molecole sono più rade. Nel vuoto spinto di un acceleratore o di un microscopio elettronico arriva a chilometri: una molecola colpisce le pareti molto prima di incontrare un'altra molecola.

## 8. Effusione e diffusione: la legge di Graham

### 8.1 Due fenomeni da distinguere

- La **diffusione** è il mescolamento spontaneo di due gas fino a formare una miscela omogenea: l'odore di una moka che sale dalla cucina e raggiunge le altre stanze.
- L'**effusione** è la fuga delle molecole di un gas da un recipiente attraverso un foro molto piccolo, verso una zona a pressione più bassa: un pneumatico che perde aria da un forellino, o un palloncino di gomma che dopo qualche giorno si affloscia.

### 8.2 La legge di Graham

Thomas Graham (1805-1869) misurò la velocità con cui gas diversi passano attraverso fori sottili e trovò che è inversamente proporzionale alla radice quadrata della loro massa molare. Per due gas alla stessa temperatura e pressione:

$$\frac{v_1}{v_2} = \sqrt{\frac{M_2}{M_1}}$$

La legge è una conseguenza diretta di $u_{rms} = \sqrt{3RT/M}$: una molecola leggera arriva al foro più spesso di una pesante e quindi esce prima. È anche il motivo per cui un palloncino di elio si sgonfia molto più in fretta di uno gonfiato ad aria.

La velocità di effusione si può esprimere come volume uscito nell'unità di tempo. Se invece si misura il **tempo** necessario perché esca lo stesso volume, il rapporto si inverte: il gas più pesante impiega più tempo.

$$\frac{t_1}{t_2} = \sqrt{\frac{M_1}{M_2}}$$

### 8.3 Perché la diffusione è lenta

Le molecole si muovono a centinaia di metri al secondo, eppure un odore impiega secondi o minuti per attraversare una stanza. La ragione sono gli urti del §7: a ogni collisione la molecola cambia direzione, e il suo percorso diventa una passeggiata casuale che avanza pochissimo nonostante la grande velocità. A parità di condizioni, però, anche la diffusione è più rapida per i gas leggeri, sempre con la dipendenza da $1/\sqrt M$.

### Esempio svolto

**Testo.** In un tubo di vetro lungo 1,00 m si infila contemporaneamente, a un'estremità, un batuffolo imbevuto di ammoniaca concentrata e, all'altra, uno imbevuto di acido cloridrico concentrato. I due gas si incontrano e formano un anello bianco di cloruro d'ammonio:

**NH₃(g) + HCl(g) → NH₄Cl(s)**

A che distanza dall'estremità dell'ammoniaca si forma l'anello?

**Svolgimento.**

Le distanze percorse nello stesso tempo stanno nel rapporto delle velocità:

$$\frac{d_{NH_3}}{d_{HCl}} = \sqrt{\frac{M_{HCl}}{M_{NH_3}}} = \sqrt{\frac{36{,}46}{17{,}03}} = 1{,}463$$

Con $d_{NH_3} + d_{HCl} = 1{,}00$ m:

$$d_{NH_3} = \frac{1{,}463}{1 + 1{,}463} \times 1{,}00 \text{ m} = 0{,}594 \text{ m}$$

**Risultato.** L'anello compare a circa 59 cm dall'estremità dell'ammoniaca, cioè più vicino a quella dell'acido. Nella prova reale la posizione si scosta un po' dal valore calcolato, perché i due gas diffondono nell'aria del tubo invece di effondere nel vuoto, ma il verso dell'effetto è quello previsto dalla legge di Graham: il gas più leggero fa più strada.

## 9. Separare gli isotopi: l'arricchimento dell'uranio

L'uranio naturale contiene lo 0,72 % di ²³⁵U, l'isotopo che si scinde nei reattori nucleari, e il 99,28 % di ²³⁸U. Le centrali ad acqua leggera usano uranio arricchito al 3-5 % di ²³⁵U. I due isotopi hanno le stesse proprietà chimiche, quindi non si separano con una reazione: bisogna sfruttare la piccola differenza di massa.

Il composto usato è l'**esafluoruro di uranio**, UF₆, uno dei pochi composti dell'uranio che diventa gas a temperature basse (a pressione atmosferica sublima già a 56 °C). Il fluoro ha un solo isotopo naturale, quindi la differenza di massa fra le molecole dipende solo dall'uranio.

### Esempio svolto

**Testo.** Calcola il fattore di separazione per l'effusione di ²³⁵UF₆ rispetto a ²³⁸UF₆ e stima quanti stadi ideali servono per portare l'uranio dallo 0,72 % al 3,0 % di ²³⁵U.

**Svolgimento.**

Masse molari: ²³⁵UF₆ $= 235{,}04 + 6 \times 19{,}00 = 349{,}04$ g/mol; ²³⁸UF₆ $= 238{,}05 + 6 \times 19{,}00 = 352{,}05$ g/mol.

$$\alpha = \sqrt{\frac{352{,}05}{349{,}04}} = 1{,}0043$$

In ogni stadio il rapporto fra ²³⁵U e ²³⁸U aumenta al massimo di un fattore $\alpha$. Il rapporto iniziale è $0{,}72/99{,}28 = 0{,}00725$, quello finale $3{,}0/97{,}0 = 0{,}0309$. Dopo $s$ stadi:

$$0{,}00725 \times \alpha^s = 0{,}0309 \quad\Rightarrow\quad s = \frac{\ln(0{,}0309/0{,}00725)}{\ln 1{,}0043} \approx 340$$

**Risultato.** Ogni passaggio arricchisce di appena lo 0,43 % e servono circa 340 stadi in serie. Gli impianti reali, che non lavorano in condizioni ideali, ne richiedono ancora di più.

L'effusione attraverso membrane porose è stata il primo metodo industriale, ma consuma moltissima energia. Oggi si usa quasi solo la **centrifuga a gas**: cilindri che ruotano a velocità altissime, collegati in serie e in parallelo. La forza centrifuga spinge le molecole più pesanti, con ²³⁸U, verso la parete esterna, mentre quelle più leggere, più ricche di ²³⁵U, restano vicino all'asse e vengono raccolte da lì. Ogni centrifuga separa molto meglio di uno stadio di effusione, e ne bastano poche decine in serie.

---

## Esercizi

### Teoria cinetica

1. Calcola $u_{rms}$ dell'elio e dell'azoto a 300 K. Qual è il rapporto fra le due velocità?

    ??? question "Soluzione"
        He: $u_{rms} = \sqrt{3 \times 8{,}314 \times 300 / 0{,}004003} \approx 1370$ m/s. N₂: $\sqrt{3 \times 8{,}314 \times 300 / 0{,}02802} \approx 517$ m/s. Il rapporto è $\sqrt{28{,}0/4{,}00} \approx 2{,}65$.

2. Alla stessa temperatura, quale gas ha energia cinetica media maggiore, H₂ o O₂? E quale ha velocità media maggiore?

    ??? question "Soluzione"
        L'energia cinetica media è la stessa, perché dipende solo dalla temperatura. La velocità è maggiore per H₂, di un fattore $\sqrt{32/2} = 4$.

3. Calcola la velocità quadratica media delle molecole di Cl₂ a 0 °C.

    ??? question "Soluzione"
        $u_{rms} = \sqrt{3 \times 8{,}314 \times 273{,}15 / 0{,}07090} \approx 310$ m/s.

4. A quale temperatura gli atomi di neon hanno una velocità quadratica media di 500 m/s?

    ??? question "Soluzione"
        $T = \dfrac{u_{rms}^2 M}{3R} = \dfrac{500^2 \times 0{,}02018}{3 \times 8{,}314} \approx 202$ K, cioè circa −71 °C.

5. Un campione di gas viene scaldato da 0 °C a 100 °C. Di quanto aumentano l'energia cinetica media e la velocità quadratica media delle molecole?

    ??? question "Soluzione"
        L'energia cinetica media è proporzionale a $T$: aumenta di un fattore $373{,}15/273{,}15 = 1{,}37$. La velocità è proporzionale a $\sqrt T$: aumenta di un fattore $\sqrt{1{,}37} \approx 1{,}17$. Raddoppiare i gradi Celsius non raddoppia né l'una né l'altra.

6. Negli strati più alti dell'atmosfera la temperatura arriva a circa 1000 K. Calcola $u_{rms}$ di H₂ e di N₂ a quella temperatura e confrontala con la velocità di fuga dalla Terra, 11,2 km/s. Perché nel corso di miliardi di anni la Terra ha perso quasi tutto l'idrogeno e l'elio liberi, ma non l'azoto?

    ??? question "Soluzione"
        H₂: $\sqrt{3 \times 8{,}314 \times 1000 / 0{,}002016} \approx 3520$ m/s. N₂: $\sqrt{3 \times 8{,}314 \times 1000 / 0{,}02802} \approx 943$ m/s. Nessuna delle due arriva a 11,2 km/s, ma la distribuzione di Maxwell-Boltzmann ha una lunga coda: per l'idrogeno, che ha velocità medie già alte, una piccola frazione di molecole supera la velocità di fuga e si disperde nello spazio, e su tempi lunghissimi la perdita diventa totale. Per l'azoto la velocità di fuga è più di dieci volte $u_{rms}$ e la frazione di molecole così veloci è trascurabile.

### Effusione e diffusione

1. Un gas sconosciuto effonde a una velocità pari alla metà di quella dell'elio, nelle stesse condizioni. Qual è la sua massa molare?

    ??? question "Soluzione"
        $\dfrac{v_X}{v_{He}} = \sqrt{\dfrac{4{,}00}{M_X}} = \dfrac12 \Rightarrow M_X = 16{,}0$ g/mol. Potrebbe essere metano, CH₄.

2. Un certo volume di un gas impiega 2,91 volte il tempo che impiega lo stesso volume di H₂ a uscire dallo stesso foro. Qual è la massa molare del gas? Di quale gas potrebbe trattarsi?

    ??? question "Soluzione"
        $\dfrac{t_X}{t_{H_2}} = \sqrt{\dfrac{M_X}{M_{H_2}}} \Rightarrow M_X = 2{,}016 \times 2{,}91^2 \approx 17{,}1$ g/mol. È compatibile con l'ammoniaca, NH₃ (17,03 g/mol).

3. Da un piccolo foro escono 1,00 L di O₂ in 30,0 s. Quanto tempo serve perché esca lo stesso volume di SO₂, nelle stesse condizioni?

    ??? question "Soluzione"
        $t_{SO_2} = 30{,}0 \times \sqrt{\dfrac{64{,}07}{32{,}00}} \approx 42{,}4$ s.

4. Il cloro naturale contiene due isotopi, ³⁵Cl e ³⁷Cl. Calcola il fattore di separazione per l'effusione fra ³⁵Cl₂ (69,94 g/mol) e ³⁷Cl₂ (73,93 g/mol) e confrontalo con quello dell'uranio. Perché la separazione per effusione funziona meglio con gli elementi leggeri?

    ??? question "Soluzione"
        $\alpha = \sqrt{73{,}93/69{,}94} \approx 1{,}028$, circa sei volte più dello 0,43 % dell'uranio. Il fattore dipende dal rapporto fra le masse: una differenza di due unità pesa molto su molecole di 70 g/mol e pochissimo su molecole di 350 g/mol. Per gli isotopi dell'idrogeno il rapporto fra D₂ e H₂ è quasi 2 e la separazione è molto più facile.

5. Le molecole di un profumo si muovono a qualche centinaio di metri al secondo. Perché allora l'odore impiega qualche minuto ad attraversare una stanza senza correnti d'aria?

    ??? question "Soluzione"
        Perché ogni molecola urta miliardi di volte al secondo le molecole dell'aria e cambia direzione a ogni urto: il suo percorso è una passeggiata casuale che avanza molto lentamente rispetto alla velocità con cui la molecola si muove.

### Riepilogo sui gas

1. La benzina si può approssimare come ottano puro, C₈H₁₈ (densità 0,703 g/mL). La combustione completa è:

    **2 C₈H₁₈(l) + 25 O₂(g) → 16 CO₂(g) + 18 H₂O(g)**

    Per bruciare 1,00 L di ottano, quanti litri di O₂ e quanti metri cubi d'aria servono, misurati a 25 °C e 1 bar (volume molare 24,79 L/mol, aria al 21 % in volume di O₂)? Quanti litri di CO₂ si producono nelle stesse condizioni?

    ??? question "Soluzione"
        Massa: 703 g; moli di ottano: $703/114{,}23 = 6{,}15$ mol. O₂: $6{,}15 \times 25/2 = 76{,}9$ mol, cioè $76{,}9 \times 24{,}79 \approx 1{,}91 \cdot 10^3$ L. Aria: $1{,}91 \cdot 10^3 / 0{,}21 \approx 9{,}08 \cdot 10^3$ L, cioè circa 9,1 m³. CO₂: $6{,}15 \times 16/2 = 49{,}2$ mol, cioè circa $1{,}22 \cdot 10^3$ L. La combustione è un'ossidoriduzione molto esotermica: l'acqua si forma come vapore e condensa solo quando i gas di scarico si raffreddano.

2. Una bomboletta spray chiusa viene lasciata al sole. Spiega con la teoria cinetica le due ragioni per cui la pressione interna aumenta.

    ??? question "Soluzione"
        Il volume e il numero di molecole restano gli stessi, ma la temperatura cresce e con essa la velocità delle molecole. Le molecole colpiscono le pareti più spesso, e ogni urto trasferisce più quantità di moto. Tutte e due le cose fanno salire la pressione, che è proporzionale alla temperatura assoluta (legge di Gay-Lussac).

---

!!! note "Vedi anche"
    - [Lo stato gassoso](../chimica/15-stato-gassoso.md) — le leggi empiriche che la teoria cinetica spiega.
    - [Forze intermolecolari](../chimica/17-forze-intermolecolari.md) — le attrazioni che il modello ideale trascura.
    - [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md) — la solubilità dei gas e la legge di Henry.
    - [Cinetica chimica](../chimica/24-cinetica-chimica.md) — urti efficaci e frazione di molecole sopra la soglia di energia.
