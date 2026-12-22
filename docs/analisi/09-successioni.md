# Successioni e loro limiti

Una successione è un elenco infinito di numeri $a_0, a_1, a_2, \dots$ Il limite descrive dove «va a finire» l'elenco quando l'indice cresce. È il primo incontro con il concetto di limite, nella forma più semplice: tutte le idee e i teoremi di questo capitolo torneranno, quasi identici, per i limiti di funzioni.

!!! note "Prerequisiti"
    [Intervalli, estremo superiore e inferiore](04-estremo-superiore.md) · [Valore assoluto e disequazioni](05-valore-assoluto-e-disequazioni.md) · [Funzioni elementari](08-funzioni-elementari.md)

---

## 1. Intorni

!!! tip "Da ricordare"
    - **Intorno** di $x_0 \in \mathbb{R}$ di raggio $r > 0$: $\ I_r(x_0) = (x_0 - r, x_0 + r) = \{x : |x - x_0| < r\}$.
    - **Intorno bucato**: lo stesso senza il centro, $\{x : 0 < |x - x_0| < r\}$.
    - Intorno di $+\infty$: una semiretta $(a, +\infty)$; intorno di $-\infty$: una semiretta $(-\infty, b)$.

L'insieme $\overline{\mathbb{R}} = \mathbb{R} \cup \{-\infty, +\infty\}$ si chiama **retta reale estesa**. Grazie agli intorni, le definizioni di limite si possono dare in un'unica forma per punti finiti e infiniti.

---

## 2. Successioni

Una **successione** è una funzione $a: \mathbb{N} \to \mathbb{R}$, $n \mapsto a_n$. Si scrive $(a_n)$ o $\{a_n\}_{n \in \mathbb{N}}$. A volte è definita solo da un certo indice in poi: $a_n = \tfrac{1}{n}$ ha senso per $n \geq 1$.

Esempi: $a_n = n^2$ ($0, 1, 4, 9, \dots$); $b_n = (-1)^n$ ($1, -1, 1, -1, \dots$); $c_n = \tfrac{1}{n + 1}$ ($1, \tfrac{1}{2}, \tfrac{1}{3}, \dots$).

### 2.1 «Definitivamente»

!!! tip "Da ricordare"
    Una proprietà $P(n)$ vale **definitivamente** se esiste $n_0$ tale che $P(n)$ è vera per ogni $n > n_0$: può essere falsa per un numero finito di indici, ma da un certo punto in poi è sempre vera.

Esempio: $n^2 - 10 > 0$ definitivamente (per $n > 3$). Il limite dipende solo da ciò che accade definitivamente: cambiare un numero finito di termini non cambia il limite.

---

## 3. Le definizioni di limite

Una successione può comportarsi in quattro modi.

!!! tip "Da ricordare"
    1. **Converge** a $l \in \mathbb{R}$, $\ \lim_{n\to\infty} a_n = l$:

        $$
        \forall \varepsilon > 0 \ \ \exists n_\varepsilon: \ \ n > n_\varepsilon \Rightarrow |a_n - l| < \varepsilon.
        $$

    2. **Diverge a $+\infty$**:

        $$
        \forall A \in \mathbb{R} \ \ \exists n_A: \ \ n > n_A \Rightarrow a_n > A.
        $$

    3. **Diverge a $-\infty$**: $\ \forall A\ \exists n_A: \ n > n_A \Rightarrow a_n < A$.
    4. È **indeterminata** (o oscillante) se non accade nessuno dei tre casi precedenti.

    Nei primi tre casi la successione si dice **regolare**.

