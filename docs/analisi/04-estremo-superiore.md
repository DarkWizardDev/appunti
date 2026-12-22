# Intervalli, estremo superiore e inferiore

Gli intervalli sono i sottoinsiemi di $\mathbb{R}$ «senza buchi», su cui si studiano le funzioni. Per ogni insieme di numeri ha senso chiedersi fin dove arriva: è la domanda a cui rispondono massimo, minimo, estremo superiore ed estremo inferiore. La loro esistenza è legata alla completezza, la proprietà che distingue $\mathbb{R}$ da $\mathbb{Q}$.

!!! note "Prerequisiti"
    [Insiemi](02-insiemi.md) · [Insiemi numerici e numeri reali](03-numeri-reali.md)

---

## 1. Intervalli

Con $a < b$ numeri reali:

| Notazione | Insieme | Nome |
| --- | --- | --- |
| $[a, b]$ | $\{x : a \leq x \leq b\}$ | chiuso e limitato |
| $(a, b)$ | $\{x : a < x < b\}$ | aperto e limitato |
| $[a, b)$ | $\{x : a \leq x < b\}$ | chiuso a sinistra, aperto a destra |
| $(a, b]$ | $\{x : a < x \leq b\}$ | aperto a sinistra, chiuso a destra |
| $[a, +\infty)$ | $\{x : x \geq a\}$ | illimitato superiormente, chiuso |
| $(a, +\infty)$ | $\{x : x > a\}$ | illimitato superiormente, aperto |
| $(-\infty, b]$ | $\{x : x \leq b\}$ | illimitato inferiormente, chiuso |
| $(-\infty, b)$ | $\{x : x < b\}$ | illimitato inferiormente, aperto |
| $(-\infty, +\infty)$ | $\mathbb{R}$ | tutta la retta |

!!! warning "Attenzione"
    $+\infty$ e $-\infty$ non sono numeri reali: dalla parte di un infinito la parentesi è sempre tonda.

Che cosa hanno in comune tutti questi insiemi? Non hanno buchi: se contengono due numeri, contengono tutti quelli compresi fra i due.

!!! tip "Da ricordare"
    Un sottoinsieme $I \subseteq \mathbb{R}$ è un **intervallo** se

    $$
    \forall x, y \in I, \ \forall z \in \mathbb{R}: \quad x < z < y \ \Rightarrow \ z \in I.
    $$

A parole: «presi due punti qualsiasi $x$ e $y$ dell'insieme, ogni numero $z$ compreso fra loro sta anche lui nell'insieme». L'insieme non ha buchi: per mostrare che un insieme **non** è un intervallo basta trovare due suoi punti con in mezzo un numero che non gli appartiene.

Esempio: $J = (1, 2) \cup \{6\}$ **non** è un intervallo. Infatti $1{,}5 \in J$ e $6 \in J$, ma $4$, che sta in mezzo, non appartiene a $J$. Invece $(-3, 10]$ è un intervallo.

---

## 2. Maggioranti, minoranti, massimo e minimo

Sia $A \subseteq \mathbb{R}$ non vuoto.

!!! tip "Da ricordare"
    - $M$ è un **maggiorante** di $A$ se $x \leq M$ per ogni $x \in A$.
    - $m$ è un **minorante** di $A$ se $x \geq m$ per ogni $x \in A$.
    - $A$ è **limitato superiormente** se ha almeno un maggiorante, **limitato inferiormente** se ha almeno un minorante, **limitato** se è entrambe le cose.

Indichiamo con $A^+$ l'insieme dei maggioranti e con $A^-$ quello dei minoranti.

Negando la definizione si ottiene che cosa vuol dire **illimitato superiormente**: nessun numero è un maggiorante, cioè

$$
\forall M \in \mathbb{R} \ \ \exists x \in A: \ x > M.
$$

A parole: comunque si scelga un numero $M$, anche enorme, nell'insieme c'è un elemento più grande di $M$. Nessun numero fa da tetto.

