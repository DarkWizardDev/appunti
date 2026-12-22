# Equazioni chimiche e stechiometria

Come si scrive e si bilancia un'equazione chimica, e come la si usa per calcolare quanto reagente serve e quanto prodotto si ottiene: rapporti molari, reagente limitante, resa e purezza. Qui si bilancia per tentativi ordinati: il metodo basta per le reazioni in cui i numeri di ossidazione non cambiano e per le ossidoriduzioni più semplici, come le combustioni. Per le altre serve contare gli elettroni, e se ne occupa il capitolo sulle [reazioni redox](../chimica/04-reazioni-redox.md).

!!! note "Prerequisiti"
    [Nomenclatura e numero di ossidazione](../chimica/01-nomenclatura.md) · [La mole e le formule](../chimica/02-mole-e-formule.md)

---

## 1. Le equazioni chimiche

La reazione chimica è il momento in cui la materia si trasforma: per produrre energia, per costruire materiali, per recuperare scarti e dar loro una nuova vita (è l'idea di **circolarità**, uno dei principi della chimica verde). L'**equazione chimica** è il modo in cui una reazione si scrive: a sinistra i **reagenti**, a destra i **prodotti**.

| Tipo | Simbolo | Significato |
| --- | --- | --- |
| Irreversibile | → | La reazione procede in un solo verso, finché un reagente non si esaurisce. |
| Reversibile (equilibrio) | ⇌ | Procede nei due versi. Si ha equilibrio quando la velocità della reazione diretta è uguale a quella della reazione inversa. |

Esempi: SO₂ + H₂O → H₂SO₃ (un'anidride più acqua dà un ossiacido); 2 H₂O ⇌ 2 H₂ + O₂ (decomposizione dell'acqua scritta come equilibrio).

!!! warning "Attenzione"
    All'equilibrio le molecole non stanno ferme: alcune si decompongono e altre si formano di continuo. L'equilibrio è **dinamico**: restano costanti le concentrazioni, non l'attività delle molecole.

    La decomposizione dell'acqua è un esempio solo formale di reversibilità: in condizioni ordinarie la combustione dell'idrogeno è a tutti gli effetti irreversibile, e per decomporre l'acqua servono condizioni estreme.

### 1.1 Simboli, coefficienti e pedici

- Dopo ogni formula si indica lo **stato fisico**: (s) solido, (l) liquido, (g) gas, (aq) in soluzione acquosa. Per esempio 2 Na(s) + 2 H₂O(l) → 2 NaOH(aq) + H₂(g).
- Un **Δ** sopra la freccia indica che la reazione richiede riscaldamento.
- I numeri davanti alle formule sono i **coefficienti stechiometrici**. Il coefficiente 1 non si scrive.

!!! tip "Da ricordare"
    Per bilanciare si cambiano **solo i coefficienti, mai i pedici**. Il coefficiente dice quante molecole o unità formula; il pedice dice quanti atomi ci sono in ciascuna. Cambiare un pedice cambia la sostanza: H₂O₂ non è acqua.

Di solito si scrive prima la reazione senza coefficienti, solo per dichiarare che cosa succede; il bilanciamento viene dopo.

---

## 2. Le due leggi di conservazione

!!! tip "Da ricordare"
    1. **Conservazione della massa.** Il numero di atomi di ogni elemento è lo stesso a sinistra e a destra della freccia: nulla si crea e nulla si distrugge.
    2. **Conservazione della carica.** La somma algebrica delle cariche dei reagenti è uguale a quella dei prodotti. Se a sinistra il totale è +2, a destra deve essere +2.

Queste due condizioni, e solo queste, permettono di bilanciare le reazioni in cui i numeri di ossidazione non cambiano. Nelle ossidoriduzioni si aggiunge il bilancio degli elettroni, che nei casi più semplici torna da solo.

---

## 3. La procedura di bilanciamento

!!! tip "Da ricordare: l'ordine da seguire"
    0. Riconosci le specie e scrivine correttamente le formule (se il testo dice «ortofosfato di sodio», devi sapere che è Na₃PO₄).
    1. Bilancia i **metalli**, gli elementi più elettropositivi.
    2. Poi i **non metalli**.
    3. Poi l'**idrogeno**.
    4. Infine l'**ossigeno**, che fa da verifica.

    Se ci sono ioni si aggiunge un passaggio: bilancia le cariche, poi torna indietro a sistemare gli elementi che quel passaggio ha sbilanciato.

Nelle formule si scrive sempre prima l'elemento più elettropositivo: NaCl, non ClNa.

### Esempio svolto: idrossido più acido

**Testo.** Bilancia: Fe(OH)₃ + H₂SO₄ → Fe₂(SO₄)₃ + H₂O

**Svolgimento.**

1. Metallo (ferro): 1 a sinistra, 2 a destra → coefficiente 2 su Fe(OH)₃.

    2 Fe(OH)₃ + H₂SO₄ → Fe₂(SO₄)₃ + H₂O

2. Non metallo (zolfo): 1 a sinistra, 3 a destra → coefficiente 3 su H₂SO₄.

    2 Fe(OH)₃ + 3 H₂SO₄ → Fe₂(SO₄)₃ + H₂O

3. Idrogeno: a sinistra 2 × 3 + 3 × 2 = 12, a destra 2 → coefficiente 6 su H₂O.

    2 Fe(OH)₃ + 3 H₂SO₄ → Fe₂(SO₄)₃ + 6 H₂O

4. Ossigeno (verifica): a sinistra 2 × 3 + 3 × 4 = 18; a destra 3 × 4 + 6 = 18.

**Risultato.** 2 Fe(OH)₃ + 3 H₂SO₄ → Fe₂(SO₄)₃ + 6 H₂O

Nota la dinamica: il metallo impone il primo coefficiente, il non metallo il secondo, l'idrogeno il terzo, e l'ossigeno va a posto da solo. È quasi sempre così, ed è il motivo per cui l'ossigeno si lascia per ultimo.

### Esempio svolto: quando un elemento esce a coppie

**Testo.** Bilancia: Na + H₂O → NaOH + H₂

**Svolgimento.**

1. Sodio: 1 e 1, a posto per ora.
2. Idrogeno: a sinistra 2, a destra 1 + 2 = 3. L'idrogeno gassoso esce a coppie (H₂), e un numero dispari di atomi non si può sistemare con coefficienti interi: si raddoppia tutto quello che contiene idrogeno.

    Na + 2 H₂O → 2 NaOH + H₂

3. Il sodio ora è sbilanciato (1 contro 2): coefficiente 2 su Na.
4. Verifica: Na 2 = 2; H 4 = 2 + 2; O 2 = 2.

**Risultato.** 2 Na + 2 H₂O → 2 NaOH + H₂

Lo stesso problema si presenta con l'ossigeno molecolare. Il sodio brucia all'aria formando ossido di sodio:

4 Na + O₂ → 2 Na₂O &nbsp;&nbsp;e poi&nbsp;&nbsp; Na₂O + H₂O → 2 NaOH

!!! warning "Attenzione"
    Il sodio ha n.o. +1 e l'ossigeno −2, quindi l'ossido di sodio è Na₂O. «NaO» non esiste: prima di bilanciare, controlla sempre che le formule rispettino le cariche ([Dalla carica alla formula](../chimica/01-nomenclatura.md#5-dalla-carica-alla-formula)).

### Esempio svolto: bilanciare anche le cariche

**Testo.** Lo ione rame(II) in una soluzione di ammoniaca precipita come idrossido. Bilancia: Cu²⁺ + NH₃ + H₂O → Cu(OH)₂ + NH₄⁺

**Svolgimento.**

1. Metallo: 1 Cu a sinistra e a destra.
2. Non metallo: 1 N a sinistra e a destra.
3. Cariche: a sinistra +2, a destra +1 → coefficiente 2 su NH₄⁺.

    Cu²⁺ + NH₃ + H₂O → Cu(OH)₂ + 2 NH₄⁺

4. L'azoto ora è sbilanciato: coefficiente 2 su NH₃.

    Cu²⁺ + 2 NH₃ + H₂O → Cu(OH)₂ + 2 NH₄⁺

5. Idrogeno: a sinistra 6 + 2 = 8, a destra 2 + 8 = 10 → coefficiente 2 su H₂O.
6. Ossigeno (verifica): 2 = 2. Cariche: +2 = +2.

**Risultato.** Cu²⁺ + 2 NH₃ + 2 H₂O → Cu(OH)₂ + 2 NH₄⁺

Il metodo è sempre lo stesso: prima gli elementi, poi le cariche, poi si torna indietro a sistemare gli elementi sbilanciati, di solito idrogeno e ossigeno, che si aggiustano con l'acqua.

---

## 4. I rapporti stechiometrici

Un'equazione bilanciata si legge in moli. In 2 A + B → 3 C + 4 D, per ogni mole di A:

- si consuma ½ mole di B (rapporto A : B = 2 : 1);
- si formano 3/2 di mole di C (rapporto A : C = 2 : 3);
- si formano 2 moli di D (rapporto A : D = 1 : 2).

!!! tip "Da ricordare: lo schema di ogni calcolo stechiometrico"
    grammi di A → (÷ $M_A$) → moli di A → (× rapporto dei coefficienti) → moli di B → (× $M_B$) → grammi di B

    I coefficienti valgono **per le moli**, non per i grammi: non si può mai passare direttamente da grammi a grammi.

---

## 5. Reagente limitante e reagente in eccesso

Una reazione irreversibile va avanti finché c'è tutto ciò che serve. Se i reagenti sono nelle proporzioni dei coefficienti, finiscono tutti insieme. Altrimenti uno finisce prima degli altri e ferma la reazione.

!!! tip "Da ricordare"
    - **Reagente limitante**: quello presente in quantità minore rispetto al rapporto dei coefficienti. Si consuma del tutto e decide quanto prodotto si forma.
    - **Reagente in eccesso**: quello presente in quantità maggiore del necessario. Una parte resta alla fine.

Per trovare il limitante non si confrontano i grammi e nemmeno le moli così come sono: si confrontano le moli **divise per il proprio coefficiente**. Il reagente con il rapporto più piccolo è il limitante.

### Esempio svolto

**Testo.** Si fanno reagire 10,0 g di alluminio con 30,0 g di cloro: 2 Al + 3 Cl₂ → 2 AlCl₃. Quanto cloruro di alluminio si forma, e quanto reagente avanza?

**Svolgimento.**

1. Moli: Al = 10,0 / 26,98 = 0,3706 mol; Cl₂ = 30,0 / 70,90 = 0,4231 mol.
2. Moli diviso coefficiente: Al 0,3706 / 2 = 0,1853; Cl₂ 0,4231 / 3 = 0,1410. Il più piccolo è quello del cloro: **Cl₂ è il limitante**.

    Controprova: per consumare tutto l'alluminio servirebbero 0,3706 × 3/2 = 0,556 mol di Cl₂, ma ce ne sono solo 0,423.

3. Prodotto: AlCl₃ = 0,4231 × 2/3 = 0,2821 mol → × 133,33 g/mol = 37,6 g.
4. Alluminio consumato: 0,2821 mol (rapporto 1 : 1 con AlCl₃); ne avanzano 0,3706 − 0,2821 = 0,0886 mol, cioè 2,39 g.

**Risultato.** Si formano 37,6 g di AlCl₃ e avanzano 2,39 g di alluminio. Verifica con la conservazione della massa: 10,0 + 30,0 = 37,6 + 2,4.

---

## 6. Resa e purezza

### 6.1 La resa

Nella pratica si ottiene quasi sempre meno prodotto di quanto prevede il calcolo: reazioni parziali, reazioni secondarie, perdite nel recupero.

!!! tip "Da ricordare"
    - **Resa teorica**: la quantità di prodotto calcolata con la stechiometria, supponendo che il limitante si trasformi tutto.
    - **Resa reale**: la quantità ottenuta davvero.
    - **Resa percentuale**:

    $$
    \text{resa}\,\% = \frac{\text{resa reale}}{\text{resa teorica}} \times 100
    $$

    Si può calcolare in grammi o in moli dello stesso prodotto: il risultato è lo stesso.

### 6.2 La purezza

Un reagente reale contiene spesso impurezze che non partecipano alla reazione.

$$
\text{purezza}\,\% = \frac{\text{massa del composto}}{\text{massa del campione}} \times 100
$$

Nei calcoli si usa solo la massa del composto puro.

### Esempio svolto: purezza e resa insieme

**Testo.** 30,0 g di zinco puro al 90,0% reagiscono con acido cloridrico in eccesso: Zn + 2 HCl → ZnCl₂ + H₂. La resa è dell'85,0%. Quanti grammi di cloruro di zinco si ottengono?

**Svolgimento.**

1. Zinco puro: 30,0 × 0,900 = 27,0 g → 27,0 / 65,38 = 0,4130 mol.
2. Rapporto Zn : ZnCl₂ = 1 : 1 → resa teorica 0,4130 mol × 136,28 g/mol = 56,28 g.
3. Resa reale: 56,28 × 0,850 = 47,8 g.

**Risultato.** 47,8 g di ZnCl₂.

!!! warning "Attenzione"
    Purezza e resa agiscono in punti diversi del calcolo. La purezza si applica al **reagente**, all'inizio; la resa al **prodotto**, alla fine. Se il problema chiede il contrario (quanto reagente impuro serve per ottenere una certa quantità di prodotto), le due correzioni si applicano dividendo invece che moltiplicando.

---

## 7. Le combustioni

Una **combustione** è la reazione di un combustibile con l'ossigeno (il comburente, di solito quello dell'aria). Quella di un idrocarburo, se completa, dà solo CO₂ e acqua:

2 C₈H₁₈(l) + 25 O₂(g) → 16 CO₂(g) + 18 H₂O(l) &nbsp;&nbsp;(ottano)

È un'ossidoriduzione fortemente esotermica: il carbonio si ossida, l'ossigeno si riduce.

!!! tip "Da ricordare: bilanciare una combustione"
    1. Carbonio: tanti CO₂ quanti atomi di C nel combustibile.
    2. Idrogeno: metà degli atomi di H come H₂O.
    3. Ossigeno per ultimo: conta gli O a destra e metti il coefficiente su O₂. Se viene frazionario (13/2, 25/2…), moltiplica tutto per 2.

### Esempio svolto

**Testo.** Bilancia la combustione del butano e calcola quanta CO₂ produce 1,00 kg di butano.

**Svolgimento.**

1. C₄H₁₀ + O₂ → 4 CO₂ + 5 H₂O (4 C, 10 H).
2. Ossigeni a destra: 4 × 2 + 5 = 13 → 13/2 O₂. Moltiplicando per 2: 2 C₄H₁₀ + 13 O₂ → 8 CO₂ + 10 H₂O.
3. Moli di butano: 1000 / 58,12 = 17,21 mol. Rapporto C₄H₁₀ : CO₂ = 2 : 8 = 1 : 4 → 68,82 mol di CO₂.
4. Massa: 68,82 × 44,01 = 3029 g.

**Risultato.** Circa 3,03 kg di CO₂ per ogni kilogrammo di butano bruciato: la massa della CO₂ supera quella del combustibile, perché ogni carbonio si porta dietro due ossigeni presi dall'aria.

Nella realtà la combustione non è mai del tutto completa: si formano sempre un po' di monossido di carbonio e di particolato (vedi [i radicali nella combustione](../chimica/02-mole-e-formule.md#8-dalla-formula-minima-alla-formula-molecolare)). I calcoli sui volumi d'aria necessari richiedono le leggi dei gas e si trovano nel capitolo sullo [stato gassoso](../chimica/15-stato-gassoso.md).

---

## Esercizi

### Bilanciamento

1. Fe₂O₃ + HCl → FeCl₃ + H₂O

    ??? question "Soluzione"
        Fe₂O₃ + 6 HCl → 2 FeCl₃ + 3 H₂O

2. Ca(OH)₂ + H₃PO₄ → Ca₃(PO₄)₂ + H₂O

    ??? question "Soluzione"
        3 Ca(OH)₂ + 2 H₃PO₄ → Ca₃(PO₄)₂ + 6 H₂O

3. Na₂CO₃ + HCl → NaCl + H₂O + CO₂

    ??? question "Soluzione"
        Na₂CO₃ + 2 HCl → 2 NaCl + H₂O + CO₂

4. nitrato di piombo(II) + fosfato di potassio → fosfato di piombo(II) + nitrato di potassio

    ??? question "Soluzione"
        3 Pb(NO₃)₂ + 2 K₃PO₄ → Pb₃(PO₄)₂ + 6 KNO₃

5. ossido di magnesio + acido nitrico → nitrato di magnesio + acqua

    ??? question "Soluzione"
        MgO + 2 HNO₃ → Mg(NO₃)₂ + H₂O

6. Al³⁺ + OH⁻ → Al(OH)₃ e poi Al(OH)₃ + OH⁻ → [Al(OH)₄]⁻

    ??? question "Soluzione"
        Al³⁺ + 3 OH⁻ → Al(OH)₃ (cariche: +3 − 3 = 0); Al(OH)₃ + OH⁻ → [Al(OH)₄]⁻ (cariche: −1 = −1).

7. Combustione completa del propano, C₃H₈.

    ??? question "Soluzione"
        C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O

### Calcoli stechiometrici

8. Quante moli di CO₂ si formano facendo reagire 2,50 mol di metano con 4,00 mol di ossigeno? (CH₄ + 2 O₂ → CO₂ + 2 H₂O)

    ??? question "Soluzione"
        Per 2,50 mol di CH₄ servirebbero 5,00 mol di O₂: ce ne sono 4,00, quindi O₂ è il limitante. CO₂ = 4,00 / 2 = 2,00 mol.

9. 20,0 g di cloruro di calcio reagiscono con 15,0 g di fosfato di sodio: 3 CaCl₂ + 2 Na₃PO₄ → Ca₃(PO₄)₂ + 6 NaCl. Qual è il limitante? Quanti grammi di fosfato di calcio e di cloruro di sodio si formano?

    ??? question "Soluzione"
        CaCl₂ = 20,0 / 110,98 = 0,1802 mol; Na₃PO₄ = 15,0 / 163,94 = 0,09150 mol.

        Moli/coefficiente: 0,0601 contro 0,0458 → Na₃PO₄ è il limitante.

        Ca₃(PO₄)₂ = 0,09150 / 2 = 0,04575 mol → 14,2 g. NaCl = 0,09150 × 3 = 0,2745 mol → 16,0 g.

10. Da 50,0 g di azoto e idrogeno in eccesso si ottengono 48,0 g di ammoniaca (N₂ + 3 H₂ → 2 NH₃). Qual è la resa percentuale?

    ??? question "Soluzione"
        N₂ = 50,0 / 28,02 = 1,784 mol → NH₃ teorica 3,569 mol → 60,8 g. Resa = 48,0 / 60,8 = 79,0%.

11. Quanti grammi di un minerale che contiene l'80,0% in massa di Fe₂O₃ servono per ottenere 100,0 g di ferro, se la reazione Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂ ha resa del 92,0%?

    ??? question "Soluzione"
        Fe da ottenere: 100,0 / 55,85 = 1,791 mol. Con resa 92,0% bisogna puntare a 1,791 / 0,920 = 1,946 mol teoriche.

        Fe₂O₃ = 1,946 / 2 = 0,9732 mol → 155,4 g di ossido puro → 155,4 / 0,800 = 194 g di minerale.

12. Quanti kilogrammi di CO₂ produce la combustione completa di 1,00 kg di ottano? Confronta con il butano dell'esempio svolto.

    ??? question "Soluzione"
        1000 / 114,22 = 8,755 mol di ottano; rapporto 1 : 8 → 70,04 mol di CO₂ → 3,08 kg. Leggermente più del butano (3,03 kg), perché l'ottano ha una frazione in massa di carbonio un po' più alta.

---

!!! note "Vedi anche"
    - [Reazioni redox](../chimica/04-reazioni-redox.md) — il bilanciamento quando cambiano i numeri di ossidazione.
    - [Soluzioni e concentrazioni](../chimica/19-soluzioni-e-concentrazioni.md) — la stechiometria con le soluzioni.
    - [Equilibrio chimico](../chimica/23-equilibrio-chimico.md) — che cosa succede quando la reazione non va a completamento.
