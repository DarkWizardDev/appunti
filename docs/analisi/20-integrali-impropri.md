# Integrali impropri

L'integrale di Riemann richiede due ipotesi: intervallo **chiuso e limitato**, funzione **limitata**. Molti problemi le violano: l'area sotto $\tfrac{1}{x^2}$ fino all'infinito, o sotto $\tfrac{1}{\sqrt{x}}$ vicino a $0$. Gli integrali impropri estendono la definizione con un limite, e i criteri di confronto permettono di capire se il limite è finito anche senza calcolare una primitiva.

!!! note "Prerequisiti"
    [Integrale di Riemann e teorema fondamentale](19-integrale-definito.md) · [Simboli di Landau e calcolo dei limiti](12-simboli-di-landau.md)

---

## 1. Intervalli illimitati

Sia $f$ definita su $[a, +\infty)$ e **localmente integrabile**: integrabile secondo Riemann su $[a, k]$ per ogni $k > a$ (per esempio continua). Si scrive $f \in \mathcal{R}_{\text{loc}}([a, +\infty))$.

!!! tip "Da ricordare"
    $$
    \int_a^{+\infty} f(x)\,dx = \lim_{k\to+\infty}\int_a^k f(x)\,dx.
    $$

    L'integrale improprio:

    1. **converge** se il limite esiste finito;
    2. **diverge** (a $+\infty$ o a $-\infty$) se il limite è infinito;
    3. **non esiste** (oscilla) se il limite non esiste.

    Nel primo caso $f$ si dice **integrabile in senso improprio** su $[a, +\infty)$.

Allo stesso modo $\displaystyle\int_{-\infty}^b f(x)\,dx = \lim_{k\to-\infty}\int_k^b f(x)\,dx$.

### Esempi svolti

**1.** $\displaystyle\int_1^{+\infty}\frac{dx}{x^2}$. Per $k > 1$: $\displaystyle\int_1^k\frac{dx}{x^2} = \left[-\frac{1}{x}\right]_1^k = 1 - \frac{1}{k} \to 1$. **Converge** a $1$: la regione illimitata sotto $\tfrac{1}{x^2}$ a destra di $1$ ha area finita.

**2.** $\displaystyle\int_2^{+\infty}\frac{dx}{x\ln x}$. Con $t = \ln x$: una primitiva è $\ln|\ln x|$, e $\displaystyle\int_2^k\frac{dx}{x\ln x} = \ln(\ln k) - \ln(\ln 2) \to +\infty$. **Diverge**.

**3.** $\displaystyle\int_\pi^{+\infty}\sin x\,dx$. $\displaystyle\int_\pi^k\sin x\,dx = -\cos k + \cos\pi = -\cos k - 1$, che oscilla fra $-2$ e $0$ senza limite. **Non esiste**.

### 1.1 Su tutta la retta

$$
\int_{-\infty}^{+\infty} f(x)\,dx = \int_{-\infty}^{c} f(x)\,dx + \int_c^{+\infty} f(x)\,dx,
$$

e si dice che converge se convergono **entrambi** gli addendi (il risultato non dipende da $c$).

**Esempio.** $\displaystyle\int_{-\infty}^{+\infty}\frac{dx}{1 + x^2} = \lim_{k\to-\infty}(0 - \arctan k) + \lim_{k\to+\infty}(\arctan k - 0) = \frac{\pi}{2} + \frac{\pi}{2} = \pi$.

!!! warning "Attenzione"
    Non si può usare un unico limite simmetrico $\lim_{k\to+\infty}\int_{-k}^{k}f$. Per $f(x) = x$ quel limite vale $0$ (la funzione è dispari), ma $\int_0^{+\infty}x\,dx$ diverge: l'integrale su tutta la retta non converge.

---

## 2. Funzioni illimitate

Sia $f$ definita su $(a, b]$, integrabile su ogni $[k, b]$ con $a < k < b$, ma illimitata vicino ad $a$.

!!! tip "Da ricordare"
    $$
    \int_a^b f(x)\,dx = \lim_{k\to a^+}\int_k^b f(x)\,dx,
    $$

    con la stessa classificazione: converge, diverge, non esiste. Analogamente se il problema è nell'estremo destro, con $k \to b^-$. Se il problema è in un punto interno $c$, si spezza l'integrale in $c$ e devono convergere entrambi i pezzi.

**Esempio.** $\displaystyle\int_0^1\frac{dx}{\sqrt[3]{x}} = \lim_{k\to 0^+}\left[\frac{3}{2}x^{2/3}\right]_k^1 = \frac{3}{2}$: converge.

**Esempio.** $\displaystyle\int_0^1\ln x\,dx = \lim_{k\to 0^+}\big[x\ln x - x\big]_k^1 = -1 - \lim_{k\to 0^+}(k\ln k - k) = -1$: converge (si ricordi $k\ln k \to 0$).