Analogamente $A$ è **illimitato inferiormente** se $\forall m \in \mathbb{R}\ \exists x \in A: x < m$, cioè se nessun numero fa da pavimento. Esempio: $(4, +\infty)$ è illimitato superiormente ma limitato inferiormente ( $4$ e ogni numero minore di 4 sono minoranti).

!!! tip "Da ricordare"
    - $x_M$ è il **massimo** di $A$ ($x_M = \max A$) se $x_M \in A$ e $x \leq x_M$ per ogni $x \in A$.
    - $x_m$ è il **minimo** di $A$ ($x_m = \min A$) se $x_m \in A$ e $x \geq x_m$ per ogni $x \in A$.

    Il massimo è un maggiorante **che appartiene ad $A$**; il minimo è un minorante che appartiene ad $A$. Se esistono, sono unici.

### Esempi

| Insieme | $A^-$ | $A^+$ | min | max |
| --- | --- | --- | --- | --- |
| $[0, 1]$ | $(-\infty, 0]$ | $[1, +\infty)$ | $0$ | $1$ |
| $(-3, 4]$ | $(-\infty, -3]$ | $[4, +\infty)$ | non esiste | $4$ |
| $[2, 9)$ | $(-\infty, 2]$ | $[9, +\infty)$ | $2$ | non esiste |
| $\{-1, 3, 8\}$ | $(-\infty, -1]$ | $[8, +\infty)$ | $-1$ | $8$ |
| $[0, 1) \cup \{5\}$ | $(-\infty, 0]$ | $[5, +\infty)$ | $0$ | $5$ |
| $\mathbb{N}$ | $(-\infty, 0]$ | $\varnothing$ | $0$ | non esiste |

Perché $(-3, 4]$ non ha minimo? Il candidato sarebbe $-3$, che però non appartiene all'insieme. E qualunque $x \in (-3, 4]$ si scelga, il punto medio fra $-3$ e $x$ è ancora nell'insieme ed è più piccolo di $x$: nessun elemento è il più piccolo.

---

## 3. Estremo superiore ed estremo inferiore

Nell'esempio $[2, 9)$ il massimo non esiste, ma il numero $9$ ha chiaramente un ruolo speciale: è il più piccolo dei maggioranti.

!!! tip "Da ricordare"
    - L'**estremo superiore** di $A$ è il **minimo dei maggioranti**: $\sup A = \min A^+$.
    - L'**estremo inferiore** di $A$ è il **massimo dei minoranti**: $\inf A = \max A^-$.

Relazione con massimo e minimo:

- se $A$ ha massimo, allora $\sup A = \max A$;
- viceversa, se $\sup A \in A$, allora $\sup A$ è il massimo;
- lo stesso vale per minimo ed estremo inferiore.

Quindi un insieme non vuoto e limitato superiormente ha sempre il sup, anche quando non ha massimo: in quel caso il sup semplicemente non appartiene all'insieme.

### 3.1 Caratterizzazione con ε

<figure>
<svg viewBox="0 0 420 80" width="420" role="img" aria-label="Caratterizzazione dell'estremo superiore: fra l meno epsilon e l c'è un elemento di A" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="10" y1="40" x2="410" y2="40" stroke-width="1.2"/>
    <line x1="60" y1="40" x2="300" y2="40" stroke-width="5" stroke-opacity="0.35"/>
    <line x1="230" y1="33" x2="230" y2="47" stroke-width="1.5"/>
    <line x1="300" y1="30" x2="300" y2="50" stroke-width="1.5"/>
  </g>
  <g fill="currentColor" stroke="none"><circle cx="268" cy="40" r="4"/></g>
  <g fill="currentColor" font-size="12" font-family="sans-serif" text-anchor="middle">
    <text x="130" y="25">A</text>
    <text x="230" y="66">l − ε</text>
    <text x="300" y="66">l = sup A</text>
    <text x="268" y="25">x</text>
  </g>
</svg>
<figcaption>Nessun elemento di A supera l, ma per quanto piccolo sia ε c'è sempre un elemento x di A oltre l − ε.</figcaption>
</figure>

