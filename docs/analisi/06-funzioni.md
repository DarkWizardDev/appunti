# Funzioni: definizioni e proprietà

La funzione è il concetto centrale dell'analisi: una legge che a ogni elemento di un insieme associa esattamente un elemento di un altro. Il capitolo dà le definizioni di base (dominio, grafico, immagine) e le proprietà con cui si descrive una funzione: iniettività, suriettività, monotonia, limitatezza, simmetrie, periodicità.

!!! note "Prerequisiti"
    [Insiemi](02-insiemi.md) · [Intervalli, estremo superiore e inferiore](04-estremo-superiore.md) · [Valore assoluto e disequazioni](05-valore-assoluto-e-disequazioni.md)

---

## 1. Relazioni e funzioni

Una **relazione** fra $A$ e $B$ è un qualunque sottoinsieme di $A \times B$ (il [prodotto cartesiano](02-insiemi.md#4-prodotto-cartesiano)). Per esempio $R = \{(x, y) \in \mathbb{R}^2 : |y| = 2\}$ contiene le coppie $(0, 2)$, $(0, -2)$, $(\pi, 2)$, $(-7, -2)$: nel piano sono le due rette orizzontali $y = 2$ e $y = -2$.

!!! tip "Da ricordare"
    Una **funzione** $f: X \to Y$ è una relazione che a **ogni** $x \in X$ associa **uno e un solo** $y \in Y$:

    $$
    \forall x \in X \ \ \exists!\, y \in Y: \ y = f(x).
    $$

    $X$ è il **dominio**, $Y$ il **codominio**; $y = f(x)$ è l'**immagine** di $x$, e $x$ è una **controimmagine** di $y$.

!!! note "A parole"
    La formula si legge un pezzo alla volta:

    | Simboli | Si legge |
    | --- | --- |
    | $\forall x \in X$ | prendo un qualunque elemento $x$ del dominio |
    | $\exists!\, y \in Y$ | c'è uno e un solo elemento $y$ del codominio |
    | $y = f(x)$ | ed è quello che la funzione associa a $x$ |

    Pensando la funzione come un insieme di frecce che vanno da $X$ a $Y$: **da ogni punto di $X$ parte esattamente una freccia**. Nessun $x$ può restare senza freccia («ogni») e nessun $x$ può averne due («uno solo»). Sul codominio invece la definizione non chiede niente: un $y$ può ricevere molte frecce, una sola o nessuna.

    L'immagine di $x$ è il punto dove arriva la sua freccia. Una controimmagine di $y$ è un punto da cui parte una freccia che arriva in $y$: si dice «**una** controimmagine» perché possono essercene diverse, o anche nessuna.

    **Esempio.** $X$ = gli studenti di una classe, $Y$ = i giorni dell'anno, $f$ = «giorno del compleanno». È una funzione: ognuno ha un compleanno, e uno solo. Che due studenti festeggino lo stesso giorno, o che molti giorni non siano il compleanno di nessuno, non conta. Invece «$x \mapsto$ un fratello di $x$» non è una funzione: c'è chi non ha fratelli e c'è chi ne ha più di uno.

Quando $X, Y \subseteq \mathbb{R}$ si parla di **funzione reale di variabile reale**. Se il dominio non è indicato, si intende il **dominio naturale**: il più grande sottoinsieme di $\mathbb{R}$ in cui l'espressione ha senso. Per $f(x) = \dfrac{\sqrt{x + 3}}{x - 1}$ il dominio naturale è $[-3, 1) \cup (1, +\infty)$.

La relazione $R$ dell'esempio non è una funzione da $\mathbb{R}$ a $\mathbb{R}$: a $x = 0$ corrispondono due valori di $y$. Lo stesso vale per la circonferenza $x^2 + y^2 = 1$: ogni $x \in (-1, 1)$ ha due $y$. Invece la semicirconferenza superiore $\{x^2 + y^2 = 1,\ y \geq 0\}$ è il grafico della funzione $f(x) = \sqrt{1 - x^2}$, con dominio $[-1, 1]$.

!!! tip "Da ricordare"
    Il **grafico** di $f$ è l'insieme delle coppie $(x, f(x))$:

    $$
    G_f = \{(x, y) \in X \times Y : \ y = f(x)\}.
    $$

    Una curva del piano è il grafico di una funzione di $x$ se e solo se ogni retta verticale la incontra **al più una volta**.

A parole: il grafico è il disegno della funzione, cioè l'insieme dei punti del piano che stanno, sopra ogni $x$ del dominio, all'altezza $f(x)$. Il criterio delle rette verticali è la definizione di funzione vista sul disegno: la retta verticale che passa per $x$ incontra il grafico nei punti di ascissa $x$, e la funzione deve dare un solo valore in $x$.

---

## 2. Immagine e controimmagine

!!! tip "Da ricordare"
    - L'**immagine** di $A \subseteq X$ è $f(A) = \{f(x) : x \in A\} = \{y \in Y : \exists x \in A,\ f(x) = y\}$.
    - L'**immagine di $f$** è $\operatorname{Im} f = f(X)$, l'insieme dei valori effettivamente assunti.
    - La **controimmagine** di $B \subseteq Y$ è $f^{-1}(B) = \{x \in X : f(x) \in B\}$.

!!! note "A parole"
    - **Immagine di $A$**: si prendono tutti i punti di $A$, si applica $f$ a ciascuno e si raccolgono i risultati. La seconda scrittura, $\{y \in Y : \exists x \in A,\ f(x) = y\}$, dice la stessa cosa dal punto di vista di $y$: un valore $y$ sta in $f(A)$ se **almeno un** punto di $A$ arriva in $y$.
    - **Immagine di $f$**: tutti i valori che la funzione assume davvero. Il codominio $Y$ dice solo dove la funzione può arrivare, l'immagine dice dove arriva; l'immagine sta sempre dentro il codominio, ma può essere più piccola.
    - **Controimmagine di $B$**: è la domanda al contrario. Si parte da un insieme $B$ di valori e ci si chiede: quali punti del dominio vanno a finire dentro $B$? Si raccolgono tutti, anche se sono molti; se nessuno ci finisce, la controimmagine è vuota.

    In pratica: l'immagine si trova **calcolando** $f$, la controimmagine **risolvendo** un'equazione o una disequazione. $f^{-1}(B)$ è l'insieme delle soluzioni di $f(x) \in B$.

    **Esempio con quattro punti.** $X = \{1, 2, 3, 4\}$, $Y = \{a, b, c\}$, con $f(1) = f(2) = a$ e $f(3) = f(4) = b$.

    - $f(\{1, 2\}) = \{a\}$: i due punti finiscono nello stesso posto, e nell'immagine $a$ compare una volta sola.
    - $\operatorname{Im} f = \{a, b\}$: la $c$ non viene mai raggiunta, quindi l'immagine è più piccola del codominio.
    - $f^{-1}(\{a\}) = \{1, 2\}$: i punti che vanno in $a$ sono due.
    - $f^{-1}(\{c\}) = \varnothing$: in $c$ non arriva nessuno.

Esempio con $f(x) = 3^x$, $f: \mathbb{R} \to \mathbb{R}$:

- $f([0, 2]) = [1, 9]$, perché $3^x$ è crescente e continua: va da $3^0 = 1$ a $3^2 = 9$ assumendo tutti i valori intermedi;
- $\operatorname{Im} f = (0, +\infty)$, diversa dal codominio $\mathbb{R}$;
- $f^{-1}([3, 9]) = [1, 2]$;
- $f^{-1}((-\infty, 0]) = \varnothing$: nessun $x$ ha $3^x \leq 0$.

!!! warning "Attenzione"
    Il simbolo $f^{-1}(B)$ per la controimmagine ha senso **sempre**, anche quando $f$ non è invertibile. Non va confuso con la funzione inversa $f^{-1}$, che esiste solo per le funzioni iniettive.

---

## 3. Iniettività e suriettività

!!! tip "Da ricordare"
    - $f$ è **suriettiva** se $\operatorname{Im} f = Y$: $\ \forall y \in Y \ \exists x \in X: f(x) = y$.
    - $f$ è **iniettiva** se a punti diversi corrispondono immagini diverse: $\ x_1 \neq x_2 \Rightarrow f(x_1) \neq f(x_2)$. Equivalentemente (contronominale): $f(x_1) = f(x_2) \Rightarrow x_1 = x_2$.
    - $f$ è **biiettiva** (o biunivoca) se è iniettiva e suriettiva: $\forall y \in Y \ \exists!\, x \in X: f(x) = y$.

!!! note "A parole"
    **Suriettiva.** La formula $\forall y \in Y \ \exists x \in X: f(x) = y$ si legge: «qualunque elemento $y$ del codominio io scelga, c'è almeno un $x$ nel dominio che la funzione manda in $y$». Cioè **ogni elemento del codominio viene raggiunto almeno una volta**: nessun valore di $Y$ resta scoperto, e l'immagine riempie tutto il codominio. Detto con le equazioni: per ogni $y \in Y$, l'equazione $f(x) = y$ ha **almeno una** soluzione.

    **Iniettiva.** $x_1 \neq x_2 \Rightarrow f(x_1) \neq f(x_2)$ (sottinteso: per ogni coppia di punti $x_1, x_2$ del dominio) si legge: «se parto da due punti diversi, arrivo in due punti diversi». Cioè **due punti diversi non finiscono mai nello stesso posto**, e ogni elemento del codominio viene raggiunto **al più una volta**. Per ogni $y \in Y$ l'equazione $f(x) = y$ ha **al più una** soluzione (una o nessuna).

    La forma contronominale dice la stessa cosa al contrario: «se due punti hanno la stessa immagine, allora erano lo stesso punto». È quella che si usa per dimostrare che una funzione è iniettiva: si suppone $f(x_1) = f(x_2)$ e si fanno i conti fino a ottenere $x_1 = x_2$. Per dimostrare che **non** lo è basta invece un controesempio: due punti diversi con la stessa immagine.

    **Biiettiva.** $\forall y \in Y \ \exists!\, x \in X: f(x) = y$ si legge: «ogni elemento del codominio è raggiunto da **uno e un solo** punto del dominio». «Almeno uno» (suriettiva) più «al più uno» (iniettiva) fa «esattamente uno»: gli elementi di $X$ e di $Y$ si accoppiano a due a due, senza che ne avanzi nessuno da una parte o dall'altra. L'equazione $f(x) = y$ ha **una e una sola** soluzione per ogni $y \in Y$.

Riassumendo, tutto dipende da **quante frecce arrivano** in ciascun punto del codominio, cioè da quante soluzioni ha l'equazione $f(x) = y$:

| $f$ è | in ogni $y \in Y$ arrivano | l'equazione $f(x) = y$ ha |
| --- | --- | --- |
| una funzione qualunque | quante frecce si vuole, anche nessuna | un numero qualunque di soluzioni |
| iniettiva | al più una freccia | al più una soluzione |
| suriettiva | almeno una freccia | almeno una soluzione |
| biiettiva | esattamente una freccia | esattamente una soluzione |

<figure>
<svg viewBox="0 0 510 410" width="510" role="img" aria-label="Quattro diagrammi a frecce fra due insiemi X e Y: una funzione né iniettiva né suriettiva, una iniettiva ma non suriettiva, una suriettiva ma non iniettiva e una biiettiva" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <ellipse cx="70" cy="105" rx="34" ry="66" stroke-width="1.2"/>
    <ellipse cx="180" cy="105" rx="34" ry="66" stroke-width="1.2"/>
    <line x1="77.0" y1="69.0" x2="173.0" y2="69.0" stroke-width="1.3"/>
    <path d="M 166.0 72.5 L 173.0 69.0 L 166.0 65.5" stroke-width="1.3"/>
    <line x1="76.7" y1="102.8" x2="173.3" y2="71.2" stroke-width="1.3"/>
    <path d="M 167.8 76.7 L 173.3 71.2 L 165.6 70.0" stroke-width="1.3"/>
    <line x1="76.7" y1="138.8" x2="173.3" y2="107.2" stroke-width="1.3"/>
    <path d="M 167.8 112.7 L 173.3 107.2 L 165.6 106.0" stroke-width="1.3"/>
    <circle cx="70" cy="69.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="70" cy="105.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="70" cy="141.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="180" cy="69.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="180" cy="105.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="180" cy="141.0" r="3.5" fill="none" stroke-width="1.5"/>
    <ellipse cx="330" cy="105" rx="34" ry="66" stroke-width="1.2"/>
    <ellipse cx="440" cy="105" rx="34" ry="66" stroke-width="1.2"/>
    <line x1="336.9" y1="85.9" x2="433.1" y2="70.1" stroke-width="1.3"/>
    <path d="M 426.7 74.7 L 433.1 70.1 L 425.6 67.8" stroke-width="1.3"/>
    <line x1="336.9" y1="124.1" x2="433.1" y2="139.9" stroke-width="1.3"/>
    <path d="M 425.6 142.2 L 433.1 139.9 L 426.7 135.3" stroke-width="1.3"/>
    <circle cx="330" cy="87.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="330" cy="123.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="440" cy="69.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="440" cy="105.0" r="3.5" fill="none" stroke-width="1.5"/>
    <circle cx="440" cy="141.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <ellipse cx="70" cy="315" rx="34" ry="66" stroke-width="1.2"/>
    <ellipse cx="180" cy="315" rx="34" ry="66" stroke-width="1.2"/>
    <line x1="76.9" y1="280.1" x2="173.1" y2="295.9" stroke-width="1.3"/>
    <path d="M 165.6 298.2 L 173.1 295.9 L 166.7 291.3" stroke-width="1.3"/>
    <line x1="76.9" y1="313.9" x2="173.1" y2="298.1" stroke-width="1.3"/>
    <path d="M 166.7 302.7 L 173.1 298.1 L 165.6 295.8" stroke-width="1.3"/>
    <line x1="76.9" y1="349.9" x2="173.1" y2="334.1" stroke-width="1.3"/>
    <path d="M 166.7 338.7 L 173.1 334.1 L 165.6 331.8" stroke-width="1.3"/>
    <circle cx="70" cy="279.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="70" cy="315.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="70" cy="351.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="180" cy="297.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="180" cy="333.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <ellipse cx="330" cy="315" rx="34" ry="66" stroke-width="1.2"/>
    <ellipse cx="440" cy="315" rx="34" ry="66" stroke-width="1.2"/>
    <line x1="336.7" y1="281.2" x2="433.3" y2="312.8" stroke-width="1.3"/>
    <path d="M 425.6 314.0 L 433.3 312.8 L 427.8 307.3" stroke-width="1.3"/>
    <line x1="336.7" y1="312.8" x2="433.3" y2="281.2" stroke-width="1.3"/>
    <path d="M 427.8 286.7 L 433.3 281.2 L 425.6 280.0" stroke-width="1.3"/>
    <line x1="337.0" y1="351.0" x2="433.0" y2="351.0" stroke-width="1.3"/>
    <path d="M 426.0 354.5 L 433.0 351.0 L 426.0 347.5" stroke-width="1.3"/>
    <circle cx="330" cy="279.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="330" cy="315.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="330" cy="351.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="440" cy="279.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="440" cy="315.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="440" cy="351.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="125" y="20" text-anchor="middle" font-weight="bold">né iniettiva né suriettiva</text>
    <text x="70" y="191" text-anchor="middle" font-style="italic">X</text>
    <text x="180" y="191" text-anchor="middle" font-style="italic">Y</text>
    <text x="58" y="73.0" text-anchor="end">1</text>
    <text x="58" y="109.0" text-anchor="end">2</text>
    <text x="58" y="145.0" text-anchor="end">3</text>
    <text x="192" y="73.0">a</text>
    <text x="192" y="109.0">b</text>
    <text x="192" y="145.0">c</text>
    <text x="385" y="20" text-anchor="middle" font-weight="bold">iniettiva, non suriettiva</text>
    <text x="330" y="191" text-anchor="middle" font-style="italic">X</text>
    <text x="440" y="191" text-anchor="middle" font-style="italic">Y</text>
    <text x="318" y="91.0" text-anchor="end">1</text>
    <text x="318" y="127.0" text-anchor="end">2</text>
    <text x="452" y="73.0">a</text>
    <text x="452" y="109.0">b</text>
    <text x="452" y="145.0">c</text>
    <text x="125" y="230" text-anchor="middle" font-weight="bold">suriettiva, non iniettiva</text>
    <text x="70" y="401" text-anchor="middle" font-style="italic">X</text>
    <text x="180" y="401" text-anchor="middle" font-style="italic">Y</text>
    <text x="58" y="283.0" text-anchor="end">1</text>
    <text x="58" y="319.0" text-anchor="end">2</text>
    <text x="58" y="355.0" text-anchor="end">3</text>
    <text x="192" y="301.0">a</text>
    <text x="192" y="337.0">b</text>
    <text x="385" y="230" text-anchor="middle" font-weight="bold">biiettiva</text>
    <text x="330" y="401" text-anchor="middle" font-style="italic">X</text>
    <text x="440" y="401" text-anchor="middle" font-style="italic">Y</text>
    <text x="318" y="283.0" text-anchor="end">1</text>
    <text x="318" y="319.0" text-anchor="end">2</text>
    <text x="318" y="355.0" text-anchor="end">3</text>
    <text x="452" y="283.0">a</text>
    <text x="452" y="319.0">b</text>
    <text x="452" y="355.0">c</text>
  </g>
</svg>
<figcaption>Da ogni punto di X parte sempre una e una sola freccia (sono tutte funzioni). Cambia quello che succede in Y: un punto vuoto non riceve frecce (la funzione non è suriettiva), un punto con due frecce in arrivo vuol dire che la funzione non è iniettiva.</figcaption>
</figure>

**Esempi.**

- $f(x) = 2x + 1$, $f: \mathbb{R} \to \mathbb{R}$, è biiettiva. Suriettiva: dato un qualunque $y$, il punto $x = \tfrac{y - 1}{2}$ dà $f(x) = y$. Iniettiva: se $2x_1 + 1 = 2x_2 + 1$, togliendo 1 e dividendo per 2 si ottiene $x_1 = x_2$.
- $f(x) = x^2$, $f: \mathbb{R} \to \mathbb{R}$, non è iniettiva, perché $-2 \neq 2$ ma $f(-2) = f(2) = 4$: nel 4 arrivano due frecce. Non è neanche suriettiva, perché $x^2 = -1$ non ha soluzioni: il $-1$ non è raggiunto da nessuna freccia.
- In un'aula in cui ogni studente è seduto su una sedia diversa e non c'è nessuna sedia vuota, la funzione «studente $\mapsto$ sedia su cui siede» è biiettiva. Se restano sedie vuote è solo iniettiva; se due studenti condividono una sedia non è più iniettiva.

Graficamente: $f$ è iniettiva se ogni retta orizzontale incontra il grafico al più una volta; è suriettiva se ogni retta orizzontale $y = c$ con $c \in Y$ lo incontra almeno una volta. È la tabella di sopra vista sul disegno: la retta orizzontale ad altezza $c$ incontra il grafico proprio nei punti in cui $f(x) = c$, quindi contare le intersezioni vuol dire contare le soluzioni dell'equazione.

Le proprietà dipendono da dominio e codominio scelti:

| Funzione | iniettiva | suriettiva |
| --- | --- | --- |
| $3^x: \mathbb{R} \to \mathbb{R}$ | sì | no |
| $3^x: \mathbb{R} \to (0, +\infty)$ | sì | sì |
| $x^2: \mathbb{R} \to \mathbb{R}$ | no ($f(-1) = f(1)$) | no |
| $x^2: \mathbb{R} \to [0, +\infty)$ | no | sì |
| $x^2: [0, +\infty) \to [0, +\infty)$ | sì | sì |

Restringendo il dominio si può rendere iniettiva una funzione, restringendo il codominio all'immagine la si rende suriettiva.

---

## 4. Monotonia

!!! tip "Da ricordare"
    Sia $A \subseteq X$. Per ogni $x_1, x_2 \in A$ con $x_1 < x_2$:

    | $f$ su $A$ è | se |
    | --- | --- |
    | crescente | $f(x_1) \leq f(x_2)$ |
    | strettamente crescente | $f(x_1) < f(x_2)$ |
    | decrescente | $f(x_1) \geq f(x_2)$ |
    | strettamente decrescente | $f(x_1) > f(x_2)$ |

    Una funzione con una di queste proprietà si dice **monotona** su $A$.

!!! note "A parole"
    Si confrontano due punti qualsiasi di $A$, uno a sinistra ($x_1$) e uno a destra ($x_2$).

    - **Crescente**: spostandosi verso destra il valore non scende mai (può salire o restare uguale).
    - **Strettamente crescente**: spostandosi verso destra il valore sale sempre; non ci sono tratti piatti.
    - **Decrescente** e **strettamente decrescente**: lo stesso, con «scende» al posto di «sale».

    Sul grafico: percorrendolo da sinistra a destra, una funzione crescente non va mai in discesa. La condizione deve valere per **tutte** le coppie di punti di $A$, non solo per punti vicini: per questo $1/x$ più sotto non è decrescente su tutto il suo dominio.

La monotonia è una proprietà **relativa a un insieme**: $x^2$ è strettamente decrescente su $(-\infty, 0]$ e strettamente crescente su $[0, +\infty)$, ma non è monotona su $\mathbb{R}$.

<figure>
<svg viewBox="0 0 400 240" width="400" role="img" aria-label="Grafico della funzione che vale 2 per x minore o uguale a 1 e x + 1 per x maggiore di 1" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="192.0" x2="382.0" y2="192.0" stroke-width="1"/>
    <line x1="177.0" y1="218.0" x2="177.0" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 376.0 188.0 L 382.0 192.0 L 376.0 196.0"/>
    <path stroke-width="1" d="M 173.0 24.0 L 177.0 18.0 L 181.0 24.0"/>
    <path stroke-width="2.2" d="M 30.0 132.0 L 49.3 132.0 L 68.6 132.0 L 87.9 132.0 L 107.2 132.0 L 126.5 132.0 L 145.8 132.0 L 165.1 132.0 L 184.4 132.0 L 203.7 132.0 L 223.0 132.0"/>
    <path stroke-width="2.2" d="M 223.0 132.0 L 237.7 122.4 L 252.4 112.8 L 267.1 103.2 L 281.8 93.6 L 296.5 84.0 L 311.2 74.4 L 325.9 64.8 L 340.6 55.2 L 355.3 45.6 L 370.0 36.0"/>
    <circle cx="223.0" cy="132.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="223.0" y1="192.0" x2="223.0" y2="132.0" stroke-width="1" stroke-dasharray="3 3"/>
    <line x1="223.0" y1="189.0" x2="223.0" y2="195.0" stroke-width="1"/>
    <line x1="174.0" y1="132.0" x2="180.0" y2="132.0" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="374.0" y="208.0">x</text>
    <text x="183.0" y="22.0">y</text>
    <text x="223.0" y="208.0" text-anchor="middle">1</text>
    <text x="171.0" y="127.0" text-anchor="end">2</text>
  </g>
</svg>
<figcaption>La funzione g: costante per x ≤ 1, poi cresce come x + 1. È crescente su tutto ℝ, ma strettamente crescente solo su [1, +∞).</figcaption>
</figure>

**Esempio.** $g(x) = \begin{cases} 2 & x \leq 1 \\ x + 1 & x > 1 \end{cases}$

- su $\mathbb{R}$ è crescente, ma non strettamente (è costante per $x \leq 1$);
- su $[1, +\infty)$ è strettamente crescente;
- su $(-5, 0]$ è costante, quindi sia crescente sia decrescente.

**Esempio.** $f(x) = \dfrac{1}{x}$ su $\mathbb{R} \setminus \{0\}$ è strettamente decrescente su $(-\infty, 0)$ e su $(0, +\infty)$, ma **non** su $(-\infty, 0) \cup (0, +\infty)$: infatti $-1 < 1$ e $f(-1) = -1 < 1 = f(1)$.

!!! warning "Attenzione"
    «Decrescente su $A$ e decrescente su $B$» non implica «decrescente su $A \cup B$», come mostra $1/x$.

### 4.1 Monotonia e iniettività

!!! tip "Da ricordare"
    Una funzione **strettamente monotona** è **iniettiva**. Il viceversa è falso.

**Dimostrazione.** Iniettiva vuol dire: punti diversi hanno immagini diverse. Sia $f$ strettamente crescente e siano $x_1 \neq x_2$ due punti del dominio. Due numeri diversi sono uno più piccolo dell'altro; chiamiamo $x_1$ il più piccolo, così $x_1 < x_2$ (i nomi si possono sempre scambiare). Per la stretta crescenza $f(x_1) < f(x_2)$, e in particolare $f(x_1) \neq f(x_2)$. Se $f$ è strettamente decrescente il ragionamento è lo stesso, con $f(x_1) > f(x_2)$.

Il viceversa è falso: $1/x$ è iniettiva su $\mathbb{R} \setminus \{0\}$ ma non monotona. (Sugli intervalli, per le funzioni continue, il viceversa vale: si veda il capitolo sulla [continuità](11-continuita.md).)

### 4.2 Somme di funzioni monotone

Se $f$ e $g$ sono entrambe crescenti su $A$, anche $f + g$ lo è: da $x_1 < x_2$ segue $f(x_1) + g(x_1) \leq f(x_2) + g(x_2)$. Se almeno una delle due è strettamente crescente, la somma è strettamente crescente. Per esempio $3^x + x^3$ è strettamente crescente su $\mathbb{R}$.

!!! warning "Attenzione"
    La differenza di due crescenti non ha monotonia prevedibile. Su $[0, +\infty)$ sia $x$ sia $x^2$ sono crescenti, ma $x - x^2$ cresce su $[0, \tfrac{1}{2}]$ e decresce su $[\tfrac{1}{2}, +\infty)$.

---

## 5. Funzioni limitate, massimo e minimo

!!! tip "Da ricordare"
    $f$ è **limitata superiormente** (inferiormente) su $X$ se lo è l'insieme $f(X)$; **limitata** se lo è da entrambe le parti, cioè se esiste $K$ con $|f(x)| \leq K$ per ogni $x \in X$.

    $\sup_X f = \sup f(X)$ e $\inf_X f = \inf f(X)$, con le convenzioni $\pm\infty$ se $f$ è illimitata.

!!! note "A parole"
    - **Limitata superiormente**: c'è un «tetto», una quota che la funzione non supera mai. Il grafico sta tutto sotto una retta orizzontale.
    - **Limitata**: c'è sia un tetto sia un «pavimento». La condizione $|f(x)| \leq K$ vuol dire $-K \leq f(x) \leq K$: il grafico sta tutto dentro la striscia orizzontale fra $y = -K$ e $y = K$.
    - **Sup e inf di $f$** sono il sup e l'inf dei valori che la funzione assume: il tetto più basso possibile e il pavimento più alto possibile.

    **Esempio.** $\sin x$ è limitata: basta $K = 1$. $x^2$ è limitata inferiormente (non va mai sotto 0) ma non superiormente: qualunque tetto $K > 0$ si scelga, per $x = \sqrt{K} + 1$ si ha $x^2 > K$.

- $M$ è il **massimo** di $f$ se esiste $x_0 \in X$ con $f(x_0) = M$ e $f(x) \leq M$ per ogni $x \in X$; $x_0$ è un **punto di massimo**.
- Analogamente per **minimo** e **punto di minimo**.

A parole: il massimo è il valore più alto che la funzione **raggiunge davvero**; il punto di massimo è il punto (o uno dei punti) in cui lo raggiunge.

Il massimo è un valore (sull'asse $y$), il punto di massimo è un'ascissa (sull'asse $x$). Il massimo, se esiste, è unico; i punti di massimo possono essere molti: $\sin x$ ha massimo $1$ e infiniti punti di massimo $x = \tfrac{\pi}{2} + 2k\pi$.

Esempio: $3^x$ su $\mathbb{R}$ è limitata inferiormente, con $\inf = 0$ ma senza minimo (il valore 0 non è mai assunto), ed è illimitata superiormente, $\sup = +\infty$.

---

## 6. Simmetrie: funzioni pari e dispari

Sia $X$ simmetrico rispetto all'origine ($x \in X \Rightarrow -x \in X$).

!!! tip "Da ricordare"
    - $f$ è **pari** se $f(-x) = f(x)$ per ogni $x \in X$: il grafico è simmetrico rispetto all'**asse $y$**.
    - $f$ è **dispari** se $f(-x) = -f(x)$ per ogni $x \in X$: il grafico è simmetrico rispetto all'**origine**.

A parole: una funzione è **pari** se cambiare segno a $x$ non cambia il risultato ($(-3)^2 = 3^2$); è **dispari** se cambiare segno a $x$ cambia segno al risultato ($(-3)^3 = -(3^3)$). La condizione su $X$ serve perché il confronto abbia senso: se $x$ sta nel dominio, deve starci anche $-x$.

Esempi: $x^2$, $|x|$, $\cos x$ sono pari; $x^3$, $\tfrac{1}{x}$, $\sin x$ sono dispari; $3^x$ e $x^2 + x$ non sono né pari né dispari. Se $f$ è dispari e $0 \in X$, allora $f(0) = -f(0)$, cioè $f(0) = 0$.

Per studiare una funzione pari o dispari basta studiarla per $x \geq 0$ e ricavare il resto per simmetria.

---

## 7. Funzioni periodiche

!!! tip "Da ricordare"
    $f$ è **periodica di periodo $T > 0$** se per ogni $x \in X$ si ha $x + T \in X$ e

    $$
    f(x + T) = f(x).
    $$

    Allora anche $2T, 3T, \dots$ (e in generale $kT$ con $k$ intero positivo) sono periodi. Il **periodo minimo**, se esiste, è il più piccolo $T > 0$ con questa proprietà. (Una funzione costante è periodica di ogni periodo $T > 0$, quindi non ha periodo minimo.)

A parole: spostandosi di $T$ verso destra si ritrova lo stesso valore, qualunque sia il punto di partenza. Il grafico è fatto di un pezzo lungo $T$ ripetuto all'infinito, come una carta da parati.

Esempi: $\sin x$ e $\cos x$ hanno periodo $2\pi$; $\tan x$ ha periodo $\pi$; $\sin(\omega x)$ ha periodo $\tfrac{2\pi}{\omega}$ (con $\omega > 0$).

### 7.1 Somma di funzioni periodiche

Se $f$ ha periodo $T_1$ e $g$ periodo $T_2$, e il rapporto $T_1 / T_2$ è **razionale**, esistono interi $m, n$ con $m T_1 = n T_2 = T$: allora $T$ è un periodo di $f + g$. Il più piccolo di questi $T$ è il **minimo comune multiplo** dei due periodi. Se il rapporto è **irrazionale**, per somme di seni e coseni la somma non è periodica.

**Esempio.** $h(x) = \sin\dfrac{x}{3} + \cos(3x + 1)$. I periodi sono $T_1 = 6\pi$ e $T_2 = \tfrac{2\pi}{3}$, con rapporto $9$. Poiché $6\pi = 9 \cdot \tfrac{2\pi}{3}$, $h$ ha periodo $6\pi$.

**Esempio.** $k(x) = \sin\dfrac{x}{2} + \cos(\pi x)$. I periodi sono $4\pi$ e $2$; il rapporto $2\pi$ è irrazionale: $k$ non è periodica.

!!! warning "Attenzione"
    Il minimo comune multiplo dei periodi è sempre un periodo della somma, ma non è detto che sia il minimo: in casi particolari ci possono essere cancellazioni (per esempio $\sin x + (-\sin x) = 0$ ha come periodo ogni numero positivo).

---

## Esercizi

1. Determinare il dominio naturale di $f(x) = \dfrac{\ln(x + 2)}{\sqrt{4 - x^2}}$.

    ??? question "Soluzione"
        $x + 2 > 0$ e $4 - x^2 > 0$: $x > -2$ e $-2 < x < 2$. Dominio $(-2, 2)$.

2. Con $f(x) = x^2$, calcolare $f([-1, 3])$, $f^{-1}([4, 9])$ e $f^{-1}([-5, 1])$.

    ??? question "Soluzione"
        $f([-1, 3]) = [0, 9]$ (il minimo 0 è assunto in $x = 0$, che sta nell'intervallo). $f^{-1}([4, 9]) = [-3, -2] \cup [2, 3]$. $f^{-1}([-5, 1]) = f^{-1}([0, 1]) = [-1, 1]$.

3. Dire se $f: \mathbb{R} \to \mathbb{R}$, $f(x) = x^3 + x$ è iniettiva e se $g: \mathbb{R} \to \mathbb{R}$, $g(x) = x^3 - x$ lo è.

    ??? question "Soluzione"
        $f$ è somma di due funzioni strettamente crescenti, quindi strettamente crescente e iniettiva. $g$ non è iniettiva: $g(0) = g(1) = g(-1) = 0$.

4. Dire se sono pari, dispari o nessuna delle due: $f_1(x) = x \sin x$, $f_2(x) = x^3 \cos x$, $f_3(x) = \ln\dfrac{1 + x}{1 - x}$, $f_4(x) = e^x + x$.

    ??? question "Soluzione"
        $f_1(-x) = (-x)\sin(-x) = x \sin x$: pari. $f_2(-x) = -x^3 \cos x$: dispari. $f_3$ ha dominio $(-1, 1)$ simmetrico e $f_3(-x) = \ln\frac{1 - x}{1 + x} = -f_3(x)$: dispari. $f_4(-1) = e^{-1} - 1$ non è né $f_4(1)$ né $-f_4(1)$: nessuna delle due.

5. Trovare sup, inf, massimo e minimo di $f(x) = \dfrac{1}{1 + x^2}$ su $\mathbb{R}$.

    ??? question "Soluzione"
        $1 + x^2 \geq 1$, quindi $0 < f(x) \leq 1$, con $f(0) = 1$: $\max f = 1$, punto di massimo $x = 0$. Per $x$ grande $f$ si avvicina a 0 senza assumerlo: $\inf f = 0$, nessun minimo.

6. Stabilire se sono periodiche e trovarne un periodo: $\sin(5x) + \cos(3x)$; $\ \cos(\sqrt{2}\,x) + \sin(2x)$.

    ??? question "Soluzione"
        Periodi $\tfrac{2\pi}{5}$ e $\tfrac{2\pi}{3}$, rapporto $\tfrac{3}{5}$ razionale: $5 \cdot \tfrac{2\pi}{5} = 3 \cdot \tfrac{2\pi}{3} = 2\pi$ è un periodo. Nel secondo caso i periodi sono $\sqrt{2}\pi$ e $\pi$, rapporto $\sqrt{2}$ irrazionale: non periodica.

7. Dimostrare che una funzione strettamente decrescente è iniettiva.

    ??? question "Soluzione"
        Se $x_1 \neq x_2$, per esempio $x_1 < x_2$, allora $f(x_1) > f(x_2)$, quindi $f(x_1) \neq f(x_2)$.

---

!!! note "Vedi anche"
    [Composizione e funzione inversa](07-composizione-e-inversa.md) — come si combinano le funzioni e quando si possono «invertire».