!!! warning "Attenzione"
    Prima di applicare la formula fondamentale bisogna controllare che la funzione sia limitata su tutto l'intervallo. $\displaystyle\int_{-1}^{1}\frac{dx}{x^2}$ «calcolato» con la primitiva $-\frac{1}{x}$ darebbe $-1 - 1 = -2$, un numero negativo per l'integrale di una funzione positiva! In realtà la funzione è illimitata in $0$ e l'integrale diverge a $+\infty$ (si veda la sezione seguente).

---

## 3. Gli integrali campione

!!! tip "Da ricordare"
    $$
    \int_1^{+\infty}\frac{dx}{x^\alpha} \ \begin{cases} \text{converge} & \alpha > 1 \\ \text{diverge} & \alpha \leq 1 \end{cases}
    \qquad\qquad
    \int_0^{1}\frac{dx}{x^\alpha} \ \begin{cases} \text{converge} & \alpha < 1 \\ \text{diverge} & \alpha \geq 1 \end{cases}
    $$

**Verifica.** Per $\alpha \neq 1$ una primitiva è $\dfrac{x^{1 - \alpha}}{1 - \alpha}$.

- All'infinito, $x^{1 - \alpha} \to 0$ se $\alpha > 1$ (convergenza, con valore $\tfrac{1}{\alpha - 1}$) e $\to +\infty$ se $\alpha < 1$.
- In $0$, $x^{1 - \alpha} \to 0$ se $\alpha < 1$ (convergenza, con valore $\tfrac{1}{1 - \alpha}$) e $\to +\infty$ se $\alpha > 1$.
- Per $\alpha = 1$ la primitiva è $\ln x$, che diverge sia a $+\infty$ sia a $0^+$.

Il caso $\alpha = 1$ è il confine: $\tfrac{1}{x}$ non è integrabile né all'infinito né vicino a 0. All'infinito servono funzioni che vanno a zero **più in fretta** di $\tfrac{1}{x}$; vicino a 0 funzioni che esplodono **più lentamente** di $\tfrac{1}{x}$.

---

## 4. Criteri di convergenza

Quando una primitiva non è calcolabile (o è scomoda), si confronta la funzione con una di cui si conosce il comportamento. I criteri valgono per funzioni **non negative**; li scriviamo su $[a, +\infty)$, ma valgono allo stesso modo per gli integrali di funzioni illimitate.

!!! tip "Criterio del confronto"
    Se $0 \leq f(x) \leq g(x)$ per $x \geq a$:

    - se $\int_a^{+\infty} g$ converge, allora converge anche $\int_a^{+\infty} f$;
    - se $\int_a^{+\infty} f$ diverge, allora diverge anche $\int_a^{+\infty} g$.

Il motivo: per $f \geq 0$ la funzione $k \mapsto \int_a^k f$ è crescente, quindi ha sempre limite (finito o $+\infty$); se è maggiorata da una quantità finita, il limite è finito.

!!! tip "Criterio del confronto asintotico"
    Se $f, g > 0$ e $f \sim g$ per $x \to +\infty$ (o, più in generale, $\tfrac{f}{g} \to l \in (0, +\infty)$), allora $\int_a^{+\infty} f$ e $\int_a^{+\infty} g$ hanno lo **stesso carattere**: convergono entrambi o divergono entrambi.

In pratica si cerca un asintotico di $f$ della forma $\tfrac{c}{x^\alpha}$ e si confronta con gli integrali campione.

!!! tip "Convergenza assoluta"
    Se $\int_a^{+\infty}|f|$ converge, allora converge anche $\int_a^{+\infty} f$. Serve per le funzioni che cambiano segno.

### Esempi svolti

**1.** $\displaystyle\int_1^{+\infty}\frac{x + 1}{x^3 + 2}\,dx$: per $x \to +\infty$, $\dfrac{x + 1}{x^3 + 2} \sim \dfrac{1}{x^2}$. Poiché $\alpha = 2 > 1$, **converge**.

**2.** $\displaystyle\int_1^{+\infty}\frac{dx}{\sqrt{x + x^2}}$: $\dfrac{1}{\sqrt{x^2 + x}} \sim \dfrac{1}{x}$, con $\alpha = 1$: **diverge**.

**3.** $\displaystyle\int_0^1\frac{dx}{x + \sqrt{x}}$: vicino a $0$, $x = o(\sqrt{x})$ e la funzione è $\sim \dfrac{1}{\sqrt{x}}$, con $\alpha = \tfrac{1}{2} < 1$: **converge**.

**4.** $\displaystyle\int_1^{+\infty}\frac{\sin x}{x^2}\,dx$: la funzione cambia segno, ma $\left|\dfrac{\sin x}{x^2}\right| \leq \dfrac{1}{x^2}$, che è integrabile. Converge assolutamente, quindi **converge**.


