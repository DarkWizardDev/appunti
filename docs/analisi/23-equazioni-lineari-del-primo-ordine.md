# Equazioni lineari del primo ordine

Nelle equazioni lineari la funzione incognita e la sua derivata compaiono «al primo grado», moltiplicate solo per funzioni di $x$. Per queste equazioni esiste una formula risolutiva generale, e la soluzione del problema di Cauchy esiste su tutto l'intervallo in cui i coefficienti sono continui, non solo vicino al punto iniziale.

!!! note "Prerequisiti"
    [Equazioni a variabili separabili](22-equazioni-a-variabili-separabili.md) · [Primitive e metodi di integrazione](17-primitive.md)

---

## 1. Definizione

!!! tip "Da ricordare"
    Un'equazione **lineare del primo ordine** è della forma

    $$
    y' + p(x)\,y = q(x),
    $$

    con $p, q \in C(I)$, $I$ intervallo. La funzione $q$ si chiama **termine noto** (o **termine forzante**). Se $q = 0$ l'equazione è **omogenea**.

Esempi: $y' + 2y = e^x$ è lineare; $y' = x^2 y - \sin x$ è lineare, con $p(x) = -x^2$ e $q(x) = -\sin x$; $y' + y^2 = x$ non lo è, perché compare $y^2$.

---

## 2. L'equazione omogenea associata

Il primo passo è risolvere l'**omogenea associata**, cioè la stessa equazione con $q = 0$:

$$
y' = -p(x)\,y.
$$

È a variabili separabili, con $h(x) = -p(x) \in C(I)$ e $g(y) = y \in C^1(\mathbb{R})$: si ricade nel capitolo precedente.

1. **Soluzione costante:** $g(y) = 0$ dà $y = 0$.
2. **Per $y \neq 0$:** detta $P$ una primitiva qualsiasi di $p$,

    $$
    \int\frac{dy}{y} = -\int p(x)\,dx \quad\Longrightarrow\quad \ln|y| = -P(x) + c \quad\Longrightarrow\quad y = \pm e^{c}\,e^{-P(x)}.
    $$

    La costante $\pm e^c$ può essere un qualsiasi numero diverso da $0$; chiamandola $k$, $y = k\,e^{-P(x)}$ con $k \neq 0$.

3. Con $k = 0$ si ritrova proprio la soluzione costante $y = 0$, quindi le due famiglie si riuniscono in una sola formula.

!!! tip "Da ricordare"
    L'integrale generale dell'omogenea $y' + p(x)\,y = 0$ è

    $$
    y = k\,e^{-P(x)}, \qquad k \in \mathbb{R},
    $$

    dove $P$ è una primitiva qualsiasi di $p$.

!!! warning "Attenzione"
    Per $P$ basta **una** primitiva, senza aggiungere $+C$: una costante in più nell'esponente diventerebbe un fattore $e^C$, che si assorbe in $k$.

---

## 3. Metodo di variazione della costante

Per l'equazione completa si cerca una soluzione della stessa forma, ma lasciando variare la costante: al posto di $k$ si mette una **funzione** $k(x)$ da determinare.

$$
y(x) = k(x)\,e^{-P(x)}.
$$

Derivando con la regola del prodotto, e ricordando che $P' = p$:

$$
y'(x) = k'(x)\,e^{-P(x)} - k(x)\,p(x)\,e^{-P(x)}.
$$

Sostituendo nell'equazione $y' + p(x)\,y = q(x)$:

$$
k'(x)\,e^{-P(x)} - k(x)\,p(x)\,e^{-P(x)} + p(x)\,k(x)\,e^{-P(x)} = q(x).
$$

Il secondo e il terzo termine si cancellano, e resta

$$
k'(x)\,e^{-P(x)} = q(x) \quad\Longrightarrow\quad k'(x) = q(x)\,e^{P(x)} \quad\Longrightarrow\quad k(x) = \int q(x)\,e^{P(x)}\,dx.
$$

!!! tip "Da ricordare"
    L'integrale generale di $y' + p(x)\,y = q(x)$ è

    $$
    y(x) = e^{-P(x)}\left(\int q(x)\,e^{P(x)}\,dx + C\right), \qquad C \in \mathbb{R},
    $$

    con $P$ primitiva qualsiasi di $p$. La costante arbitraria è **una sola** e va scritta dentro la parentesi, accanto all'integrale.