!!! tip "Da ricordare"
    Sia $l \in \mathbb{R}$. Allora $l = \sup A$ se e solo se:

    1. $x \leq l$ per ogni $x \in A$ ($l$ è un maggiorante);
    2. per ogni $\varepsilon > 0$ esiste $x \in A$ con $x > l - \varepsilon$ (nessun numero più piccolo di $l$ è un maggiorante).

    Simmetricamente, $l = \inf A$ se e solo se:

    1. $x \geq l$ per ogni $x \in A$ ($l$ è un minorante);
    2. per ogni $\varepsilon > 0$ esiste $x \in A$ con $x < l + \varepsilon$.

La seconda condizione è la definizione di «più piccolo dei maggioranti» scritta in modo operativo: comunque si abbassi $l$ di una quantità $\varepsilon$, il numero $l - \varepsilon$ non è più un maggiorante, perché qualche elemento di $A$ lo supera.

### 3.2 Insiemi illimitati

!!! tip "Da ricordare"
    Per convenzione, se $A$ è illimitato superiormente si scrive $\sup A = +\infty$; se è illimitato inferiormente $\inf A = -\infty$.

Per esempio $\sup \mathbb{N} = +\infty$ e $\inf (-\infty, 2) = -\infty$.

### Esempio svolto

**Testo.** Trovare estremi, massimo e minimo di $A = \left\{ \dfrac{(-1)^n}{n + 2} : n \in \mathbb{N} \right\}$.

**Svolgimento.**

1. Si scrivono i primi elementi: per $n = 0, 1, 2, 3, 4, \dots$ si ottiene $\tfrac{1}{2}, -\tfrac{1}{3}, \tfrac{1}{4}, -\tfrac{1}{5}, \tfrac{1}{6}, \dots$
2. Gli elementi con $n$ pari sono positivi e decrescono: $\tfrac{1}{2} > \tfrac{1}{4} > \tfrac{1}{6} > \dots$ Il più grande è $\tfrac{1}{2}$.
3. Gli elementi con $n$ dispari sono negativi e crescono verso 0: $-\tfrac{1}{3} < -\tfrac{1}{5} < \dots$ Il più piccolo è $-\tfrac{1}{3}$.

**Risultato.** $A^+ = [\tfrac{1}{2}, +\infty)$, $A^- = (-\infty, -\tfrac{1}{3}]$; $\sup A = \max A = \tfrac{1}{2}$ e $\inf A = \min A = -\tfrac{1}{3}$.

---

## 4. La completezza di R

!!! tip "Da ricordare: assioma di completezza"
    Ogni sottoinsieme di $\mathbb{R}$ non vuoto e limitato superiormente ammette estremo superiore **in $\mathbb{R}$**. (Equivalentemente, ogni insieme non vuoto limitato inferiormente ammette estremo inferiore.)

È l'ultimo assioma dei reali, quello che si aggiunge agli assiomi di [campo ordinato](03-numeri-reali.md#3-gli-assiomi-dei-numeri-reali). In $\mathbb{Q}$ non vale.

**Controesempio in $\mathbb{Q}$.** L'insieme $B = \{ x \in \mathbb{Q} : x^2 \leq 2 \}$ è non vuoto e limitato superiormente (per esempio $2$ è un maggiorante). I suoi maggioranti razionali sono i razionali positivi con quadrato maggiore di 2, e fra questi non ce n'è uno più piccolo di tutti: il candidato sarebbe $\sqrt{2}$, che non è razionale. Quindi $B$ non ha estremo superiore in $\mathbb{Q}$; in $\mathbb{R}$ invece $\sup B = \sqrt{2}$.

La completezza è la versione rigorosa dell'idea che la retta reale «non ha buchi». Da essa dipendono quasi tutti i teoremi importanti dell'analisi: l'esistenza del limite delle successioni monotone, il teorema degli zeri, il teorema di Weierstrass.

---

## Esercizi

