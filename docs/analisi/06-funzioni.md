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

Quando $X, Y \subseteq \mathbb{R}$ si parla di **funzione reale di variabile reale**. Se il dominio non è indicato, si intende il **dominio naturale**: il più grande sottoinsieme di $\mathbb{R}$ in cui l'espressione ha senso. Per $f(x) = \dfrac{\sqrt{x + 3}}{x - 1}$ il dominio naturale è $[-3, 1) \cup (1, +\infty)$.

La relazione $R$ dell'esempio non è una funzione da $\mathbb{R}$ a $\mathbb{R}$: a $x = 0$ corrispondono due valori di $y$. Lo stesso vale per la circonferenza $x^2 + y^2 = 1$: ogni $x \in (-1, 1)$ ha due $y$. Invece la semicirconferenza superiore $\{x^2 + y^2 = 1,\ y \geq 0\}$ è il grafico della funzione $f(x) = \sqrt{1 - x^2}$, con dominio $[-1, 1]$.

!!! tip "Da ricordare"
    Il **grafico** di $f$ è l'insieme delle coppie $(x, f(x))$:

    $$
    G_f = \{(x, y) \in X \times Y : \ y = f(x)\}.
    $$

    Una curva del piano è il grafico di una funzione di $x$ se e solo se ogni retta verticale la incontra **al più una volta**.

---

## 2. Immagine e controimmagine

!!! tip "Da ricordare"
    - L'**immagine** di $A \subseteq X$ è $f(A) = \{f(x) : x \in A\} = \{y \in Y : \exists x \in A,\ f(x) = y\}$.
    - L'**immagine di $f$** è $\operatorname{Im} f = f(X)$, l'insieme dei valori effettivamente assunti.
    - La **controimmagine** di $B \subseteq Y$ è $f^{-1}(B) = \{x \in X : f(x) \in B\}$.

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

Graficamente: $f$ è iniettiva se ogni retta orizzontale incontra il grafico al più una volta; è suriettiva se ogni retta orizzontale $y = c$ con $c \in Y$ lo incontra almeno una volta.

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
    <text x="171.0" y="136.0" text-anchor="end">2</text>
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
    La differenza di due crescenti non ha monotonia prevedibile: $x - x^2$ cresce su $(-\infty, \tfrac{1}{2}]$ e decresce dopo.

---

## 5. Funzioni limitate, massimo e minimo

!!! tip "Da ricordare"
    $f$ è **limitata superiormente** (inferiormente) su $X$ se lo è l'insieme $f(X)$; **limitata** se lo è da entrambe le parti, cioè se esiste $K$ con $|f(x)| \leq K$ per ogni $x \in X$.

    $\sup_X f = \sup f(X)$ e $\inf_X f = \inf f(X)$, con le convenzioni $\pm\infty$ se $f$ è illimitata.

- $M$ è il **massimo** di $f$ se esiste $x_0 \in X$ con $f(x_0) = M$ e $f(x) \leq M$ per ogni $x \in X$; $x_0$ è un **punto di massimo**.
- Analogamente per **minimo** e **punto di minimo**.

Il massimo è un valore (sull'asse $y$), il punto di massimo è un'ascissa (sull'asse $x$). Il massimo, se esiste, è unico; i punti di massimo possono essere molti: $\sin x$ ha massimo $1$ e infiniti punti di massimo $x = \tfrac{\pi}{2} + 2k\pi$.

Esempio: $3^x$ su $\mathbb{R}$ è limitata inferiormente, con $\inf = 0$ ma senza minimo (il valore 0 non è mai assunto), ed è illimitata superiormente, $\sup = +\infty$.

---

## 6. Simmetrie: funzioni pari e dispari

Sia $X$ simmetrico rispetto all'origine ($x \in X \Rightarrow -x \in X$).

!!! tip "Da ricordare"
    - $f$ è **pari** se $f(-x) = f(x)$ per ogni $x \in X$: il grafico è simmetrico rispetto all'**asse $y$**.
    - $f$ è **dispari** se $f(-x) = -f(x)$ per ogni $x \in X$: il grafico è simmetrico rispetto all'**origine**.

Esempi: $x^2$, $|x|$, $\cos x$ sono pari; $x^3$, $\tfrac{1}{x}$, $\sin x$ sono dispari; $3^x$ e $x^2 + x$ non sono né pari né dispari. Se $f$ è dispari e $0 \in X$, allora $f(0) = -f(0)$, cioè $f(0) = 0$.

Per studiare una funzione pari o dispari basta studiarla per $x \geq 0$ e ricavare il resto per simmetria.

---

## 7. Funzioni periodiche

!!! tip "Da ricordare"
    $f$ è **periodica di periodo $T > 0$** se per ogni $x \in X$ si ha $x + T \in X$ e

    $$
    f(x + T) = f(x).
    $$

    Allora anche $2T, 3T, \dots$ (e in generale $kT$, $k \in \mathbb{Z}$, $k \neq 0$) sono periodi. Il **periodo minimo** è il più piccolo $T > 0$ con questa proprietà.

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