!!! info "Approfondimento"
    Sviluppando il prodotto,

    $$
    y(x) = \underbrace{C\,e^{-P(x)}}_{\text{integrale generale dell'omogenea}} + \underbrace{e^{-P(x)}\!\int q(x)\,e^{P(x)}\,dx}_{\text{una soluzione particolare}}.
    $$

    È una proprietà di tutte le equazioni lineari: **soluzione generale = soluzione generale dell'omogenea + una soluzione particolare della completa**. Il motivo è che la differenza di due soluzioni della completa risolve l'omogenea.

---

## 4. Esistenza e unicità globale

!!! tip "Teorema di esistenza e unicità globale"
    Siano $p, q \in C(I)$, con $I$ intervallo, $x_0 \in I$ e $y_0 \in \mathbb{R}$. Allora il problema di Cauchy

    $$
    \begin{cases}
    y' + p(x)\,y = q(x) \\
    y(x_0) = y_0
    \end{cases}
    $$

    ha **una e una sola** soluzione, ed è definita su **tutto** $I$.

La differenza con le equazioni a variabili separabili è la parola *tutto*: lì la soluzione poteva smettere di esistere prima (per esempio andando all'infinito), qui l'intervallo massimale è sempre l'intero $I$. Per trovarlo si guarda dove $p$ e $q$ sono continue **entrambe** e si prende l'intervallo che contiene $x_0$; l'esistenza su quell'intervallo segue dalla formula risolutiva, in cui tutte le funzioni sono definite su $I$.

!!! warning "Attenzione"
    Se $p$ e $q$ hanno domini diversi conta l'intersezione. Per esempio con $p(x) = \frac{3x^2}{1 + x^3}$, continua per $x \neq -1$, e $q(x) = \frac{1}{x - 2}$, continua per $x \neq 2$, i punti da escludere sono $-1$ e $2$: con $x_0 = 0$ si lavora su $I = (-1, 2)$, con $x_0 = 5$ su $I = (2, +\infty)$. L'intervallo non si sceglie a piacere: è quello in cui cade $x_0$.

!!! info "Approfondimento"
    Scegliendo come primitive quelle che si annullano in $x_0$, cioè $P(x) = \int_{x_0}^x p(t)\,dt$, la soluzione del problema di Cauchy si scrive direttamente:

    $$
    y(x) = e^{-P(x)}\left(y_0 + \int_{x_0}^x q(t)\,e^{P(t)}\,dt\right).
    $$

    In $x = x_0$ entrambi gli integrali sono nulli e resta $y(x_0) = y_0$.

---

## 5. Esempi svolti

### Esempio 1: coefficienti costanti

**Testo.** Trovare l'integrale generale di $y' + 2y = e^x$.

**Svolgimento.**

1. $p(x) = 2$, $q(x) = e^x$, continue su $I = \mathbb{R}$. Una primitiva di $p$ è $P(x) = 2x$.
2. $\displaystyle\int q(x)\,e^{P(x)}\,dx = \int e^{x}\,e^{2x}\,dx = \int e^{3x}\,dx = \frac{e^{3x}}{3}$.
3. $y(x) = e^{-2x}\left(\dfrac{e^{3x}}{3} + C\right)$.

**Risultato.** $y(x) = \dfrac{e^x}{3} + C\,e^{-2x}$, $C \in \mathbb{R}$, su tutto $\mathbb{R}$. Si riconosce la struttura dell'approfondimento: $C\,e^{-2x}$ risolve l'omogenea, $\frac{e^x}{3}$ è una soluzione particolare.

### Esempio 2: problema di Cauchy con un coefficiente singolare

**Testo.** Risolvere

$$
\begin{cases}
y' + \dfrac{1}{x}\,y = \dfrac{e^x}{x} \\[2mm]
y(-1) = 0
\end{cases}
$$

**Svolgimento.**

1. **Intervallo.** $p(x) = \frac{1}{x}$ e $q(x) = \frac{e^x}{x}$ sono continue su $(-\infty, 0)$ e su $(0, +\infty)$. Il punto iniziale è $x_0 = -1$, quindi $I = (-\infty, 0)$. Per il teorema la soluzione esiste, è unica ed è definita su tutto $(-\infty, 0)$; non potrà mai «attraversare» lo $0$.
2. **Primitiva di $p$.** $P(x) = \ln|x|$, e su $I$ (dove $x < 0$) vale $|x| = -x$:

    $$
    e^{P(x)} = |x| = -x, \qquad e^{-P(x)} = -\frac{1}{x}.
    $$

3. **Integrale.** $\displaystyle\int q(x)\,e^{P(x)}\,dx = \int\frac{e^x}{x}\,(-x)\,dx = -\int e^x\,dx = -e^x$.
4. **Integrale generale su $I$.**

    $$
    y(x) = -\frac{1}{x}\left(-e^x + C\right) = \frac{e^x - C}{x}.
    $$

5. **Condizione iniziale.** $y(-1) = \dfrac{e^{-1} - C}{-1} = 0$ dà $C = e^{-1}$.

**Risultato.** $y(x) = \dfrac{e^x - e^{-1}}{x}$ per $x \in (-\infty, 0)$.

Verifica: $y' = \dfrac{x\,e^x - e^x + e^{-1}}{x^2}$ e $\dfrac{y}{x} = \dfrac{e^x - e^{-1}}{x^2}$; sommando resta $\dfrac{x\,e^x}{x^2} = \dfrac{e^x}{x}$.

!!! warning "Attenzione"
    $e^{\ln|x|} = |x|$, non $x$: il segno dipende dall'intervallo su cui si lavora. Per questo l'intervallo $I$ va fissato **prima** di calcolare, guardando dove si trova $x_0$.

---

## Esercizi

1. Trovare l'integrale generale di $y' + y = x$.

    ??? question "Soluzione"
        $P(x) = x$, $\int x\,e^x\,dx = (x - 1)\,e^x$ (per parti). Quindi $y = e^{-x}\big((x - 1)e^x + C\big) = x - 1 + C\,e^{-x}$, su $\mathbb{R}$.

2. Risolvere $y' - \dfrac{y}{x} = x^2$ con $y(1) = 0$.

    ??? question "Soluzione"
        $p(x) = -\frac{1}{x}$, $q(x) = x^2$, continue su $(0, +\infty)$, che contiene $1$. $P(x) = -\ln x$, $e^{P} = \frac{1}{x}$, $e^{-P} = x$. $\int x^2\cdot\frac{1}{x}\,dx = \frac{x^2}{2}$, quindi $y = x\left(\frac{x^2}{2} + C\right)$. Da $y(1) = \frac{1}{2} + C = 0$: $C = -\frac{1}{2}$, e $y = \dfrac{x^3 - x}{2}$ su $(0, +\infty)$.

3. Risolvere $y' + 2xy = x$ con $y(0) = 0$.

    ??? question "Soluzione"
        $P(x) = x^2$. $\int x\,e^{x^2}\,dx = \frac{1}{2}e^{x^2}$. Quindi $y = e^{-x^2}\left(\frac{1}{2}e^{x^2} + C\right) = \frac{1}{2} + C\,e^{-x^2}$. Da $y(0) = \frac{1}{2} + C = 0$: $y = \dfrac{1 - e^{-x^2}}{2}$, su $\mathbb{R}$. (L'equazione è anche a variabili separabili: $y' = x\,(1 - 2y)$.)

4. Dimostrare che una soluzione dell'omogenea $y' + p(x)\,y = 0$ che si annulla in un punto è identicamente nulla.

    ??? question "Soluzione"
        Se $y(x_1) = 0$, allora $y$ risolve il problema di Cauchy con dato $y(x_1) = 0$. Anche la funzione nulla lo risolve, e per l'unicità le due coincidono. Lo si vede anche dalla formula: $k\,e^{-P(x_1)} = 0$ implica $k = 0$, perché l'esponenziale non si annulla mai.

5. Su quale intervallo è definita la soluzione di $y' + \dfrac{y}{x - 2} = \sqrt{x}$ con $y(1) = 5$? (Non serve risolvere.)

    ??? question "Soluzione"
        $p(x) = \frac{1}{x - 2}$ è continua per $x \neq 2$, $q(x) = \sqrt x$ per $x \geq 0$; serve un intervallo aperto che contenga $1$, quindi $I = (0, 2)$. Per il teorema di esistenza e unicità globale la soluzione è definita su tutto $(0, 2)$.

---

!!! note "Vedi anche"
    [Equazioni a variabili separabili](22-equazioni-a-variabili-separabili.md) — il confronto fra esistenza locale e globale. · [Equazioni lineari del secondo ordine](24-equazioni-lineari-del-secondo-ordine.md) — la stessa struttura «omogenea + particolare» un ordine più su.
