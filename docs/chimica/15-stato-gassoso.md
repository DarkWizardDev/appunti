# Lo stato gassoso

Il gas è lo stato della materia più semplice da descrivere: le particelle sono lontane e interagiscono pochissimo, e il comportamento di gas molto diversi segue le stesse leggi. Bastano quattro grandezze, pressione, volume, temperatura e quantità, legate da un'unica equazione. Questo capitolo parte dagli stati di aggregazione, definisce con cura le grandezze e le loro unità, ricava le leggi dei gas ideali e infine mostra quando e perché i gas reali se ne discostano.

!!! note "Prerequisiti"
    - [Mole e formule](../chimica/02-mole-e-formule.md): mole, massa molare.
    - [Equazioni e stechiometria](../chimica/03-equazioni-e-stechiometria.md): rapporti stechiometrici, combustioni.

---

## 1. Gli stati di aggregazione

Gli stati della materia sono quattro: **solido**, **liquido**, **gas** e **plasma**, in ordine di energia crescente. Per passare dal solido al liquido e al gas bisogna fornire energia, che serve a vincere le forze di attrazione fra le particelle. Più la temperatura è alta, più le particelle si muovono e meno contano le interazioni fra loro.

| Stato | Particelle | Forma | Volume |
| --- | --- | --- | --- |
| Solido | vicine, quasi ferme (vibrano intorno a posizioni fisse), forti interazioni | propria | proprio |
| Liquido | vicine ma libere di muoversi e di scorrere le une sulle altre; interazioni a corto raggio | del contenitore | proprio, varia poco con la temperatura |
| Gas | lontane, in moto caotico, interazioni trascurabili | del contenitore | del contenitore; molto comprimibile |
| Plasma | gas in gran parte ionizzato: ioni, elettroni liberi, atomi neutri ed eccitati | del contenitore | del contenitore |