!!! info "Approfondimento: integrali campione con il logaritmo"
    Un caso che compare spesso nei confronti è

    $$
    \int \frac{dx}{x^p\,|\ln x|^q}, \qquad p, q \in \mathbb{R},
    $$

    con tre punti delicati: $0^+$, $1$ (dove $\ln x = 0$) e $+\infty$. Va studiato separatamente vicino a ciascuno.

    | Vicino a | Converge se | Diverge se |
    | --- | --- | --- |
    | $0^+$ | $p < 1$ (per ogni $q$), oppure $p = 1$ e $q > 1$ | $p > 1$, oppure $p = 1$ e $q \leq 1$ |
    | $1$ | $q < 1$ (per ogni $p$) | $q \geq 1$ |
    | $+\infty$ | $p > 1$ (per ogni $q$), oppure $p = 1$ e $q > 1$ | $p < 1$, oppure $p = 1$ e $q \leq 1$ |

    *Perché.* Vicino a $1$ vale $\ln x \sim x - 1$ e $x^p \to 1$, quindi la funzione è $\sim \frac{1}{|x - 1|^q}$: conta solo $q$. Per $p = 1$ la sostituzione $t = \ln x$ trasforma $\frac{dx}{x\,|\ln x|^q}$ in $\frac{dt}{|t|^q}$, con $t \to \pm\infty$: converge per $q > 1$. Per $p \neq 1$ il logaritmo, che cresce più lentamente di qualsiasi potenza, non cambia il verdetto della potenza $x^p$: per esempio all'infinito con $p > 1$ si sceglie $1 < s < p$ e si usa $\frac{1}{x^p|\ln x|^q} \leq \frac{1}{x^s}$ per $x$ abbastanza grande.

    Sull'intervallo $(0, +\infty)$ intero l'integrale non converge **mai**: per i due estremi servirebbe $p = 1$ e $q > 1$, ma vicino a $1$ serve $q < 1$.

---

## Esercizi

1. $\displaystyle\int_0^{+\infty}e^{-3x}\,dx$ e $\displaystyle\int_0^{+\infty}x e^{-x}\,dx$.

    ??? question "Soluzione"
        $\left[-\tfrac{1}{3}e^{-3x}\right]_0^k \to \tfrac{1}{3}$. Per parti, una primitiva di $xe^{-x}$ è $-(x + 1)e^{-x}$: $\big[-(x + 1)e^{-x}\big]_0^k \to 0 + 1 = 1$.

2. $\displaystyle\int_2^{+\infty}\frac{dx}{x\ln^2 x}$.

    ??? question "Soluzione"
        Con $t = \ln x$: primitiva $-\dfrac{1}{\ln x}$. $\left[-\dfrac{1}{\ln x}\right]_2^k \to 0 + \dfrac{1}{\ln 2}$. Converge a $\dfrac{1}{\ln 2}$ (a differenza di $\int\frac{dx}{x\ln x}$).

3. Dire per quali $\alpha > 0$ converge $\displaystyle\int_1^{+\infty}\frac{x^2 + 3}{x^{\alpha} + x}\,dx$.

    ??? question "Soluzione"
        Se $\alpha > 1$ il denominatore è $\sim x^\alpha$ e la funzione $\sim \dfrac{1}{x^{\alpha - 2}}$: converge se $\alpha - 2 > 1$, cioè $\alpha > 3$. Se $\alpha \leq 1$ il denominatore è $\sim x$ (o $2x$) e la funzione cresce come $x$: diverge. Risposta: $\alpha > 3$.

4. $\displaystyle\int_0^{2}\frac{dx}{\sqrt{2 - x}}$.

    ??? question "Soluzione"
        Problema in $x = 2$. Primitiva $-2\sqrt{2 - x}$: $\lim_{k\to 2^-}\big[-2\sqrt{2 - x}\big]_0^k = 0 + 2\sqrt{2} = 2\sqrt{2}$. Converge.

5. Dire se convergono: $\displaystyle\int_1^{+\infty}\frac{\sin^2 x}{x^2}\,dx$; $\ \displaystyle\int_0^{1}\frac{e^x}{x}\,dx$; $\ \displaystyle\int_0^{1}\frac{\sin x}{x^{3/2}}\,dx$.

    ??? question "Soluzione"
        Primo: $0 \leq \tfrac{\sin^2 x}{x^2} \leq \tfrac{1}{x^2}$, converge. Secondo: in $0$, $\tfrac{e^x}{x} \sim \tfrac{1}{x}$, diverge. Terzo: $\tfrac{\sin x}{x^{3/2}} \sim \tfrac{x}{x^{3/2}} = \tfrac{1}{x^{1/2}}$, con $\tfrac{1}{2} < 1$: converge.

6. Spiegare perché $\displaystyle\int_{-1}^{2}\frac{dx}{x}$ non converge, anche se «a occhio» le aree a destra e a sinistra di $0$ sembrano compensarsi.

    ??? question "Soluzione"
        La funzione è illimitata in $0$: bisogna spezzare in $\int_{-1}^0$ e $\int_0^2$, e devono convergere entrambi. Ma $\int_0^2\frac{dx}{x}$ diverge ($\alpha = 1$), quindi l'integrale non converge. Le compensazioni fra infiniti non sono ammesse.

---

!!! note "Vedi anche"
    [Successioni e loro limiti](09-successioni.md) — la stessa idea di «limite di quantità sempre più grandi» applicata a elenchi di numeri.