!!! note "A parole"
    La definizione di convergenza si legge un pezzo alla volta:

    | Simboli | Si legge |
    | --- | --- |
    | $\forall \varepsilon > 0$ | qualunque tolleranza $\varepsilon$ si fissi, anche piccolissima |
    | $\exists n_\varepsilon$ | c'è un indice $n_\varepsilon$ (che dipende da $\varepsilon$) |
    | $n > n_\varepsilon \Rightarrow$ | tale che, da quell'indice in poi, |
    | $\lvert a_n - l\rvert < \varepsilon$ | i termini distano da $l$ meno di $\varepsilon$ |

    Cioè: $a_n \to l$ se, comunque si fissi una striscia attorno a $l$ di semiampiezza $\varepsilon$, i termini **definitivamente** cadono nella striscia. Più piccolo è $\varepsilon$, più grande serve in genere $n_\varepsilon$: per stare più vicini a $l$ bisogna andare più avanti nella successione.

    Si può pensare a una sfida. Uno sceglie la tolleranza $\varepsilon$, l'altro deve rispondere con un indice $n_\varepsilon$ oltre il quale tutti i termini rispettano la tolleranza. La successione converge a $l$ se chi risponde vince **qualunque** $\varepsilon$ gli venga proposto.

    Per la divergenza a $+\infty$ la sfida è con una soglia: comunque si fissi un numero $A$, anche enorme, **da un certo indice in poi tutti i termini stanno sopra $A$**. Per $-\infty$, sotto $A$. Non basta che qualche termine superi la soglia: devono superarla tutti, da un certo punto in poi.

<figure>
<svg viewBox="0 0 440 230" width="440" role="img" aria-label="Termini della successione arcotangente di n con la striscia di ampiezza epsilon attorno a pi mezzi" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="177.8" x2="422.0" y2="177.8" stroke-width="1"/>
    <line x1="98.4" y1="208.0" x2="98.4" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 416.0 173.8 L 422.0 177.8 L 416.0 181.8"/>
    <path stroke-width="1" d="M 94.4 24.0 L 98.4 18.0 L 102.4 24.0"/>
    <path d="M 90.8 83.9 L 410.0 83.9 L 410.0 39.5 L 90.8 39.5 Z" fill="currentColor" fill-opacity="0.12" stroke="none"/>
    <line x1="90.8" y1="61.7" x2="410.0" y2="61.7" stroke-width="1" stroke-dasharray="5 4"/>
    <circle cx="98.4" cy="177.8" r="3.5" fill="none" stroke-width="1.5"/>
    <circle cx="113.6" cy="119.8" r="3.5" fill="none" stroke-width="1.5"/>
    <circle cx="128.8" cy="96.0" r="3.5" fill="none" stroke-width="1.5"/>
    <circle cx="144.0" cy="85.5" r="3.5" fill="none" stroke-width="1.5"/>
    <circle cx="159.2" cy="79.8" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="174.4" cy="76.3" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="189.6" cy="73.9" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="204.8" cy="72.2" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="220.0" cy="70.9" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="235.2" cy="69.9" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="250.4" cy="69.1" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="265.6" cy="68.4" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="280.8" cy="67.9" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="296.0" cy="67.4" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="311.2" cy="67.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="326.4" cy="66.6" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="341.6" cy="66.3" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="356.8" cy="66.1" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="372.0" cy="65.8" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="387.2" cy="65.6" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="402.4" cy="65.4" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="95.4" y1="61.7" x2="101.4" y2="61.7" stroke-width="1"/>
    <line x1="95.4" y1="83.9" x2="101.4" y2="83.9" stroke-width="1"/>
    <line x1="144.0" y1="174.8" x2="144.0" y2="180.8" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="414.0" y="193.8">n</text>
    <text x="104.4" y="22.0">aₙ</text>
    <text x="92.4" y="65.7" text-anchor="end">π/2</text>
    <text x="92.4" y="87.9" text-anchor="end">π/2 − ε</text>
    <text x="144.0" y="193.8" text-anchor="middle">nε</text>
  </g>
</svg>
<figcaption>I termini aₙ = arctan n. Fissata la striscia di semiampiezza ε attorno a π/2, per n &gt; nε (pallini pieni) tutti i termini cadono nella striscia.</figcaption>
</figure>

Esempi:

- $\arctan n \to \tfrac{\pi}{2}$, come nella figura.
- $n^2 \to +\infty$: dato $A > 0$, basta $n > \sqrt{A}$. Per esempio per superare $A = 10^{12}$ servono indici oltre $10^6$.
- $(-1)^n$ è indeterminata: non può convergere a un $l$, perché una striscia di semiampiezza $\tfrac{1}{2}$ attorno a $l$ non può contenere sia $1$ sia $-1$; e ovviamente non diverge. Anche $\sin n$ è indeterminata.

### Esempio svolto: verifica di un limite

