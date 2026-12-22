# Equazioni differenziali: introduzione

Un'equazione differenziale lega una funzione incognita alle sue derivate. Non si cerca un numero ma una **funzione**: per esempio quella che descrive la posizione di un corpo conoscendo come varia la sua velocità. Questo capitolo fissa il linguaggio (ordine, soluzione, integrale generale, problema di Cauchy); i capitoli seguenti mostrano come risolvere i casi più importanti: due famiglie di equazioni del primo ordine e le equazioni lineari del secondo ordine a coefficienti costanti.

!!! note "Prerequisiti"
    [La derivata](13-derivata.md) · [Primitive e metodi di integrazione](17-primitive.md)

---

## 1. Che cos'è un'equazione differenziale ordinaria

Un'**equazione differenziale ordinaria** (EDO) è una relazione fra la variabile $x$, una funzione incognita $y = y(x)$ e alcune sue derivate, che deve valere per ogni $x$ di un intervallo $I$. «Ordinaria» vuol dire che la funzione incognita dipende da **una sola** variabile.

!!! tip "Da ricordare"
    Un'equazione differenziale ordinaria di **ordine $n$** è una relazione del tipo

    $$
    G\big(x,\, y(x),\, y'(x),\, \dots,\, y^{(n)}(x)\big) = 0 \qquad \text{per ogni } x \in I,
    $$

    dove $n$ è l'ordine **massimo** di derivazione che compare.

**Esempi.**

- $y' = 3x^2$ è del primo ordine: si risolve trovando le primitive, $y = x^3 + c$.
- $x\,y'' + y\,y' - 4 = 0$ è del secondo ordine: compare $y''$ e nessuna derivata di ordine più alto.
- $y''' - (y')^5 = \sin x$ è del terzo ordine: la potenza quinta di $y'$ non conta, conta l'ordine della derivata più alta.

### 1.1 Forma normale

Se dalla relazione si riesce a ricavare la derivata di ordine massimo, l'equazione si scrive in **forma normale**:

$$
y^{(n)} = g\big(x,\, y,\, y',\, \dots,\, y^{(n-1)}\big).
$$

Per esempio $x\,y'' + y\,y' - 4 = 0$, per $x \neq 0$, diventa $y'' = \dfrac{4 - y\,y'}{x}$.

!!! warning "Attenzione"
    Non sempre la forma normale si ottiene in modo esplicito: in $y' + e^{y'} = x$ non c'è un modo elementare di isolare $y'$. Tutta la teoria di questi capitoli riguarda equazioni **già in forma normale**.

### 1.2 Dove si collocano

Le equazioni si possono dividere secondo il tipo di incognita.

- **Equazioni numeriche**: l'incognita è un numero (o più numeri), come in $x^2 - 3x + 2 = 0$.
- **Equazioni funzionali**: l'incognita è una funzione. Fra queste ci sono
    - le **equazioni differenziali**, in cui compaiono le derivate della funzione incognita. Si dividono in **ordinarie**, se la funzione dipende da una sola variabile (quelle di questi capitoli), e **alle derivate parziali** (EDP), se dipende da più variabili e compaiono le sue derivate rispetto a ciascuna;
    - le **equazioni integrali**, in cui la funzione incognita compare dentro un integrale, come $y(x) = 1 + \int_0^x y(t)\,dt$.

In fisica la variabile è quasi sempre il tempo $t$ e la funzione incognita si chiama $x(t)$ (una posizione, per esempio), quindi la stessa equazione si scrive

$$
G\big(t,\, x(t),\, x'(t),\, \dots,\, x^{(n)}(t)\big) = 0 \qquad \forall t \in I.
$$

Cambiano solo i nomi: la teoria è la stessa. Le equazioni differenziali sono lo strumento con cui la fisica descrive come un sistema evolve nel tempo.

---

## 2. Soluzioni

!!! tip "Da ricordare"
    Sia $I \subseteq \mathbb{R}$ un **intervallo aperto**. Una funzione $\varphi\colon I \to \mathbb{R}$ è **soluzione** (o **integrale particolare**) dell'equazione di ordine $n$ se

    1. $\varphi$ è derivabile $n$ volte su $I$;
    2. sostituendo $\varphi$ al posto di $y$ la relazione è vera per ogni $x \in I$:

        $$
        G\big(x,\, \varphi(x),\, \varphi'(x),\, \dots,\, \varphi^{(n)}(x)\big) = 0 \qquad \forall x \in I.
        $$

Verificare che una funzione data sia soluzione è quindi un semplice calcolo di derivate.

### Esempi svolti

**1.** $y' = 2y$, con $\varphi(x) = 5e^{2x}$ su $\mathbb{R}$. $\varphi$ è derivabile e $\varphi'(x) = 10e^{2x}$. Sostituendo: $10e^{2x} = 2 \cdot 5e^{2x}$, vero per ogni $x$. $\varphi$ è una soluzione particolare.

**2.** $y'' = 4y$, con $\varphi(x) = e^{2x} + 3e^{-2x}$ su $\mathbb{R}$. $\varphi$ è derivabile due volte:

$$
\varphi'(x) = 2e^{2x} - 6e^{-2x}, \qquad \varphi''(x) = 4e^{2x} + 12e^{-2x} = 4\varphi(x).
$$

L'equazione è soddisfatta per ogni $x$: $\varphi$ è una soluzione particolare.

!!! warning "Attenzione"
    Non esiste un metodo che risolva tutte le equazioni differenziali: la strategia cambia a seconda della forma dell'equazione. Per questo si studiano **famiglie** di equazioni (a variabili separabili, lineari, …), ciascuna con il suo metodo.

### 2.1 Integrale generale

Nel caso più semplice, $y' = f(x)$, le soluzioni sono le primitive di $f$: una famiglia che dipende da **una** costante. In generale, ogni integrazione introduce una costante, e ci si aspetta che le soluzioni di un'equazione di ordine $n$ dipendano da $n$ costanti arbitrarie.

!!! tip "Da ricordare"
    L'**integrale generale** di un'equazione di ordine $n$ è la famiglia delle sue soluzioni, scritta con $n$ costanti arbitrarie:

    $$
    y = y(x;\, c_1,\, c_2,\, \dots,\, c_n).
    $$

**Esempio.** Si può dimostrare che l'integrale generale di $y'' = 4y$ è

$$
y = c_1 e^{2x} + c_2 e^{-2x}, \qquad c_1, c_2 \in \mathbb{R}:
$$

due costanti, perché l'equazione è del secondo ordine. La soluzione dell'esempio 2 si ottiene con $c_1 = 1$ e $c_2 = 3$. Il metodo per trovarlo è nel capitolo sulle [equazioni lineari del secondo ordine](24-equazioni-lineari-del-secondo-ordine.md#32-caso-0-due-radici-reali-distinte).

---

## 3. Il problema di Cauchy

Per scegliere **una** soluzione dentro l'integrale generale servono tante condizioni quante sono le costanti, cioè $n$. Le più naturali si danno tutte nello stesso punto $x_0$.

!!! tip "Da ricordare"
    Il **problema di Cauchy** (o problema ai valori iniziali) di ordine $n$ è

    $$
    \begin{cases}
    y^{(n)} = g\big(x,\, y,\, y',\, \dots,\, y^{(n-1)}\big) \\
    y(x_0) = y_0 \\
    y'(x_0) = y_1 \\
    \quad\vdots \\
    y^{(n-1)}(x_0) = y_{n-1}
    \end{cases}
    $$

    con $x_0 \in I$ e $y_0, y_1, \dots, y_{n-1} \in \mathbb{R}$ assegnati. La prima riga è l'equazione differenziale, le altre sono le **condizioni iniziali**: fra tutte le soluzioni si cerca quella che le soddisfa.

Il nome «condizioni iniziali» viene dalla meccanica. Se $x$ è il tempo e $y(x)$ la posizione di un punto, la legge di Newton è un'equazione del secondo ordine ($y''$ è l'accelerazione), e per prevedere il moto servono la **posizione** $y(x_0)$ e la **velocità** $y'(x_0)$ all'istante iniziale.

### Esempio svolto

**Testo.** Trovare la soluzione di $y'' = 4y$ con $y(0) = 3$ e $y'(0) = 2$.

**Svolgimento.**

1. Integrale generale: $y = c_1 e^{2x} + c_2 e^{-2x}$, quindi $y' = 2c_1 e^{2x} - 2c_2 e^{-2x}$.
2. In $x = 0$: $y(0) = c_1 + c_2 = 3$ e $y'(0) = 2c_1 - 2c_2 = 2$, cioè $c_1 - c_2 = 1$.
3. Sommando e sottraendo: $c_1 = 2$, $c_2 = 1$.

**Risultato.** $y(x) = 2e^{2x} + e^{-2x}$.

### 3.1 Problemi ai valori al contorno

Per le equazioni di ordine almeno $2$ le condizioni si possono anche dare in punti **diversi**: per esempio, su $I = (a, b)$, il valore di $y$ ai due estremi. Si parla allora di **problema ai valori al contorno**:

$$
\begin{cases}
y'' = g(x,\, y,\, y') \\
y(a) = \alpha \\
y(b) = \beta
\end{cases}
$$

Non si chiede quanto vale $y'$ in qualche punto: bastano due condizioni su $y$ in due punti diversi.

**Esempio.** $y'' = -y$, $y(0) = 0$, $y\!\left(\tfrac{\pi}{2}\right) = 3$. L'integrale generale di $y'' = -y$ è $y = c_1\cos x + c_2\sin x$ (lo si verifica derivando due volte). Da $y(0) = c_1 = 0$ e $y\!\left(\tfrac{\pi}{2}\right) = c_2 = 3$ si ottiene $y = 3\sin x$.

!!! info "Approfondimento"
    A differenza del problema di Cauchy, un problema al contorno può non avere soluzioni o averne infinite. Con la stessa equazione $y'' = -y$:

    - $y(0) = 0$, $y(\pi) = 0$: ogni $y = c_2\sin x$ va bene, **infinite** soluzioni;
    - $y(0) = 0$, $y(\pi) = 1$: da $c_1 = 0$ segue $y(\pi) = 0 \neq 1$, **nessuna** soluzione.

---

## 4. Equazioni del primo ordine

Nei prossimi due capitoli ci si limita al primo ordine in forma normale:

$$
y' = f(x, y),
$$

con il problema di Cauchy corrispondente, che ha **una sola** condizione perché c'è una sola costante da fissare:

$$
\begin{cases}
y' = f(x, y) \\
y(x_0) = y_0
\end{cases}
\qquad x_0 \in I,\ y_0 \in \mathbb{R}.
$$

### 4.1 Lettura geometrica: il campo di direzioni

L'equazione $y' = f(x, y)$ dice che, se il grafico di una soluzione passa per il punto $P = (x, y)$, la sua retta tangente in $P$ ha pendenza $m = f(x, y)$. Si può quindi disegnare in ogni punto del piano un trattino con quella pendenza: è il **campo di direzioni**. Le soluzioni sono le curve che in ogni punto sono tangenti al trattino; risolvere il problema di Cauchy significa trovare quella che parte dal punto $(x_0, y_0)$.

<figure>
<svg viewBox="0 0 360 360" width="360" role="img" aria-label="Campo di direzioni di y' = x − y con alcune soluzioni" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="180.0" x2="340.0" y2="180.0" stroke-width="1"/>
    <line x1="180.0" y1="340.0" x2="180.0" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 334.0 176.0 L 340.0 180.0 L 334.0 184.0"/>
    <path stroke-width="1" d="M 176.0 24.0 L 180.0 18.0 L 184.0 24.0"/>
    <line x1="13.6" y1="338.0" x2="30.4" y2="338.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="14.5" y1="307.9" x2="29.5" y2="315.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="16.0" y1="279.4" x2="28.0" y2="291.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="17.3" y1="252.0" x2="26.7" y2="266.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="18.2" y1="225.1" x2="25.8" y2="240.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="18.9" y1="198.5" x2="25.1" y2="214.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="19.3" y1="172.0" x2="24.7" y2="188.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="19.7" y1="145.6" x2="24.3" y2="161.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="20.0" y1="119.2" x2="24.0" y2="135.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="20.2" y1="92.8" x2="23.8" y2="109.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="20.3" y1="66.4" x2="23.7" y2="82.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="20.5" y1="40.0" x2="23.5" y2="56.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="20.6" y1="13.7" x2="23.4" y2="30.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="40.8" y1="341.8" x2="55.9" y2="334.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="39.9" y1="311.7" x2="56.8" y2="311.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="40.8" y1="281.6" x2="55.9" y2="289.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="42.4" y1="253.0" x2="54.3" y2="265.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="43.7" y1="225.7" x2="53.0" y2="239.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="44.6" y1="198.8" x2="52.1" y2="213.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="45.2" y1="172.2" x2="51.5" y2="187.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="45.7" y1="145.7" x2="51.0" y2="161.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="46.0" y1="119.2" x2="50.6" y2="135.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="46.3" y1="92.8" x2="50.4" y2="109.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="46.5" y1="66.4" x2="50.2" y2="82.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="46.7" y1="40.1" x2="50.0" y2="56.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="46.8" y1="13.7" x2="49.8" y2="30.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="68.7" y1="344.0" x2="80.6" y2="332.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="67.1" y1="315.4" x2="82.2" y2="307.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="66.2" y1="285.3" x2="83.1" y2="285.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="67.1" y1="255.2" x2="82.2" y2="262.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="68.7" y1="226.7" x2="80.6" y2="238.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="70.0" y1="199.3" x2="79.3" y2="213.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="70.9" y1="172.5" x2="78.4" y2="187.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="71.5" y1="145.8" x2="77.8" y2="161.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="72.0" y1="119.3" x2="77.3" y2="135.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="72.4" y1="92.9" x2="77.0" y2="109.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="72.6" y1="66.5" x2="76.7" y2="82.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="72.8" y1="40.1" x2="76.5" y2="56.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="73.0" y1="13.7" x2="76.3" y2="30.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="96.3" y1="345.0" x2="105.7" y2="331.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="95.0" y1="317.6" x2="107.0" y2="305.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="93.5" y1="289.1" x2="108.5" y2="281.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="92.6" y1="259.0" x2="109.4" y2="259.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="93.5" y1="228.9" x2="108.5" y2="236.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="95.0" y1="200.4" x2="107.0" y2="212.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="96.3" y1="173.0" x2="105.7" y2="187.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="97.2" y1="146.1" x2="104.8" y2="161.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="97.9" y1="119.5" x2="104.1" y2="135.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="98.3" y1="93.0" x2="103.7" y2="109.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="98.7" y1="66.6" x2="103.3" y2="82.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="99.0" y1="40.2" x2="103.0" y2="56.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="99.2" y1="13.8" x2="102.8" y2="30.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="123.6" y1="345.5" x2="131.1" y2="330.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="122.7" y1="318.7" x2="132.0" y2="304.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="121.4" y1="291.3" x2="133.3" y2="279.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="119.8" y1="262.8" x2="134.9" y2="255.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="118.9" y1="232.7" x2="135.8" y2="232.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="119.8" y1="202.6" x2="134.9" y2="210.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="121.4" y1="174.0" x2="133.3" y2="186.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="122.7" y1="146.7" x2="132.0" y2="160.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="123.6" y1="119.8" x2="131.1" y2="134.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="124.2" y1="93.2" x2="130.5" y2="108.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="124.7" y1="66.7" x2="130.0" y2="82.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="125.0" y1="40.2" x2="129.6" y2="56.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="125.3" y1="13.8" x2="129.4" y2="30.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="150.5" y1="345.8" x2="156.8" y2="330.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="149.9" y1="319.2" x2="157.4" y2="304.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="149.0" y1="292.3" x2="158.3" y2="278.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="147.7" y1="265.0" x2="159.6" y2="253.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="146.1" y1="236.4" x2="161.2" y2="228.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="145.2" y1="206.3" x2="162.1" y2="206.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="146.1" y1="176.2" x2="161.2" y2="183.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="147.7" y1="147.7" x2="159.6" y2="159.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="149.0" y1="120.3" x2="158.3" y2="134.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="149.9" y1="93.5" x2="157.4" y2="108.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="150.5" y1="66.8" x2="156.8" y2="82.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="151.0" y1="40.3" x2="156.3" y2="56.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="151.4" y1="13.9" x2="156.0" y2="30.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="177.3" y1="346.0" x2="182.7" y2="330.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="176.9" y1="319.5" x2="183.1" y2="303.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="176.2" y1="292.9" x2="183.8" y2="277.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="175.3" y1="266.0" x2="184.7" y2="252.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="174.0" y1="238.6" x2="186.0" y2="226.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="172.5" y1="210.1" x2="187.5" y2="202.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="171.6" y1="180.0" x2="188.4" y2="180.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="172.5" y1="149.9" x2="187.5" y2="157.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="174.0" y1="121.4" x2="186.0" y2="133.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="175.3" y1="94.0" x2="184.7" y2="108.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="176.2" y1="67.1" x2="183.8" y2="82.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="176.9" y1="40.5" x2="183.1" y2="56.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="177.3" y1="14.0" x2="182.7" y2="30.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="204.0" y1="346.1" x2="208.6" y2="329.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="203.7" y1="319.7" x2="209.0" y2="303.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="203.2" y1="293.2" x2="209.5" y2="277.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="202.6" y1="266.5" x2="210.1" y2="251.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="201.7" y1="239.7" x2="211.0" y2="225.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="200.4" y1="212.3" x2="212.3" y2="200.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="198.8" y1="183.8" x2="213.9" y2="176.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="197.9" y1="153.7" x2="214.8" y2="153.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="198.8" y1="123.6" x2="213.9" y2="131.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="200.4" y1="95.0" x2="212.3" y2="107.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="201.7" y1="67.7" x2="211.0" y2="81.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="202.6" y1="40.8" x2="210.1" y2="55.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="203.2" y1="14.2" x2="209.5" y2="29.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="230.6" y1="346.2" x2="234.7" y2="329.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="230.4" y1="319.8" x2="235.0" y2="303.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="230.0" y1="293.3" x2="235.3" y2="277.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="229.5" y1="266.8" x2="235.8" y2="251.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="228.9" y1="240.2" x2="236.4" y2="225.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="228.0" y1="213.3" x2="237.3" y2="199.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="226.7" y1="186.0" x2="238.6" y2="174.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="225.1" y1="157.4" x2="240.2" y2="149.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="224.2" y1="127.3" x2="241.1" y2="127.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="225.1" y1="97.2" x2="240.2" y2="104.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="226.7" y1="68.7" x2="238.6" y2="80.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="228.0" y1="41.3" x2="237.3" y2="55.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="228.9" y1="14.5" x2="236.4" y2="29.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="257.2" y1="346.2" x2="260.8" y2="329.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="257.0" y1="319.8" x2="261.0" y2="303.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="256.7" y1="293.4" x2="261.3" y2="277.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="256.3" y1="267.0" x2="261.7" y2="251.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="255.9" y1="240.5" x2="262.1" y2="224.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="255.2" y1="213.9" x2="262.8" y2="198.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="254.3" y1="187.0" x2="263.7" y2="173.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="253.0" y1="159.6" x2="265.0" y2="147.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="251.5" y1="131.1" x2="266.5" y2="123.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="250.6" y1="101.0" x2="267.4" y2="101.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="251.5" y1="70.9" x2="266.5" y2="78.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="253.0" y1="42.4" x2="265.0" y2="54.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="254.3" y1="15.0" x2="263.7" y2="29.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="283.7" y1="346.3" x2="287.0" y2="329.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="283.5" y1="319.9" x2="287.2" y2="303.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="283.3" y1="293.5" x2="287.4" y2="277.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="283.0" y1="267.1" x2="287.6" y2="250.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="282.7" y1="240.7" x2="288.0" y2="224.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="282.2" y1="214.2" x2="288.5" y2="198.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="281.6" y1="187.5" x2="289.1" y2="172.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="280.7" y1="160.7" x2="290.0" y2="146.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="279.4" y1="133.3" x2="291.3" y2="121.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="277.8" y1="104.8" x2="292.9" y2="97.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="276.9" y1="74.7" x2="293.8" y2="74.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="277.8" y1="44.6" x2="292.9" y2="52.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="279.4" y1="16.0" x2="291.3" y2="28.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="310.2" y1="346.3" x2="313.2" y2="329.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="310.0" y1="319.9" x2="313.3" y2="303.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="309.8" y1="293.6" x2="313.5" y2="277.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="309.6" y1="267.2" x2="313.7" y2="250.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="309.4" y1="240.8" x2="314.0" y2="224.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="309.0" y1="214.3" x2="314.3" y2="198.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="308.5" y1="187.8" x2="314.8" y2="172.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="307.9" y1="161.2" x2="315.4" y2="146.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="307.0" y1="134.3" x2="316.3" y2="120.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="305.7" y1="107.0" x2="317.6" y2="95.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="304.1" y1="78.4" x2="319.2" y2="70.9" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="303.2" y1="48.3" x2="320.1" y2="48.3" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="304.1" y1="18.2" x2="319.2" y2="25.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="336.6" y1="346.3" x2="339.4" y2="329.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="336.5" y1="320.0" x2="339.5" y2="303.4" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="336.3" y1="293.6" x2="339.7" y2="277.1" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="336.2" y1="267.2" x2="339.8" y2="250.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="336.0" y1="240.8" x2="340.0" y2="224.5" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="335.7" y1="214.4" x2="340.3" y2="198.2" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="335.3" y1="188.0" x2="340.7" y2="172.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="334.9" y1="161.5" x2="341.1" y2="145.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="334.2" y1="134.9" x2="341.8" y2="119.8" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="333.3" y1="108.0" x2="342.7" y2="94.0" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="332.0" y1="80.6" x2="344.0" y2="68.7" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="330.5" y1="52.1" x2="345.5" y2="44.6" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="329.6" y1="22.0" x2="346.4" y2="22.0" stroke-width="1" stroke-opacity="0.55"/>
    <path stroke-width="2.0" d="M 180.0 338.0 L 180.8 335.6 L 181.6 333.3 L 182.4 331.0 L 183.2 328.7 L 184.0 326.4 L 184.7 324.2 L 185.5 322.0 L 186.3 319.8 L 187.1 317.6 L 187.9 315.4 L 188.7 313.3 L 189.5 311.2 L 190.3 309.1 L 191.1 307.0 L 191.8 304.9 L 192.6 302.9 L 193.4 300.9 L 194.2 298.9 L 195.0 296.9 L 195.8 294.9 L 196.6 292.9 L 197.4 291.0 L 198.2 289.1 L 199.0 287.2 L 199.8 285.3 L 200.5 283.4 L 201.3 281.6 L 202.1 279.8 L 202.9 277.9 L 203.7 276.1 L 204.5 274.3 L 205.3 272.6 L 206.1 270.8 L 206.9 269.1 L 207.7 267.3 L 208.4 265.6 L 209.2 263.9 L 210.0 262.2 L 210.8 260.5 L 211.6 258.9 L 212.4 257.2 L 213.2 255.6 L 214.0 254.0 L 214.8 252.3 L 215.5 250.7 L 216.3 249.2 L 217.1 247.6 L 217.9 246.0 L 218.7 244.5 L 219.5 242.9 L 220.3 241.4 L 221.1 239.9 L 221.9 238.4 L 222.7 236.9 L 223.5 235.4 L 224.2 233.9 L 225.0 232.4 L 225.8 231.0 L 226.6 229.5 L 227.4 228.1 L 228.2 226.7 L 229.0 225.2 L 229.8 223.8 L 230.6 222.4 L 231.3 221.0 L 232.1 219.7 L 232.9 218.3 L 233.7 216.9 L 234.5 215.6 L 235.3 214.2 L 236.1 212.9 L 236.9 211.6 L 237.7 210.2 L 238.5 208.9 L 239.2 207.6 L 240.0 206.3 L 240.8 205.0 L 241.6 203.7 L 242.4 202.5 L 243.2 201.2 L 244.0 199.9 L 244.8 198.7 L 245.6 197.4 L 246.4 196.2 L 247.2 195.0 L 247.9 193.7 L 248.7 192.5 L 249.5 191.3 L 250.3 190.1 L 251.1 188.9 L 251.9 187.7 L 252.7 186.5 L 253.5 185.3 L 254.3 184.1 L 255.0 183.0 L 255.8 181.8 L 256.6 180.6 L 257.4 179.5 L 258.2 178.3 L 259.0 177.2 L 259.8 176.0 L 260.6 174.9 L 261.4 173.8 L 262.2 172.6 L 263.0 171.5 L 263.7 170.4 L 264.5 169.3 L 265.3 168.2 L 266.1 167.1 L 266.9 166.0 L 267.7 164.9 L 268.5 163.8 L 269.3 162.7 L 270.1 161.7 L 270.9 160.6 L 271.6 159.5 L 272.4 158.4 L 273.2 157.4 L 274.0 156.3 L 274.8 155.3 L 275.6 154.2 L 276.4 153.2 L 277.2 152.1 L 278.0 151.1 L 278.8 150.1 L 279.5 149.0 L 280.3 148.0 L 281.1 147.0 L 281.9 146.0 L 282.7 145.0 L 283.5 143.9 L 284.3 142.9 L 285.1 141.9 L 285.9 140.9 L 286.7 139.9 L 287.4 138.9 L 288.2 137.9 L 289.0 136.9 L 289.8 136.0 L 290.6 135.0 L 291.4 134.0 L 292.2 133.0 L 293.0 132.0 L 293.8 131.1 L 294.5 130.1 L 295.3 129.1 L 296.1 128.1 L 296.9 127.2 L 297.7 126.2 L 298.5 125.3 L 299.3 124.3 L 300.1 123.4 L 300.9 122.4 L 301.7 121.5 L 302.5 120.5 L 303.2 119.6 L 304.0 118.6 L 304.8 117.7 L 305.6 116.8 L 306.4 115.8 L 307.2 114.9 L 308.0 114.0 L 308.8 113.0 L 309.6 112.1 L 310.3 111.2 L 311.1 110.3 L 311.9 109.3 L 312.7 108.4 L 313.5 107.5 L 314.3 106.6 L 315.1 105.7 L 315.9 104.8 L 316.7 103.9 L 317.5 103.0 L 318.2 102.0 L 319.0 101.1 L 319.8 100.2 L 320.6 99.3 L 321.4 98.4 L 322.2 97.5 L 323.0 96.7 L 323.8 95.8 L 324.6 94.9 L 325.4 94.0 L 326.2 93.1 L 326.9 92.2 L 327.7 91.3 L 328.5 90.4 L 329.3 89.5 L 330.1 88.7 L 330.9 87.8 L 331.7 86.9 L 332.5 86.0 L 333.3 85.1 L 334.0 84.3 L 334.8 83.4 L 335.6 82.5 L 336.4 81.7 L 337.2 80.8 L 338.0 79.9"/>
    <path stroke-width="2.0" d="M 74.9 337.7 L 75.7 336.9 L 76.5 336.2 L 77.3 335.4 L 78.1 334.6 L 78.9 333.8 L 79.7 333.0 L 80.5 332.2 L 81.2 331.4 L 82.0 330.6 L 82.8 329.8 L 83.6 329.0 L 84.4 328.3 L 85.2 327.5 L 86.0 326.7 L 86.8 325.9 L 87.6 325.1 L 88.4 324.3 L 89.1 323.5 L 89.9 322.7 L 90.7 321.9 L 91.5 321.1 L 92.3 320.4 L 93.1 319.6 L 93.9 318.8 L 94.7 318.0 L 95.5 317.2 L 96.3 316.4 L 97.1 315.6 L 97.8 314.8 L 98.6 314.0 L 99.4 313.2 L 100.2 312.5 L 101.0 311.7 L 101.8 310.9 L 102.6 310.1 L 103.4 309.3 L 104.2 308.5 L 105.0 307.7 L 105.7 306.9 L 106.5 306.1 L 107.3 305.3 L 108.1 304.6 L 108.9 303.8 L 109.7 303.0 L 110.5 302.2 L 111.3 301.4 L 112.1 300.6 L 112.9 299.8 L 113.6 299.0 L 114.4 298.2 L 115.2 297.4 L 116.0 296.7 L 116.8 295.9 L 117.6 295.1 L 118.4 294.3 L 119.2 293.5 L 120.0 292.7 L 120.8 291.9 L 121.5 291.1 L 122.3 290.3 L 123.1 289.5 L 123.9 288.8 L 124.7 288.0 L 125.5 287.2 L 126.3 286.4 L 127.1 285.6 L 127.9 284.8 L 128.6 284.0 L 129.4 283.2 L 130.2 282.4 L 131.0 281.6 L 131.8 280.9 L 132.6 280.1 L 133.4 279.3 L 134.2 278.5 L 135.0 277.7 L 135.8 276.9 L 136.6 276.1 L 137.3 275.3 L 138.1 274.5 L 138.9 273.7 L 139.7 273.0 L 140.5 272.2 L 141.3 271.4 L 142.1 270.6 L 142.9 269.8 L 143.7 269.0 L 144.4 268.2 L 145.2 267.4 L 146.0 266.6 L 146.8 265.8 L 147.6 265.1 L 148.4 264.3 L 149.2 263.5 L 150.0 262.7 L 150.8 261.9 L 151.6 261.1 L 152.4 260.3 L 153.1 259.5 L 153.9 258.7 L 154.7 257.9 L 155.5 257.2 L 156.3 256.4 L 157.1 255.6 L 157.9 254.8 L 158.7 254.0 L 159.5 253.2 L 160.2 252.4 L 161.0 251.6 L 161.8 250.8 L 162.6 250.0 L 163.4 249.3 L 164.2 248.5 L 165.0 247.7 L 165.8 246.9 L 166.6 246.1 L 167.4 245.3 L 168.1 244.5 L 168.9 243.7 L 169.7 242.9 L 170.5 242.1 L 171.3 241.4 L 172.1 240.6 L 172.9 239.8 L 173.7 239.0 L 174.5 238.2 L 175.3 237.4 L 176.0 236.6 L 176.8 235.8 L 177.6 235.0 L 178.4 234.2 L 179.2 233.5 L 180.0 232.7 L 180.8 231.9 L 181.6 231.1 L 182.4 230.3 L 183.2 229.5 L 184.0 228.7 L 184.7 227.9 L 185.5 227.1 L 186.3 226.3 L 187.1 225.6 L 187.9 224.8 L 188.7 224.0 L 189.5 223.2 L 190.3 222.4 L 191.1 221.6 L 191.8 220.8 L 192.6 220.0 L 193.4 219.2 L 194.2 218.4 L 195.0 217.7 L 195.8 216.9 L 196.6 216.1 L 197.4 215.3 L 198.2 214.5 L 199.0 213.7 L 199.8 212.9 L 200.5 212.1 L 201.3 211.3 L 202.1 210.5 L 202.9 209.8 L 203.7 209.0 L 204.5 208.2 L 205.3 207.4 L 206.1 206.6 L 206.9 205.8 L 207.7 205.0 L 208.4 204.2 L 209.2 203.4 L 210.0 202.6 L 210.8 201.9 L 211.6 201.1 L 212.4 200.3 L 213.2 199.5 L 214.0 198.7 L 214.8 197.9 L 215.5 197.1 L 216.3 196.3 L 217.1 195.5 L 217.9 194.7 L 218.7 194.0 L 219.5 193.2 L 220.3 192.4 L 221.1 191.6 L 221.9 190.8 L 222.7 190.0 L 223.5 189.2 L 224.2 188.4 L 225.0 187.6 L 225.8 186.8 L 226.6 186.1 L 227.4 185.3 L 228.2 184.5 L 229.0 183.7 L 229.8 182.9 L 230.6 182.1 L 231.3 181.3 L 232.1 180.5 L 232.9 179.7 L 233.7 178.9 L 234.5 178.2 L 235.3 177.4 L 236.1 176.6 L 236.9 175.8 L 237.7 175.0 L 238.5 174.2 L 239.2 173.4 L 240.0 172.6 L 240.8 171.8 L 241.6 171.0 L 242.4 170.3 L 243.2 169.5 L 244.0 168.7 L 244.8 167.9 L 245.6 167.1 L 246.4 166.3 L 247.2 165.5 L 247.9 164.7 L 248.7 163.9 L 249.5 163.1 L 250.3 162.4 L 251.1 161.6 L 251.9 160.8 L 252.7 160.0 L 253.5 159.2 L 254.3 158.4 L 255.0 157.6 L 255.8 156.8 L 256.6 156.0 L 257.4 155.2 L 258.2 154.5 L 259.0 153.7 L 259.8 152.9 L 260.6 152.1 L 261.4 151.3 L 262.2 150.5 L 263.0 149.7 L 263.7 148.9 L 264.5 148.1 L 265.3 147.3 L 266.1 146.6 L 266.9 145.8 L 267.7 145.0 L 268.5 144.2 L 269.3 143.4 L 270.1 142.6 L 270.9 141.8 L 271.6 141.0 L 272.4 140.2 L 273.2 139.4 L 274.0 138.7 L 274.8 137.9 L 275.6 137.1 L 276.4 136.3 L 277.2 135.5 L 278.0 134.7 L 278.8 133.9 L 279.5 133.1 L 280.3 132.3 L 281.1 131.5 L 281.9 130.8 L 282.7 130.0 L 283.5 129.2 L 284.3 128.4 L 285.1 127.6 L 285.9 126.8 L 286.7 126.0 L 287.4 125.2 L 288.2 124.4 L 289.0 123.6 L 289.8 122.9 L 290.6 122.1 L 291.4 121.3 L 292.2 120.5 L 293.0 119.7 L 293.8 118.9 L 294.5 118.1 L 295.3 117.3 L 296.1 116.5 L 296.9 115.7 L 297.7 115.0 L 298.5 114.2 L 299.3 113.4 L 300.1 112.6 L 300.9 111.8 L 301.7 111.0 L 302.5 110.2 L 303.2 109.4 L 304.0 108.6 L 304.8 107.8 L 305.6 107.1 L 306.4 106.3 L 307.2 105.5 L 308.0 104.7 L 308.8 103.9 L 309.6 103.1 L 310.3 102.3 L 311.1 101.5 L 311.9 100.7 L 312.7 99.9 L 313.5 99.2 L 314.3 98.4 L 315.1 97.6 L 315.9 96.8 L 316.7 96.0 L 317.5 95.2 L 318.2 94.4 L 319.0 93.6 L 319.8 92.8 L 320.6 92.0 L 321.4 91.3 L 322.2 90.5 L 323.0 89.7 L 323.8 88.9 L 324.6 88.1 L 325.4 87.3 L 326.2 86.5 L 326.9 85.7 L 327.7 84.9 L 328.5 84.1 L 329.3 83.4 L 330.1 82.6 L 330.9 81.8 L 331.7 81.0 L 332.5 80.2 L 333.3 79.4 L 334.0 78.6 L 334.8 77.8 L 335.6 77.0 L 336.4 76.2 L 337.2 75.5 L 338.0 74.7"/>
    <path stroke-width="2.0" d="M 88.4 24.2 L 89.1 27.9 L 89.9 31.5 L 90.7 35.1 L 91.5 38.6 L 92.3 42.0 L 93.1 45.3 L 93.9 48.6 L 94.7 51.9 L 95.5 55.0 L 96.3 58.1 L 97.1 61.2 L 97.8 64.2 L 98.6 67.1 L 99.4 70.0 L 100.2 72.9 L 101.0 75.6 L 101.8 78.4 L 102.6 81.0 L 103.4 83.6 L 104.2 86.2 L 105.0 88.7 L 105.7 91.2 L 106.5 93.6 L 107.3 96.0 L 108.1 98.3 L 108.9 100.6 L 109.7 102.8 L 110.5 105.0 L 111.3 107.2 L 112.1 109.3 L 112.9 111.3 L 113.6 113.4 L 114.4 115.3 L 115.2 117.3 L 116.0 119.2 L 116.8 121.0 L 117.6 122.8 L 118.4 124.6 L 119.2 126.3 L 120.0 128.0 L 120.8 129.7 L 121.5 131.3 L 122.3 132.9 L 123.1 134.5 L 123.9 136.0 L 124.7 137.5 L 125.5 138.9 L 126.3 140.3 L 127.1 141.7 L 127.9 143.1 L 128.6 144.4 L 129.4 145.7 L 130.2 146.9 L 131.0 148.2 L 131.8 149.4 L 132.6 150.5 L 133.4 151.7 L 134.2 152.8 L 135.0 153.9 L 135.8 154.9 L 136.6 155.9 L 137.3 156.9 L 138.1 157.9 L 138.9 158.9 L 139.7 159.8 L 140.5 160.7 L 141.3 161.5 L 142.1 162.4 L 142.9 163.2 L 143.7 164.0 L 144.4 164.8 L 145.2 165.5 L 146.0 166.3 L 146.8 167.0 L 147.6 167.6 L 148.4 168.3 L 149.2 168.9 L 150.0 169.6 L 150.8 170.2 L 151.6 170.7 L 152.4 171.3 L 153.1 171.8 L 153.9 172.3 L 154.7 172.8 L 155.5 173.3 L 156.3 173.8 L 157.1 174.2 L 157.9 174.6 L 158.7 175.0 L 159.5 175.4 L 160.2 175.8 L 161.0 176.1 L 161.8 176.5 L 162.6 176.8 L 163.4 177.1 L 164.2 177.4 L 165.0 177.6 L 165.8 177.9 L 166.6 178.1 L 167.4 178.4 L 168.1 178.6 L 168.9 178.8 L 169.7 178.9 L 170.5 179.1 L 171.3 179.2 L 172.1 179.4 L 172.9 179.5 L 173.7 179.6 L 174.5 179.7 L 175.3 179.8 L 176.0 179.8 L 176.8 179.9 L 177.6 179.9 L 178.4 180.0 L 179.2 180.0 L 180.0 180.0 L 180.8 180.0 L 181.6 180.0 L 182.4 179.9 L 183.2 179.9 L 184.0 179.9 L 184.7 179.8 L 185.5 179.7 L 186.3 179.6 L 187.1 179.5 L 187.9 179.4 L 188.7 179.3 L 189.5 179.2 L 190.3 179.1 L 191.1 178.9 L 191.8 178.8 L 192.6 178.6 L 193.4 178.4 L 194.2 178.2 L 195.0 178.1 L 195.8 177.9 L 196.6 177.6 L 197.4 177.4 L 198.2 177.2 L 199.0 177.0 L 199.8 176.7 L 200.5 176.5 L 201.3 176.2 L 202.1 175.9 L 202.9 175.7 L 203.7 175.4 L 204.5 175.1 L 205.3 174.8 L 206.1 174.5 L 206.9 174.2 L 207.7 173.9 L 208.4 173.5 L 209.2 173.2 L 210.0 172.9 L 210.8 172.5 L 211.6 172.2 L 212.4 171.8 L 213.2 171.4 L 214.0 171.1 L 214.8 170.7 L 215.5 170.3 L 216.3 169.9 L 217.1 169.5 L 217.9 169.1 L 218.7 168.7 L 219.5 168.3 L 220.3 167.9 L 221.1 167.4 L 221.9 167.0 L 222.7 166.6 L 223.5 166.1 L 224.2 165.7 L 225.0 165.2 L 225.8 164.8 L 226.6 164.3 L 227.4 163.9 L 228.2 163.4 L 229.0 162.9 L 229.8 162.4 L 230.6 161.9 L 231.3 161.5 L 232.1 161.0 L 232.9 160.5 L 233.7 160.0 L 234.5 159.4 L 235.3 158.9 L 236.1 158.4 L 236.9 157.9 L 237.7 157.4 L 238.5 156.8 L 239.2 156.3 L 240.0 155.8 L 240.8 155.2 L 241.6 154.7 L 242.4 154.2 L 243.2 153.6 L 244.0 153.0 L 244.8 152.5 L 245.6 151.9 L 246.4 151.4 L 247.2 150.8 L 247.9 150.2 L 248.7 149.7 L 249.5 149.1 L 250.3 148.5 L 251.1 147.9 L 251.9 147.3 L 252.7 146.7 L 253.5 146.1 L 254.3 145.5 L 255.0 144.9 L 255.8 144.3 L 256.6 143.7 L 257.4 143.1 L 258.2 142.5 L 259.0 141.9 L 259.8 141.3 L 260.6 140.7 L 261.4 140.1 L 262.2 139.4 L 263.0 138.8 L 263.7 138.2 L 264.5 137.6 L 265.3 136.9 L 266.1 136.3 L 266.9 135.7 L 267.7 135.0 L 268.5 134.4 L 269.3 133.7 L 270.1 133.1 L 270.9 132.4 L 271.6 131.8 L 272.4 131.1 L 273.2 130.5 L 274.0 129.8 L 274.8 129.2 L 275.6 128.5 L 276.4 127.8 L 277.2 127.2 L 278.0 126.5 L 278.8 125.8 L 279.5 125.2 L 280.3 124.5 L 281.1 123.8 L 281.9 123.2 L 282.7 122.5 L 283.5 121.8 L 284.3 121.1 L 285.1 120.4 L 285.9 119.7 L 286.7 119.1 L 287.4 118.4 L 288.2 117.7 L 289.0 117.0 L 289.8 116.3 L 290.6 115.6 L 291.4 114.9 L 292.2 114.2 L 293.0 113.5 L 293.8 112.8 L 294.5 112.1 L 295.3 111.4 L 296.1 110.7 L 296.9 110.0 L 297.7 109.3 L 298.5 108.6 L 299.3 107.9 L 300.1 107.2 L 300.9 106.5 L 301.7 105.8 L 302.5 105.1 L 303.2 104.4 L 304.0 103.6 L 304.8 102.9 L 305.6 102.2 L 306.4 101.5 L 307.2 100.8 L 308.0 100.1 L 308.8 99.3 L 309.6 98.6 L 310.3 97.9 L 311.1 97.2 L 311.9 96.4 L 312.7 95.7 L 313.5 95.0 L 314.3 94.3 L 315.1 93.5 L 315.9 92.8 L 316.7 92.1 L 317.5 91.3 L 318.2 90.6 L 319.0 89.9 L 319.8 89.1 L 320.6 88.4 L 321.4 87.7 L 322.2 86.9 L 323.0 86.2 L 323.8 85.5 L 324.6 84.7 L 325.4 84.0 L 326.2 83.2 L 326.9 82.5 L 327.7 81.7 L 328.5 81.0 L 329.3 80.3 L 330.1 79.5 L 330.9 78.8 L 331.7 78.0 L 332.5 77.3 L 333.3 76.5 L 334.0 75.8 L 334.8 75.0 L 335.6 74.3 L 336.4 73.5 L 337.2 72.8 L 338.0 72.0"/>
    <path stroke-width="2.0" d="M 160.2 22.5 L 161.0 25.2 L 161.8 27.7 L 162.6 30.3 L 163.4 32.8 L 164.2 35.2 L 165.0 37.6 L 165.8 39.9 L 166.6 42.2 L 167.4 44.4 L 168.1 46.6 L 168.9 48.8 L 169.7 50.9 L 170.5 53.0 L 171.3 55.0 L 172.1 57.0 L 172.9 58.9 L 173.7 60.8 L 174.5 62.7 L 175.3 64.5 L 176.0 66.3 L 176.8 68.1 L 177.6 69.8 L 178.4 71.4 L 179.2 73.1 L 180.0 74.7 L 180.8 76.2 L 181.6 77.8 L 182.4 79.2 L 183.2 80.7 L 184.0 82.1 L 184.7 83.5 L 185.5 84.9 L 186.3 86.2 L 187.1 87.5 L 187.9 88.8 L 188.7 90.0 L 189.5 91.2 L 190.3 92.4 L 191.1 93.5 L 191.8 94.7 L 192.6 95.7 L 193.4 96.8 L 194.2 97.8 L 195.0 98.8 L 195.8 99.8 L 196.6 100.8 L 197.4 101.7 L 198.2 102.6 L 199.0 103.5 L 199.8 104.3 L 200.5 105.2 L 201.3 106.0 L 202.1 106.7 L 202.9 107.5 L 203.7 108.2 L 204.5 108.9 L 205.3 109.6 L 206.1 110.3 L 206.9 110.9 L 207.7 111.6 L 208.4 112.2 L 209.2 112.7 L 210.0 113.3 L 210.8 113.8 L 211.6 114.4 L 212.4 114.9 L 213.2 115.3 L 214.0 115.8 L 214.8 116.2 L 215.5 116.7 L 216.3 117.1 L 217.1 117.5 L 217.9 117.8 L 218.7 118.2 L 219.5 118.5 L 220.3 118.9 L 221.1 119.2 L 221.9 119.4 L 222.7 119.7 L 223.5 120.0 L 224.2 120.2 L 225.0 120.4 L 225.8 120.7 L 226.6 120.8 L 227.4 121.0 L 228.2 121.2 L 229.0 121.3 L 229.8 121.5 L 230.6 121.6 L 231.3 121.7 L 232.1 121.8 L 232.9 121.9 L 233.7 122.0 L 234.5 122.0 L 235.3 122.1 L 236.1 122.1 L 236.9 122.1 L 237.7 122.1 L 238.5 122.1 L 239.2 122.1 L 240.0 122.1 L 240.8 122.1 L 241.6 122.0 L 242.4 121.9 L 243.2 121.9 L 244.0 121.8 L 244.8 121.7 L 245.6 121.6 L 246.4 121.5 L 247.2 121.4 L 247.9 121.2 L 248.7 121.1 L 249.5 120.9 L 250.3 120.8 L 251.1 120.6 L 251.9 120.4 L 252.7 120.2 L 253.5 120.0 L 254.3 119.8 L 255.0 119.6 L 255.8 119.4 L 256.6 119.2 L 257.4 118.9 L 258.2 118.7 L 259.0 118.4 L 259.8 118.1 L 260.6 117.9 L 261.4 117.6 L 262.2 117.3 L 263.0 117.0 L 263.7 116.7 L 264.5 116.4 L 265.3 116.1 L 266.1 115.8 L 266.9 115.4 L 267.7 115.1 L 268.5 114.7 L 269.3 114.4 L 270.1 114.0 L 270.9 113.7 L 271.6 113.3 L 272.4 112.9 L 273.2 112.5 L 274.0 112.1 L 274.8 111.7 L 275.6 111.3 L 276.4 110.9 L 277.2 110.5 L 278.0 110.1 L 278.8 109.7 L 279.5 109.3 L 280.3 108.8 L 281.1 108.4 L 281.9 107.9 L 282.7 107.5 L 283.5 107.0 L 284.3 106.6 L 285.1 106.1 L 285.9 105.6 L 286.7 105.2 L 287.4 104.7 L 288.2 104.2 L 289.0 103.7 L 289.8 103.2 L 290.6 102.7 L 291.4 102.2 L 292.2 101.7 L 293.0 101.2 L 293.8 100.7 L 294.5 100.2 L 295.3 99.6 L 296.1 99.1 L 296.9 98.6 L 297.7 98.1 L 298.5 97.5 L 299.3 97.0 L 300.1 96.4 L 300.9 95.9 L 301.7 95.3 L 302.5 94.8 L 303.2 94.2 L 304.0 93.6 L 304.8 93.1 L 305.6 92.5 L 306.4 91.9 L 307.2 91.4 L 308.0 90.8 L 308.8 90.2 L 309.6 89.6 L 310.3 89.0 L 311.1 88.4 L 311.9 87.8 L 312.7 87.2 L 313.5 86.6 L 314.3 86.0 L 315.1 85.4 L 315.9 84.8 L 316.7 84.2 L 317.5 83.6 L 318.2 83.0 L 319.0 82.4 L 319.8 81.7 L 320.6 81.1 L 321.4 80.5 L 322.2 79.8 L 323.0 79.2 L 323.8 78.6 L 324.6 77.9 L 325.4 77.3 L 326.2 76.7 L 326.9 76.0 L 327.7 75.4 L 328.5 74.7 L 329.3 74.1 L 330.1 73.4 L 330.9 72.8 L 331.7 72.1 L 332.5 71.5 L 333.3 70.8 L 334.0 70.1 L 334.8 69.5 L 335.6 68.8 L 336.4 68.1 L 337.2 67.5 L 338.0 66.8"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="332.0" y="196.0">x</text>
    <text x="186.0" y="24.0">y</text>
    <text x="74.7" y="194.0" text-anchor="middle" font-size="11">−2</text>
    <text x="174.0" y="289.3" text-anchor="end" font-size="11">−2</text>
    <text x="127.3" y="194.0" text-anchor="middle" font-size="11">−1</text>
    <text x="174.0" y="236.7" text-anchor="end" font-size="11">−1</text>
    <text x="232.7" y="194.0" text-anchor="middle" font-size="11">1</text>
    <text x="174.0" y="131.3" text-anchor="end" font-size="11">1</text>
    <text x="285.3" y="194.0" text-anchor="middle" font-size="11">2</text>
    <text x="174.0" y="78.7" text-anchor="end" font-size="11">2</text>
  </g>
</svg>
<figcaption>Campo di direzioni di y′ = x − y: in ogni punto un trattino con pendenza x − y. Le curve sono soluzioni y = x − 1 + C e<sup>−x</sup> (C = −2, 0, 1, 3) e seguono i trattini; quella con C = 0 è la retta y = x − 1.</figcaption>
</figure>

Dal disegno si vede che per ogni punto passa una curva e che curve diverse non si incrociano: è quello che garantiscono, sotto opportune ipotesi, i teoremi di esistenza e unicità dei prossimi capitoli.

---

## Esercizi

1. Indicare l'ordine delle equazioni $y' + x^2 y = 1$; $\ (y'')^3 + y = x$; $\ y\,y''' = \cos(y')$.

    ??? question "Soluzione"
        Primo, secondo e terzo ordine: conta la derivata di ordine più alto, non le potenze.

2. Verificare che $\varphi(x) = x^2 + 1$ è soluzione di $x\,y' - 2y = -2$ su $\mathbb{R}$.

    ??? question "Soluzione"
        $\varphi'(x) = 2x$, quindi $x \cdot 2x - 2(x^2 + 1) = 2x^2 - 2x^2 - 2 = -2$. Vero per ogni $x$.

3. Per quali valori di $\lambda$ la funzione $y = e^{\lambda x}$ è soluzione di $y'' - y' - 6y = 0$?

    ??? question "Soluzione"
        $y' = \lambda e^{\lambda x}$, $y'' = \lambda^2 e^{\lambda x}$. Sostituendo: $(\lambda^2 - \lambda - 6)e^{\lambda x} = 0$, e poiché $e^{\lambda x} > 0$ serve $\lambda^2 - \lambda - 6 = 0$, cioè $\lambda = 3$ oppure $\lambda = -2$.

4. Sapendo che l'integrale generale di $y'' = 9y$ è $y = c_1e^{3x} + c_2e^{-3x}$, risolvere il problema di Cauchy con $y(0) = 0$, $y'(0) = 6$.

    ??? question "Soluzione"
        $y(0) = c_1 + c_2 = 0$ e $y'(0) = 3c_1 - 3c_2 = 6$, cioè $c_1 - c_2 = 2$. Quindi $c_1 = 1$, $c_2 = -1$: $y = e^{3x} - e^{-3x}$.

5. Senza risolvere l'equazione $y' = x - y$, dire in quali punti del piano le soluzioni hanno tangente orizzontale e dove sono crescenti.

    ??? question "Soluzione"
        Tangente orizzontale dove $f(x, y) = x - y = 0$, cioè sulla retta $y = x$. Crescenti dove $x - y > 0$, cioè sotto quella retta; decrescenti sopra.

---

!!! note "Vedi anche"
    [Equazioni a variabili separabili](22-equazioni-a-variabili-separabili.md) — il primo metodo risolutivo per $y' = f(x, y)$. · [Equazioni lineari del secondo ordine](24-equazioni-lineari-del-secondo-ordine.md) — come si risolvono $y'' = 4y$ e le equazioni simili.