Solidi e liquidi sono **stati condensati**: le particelle sono a contatto. Un solido può essere cristallino o amorfo (vedi [Legame metallico e solidi](../chimica/14-legame-metallico-e-solidi.md#4-solidi-cristallini-e-amorfi)).

### 1.1 Il plasma

Il plasma è un **gas ionizzato**, nel complesso elettricamente neutro, fatto di ioni positivi, elettroni liberi e atomi neutri nello stato fondamentale o eccitato. È un ambiente molto energetico.

- **Plasmi ad alta temperatura**: l'interno delle stelle.
- **Plasmi a bassa temperatura**: gas a bassa pressione fortemente ionizzati, come nelle aurore polari o nelle lampade al neon.

In laboratorio un plasma si accende applicando una scarica elettrica a un gas a bassa pressione: l'energia elettrica ionizza alcuni atomi e ne eccita altri. Le torce al plasma depositano un'energia altissima in una zona piccolissima, senza riscaldare ciò che sta sotto: per questo si usano per modificare la superficie dei materiali e, in medicina, per trattare lesioni superficiali della pelle.

### 1.2 Gas e vapore

Quando si dice che una sostanza è solida, liquida o gassosa ci si riferisce, salvo indicazione diversa, alle condizioni ambiente. Una sostanza liquida o solida in condizioni ambiente può comunque esistere allo stato aeriforme, che allora si chiama **vapore**: l'acqua esiste come ghiaccio, acqua liquida e vapore acqueo. La distinzione rigorosa fra gas e vapore si basa sulla temperatura critica (sezione 8.4).

Sono gassosi in condizioni ambiente i gas nobili (He, Ne, Ar, Kr, Xe, Rn, monoatomici), alcuni elementi biatomici (H₂, N₂, O₂, F₂, Cl₂) e molti composti molecolari leggeri (CO, CO₂, NH₃, CH₄, H₂S, HCl, NO₂…).

---

## 2. Le grandezze che descrivono un gas

Un gas contiene un numero enorme di particelle, che non si possono descrivere una per una. Servono grandezze macroscopiche, le **variabili di stato**: **pressione**, **volume**, **temperatura** e **quantità di sostanza** (numero di moli). Le leggi dei gas sono relazioni fra queste quattro grandezze.

!!! warning "Attenzione: le unità di misura"
    In chimica si usano spesso unità diverse da quelle del Sistema Internazionale: il litro per il volume, l'atmosfera per la pressione. Trascurare le unità, o mescolarle, è il modo più sicuro di sbagliare un esercizio sui gas.

### 2.1 Il volume

| Unità | Equivalenza |
| --- | --- |
| metro cubo (SI) | 1 m³ = 1000 L |
| decimetro cubo | 1 dm³ = 1 L |
| centimetro cubo | 1 cm³ = 1 mL |
| millimetro cubo | 1 mm³ = 1 μL (microlitro) |

### 2.2 La pressione

La **pressione** di un gas è la forza per unità di superficie che le particelle esercitano sulle pareti del contenitore con i loro urti:

$$
P = \frac{F}{A} \qquad 1\ \text{Pa} = 1\ \text{N/m}^2 \qquad 1\ \text{bar} = 10^{5}\ \text{Pa}
$$

**L'esperienza di Torricelli.** Anche l'aria ha un peso: su ogni superficie preme la colonna d'aria che le sta sopra. Evangelista Torricelli (1608-1647) riempì di mercurio un tubo di vetro chiuso a un'estremità e lo capovolse in una vaschetta di mercurio. Il mercurio nel tubo scese solo in parte, lasciando in cima il vuoto, e si fermò a 760 mm sopra la superficie della vaschetta. A sostenere la colonna è la pressione dell'aria sulla superficie libera del mercurio. La pressione atmosferica standard, al livello del mare, è proprio quella che sostiene 760 mm di mercurio:

$$
P = \rho\,g\,h = 13{,}6 \times 10^{3}\ \text{kg/m}^3 \times 9{,}81\ \text{m/s}^2 \times 0{,}760\ \text{m} \approx 1{,}01 \times 10^{5}\ \text{Pa}
$$

!!! tip "Da ricordare: le equivalenze"
    1 atm = 760 mmHg = 760 Torr = 101 325 Pa ≈ 1,013 bar

    1 mmHg = 1 Torr

Il mercurio si usa perché è molto denso (13,6 g/cm³), e la colonna resta corta. Con l'acqua, 13,6 volte meno densa, la stessa pressione sostiene una colonna 13,6 volte più alta, circa 10,3 m.

### 2.3 La temperatura

La **temperatura** indica in quale verso fluirà il calore: spontaneamente il calore passa sempre dal corpo a temperatura più alta a quello a temperatura più bassa. A livello microscopico la temperatura è legata all'energia cinetica media delle particelle (vedi [Teoria cinetica dei gas](../chimica/16-teoria-cinetica-dei-gas.md)).

!!! warning "Attenzione: temperatura e calore non sono la stessa cosa"
    Il **calore** è energia in transito fra due corpi; la **temperatura** dice in che verso il calore fluirà. Un iceberg contiene molta più energia termica di una tazza di tè, ma ha una temperatura più bassa: messi a contatto, è il tè a cedere calore.

I termometri sfruttano la dilatazione di un fluido con la temperatura. Il termometro a mercurio si può usare fra −38,8 °C e 356,7 °C, le temperature di fusione e di ebollizione del mercurio.

| Scala | Fusione del ghiaccio | Ebollizione dell'acqua | Note |
| --- | --- | --- | --- |
| Celsius (Anders Celsius, 1701-1744) | 0 °C | 100 °C | 100 gradi fra i due punti |
| Fahrenheit (Daniel G. Fahrenheit, 1686-1736) | 32 °F | 212 °F | 180 gradi fra gli stessi punti; lo zero corrisponde a una miscela frigorifera di ghiaccio, acqua e cloruro d'ammonio |
| Kelvin, assoluta (Lord Kelvin, 1824-1907) | 273,15 K | 373,15 K | lo zero è lo zero assoluto, −273,15 °C |

$$
T(\text{K}) = t(°\text{C}) + 273{,}15 \qquad t(°\text{C}) = \tfrac59\,[t(°\text{F}) - 32]
$$

Un grado Celsius e un kelvin hanno la stessa ampiezza: una **differenza** di temperatura ha lo stesso valore nelle due scale.

!!! info "Approfondimento: lo zero assoluto e il kelvin"
    Classicamente, allo zero assoluto le particelle sarebbero del tutto ferme. In meccanica quantistica conservano un moto minimo residuo: allo zero assoluto l'energia è la minima possibile, non nulla. Lo zero assoluto non si può raggiungere, solo avvicinare. Fino al 2019 il kelvin era definito come 1/273,16 della temperatura del punto triplo dell'acqua (0,01 °C); oggi è definito fissando il valore della costante di Boltzmann, $k = 1{,}380649 \times 10^{-23}$ J/K. In pratica non cambia nulla.

---

## 3. Il modello del gas ideale

!!! tip "Da ricordare: le ipotesi del gas ideale"
    - Le particelle si muovono in modo continuo e caotico.
    - Il volume proprio delle particelle è trascurabile rispetto al volume del recipiente: sono **puntiformi**, con massa ma senza volume.
    - Fra le particelle **non ci sono interazioni**, salvo gli urti.
    - Gli urti sono **perfettamente elastici**: cambiano la direzione del moto, ma l'energia cinetica totale si conserva.

I gas reali non sono così: le molecole hanno un volume proprio e si attraggono. Un gas reale si avvicina al comportamento ideale ad **alta temperatura** (le particelle sono così veloci che le attrazioni contano poco) e a **bassa pressione** (le particelle sono poche e lontane, e il loro volume è trascurabile rispetto a quello del recipiente). A 1 atm e temperatura ambiente quasi tutti i gas si comportano in buona approssimazione da gas ideali.

---

## 4. Le leggi dei gas

Le leggi dei gas sono relazioni sperimentali: osservano come cambia una grandezza quando se ne varia un'altra, tenendo fisse le rimanenti. Sono legate ai nomi di Robert Boyle (1627-1691), Jacques Charles (1746-1823), Joseph Gay-Lussac (1778-1850) e Amedeo Avogadro (1776-1856).

### 4.1 La legge di Boyle (isoterma)

!!! tip "Da ricordare"
    A temperatura costante, il volume di una data quantità di gas è inversamente proporzionale alla pressione:

    $$
    P\,V = \text{costante} \qquad P_1 V_1 = P_2 V_2 \quad (T, n \text{ costanti})
    $$

Se si dimezza il volume di un gas in un cilindro, le stesse particelle hanno a disposizione metà dello spazio: urtano le pareti il doppio delle volte, e la pressione raddoppia. Il grafico di $P$ in funzione di $V$ è un ramo di iperbole, detto **isoterma**; a temperatura più alta l'iperbole si sposta verso l'alto, perché a parità di volume le particelle più veloci urtano più spesso e più forte.

Respirare è un'applicazione continua della legge di Boyle: inspirando il diaframma aumenta il volume dei polmoni, la pressione interna scende sotto quella esterna e l'aria entra; espirando avviene il contrario.

### Esempio svolto

**Testo.** Un palloncino contiene 3,0 L d'aria a livello del mare (1,0 bar). Un subacqueo lo porta a 15 m di profondità. Che volume occupa, a temperatura costante?

**Svolgimento.**

1. Ogni 10 m d'acqua aggiungono circa 1 bar: $\rho g h = 1000 \times 9{,}81 \times 10 \approx 0{,}98 \times 10^{5}$ Pa. A 15 m la pressione è quella atmosferica più 1,5 bar: $P_2 = 2{,}5$ bar.
2. $V_2 = P_1 V_1 / P_2 = 1{,}0 \times 3{,}0 / 2{,}5 = 1{,}2$ L.

**Risultato.** 1,2 L: il volume si riduce a meno della metà. Al contrario, l'aria trattenuta nei polmoni si espande risalendo: per questo un subacqueo non deve mai risalire trattenendo il fiato.

### 4.2 La legge di Charles (isobara)

!!! tip "Da ricordare"
    A pressione costante, il volume di una data quantità di gas è direttamente proporzionale alla **temperatura assoluta**:

    $$
    V = \text{costante} \cdot T \qquad \frac{V_1}{T_1} = \frac{V_2}{T_2} \quad (P, n \text{ costanti; } T \text{ in kelvin})
    $$

Con la temperatura in gradi Celsius la legge si scrive

$$
V(t) = V_0\,(1 + \alpha\,t) \qquad \alpha = 3{,}661 \times 10^{-3}\ °\text{C}^{-1} \approx \tfrac{1}{273}\ °\text{C}^{-1}
$$

dove $V_0$ è il volume a 0 °C e $\alpha$ il **coefficiente di dilatazione** dei gas, uguale per tutti i gas ideali. In gradi Celsius il grafico è una retta che **non** passa per l'origine; prolungandola, il volume si annullerebbe a $t = -1/\alpha = -273{,}15$ °C, lo zero assoluto. In realtà ogni gas liquefa prima: l'azoto a −196 °C, l'idrogeno a −253 °C.

!!! warning "Attenzione: sempre la temperatura in kelvin"
    La proporzionalità vale solo con la temperatura assoluta. Scaldando un gas da 10 °C a 20 °C la temperatura in Celsius raddoppia, ma il volume aumenta solo del 3,5%: in kelvin si passa da 283 a 293 K. Negli esercizi sui gas la temperatura va **sempre** convertita in kelvin.

Un esperimento classico: un palloncino immerso nell'azoto liquido si sgonfia vistosamente, perché il gas si raffredda e il suo volume si riduce; tirato fuori, si scalda e torna a gonfiarsi. Un palloncino portato in aereo, invece, si gonfia in volo perché in cabina la pressione è più bassa che a terra: quella è la legge di Boyle, non di Charles.

### 4.3 La legge di Gay-Lussac (isocora)

!!! tip "Da ricordare"
    A volume costante, la pressione di una data quantità di gas è direttamente proporzionale alla temperatura assoluta:

    $$
    P = \text{costante} \cdot T \qquad \frac{P_1}{T_1} = \frac{P_2}{T_2} \quad (V, n \text{ costanti; } T \text{ in kelvin})
    $$

In gradi Celsius, $P(t) = P_0(1 + \alpha t)$, con lo stesso $\alpha$. A 0 K la pressione si annullerebbe: senza energia cinetica le particelle non urterebbero le pareti.

È il motivo per cui le bombolette spray portano l'avvertenza «non esporre a temperature superiori a 50 °C»: il volume è fisso, e scaldandole la pressione interna cresce.

!!! warning "Attenzione ai nomi"
    Sulla legge volume-temperatura c'è una disputa di priorità fra Charles e Gay-Lussac, e in alcuni testi le due leggi si chiamano prima e seconda legge di Gay-Lussac. Per non confondersi conviene ricordarle per quello che tengono costante: **isoterma** (T), **isobara** (P), **isocora** (V).

### 4.4 La legge di Avogadro

!!! tip "Da ricordare: il principio di Avogadro"
    Volumi uguali di gas diversi, nelle stesse condizioni di temperatura e pressione, contengono lo stesso numero di molecole. A $T$ e $P$ costanti il volume è proporzionale al numero di moli:

    $$
    V = \text{costante} \cdot n \qquad \frac{V_1}{n_1} = \frac{V_2}{n_2} \quad (T, P \text{ costanti})
    $$

La legge spiega i rapporti semplici fra i volumi dei gas che reagiscono, osservati sperimentalmente. Nella sintesi dell'ammoniaca

N₂(g) + 3 H₂(g) → 2 NH₃(g)

1 L di azoto reagisce con 3 L di idrogeno e dà 2 L di ammoniaca, tutti misurati nelle stesse condizioni: per i gas, **i coefficienti stechiometrici sono anche rapporti in volume**.

### 4.5 Riepilogo

| Legge | Costanti | Relazione | Forma pratica | Grafico |
| --- | --- | --- | --- | --- |
| Boyle (isoterma) | T, n | V ∝ 1/P | P₁V₁ = P₂V₂ | iperbole nel piano P-V |
| Charles (isobara) | P, n | V ∝ T | V₁/T₁ = V₂/T₂ | retta per l'origine nel piano V-T (K) |
| Gay-Lussac (isocora) | V, n | P ∝ T | P₁/T₁ = P₂/T₂ | retta per l'origine nel piano P-T (K) |
| Avogadro | T, P | V ∝ n | V₁/n₁ = V₂/n₂ | retta per l'origine nel piano V-n |

!!! info "Approfondimento: due storie di idrogeno"
    Il 1° dicembre 1783 Jacques Charles volò sopra Parigi con il primo pallone a idrogeno. Il dirigibile Hindenburg, lungo 245 m e riempito con circa 200 000 m³ di idrogeno, prese fuoco il 6 maggio 1937 mentre attraccava a Lakehurst, nel New Jersey, e fu distrutto in mezzo minuto: l'idrogeno è leggerissimo ma infiammabile. Da allora per i palloni e i dirigibili si usa l'elio, poco più pesante ma inerte.

---

## 5. L'equazione di stato dei gas ideali

Le leggi di Boyle, Charles e Avogadro dicono che $V \propto 1/P$, $V \propto T$, $V \propto n$. Combinandole, $V \propto nT/P$, cioè $PV/(nT)$ è costante. La conseguenza più importante della legge di Avogadro è che questa costante ha **lo stesso valore per tutti i gas**: è la **costante universale dei gas**, $R$.

!!! tip "Da ricordare: l'equazione di stato"
    $$
    P\,V = n\,R\,T
    $$

    Per due stati dello stesso gas: $\dfrac{P_1 V_1}{n_1 T_1} = \dfrac{P_2 V_2}{n_2 T_2}$.

| Valore di $R$ | Unità | Quando si usa |
| --- | --- | --- |
| 0,08206 | L·atm/(mol·K) | P in atm e V in litri: il caso più comune negli esercizi |
| 8,314 | J/(mol·K) = Pa·m³/(mol·K) | unità SI, e nelle formule con l'energia |
| 1,987 | cal/(mol·K) | calcoli in calorie |

!!! warning "Attenzione: R deve concordare con le unità"
    Con $R = 0{,}08206$ la pressione va in atmosfere e il volume in litri; con $R = 8{,}314$ la pressione va in pascal e il volume in metri cubi. La temperatura è sempre in kelvin. Usare atmosfere con 8,314, per esempio, dà risultati sbagliati di un fattore 100 o 1000.

### 5.1 Volume molare

| Condizioni | T | P | Volume molare di un gas ideale |
| --- | --- | --- | --- |
| Normali, NTP (dette anche STP) | 0 °C | 1 atm | 22,41 L/mol |
| Ambiente standard, SATP | 25 °C | 1 bar | 24,79 L/mol |

Il volume molare in condizioni normali si ricava dall'equazione di stato: $V = nRT/P = 1 \times 0{,}08206 \times 273{,}15 / 1 = 22{,}41$ L. Negli esercizi conviene sempre controllare a quali condizioni si riferisce un dato di volume. Una mole di elio (4,00 g), di azoto (28,0 g) o di metano (16,0 g) occupa lo stesso volume nelle stesse condizioni: stesse molecole, masse diverse.

### 5.2 La densità di un gas

Sostituendo $n = m/M$ nell'equazione di stato si ottiene la densità:

$$
P\,V = \frac{m}{M}\,R\,T \quad\Rightarrow\quad d = \frac{m}{V} = \frac{P\,M}{R\,T}
$$

La densità di un gas è proporzionale alla sua massa molare, aumenta con la pressione e diminuisce con la temperatura. Ne seguono due usi pratici.

- Misurando la densità di un gas sconosciuto se ne ricava la massa molare: $M = dRT/P$.
- Si capisce perché un gas sale o scende nell'aria: l'elio (4 g/mol) è più leggero dell'aria (29 g/mol, sezione 6.3), la CO₂ (44 g/mol) è più pesante e ristagna in basso. L'aria calda è meno densa di quella fredda: è il principio della mongolfiera.

### Esempio svolto

**Testo.** Un gas ha densità 2,86 g/L a 0 °C e 1 atm. Qual è la sua massa molare? Di quale gas potrebbe trattarsi?

**Svolgimento.**

1. $M = dRT/P = 2{,}86 \times 0{,}08206 \times 273{,}15 / 1{,}00 = 64{,}1$ g/mol.
2. Fra i gas comuni, 64 g/mol è la massa molare del diossido di zolfo SO₂ (32,07 + 2 × 16,00 = 64,07).

**Risultato.** M ≈ 64 g/mol: è compatibile con SO₂, che ha una densità più che doppia di quella dell'aria.

---

## 6. Le miscele di gas

Due o più gas che non reagiscono fra loro si mescolano sempre in ogni proporzione e formano una miscela omogenea. Una miscela gassosa è a tutti gli effetti una **soluzione gassosa**: il gas più abbondante fa da solvente, gli altri da soluti. In una miscela ideale ogni gas si comporta come se gli altri non ci fossero.

### 6.1 La legge di Dalton delle pressioni parziali

!!! tip "Da ricordare"
    La pressione totale di una miscela di gas ideali è la somma delle **pressioni parziali**, cioè delle pressioni che ciascun gas eserciterebbe se occupasse da solo l'intero volume:

    $$
    P_\text{tot} = P_1 + P_2 + P_3 + \dots \qquad P_i = \frac{n_i R T}{V}
    $$

    La pressione parziale di un componente è la pressione totale per la sua **frazione molare**:

    $$
    P_i = \chi_i\,P_\text{tot} \qquad \chi_i = \frac{n_i}{n_\text{tot}} \qquad \sum \chi_i = 1
    $$

John Dalton (1766-1844), lo stesso della teoria atomica, era daltonico, e fu il primo a descrivere scientificamente il difetto nella percezione dei colori, che da lui prende il nome.

### 6.2 La legge di Amagat

Il volume di una miscela gassosa, a una data temperatura e pressione, è la somma dei **volumi parziali** che i singoli componenti occuperebbero da soli nelle stesse condizioni:

$$
V_\text{tot} = V_1 + V_2 + V_3 + \dots \qquad \frac{V_i}{V_\text{tot}} = \chi_i
$$

È la legge di Dalton vista dai volumi: Dalton tiene fisso il volume e somma le pressioni, Amagat tiene fissa la pressione e somma i volumi. Per i gas ideali **frazione in volume e frazione molare coincidono**, ed è per questo che la composizione dei gas si dà di solito in percentuale in volume.

### 6.3 L'aria

| Componente | % in volume (aria secca) |
| --- | --- |
| N₂ | 78,08 |
| O₂ | 20,95 |
| Ar | 0,93 |
| CO₂ | circa 0,04 |
| Ne, He, CH₄, Kr, H₂… | tracce |

La pressione parziale dell'ossigeno a livello del mare è quindi $P_{\text{O}_2} = 0{,}21 \times 1$ atm $= 0{,}21$ atm.

La **massa molare media** dell'aria è la media delle masse molari dei componenti pesata sulle frazioni molari:

$$
M_\text{aria} = 0{,}781 \times 28{,}0 + 0{,}209 \times 32{,}0 + 0{,}0093 \times 39{,}9 + 0{,}0004 \times 44{,}0 \approx 29{,}0\ \text{g/mol}
$$

Un gas con massa molare minore di 29 g/mol è più leggero dell'aria (H₂, He, CH₄, NH₃); uno con massa maggiore è più pesante (CO₂, Cl₂, propano). La densità dell'aria a 0 °C e 1 atm è $29{,}0 / 22{,}41 = 1{,}29$ g/L.

### Esempio svolto

**Testo.** Una bombola da 5,00 L a 20 °C contiene 4,00 g di elio e 16,0 g di ossigeno (una miscela respiratoria). Calcola le frazioni molari, le pressioni parziali e la pressione totale.

**Svolgimento.**

1. $n_\text{He} = 4{,}00 / 4{,}00 = 1{,}00$ mol; $n_{\text{O}_2} = 16{,}0 / 32{,}0 = 0{,}500$ mol; $n_\text{tot} = 1{,}50$ mol.
2. $\chi_\text{He} = 1{,}00 / 1{,}50 = 0{,}667$; $\chi_{\text{O}_2} = 0{,}333$.
3. $P_\text{tot} = n_\text{tot} R T / V = 1{,}50 \times 0{,}08206 \times 293{,}15 / 5{,}00 = 7{,}22$ atm.
4. $P_\text{He} = 0{,}667 \times 7{,}22 = 4{,}81$ atm; $P_{\text{O}_2} = 0{,}333 \times 7{,}22 = 2{,}41$ atm.

**Risultato.** Pressione totale 7,22 atm, di cui 4,81 atm di elio e 2,41 atm di ossigeno. Notare che l'ossigeno è l'80% della massa ma solo un terzo delle moli: le pressioni parziali seguono le moli, non le masse.

---

## 7. La stechiometria con i gas

Nelle reazioni che coinvolgono gas, l'equazione di stato permette di passare dalle moli ai volumi e viceversa. Se tutti i gas sono misurati nelle stesse condizioni, per la legge di Avogadro i rapporti in volume coincidono con i rapporti fra i coefficienti.

### Esempio svolto

**Testo.** Calcola il volume d'aria, a 25 °C e 1,00 atm, necessario per bruciare completamente 1,00 kg di propano C₃H₈. L'aria contiene il 21,0% in volume di ossigeno.

**Svolgimento.**

1. Reazione bilanciata: C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O.
2. Moli di propano: $1000 / 44{,}10 = 22{,}68$ mol.
3. Moli di ossigeno: $5 \times 22{,}68 = 113{,}4$ mol.
4. L'ossigeno è il 21,0% delle moli dell'aria: $n_\text{aria} = 113{,}4 / 0{,}210 = 540{,}0$ mol.
5. $V = nRT/P = 540{,}0 \times 0{,}08206 \times 298{,}15 / 1{,}00 = 1{,}32 \times 10^{4}$ L.

**Risultato.** Servono circa 13,2 m³ d'aria per ogni chilogrammo di propano. Nella pratica si usa un eccesso d'aria, per essere sicuri che la combustione sia completa (vedi [Equazioni e stechiometria](../chimica/03-equazioni-e-stechiometria.md)).

---

## 8. I gas reali

### 8.1 Il fattore di comprimibilità

I gas reali si discostano dal comportamento ideale soprattutto a **bassa temperatura** e ad **alta pressione**, per due ragioni:

- fra le molecole esistono **forze di attrazione** (forze di van der Waals);
- le molecole hanno un **volume proprio**, che a pressioni alte non è più trascurabile rispetto al volume del recipiente.

La deviazione si misura con il **fattore di comprimibilità**:

$$
Z = \frac{P\,V}{n\,R\,T} \qquad Z = 1 \text{ per un gas ideale}
$$

| Condizione | Z | Perché |
| --- | --- | --- |
| Pressioni basse e medie | Z < 1 | Prevalgono le attrazioni: le molecole si avvicinano e il gas occupa meno volume di un gas ideale, è più comprimibile. |
| Pressioni alte | Z > 1 | Prevale il volume proprio delle molecole: le repulsioni a corto raggio si oppongono alla compressione. |
| Temperature alte | Z ≈ 1 o > 1 | L'energia cinetica rende trascurabili le attrazioni; resta solo l'effetto del volume proprio. |

Le deviazioni sono tanto più forti quanto più il gas è vicino alla condensazione. L'idrogeno, difficilissimo da liquefare, ha Z > 1 a quasi tutte le pressioni; azoto, metano e soprattutto CO₂, più facili da liquefare, scendono sotto 1 prima di risalire.

### 8.2 L'equazione di van der Waals

Johannes Diderik van der Waals (Nobel per la fisica 1910) fu il primo a tener conto del volume delle molecole e delle forze fra loro.

!!! tip "Da ricordare: l'equazione di van der Waals"
    $$
    \left(P + \frac{n^2 a}{V^2}\right)(V - n\,b) = n\,R\,T
    $$

- Il termine $n^2a/V^2$ corregge per l'**attrazione** fra le molecole. Una molecola che sta per urtare la parete è trattenuta verso l'interno dalle altre e urta con meno forza: la pressione misurata è minore di quella ideale, e per ritrovare la pressione «ideale» bisogna aggiungerle un termine. La costante $a$ è tanto più grande quanto più forti sono le attrazioni.
- Il termine $nb$ corregge per il **volume delle molecole** (covolume). Lo spazio davvero libero per il moto è il volume del recipiente meno quello occupato dalle molecole stesse.

| Gas | $a$ (L²·atm/mol²) | $b$ (L/mol) | $T_c$ (K) | $P_c$ (atm) |
| --- | --- | --- | --- | --- |
| He | 0,034 | 0,0237 | 5 | 2 |
| H₂ | 0,244 | 0,0266 | 33 | 13 |
| N₂ | 1,390 | 0,0391 | 126 | 34 |
| O₂ | 1,360 | 0,0318 | 154 | 50 |
| CH₄ | 2,253 | 0,0428 | 191 | 46 |
| CO₂ | 3,600 | 0,0427 | 304 | 73 |
| NH₃ | 4,170 | 0,0371 | 405 | 111 |
| H₂O | 5,464 | 0,0305 | 647 | 218 |
| Cl₂ | 6,490 | 0,0560 | 417 | 76 |

Valori piccoli di $a$ e $b$ indicano un gas vicino all'ideale: l'elio è il gas più ideale di tutti. Acqua e ammoniaca hanno $a$ grande perché le loro molecole si attraggono con il legame idrogeno (vedi [Forze intermolecolari](../chimica/17-forze-intermolecolari.md)). In generale $a$ cresce insieme alla temperatura critica: più forti le attrazioni, più facile liquefare il gas.

### Esempio svolto

**Testo.** Calcola la pressione di 2,00 mol di ammoniaca in un recipiente da 1,00 L a 350 K, prima come gas ideale e poi con l'equazione di van der Waals. Quanto vale Z?

**Svolgimento.**

1. Gas ideale: $P = nRT/V = 2{,}00 \times 0{,}08206 \times 350 / 1{,}00 = 57{,}4$ atm.
2. Van der Waals, risolta per P: $P = \dfrac{nRT}{V - nb} - \dfrac{n^2 a}{V^2}$.
3. $V - nb = 1{,}00 - 2{,}00 \times 0{,}0371 = 0{,}926$ L, quindi il primo termine vale $57{,}4 / 0{,}926 = 62{,}0$ atm.
4. $n^2 a / V^2 = 4{,}00 \times 4{,}17 / 1{,}00 = 16{,}7$ atm.
5. $P = 62{,}0 - 16{,}7 = 45{,}3$ atm; $Z = 45{,}3 / 57{,}4 = 0{,}79$.

**Risultato.** La pressione reale è circa 45 atm, il 21% in meno di quella ideale: per l'ammoniaca prevalgono nettamente le attrazioni.

### 8.3 Le isoterme della CO₂

Confrontando la CO₂ reale con il gas ideale si distinguono tre zone.

| Pressione | Che cosa succede |
| --- | --- |
| Bassa | Il covolume è trascurabile: per la CO₂ $b$ = 43 cm³/mol contro un volume molare di 22 400 cm³ in condizioni normali. Le molecole sono lontane e il termine $a/V^2$ vale pochi millesimi di atmosfera. Il gas è praticamente ideale. |
| Media (circa 50-150 atm) | Il volume si è ridotto abbastanza da far pesare il termine delle attrazioni: il gas è più comprimibile dell'ideale. |
| Alta (oltre 150 atm) | Il covolume non è più trascurabile: zona delle repulsioni. |

### 8.4 Liquefazione e temperatura critica

Le isoterme della CO₂ a temperature diverse mostrano, sotto una certa temperatura, un tratto orizzontale: comprimendo, la pressione resta costante mentre il gas condensa, e liquido e vapore coesistono. L'insieme di questi tratti forma una regione a forma di campana, la **campana di Andrews**, il cui vertice è il **punto critico**. Per la CO₂ la temperatura critica è 31 °C.

!!! tip "Da ricordare: la temperatura critica"
    Ogni sostanza ha una **temperatura critica** $T_c$:

    - sopra $T_c$ il gas **non si può liquefare** per sola compressione, nemmeno a pressioni altissime;
    - sotto $T_c$ si liquefa comprimendolo fino a una pressione opportuna, tanto più bassa quanto più bassa è la temperatura.

    Questa è la distinzione rigorosa fra **gas** (sopra $T_c$) e **vapore** (sotto $T_c$).

A temperatura ambiente la CO₂ ($T_c$ = 31 °C) è un vapore e si vende liquida in bombole; azoto e ossigeno ($T_c$ = 126 e 154 K) sono gas, e per liquefarli bisogna prima raffreddarli sotto la temperatura critica.

!!! info "Approfondimento: come si liquefà l'aria"
    Raffreddare un gas vuol dire rallentarne le molecole. Lo si può fare sfruttando proprio le attrazioni fra molecole: quando un gas reale si espande, le molecole che si allontanano devono vincere le forze attrattive e rallentano, come una palla lanciata verso l'alto rallenta contro la gravità. Il gas che si espande si raffredda: è l'**effetto Joule-Thomson** (William Thomson è lo stesso Lord Kelvin). Negli impianti di liquefazione il gas viene compresso e poi fatto espandere attraverso un ugello; il gas raffreddato pre-raffredda quello in arrivo, e ripetendo il ciclo si arriva alla condensazione. Distillando l'aria liquida si separano azoto, ossigeno e argon. Elio e idrogeno, con attrazioni debolissime, a temperatura ambiente espandendosi si scaldano, e vanno prima raffreddati in altro modo.

---

## Esercizi

### Grandezze e unità

1. Converti 745 mmHg in atm e in Pa; 2,5 bar in atm.

    ??? question "Soluzione"
        745/760 = 0,980 atm = 9,93 × 10⁴ Pa. 2,5 × 10⁵ / 101 325 = 2,47 atm.

2. Esprimi 25 °C in K e in °F. A quanti °C corrispondono −40 °F?

    ??? question "Soluzione"
        298,15 K; 9/5 × 25 + 32 = 77 °F. −40 °F = −40 °C, l'unico valore uguale nelle due scale.

3. Quanto sarebbe alta la colonna di un barometro ad acqua (ρ = 1,00 g/cm³) a 1 atm?

    ??? question "Soluzione"
        $h = P/(\rho g) = 101\,325 / (1000 \times 9{,}81) \approx 10{,}3$ m.

4. Esprimi 250 mL in dm³ e in m³; 3 mm³ in μL.

    ??? question "Soluzione"
        0,250 dm³ = 2,50 × 10⁻⁴ m³; 3 μL.

### Leggi dei gas

1. Un gas occupa 5,0 L a 1,0 atm. A temperatura costante viene compresso a 2,0 L. Qual è la nuova pressione?

    ??? question "Soluzione"
        $P_2 = 1{,}0 \times 5{,}0 / 2{,}0 = 2{,}5$ atm.

2. Un gas occupa 2,0 L a 27 °C. A pressione costante viene scaldato a 327 °C. Nuovo volume? Di quanto è aumentata la temperatura in °C, e di quanto il volume?

    ??? question "Soluzione"
        $V_2 = 2{,}0 \times 600{,}15 / 300{,}15 \approx 4{,}0$ L. La temperatura in °C è diventata circa 12 volte più grande, il volume è solo raddoppiato, come la temperatura in kelvin.

3. Uno pneumatico è a 2,2 bar a 20 °C. Dopo un lungo viaggio la temperatura dell'aria interna è 60 °C. Trascurando la dilatazione dello pneumatico, quanto vale la pressione?

    ??? question "Soluzione"
        $P_2 = 2{,}2 \times 333{,}15 / 293{,}15 \approx 2{,}50$ bar (pressione assoluta).

4. Un subacqueo ha 6,0 L d'aria nei polmoni in superficie (1 bar). Che volume avrebbe quell'aria a 20 m di profondità? Perché non si deve risalire trattenendo il fiato?

    ??? question "Soluzione"
        A 20 m la pressione è circa 3 bar: V = 6,0/3 = 2,0 L. Risalendo, l'aria trattenuta tornerebbe a triplicare di volume dentro i polmoni.

5. Perché nelle leggi di Charles e Gay-Lussac la temperatura deve essere in kelvin?

    ??? question "Soluzione"
        Solo in kelvin la relazione è una proporzionalità diretta, con lo zero dove le particelle non hanno energia cinetica; in °C la retta non passa per l'origine.

6. Un palloncino da 2,50 L a 22 °C viene immerso nell'azoto liquido (−196 °C). Che volume occupa, a pressione costante?

    ??? question "Soluzione"
        $V_2 = 2{,}50 \times 77{,}15 / 295{,}15 = 0{,}653$ L: poco più di un quarto del volume iniziale.

### Equazione di stato e miscele

1. Che volume occupano 3,20 g di O₂ a 27 °C e 1,50 atm?

    ??? question "Soluzione"
        n = 3,20/32,0 = 0,100 mol; $V = 0{,}100 \times 0{,}08206 \times 300{,}15 / 1{,}50 \approx 1{,}64$ L.

2. Un gas ha densità 1,25 g/L a NTP. Qual è la sua massa molare? Di che gas potrebbe trattarsi?

    ??? question "Soluzione"
        $M = dRT/P = 1{,}25 \times 22{,}41 \approx 28{,}0$ g/mol: N₂ o CO.

3. In un recipiente da 10,0 L a 25 °C ci sono 2,0 g di H₂ e 8,0 g di O₂. Calcola le pressioni parziali, la pressione totale e la frazione molare di H₂.

    ??? question "Soluzione"
        $n_{\text{H}_2}$ = 0,992 mol, $n_{\text{O}_2}$ = 0,250 mol. $P_{\text{H}_2}$ ≈ 2,43 atm, $P_{\text{O}_2}$ ≈ 0,61 atm, $P_\text{tot}$ ≈ 3,04 atm; $\chi_{\text{H}_2}$ ≈ 0,80.

4. Quanti litri di O₂ servono per bruciare 10 L di H₂, e quanti litri di vapore acqueo si formano, tutti misurati nelle stesse condizioni?

    ??? question "Soluzione"
        2 H₂ + O₂ → 2 H₂O(g): 5 L di O₂ e 10 L di vapore.

5. Perché la CO₂ si accumula sul fondo di una cantina e l'elio fa salire i palloncini?

    ??? question "Soluzione"
        La densità di un gas è proporzionale alla massa molare: CO₂ 44 g/mol > aria 29 g/mol > He 4 g/mol.

6. Quanti litri di CO₂, misurati a 25 °C e 1,00 atm, si producono bruciando 100 g di metano?

    ??? question "Soluzione"
        CH₄ + 2 O₂ → CO₂ + 2 H₂O. Moli di CH₄: 100/16,04 = 6,234 mol, uguali alle moli di CO₂. $V = 6{,}234 \times 0{,}08206 \times 298{,}15 / 1{,}00 = 153$ L.

### Gas reali

1. Calcola la pressione di 1,00 mol di CO₂ in 0,500 L a 300 K, prima come gas ideale e poi con van der Waals (a = 3,60 L²·atm/mol², b = 0,0427 L/mol). Quale effetto prevale?

    ??? question "Soluzione"
        Ideale: 49,2 atm. Van der Waals: $24{,}6/(0{,}500 - 0{,}0427) - 3{,}60/0{,}250 \approx 53{,}8 - 14{,}4 \approx 39{,}4$ atm. La pressione reale è minore: prevalgono le attrazioni.

2. Un gas ha Z = 0,85 a una certa pressione. Che cosa significa a livello molecolare? E Z = 1,3?

    ??? question "Soluzione"
        Z < 1: prevalgono le forze attrattive, il gas occupa meno volume dell'ideale. Z > 1: prevale il volume proprio delle molecole (repulsione).

3. Si può liquefare la CO₂ a 40 °C comprimendola? E l'azoto a temperatura ambiente?

    ??? question "Soluzione"
        No: 40 °C è sopra la temperatura critica della CO₂, 31 °C. No: la $T_c$ dell'azoto è 126 K, va prima raffreddato.

4. Perché l'acqua ha un valore di $a$ molto più grande dell'azoto?

    ??? question "Soluzione"
        Per il legame idrogeno: le attrazioni fra molecole d'acqua sono molto più forti.

---

!!! note "Vedi anche"
    - [Teoria cinetica dei gas](../chimica/16-teoria-cinetica-dei-gas.md) — che cosa significano pressione e temperatura a livello molecolare.
    - [Forze intermolecolari](../chimica/17-forze-intermolecolari.md) — l'origine delle attrazioni nei gas reali.
    - [Passaggi di stato e diagrammi di fase](../chimica/21-passaggi-di-stato-e-diagrammi-di-fase.md) — punto critico e diagrammi di fase.
    - [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md) — la solubilità dei gas e la legge di Henry.