**Testo.** Verificare con la definizione che $\dfrac{3n}{n^2 + 2} \to 0$.

**Svolgimento.**

1. Si deve trovare, per ogni $\varepsilon > 0$, un $n_\varepsilon$ tale che $\left|\dfrac{3n}{n^2 + 2}\right| < \varepsilon$ per $n > n_\varepsilon$.
2. Risolvere la disequazione esattamente è scomodo. Si **maggiora**: per $n \geq 1$, $\ \dfrac{3n}{n^2 + 2} < \dfrac{3n}{n^2} = \dfrac{3}{n}$.
3. Basta allora $\dfrac{3}{n} < \varepsilon$, cioè $n > \dfrac{3}{\varepsilon}$.

**Risultato.** Con $n_\varepsilon = \left[\tfrac{3}{\varepsilon}\right]$ la definizione è soddisfatta.

!!! tip "Da ricordare"
    Nelle verifiche non serve il più piccolo $n_\varepsilon$ possibile: serve **un** $n_\varepsilon$ che funzioni. Per questo è lecito maggiorare.

---

## 4. Successioni monotone

$(a_n)$ è **crescente** se $a_{n+1} \geq a_n$ per ogni $n$, **strettamente crescente** se $a_{n+1} > a_n$; analogamente decrescente. Esempio: $b_n = \tfrac{1}{n + 5}$ è strettamente decrescente.

!!! tip "Teorema (regolarità delle successioni monotone)"
    Ogni successione monotona è regolare. Precisamente, se $(a_n)$ è crescente:

    - se è limitata superiormente, converge a $\sup\{a_n\}$;
    - se non è limitata superiormente, diverge a $+\infty$.

    Analogamente, una successione decrescente tende a $\inf\{a_n\}$ (finito o $-\infty$).

**Dimostrazione (crescente e limitata superiormente).**

1. L'insieme dei valori $\{a_n\}$ non è vuoto ed è limitato superiormente. Per la [completezza](04-estremo-superiore.md#4-la-completezza-di-r) ha un estremo superiore finito: $l = \sup\{a_n\} \in \mathbb{R}$.
2. Bisogna mostrare che $a_n \to l$, cioè che per ogni $\varepsilon > 0$ si ha definitivamente $l - \varepsilon < a_n < l + \varepsilon$. Si fissa $\varepsilon > 0$ e si usano le due proprietà che caratterizzano il sup:
    - $l$ è un maggiorante: $a_n \leq l$ per ogni $n$, quindi a maggior ragione $a_n < l + \varepsilon$ per ogni $n$;
    - $l$ è il **più piccolo** dei maggioranti, quindi $l - \varepsilon$ non è un maggiorante: esiste un indice $n_\varepsilon$ con $a_{n_\varepsilon} > l - \varepsilon$.
3. Qui serve la crescenza: per ogni $n > n_\varepsilon$ si ha $a_n \geq a_{n_\varepsilon}$, quindi anche $a_n > l - \varepsilon$. Un solo termine sopra $l - \varepsilon$ trascina sopra $l - \varepsilon$ tutti quelli successivi.
4. Mettendo insieme i punti 2 e 3, per ogni $n > n_\varepsilon$ vale $l - \varepsilon < a_n \leq l < l + \varepsilon$, cioè $|a_n - l| < \varepsilon$. Poiché $\varepsilon$ era arbitrario, $a_n \to l$.

**Caso non limitato superiormente.** Bisogna mostrare che per ogni $A$ si ha definitivamente $a_n > A$. «Non limitata superiormente» vuol dire che nessun numero è un maggiorante: per ogni $A$ esiste un termine $a_{n_A} > A$. Per la crescenza, per ogni $n > n_A$ si ha $a_n \geq a_{n_A} > A$. Quindi $a_n \to +\infty$.

Il caso decrescente è lo stesso, con l'estremo inferiore al posto del superiore e le disuguaglianze rovesciate.

### 4.1 Il numero di Nepero

La successione

$$
a_n = \left(1 + \frac{1}{n}\right)^n
$$

è strettamente crescente e verifica $a_n < 3$ per ogni $n$. Per il teorema converge; il suo limite è il **numero di Nepero**

$$
e = \lim_{n\to\infty}\left(1 + \frac{1}{n}\right)^n \approx 2{,}71828.
$$

