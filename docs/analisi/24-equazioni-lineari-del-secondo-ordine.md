# Equazioni lineari del secondo ordine a coefficienti costanti

Sono le equazioni del moto di una molla, di un pendolo per piccole oscillazioni, di un circuito elettrico con resistenza, induttanza e condensatore. A differenza del caso generale, per queste equazioni esiste un procedimento completo: l'equazione omogenea si risolve con un'equazione di secondo grado, e per la completa basta trovare **una** soluzione.

!!! note "Prerequisiti"
    [Equazioni differenziali: introduzione](21-equazioni-differenziali.md) · [Equazioni lineari del primo ordine](23-equazioni-lineari-del-primo-ordine.md) · [Funzioni elementari](08-funzioni-elementari.md)

---

## 1. Definizione

!!! tip "Da ricordare"
    Un'equazione **lineare del secondo ordine a coefficienti costanti** è della forma

    $$
    y'' + a\,y' + b\,y = g(x), \qquad a, b \in \mathbb{R}, \quad g \in C(I),
    $$

    con $I \subseteq \mathbb{R}$ intervallo. La funzione $g$ è il **termine noto** (o **termine forzante**). Se $g = 0$ l'equazione è **omogenea**:

    $$
    y'' + a\,y' + b\,y = 0.
    $$

«Lineare» vuol dire che $y$, $y'$ e $y''$ compaiono al primo grado e non si moltiplicano fra loro; «a coefficienti costanti» che $a$ e $b$ sono numeri, non funzioni di $x$. Il coefficiente di $y''$ è $1$: se è un altro numero $c \neq 0$ si divide tutto per $c$.

Esempi: $y'' - y' - 6y = 12x$ è di questo tipo ($a = -1$, $b = -6$, $g(x) = 12x$); $2y'' + 8y = 0$ lo è dopo aver diviso per $2$; $y'' + x\,y = 0$ è lineare ma **non** a coefficienti costanti; $y'' + (y')^2 = 0$ non è lineare.

### 1.1 Da dove vengono: la molla

In fisica la variabile è il tempo $t$ e l'incognita si chiama di solito $x(t)$, quindi la stessa equazione si scrive

$$
x''(t) + a\,x'(t) + b\,x(t) = g(t).
$$

L'esempio tipico è un corpo di massa $m$ attaccato a una molla di costante elastica $k > 0$, libero di scorrere su un piano orizzontale senza attrito. Sia $x(t)$ lo spostamento dalla posizione di riposo.

<figure>
<svg viewBox="0 0 420 170" width="420" role="img" aria-label="Massa m attaccata a una molla di costante k fissata a una parete; x è lo spostamento dalla posizione di riposo" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="40" y1="20" x2="40" y2="120" stroke-width="2"/>
    <line x1="40" y1="34" x2="28" y2="46" stroke-width="1"/>
    <line x1="40" y1="51" x2="28" y2="63" stroke-width="1"/>
    <line x1="40" y1="68" x2="28" y2="80" stroke-width="1"/>
    <line x1="40" y1="85" x2="28" y2="97" stroke-width="1"/>
    <line x1="40" y1="102" x2="28" y2="114" stroke-width="1"/>
    <line x1="40" y1="119" x2="28" y2="131" stroke-width="1"/>
    <line x1="24" y1="120" x2="400" y2="120" stroke-width="1"/>
    <path stroke-width="1.6" d="M 40.0 80.0 L 62.0 80.0 L 68.0 68.0 L 80.0 92.0 L 92.0 68.0 L 104.0 92.0 L 116.0 68.0 L 128.0 92.0 L 140.0 68.0 L 152.0 92.0 L 164.0 68.0 L 176.0 92.0 L 182.0 80.0 L 200.0 80.0"/>
    <rect x="200" y="50" width="80" height="70" stroke-width="2"/>
    <line x1="160" y1="40" x2="160" y2="150" stroke-width="1" stroke-dasharray="4 3"/>
    <line x1="160" y1="145" x2="196" y2="145" stroke-width="1.2"/>
    <path stroke-width="1.2" d="M 190 141 L 196 145 L 190 149"/>
    <path stroke-width="1" d="M 394 116 L 400 120 L 394 124"/>
  </g>
  <g fill="currentColor" font-size="13" font-family="sans-serif">
    <text x="240" y="92" text-anchor="middle" font-style="italic">m</text>
    <text x="122" y="60" text-anchor="middle" font-style="italic">k</text>
    <text x="398" y="138" text-anchor="end" font-style="italic">x</text>
    <text x="160" y="164" text-anchor="middle" font-size="11">0</text>
    <text x="178" y="140" text-anchor="middle" font-size="11" font-style="italic">x(t)</text>
  </g>
</svg>
<figcaption>Il corpo di massa m è attaccato alla parete con una molla di costante k. Lo spostamento x(t) si misura dalla posizione in cui la molla è a riposo (tratteggiata).</figcaption>
</figure>

Per la **legge di Hooke** la molla esercita una forza di richiamo proporzionale allo spostamento e opposta a esso: $F = -k\,x$. La seconda legge della dinamica, $F = m\,a$, con l'accelerazione $a = x''(t)$, dà

$$
m\,x''(t) = -k\,x(t) \quad\Longrightarrow\quad x''(t) + \frac{k}{m}\,x(t) = 0.
$$

È un'equazione omogenea con $a = 0$ e $b = \frac{k}{m}$; la si risolve nel [paragrafo 4](#4-loscillatore-armonico). Un attrito proporzionale alla velocità aggiunge un termine in $x'$, una forza esterna che dipende dal tempo diventa il termine forzante $g(t)$.

---

## 2. L'equazione omogenea: struttura delle soluzioni

### 2.1 Principio di sovrapposizione

!!! tip "Da ricordare"
    Se $\varphi_1$ e $\varphi_2$ sono soluzioni dell'omogenea $y'' + a\,y' + b\,y = 0$ su $I$, allora anche

    $$
    y = c_1\,\varphi_1 + c_2\,\varphi_2
    $$

    è soluzione, per ogni scelta di $c_1, c_2 \in \mathbb{R}$. Le combinazioni lineari di soluzioni sono ancora soluzioni.

**Dimostrazione.** Per ipotesi $\varphi_1'' + a\,\varphi_1' + b\,\varphi_1 = 0$ e $\varphi_2'' + a\,\varphi_2' + b\,\varphi_2 = 0$ su $I$. La funzione $y = c_1\varphi_1 + c_2\varphi_2$ è derivabile due volte, con

$$
y' = c_1\,\varphi_1' + c_2\,\varphi_2', \qquad y'' = c_1\,\varphi_1'' + c_2\,\varphi_2''.
$$

Sostituendo e raccogliendo $c_1$ e $c_2$:

