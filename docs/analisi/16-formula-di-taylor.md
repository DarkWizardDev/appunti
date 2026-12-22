# Formula di Taylor

La tangente approssima una funzione con un polinomio di primo grado. La formula di Taylor generalizza l'idea: con un polinomio di grado $n$, costruito con le derivate nel punto, l'errore diventa trascurabile rispetto a $(x - x_0)^n$. Gli sviluppi di Taylor risolvono i limiti in cui gli asintotici non bastano e permettono di classificare i punti stazionari.

!!! note "Prerequisiti"
    [Simboli di Landau e calcolo dei limiti](12-simboli-di-landau.md) · [La derivata](13-derivata.md) · [Teoremi del calcolo differenziale](14-teoremi-del-calcolo-differenziale.md)

---

## 1. Dall'approssimazione lineare ai polinomi

Le proprietà già viste, riscritte con gli o piccoli per $x \to x_0$:

| Ipotesi | Approssimazione |
| --- | --- |
| $f$ continua in $x_0$ | $f(x) = f(x_0) + o(1)$ |
| $f$ derivabile in $x_0$ | $f(x) = f(x_0) + f'(x_0)(x - x_0) + o(x - x_0)$ |

Ogni ipotesi in più migliora l'errore di un ordine. Se $f$ è derivabile due volte, si cerca un polinomio di secondo grado $f(x_0) + f'(x_0)(x - x_0) + a(x - x_0)^2$ con errore $o\big((x - x_0)^2\big)$. Applicando de l'Hôpital al rapporto $\dfrac{f(x) - f(x_0) - f'(x_0)(x - x_0)}{(x - x_0)^2}$ si trova che deve essere $a = \tfrac{f''(x_0)}{2}$. Il caso generale è il teorema seguente.

---

## 2. Il teorema di Taylor

!!! tip "Da ricordare"
    Il **polinomio di Taylor** di ordine $n$ di $f$ con centro $x_0$ è

    $$
    T_{n, x_0}(x) = \sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x - x_0)^k = f(x_0) + f'(x_0)(x - x_0) + \frac{f''(x_0)}{2}(x - x_0)^2 + \dots + \frac{f^{(n)}(x_0)}{n!}(x - x_0)^n.
    $$

    È l'unico polinomio di grado $\leq n$ che ha in $x_0$ lo stesso valore e le stesse prime $n$ derivate di $f$.

!!! tip "Teorema di Taylor con resto di Peano"
    Se $f$ è derivabile $n$ volte in $x_0$, allora

    $$
    f(x) = T_{n, x_0}(x) + o\big((x - x_0)^n\big) \qquad (x \to x_0).
    $$

**Dimostrazione.**

1. **Il resto.** Sia $R(x) = f(x) - T_{n, x_0}(x)$, la differenza fra la funzione e il polinomio. Bisogna mostrare che $R(x) = o\big((x - x_0)^n\big)$, cioè che

    $$
    \lim_{x \to x_0}\frac{R(x)}{(x - x_0)^n} = 0.
    $$

2. **Derivate del resto in $x_0$.** $T_{n, x_0}$ ha in $x_0$ lo stesso valore e le stesse prime $n$ derivate di $f$, quindi la differenza ha valore e derivate nulle:

    $$
    R(x_0) = R'(x_0) = \dots = R^{(n)}(x_0) = 0.
    $$

    Inoltre, dire che $f$ è derivabile $n$ volte in $x_0$ significa che $f^{(n-1)}$ esiste in un intorno di $x_0$; quindi anche $R, R', \dots, R^{(n-1)}$ esistono in un intorno di $x_0$, e (essendo derivabili) sono continue.