!!! info "Approfondimento"
    La crescenza e la limitazione si dimostrano sviluppando con il binomio di Newton.

    1. Per il binomio, $a_n = \displaystyle\sum_{k=0}^{n} \binom{n}{k}\frac{1}{n^k}$. Scrivendo $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!}$ e dividendo ciascuno dei $k$ fattori del numeratore per uno degli $n$ del denominatore:

        $$
        \binom{n}{k}\frac{1}{n^k} = \frac{1}{k!}\cdot\frac{n}{n}\cdot\frac{n-1}{n}\cdots\frac{n-k+1}{n} = \frac{1}{k!}\left(1 - \frac{1}{n}\right)\left(1 - \frac{2}{n}\right)\cdots\left(1 - \frac{k-1}{n}\right).
        $$

    2. **Crescenza.** Passando da $n$ a $n + 1$, ogni fattore $\left(1 - \frac{j}{n}\right)$ diventa $\left(1 - \frac{j}{n+1}\right)$, che è più grande: nessun addendo diminuisce (quelli con $k = 0$ e $k = 1$ restano uguali a 1, gli altri crescono). Inoltre $a_{n+1}$ ha un addendo positivo in più ($k = n + 1$). Quindi $a_{n+1} > a_n$.
    3. **Limitazione.** Ogni fattore $\left(1 - \frac{j}{n}\right)$ è al più 1, quindi l'addendo $k$-esimo è al più $\frac{1}{k!}$. Inoltre $k! = 1 \cdot 2 \cdot 3 \cdots k \geq 1 \cdot 2 \cdot 2 \cdots 2 = 2^{k-1}$, cioè $\frac{1}{k!} \leq \frac{1}{2^{k-1}}$. Sommando (l'addendo $k = 0$ vale 1):

        $$
        a_n \leq 1 + \left(1 + \frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2^{n-1}}\right) < 1 + 2 = 3,
        $$

        perché la somma fra parentesi è $2 - \frac{1}{2^{n-1}} < 2$.

---

## 5. Teoremi sui limiti

!!! tip "Teorema (unicità del limite)"
    Se una successione ha limite, il limite è unico.

L'idea: se $a_n$ tendesse a $l_1 \neq l_2$, prendendo $\varepsilon = \tfrac{|l_1 - l_2|}{3}$ le due strisce sarebbero disgiunte, ma definitivamente i termini dovrebbero stare in entrambe. La dimostrazione dettagliata è identica a quella per le funzioni, nel capitolo sui [limiti di funzioni](10-limiti-di-funzioni.md#3-teoremi-sui-limiti).

!!! tip "Teorema (limitatezza)"
    Una successione convergente è limitata.

**Dimostrazione.** Sia $a_n \to l$. L'idea è dividere i termini in due gruppi: da un certo punto in poi stanno vicino a $l$; prima di quel punto sono in numero finito.

1. Nella definizione di limite si sceglie $\varepsilon = 1$: esiste $n_1$ tale che $l - 1 < a_n < l + 1$ per ogni $n > n_1$. I termini di questo gruppo stanno fra $l - 1$ e $l + 1$.
2. Restano i termini $a_0, a_1, \dots, a_{n_1}$. Sono in numero finito, quindi fra loro ce n'è uno più piccolo e uno più grande.
3. Come minorante si prende il più piccolo fra questi termini e $l - 1$; come maggiorante il più grande fra questi termini e $l + 1$:

    $$
    m = \min\{a_0, \dots, a_{n_1}, l - 1\}, \qquad M = \max\{a_0, \dots, a_{n_1}, l + 1\}.
    $$

    Ogni termine appartiene a uno dei due gruppi, e in entrambi i casi è compreso fra $m$ e $M$. Quindi $m \leq a_n \leq M$ per ogni $n$.

!!! warning "Attenzione"
    Il viceversa è falso: $(-1)^n$ è limitata ma non converge.

!!! tip "Teorema (confronto)"
    Se $a_n \to l$, $b_n \to m$ e $a_n \leq b_n$ definitivamente, allora $l \leq m$.

!!! warning "Attenzione"
    Anche se $a_n < b_n$ in senso stretto, al limite si può avere solo $l \leq m$: per esempio $0 < \tfrac{1}{n}$ ma i limiti sono entrambi 0.