$$
y'' + a\,y' + b\,y = c_1\underbrace{\big(\varphi_1'' + a\,\varphi_1' + b\,\varphi_1\big)}_{=\,0} + c_2\underbrace{\big(\varphi_2'' + a\,\varphi_2' + b\,\varphi_2\big)}_{=\,0} = 0. \qquad\blacksquare
$$

!!! warning "Attenzione"
    Il principio vale solo per l'equazione **omogenea**. Se $\varphi_1$ e $\varphi_2$ risolvono $y'' + a\,y' + b\,y = g(x)$ con $g \neq 0$, la loro somma dà $2g(x)$ a destra, non $g(x)$.

### 2.2 Funzioni linearmente indipendenti

Due funzioni $\varphi_1, \varphi_2$ definite su $I$ sono **linearmente indipendenti** se l'unica combinazione che dà la funzione nulla è quella banale:

$$
c_1\,\varphi_1(x) + c_2\,\varphi_2(x) = 0 \quad \forall x \in I \qquad\Longrightarrow\qquad c_1 = c_2 = 0.
$$

Altrimenti sono **linearmente dipendenti**. Per due funzioni il criterio pratico è semplice.

!!! tip "Da ricordare"
    Due funzioni (non identicamente nulle) sono linearmente dipendenti se e solo se una è **multipla** dell'altra, cioè se il loro rapporto è **costante**.

**Esempi.**

- $\varphi_1 = x^2$ e $\varphi_2 = -3x^2$ su $\mathbb{R}$: $\varphi_2 = -3\,\varphi_1$, sono **dipendenti**.
- $\varphi_1 = e^{\alpha x}$ e $\varphi_2 = e^{\beta x}$ con $\alpha \neq \beta$: il rapporto $\dfrac{e^{\alpha x}}{e^{\beta x}} = e^{(\alpha - \beta)x}$ non è costante, sono **indipendenti**. Con $\alpha = \beta$ sarebbero la stessa funzione.
- $\varphi_1 = e^{2x}$ e $\varphi_2 = x\,e^{2x}$: il rapporto è $x$, non costante, sono **indipendenti**.
- $\varphi_1 = \cos x$ e $\varphi_2 = \sin x$: se $c_1\cos x + c_2\sin x = 0$ per ogni $x$, in $x = 0$ si trova $c_1 = 0$ e in $x = \frac{\pi}{2}$ si trova $c_2 = 0$: sono **indipendenti**.

### 2.3 Integrale generale dell'omogenea

!!! tip "Teorema"
    Se $\varphi_1$ e $\varphi_2$ sono due soluzioni **linearmente indipendenti** dell'omogenea su $I$, allora l'integrale generale dell'omogenea, cioè la totalità delle sue soluzioni, è

    $$
    y_0(x;\, c_1, c_2) = c_1\,\varphi_1(x) + c_2\,\varphi_2(x), \qquad c_1, c_2 \in \mathbb{R}.
    $$

Il principio di sovrapposizione dice che queste funzioni sono soluzioni; il teorema aggiunge che **non ce ne sono altre**. Il problema si riduce quindi a trovare due soluzioni indipendenti: le due costanti sono quelle attese per un'equazione del secondo ordine.

!!! info "Approfondimento"
    Perché non ci sono altre soluzioni. Per le equazioni lineari vale un teorema di esistenza e unicità (vedi il [paragrafo 6](#6-il-problema-di-cauchy)): fissati $x_0$, $y(x_0)$ e $y'(x_0)$, la soluzione è una sola. Data una soluzione qualsiasi $y$, si cercano $c_1, c_2$ con

    $$
    c_1\,\varphi_1(x_0) + c_2\,\varphi_2(x_0) = y(x_0), \qquad c_1\,\varphi_1'(x_0) + c_2\,\varphi_2'(x_0) = y'(x_0).
    $$

    È un sistema lineare $2 \times 2$, che ha soluzione se il suo determinante, il **wronskiano**

    $$
    W(x_0) = \varphi_1(x_0)\,\varphi_2'(x_0) - \varphi_1'(x_0)\,\varphi_2(x_0),
    $$

    è diverso da zero; per due soluzioni indipendenti dell'omogenea lo è sempre. Allora $c_1\varphi_1 + c_2\varphi_2$ e $y$ hanno gli stessi dati in $x_0$ e, per l'unicità, coincidono.

---

## 3. Il polinomio caratteristico

### 3.1 L'idea

Si cerca una soluzione della forma $y = e^{\lambda x}$, con $\lambda$ da determinare. Le derivate sono

$$
y' = \lambda\,e^{\lambda x}, \qquad y'' = \lambda^2\,e^{\lambda x},
$$

e sostituendo nell'omogenea

$$
\lambda^2 e^{\lambda x} + a\,\lambda\,e^{\lambda x} + b\,e^{\lambda x} = e^{\lambda x}\,\big(\lambda^2 + a\,\lambda + b\big) = 0.
$$

Siccome $e^{\lambda x} \neq 0$ per ogni $x$, l'uguaglianza vale se e solo se si annulla la parentesi.

!!! tip "Da ricordare"
    $y = e^{\lambda x}$ risolve $y'' + a\,y' + b\,y = 0$ se e solo se $\lambda$ è radice del **polinomio caratteristico**

    $$
    \chi(\lambda) = \lambda^2 + a\,\lambda + b,
    $$

    cioè se e solo se $\lambda^2 + a\,\lambda + b = 0$ (**equazione caratteristica**).

Il polinomio caratteristico si scrive «a vista» dall'equazione: $y''$ diventa $\lambda^2$, $y'$ diventa $\lambda$, $y$ diventa $1$. Quello che succede dipende dal segno del discriminante $\Delta = a^2 - 4b$.

### 3.2 Caso Δ > 0: due radici reali distinte

Le radici $\lambda_1 \neq \lambda_2$ sono reali, e $e^{\lambda_1 x}$, $e^{\lambda_2 x}$ sono due soluzioni indipendenti (esponenziali con esponenti diversi).

!!! tip "Da ricordare"
    Se $\Delta > 0$:

    $$
    y_0 = c_1\,e^{\lambda_1 x} + c_2\,e^{\lambda_2 x}, \qquad c_1, c_2 \in \mathbb{R}.
    $$

**Esempio.** $y'' - y' - 6y = 0$. Il polinomio caratteristico è $\chi(\lambda) = \lambda^2 - \lambda - 6 = (\lambda - 3)(\lambda + 2)$, con radici $3$ e $-2$. Quindi

$$
y_0 = c_1\,e^{3x} + c_2\,e^{-2x}, \qquad c_1, c_2 \in \mathbb{R}.
$$

Allo stesso modo, per $y'' = 4y$ (cioè $y'' - 4y = 0$) si ha $\chi(\lambda) = \lambda^2 - 4$, radici $\pm 2$, e si ritrova l'integrale generale $c_1 e^{2x} + c_2 e^{-2x}$ usato nel [capitolo introduttivo](21-equazioni-differenziali.md#21-integrale-generale).

### 3.3 Caso Δ = 0: una radice doppia

C'è una sola radice, $\lambda = -\dfrac{a}{2}$, e quindi una sola esponenziale $e^{\lambda x}$. Scrivere $c_1 e^{\lambda x} + c_2 e^{\lambda x}$ non serve: è $(c_1 + c_2)\,e^{\lambda x}$, una sola costante. Manca una seconda soluzione indipendente.

Per trovarla si usa la stessa idea della [variazione della costante](23-equazioni-lineari-del-primo-ordine.md#3-metodo-di-variazione-della-costante): si cerca una soluzione $y = c(x)\,e^{\lambda x}$, con $c$ funzione. Derivando,

$$
y' = e^{\lambda x}\,\big(c' + \lambda c\big), \qquad y'' = e^{\lambda x}\,\big(c'' + 2\lambda c' + \lambda^2 c\big).
$$

Sostituendo e raccogliendo $e^{\lambda x}$:

$$
y'' + a\,y' + b\,y = e^{\lambda x}\Big(c'' + (2\lambda + a)\,c' + (\lambda^2 + a\lambda + b)\,c\Big).
$$

Ora $2\lambda + a = 0$ perché $\lambda = -\frac{a}{2}$, e $\lambda^2 + a\lambda + b = 0$ perché $\lambda$ è radice. Resta $e^{\lambda x}\,c''(x)$, che è nullo se e solo se

$$
c''(x) = 0 \quad\Longrightarrow\quad c'(x) = c_1 \quad\Longrightarrow\quad c(x) = c_1\,x + c_2.
$$

Le soluzioni sono quindi $(c_1 x + c_2)\,e^{\lambda x}$: compare la nuova soluzione $x\,e^{\lambda x}$, indipendente da $e^{\lambda x}$ perché il rapporto è $x$.

!!! tip "Da ricordare"
    Se $\Delta = 0$, con $\lambda = -\frac{a}{2}$:

    $$
    y_0 = c_1\,e^{\lambda x} + c_2\,x\,e^{\lambda x} = (c_1 + c_2\,x)\,e^{\lambda x}, \qquad c_1, c_2 \in \mathbb{R}.
    $$

**Esempio.** $y'' + 6y' + 9y = 0$. $\chi(\lambda) = \lambda^2 + 6\lambda + 9 = (\lambda + 3)^2$, radice doppia $-3$. Quindi $y_0 = (c_1 + c_2\,x)\,e^{-3x}$.

### 3.4 Caso Δ < 0: due radici complesse coniugate

Le radici non sono reali: sono $\lambda = \alpha \pm i\beta$, con

$$
\alpha = -\frac{a}{2}, \qquad \beta = \frac{\sqrt{-\Delta}}{2} = \frac{\sqrt{4b - a^2}}{2} > 0.
$$

Le esponenziali con esponente complesso non sono funzioni reali, ma si dimostra che le due funzioni reali

$$
\varphi_1 = e^{\alpha x}\cos(\beta x), \qquad \varphi_2 = e^{\alpha x}\sin(\beta x)
$$

sono soluzioni, e sono indipendenti (il rapporto è $\tan(\beta x)$, non costante).

!!! tip "Da ricordare"
    Se $\Delta < 0$, con radici $\alpha \pm i\beta$:

    $$
    y_0 = e^{\alpha x}\,\big(c_1\cos(\beta x) + c_2\sin(\beta x)\big), \qquad c_1, c_2 \in \mathbb{R}.
    $$

    $\alpha$ è la parte reale delle radici, $\beta$ la parte immaginaria **positiva**.

!!! info "Approfondimento"
    Verifica diretta per $\varphi_1$. Le derivate sono

    $$
    \varphi_1' = e^{\alpha x}\big(\alpha\cos\beta x - \beta\sin\beta x\big), \qquad \varphi_1'' = e^{\alpha x}\big((\alpha^2 - \beta^2)\cos\beta x - 2\alpha\beta\sin\beta x\big),
    $$

    quindi

    $$
    \varphi_1'' + a\,\varphi_1' + b\,\varphi_1 = e^{\alpha x}\Big[(\alpha^2 - \beta^2 + a\alpha + b)\cos\beta x - \beta\,(2\alpha + a)\sin\beta x\Big].
    $$

    Con $\alpha = -\frac{a}{2}$ si ha $2\alpha + a = 0$, e $\alpha^2 - \beta^2 + a\alpha + b = \frac{a^2}{4} - \frac{4b - a^2}{4} - \frac{a^2}{2} + b = 0$. Per $\varphi_2$ il conto è analogo. L'origine delle due funzioni è la formula di Eulero $e^{(\alpha + i\beta)x} = e^{\alpha x}(\cos\beta x + i\sin\beta x)$: sono la parte reale e la parte immaginaria della soluzione complessa.

**Esempio.** $y'' + y' + 2y = 0$. $\chi(\lambda) = \lambda^2 + \lambda + 2$, $\Delta = 1 - 8 = -7 < 0$, radici

$$
\lambda = \frac{-1 \pm i\sqrt 7}{2}, \qquad \alpha = -\frac{1}{2}, \quad \beta = \frac{\sqrt 7}{2}.
$$

Quindi $y_0 = e^{-x/2}\left(c_1\cos\dfrac{\sqrt 7}{2}x + c_2\sin\dfrac{\sqrt 7}{2}x\right)$.

### 3.5 Riepilogo

| $\Delta = a^2 - 4b$ | Radici di $\lambda^2 + a\lambda + b$ | Integrale generale dell'omogenea |
| --- | --- | --- |
| $\Delta > 0$ | $\lambda_1 \neq \lambda_2$ reali | $c_1 e^{\lambda_1 x} + c_2 e^{\lambda_2 x}$ |
| $\Delta = 0$ | $\lambda = -\frac{a}{2}$ doppia | $(c_1 + c_2 x)\,e^{\lambda x}$ |
| $\Delta < 0$ | $\alpha \pm i\beta$ | $e^{\alpha x}(c_1\cos\beta x + c_2\sin\beta x)$ |

!!! warning "Attenzione"
    I casi con un coefficiente nullo si trattano allo stesso modo, senza eccezioni. Con $b = 0$, per esempio $y'' - 5y' = 0$, il polinomio è $\lambda(\lambda - 5)$ e una radice è $0$: la soluzione $e^{0x} = 1$ è una **costante**, e $y_0 = c_1 + c_2 e^{5x}$. Con $a = b = 0$, cioè $y'' = 0$, la radice $0$ è doppia e $y_0 = c_1 + c_2\,x$: le rette, come ci si aspetta integrando due volte.

---

## 4. L'oscillatore armonico

Torniamo alla molla: $x'' + \dfrac{k}{m}\,x = 0$. Conviene porre

$$
\omega = \sqrt{\frac{k}{m}} > 0, \qquad\text{così}\qquad x'' + \omega^2\,x = 0.
$$

Il polinomio caratteristico $\lambda^2 + \omega^2$ ha $\Delta = -4\omega^2 < 0$ e radici $\pm i\omega$: $\alpha = 0$, $\beta = \omega$. Siccome $e^{0\cdot t} = 1$,

$$
x(t) = c_1\cos(\omega t) + c_2\sin(\omega t), \qquad c_1, c_2 \in \mathbb{R}.
$$

!!! warning "Attenzione"
    L'argomento di seno e coseno è $\omega t = \sqrt{\dfrac{k}{m}}\;t$: c'è la radice, e c'è il tempo. Scrivere $\cos\frac{k}{m}$ darebbe una costante, non una funzione di $t$.

### 4.1 Ampiezza e fase

Ogni combinazione $c_1\cos(\omega t) + c_2\sin(\omega t)$ (con $c_1, c_2$ non entrambi nulli) si può scrivere come una sola sinusoide:

$$
x(t) = A\,\sin(\omega t + \varphi), \qquad A = \sqrt{c_1^2 + c_2^2}, \quad \sin\varphi = \frac{c_1}{A}, \quad \cos\varphi = \frac{c_2}{A}.
$$

Basta sviluppare $A\sin(\omega t + \varphi) = A\sin\varphi\cos(\omega t) + A\cos\varphi\sin(\omega t)$ e confrontare. $A$ è l'**ampiezza** (lo spostamento massimo), $\varphi$ la **fase**, $\omega$ la **pulsazione**; il moto è periodico di periodo

$$
T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{m}{k}},
$$

che non dipende da quanto si allunga la molla all'inizio.

### Esempio svolto

**Testo.** Un corpo di massa $m = 0{,}5$ kg è attaccato a una molla con $k = 8$ N/m. All'istante $t = 0$ si trova a $x(0) = 0{,}03$ m dalla posizione di riposo e ha velocità $x'(0) = 0{,}16$ m/s. Trovare la legge del moto, l'ampiezza e il periodo.

**Svolgimento.**

1. $\omega = \sqrt{k/m} = \sqrt{16} = 4$ rad/s, quindi $x(t) = c_1\cos(4t) + c_2\sin(4t)$.
2. $x(0) = c_1 = 0{,}03$.
3. $x'(t) = -4c_1\sin(4t) + 4c_2\cos(4t)$, quindi $x'(0) = 4c_2 = 0{,}16$ e $c_2 = 0{,}04$.
4. $A = \sqrt{0{,}03^2 + 0{,}04^2} = 0{,}05$ m; $\sin\varphi = 0{,}6$ e $\cos\varphi = 0{,}8$, quindi $\varphi = \arctan\frac{3}{4} \approx 0{,}64$ rad.

**Risultato.** $x(t) = 0{,}03\cos(4t) + 0{,}04\sin(4t) = 0{,}05\,\sin(4t + 0{,}64)$ m. Ampiezza $5$ cm, periodo $T = \frac{2\pi}{4} \approx 1{,}57$ s.

<figure>
<svg viewBox="0 0 440 220" width="440" role="img" aria-label="Oscillazione x(t) = 0,05 sin(4t + φ) fra −A e A" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22" y1="107.0" x2="432" y2="107.0" stroke-width="1"/>
    <line x1="40.0" y1="212" x2="40.0" y2="14" stroke-width="1"/>
    <path stroke-width="1" d="M 426 103.0 L 432 107.0 L 426 111.0"/>
    <path stroke-width="1" d="M 36.0 20 L 40.0 14 L 44.0 20"/>
    <path stroke-width="1" stroke-dasharray="5 4" d="M 40.0 38.5 L 40.6 38.5 L 41.3 38.5 L 41.9 38.5 L 42.5 38.5 L 43.2 38.5 L 43.8 38.5 L 44.4 38.5 L 45.1 38.5 L 45.7 38.5 L 46.3 38.5 L 47.0 38.5 L 47.6 38.5 L 48.2 38.5 L 48.9 38.5 L 49.5 38.5 L 50.1 38.5 L 50.8 38.5 L 51.4 38.5 L 52.0 38.5 L 52.7 38.5 L 53.3 38.5 L 53.9 38.5 L 54.6 38.5 L 55.2 38.5 L 55.8 38.5 L 56.5 38.5 L 57.1 38.5 L 57.7 38.5 L 58.4 38.5 L 59.0 38.5 L 59.6 38.5 L 60.3 38.5 L 60.9 38.5 L 61.5 38.5 L 62.2 38.5 L 62.8 38.5 L 63.4 38.5 L 64.1 38.5 L 64.7 38.5 L 65.3 38.5 L 66.0 38.5 L 66.6 38.5 L 67.2 38.5 L 67.9 38.5 L 68.5 38.5 L 69.1 38.5 L 69.8 38.5 L 70.4 38.5 L 71.0 38.5 L 71.7 38.5 L 72.3 38.5 L 72.9 38.5 L 73.6 38.5 L 74.2 38.5 L 74.8 38.5 L 75.5 38.5 L 76.1 38.5 L 76.7 38.5 L 77.4 38.5 L 78.0 38.5 L 78.6 38.5 L 79.3 38.5 L 79.9 38.5 L 80.5 38.5 L 81.2 38.5 L 81.8 38.5 L 82.4 38.5 L 83.1 38.5 L 83.7 38.5 L 84.3 38.5 L 85.0 38.5 L 85.6 38.5 L 86.2 38.5 L 86.9 38.5 L 87.5 38.5 L 88.1 38.5 L 88.8 38.5 L 89.4 38.5 L 90.0 38.5 L 90.7 38.5 L 91.3 38.5 L 91.9 38.5 L 92.6 38.5 L 93.2 38.5 L 93.8 38.5 L 94.5 38.5 L 95.1 38.5 L 95.7 38.5 L 96.4 38.5 L 97.0 38.5 L 97.6 38.5 L 98.3 38.5 L 98.9 38.5 L 99.5 38.5 L 100.2 38.5 L 100.8 38.5 L 101.4 38.5 L 102.1 38.5 L 102.7 38.5 L 103.3 38.5 L 104.0 38.5 L 104.6 38.5 L 105.2 38.5 L 105.9 38.5 L 106.5 38.5 L 107.1 38.5 L 107.8 38.5 L 108.4 38.5 L 109.0 38.5 L 109.7 38.5 L 110.3 38.5 L 110.9 38.5 L 111.6 38.5 L 112.2 38.5 L 112.8 38.5 L 113.5 38.5 L 114.1 38.5 L 114.7 38.5 L 115.4 38.5 L 116.0 38.5 L 116.6 38.5 L 117.3 38.5 L 117.9 38.5 L 118.5 38.5 L 119.2 38.5 L 119.8 38.5 L 120.4 38.5 L 121.1 38.5 L 121.7 38.5 L 122.3 38.5 L 123.0 38.5 L 123.6 38.5 L 124.2 38.5 L 124.9 38.5 L 125.5 38.5 L 126.1 38.5 L 126.8 38.5 L 127.4 38.5 L 128.0 38.5 L 128.7 38.5 L 129.3 38.5 L 129.9 38.5 L 130.6 38.5 L 131.2 38.5 L 131.8 38.5 L 132.5 38.5 L 133.1 38.5 L 133.7 38.5 L 134.4 38.5 L 135.0 38.5 L 135.6 38.5 L 136.3 38.5 L 136.9 38.5 L 137.5 38.5 L 138.2 38.5 L 138.8 38.5 L 139.4 38.5 L 140.1 38.5 L 140.7 38.5 L 141.3 38.5 L 142.0 38.5 L 142.6 38.5 L 143.2 38.5 L 143.9 38.5 L 144.5 38.5 L 145.1 38.5 L 145.8 38.5 L 146.4 38.5 L 147.0 38.5 L 147.7 38.5 L 148.3 38.5 L 148.9 38.5 L 149.6 38.5 L 150.2 38.5 L 150.8 38.5 L 151.5 38.5 L 152.1 38.5 L 152.7 38.5 L 153.4 38.5 L 154.0 38.5 L 154.6 38.5 L 155.3 38.5 L 155.9 38.5 L 156.5 38.5 L 157.2 38.5 L 157.8 38.5 L 158.4 38.5 L 159.1 38.5 L 159.7 38.5 L 160.3 38.5 L 161.0 38.5 L 161.6 38.5 L 162.2 38.5 L 162.9 38.5 L 163.5 38.5 L 164.1 38.5 L 164.8 38.5 L 165.4 38.5 L 166.0 38.5 L 166.7 38.5 L 167.3 38.5 L 167.9 38.5 L 168.6 38.5 L 169.2 38.5 L 169.8 38.5 L 170.5 38.5 L 171.1 38.5 L 171.7 38.5 L 172.4 38.5 L 173.0 38.5 L 173.6 38.5 L 174.3 38.5 L 174.9 38.5 L 175.5 38.5 L 176.2 38.5 L 176.8 38.5 L 177.4 38.5 L 178.1 38.5 L 178.7 38.5 L 179.3 38.5 L 180.0 38.5 L 180.6 38.5 L 181.2 38.5 L 181.9 38.5 L 182.5 38.5 L 183.1 38.5 L 183.8 38.5 L 184.4 38.5 L 185.0 38.5 L 185.7 38.5 L 186.3 38.5 L 186.9 38.5 L 187.6 38.5 L 188.2 38.5 L 188.8 38.5 L 189.5 38.5 L 190.1 38.5 L 190.7 38.5 L 191.4 38.5 L 192.0 38.5 L 192.6 38.5 L 193.3 38.5 L 193.9 38.5 L 194.5 38.5 L 195.2 38.5 L 195.8 38.5 L 196.4 38.5 L 197.1 38.5 L 197.7 38.5 L 198.3 38.5 L 199.0 38.5 L 199.6 38.5 L 200.2 38.5 L 200.9 38.5 L 201.5 38.5 L 202.1 38.5 L 202.8 38.5 L 203.4 38.5 L 204.0 38.5 L 204.7 38.5 L 205.3 38.5 L 205.9 38.5 L 206.6 38.5 L 207.2 38.5 L 207.8 38.5 L 208.5 38.5 L 209.1 38.5 L 209.7 38.5 L 210.4 38.5 L 211.0 38.5 L 211.6 38.5 L 212.3 38.5 L 212.9 38.5 L 213.5 38.5 L 214.2 38.5 L 214.8 38.5 L 215.4 38.5 L 216.1 38.5 L 216.7 38.5 L 217.3 38.5 L 218.0 38.5 L 218.6 38.5 L 219.2 38.5 L 219.9 38.5 L 220.5 38.5 L 221.1 38.5 L 221.8 38.5 L 222.4 38.5 L 223.0 38.5 L 223.7 38.5 L 224.3 38.5 L 224.9 38.5 L 225.6 38.5 L 226.2 38.5 L 226.8 38.5 L 227.5 38.5 L 228.1 38.5 L 228.7 38.5 L 229.4 38.5 L 230.0 38.5 L 230.6 38.5 L 231.3 38.5 L 231.9 38.5 L 232.5 38.5 L 233.2 38.5 L 233.8 38.5 L 234.4 38.5 L 235.1 38.5 L 235.7 38.5 L 236.3 38.5 L 237.0 38.5 L 237.6 38.5 L 238.2 38.5 L 238.9 38.5 L 239.5 38.5 L 240.1 38.5 L 240.8 38.5 L 241.4 38.5 L 242.0 38.5 L 242.7 38.5 L 243.3 38.5 L 243.9 38.5 L 244.6 38.5 L 245.2 38.5 L 245.8 38.5 L 246.5 38.5 L 247.1 38.5 L 247.7 38.5 L 248.4 38.5 L 249.0 38.5 L 249.6 38.5 L 250.3 38.5 L 250.9 38.5 L 251.5 38.5 L 252.2 38.5 L 252.8 38.5 L 253.4 38.5 L 254.1 38.5 L 254.7 38.5 L 255.3 38.5 L 256.0 38.5 L 256.6 38.5 L 257.2 38.5 L 257.9 38.5 L 258.5 38.5 L 259.1 38.5 L 259.8 38.5 L 260.4 38.5 L 261.0 38.5 L 261.7 38.5 L 262.3 38.5 L 262.9 38.5 L 263.6 38.5 L 264.2 38.5 L 264.8 38.5 L 265.5 38.5 L 266.1 38.5 L 266.7 38.5 L 267.4 38.5 L 268.0 38.5 L 268.6 38.5 L 269.3 38.5 L 269.9 38.5 L 270.5 38.5 L 271.2 38.5 L 271.8 38.5 L 272.4 38.5 L 273.1 38.5 L 273.7 38.5 L 274.3 38.5 L 275.0 38.5 L 275.6 38.5 L 276.2 38.5 L 276.9 38.5 L 277.5 38.5 L 278.1 38.5 L 278.8 38.5 L 279.4 38.5 L 280.0 38.5 L 280.7 38.5 L 281.3 38.5 L 281.9 38.5 L 282.6 38.5 L 283.2 38.5 L 283.8 38.5 L 284.5 38.5 L 285.1 38.5 L 285.7 38.5 L 286.4 38.5 L 287.0 38.5 L 287.6 38.5 L 288.3 38.5 L 288.9 38.5 L 289.5 38.5 L 290.2 38.5 L 290.8 38.5 L 291.4 38.5 L 292.1 38.5 L 292.7 38.5 L 293.3 38.5 L 294.0 38.5 L 294.6 38.5 L 295.2 38.5 L 295.9 38.5 L 296.5 38.5 L 297.1 38.5 L 297.8 38.5 L 298.4 38.5 L 299.0 38.5 L 299.7 38.5 L 300.3 38.5 L 300.9 38.5 L 301.6 38.5 L 302.2 38.5 L 302.8 38.5 L 303.5 38.5 L 304.1 38.5 L 304.7 38.5 L 305.4 38.5 L 306.0 38.5 L 306.6 38.5 L 307.3 38.5 L 307.9 38.5 L 308.5 38.5 L 309.2 38.5 L 309.8 38.5 L 310.4 38.5 L 311.1 38.5 L 311.7 38.5 L 312.3 38.5 L 313.0 38.5 L 313.6 38.5 L 314.2 38.5 L 314.9 38.5 L 315.5 38.5 L 316.1 38.5 L 316.8 38.5 L 317.4 38.5 L 318.0 38.5 L 318.7 38.5 L 319.3 38.5 L 319.9 38.5 L 320.6 38.5 L 321.2 38.5 L 321.8 38.5 L 322.5 38.5 L 323.1 38.5 L 323.7 38.5 L 324.4 38.5 L 325.0 38.5 L 325.6 38.5 L 326.3 38.5 L 326.9 38.5 L 327.5 38.5 L 328.2 38.5 L 328.8 38.5 L 329.4 38.5 L 330.1 38.5 L 330.7 38.5 L 331.3 38.5 L 332.0 38.5 L 332.6 38.5 L 333.2 38.5 L 333.9 38.5 L 334.5 38.5 L 335.1 38.5 L 335.8 38.5 L 336.4 38.5 L 337.0 38.5 L 337.7 38.5 L 338.3 38.5 L 338.9 38.5 L 339.6 38.5 L 340.2 38.5 L 340.8 38.5 L 341.5 38.5 L 342.1 38.5 L 342.7 38.5 L 343.4 38.5 L 344.0 38.5 L 344.6 38.5 L 345.3 38.5 L 345.9 38.5 L 346.5 38.5 L 347.2 38.5 L 347.8 38.5 L 348.4 38.5 L 349.1 38.5 L 349.7 38.5 L 350.3 38.5 L 351.0 38.5 L 351.6 38.5 L 352.2 38.5 L 352.9 38.5 L 353.5 38.5 L 354.1 38.5 L 354.8 38.5 L 355.4 38.5 L 356.0 38.5 L 356.7 38.5 L 357.3 38.5 L 357.9 38.5 L 358.6 38.5 L 359.2 38.5 L 359.8 38.5 L 360.5 38.5 L 361.1 38.5 L 361.7 38.5 L 362.4 38.5 L 363.0 38.5 L 363.6 38.5 L 364.3 38.5 L 364.9 38.5 L 365.5 38.5 L 366.2 38.5 L 366.8 38.5 L 367.4 38.5 L 368.1 38.5 L 368.7 38.5 L 369.3 38.5 L 370.0 38.5 L 370.6 38.5 L 371.2 38.5 L 371.9 38.5 L 372.5 38.5 L 373.1 38.5 L 373.8 38.5 L 374.4 38.5 L 375.0 38.5 L 375.7 38.5 L 376.3 38.5 L 376.9 38.5 L 377.6 38.5 L 378.2 38.5 L 378.8 38.5 L 379.5 38.5 L 380.1 38.5 L 380.7 38.5 L 381.4 38.5 L 382.0 38.5 L 382.6 38.5 L 383.3 38.5 L 383.9 38.5 L 384.5 38.5 L 385.2 38.5 L 385.8 38.5 L 386.4 38.5 L 387.1 38.5 L 387.7 38.5 L 388.3 38.5 L 389.0 38.5 L 389.6 38.5 L 390.2 38.5 L 390.9 38.5 L 391.5 38.5 L 392.1 38.5 L 392.8 38.5 L 393.4 38.5 L 394.0 38.5 L 394.7 38.5 L 395.3 38.5 L 395.9 38.5 L 396.6 38.5 L 397.2 38.5 L 397.8 38.5 L 398.5 38.5 L 399.1 38.5 L 399.7 38.5 L 400.4 38.5 L 401.0 38.5 L 401.6 38.5 L 402.3 38.5 L 402.9 38.5 L 403.5 38.5 L 404.2 38.5 L 404.8 38.5 L 405.4 38.5 L 406.1 38.5 L 406.7 38.5 L 407.3 38.5 L 408.0 38.5 L 408.6 38.5 L 409.2 38.5 L 409.9 38.5 L 410.5 38.5 L 411.1 38.5 L 411.8 38.5 L 412.4 38.5 L 413.0 38.5 L 413.7 38.5 L 414.3 38.5 L 414.9 38.5 L 415.6 38.5 L 416.2 38.5 L 416.8 38.5 L 417.5 38.5 L 418.1 38.5 L 418.7 38.5 L 419.4 38.5 L 420.0 38.5"/>
    <path stroke-width="1" stroke-dasharray="5 4" d="M 40.0 175.5 L 40.6 175.5 L 41.3 175.5 L 41.9 175.5 L 42.5 175.5 L 43.2 175.5 L 43.8 175.5 L 44.4 175.5 L 45.1 175.5 L 45.7 175.5 L 46.3 175.5 L 47.0 175.5 L 47.6 175.5 L 48.2 175.5 L 48.9 175.5 L 49.5 175.5 L 50.1 175.5 L 50.8 175.5 L 51.4 175.5 L 52.0 175.5 L 52.7 175.5 L 53.3 175.5 L 53.9 175.5 L 54.6 175.5 L 55.2 175.5 L 55.8 175.5 L 56.5 175.5 L 57.1 175.5 L 57.7 175.5 L 58.4 175.5 L 59.0 175.5 L 59.6 175.5 L 60.3 175.5 L 60.9 175.5 L 61.5 175.5 L 62.2 175.5 L 62.8 175.5 L 63.4 175.5 L 64.1 175.5 L 64.7 175.5 L 65.3 175.5 L 66.0 175.5 L 66.6 175.5 L 67.2 175.5 L 67.9 175.5 L 68.5 175.5 L 69.1 175.5 L 69.8 175.5 L 70.4 175.5 L 71.0 175.5 L 71.7 175.5 L 72.3 175.5 L 72.9 175.5 L 73.6 175.5 L 74.2 175.5 L 74.8 175.5 L 75.5 175.5 L 76.1 175.5 L 76.7 175.5 L 77.4 175.5 L 78.0 175.5 L 78.6 175.5 L 79.3 175.5 L 79.9 175.5 L 80.5 175.5 L 81.2 175.5 L 81.8 175.5 L 82.4 175.5 L 83.1 175.5 L 83.7 175.5 L 84.3 175.5 L 85.0 175.5 L 85.6 175.5 L 86.2 175.5 L 86.9 175.5 L 87.5 175.5 L 88.1 175.5 L 88.8 175.5 L 89.4 175.5 L 90.0 175.5 L 90.7 175.5 L 91.3 175.5 L 91.9 175.5 L 92.6 175.5 L 93.2 175.5 L 93.8 175.5 L 94.5 175.5 L 95.1 175.5 L 95.7 175.5 L 96.4 175.5 L 97.0 175.5 L 97.6 175.5 L 98.3 175.5 L 98.9 175.5 L 99.5 175.5 L 100.2 175.5 L 100.8 175.5 L 101.4 175.5 L 102.1 175.5 L 102.7 175.5 L 103.3 175.5 L 104.0 175.5 L 104.6 175.5 L 105.2 175.5 L 105.9 175.5 L 106.5 175.5 L 107.1 175.5 L 107.8 175.5 L 108.4 175.5 L 109.0 175.5 L 109.7 175.5 L 110.3 175.5 L 110.9 175.5 L 111.6 175.5 L 112.2 175.5 L 112.8 175.5 L 113.5 175.5 L 114.1 175.5 L 114.7 175.5 L 115.4 175.5 L 116.0 175.5 L 116.6 175.5 L 117.3 175.5 L 117.9 175.5 L 118.5 175.5 L 119.2 175.5 L 119.8 175.5 L 120.4 175.5 L 121.1 175.5 L 121.7 175.5 L 122.3 175.5 L 123.0 175.5 L 123.6 175.5 L 124.2 175.5 L 124.9 175.5 L 125.5 175.5 L 126.1 175.5 L 126.8 175.5 L 127.4 175.5 L 128.0 175.5 L 128.7 175.5 L 129.3 175.5 L 129.9 175.5 L 130.6 175.5 L 131.2 175.5 L 131.8 175.5 L 132.5 175.5 L 133.1 175.5 L 133.7 175.5 L 134.4 175.5 L 135.0 175.5 L 135.6 175.5 L 136.3 175.5 L 136.9 175.5 L 137.5 175.5 L 138.2 175.5 L 138.8 175.5 L 139.4 175.5 L 140.1 175.5 L 140.7 175.5 L 141.3 175.5 L 142.0 175.5 L 142.6 175.5 L 143.2 175.5 L 143.9 175.5 L 144.5 175.5 L 145.1 175.5 L 145.8 175.5 L 146.4 175.5 L 147.0 175.5 L 147.7 175.5 L 148.3 175.5 L 148.9 175.5 L 149.6 175.5 L 150.2 175.5 L 150.8 175.5 L 151.5 175.5 L 152.1 175.5 L 152.7 175.5 L 153.4 175.5 L 154.0 175.5 L 154.6 175.5 L 155.3 175.5 L 155.9 175.5 L 156.5 175.5 L 157.2 175.5 L 157.8 175.5 L 158.4 175.5 L 159.1 175.5 L 159.7 175.5 L 160.3 175.5 L 161.0 175.5 L 161.6 175.5 L 162.2 175.5 L 162.9 175.5 L 163.5 175.5 L 164.1 175.5 L 164.8 175.5 L 165.4 175.5 L 166.0 175.5 L 166.7 175.5 L 167.3 175.5 L 167.9 175.5 L 168.6 175.5 L 169.2 175.5 L 169.8 175.5 L 170.5 175.5 L 171.1 175.5 L 171.7 175.5 L 172.4 175.5 L 173.0 175.5 L 173.6 175.5 L 174.3 175.5 L 174.9 175.5 L 175.5 175.5 L 176.2 175.5 L 176.8 175.5 L 177.4 175.5 L 178.1 175.5 L 178.7 175.5 L 179.3 175.5 L 180.0 175.5 L 180.6 175.5 L 181.2 175.5 L 181.9 175.5 L 182.5 175.5 L 183.1 175.5 L 183.8 175.5 L 184.4 175.5 L 185.0 175.5 L 185.7 175.5 L 186.3 175.5 L 186.9 175.5 L 187.6 175.5 L 188.2 175.5 L 188.8 175.5 L 189.5 175.5 L 190.1 175.5 L 190.7 175.5 L 191.4 175.5 L 192.0 175.5 L 192.6 175.5 L 193.3 175.5 L 193.9 175.5 L 194.5 175.5 L 195.2 175.5 L 195.8 175.5 L 196.4 175.5 L 197.1 175.5 L 197.7 175.5 L 198.3 175.5 L 199.0 175.5 L 199.6 175.5 L 200.2 175.5 L 200.9 175.5 L 201.5 175.5 L 202.1 175.5 L 202.8 175.5 L 203.4 175.5 L 204.0 175.5 L 204.7 175.5 L 205.3 175.5 L 205.9 175.5 L 206.6 175.5 L 207.2 175.5 L 207.8 175.5 L 208.5 175.5 L 209.1 175.5 L 209.7 175.5 L 210.4 175.5 L 211.0 175.5 L 211.6 175.5 L 212.3 175.5 L 212.9 175.5 L 213.5 175.5 L 214.2 175.5 L 214.8 175.5 L 215.4 175.5 L 216.1 175.5 L 216.7 175.5 L 217.3 175.5 L 218.0 175.5 L 218.6 175.5 L 219.2 175.5 L 219.9 175.5 L 220.5 175.5 L 221.1 175.5 L 221.8 175.5 L 222.4 175.5 L 223.0 175.5 L 223.7 175.5 L 224.3 175.5 L 224.9 175.5 L 225.6 175.5 L 226.2 175.5 L 226.8 175.5 L 227.5 175.5 L 228.1 175.5 L 228.7 175.5 L 229.4 175.5 L 230.0 175.5 L 230.6 175.5 L 231.3 175.5 L 231.9 175.5 L 232.5 175.5 L 233.2 175.5 L 233.8 175.5 L 234.4 175.5 L 235.1 175.5 L 235.7 175.5 L 236.3 175.5 L 237.0 175.5 L 237.6 175.5 L 238.2 175.5 L 238.9 175.5 L 239.5 175.5 L 240.1 175.5 L 240.8 175.5 L 241.4 175.5 L 242.0 175.5 L 242.7 175.5 L 243.3 175.5 L 243.9 175.5 L 244.6 175.5 L 245.2 175.5 L 245.8 175.5 L 246.5 175.5 L 247.1 175.5 L 247.7 175.5 L 248.4 175.5 L 249.0 175.5 L 249.6 175.5 L 250.3 175.5 L 250.9 175.5 L 251.5 175.5 L 252.2 175.5 L 252.8 175.5 L 253.4 175.5 L 254.1 175.5 L 254.7 175.5 L 255.3 175.5 L 256.0 175.5 L 256.6 175.5 L 257.2 175.5 L 257.9 175.5 L 258.5 175.5 L 259.1 175.5 L 259.8 175.5 L 260.4 175.5 L 261.0 175.5 L 261.7 175.5 L 262.3 175.5 L 262.9 175.5 L 263.6 175.5 L 264.2 175.5 L 264.8 175.5 L 265.5 175.5 L 266.1 175.5 L 266.7 175.5 L 267.4 175.5 L 268.0 175.5 L 268.6 175.5 L 269.3 175.5 L 269.9 175.5 L 270.5 175.5 L 271.2 175.5 L 271.8 175.5 L 272.4 175.5 L 273.1 175.5 L 273.7 175.5 L 274.3 175.5 L 275.0 175.5 L 275.6 175.5 L 276.2 175.5 L 276.9 175.5 L 277.5 175.5 L 278.1 175.5 L 278.8 175.5 L 279.4 175.5 L 280.0 175.5 L 280.7 175.5 L 281.3 175.5 L 281.9 175.5 L 282.6 175.5 L 283.2 175.5 L 283.8 175.5 L 284.5 175.5 L 285.1 175.5 L 285.7 175.5 L 286.4 175.5 L 287.0 175.5 L 287.6 175.5 L 288.3 175.5 L 288.9 175.5 L 289.5 175.5 L 290.2 175.5 L 290.8 175.5 L 291.4 175.5 L 292.1 175.5 L 292.7 175.5 L 293.3 175.5 L 294.0 175.5 L 294.6 175.5 L 295.2 175.5 L 295.9 175.5 L 296.5 175.5 L 297.1 175.5 L 297.8 175.5 L 298.4 175.5 L 299.0 175.5 L 299.7 175.5 L 300.3 175.5 L 300.9 175.5 L 301.6 175.5 L 302.2 175.5 L 302.8 175.5 L 303.5 175.5 L 304.1 175.5 L 304.7 175.5 L 305.4 175.5 L 306.0 175.5 L 306.6 175.5 L 307.3 175.5 L 307.9 175.5 L 308.5 175.5 L 309.2 175.5 L 309.8 175.5 L 310.4 175.5 L 311.1 175.5 L 311.7 175.5 L 312.3 175.5 L 313.0 175.5 L 313.6 175.5 L 314.2 175.5 L 314.9 175.5 L 315.5 175.5 L 316.1 175.5 L 316.8 175.5 L 317.4 175.5 L 318.0 175.5 L 318.7 175.5 L 319.3 175.5 L 319.9 175.5 L 320.6 175.5 L 321.2 175.5 L 321.8 175.5 L 322.5 175.5 L 323.1 175.5 L 323.7 175.5 L 324.4 175.5 L 325.0 175.5 L 325.6 175.5 L 326.3 175.5 L 326.9 175.5 L 327.5 175.5 L 328.2 175.5 L 328.8 175.5 L 329.4 175.5 L 330.1 175.5 L 330.7 175.5 L 331.3 175.5 L 332.0 175.5 L 332.6 175.5 L 333.2 175.5 L 333.9 175.5 L 334.5 175.5 L 335.1 175.5 L 335.8 175.5 L 336.4 175.5 L 337.0 175.5 L 337.7 175.5 L 338.3 175.5 L 338.9 175.5 L 339.6 175.5 L 340.2 175.5 L 340.8 175.5 L 341.5 175.5 L 342.1 175.5 L 342.7 175.5 L 343.4 175.5 L 344.0 175.5 L 344.6 175.5 L 345.3 175.5 L 345.9 175.5 L 346.5 175.5 L 347.2 175.5 L 347.8 175.5 L 348.4 175.5 L 349.1 175.5 L 349.7 175.5 L 350.3 175.5 L 351.0 175.5 L 351.6 175.5 L 352.2 175.5 L 352.9 175.5 L 353.5 175.5 L 354.1 175.5 L 354.8 175.5 L 355.4 175.5 L 356.0 175.5 L 356.7 175.5 L 357.3 175.5 L 357.9 175.5 L 358.6 175.5 L 359.2 175.5 L 359.8 175.5 L 360.5 175.5 L 361.1 175.5 L 361.7 175.5 L 362.4 175.5 L 363.0 175.5 L 363.6 175.5 L 364.3 175.5 L 364.9 175.5 L 365.5 175.5 L 366.2 175.5 L 366.8 175.5 L 367.4 175.5 L 368.1 175.5 L 368.7 175.5 L 369.3 175.5 L 370.0 175.5 L 370.6 175.5 L 371.2 175.5 L 371.9 175.5 L 372.5 175.5 L 373.1 175.5 L 373.8 175.5 L 374.4 175.5 L 375.0 175.5 L 375.7 175.5 L 376.3 175.5 L 376.9 175.5 L 377.6 175.5 L 378.2 175.5 L 378.8 175.5 L 379.5 175.5 L 380.1 175.5 L 380.7 175.5 L 381.4 175.5 L 382.0 175.5 L 382.6 175.5 L 383.3 175.5 L 383.9 175.5 L 384.5 175.5 L 385.2 175.5 L 385.8 175.5 L 386.4 175.5 L 387.1 175.5 L 387.7 175.5 L 388.3 175.5 L 389.0 175.5 L 389.6 175.5 L 390.2 175.5 L 390.9 175.5 L 391.5 175.5 L 392.1 175.5 L 392.8 175.5 L 393.4 175.5 L 394.0 175.5 L 394.7 175.5 L 395.3 175.5 L 395.9 175.5 L 396.6 175.5 L 397.2 175.5 L 397.8 175.5 L 398.5 175.5 L 399.1 175.5 L 399.7 175.5 L 400.4 175.5 L 401.0 175.5 L 401.6 175.5 L 402.3 175.5 L 402.9 175.5 L 403.5 175.5 L 404.2 175.5 L 404.8 175.5 L 405.4 175.5 L 406.1 175.5 L 406.7 175.5 L 407.3 175.5 L 408.0 175.5 L 408.6 175.5 L 409.2 175.5 L 409.9 175.5 L 410.5 175.5 L 411.1 175.5 L 411.8 175.5 L 412.4 175.5 L 413.0 175.5 L 413.7 175.5 L 414.3 175.5 L 414.9 175.5 L 415.6 175.5 L 416.2 175.5 L 416.8 175.5 L 417.5 175.5 L 418.1 175.5 L 418.7 175.5 L 419.4 175.5 L 420.0 175.5"/>
    <path stroke-width="2.2" d="M 40.0 65.9 L 40.6 64.7 L 41.3 63.5 L 41.9 62.3 L 42.5 61.1 L 43.2 60.0 L 43.8 58.9 L 44.4 57.8 L 45.1 56.7 L 45.7 55.7 L 46.3 54.7 L 47.0 53.7 L 47.6 52.7 L 48.2 51.8 L 48.9 50.9 L 49.5 50.0 L 50.1 49.2 L 50.8 48.3 L 51.4 47.6 L 52.0 46.8 L 52.7 46.1 L 53.3 45.4 L 53.9 44.7 L 54.6 44.1 L 55.2 43.5 L 55.8 42.9 L 56.5 42.4 L 57.1 41.9 L 57.7 41.4 L 58.4 41.0 L 59.0 40.6 L 59.6 40.3 L 60.3 39.9 L 60.9 39.6 L 61.5 39.4 L 62.2 39.2 L 62.8 39.0 L 63.4 38.8 L 64.1 38.7 L 64.7 38.6 L 65.3 38.6 L 66.0 38.5 L 66.6 38.6 L 67.2 38.6 L 67.9 38.7 L 68.5 38.8 L 69.1 39.0 L 69.8 39.2 L 70.4 39.4 L 71.0 39.7 L 71.7 40.0 L 72.3 40.3 L 72.9 40.7 L 73.6 41.1 L 74.2 41.5 L 74.8 42.0 L 75.5 42.5 L 76.1 43.0 L 76.7 43.6 L 77.4 44.2 L 78.0 44.8 L 78.6 45.5 L 79.3 46.2 L 79.9 46.9 L 80.5 47.7 L 81.2 48.5 L 81.8 49.3 L 82.4 50.2 L 83.1 51.0 L 83.7 52.0 L 84.3 52.9 L 85.0 53.9 L 85.6 54.8 L 86.2 55.9 L 86.9 56.9 L 87.5 58.0 L 88.1 59.1 L 88.8 60.2 L 89.4 61.3 L 90.0 62.5 L 90.7 63.7 L 91.3 64.9 L 91.9 66.1 L 92.6 67.4 L 93.2 68.7 L 93.8 70.0 L 94.5 71.3 L 95.1 72.6 L 95.7 74.0 L 96.4 75.3 L 97.0 76.7 L 97.6 78.1 L 98.3 79.5 L 98.9 81.0 L 99.5 82.4 L 100.2 83.9 L 100.8 85.3 L 101.4 86.8 L 102.1 88.3 L 102.7 89.8 L 103.3 91.3 L 104.0 92.8 L 104.6 94.3 L 105.2 95.9 L 105.9 97.4 L 106.5 98.9 L 107.1 100.5 L 107.8 102.0 L 108.4 103.6 L 109.0 105.1 L 109.7 106.7 L 110.3 108.2 L 110.9 109.8 L 111.6 111.3 L 112.2 112.9 L 112.8 114.4 L 113.5 116.0 L 114.1 117.5 L 114.7 119.0 L 115.4 120.6 L 116.0 122.1 L 116.6 123.6 L 117.3 125.1 L 117.9 126.6 L 118.5 128.1 L 119.2 129.5 L 119.8 131.0 L 120.4 132.4 L 121.1 133.9 L 121.7 135.3 L 122.3 136.7 L 123.0 138.1 L 123.6 139.5 L 124.2 140.8 L 124.9 142.2 L 125.5 143.5 L 126.1 144.8 L 126.8 146.1 L 127.4 147.3 L 128.0 148.6 L 128.7 149.8 L 129.3 151.0 L 129.9 152.2 L 130.6 153.3 L 131.2 154.5 L 131.8 155.6 L 132.5 156.6 L 133.1 157.7 L 133.7 158.7 L 134.4 159.7 L 135.0 160.7 L 135.6 161.7 L 136.3 162.6 L 136.9 163.5 L 137.5 164.3 L 138.2 165.2 L 138.8 166.0 L 139.4 166.7 L 140.1 167.5 L 140.7 168.2 L 141.3 168.9 L 142.0 169.5 L 142.6 170.1 L 143.2 170.7 L 143.9 171.3 L 144.5 171.8 L 145.1 172.3 L 145.8 172.7 L 146.4 173.1 L 147.0 173.5 L 147.7 173.9 L 148.3 174.2 L 148.9 174.5 L 149.6 174.7 L 150.2 174.9 L 150.8 175.1 L 151.5 175.2 L 152.1 175.4 L 152.7 175.4 L 153.4 175.5 L 154.0 175.5 L 154.6 175.4 L 155.3 175.4 L 155.9 175.2 L 156.5 175.1 L 157.2 174.9 L 157.8 174.7 L 158.4 174.5 L 159.1 174.2 L 159.7 173.9 L 160.3 173.5 L 161.0 173.2 L 161.6 172.7 L 162.2 172.3 L 162.9 171.8 L 163.5 171.3 L 164.1 170.7 L 164.8 170.2 L 165.4 169.5 L 166.0 168.9 L 166.7 168.2 L 167.3 167.5 L 167.9 166.8 L 168.6 166.0 L 169.2 165.2 L 169.8 164.3 L 170.5 163.5 L 171.1 162.6 L 171.7 161.7 L 172.4 160.7 L 173.0 159.8 L 173.6 158.7 L 174.3 157.7 L 174.9 156.7 L 175.5 155.6 L 176.2 154.5 L 176.8 153.3 L 177.4 152.2 L 178.1 151.0 L 178.7 149.8 L 179.3 148.6 L 180.0 147.4 L 180.6 146.1 L 181.2 144.8 L 181.9 143.5 L 182.5 142.2 L 183.1 140.8 L 183.8 139.5 L 184.4 138.1 L 185.0 136.7 L 185.7 135.3 L 186.3 133.9 L 186.9 132.5 L 187.6 131.0 L 188.2 129.6 L 188.8 128.1 L 189.5 126.6 L 190.1 125.1 L 190.7 123.6 L 191.4 122.1 L 192.0 120.6 L 192.6 119.1 L 193.3 117.5 L 193.9 116.0 L 194.5 114.4 L 195.2 112.9 L 195.8 111.4 L 196.4 109.8 L 197.1 108.3 L 197.7 106.7 L 198.3 105.2 L 199.0 103.6 L 199.6 102.1 L 200.2 100.5 L 200.9 99.0 L 201.5 97.4 L 202.1 95.9 L 202.8 94.4 L 203.4 92.8 L 204.0 91.3 L 204.7 89.8 L 205.3 88.3 L 205.9 86.8 L 206.6 85.4 L 207.2 83.9 L 207.8 82.4 L 208.5 81.0 L 209.1 79.6 L 209.7 78.2 L 210.4 76.8 L 211.0 75.4 L 211.6 74.0 L 212.3 72.6 L 212.9 71.3 L 213.5 70.0 L 214.2 68.7 L 214.8 67.4 L 215.4 66.2 L 216.1 64.9 L 216.7 63.7 L 217.3 62.5 L 218.0 61.4 L 218.6 60.2 L 219.2 59.1 L 219.9 58.0 L 220.5 56.9 L 221.1 55.9 L 221.8 54.9 L 222.4 53.9 L 223.0 52.9 L 223.7 52.0 L 224.3 51.1 L 224.9 50.2 L 225.6 49.3 L 226.2 48.5 L 226.8 47.7 L 227.5 47.0 L 228.1 46.2 L 228.7 45.5 L 229.4 44.9 L 230.0 44.2 L 230.6 43.6 L 231.3 43.1 L 231.9 42.5 L 232.5 42.0 L 233.2 41.5 L 233.8 41.1 L 234.4 40.7 L 235.1 40.3 L 235.7 40.0 L 236.3 39.7 L 237.0 39.4 L 237.6 39.2 L 238.2 39.0 L 238.9 38.8 L 239.5 38.7 L 240.1 38.6 L 240.8 38.6 L 241.4 38.5 L 242.0 38.6 L 242.7 38.6 L 243.3 38.7 L 243.9 38.8 L 244.6 39.0 L 245.2 39.1 L 245.8 39.4 L 246.5 39.6 L 247.1 39.9 L 247.7 40.3 L 248.4 40.6 L 249.0 41.0 L 249.6 41.4 L 250.3 41.9 L 250.9 42.4 L 251.5 42.9 L 252.2 43.5 L 252.8 44.1 L 253.4 44.7 L 254.1 45.4 L 254.7 46.1 L 255.3 46.8 L 256.0 47.5 L 256.6 48.3 L 257.2 49.1 L 257.9 50.0 L 258.5 50.9 L 259.1 51.8 L 259.8 52.7 L 260.4 53.7 L 261.0 54.6 L 261.7 55.7 L 262.3 56.7 L 262.9 57.8 L 263.6 58.9 L 264.2 60.0 L 264.8 61.1 L 265.5 62.3 L 266.1 63.5 L 266.7 64.7 L 267.4 65.9 L 268.0 67.2 L 268.6 68.4 L 269.3 69.7 L 269.9 71.0 L 270.5 72.4 L 271.2 73.7 L 271.8 75.1 L 272.4 76.4 L 273.1 77.8 L 273.7 79.3 L 274.3 80.7 L 275.0 82.1 L 275.6 83.6 L 276.2 85.0 L 276.9 86.5 L 277.5 88.0 L 278.1 89.5 L 278.8 91.0 L 279.4 92.5 L 280.0 94.0 L 280.7 95.6 L 281.3 97.1 L 281.9 98.6 L 282.6 100.2 L 283.2 101.7 L 283.8 103.3 L 284.5 104.8 L 285.1 106.4 L 285.7 107.9 L 286.4 109.5 L 287.0 111.0 L 287.6 112.6 L 288.3 114.1 L 288.9 115.7 L 289.5 117.2 L 290.2 118.7 L 290.8 120.2 L 291.4 121.8 L 292.1 123.3 L 292.7 124.8 L 293.3 126.3 L 294.0 127.8 L 294.6 129.2 L 295.2 130.7 L 295.9 132.1 L 296.5 133.6 L 297.1 135.0 L 297.8 136.4 L 298.4 137.8 L 299.0 139.2 L 299.7 140.5 L 300.3 141.9 L 300.9 143.2 L 301.6 144.5 L 302.2 145.8 L 302.8 147.1 L 303.5 148.3 L 304.1 149.6 L 304.7 150.8 L 305.4 151.9 L 306.0 153.1 L 306.6 154.2 L 307.3 155.3 L 307.9 156.4 L 308.5 157.5 L 309.2 158.5 L 309.8 159.5 L 310.4 160.5 L 311.1 161.5 L 311.7 162.4 L 312.3 163.3 L 313.0 164.2 L 313.6 165.0 L 314.2 165.8 L 314.9 166.6 L 315.5 167.3 L 316.1 168.1 L 316.8 168.7 L 317.4 169.4 L 318.0 170.0 L 318.7 170.6 L 319.3 171.2 L 319.9 171.7 L 320.6 172.2 L 321.2 172.6 L 321.8 173.1 L 322.5 173.5 L 323.1 173.8 L 323.7 174.1 L 324.4 174.4 L 325.0 174.7 L 325.6 174.9 L 326.3 175.1 L 326.9 175.2 L 327.5 175.3 L 328.2 175.4 L 328.8 175.5 L 329.4 175.5 L 330.1 175.4 L 330.7 175.4 L 331.3 175.3 L 332.0 175.1 L 332.6 175.0 L 333.2 174.8 L 333.9 174.5 L 334.5 174.3 L 335.1 173.9 L 335.8 173.6 L 336.4 173.2 L 337.0 172.8 L 337.7 172.4 L 338.3 171.9 L 338.9 171.4 L 339.6 170.8 L 340.2 170.3 L 340.8 169.7 L 341.5 169.0 L 342.1 168.3 L 342.7 167.6 L 343.4 166.9 L 344.0 166.1 L 344.6 165.3 L 345.3 164.5 L 345.9 163.7 L 346.5 162.8 L 347.2 161.9 L 347.8 160.9 L 348.4 159.9 L 349.1 159.0 L 349.7 157.9 L 350.3 156.9 L 351.0 155.8 L 351.6 154.7 L 352.2 153.6 L 352.9 152.4 L 353.5 151.3 L 354.1 150.1 L 354.8 148.8 L 355.4 147.6 L 356.0 146.3 L 356.7 145.1 L 357.3 143.8 L 357.9 142.4 L 358.6 141.1 L 359.2 139.8 L 359.8 138.4 L 360.5 137.0 L 361.1 135.6 L 361.7 134.2 L 362.4 132.7 L 363.0 131.3 L 363.6 129.8 L 364.3 128.4 L 364.9 126.9 L 365.5 125.4 L 366.2 123.9 L 366.8 122.4 L 367.4 120.9 L 368.1 119.4 L 368.7 117.8 L 369.3 116.3 L 370.0 114.8 L 370.6 113.2 L 371.2 111.7 L 371.9 110.1 L 372.5 108.6 L 373.1 107.0 L 373.8 105.5 L 374.4 103.9 L 375.0 102.4 L 375.7 100.8 L 376.3 99.3 L 376.9 97.7 L 377.6 96.2 L 378.2 94.7 L 378.8 93.1 L 379.5 91.6 L 380.1 90.1 L 380.7 88.6 L 381.4 87.1 L 382.0 85.7 L 382.6 84.2 L 383.3 82.7 L 383.9 81.3 L 384.5 79.8 L 385.2 78.4 L 385.8 77.0 L 386.4 75.6 L 387.1 74.3 L 387.7 72.9 L 388.3 71.6 L 389.0 70.3 L 389.6 69.0 L 390.2 67.7 L 390.9 66.4 L 391.5 65.2 L 392.1 64.0 L 392.8 62.8 L 393.4 61.6 L 394.0 60.4 L 394.7 59.3 L 395.3 58.2 L 395.9 57.1 L 396.6 56.1 L 397.2 55.1 L 397.8 54.1 L 398.5 53.1 L 399.1 52.2 L 399.7 51.2 L 400.4 50.4 L 401.0 49.5 L 401.6 48.7 L 402.3 47.9 L 402.9 47.1 L 403.5 46.4 L 404.2 45.7 L 404.8 45.0 L 405.4 44.3 L 406.1 43.7 L 406.7 43.2 L 407.3 42.6 L 408.0 42.1 L 408.6 41.6 L 409.2 41.2 L 409.9 40.8 L 410.5 40.4 L 411.1 40.1 L 411.8 39.7 L 412.4 39.5 L 413.0 39.2 L 413.7 39.0 L 414.3 38.9 L 414.9 38.7 L 415.6 38.6 L 416.2 38.6 L 416.8 38.5 L 417.5 38.5 L 418.1 38.6 L 418.7 38.7 L 419.4 38.8 L 420.0 38.9"/>
    <line x1="215.6" y1="104.0" x2="215.6" y2="110.0" stroke-width="1"/>
    <line x1="391.1" y1="104.0" x2="391.1" y2="110.0" stroke-width="1"/>
    <line x1="37.0" y1="38.5" x2="43.0" y2="38.5" stroke-width="1"/>
    <line x1="37.0" y1="175.5" x2="43.0" y2="175.5" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="426" y="123.0" font-style="italic">t</text>
    <text x="46.0" y="24" font-style="italic">x</text>
    <text x="215.6" y="123.4" text-anchor="middle" font-size="11">T ≈ 1,57</text>
    <text x="391.1" y="123.4" text-anchor="middle" font-size="11">2T</text>
    <text x="34.4" y="42.6" text-anchor="end" font-size="11">A</text>
    <text x="34.4" y="179.6" text-anchor="end" font-size="11">−A</text>
    <text x="420.0" y="30.3" text-anchor="end" font-size="11">x = A</text>
    <text x="420.0" y="191.9" text-anchor="end" font-size="11">x = −A</text>
  </g>
</svg>
<figcaption>La legge del moto x(t) = 0,05 sin(4t + 0,64): il corpo oscilla per sempre fra −A e A (tratteggiate), con periodo T ≈ 1,57 s.</figcaption>
</figure>

### 4.2 Con l'attrito: oscillazioni smorzate

Se sul corpo agisce anche un attrito proporzionale alla velocità, $-h\,x'$ con $h > 0$, l'equazione diventa

$$
x'' + \frac{h}{m}\,x' + \frac{k}{m}\,x = 0.
$$

Quando l'attrito è piccolo ($h^2 < 4km$) si è nel caso $\Delta < 0$ con $\alpha = -\frac{h}{2m} < 0$: la soluzione è una sinusoide moltiplicata per $e^{\alpha t}$, che tende a zero. Il corpo oscilla con ampiezza sempre più piccola. Con un attrito grande ($\Delta \geq 0$) non oscilla affatto: torna alla posizione di riposo senza superarla più di una volta.

### Esempio svolto

**Testo.** Risolvere $y'' + 2y' + 5y = 0$ con $y(0) = 0$ e $y'(0) = 4$.

**Svolgimento.**

1. $\chi(\lambda) = \lambda^2 + 2\lambda + 5$, $\Delta = 4 - 20 = -16$, radici $-1 \pm 2i$: $\alpha = -1$, $\beta = 2$.
2. $y = e^{-x}\big(c_1\cos 2x + c_2\sin 2x\big)$.
3. $y(0) = c_1 = 0$, quindi $y = c_2\,e^{-x}\sin 2x$.
4. $y' = c_2\,e^{-x}\big(2\cos 2x - \sin 2x\big)$, $y'(0) = 2c_2 = 4$, $c_2 = 2$.

**Risultato.** $y(x) = 2\,e^{-x}\sin(2x)$ su $\mathbb{R}$.

<figure>
<svg viewBox="0 0 440 230" width="440" role="img" aria-label="Oscillazione smorzata y = 2e^(−x) sin 2x fra le curve ±2e^(−x)" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22" y1="134.4" x2="432" y2="134.4" stroke-width="1"/>
    <line x1="61.5" y1="222" x2="61.5" y2="14" stroke-width="1"/>
    <path stroke-width="1" d="M 426 130.4 L 432 134.4 L 426 138.4"/>
    <path stroke-width="1" d="M 57.5 20 L 61.5 14 L 65.5 20"/>
    <path stroke-width="1" stroke-dasharray="5 4" d="M 91.3 16.2 L 91.9 17.2 L 92.6 18.3 L 93.2 19.3 L 93.8 20.3 L 94.5 21.3 L 95.1 22.3 L 95.7 23.3 L 96.4 24.3 L 97.0 25.2 L 97.6 26.2 L 98.3 27.1 L 98.9 28.1 L 99.5 29.0 L 100.2 30.0 L 100.8 30.9 L 101.4 31.8 L 102.1 32.7 L 102.7 33.6 L 103.3 34.5 L 104.0 35.3 L 104.6 36.2 L 105.2 37.1 L 105.9 37.9 L 106.5 38.8 L 107.1 39.6 L 107.8 40.5 L 108.4 41.3 L 109.0 42.1 L 109.7 42.9 L 110.3 43.7 L 110.9 44.5 L 111.6 45.3 L 112.2 46.1 L 112.8 46.9 L 113.5 47.6 L 114.1 48.4 L 114.7 49.2 L 115.4 49.9 L 116.0 50.6 L 116.6 51.4 L 117.3 52.1 L 117.9 52.8 L 118.5 53.6 L 119.2 54.3 L 119.8 55.0 L 120.4 55.7 L 121.1 56.4 L 121.7 57.0 L 122.3 57.7 L 123.0 58.4 L 123.6 59.1 L 124.2 59.7 L 124.9 60.4 L 125.5 61.0 L 126.1 61.7 L 126.8 62.3 L 127.4 63.0 L 128.0 63.6 L 128.7 64.2 L 129.3 64.8 L 129.9 65.4 L 130.6 66.0 L 131.2 66.6 L 131.8 67.2 L 132.5 67.8 L 133.1 68.4 L 133.7 69.0 L 134.4 69.6 L 135.0 70.1 L 135.6 70.7 L 136.3 71.3 L 136.9 71.8 L 137.5 72.4 L 138.2 72.9 L 138.8 73.5 L 139.4 74.0 L 140.1 74.5 L 140.7 75.0 L 141.3 75.6 L 142.0 76.1 L 142.6 76.6 L 143.2 77.1 L 143.9 77.6 L 144.5 78.1 L 145.1 78.6 L 145.8 79.1 L 146.4 79.6 L 147.0 80.1 L 147.7 80.5 L 148.3 81.0 L 148.9 81.5 L 149.6 82.0 L 150.2 82.4 L 150.8 82.9 L 151.5 83.3 L 152.1 83.8 L 152.7 84.2 L 153.4 84.7 L 154.0 85.1 L 154.6 85.5 L 155.3 86.0 L 155.9 86.4 L 156.5 86.8 L 157.2 87.2 L 157.8 87.6 L 158.4 88.0 L 159.1 88.5 L 159.7 88.9 L 160.3 89.3 L 161.0 89.7 L 161.6 90.1 L 162.2 90.4 L 162.9 90.8 L 163.5 91.2 L 164.1 91.6 L 164.8 92.0 L 165.4 92.3 L 166.0 92.7 L 166.7 93.1 L 167.3 93.4 L 167.9 93.8 L 168.6 94.2 L 169.2 94.5 L 169.8 94.9 L 170.5 95.2 L 171.1 95.6 L 171.7 95.9 L 172.4 96.2 L 173.0 96.6 L 173.6 96.9 L 174.3 97.2 L 174.9 97.6 L 175.5 97.9 L 176.2 98.2 L 176.8 98.5 L 177.4 98.8 L 178.1 99.1 L 178.7 99.5 L 179.3 99.8 L 180.0 100.1 L 180.6 100.4 L 181.2 100.7 L 181.9 101.0 L 182.5 101.3 L 183.1 101.6 L 183.8 101.8 L 184.4 102.1 L 185.0 102.4 L 185.7 102.7 L 186.3 103.0 L 186.9 103.2 L 187.6 103.5 L 188.2 103.8 L 188.8 104.1 L 189.5 104.3 L 190.1 104.6 L 190.7 104.9 L 191.4 105.1 L 192.0 105.4 L 192.6 105.6 L 193.3 105.9 L 193.9 106.1 L 194.5 106.4 L 195.2 106.6 L 195.8 106.9 L 196.4 107.1 L 197.1 107.3 L 197.7 107.6 L 198.3 107.8 L 199.0 108.1 L 199.6 108.3 L 200.2 108.5 L 200.9 108.7 L 201.5 109.0 L 202.1 109.2 L 202.8 109.4 L 203.4 109.6 L 204.0 109.9 L 204.7 110.1 L 205.3 110.3 L 205.9 110.5 L 206.6 110.7 L 207.2 110.9 L 207.8 111.1 L 208.5 111.3 L 209.1 111.5 L 209.7 111.7 L 210.4 111.9 L 211.0 112.1 L 211.6 112.3 L 212.3 112.5 L 212.9 112.7 L 213.5 112.9 L 214.2 113.1 L 214.8 113.3 L 215.4 113.5 L 216.1 113.6 L 216.7 113.8 L 217.3 114.0 L 218.0 114.2 L 218.6 114.4 L 219.2 114.5 L 219.9 114.7 L 220.5 114.9 L 221.1 115.1 L 221.8 115.2 L 222.4 115.4 L 223.0 115.6 L 223.7 115.7 L 224.3 115.9 L 224.9 116.1 L 225.6 116.2 L 226.2 116.4 L 226.8 116.5 L 227.5 116.7 L 228.1 116.8 L 228.7 117.0 L 229.4 117.2 L 230.0 117.3 L 230.6 117.5 L 231.3 117.6 L 231.9 117.8 L 232.5 117.9 L 233.2 118.0 L 233.8 118.2 L 234.4 118.3 L 235.1 118.5 L 235.7 118.6 L 236.3 118.7 L 237.0 118.9 L 237.6 119.0 L 238.2 119.2 L 238.9 119.3 L 239.5 119.4 L 240.1 119.6 L 240.8 119.7 L 241.4 119.8 L 242.0 119.9 L 242.7 120.1 L 243.3 120.2 L 243.9 120.3 L 244.6 120.4 L 245.2 120.6 L 245.8 120.7 L 246.5 120.8 L 247.1 120.9 L 247.7 121.0 L 248.4 121.2 L 249.0 121.3 L 249.6 121.4 L 250.3 121.5 L 250.9 121.6 L 251.5 121.7 L 252.2 121.8 L 252.8 122.0 L 253.4 122.1 L 254.1 122.2 L 254.7 122.3 L 255.3 122.4 L 256.0 122.5 L 256.6 122.6 L 257.2 122.7 L 257.9 122.8 L 258.5 122.9 L 259.1 123.0 L 259.8 123.1 L 260.4 123.2 L 261.0 123.3 L 261.7 123.4 L 262.3 123.5 L 262.9 123.6 L 263.6 123.7 L 264.2 123.8 L 264.8 123.9 L 265.5 124.0 L 266.1 124.1 L 266.7 124.2 L 267.4 124.2 L 268.0 124.3 L 268.6 124.4 L 269.3 124.5 L 269.9 124.6 L 270.5 124.7 L 271.2 124.8 L 271.8 124.8 L 272.4 124.9 L 273.1 125.0 L 273.7 125.1 L 274.3 125.2 L 275.0 125.3 L 275.6 125.3 L 276.2 125.4 L 276.9 125.5 L 277.5 125.6 L 278.1 125.7 L 278.8 125.7 L 279.4 125.8 L 280.0 125.9 L 280.7 126.0 L 281.3 126.0 L 281.9 126.1 L 282.6 126.2 L 283.2 126.3 L 283.8 126.3 L 284.5 126.4 L 285.1 126.5 L 285.7 126.5 L 286.4 126.6 L 287.0 126.7 L 287.6 126.7 L 288.3 126.8 L 288.9 126.9 L 289.5 126.9 L 290.2 127.0 L 290.8 127.1 L 291.4 127.1 L 292.1 127.2 L 292.7 127.3 L 293.3 127.3 L 294.0 127.4 L 294.6 127.4 L 295.2 127.5 L 295.9 127.6 L 296.5 127.6 L 297.1 127.7 L 297.8 127.7 L 298.4 127.8 L 299.0 127.9 L 299.7 127.9 L 300.3 128.0 L 300.9 128.0 L 301.6 128.1 L 302.2 128.1 L 302.8 128.2 L 303.5 128.3 L 304.1 128.3 L 304.7 128.4 L 305.4 128.4 L 306.0 128.5 L 306.6 128.5 L 307.3 128.6 L 307.9 128.6 L 308.5 128.7 L 309.2 128.7 L 309.8 128.8 L 310.4 128.8 L 311.1 128.9 L 311.7 128.9 L 312.3 129.0 L 313.0 129.0 L 313.6 129.1 L 314.2 129.1 L 314.9 129.2 L 315.5 129.2 L 316.1 129.2 L 316.8 129.3 L 317.4 129.3 L 318.0 129.4 L 318.7 129.4 L 319.3 129.5 L 319.9 129.5 L 320.6 129.6 L 321.2 129.6 L 321.8 129.6 L 322.5 129.7 L 323.1 129.7 L 323.7 129.8 L 324.4 129.8 L 325.0 129.8 L 325.6 129.9 L 326.3 129.9 L 326.9 130.0 L 327.5 130.0 L 328.2 130.0 L 328.8 130.1 L 329.4 130.1 L 330.1 130.2 L 330.7 130.2 L 331.3 130.2 L 332.0 130.3 L 332.6 130.3 L 333.2 130.3 L 333.9 130.4 L 334.5 130.4 L 335.1 130.4 L 335.8 130.5 L 336.4 130.5 L 337.0 130.5 L 337.7 130.6 L 338.3 130.6 L 338.9 130.6 L 339.6 130.7 L 340.2 130.7 L 340.8 130.7 L 341.5 130.8 L 342.1 130.8 L 342.7 130.8 L 343.4 130.9 L 344.0 130.9 L 344.6 130.9 L 345.3 131.0 L 345.9 131.0 L 346.5 131.0 L 347.2 131.0 L 347.8 131.1 L 348.4 131.1 L 349.1 131.1 L 349.7 131.2 L 350.3 131.2 L 351.0 131.2 L 351.6 131.2 L 352.2 131.3 L 352.9 131.3 L 353.5 131.3 L 354.1 131.4 L 354.8 131.4 L 355.4 131.4 L 356.0 131.4 L 356.7 131.5 L 357.3 131.5 L 357.9 131.5 L 358.6 131.5 L 359.2 131.6 L 359.8 131.6 L 360.5 131.6 L 361.1 131.6 L 361.7 131.7 L 362.4 131.7 L 363.0 131.7 L 363.6 131.7 L 364.3 131.8 L 364.9 131.8 L 365.5 131.8 L 366.2 131.8 L 366.8 131.8 L 367.4 131.9 L 368.1 131.9 L 368.7 131.9 L 369.3 131.9 L 370.0 132.0 L 370.6 132.0 L 371.2 132.0 L 371.9 132.0 L 372.5 132.0 L 373.1 132.1 L 373.8 132.1 L 374.4 132.1 L 375.0 132.1 L 375.7 132.1 L 376.3 132.2 L 376.9 132.2 L 377.6 132.2 L 378.2 132.2 L 378.8 132.2 L 379.5 132.3 L 380.1 132.3 L 380.7 132.3 L 381.4 132.3 L 382.0 132.3 L 382.6 132.3 L 383.3 132.4 L 383.9 132.4 L 384.5 132.4 L 385.2 132.4 L 385.8 132.4 L 386.4 132.5 L 387.1 132.5 L 387.7 132.5 L 388.3 132.5 L 389.0 132.5 L 389.6 132.5 L 390.2 132.6 L 390.9 132.6 L 391.5 132.6 L 392.1 132.6 L 392.8 132.6 L 393.4 132.6 L 394.0 132.6 L 394.7 132.7 L 395.3 132.7 L 395.9 132.7 L 396.6 132.7 L 397.2 132.7 L 397.8 132.7 L 398.5 132.8 L 399.1 132.8 L 399.7 132.8 L 400.4 132.8 L 401.0 132.8 L 401.6 132.8 L 402.3 132.8 L 402.9 132.8 L 403.5 132.9 L 404.2 132.9 L 404.8 132.9 L 405.4 132.9 L 406.1 132.9 L 406.7 132.9 L 407.3 132.9 L 408.0 133.0 L 408.6 133.0 L 409.2 133.0 L 409.9 133.0 L 410.5 133.0 L 411.1 133.0 L 411.8 133.0 L 412.4 133.0 L 413.0 133.1 L 413.7 133.1 L 414.3 133.1 L 414.9 133.1 L 415.6 133.1 L 416.2 133.1 L 416.8 133.1 L 417.5 133.1 L 418.1 133.1 L 418.7 133.2 L 419.4 133.2 L 420.0 133.2"/>
    <path stroke-width="1" stroke-dasharray="5 4" d="M 125.5 207.7 L 126.1 207.1 L 126.8 206.4 L 127.4 205.8 L 128.0 205.2 L 128.7 204.6 L 129.3 203.9 L 129.9 203.3 L 130.6 202.7 L 131.2 202.1 L 131.8 201.5 L 132.5 200.9 L 133.1 200.3 L 133.7 199.8 L 134.4 199.2 L 135.0 198.6 L 135.6 198.1 L 136.3 197.5 L 136.9 196.9 L 137.5 196.4 L 138.2 195.8 L 138.8 195.3 L 139.4 194.8 L 140.1 194.2 L 140.7 193.7 L 141.3 193.2 L 142.0 192.7 L 142.6 192.2 L 143.2 191.7 L 143.9 191.1 L 144.5 190.7 L 145.1 190.2 L 145.8 189.7 L 146.4 189.2 L 147.0 188.7 L 147.7 188.2 L 148.3 187.7 L 148.9 187.3 L 149.6 186.8 L 150.2 186.4 L 150.8 185.9 L 151.5 185.4 L 152.1 185.0 L 152.7 184.5 L 153.4 184.1 L 154.0 183.7 L 154.6 183.2 L 155.3 182.8 L 155.9 182.4 L 156.5 182.0 L 157.2 181.5 L 157.8 181.1 L 158.4 180.7 L 159.1 180.3 L 159.7 179.9 L 160.3 179.5 L 161.0 179.1 L 161.6 178.7 L 162.2 178.3 L 162.9 177.9 L 163.5 177.6 L 164.1 177.2 L 164.8 176.8 L 165.4 176.4 L 166.0 176.1 L 166.7 175.7 L 167.3 175.3 L 167.9 175.0 L 168.6 174.6 L 169.2 174.3 L 169.8 173.9 L 170.5 173.6 L 171.1 173.2 L 171.7 172.9 L 172.4 172.5 L 173.0 172.2 L 173.6 171.9 L 174.3 171.5 L 174.9 171.2 L 175.5 170.9 L 176.2 170.6 L 176.8 170.2 L 177.4 169.9 L 178.1 169.6 L 178.7 169.3 L 179.3 169.0 L 180.0 168.7 L 180.6 168.4 L 181.2 168.1 L 181.9 167.8 L 182.5 167.5 L 183.1 167.2 L 183.8 166.9 L 184.4 166.6 L 185.0 166.4 L 185.7 166.1 L 186.3 165.8 L 186.9 165.5 L 187.6 165.2 L 188.2 165.0 L 188.8 164.7 L 189.5 164.4 L 190.1 164.2 L 190.7 163.9 L 191.4 163.6 L 192.0 163.4 L 192.6 163.1 L 193.3 162.9 L 193.9 162.6 L 194.5 162.4 L 195.2 162.1 L 195.8 161.9 L 196.4 161.7 L 197.1 161.4 L 197.7 161.2 L 198.3 160.9 L 199.0 160.7 L 199.6 160.5 L 200.2 160.2 L 200.9 160.0 L 201.5 159.8 L 202.1 159.6 L 202.8 159.3 L 203.4 159.1 L 204.0 158.9 L 204.7 158.7 L 205.3 158.5 L 205.9 158.3 L 206.6 158.1 L 207.2 157.8 L 207.8 157.6 L 208.5 157.4 L 209.1 157.2 L 209.7 157.0 L 210.4 156.8 L 211.0 156.6 L 211.6 156.4 L 212.3 156.2 L 212.9 156.1 L 213.5 155.9 L 214.2 155.7 L 214.8 155.5 L 215.4 155.3 L 216.1 155.1 L 216.7 154.9 L 217.3 154.8 L 218.0 154.6 L 218.6 154.4 L 219.2 154.2 L 219.9 154.0 L 220.5 153.9 L 221.1 153.7 L 221.8 153.5 L 222.4 153.4 L 223.0 153.2 L 223.7 153.0 L 224.3 152.9 L 224.9 152.7 L 225.6 152.5 L 226.2 152.4 L 226.8 152.2 L 227.5 152.1 L 228.1 151.9 L 228.7 151.8 L 229.4 151.6 L 230.0 151.5 L 230.6 151.3 L 231.3 151.2 L 231.9 151.0 L 232.5 150.9 L 233.2 150.7 L 233.8 150.6 L 234.4 150.4 L 235.1 150.3 L 235.7 150.2 L 236.3 150.0 L 237.0 149.9 L 237.6 149.7 L 238.2 149.6 L 238.9 149.5 L 239.5 149.3 L 240.1 149.2 L 240.8 149.1 L 241.4 148.9 L 242.0 148.8 L 242.7 148.7 L 243.3 148.6 L 243.9 148.4 L 244.6 148.3 L 245.2 148.2 L 245.8 148.1 L 246.5 148.0 L 247.1 147.8 L 247.7 147.7 L 248.4 147.6 L 249.0 147.5 L 249.6 147.4 L 250.3 147.3 L 250.9 147.1 L 251.5 147.0 L 252.2 146.9 L 252.8 146.8 L 253.4 146.7 L 254.1 146.6 L 254.7 146.5 L 255.3 146.4 L 256.0 146.3 L 256.6 146.2 L 257.2 146.1 L 257.9 146.0 L 258.5 145.9 L 259.1 145.8 L 259.8 145.7 L 260.4 145.6 L 261.0 145.5 L 261.7 145.4 L 262.3 145.3 L 262.9 145.2 L 263.6 145.1 L 264.2 145.0 L 264.8 144.9 L 265.5 144.8 L 266.1 144.7 L 266.7 144.6 L 267.4 144.5 L 268.0 144.4 L 268.6 144.3 L 269.3 144.3 L 269.9 144.2 L 270.5 144.1 L 271.2 144.0 L 271.8 143.9 L 272.4 143.8 L 273.1 143.7 L 273.7 143.7 L 274.3 143.6 L 275.0 143.5 L 275.6 143.4 L 276.2 143.3 L 276.9 143.3 L 277.5 143.2 L 278.1 143.1 L 278.8 143.0 L 279.4 143.0 L 280.0 142.9 L 280.7 142.8 L 281.3 142.7 L 281.9 142.7 L 282.6 142.6 L 283.2 142.5 L 283.8 142.4 L 284.5 142.4 L 285.1 142.3 L 285.7 142.2 L 286.4 142.2 L 287.0 142.1 L 287.6 142.0 L 288.3 142.0 L 288.9 141.9 L 289.5 141.8 L 290.2 141.8 L 290.8 141.7 L 291.4 141.6 L 292.1 141.6 L 292.7 141.5 L 293.3 141.4 L 294.0 141.4 L 294.6 141.3 L 295.2 141.3 L 295.9 141.2 L 296.5 141.1 L 297.1 141.1 L 297.8 141.0 L 298.4 141.0 L 299.0 140.9 L 299.7 140.8 L 300.3 140.8 L 300.9 140.7 L 301.6 140.7 L 302.2 140.6 L 302.8 140.6 L 303.5 140.5 L 304.1 140.5 L 304.7 140.4 L 305.4 140.3 L 306.0 140.3 L 306.6 140.2 L 307.3 140.2 L 307.9 140.1 L 308.5 140.1 L 309.2 140.0 L 309.8 140.0 L 310.4 139.9 L 311.1 139.9 L 311.7 139.8 L 312.3 139.8 L 313.0 139.7 L 313.6 139.7 L 314.2 139.7 L 314.9 139.6 L 315.5 139.6 L 316.1 139.5 L 316.8 139.5 L 317.4 139.4 L 318.0 139.4 L 318.7 139.3 L 319.3 139.3 L 319.9 139.3 L 320.6 139.2 L 321.2 139.2 L 321.8 139.1 L 322.5 139.1 L 323.1 139.0 L 323.7 139.0 L 324.4 139.0 L 325.0 138.9 L 325.6 138.9 L 326.3 138.8 L 326.9 138.8 L 327.5 138.8 L 328.2 138.7 L 328.8 138.7 L 329.4 138.6 L 330.1 138.6 L 330.7 138.6 L 331.3 138.5 L 332.0 138.5 L 332.6 138.5 L 333.2 138.4 L 333.9 138.4 L 334.5 138.4 L 335.1 138.3 L 335.8 138.3 L 336.4 138.3 L 337.0 138.2 L 337.7 138.2 L 338.3 138.2 L 338.9 138.1 L 339.6 138.1 L 340.2 138.1 L 340.8 138.0 L 341.5 138.0 L 342.1 138.0 L 342.7 137.9 L 343.4 137.9 L 344.0 137.9 L 344.6 137.8 L 345.3 137.8 L 345.9 137.8 L 346.5 137.7 L 347.2 137.7 L 347.8 137.7 L 348.4 137.7 L 349.1 137.6 L 349.7 137.6 L 350.3 137.6 L 351.0 137.5 L 351.6 137.5 L 352.2 137.5 L 352.9 137.5 L 353.5 137.4 L 354.1 137.4 L 354.8 137.4 L 355.4 137.4 L 356.0 137.3 L 356.7 137.3 L 357.3 137.3 L 357.9 137.2 L 358.6 137.2 L 359.2 137.2 L 359.8 137.2 L 360.5 137.1 L 361.1 137.1 L 361.7 137.1 L 362.4 137.1 L 363.0 137.1 L 363.6 137.0 L 364.3 137.0 L 364.9 137.0 L 365.5 137.0 L 366.2 136.9 L 366.8 136.9 L 367.4 136.9 L 368.1 136.9 L 368.7 136.8 L 369.3 136.8 L 370.0 136.8 L 370.6 136.8 L 371.2 136.8 L 371.9 136.7 L 372.5 136.7 L 373.1 136.7 L 373.8 136.7 L 374.4 136.7 L 375.0 136.6 L 375.7 136.6 L 376.3 136.6 L 376.9 136.6 L 377.6 136.6 L 378.2 136.5 L 378.8 136.5 L 379.5 136.5 L 380.1 136.5 L 380.7 136.5 L 381.4 136.4 L 382.0 136.4 L 382.6 136.4 L 383.3 136.4 L 383.9 136.4 L 384.5 136.4 L 385.2 136.3 L 385.8 136.3 L 386.4 136.3 L 387.1 136.3 L 387.7 136.3 L 388.3 136.3 L 389.0 136.2 L 389.6 136.2 L 390.2 136.2 L 390.9 136.2 L 391.5 136.2 L 392.1 136.2 L 392.8 136.1 L 393.4 136.1 L 394.0 136.1 L 394.7 136.1 L 395.3 136.1 L 395.9 136.1 L 396.6 136.1 L 397.2 136.0 L 397.8 136.0 L 398.5 136.0 L 399.1 136.0 L 399.7 136.0 L 400.4 136.0 L 401.0 136.0 L 401.6 135.9 L 402.3 135.9 L 402.9 135.9 L 403.5 135.9 L 404.2 135.9 L 404.8 135.9 L 405.4 135.9 L 406.1 135.8 L 406.7 135.8 L 407.3 135.8 L 408.0 135.8 L 408.6 135.8 L 409.2 135.8 L 409.9 135.8 L 410.5 135.8 L 411.1 135.7 L 411.8 135.7 L 412.4 135.7 L 413.0 135.7 L 413.7 135.7 L 414.3 135.7 L 414.9 135.7 L 415.6 135.7 L 416.2 135.7 L 416.8 135.6 L 417.5 135.6 L 418.1 135.6 L 418.7 135.6 L 419.4 135.6 L 420.0 135.6"/>
    <path stroke-width="2.2" d="M 40.0 270.8 L 40.6 266.1 L 41.3 261.5 L 41.9 256.8 L 42.5 252.2 L 43.2 247.6 L 43.8 243.1 L 44.4 238.6 L 45.1 234.1 L 45.7 229.7 L 46.3 225.3 L 47.0 220.9 L 47.6 216.6 L 48.2 212.4 L 48.9 208.1 L 49.5 204.0 L 50.1 199.9 L 50.8 195.8 L 51.4 191.8 L 52.0 187.8 L 52.7 183.8 L 53.3 180.0 L 53.9 176.1 L 54.6 172.3 L 55.2 168.6 L 55.8 164.9 L 56.5 161.3 L 57.1 157.7 L 57.7 154.2 L 58.4 150.8 L 59.0 147.4 L 59.6 144.0 L 60.3 140.7 L 60.9 137.5 L 61.5 134.3 L 62.2 131.1 L 62.8 128.1 L 63.4 125.0 L 64.1 122.1 L 64.7 119.2 L 65.3 116.3 L 66.0 113.5 L 66.6 110.8 L 67.2 108.1 L 67.9 105.5 L 68.5 102.9 L 69.1 100.4 L 69.8 98.0 L 70.4 95.6 L 71.0 93.2 L 71.7 90.9 L 72.3 88.7 L 72.9 86.5 L 73.6 84.4 L 74.2 82.4 L 74.8 80.4 L 75.5 78.4 L 76.1 76.6 L 76.7 74.7 L 77.4 72.9 L 78.0 71.2 L 78.6 69.6 L 79.3 67.9 L 79.9 66.4 L 80.5 64.9 L 81.2 63.4 L 81.8 62.0 L 82.4 60.7 L 83.1 59.4 L 83.7 58.1 L 84.3 57.0 L 85.0 55.8 L 85.6 54.7 L 86.2 53.7 L 86.9 52.7 L 87.5 51.8 L 88.1 50.9 L 88.8 50.0 L 89.4 49.2 L 90.0 48.5 L 90.7 47.8 L 91.3 47.1 L 91.9 46.5 L 92.6 45.9 L 93.2 45.4 L 93.8 44.9 L 94.5 44.5 L 95.1 44.1 L 95.7 43.7 L 96.4 43.4 L 97.0 43.1 L 97.6 42.9 L 98.3 42.7 L 98.9 42.6 L 99.5 42.4 L 100.2 42.4 L 100.8 42.3 L 101.4 42.3 L 102.1 42.3 L 102.7 42.4 L 103.3 42.5 L 104.0 42.6 L 104.6 42.8 L 105.2 43.0 L 105.9 43.2 L 106.5 43.5 L 107.1 43.8 L 107.8 44.1 L 108.4 44.5 L 109.0 44.9 L 109.7 45.3 L 110.3 45.7 L 110.9 46.2 L 111.6 46.7 L 112.2 47.2 L 112.8 47.7 L 113.5 48.3 L 114.1 48.9 L 114.7 49.5 L 115.4 50.1 L 116.0 50.8 L 116.6 51.4 L 117.3 52.1 L 117.9 52.8 L 118.5 53.6 L 119.2 54.3 L 119.8 55.1 L 120.4 55.9 L 121.1 56.7 L 121.7 57.5 L 122.3 58.3 L 123.0 59.2 L 123.6 60.0 L 124.2 60.9 L 124.9 61.8 L 125.5 62.7 L 126.1 63.6 L 126.8 64.6 L 127.4 65.5 L 128.0 66.4 L 128.7 67.4 L 129.3 68.4 L 129.9 69.3 L 130.6 70.3 L 131.2 71.3 L 131.8 72.3 L 132.5 73.3 L 133.1 74.3 L 133.7 75.3 L 134.4 76.4 L 135.0 77.4 L 135.6 78.4 L 136.3 79.4 L 136.9 80.5 L 137.5 81.5 L 138.2 82.6 L 138.8 83.6 L 139.4 84.6 L 140.1 85.7 L 140.7 86.7 L 141.3 87.8 L 142.0 88.8 L 142.6 89.9 L 143.2 90.9 L 143.9 91.9 L 144.5 93.0 L 145.1 94.0 L 145.8 95.1 L 146.4 96.1 L 147.0 97.1 L 147.7 98.1 L 148.3 99.2 L 148.9 100.2 L 149.6 101.2 L 150.2 102.2 L 150.8 103.2 L 151.5 104.2 L 152.1 105.2 L 152.7 106.2 L 153.4 107.2 L 154.0 108.1 L 154.6 109.1 L 155.3 110.1 L 155.9 111.0 L 156.5 112.0 L 157.2 112.9 L 157.8 113.8 L 158.4 114.7 L 159.1 115.6 L 159.7 116.5 L 160.3 117.4 L 161.0 118.3 L 161.6 119.2 L 162.2 120.1 L 162.9 120.9 L 163.5 121.8 L 164.1 122.6 L 164.8 123.4 L 165.4 124.2 L 166.0 125.0 L 166.7 125.8 L 167.3 126.6 L 167.9 127.4 L 168.6 128.2 L 169.2 128.9 L 169.8 129.7 L 170.5 130.4 L 171.1 131.1 L 171.7 131.8 L 172.4 132.5 L 173.0 133.2 L 173.6 133.9 L 174.3 134.5 L 174.9 135.2 L 175.5 135.8 L 176.2 136.4 L 176.8 137.0 L 177.4 137.6 L 178.1 138.2 L 178.7 138.8 L 179.3 139.4 L 180.0 139.9 L 180.6 140.5 L 181.2 141.0 L 181.9 141.5 L 182.5 142.0 L 183.1 142.5 L 183.8 143.0 L 184.4 143.5 L 185.0 144.0 L 185.7 144.4 L 186.3 144.8 L 186.9 145.3 L 187.6 145.7 L 188.2 146.1 L 188.8 146.5 L 189.5 146.8 L 190.1 147.2 L 190.7 147.6 L 191.4 147.9 L 192.0 148.2 L 192.6 148.6 L 193.3 148.9 L 193.9 149.2 L 194.5 149.5 L 195.2 149.7 L 195.8 150.0 L 196.4 150.3 L 197.1 150.5 L 197.7 150.8 L 198.3 151.0 L 199.0 151.2 L 199.6 151.4 L 200.2 151.6 L 200.9 151.8 L 201.5 151.9 L 202.1 152.1 L 202.8 152.3 L 203.4 152.4 L 204.0 152.5 L 204.7 152.7 L 205.3 152.8 L 205.9 152.9 L 206.6 153.0 L 207.2 153.1 L 207.8 153.2 L 208.5 153.2 L 209.1 153.3 L 209.7 153.4 L 210.4 153.4 L 211.0 153.4 L 211.6 153.5 L 212.3 153.5 L 212.9 153.5 L 213.5 153.5 L 214.2 153.5 L 214.8 153.5 L 215.4 153.5 L 216.1 153.5 L 216.7 153.4 L 217.3 153.4 L 218.0 153.4 L 218.6 153.3 L 219.2 153.3 L 219.9 153.2 L 220.5 153.1 L 221.1 153.1 L 221.8 153.0 L 222.4 152.9 L 223.0 152.8 L 223.7 152.7 L 224.3 152.6 L 224.9 152.5 L 225.6 152.4 L 226.2 152.3 L 226.8 152.1 L 227.5 152.0 L 228.1 151.9 L 228.7 151.7 L 229.4 151.6 L 230.0 151.5 L 230.6 151.3 L 231.3 151.2 L 231.9 151.0 L 232.5 150.8 L 233.2 150.7 L 233.8 150.5 L 234.4 150.3 L 235.1 150.2 L 235.7 150.0 L 236.3 149.8 L 237.0 149.6 L 237.6 149.4 L 238.2 149.2 L 238.9 149.1 L 239.5 148.9 L 240.1 148.7 L 240.8 148.5 L 241.4 148.3 L 242.0 148.1 L 242.7 147.9 L 243.3 147.7 L 243.9 147.5 L 244.6 147.2 L 245.2 147.0 L 245.8 146.8 L 246.5 146.6 L 247.1 146.4 L 247.7 146.2 L 248.4 146.0 L 249.0 145.8 L 249.6 145.5 L 250.3 145.3 L 250.9 145.1 L 251.5 144.9 L 252.2 144.7 L 252.8 144.5 L 253.4 144.2 L 254.1 144.0 L 254.7 143.8 L 255.3 143.6 L 256.0 143.4 L 256.6 143.2 L 257.2 142.9 L 257.9 142.7 L 258.5 142.5 L 259.1 142.3 L 259.8 142.1 L 260.4 141.9 L 261.0 141.7 L 261.7 141.5 L 262.3 141.2 L 262.9 141.0 L 263.6 140.8 L 264.2 140.6 L 264.8 140.4 L 265.5 140.2 L 266.1 140.0 L 266.7 139.8 L 267.4 139.6 L 268.0 139.4 L 268.6 139.2 L 269.3 139.0 L 269.9 138.8 L 270.5 138.6 L 271.2 138.4 L 271.8 138.2 L 272.4 138.1 L 273.1 137.9 L 273.7 137.7 L 274.3 137.5 L 275.0 137.3 L 275.6 137.1 L 276.2 137.0 L 276.9 136.8 L 277.5 136.6 L 278.1 136.5 L 278.8 136.3 L 279.4 136.1 L 280.0 136.0 L 280.7 135.8 L 281.3 135.6 L 281.9 135.5 L 282.6 135.3 L 283.2 135.2 L 283.8 135.0 L 284.5 134.9 L 285.1 134.7 L 285.7 134.6 L 286.4 134.5 L 287.0 134.3 L 287.6 134.2 L 288.3 134.1 L 288.9 133.9 L 289.5 133.8 L 290.2 133.7 L 290.8 133.6 L 291.4 133.4 L 292.1 133.3 L 292.7 133.2 L 293.3 133.1 L 294.0 133.0 L 294.6 132.9 L 295.2 132.8 L 295.9 132.7 L 296.5 132.6 L 297.1 132.5 L 297.8 132.4 L 298.4 132.3 L 299.0 132.2 L 299.7 132.1 L 300.3 132.0 L 300.9 131.9 L 301.6 131.9 L 302.2 131.8 L 302.8 131.7 L 303.5 131.6 L 304.1 131.6 L 304.7 131.5 L 305.4 131.4 L 306.0 131.4 L 306.6 131.3 L 307.3 131.2 L 307.9 131.2 L 308.5 131.1 L 309.2 131.1 L 309.8 131.0 L 310.4 131.0 L 311.1 130.9 L 311.7 130.9 L 312.3 130.8 L 313.0 130.8 L 313.6 130.8 L 314.2 130.7 L 314.9 130.7 L 315.5 130.7 L 316.1 130.6 L 316.8 130.6 L 317.4 130.6 L 318.0 130.5 L 318.7 130.5 L 319.3 130.5 L 319.9 130.5 L 320.6 130.5 L 321.2 130.5 L 321.8 130.4 L 322.5 130.4 L 323.1 130.4 L 323.7 130.4 L 324.4 130.4 L 325.0 130.4 L 325.6 130.4 L 326.3 130.4 L 326.9 130.4 L 327.5 130.4 L 328.2 130.4 L 328.8 130.4 L 329.4 130.4 L 330.1 130.4 L 330.7 130.4 L 331.3 130.4 L 332.0 130.5 L 332.6 130.5 L 333.2 130.5 L 333.9 130.5 L 334.5 130.5 L 335.1 130.5 L 335.8 130.6 L 336.4 130.6 L 337.0 130.6 L 337.7 130.6 L 338.3 130.6 L 338.9 130.7 L 339.6 130.7 L 340.2 130.7 L 340.8 130.7 L 341.5 130.8 L 342.1 130.8 L 342.7 130.8 L 343.4 130.9 L 344.0 130.9 L 344.6 130.9 L 345.3 131.0 L 345.9 131.0 L 346.5 131.0 L 347.2 131.1 L 347.8 131.1 L 348.4 131.1 L 349.1 131.2 L 349.7 131.2 L 350.3 131.3 L 351.0 131.3 L 351.6 131.3 L 352.2 131.4 L 352.9 131.4 L 353.5 131.5 L 354.1 131.5 L 354.8 131.5 L 355.4 131.6 L 356.0 131.6 L 356.7 131.7 L 357.3 131.7 L 357.9 131.8 L 358.6 131.8 L 359.2 131.8 L 359.8 131.9 L 360.5 131.9 L 361.1 132.0 L 361.7 132.0 L 362.4 132.1 L 363.0 132.1 L 363.6 132.2 L 364.3 132.2 L 364.9 132.2 L 365.5 132.3 L 366.2 132.3 L 366.8 132.4 L 367.4 132.4 L 368.1 132.5 L 368.7 132.5 L 369.3 132.6 L 370.0 132.6 L 370.6 132.7 L 371.2 132.7 L 371.9 132.7 L 372.5 132.8 L 373.1 132.8 L 373.8 132.9 L 374.4 132.9 L 375.0 133.0 L 375.7 133.0 L 376.3 133.0 L 376.9 133.1 L 377.6 133.1 L 378.2 133.2 L 378.8 133.2 L 379.5 133.3 L 380.1 133.3 L 380.7 133.3 L 381.4 133.4 L 382.0 133.4 L 382.6 133.5 L 383.3 133.5 L 383.9 133.5 L 384.5 133.6 L 385.2 133.6 L 385.8 133.7 L 386.4 133.7 L 387.1 133.7 L 387.7 133.8 L 388.3 133.8 L 389.0 133.8 L 389.6 133.9 L 390.2 133.9 L 390.9 134.0 L 391.5 134.0 L 392.1 134.0 L 392.8 134.1 L 393.4 134.1 L 394.0 134.1 L 394.7 134.2 L 395.3 134.2 L 395.9 134.2 L 396.6 134.2 L 397.2 134.3 L 397.8 134.3 L 398.5 134.3 L 399.1 134.4 L 399.7 134.4 L 400.4 134.4 L 401.0 134.5 L 401.6 134.5 L 402.3 134.5 L 402.9 134.5 L 403.5 134.6 L 404.2 134.6 L 404.8 134.6 L 405.4 134.6 L 406.1 134.7 L 406.7 134.7 L 407.3 134.7 L 408.0 134.7 L 408.6 134.7 L 409.2 134.8 L 409.9 134.8 L 410.5 134.8 L 411.1 134.8 L 411.8 134.8 L 412.4 134.9 L 413.0 134.9 L 413.7 134.9 L 414.3 134.9 L 414.9 134.9 L 415.6 134.9 L 416.2 135.0 L 416.8 135.0 L 417.5 135.0 L 418.1 135.0 L 418.7 135.0 L 419.4 135.0 L 420.0 135.0"/>
    <line x1="174.1" y1="131.4" x2="174.1" y2="137.4" stroke-width="1"/>
    <line x1="286.8" y1="131.4" x2="286.8" y2="137.4" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="426" y="150.4" font-style="italic">x</text>
    <text x="67.5" y="24" font-style="italic">y</text>
    <text x="165.5" y="82.5" text-anchor="start" font-size="11">y = 2e⁻ˣ</text>
    <text x="197.7" y="179.1" text-anchor="start" font-size="11">y = −2e⁻ˣ</text>
    <text x="174.1" y="152.3" text-anchor="middle" font-size="11">π/2</text>
    <text x="286.8" y="152.3" text-anchor="middle" font-size="11">π</text>
  </g>
</svg>
<figcaption>La soluzione y = 2e⁻ˣ sin 2x oscilla fra le due curve ±2e⁻ˣ (tratteggiate), che tendono a zero: è un'oscillazione smorzata. Si annulla in tutti i multipli di π/2.</figcaption>
</figure>

---

## 5. L'equazione completa

### 5.1 Struttura delle soluzioni

!!! tip "Teorema"
    Sia $y_0(x;\, c_1, c_2)$ l'integrale generale dell'omogenea associata e sia $y_p$ **una** soluzione particolare qualsiasi della completa $y'' + a\,y' + b\,y = g(x)$ su $I$. Allora l'integrale generale della completa è

    $$
    y(x) = y_0(x;\, c_1, c_2) + y_p(x), \qquad c_1, c_2 \in \mathbb{R}.
    $$

È la stessa struttura già vista per le [equazioni lineari del primo ordine](23-equazioni-lineari-del-primo-ordine.md#3-metodo-di-variazione-della-costante): **generale della completa = generale dell'omogenea + una particolare della completa**.

**Dimostrazione.** Due cose da verificare.

*Le funzioni $y_0 + y_p$ sono soluzioni.* Per ipotesi $y_0'' + a\,y_0' + b\,y_0 = 0$ e $y_p'' + a\,y_p' + b\,y_p = g(x)$. Allora

$$
(y_0 + y_p)'' + a\,(y_0 + y_p)' + b\,(y_0 + y_p) = \underbrace{\big(y_0'' + a\,y_0' + b\,y_0\big)}_{=\,0} + \underbrace{\big(y_p'' + a\,y_p' + b\,y_p\big)}_{=\,g(x)} = g(x).
$$

*Non ci sono altre soluzioni.* Sia $y$ una soluzione qualsiasi della completa: $y'' + a\,y' + b\,y = g(x)$ per ogni $x \in I$. Sottraendo l'equazione soddisfatta da $y_p$,

$$
(y - y_p)'' + a\,(y - y_p)' + b\,(y - y_p) = g(x) - g(x) = 0.
$$

Quindi $y - y_p$ risolve l'omogenea, e per il [teorema del paragrafo 2.3](#23-integrale-generale-dellomogenea) è $y - y_p = y_0(x;\, c_1, c_2)$ per qualche $c_1, c_2$. Cioè $y = y_0 + y_p$. $\blacksquare$

Resta da trovare **una** soluzione particolare $y_p$. Per termini forzanti di forma speciale c'è un metodo diretto.

### 5.2 Metodo di somiglianza

L'idea: se $g$ è un polinomio, un'esponenziale, un seno o un coseno, le derivate di funzioni dello stesso tipo restano dello stesso tipo. Si cerca allora $y_p$ «simile» a $g$, con coefficienti incogniti, e li si determina sostituendo nell'equazione.

!!! tip "Da ricordare"
    | Termine forzante $g(x)$ | Si cerca $y_p$ della forma |
    | --- | --- |
    | $P_n(x)$, polinomio di grado $n$ | $x^m\,Q_n(x)$ |
    | $P_n(x)\,e^{\mu x}$ | $x^m\,Q_n(x)\,e^{\mu x}$ |
    | $e^{\mu x}\big(P(x)\cos\nu x + R(x)\sin\nu x\big)$ | $x^m\,e^{\mu x}\big(Q_1(x)\cos\nu x + Q_2(x)\sin\nu x\big)$ |

    $Q_n, Q_1, Q_2$ sono polinomi **completi** con coefficienti da trovare, di grado $n$ (nella terza riga, il grado più alto fra quelli di $P$ e $R$). L'esponente $m$ è la **molteplicità** come radice del polinomio caratteristico del numero $0$ (prima riga), $\mu$ (seconda), $\mu + i\nu$ (terza): $m = 0$ se non è radice, $m = 1$ se è radice semplice, $m = 2$ se è radice doppia.

Il fattore $x^m$ serve quando il tentativo «naturale» risolve già l'omogenea: sostituito nell'equazione darebbe $0$, e non potrebbe mai dare $g$. Si parla allora di **risonanza**.

!!! warning "Attenzione"
    Con $g(x) = \sin x$ (o solo $\cos x$) il tentativo deve contenere **sia** $\cos x$ **sia** $\sin x$: $y_p = A\cos x + B\sin x$. Allo stesso modo, con $g(x) = x^2$ il polinomio di prova è $Ax^2 + Bx + C$, con tutti i termini, anche se in $g$ mancano.

Se il termine forzante è una **somma**, $g = g_1 + g_2$, si trova una soluzione particolare per ciascun addendo e si sommano: se $y_1'' + a y_1' + b y_1 = g_1$ e $y_2'' + a y_2' + b y_2 = g_2$, la somma $y_1 + y_2$ dà $g_1 + g_2$.

### Esempi svolti

**1. Polinomio.** $y'' - y' - 6y = 12x$.

1. Omogenea: radici $3$ e $-2$ (paragrafo 3.2), $y_0 = c_1 e^{3x} + c_2 e^{-2x}$.
2. $g$ è un polinomio di grado $1$ e $0$ non è radice: $y_p = Ax + B$, con $y_p' = A$, $y_p'' = 0$.
3. Sostituendo: $0 - A - 6(Ax + B) = -6A\,x - (A + 6B) = 12x$. Confrontando i coefficienti: $-6A = 12$ e $A + 6B = 0$, cioè $A = -2$, $B = \frac{1}{3}$.

**Risultato.** $y = c_1 e^{3x} + c_2 e^{-2x} - 2x + \dfrac{1}{3}$.

**2. Esponenziale.** $y'' + 2y' + 5y = 10\,e^{x}$.

1. Omogenea: radici $-1 \pm 2i$ (paragrafo 4.2), $y_0 = e^{-x}(c_1\cos 2x + c_2\sin 2x)$.
2. $\mu = 1$ non è radice: $y_p = A\,e^x$, e $y_p' = y_p'' = A\,e^x$.
3. Sostituendo: $A\,e^x\,(1 + 2 + 5) = 8A\,e^x = 10\,e^x$, quindi $A = \frac{5}{4}$.

**Risultato.** $y = e^{-x}(c_1\cos 2x + c_2\sin 2x) + \dfrac{5}{4}\,e^x$.

!!! tip "Da ricordare"
    Per $g(x) = k\,e^{\mu x}$ con $\chi(\mu) \neq 0$ il conto è sempre lo stesso: $y_p = \dfrac{k}{\chi(\mu)}\,e^{\mu x}$. Nell'esempio, $\chi(1) = 8$.

**3. Esponenziale in risonanza.** $y'' - y' - 6y = 5\,e^{3x}$.

1. $\mu = 3$ è radice **semplice** di $\lambda^2 - \lambda - 6$: $A\,e^{3x}$ risolve l'omogenea e non può funzionare. Si prova $y_p = A\,x\,e^{3x}$.
2. $y_p' = A\,e^{3x}(1 + 3x)$, $\;y_p'' = A\,e^{3x}(6 + 9x)$.
3. Sostituendo: $A\,e^{3x}\big[(6 + 9x) - (1 + 3x) - 6x\big] = 5A\,e^{3x} = 5\,e^{3x}$, quindi $A = 1$.

**Risultato.** $y = c_1 e^{3x} + c_2 e^{-2x} + x\,e^{3x}$.

**4. Seno.** $y'' + 4y = \sin x$.

1. Omogenea: radici $\pm 2i$, $y_0 = c_1\cos 2x + c_2\sin 2x$.
2. $\mu + i\nu = i$ non è radice: $y_p = A\cos x + B\sin x$, e $y_p'' = -y_p$.
3. Sostituendo: $-y_p + 4y_p = 3A\cos x + 3B\sin x = \sin x$, quindi $A = 0$, $B = \frac{1}{3}$.

**Risultato.** $y = c_1\cos 2x + c_2\sin 2x + \dfrac{1}{3}\sin x$.

**5. Coseno in risonanza.** $y'' + 4y = \cos 2x$.

Qui $\mu + i\nu = 2i$ **è** radice (semplice): si prova $y_p = x\,(A\cos 2x + B\sin 2x)$. Facendo i conti, $y_p'' + 4y_p = -4A\sin 2x + 4B\cos 2x$, e uguagliando a $\cos 2x$ si trova $A = 0$, $B = \frac{1}{4}$.

**Risultato.** $y = c_1\cos 2x + c_2\sin 2x + \dfrac{x}{4}\sin 2x$.

!!! info "Approfondimento"
    Per la molla, un termine forzante $\cos(\omega_e t)$ è una forza esterna periodica. Se la sua pulsazione $\omega_e$ coincide con quella propria $\omega = \sqrt{k/m}$, la soluzione particolare contiene il fattore $t$, come nell'esempio 5: l'ampiezza cresce senza limite nel tempo. È il fenomeno fisico della **risonanza**, da cui il nome.

### 5.3 Polinomio per esponenziale: i tre casi e una scorciatoia

È il caso che si incontra più spesso, e conviene averlo chiaro per esteso. Sia $g(x) = P_n(x)\,e^{\mu x}$ con $P_n$ polinomio di grado $n$ (con $\mu = 0$ si ritrova il caso del polinomio puro).

!!! tip "Da ricordare"
    - **$\chi(\mu) \neq 0$** ($\mu$ non è radice, nessuna risonanza): $\;y_p = Q_n(x)\,e^{\mu x}$.
    - **$\chi(\mu) = 0$ e $\Delta > 0$** ($\mu$ radice semplice, **risonanza semplice**): $\;y_p = x\,Q_n(x)\,e^{\mu x}$.
    - **$\chi(\mu) = 0$ e $\Delta = 0$** ($\mu$ radice doppia, **risonanza doppia**): $\;y_p = x^2\,Q_n(x)\,e^{\mu x}$.

    In tutti e tre i casi $Q_n$ è un polinomio completo di grado $n$, lo stesso di $P_n$.

Derivare due volte prodotti di polinomi ed esponenziali è lungo e facile da sbagliare. Si risparmia lavoro scrivendo $y_p = R(x)\,e^{\mu x}$, dove $R$ è il polinomio di prova (già moltiplicato per $x$ o $x^2$ se c'è risonanza). Allora

$$
y_p' = e^{\mu x}\big(R' + \mu R\big), \qquad y_p'' = e^{\mu x}\big(R'' + 2\mu R' + \mu^2 R\big),
$$

e sostituendo nell'equazione l'esponenziale si semplifica:

$$
y_p'' + a\,y_p' + b\,y_p = e^{\mu x}\Big(R'' + (2\mu + a)\,R' + (\mu^2 + a\mu + b)\,R\Big).
$$

!!! tip "Da ricordare"
    Con $y_p = R(x)\,e^{\mu x}$, l'equazione $y'' + a\,y' + b\,y = P(x)\,e^{\mu x}$ diventa un'uguaglianza fra **polinomi**:

    $$
    R'' + \chi'(\mu)\,R' + \chi(\mu)\,R = P(x),
    $$

    con $\chi'(\mu) = 2\mu + a$ e $\chi(\mu) = \mu^2 + a\mu + b$. Si deriva solo il polinomio, e si confrontano i coefficienti.

Si vede anche da qui perché serve il fattore $x$: se $\chi(\mu) = 0$ il termine in $R$ sparisce, a sinistra il grado scende di uno e un $R$ di grado $n$ non può più dare un $P$ di grado $n$. Se anche $\chi'(\mu) = 0$ (radice doppia) resta solo $R''$, e il grado scende di due.

### Esempio svolto

**Testo.** Trovare l'integrale generale di $y'' - 5y' + 6y = (2x + 1)\,e^{2x}$.

**Svolgimento.**

1. **Omogenea.** $\chi(\lambda) = \lambda^2 - 5\lambda + 6 = (\lambda - 2)(\lambda - 3)$, radici $2$ e $3$: $y_0 = c_1 e^{2x} + c_2 e^{3x}$.
2. **Forma di $y_p$.** $\mu = 2$, $P(x) = 2x + 1$ di grado $1$. $\mu = 2$ è radice semplice: risonanza semplice, quindi $y_p = x\,(Ax + B)\,e^{2x}$, cioè $R(x) = Ax^2 + Bx$.
3. **Scorciatoia.** $\chi(2) = 0$ e $\chi'(2) = 2\cdot 2 - 5 = -1$, quindi l'equazione per $R$ è $R'' - R' = 2x + 1$. Con $R' = 2Ax + B$ e $R'' = 2A$:

    $$
    2A - 2Ax - B = 2x + 1 \quad\Longrightarrow\quad \begin{cases} -2A = 2 \\ 2A - B = 1 \end{cases} \quad\Longrightarrow\quad A = -1,\ B = -3.
    $$

**Risultato.** $y_p = -(x^2 + 3x)\,e^{2x}$ e

$$
y = c_1 e^{2x} + c_2 e^{3x} - (x^2 + 3x)\,e^{2x}, \qquad c_1, c_2 \in \mathbb{R}.
$$

!!! warning "Attenzione"
    In questo esempio l'omogenea contiene $e^{2x}$ **e** $e^{3x}$: scrivere $y_0 = c_1 e^{2x} + c_2 e^{2x}$ (con lo stesso esponente due volte) è un errore che fa perdere una soluzione. Ogni radice dà il suo esponenziale. Allo stesso modo, con una radice nulla la soluzione corrispondente è $e^{0x} = 1$, una costante.

---

## 6. Il problema di Cauchy

Per un'equazione del secondo ordine il problema di Cauchy assegna, nello stesso punto $x_0$, il valore della funzione e quello della derivata.

!!! tip "Teorema di esistenza e unicità"
    Siano $a, b \in \mathbb{R}$, $g \in C(I)$, $x_0 \in I$ e $y_0, y_1 \in \mathbb{R}$. Il problema

    $$
    \begin{cases}
    y'' + a\,y' + b\,y = g(x) \\
    y(x_0) = y_0 \\
    y'(x_0) = y_1
    \end{cases}
    $$

    ha **una e una sola** soluzione, definita su **tutto** $I$.

Come per le lineari del primo ordine, l'intervallo è quello dove $g$ è continua e che contiene $x_0$: per un termine noto continuo su tutto $\mathbb{R}$ la soluzione è definita su tutto $\mathbb{R}$.

!!! warning "Attenzione"
    Le condizioni iniziali si impongono all'**integrale generale della completa**, $y_0 + y_p$, non alla sola $y_0$. Imponendole prima e aggiungendo $y_p$ dopo, $y_p$ cambierebbe i valori in $x_0$.

### Esempio svolto

**Testo.** Risolvere $y'' + 4y = 8x$ con $y(0) = 1$ e $y'(0) = 0$.

**Svolgimento.**

1. Omogenea: $y_0 = c_1\cos 2x + c_2\sin 2x$.
2. Particolare: $0$ non è radice di $\lambda^2 + 4$, si prova $y_p = Ax + B$. Sostituendo, $4Ax + 4B = 8x$: $A = 2$, $B = 0$, quindi $y_p = 2x$.
3. Integrale generale: $y = c_1\cos 2x + c_2\sin 2x + 2x$, e $y' = -2c_1\sin 2x + 2c_2\cos 2x + 2$.
4. $y(0) = c_1 = 1$; $\;y'(0) = 2c_2 + 2 = 0$, quindi $c_2 = -1$.

**Risultato.** $y(x) = \cos 2x - \sin 2x + 2x$ su $\mathbb{R}$.

### Esempio svolto

**Testo.** Risolvere $y'' - y' - 6y = 0$ con $y(0) = 1$ e $y'(0) = 8$.

**Svolgimento.** $y = c_1 e^{3x} + c_2 e^{-2x}$ e $y' = 3c_1 e^{3x} - 2c_2 e^{-2x}$. Le condizioni danno $c_1 + c_2 = 1$ e $3c_1 - 2c_2 = 8$; sostituendo $c_2 = 1 - c_1$ nella seconda, $5c_1 - 2 = 8$, quindi $c_1 = 2$ e $c_2 = -1$.

**Risultato.** $y(x) = 2e^{3x} - e^{-2x}$ su $\mathbb{R}$.

---

## Esercizi

1. Trovare l'integrale generale di: (a) $y'' - 5y' = 0$; (b) $y'' = 0$; (c) $y'' + 16y = 0$.

    ??? question "Soluzione"
        (a) $\chi(\lambda) = \lambda^2 - 5\lambda = \lambda(\lambda - 5)$, $\Delta = 25 > 0$, radici $0$ e $5$: $y = c_1 + c_2\,e^{5x}$.

        (b) $\chi(\lambda) = \lambda^2$, radice doppia $0$: $y = c_1 + c_2\,x$.

        (c) $\chi(\lambda) = \lambda^2 + 16$, $\Delta < 0$, radici $\pm 4i$ ($\alpha = 0$, $\beta = 4$): $y = c_1\cos 4x + c_2\sin 4x$.

2. Dire se le coppie sono linearmente indipendenti su $\mathbb{R}$: (a) $e^{x}$ e $e^{x + 2}$; (b) $x$ e $x^2$; (c) $\sin(2x)$ e $\sin x\cos x$.

    ??? question "Soluzione"
        (a) $e^{x+2} = e^2\,e^x$: dipendenti. (b) Il rapporto $x$ non è costante: indipendenti. (c) $\sin(2x) = 2\sin x\cos x$: dipendenti.

3. Risolvere $y'' - 2y' + y = 0$ con $y(0) = 2$, $y'(0) = 3$.

    ??? question "Soluzione"
        $\chi(\lambda) = (\lambda - 1)^2$, radice doppia $1$: $y = (c_1 + c_2 x)\,e^x$, $y' = (c_1 + c_2 + c_2 x)\,e^x$. Da $y(0) = c_1 = 2$ e $y'(0) = c_1 + c_2 = 3$: $c_2 = 1$. Quindi $y = (2 + x)\,e^x$.

4. Trovare l'integrale generale di $y'' - 3y' + 2y = 4x$.

    ??? question "Soluzione"
        Radici $1$ e $2$: $y_0 = c_1 e^x + c_2 e^{2x}$. Con $y_p = Ax + B$: $-3A + 2Ax + 2B = 4x$, quindi $A = 2$ e $2B = 3A = 6$, $B = 3$. Risultato: $y = c_1 e^x + c_2 e^{2x} + 2x + 3$.

5. Trovare l'integrale generale di $y'' - 2y' = 12x$.

    ??? question "Soluzione"
        Radici $0$ e $2$: $y_0 = c_1 + c_2 e^{2x}$. Il numero $0$ è radice semplice, quindi $y_p = x\,(Ax + B) = Ax^2 + Bx$ (con $Ax + B$ non basterebbe: la costante $B$ risolve l'omogenea). $y_p' = 2Ax + B$, $y_p'' = 2A$: $2A - 4Ax - 2B = 12x$, quindi $A = -3$ e $B = A = -3$. Risultato: $y = c_1 + c_2 e^{2x} - 3x^2 - 3x$.

6. Trovare una soluzione particolare di $y'' - 4y' + 4y = 6\,e^{2x}$.

    ??? question "Soluzione"
        $\chi(\lambda) = (\lambda - 2)^2$ e $\mu = 2$ è radice **doppia**: $y_p = A\,x^2 e^{2x}$. Derivando, $y_p' = A\,e^{2x}(2x + 2x^2)$, $y_p'' = A\,e^{2x}(2 + 8x + 4x^2)$; sostituendo, tutti i termini in $x$ e $x^2$ si cancellano e resta $2A\,e^{2x} = 6\,e^{2x}$, quindi $A = 3$: $y_p = 3x^2 e^{2x}$.

7. Trovare l'integrale generale di $y'' + y = 2e^x$ e la soluzione con $y(0) = 0$, $y'(0) = 0$.

    ??? question "Soluzione"
        $y_0 = c_1\cos x + c_2\sin x$; $\chi(1) = 2$, quindi $y_p = \frac{2}{2}e^x = e^x$. Integrale generale: $y = c_1\cos x + c_2\sin x + e^x$. Da $y(0) = c_1 + 1 = 0$ e $y'(0) = c_2 + 1 = 0$: $y = e^x - \cos x - \sin x$.

8. Trovare una soluzione particolare di $y'' + 9y = 6\sin 3x$.

    ??? question "Soluzione"
        $3i$ è radice di $\lambda^2 + 9$: risonanza, $y_p = x\,(A\cos 3x + B\sin 3x)$. Sostituendo si trova $y_p'' + 9y_p = -6A\sin 3x + 6B\cos 3x$, quindi $-6A = 6$ e $B = 0$: $y_p = -x\cos 3x$.

9. Una molla con $k = 18$ N/m regge un corpo di $2$ kg, senza attrito. Il corpo parte da fermo a $x(0) = 0{,}1$ m. Scrivere la legge del moto e il periodo.

    ??? question "Soluzione"
        $\omega = \sqrt{18/2} = 3$ rad/s, $x(t) = c_1\cos 3t + c_2\sin 3t$. $x(0) = c_1 = 0{,}1$ e $x'(0) = 3c_2 = 0$. Quindi $x(t) = 0{,}1\cos(3t)$ m, con periodo $T = \frac{2\pi}{3} \approx 2{,}09$ s.

10. Trovare una soluzione particolare di $y'' + 3y' = x\,e^{x}$.

    ??? question "Soluzione"
        Radici $0$ e $-3$; $\mu = 1$ non è radice. Con la scorciatoia: $\chi(1) = 4$, $\chi'(1) = 5$, $R = Ax + B$, e $R'' + 5R' + 4R = 5A + 4Ax + 4B = x$. Quindi $A = \frac{1}{4}$ e $5A + 4B = 0$, $B = -\frac{5}{16}$: $y_p = \left(\dfrac{x}{4} - \dfrac{5}{16}\right)e^x$.

11. Trovare l'integrale generale di $y'' - 9y = 6\,e^{-3x}$.

    ??? question "Soluzione"
        Radici $\pm 3$: $y_0 = c_1 e^{3x} + c_2 e^{-3x}$. $\mu = -3$ è radice semplice: $R = Ax$. $\chi(-3) = 0$, $\chi'(-3) = -6$, quindi $R'' - 6R' = -6A = 6$, $A = -1$. Risultato: $y = c_1 e^{3x} + c_2 e^{-3x} - x\,e^{-3x}$.

12. Trovare l'integrale generale di $y'' - 4y' = 6x - 12x^2$.

    ??? question "Soluzione"
        Radici $0$ e $4$: $y_0 = c_1 + c_2 e^{4x}$. Il termine noto è un polinomio di grado $2$ ($\mu = 0$) e $0$ è radice semplice: $R = x\,(Ax^2 + Bx + C)$. Con $\chi'(0) = -4$: $R'' - 4R' = 6Ax + 2B - 12Ax^2 - 8Bx - 4C = 6x - 12x^2$. Dai coefficienti: $A = 1$, $6A - 8B = 6$ quindi $B = 0$, $2B - 4C = 0$ quindi $C = 0$. Risultato: $y = c_1 + c_2 e^{4x} + x^3$.

13. Trovare l'integrale generale di $y'' = (x + 1)\,e^{x}$, in due modi.

    ??? question "Soluzione"
        *Con il metodo di somiglianza.* $\chi(\lambda) = \lambda^2$, radice doppia $0$: $y_0 = c_1 + c_2 x$. $\mu = 1$ non è radice, $\chi(1) = 1$, $\chi'(1) = 2$: con $R = Ax + B$, $R'' + 2R' + R = 2A + Ax + B = x + 1$, quindi $A = 1$, $B = -1$ e $y_p = (x - 1)\,e^x$.

        *Integrando due volte.* $y' = \int (x + 1)e^x\,dx = x\,e^x + c_2$ (per parti), $y = \int (x\,e^x + c_2)\,dx = (x - 1)\,e^x + c_2 x + c_1$.

        In entrambi i casi $y = c_1 + c_2 x + (x - 1)\,e^x$.

---

!!! note "Vedi anche"
    [Equazioni lineari del primo ordine](23-equazioni-lineari-del-primo-ordine.md) — la stessa struttura «omogenea + particolare» e la variazione della costante. · [Funzioni elementari](08-funzioni-elementari.md) — seno, coseno ed esponenziale.