1. Dire quali dei seguenti insiemi sono intervalli: $[1, 3] \cup [3, 5]$, $\ (0, 1) \cup (1, 2)$, $\ \{x : x^2 < 9\}$.

    ??? question "Soluzione"
        $[1,3] \cup [3,5] = [1, 5]$: sì. $(0,1) \cup (1,2)$: no, contiene $0{,}5$ e $1{,}5$ ma non $1$. $\{x : x^2 < 9\} = (-3, 3)$: sì.

2. Per $A = (-1, 4] \cup \{7\}$ determinare $A^+$, $A^-$, sup, inf ed eventuali massimo e minimo.

    ??? question "Soluzione"
        $A^+ = [7, +\infty)$, $A^- = (-\infty, -1]$. $\sup A = \max A = 7$; $\inf A = -1$, che non appartiene ad $A$: il minimo non esiste.

3. Determinare sup, inf, max e min di $B = \{x \in \mathbb{R} : x^2 \leq x^4 < 16\}$.

    ??? question "Soluzione"
        $x^2 \leq x^4 \iff x^2(x^2 - 1) \geq 0 \iff x = 0 \ \lor\ |x| \geq 1$. $\ x^4 < 16 \iff |x| < 2$. Quindi $B = (-2, -1] \cup \{0\} \cup [1, 2)$. $\sup B = 2$ e $\inf B = -2$, nessuno dei due appartiene a $B$: né massimo né minimo.

4. Determinare sup, inf, max e min di $C = \{x > 0 : \sin(1/x) = 1\}$.

    ??? question "Soluzione"
        $\sin t = 1 \iff t = \tfrac{\pi}{2} + 2k\pi$. Con $t = 1/x > 0$ serve $k \geq 0$, quindi $C = \left\{ \dfrac{2}{\pi(1 + 4k)} : k \in \mathbb{N} \right\}$. Gli elementi decrescono al crescere di $k$: $\max C = \sup C = \tfrac{2}{\pi}$ (per $k = 0$). Si avvicinano a $0$ senza raggiungerlo: $\inf C = 0$, il minimo non esiste.

5. Determinare l'insieme delle soluzioni di $\log_3(2x - 1) \leq 2$ e dire se ha massimo e minimo.

    ??? question "Soluzione"
        Dominio: $2x - 1 > 0$, cioè $x > \tfrac{1}{2}$. Poiché $\log_3$ è crescente: $2x - 1 \leq 9$, $x \leq 5$. Soluzioni: $(\tfrac{1}{2}, 5]$. $\max = 5$; $\inf = \tfrac{1}{2}$, non è minimo.

6. Usando la caratterizzazione, dimostrare che $\sup \left\{ 1 - \tfrac{1}{n} : n \geq 1 \right\} = 1$.

    ??? question "Soluzione"
        1) $1 - \tfrac{1}{n} < 1$ per ogni $n$: $1$ è un maggiorante. 2) Dato $\varepsilon > 0$, si cerca $n$ con $1 - \tfrac{1}{n} > 1 - \varepsilon$, cioè $\tfrac{1}{n} < \varepsilon$, cioè $n > \tfrac{1}{\varepsilon}$: un tale $n$ esiste sempre. Quindi il sup è 1 (e non è un massimo).

7. Scrivere che cosa vuol dire che un insieme $A$ **non** è limitato inferiormente, e verificarlo per $A = \{-n^2 : n \in \mathbb{N}\}$.

    ??? question "Soluzione"
        $\forall m \in \mathbb{R}\ \exists x \in A: x < m$. Dato $m$, se $m > 0$ basta $x = -1$; se $m \leq 0$ si sceglie $n > \sqrt{|m|}$, così $-n^2 < -|m| = m$. Quindi $\inf A = -\infty$; invece $\max A = 0$.

---

!!! note "Vedi anche"
    [Valore assoluto e disequazioni](05-valore-assoluto-e-disequazioni.md) — gli strumenti per descrivere gli insiemi della retta come soluzioni di disequazioni.