!!! tip "Teorema dei carabinieri"
    Se $a_n \leq b_n \leq c_n$ definitivamente e $a_n \to l$, $c_n \to l$, allora anche $b_n \to l$.

**Dimostrazione.** Fissato $\varepsilon > 0$, bisogna mostrare che definitivamente $l - \varepsilon < b_n < l + \varepsilon$.

1. Poiché $a_n \to l$, esiste $n_1$ tale che $l - \varepsilon < a_n$ per ogni $n > n_1$.
2. Poiché $c_n \to l$, esiste $n_2$ tale che $c_n < l + \varepsilon$ per ogni $n > n_2$.
3. Per ipotesi esiste $n_3$ tale che $a_n \leq b_n \leq c_n$ per ogni $n > n_3$.
4. Per $n > \max\{n_1, n_2, n_3\}$ valgono tutte e tre le cose insieme, e si possono concatenare:

    $$
    l - \varepsilon < a_n \leq b_n \leq c_n < l + \varepsilon.
    $$

    Quindi $|b_n - l| < \varepsilon$ definitivamente. Poiché $\varepsilon$ era arbitrario, $b_n \to l$.

!!! tip "Corollario"
    Il prodotto di una successione **infinitesima** (che tende a 0) per una successione **limitata** è infinitesimo.

**Dimostrazione.** Sia $|b_n| \leq K$ per ogni $n$ e $a_n \to 0$.