3. **Catena di forme $\tfrac{0}{0}$.** Il limite del punto 1 è una forma $\tfrac{0}{0}$, perché $R(x_0) = 0$. Derivando numeratore e denominatore si ottiene $\dfrac{R'(x)}{n(x - x_0)^{n-1}}$, ancora $\tfrac{0}{0}$ perché $R'(x_0) = 0$. Continuando, dopo $n - 1$ derivazioni:

    $$
    \frac{R(x)}{(x - x_0)^n} \ \leadsto\ \frac{R'(x)}{n(x - x_0)^{n-1}} \ \leadsto\ \frac{R''(x)}{n(n-1)(x - x_0)^{n-2}} \ \leadsto\ \cdots \ \leadsto\ \frac{R^{(n-1)}(x)}{n!\,(x - x_0)}.
    $$

4. **L'ultimo limite.** Non si deriva ancora (non sappiamo se $R^{(n)}$ esiste vicino a $x_0$): si usa invece $R^{(n-1)}(x_0) = 0$ e la definizione di derivata:

    $$
    \frac{R^{(n-1)}(x)}{n!\,(x - x_0)} = \frac{1}{n!}\cdot\frac{R^{(n-1)}(x) - R^{(n-1)}(x_0)}{x - x_0} \to \frac{R^{(n)}(x_0)}{n!} = 0.
    $$

5. **Si torna indietro.** La [regola di de l'Hôpital](14-teoremi-del-calcolo-differenziale.md#6-la-regola-di-de-lhopital) dice: se il limite del rapporto delle derivate esiste, esiste anche quello del rapporto delle funzioni ed è uguale. L'ultimo limite della catena esiste e vale 0, quindi vale 0 anche il penultimo, e così via a ritroso fino al primo: $\dfrac{R(x)}{(x - x_0)^n} \to 0$.

Per $n = 2$ la dimostrazione spiega da dove viene il coefficiente $\tfrac{f''(x_0)}{2}$: cercando $a$ con $f(x) - f(x_0) - f'(x_0)(x - x_0) - a(x - x_0)^2 = o\big((x - x_0)^2\big)$, de l'Hôpital dà

$$
\lim_{x\to x_0}\frac{f(x) - f(x_0) - f'(x_0)(x - x_0)}{(x - x_0)^2} = \lim_{x\to x_0}\frac{f'(x) - f'(x_0)}{2(x - x_0)} = \frac{f''(x_0)}{2},
$$

quindi deve essere $a = \tfrac{f''(x_0)}{2}$.

!!! tip "Teorema di Taylor con resto di Lagrange"
    Se $f$ è derivabile $n + 1$ volte in un intervallo che contiene $x_0$ e $x$, esiste $c$ compreso fra $x_0$ e $x$ con

    $$
    f(x) = T_{n, x_0}(x) + \frac{f^{(n+1)}(c)}{(n+1)!}(x - x_0)^{n+1}.
    $$

Il resto di Peano dice **come** va a zero l'errore vicino a $x_0$; il resto di Lagrange permette di **stimare** l'errore per un $x$ fissato. Per $n = 0$ il resto di Lagrange è proprio il [teorema di Lagrange](14-teoremi-del-calcolo-differenziale.md#4-il-teorema-di-lagrange).

### Esempio svolto: stima dell'errore

**Testo.** Approssimare $e$ con il polinomio di Taylor di ordine 4 di $e^x$ in $0$ e stimare l'errore.

**Svolgimento.**

1. $T_4(1) = 1 + 1 + \tfrac{1}{2} + \tfrac{1}{6} + \tfrac{1}{24} = \tfrac{65}{24} \approx 2{,}7083$.
2. Resto di Lagrange: $\dfrac{e^c}{5!}\cdot 1^5$ con $0 < c < 1$, quindi è compreso fra $0$ e $\dfrac{e}{120} < \dfrac{3}{120} = 0{,}025$.

**Risultato.** $e \approx 2{,}708$ con errore minore di $0{,}025$ (il valore vero è $2{,}718\ldots$). Aggiungendo termini l'errore diminuisce rapidamente: con $n = 8$ è già minore di $10^{-5}$.

---

## 3. Gli sviluppi di Mac Laurin

Con $x_0 = 0$ il polinomio si chiama di **Mac Laurin**. Gli sviluppi da sapere:

!!! tip "Da ricordare (per x → 0)"
    $$
    \begin{aligned}
    e^x &= 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots + \frac{x^n}{n!} + o(x^n) \\
    \sin x &= x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots + (-1)^n\frac{x^{2n+1}}{(2n+1)!} + o(x^{2n+2}) \\
    \cos x &= 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots + (-1)^n\frac{x^{2n}}{(2n)!} + o(x^{2n+1}) \\
    \ln(1 + x) &= x - \frac{x^2}{2} + \frac{x^3}{3} - \dots + (-1)^{n-1}\frac{x^n}{n} + o(x^n) \\
    (1 + x)^\alpha &= 1 + \alpha x + \frac{\alpha(\alpha - 1)}{2!}x^2 + \frac{\alpha(\alpha - 1)(\alpha - 2)}{3!}x^3 + o(x^3) \\
    \sinh x &= x + \frac{x^3}{3!} + \frac{x^5}{5!} + \dots + \frac{x^{2n+1}}{(2n+1)!} + o(x^{2n+2}) \\
    \cosh x &= 1 + \frac{x^2}{2!} + \frac{x^4}{4!} + \dots + \frac{x^{2n}}{(2n)!} + o(x^{2n+1}) \\
    \arctan x &= x - \frac{x^3}{3} + \frac{x^5}{5} - \dots + (-1)^n\frac{x^{2n+1}}{2n+1} + o(x^{2n+2}) \\
    \tan x &= x + \frac{x^3}{3} + o(x^4)
    \end{aligned}
    $$

Osservazioni:

- **Parità**: $\sin$, $\sinh$, $\arctan$, $\tan$ sono dispari e hanno solo potenze dispari; $\cos$ e $\cosh$ sono pari e hanno solo potenze pari. Per questo il resto di $\sin x$ dopo il termine $x^{2n+1}$ è già $o(x^{2n+2})$: il termine successivo, di grado $2n + 2$, è nullo.
- Le derivate di $\ln(1 + x)$ in $0$ sono $f^{(n)}(0) = (-1)^{n-1}(n - 1)!$; dividendo per $n!$ si ottiene il coefficiente $\tfrac{(-1)^{n-1}}{n}$.
- Gli sviluppi di $\sinh$ e $\cosh$ hanno tutti i segni $+$: sono le parti dispari e pari di $e^x$.

!!! info "Approfondimento"
    Applicando Taylor alla posizione $s(t)$ di un corpo al tempo $t$, attorno a $t = 0$: $s(t) = s(0) + s'(0)\,t + \tfrac{1}{2}s''(0)\,t^2 + o(t^2)$. Con velocità iniziale $v_0 = s'(0)$ e accelerazione $a = s''(0)$ si ritrova la legge del moto uniformemente accelerato $s = s_0 + v_0t + \tfrac{1}{2}at^2$, che è esatta quando l'accelerazione è costante.

---

## 4. Calcolare uno sviluppo

!!! tip "Teorema (unicità)"
    Se $f(x) = P(x) + o\big((x - x_0)^n\big)$ con $P$ polinomio di grado $\leq n$, allora $P = T_{n, x_0}$.

**Dimostrazione.** Per Taylor vale anche $f(x) = T_{n, x_0}(x) + o\big((x - x_0)^n\big)$. Sottraendo, $Q = P - T_{n, x_0}$ è un polinomio di grado $\leq n$ con $Q(x) = o\big((x - x_0)^n\big)$. Scriviamolo come

$$
Q(x) = b_0 + b_1(x - x_0) + b_2(x - x_0)^2 + \dots + b_n(x - x_0)^n.
$$

Per $x \to x_0$ si ha $Q(x) \to b_0$, ma anche $Q(x) \to 0$: quindi $b_0 = 0$. Ora $\dfrac{Q(x)}{x - x_0} = b_1 + b_2(x - x_0) + \dots \to b_1$, e d'altra parte tende a $0$ perché $Q = o\big((x - x_0)^n\big)$ con $n \geq 1$: quindi $b_1 = 0$. Ripetendo con $\dfrac{Q(x)}{(x - x_0)^k}$ per $k = 2, \dots, n$ si trova $b_2 = \dots = b_n = 0$. Dunque $Q = 0$, cioè $P = T_{n, x_0}$.

L'unicità permette di ottenere nuovi sviluppi **senza calcolare derivate**: sostituendo, moltiplicando e componendo quelli noti, qualunque strada porti a un polinomio con resto $o\big((x - x_0)^n\big)$ dà lo sviluppo giusto.

**Esempio (sostituzione).** $e^{-x^2} = 1 - x^2 + \dfrac{x^4}{2} + o(x^4)$: si pone $t = -x^2$ in $e^t = 1 + t + \tfrac{t^2}{2} + o(t^2)$.

**Esempio (prodotto).** Fino all'ordine 3:

$$
e^x\sin x = \left(1 + x + \frac{x^2}{2} + o(x^2)\right)\left(x - \frac{x^3}{6} + o(x^3)\right) = x + x^2 + \left(\frac{1}{2} - \frac{1}{6}\right)x^3 + o(x^3) = x + x^2 + \frac{x^3}{3} + o(x^3).
$$

**Esempio (composizione).** $e^{\sin x}$ fino all'ordine 3. Con $t = \sin x = x - \tfrac{x^3}{6} + o(x^3)$, che tende a 0:

$$
e^t = 1 + t + \frac{t^2}{2} + \frac{t^3}{6} + o(t^3).
$$

Si sviluppa ogni potenza fino a $x^3$: $t^2 = x^2 + o(x^3)$ e $t^3 = x^3 + o(x^3)$. Sommando:

$$
e^{\sin x} = 1 + x - \frac{x^3}{6} + \frac{x^2}{2} + \frac{x^3}{6} + o(x^3) = 1 + x + \frac{x^2}{2} + o(x^3).
$$

Il coefficiente di $x^3$ è $-\tfrac{1}{6} + \tfrac{1}{6} = 0$.

!!! warning "Attenzione"
    In una composizione bisogna sviluppare la funzione esterna fino a un ordine sufficiente e tenere in ogni potenza tutti i termini fino all'ordine finale. Fermarsi a $e^t = 1 + t + o(t)$ avrebbe dato un errore $o(t) = o(x)$, troppo grossolano.

---

## 5. Limiti con gli sviluppi di Taylor

Quando nei limiti i termini principali si cancellano, si sviluppa **fino al primo ordine che non si cancella**.

### Esempio svolto

**Testo.** Calcolare $\displaystyle\lim_{x\to 0}\frac{\cos x - e^{-x^2/2}}{x^4}$.

**Svolgimento.**

1. Il denominatore ha ordine 4: si sviluppa il numeratore fino a $x^4$.
2. $\cos x = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{24} + o(x^4)$.
3. $e^{-x^2/2} = 1 - \dfrac{x^2}{2} + \dfrac{1}{2}\cdot\dfrac{x^4}{4} + o(x^4) = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{8} + o(x^4)$.
4. Differenza: costanti e termini in $x^2$ si cancellano, resta $\left(\dfrac{1}{24} - \dfrac{1}{8}\right)x^4 + o(x^4) = -\dfrac{x^4}{12} + o(x^4)$.

**Risultato.** $-\dfrac{1}{12}$.

Con questo metodo si risolve anche il limite che con i soli asintotici dava un risultato sbagliato: $\dfrac{\sin x - x}{x^3} = \dfrac{-\frac{x^3}{6} + o(x^3)}{x^3} \to -\dfrac{1}{6}$.

---

## 6. Classificare i punti stazionari

Il segno del primo termine non nullo dello sviluppo decide il comportamento locale.

!!! tip "Teorema"
    Sia $f$ derivabile $m \geq 2$ volte in $x_0$, con

    $$
    f'(x_0) = f''(x_0) = \dots = f^{(m-1)}(x_0) = 0, \qquad f^{(m)}(x_0) \neq 0.
    $$

    - Se $m$ è **pari**: $x_0$ è un punto di **minimo** relativo se $f^{(m)}(x_0) > 0$, di **massimo** relativo se $f^{(m)}(x_0) < 0$.
    - Se $m$ è **dispari**: $x_0$ è un **flesso a tangente orizzontale**, ascendente se $f^{(m)}(x_0) > 0$, discendente se $f^{(m)}(x_0) < 0$.

**Dimostrazione.** Per Taylor, con le derivate nulle:

$$
f(x) - f(x_0) = \frac{f^{(m)}(x_0)}{m!}(x - x_0)^m + o\big((x - x_0)^m\big) = (x - x_0)^m\left[\frac{f^{(m)}(x_0)}{m!} + o(1)\right].
$$

Nel secondo passaggio si è raccolto $(x - x_0)^m$: un $o\big((x - x_0)^m\big)$ diviso per $(x - x_0)^m$ è un $o(1)$, cioè una quantità che tende a 0.

1. **Segno della parentesi.** La parentesi quadra tende a $\frac{f^{(m)}(x_0)}{m!} \neq 0$. Per la permanenza del segno, vicino a $x_0$ ha lo stesso segno di $f^{(m)}(x_0)$.
2. **Segno di $(x - x_0)^m$.** Dipende dalla parità di $m$.
    - **$m$ pari.** $(x - x_0)^m > 0$ sia a destra sia a sinistra di $x_0$. Quindi $f(x) - f(x_0)$ ha, da entrambi i lati, il segno di $f^{(m)}(x_0)$. Se $f^{(m)}(x_0) > 0$, vicino a $x_0$ si ha $f(x) > f(x_0)$: minimo relativo. Se $f^{(m)}(x_0) < 0$, $f(x) < f(x_0)$: massimo relativo.
    - **$m$ dispari.** $(x - x_0)^m$ è negativo a sinistra di $x_0$ e positivo a destra. Quindi $f(x) - f(x_0)$ cambia segno attraversando $x_0$. Poiché $f'(x_0) = 0$, la tangente in $x_0$ è la retta orizzontale $y = f(x_0)$, e $f$ sta sotto di essa da un lato e sopra dall'altro: è un flesso a tangente orizzontale. Se $f^{(m)}(x_0) > 0$, $f$ sta sotto a sinistra e sopra a destra (ascendente); se $f^{(m)}(x_0) < 0$, il contrario (discendente).
3. **Perché è davvero un flesso.** Con $m$ dispari si ha $m \geq 3$, e lo sviluppo di $f''$ in $x_0$ è $f''(x) = \frac{f^{(m)}(x_0)}{(m-2)!}(x - x_0)^{m-2} + o\big((x - x_0)^{m-2}\big)$. Anche $m - 2$ è dispari, quindi, come nel punto 2, $f''$ cambia segno in $x_0$: la funzione passa da concava a convessa o viceversa.

Il caso più comune è $m = 2$: se $f'(x_0) = 0$ e $f''(x_0) > 0$ c'è un minimo, se $f''(x_0) < 0$ un massimo.

**Lo stesso ragionamento per la convessità.** Se $f''(x_0) = \dots = f^{(m-1)}(x_0) = 0$ e $f^{(m)}(x_0) \neq 0$ con $m \geq 2$, la differenza fra $f$ e la tangente è $(x - x_0)^m\left[\frac{f^{(m)}(x_0)}{m!} + o(1)\right]$: per $m$ pari $f$ è convessa ($f^{(m)} > 0$) o concava ($< 0$) in $x_0$; per $m$ dispari $x_0$ è un flesso. In particolare $f''(x_0) > 0$ implica convessità in $x_0$.

### Leggere uno sviluppo

Dallo sviluppo si leggono valore, derivata e comportamento locale:

| Sviluppo per $x \to x_0$ | Conclusione |
| --- | --- |
| $3 - 2(x - 1)^4 + o\big((x - 1)^4\big)$ | $f'(1) = 0$, primo termine pari e negativo: **massimo** relativo, valore 3 |
| $2 + 3(x - 1)^5 + o\big((x - 1)^5\big)$ | **flesso ascendente** a tangente orizzontale in $1$ |
| $-5 + 2(x - 3) + 4(x - 3)^2 + o\big((x - 3)^2\big)$ | in $3$: $f$ vale $-5$, è crescente ($f' = 2 > 0$) e convessa ($f'' = 8 > 0$) |

---

## Esercizi

1. Scrivere il polinomio di Mac Laurin di ordine 4 di $\cos(2x)$ e di $\ln(1 - x^2)$.

    ??? question "Soluzione"
        $\cos 2x = 1 - 2x^2 + \dfrac{2}{3}x^4 + o(x^4)$ (perché $\tfrac{(2x)^4}{24} = \tfrac{16x^4}{24}$). $\ln(1 - x^2) = -x^2 - \dfrac{x^4}{2} + o(x^4)$.

2. Sviluppare $\ln(1 + \sin x)$ fino all'ordine 3.

    ??? question "Soluzione"
        $t = \sin x = x - \tfrac{x^3}{6} + o(x^3)$; $\ln(1 + t) = t - \tfrac{t^2}{2} + \tfrac{t^3}{3} + o(t^3)$. Con $t^2 = x^2 + o(x^3)$, $t^3 = x^3 + o(x^3)$: $x - \dfrac{x^2}{2} + \left(-\dfrac{1}{6} + \dfrac{1}{3}\right)x^3 + o(x^3) = x - \dfrac{x^2}{2} + \dfrac{x^3}{6} + o(x^3)$.

3. $\displaystyle\lim_{x\to 0}\frac{\ln(1 + x^2) - x^2 + \frac{x^4}{2}}{x^6}$.

    ??? question "Soluzione"
        $\ln(1 + x^2) = x^2 - \tfrac{x^4}{2} + \tfrac{x^6}{3} + o(x^6)$: il numeratore è $\tfrac{x^6}{3} + o(x^6)$, limite $\tfrac{1}{3}$.

4. $\displaystyle\lim_{x\to 0}\frac{\sin x - x\cos x}{x^3}$.

    ??? question "Soluzione"
        $\sin x = x - \tfrac{x^3}{6} + o(x^3)$, $x\cos x = x - \tfrac{x^3}{2} + o(x^3)$. Differenza $\tfrac{x^3}{3} + o(x^3)$: limite $\tfrac{1}{3}$.

5. $\displaystyle\lim_{x\to 0}\frac{\tan x - \sin x}{x^3}$ e $\displaystyle\lim_{x\to 0}\frac{\sqrt{1 + 2x} - 1 - x}{x^2}$.

    ??? question "Soluzione"
        Primo: $\left(x + \tfrac{x^3}{3}\right) - \left(x - \tfrac{x^3}{6}\right) = \tfrac{x^3}{2}$, limite $\tfrac{1}{2}$. Secondo: $(1 + 2x)^{1/2} = 1 + x + \tfrac{\frac{1}{2}\cdot(-\frac{1}{2})}{2}(2x)^2 + o(x^2) = 1 + x - \tfrac{x^2}{2} + o(x^2)$: limite $-\tfrac{1}{2}$.

6. Classificare il punto $x = 0$ per $f(x) = \cos x + \dfrac{x^2}{2}$ e per $g(x) = \sin x - x$.

    ??? question "Soluzione"
        $f = 1 + \tfrac{x^4}{24} + o(x^4)$: primo termine non costante di grado pari e positivo, minimo relativo. $g = -\tfrac{x^3}{6} + o(x^3)$: grado dispari, coefficiente negativo, flesso discendente a tangente orizzontale.

7. Che cosa si può dire in $x = 0$ di $f(x) = 2 - x + x^2 + \sin(x^{10})$?

    ??? question "Soluzione"
        $\sin(x^{10}) = x^{10} + o(x^{10})$, quindi $f = 2 - x + x^2 + o(x^2)$: $f(0) = 2$, $f'(0) = -1$ (decrescente, non stazionario), $f''(0) = 2 > 0$ (convessa).

8. Usando il resto di Lagrange, dimostrare che $|\sin x - x| \leq \dfrac{|x|^3}{6}$ per ogni $x$.

    ??? question "Soluzione"
        $T_2$ di $\sin x$ in 0 è $x$; il resto è $\dfrac{\sin'''(c)}{3!}x^3 = -\dfrac{\cos c}{6}x^3$, in valore assoluto al più $\dfrac{|x|^3}{6}$.

---

!!! note "Vedi anche"
    [Primitive e metodi di integrazione](17-primitive.md) — il problema inverso della derivazione.