1. $|a_n b_n| = |a_n|\,|b_n| \leq K|a_n|$. Per la proprietà 4 del [valore assoluto](05-valore-assoluto-e-disequazioni.md#11-proprieta) questo vuol dire $-K|a_n| \leq a_n b_n \leq K|a_n|$.
2. Le due successioni esterne tendono a 0: $|a_n| \to 0$ (la distanza di $|a_n|$ da 0 è la stessa di $a_n$), quindi $\pm K|a_n| \to 0$.
3. Per i carabinieri anche la successione in mezzo tende a 0: $a_n b_n \to 0$.

**Esempio.** $\dfrac{\sin n \cos n}{n^2 + 1} \to 0$: il numeratore è $\tfrac{1}{2}\sin 2n \in [-\tfrac{1}{2}, \tfrac{1}{2}]$, limitato, e $\tfrac{1}{n^2 + 1} \to 0$.

### 5.1 Algebra dei limiti

Se $a_n \to l$ e $b_n \to m$, con $l, m \in \mathbb{R}$:

$$
a_n \pm b_n \to l \pm m, \qquad a_n b_n \to l m, \qquad \frac{a_n}{b_n} \to \frac{l}{m} \ \ (m \neq 0).
$$

Le regole si estendono ai limiti infiniti con le convenzioni $l + \infty = +\infty$, $l \cdot (+\infty) = +\infty$ se $l > 0$, $\tfrac{l}{\pm\infty} = 0$, $\tfrac{l}{0^+} = +\infty$ se $l > 0$, e così via.

!!! warning "Attenzione"
    Restano **forme indeterminate**, in cui il risultato dipende dalle successioni e va studiato caso per caso:

    $$
    +\infty - \infty, \qquad 0 \cdot \infty, \qquad \frac{0}{0}, \qquad \frac{\infty}{\infty}, \qquad 1^\infty, \qquad 0^0, \qquad \infty^0.
    $$

### 5.2 La successione geometrica

!!! tip "Da ricordare"
    $$
    \lim_{n\to\infty} q^n = \begin{cases} 0 & |q| < 1 \\ 1 & q = 1 \\ +\infty & q > 1 \\ \text{non esiste} & q \leq -1 \end{cases}
    $$

Esempi: $\left(\tfrac{2}{5}\right)^n \to 0$, $\ 3^n \to +\infty$, $\ (-2)^n$ oscilla con ampiezza crescente.

---

## 6. Criteri del rapporto e della radice

!!! tip "Teorema (criterio del rapporto)"
    Sia $a_n > 0$ definitivamente e $\displaystyle\lim_{n\to\infty}\frac{a_{n+1}}{a_n} = l$. Allora:

    - se $l < 1$, $\ a_n \to 0$;
    - se $l > 1$ (anche $l = +\infty$), $\ a_n \to +\infty$;
    - se $l = 1$ il criterio non dice nulla.

    Il **criterio della radice** è analogo con $\lim \sqrt[n]{a_n} = l$.

L'idea: se il rapporto fra termini consecutivi è definitivamente minore di un numero $q < 1$, la successione decresce almeno come la geometrica $q^n$.

**Dimostrazione (caso $l < 1$).**

1. Il rapporto $\frac{a_{n+1}}{a_n}$ è positivo, quindi $l \geq 0$. Si sceglie un numero $q$ strettamente fra $l$ e 1, per esempio $q = \frac{l + 1}{2}$. Così $0 < q < 1$.
2. Nella definizione di limite si prende $\varepsilon = q - l > 0$: esiste $N$ tale che $\frac{a_{n+1}}{a_n} < l + \varepsilon = q$ per ogni $n \geq N$. Moltiplicando per $a_n > 0$: $a_{n+1} < q\,a_n$.
3. Si applica la disuguaglianza un passo alla volta a partire da $N$:

    $$
    a_{N+1} < q\,a_N, \qquad a_{N+2} < q\,a_{N+1} < q^2 a_N, \qquad \dots, \qquad a_{N+k} < q^k a_N.
    $$

4. Quindi $0 < a_{N+k} < a_N\,q^k$. Poiché $0 < q < 1$, si ha $q^k \to 0$, e per i carabinieri $a_n \to 0$.

**Caso $l > 1$.** Si sceglie $q$ con $1 < q < l$ (se $l = +\infty$ va bene qualunque $q > 1$). Come sopra, definitivamente $a_{n+1} > q\,a_n$, quindi $a_{N+k} > a_N\,q^k \to +\infty$, e per confronto $a_n \to +\infty$.

!!! warning "Attenzione"
    Per $l = 1$ può succedere di tutto: $\tfrac{1}{n} \to 0$, $\ n \to +\infty$, $\ 5 \to 5$, e in tutti e tre i casi il rapporto tende a 1.

---

## 7. Gerarchia degli infiniti

Le successioni che divergono a $+\infty$ non lo fanno tutte alla stessa velocità. Si scrive $a_n \ll b_n$ se $\dfrac{a_n}{b_n} \to 0$.

!!! tip "Da ricordare"
    Per $\alpha > 0$ e $q > 1$:

    $$
    \ln(\ln n) \ll \ln n \ll n^\alpha \ll q^n \ll n! \ll n^n.
    $$

Dimostrazioni di due passaggi con il criterio del rapporto. In entrambi i casi si chiama $a_n$ il quoziente da studiare e si calcola $\frac{a_{n+1}}{a_n}$:

- $a_n = \dfrac{n^\alpha}{q^n}$. Dividere per $a_n$ vuol dire moltiplicare per il reciproco:

    $$
    \frac{a_{n+1}}{a_n} = \frac{(n+1)^\alpha}{q^{n+1}}\cdot\frac{q^n}{n^\alpha} = \left(\frac{n+1}{n}\right)^\alpha \cdot \frac{1}{q} \to 1 \cdot \frac{1}{q} = \frac{1}{q} < 1,
    $$

    perché $\frac{n+1}{n} = 1 + \frac{1}{n} \to 1$ e $q > 1$. Per il criterio, $a_n \to 0$.

- $a_n = \dfrac{n!}{n^n}$. Usando $(n+1)! = (n+1)\,n!$:

    $$
    \frac{a_{n+1}}{a_n} = \frac{(n+1)!}{(n+1)^{n+1}} \cdot \frac{n^n}{n!} = \frac{(n+1)\, n^n}{(n+1)^{n+1}} = \frac{n^n}{(n+1)^n} = \left(\frac{n}{n+1}\right)^n = \frac{1}{\left(1 + \frac{1}{n}\right)^n} \to \frac{1}{e} < 1.
    $$

    Per il criterio, $a_n \to 0$.

### Esempio svolto

**Testo.** Calcolare $\displaystyle\lim_{n\to\infty} \frac{4^n + n^5}{3^n + n^{10}}$.

**Svolgimento.**

1. È una forma $\tfrac{\infty}{\infty}$. Per la gerarchia, al numeratore domina $4^n$ e al denominatore $3^n$.
2. Si raccolgono i termini dominanti:

    $$
    \frac{4^n\left(1 + \frac{n^5}{4^n}\right)}{3^n\left(1 + \frac{n^{10}}{3^n}\right)} = \left(\frac{4}{3}\right)^n \cdot \frac{1 + \frac{n^5}{4^n}}{1 + \frac{n^{10}}{3^n}}.
    $$

3. La frazione tende a $\tfrac{1 + 0}{1 + 0} = 1$, mentre $\left(\tfrac{4}{3}\right)^n \to +\infty$.

**Risultato.** Il limite è $+\infty$.

---

## Esercizi

1. Verificare con la definizione che $\dfrac{2n + 1}{n + 3} \to 2$.

    ??? question "Soluzione"
        $\left|\dfrac{2n + 1}{n + 3} - 2\right| = \dfrac{5}{n + 3} < \varepsilon \iff n > \dfrac{5}{\varepsilon} - 3$. Basta $n_\varepsilon = \left[\tfrac{5}{\varepsilon}\right]$.

2. Calcolare $\displaystyle\lim \frac{3n^2 - n + 4}{5n^2 + 7}$ e $\displaystyle\lim \frac{n^3 + 1}{n^2 - 2}$.

    ??? question "Soluzione"
        Raccogliendo $n^2$: $\dfrac{3 - 1/n + 4/n^2}{5 + 7/n^2} \to \dfrac{3}{5}$. Il secondo, raccogliendo $n^2$: $\dfrac{n + 1/n^2}{1 - 2/n^2} \to +\infty$.

3. Calcolare $\displaystyle\lim \frac{(-1)^n n + \cos n}{n^2}$.

    ??? question "Soluzione"
        $\dfrac{(-1)^n}{n} + \dfrac{\cos n}{n^2}$: entrambi sono infinitesimo per limitato, quindi il limite è $0$.

4. Usando il criterio del rapporto, calcolare $\displaystyle\lim \frac{5^n}{n!}$ e $\displaystyle\lim \frac{n^3}{2^n}$.

    ??? question "Soluzione"
        Primo: $\dfrac{5^{n+1}}{(n+1)!}\cdot\dfrac{n!}{5^n} = \dfrac{5}{n + 1} \to 0 < 1$, limite $0$. Secondo: $\left(\dfrac{n+1}{n}\right)^3 \dfrac{1}{2} \to \dfrac{1}{2} < 1$, limite $0$.

5. Calcolare $\displaystyle\lim \frac{2^n + n^4 + \ln n}{3^n - n^2}$.

    ??? question "Soluzione"
        Dominano $2^n$ sopra e $3^n$ sotto: il limite è quello di $\left(\tfrac{2}{3}\right)^n$, cioè $0$.

6. Dire se $a_n = \dfrac{n}{n + 1}$ è monotona, se è limitata e qual è il suo limite.

    ??? question "Soluzione"
        $a_n = 1 - \dfrac{1}{n + 1}$ è strettamente crescente (si sottrae una quantità sempre più piccola), $0 \leq a_n < 1$. Per il teorema sulle monotone tende a $\sup = 1$.

7. Calcolare $\displaystyle\lim \left(\sqrt{n^2 + 3n} - n\right)$.

    ??? question "Soluzione"
        Forma $\infty - \infty$. Moltiplicando e dividendo per $\sqrt{n^2 + 3n} + n$: $\dfrac{3n}{\sqrt{n^2 + 3n} + n} = \dfrac{3}{\sqrt{1 + 3/n} + 1} \to \dfrac{3}{2}$.

8. Trovare il limite di $b_n = (-1)^{2n+1} - n^3$ e dire se è limitata superiormente o inferiormente.

    ??? question "Soluzione"
        $2n + 1$ è sempre dispari, quindi $(-1)^{2n+1} = -1$ e $b_n = -1 - n^3$: strettamente decrescente, limitata superiormente (massimo $b_0 = -1$), non inferiormente; $b_n \to -\infty$.

---

!!! note "Vedi anche"
    [Limiti di funzioni](10-limiti-di-funzioni.md) — le stesse idee quando la variabile è un numero reale.
