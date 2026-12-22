# Simboli di Landau e calcolo dei limiti

Nei limiti il confronto fra due funzioni si fa sempre con il loro **rapporto**. I simboli di Landau, $o$ piccolo, $O$ grande e $\sim$, danno un nome ai possibili esiti di questo confronto e permettono di scrivere i limiti notevoli come «formule di approssimazione». Con queste formule la maggior parte delle forme indeterminate si risolve in poche righe.

!!! note "Prerequisiti"
    [Limiti di funzioni](10-limiti-di-funzioni.md) · [Continuità](11-continuita.md)

---

## 1. Definizioni

Sia $c \in \{x_0, x_0^+, x_0^-, +\infty, -\infty\}$ e siano $f$, $g$ definite in un intorno bucato di $c$, con $g \neq 0$ vicino a $c$. Si guarda

$$
\lim_{x\to c}\frac{f(x)}{g(x)} = l.
$$

!!! tip "Da ricordare"
    | Se il limite $l$ è | si scrive | si legge |
    | --- | --- | --- |
    | $0$ | $f = o(g)$ | $f$ è **o piccolo** di $g$, cioè trascurabile rispetto a $g$ |
    | $1$ | $f \sim g$ | $f$ è **asintotica** (equivalente) a $g$ |
    | finito e $\neq 0$ | $f \asymp g$ | $f$ e $g$ hanno **lo stesso ordine di grandezza** |
    | finito (anche 0) | $f = O(g)$ | $f$ è **O grande** di $g$ |

    (Più in generale $f = O(g)$ significa che $\tfrac{f}{g}$ è limitato vicino a $c$, anche se il limite non esiste.) Il punto $c$ va sempre precisato: lo stesso confronto può dare risultati diversi in punti diversi.

Esempi:

- $\sin x \sim x$ per $x \to 0$, perché $\tfrac{\sin x}{x} \to 1$.
- $\sin x = o(\sqrt[3]{x})$ per $x \to 0$: $\dfrac{\sin x}{\sqrt[3]{x}} = \dfrac{\sin x}{x}\cdot x^{2/3} \to 0$.
- $\sin x = o(x)$ per $x \to +\infty$: $\tfrac{\sin x}{x} \to 0$. Lo stesso seno, confrontato con la stessa $x$, è asintotico per $x \to 0$ e trascurabile per $x \to +\infty$.
- $x^{10} = o(e^x)$ per $x \to +\infty$ (gerarchia degli infiniti).
- $1 - \cos x \sim \tfrac{x^2}{2}$ per $x \to 0$, quindi $1 - \cos x = O(x^2)$ e $1 - \cos x \asymp x^2$.
- $\ln x = o\left(\tfrac{1}{x^2}\right)$ per $x \to 0^+$, perché $\dfrac{\ln x}{1/x^2} = x^2\ln x \to 0$.

!!! warning "Attenzione"
    $o(g)$ non indica una funzione precisa ma **una qualsiasi** funzione trascurabile rispetto a $g$: formalmente $o(g) = \{f : f/g \to 0\}$. Per questo $o(x) - o(x)$ non fa $0$: sono due funzioni diverse, entrambe trascurabili rispetto a $x$, e la loro differenza è ancora $o(x)$.

### 1.1 Proprietà già note, riscritte

Molte definizioni dei capitoli precedenti diventano brevi con questi simboli:

| Proprietà | Con i simboli di Landau |
| --- | --- |
| $f$ limitata vicino a $c$ | $f = O(1)$ |
| $f$ infinitesima per $x \to c$ | $f = o(1)$ |
| $f$ infinita per $x \to c$ | $1 = o(f)$ |
| $f$ continua in $x_0$ | $f(x) = f(x_0) + o(1)$ per $x \to x_0$ |
| $f \sim g$ | $f = g + o(g)$ |

L'ultima riga è la più usata: due funzioni sono asintotiche quando la loro differenza è trascurabile rispetto a ciascuna di esse.

---

## 2. I limiti notevoli come sviluppi

Ogni limite notevole del tipo $\tfrac{f(x)}{g(x)} \to 1$ si riscrive come $f = g + o(g)$.

!!! tip "Da ricordare: per x → 0"
    $$
    \begin{aligned}
    \sin x &= x + o(x) & \tan x &= x + o(x) \\
    \arcsin x &= x + o(x) & \arctan x &= x + o(x) \\
    \cos x &= 1 - \frac{x^2}{2} + o(x^2) & \ln(1 + x) &= x + o(x) \\
    e^x &= 1 + x + o(x) & a^x &= 1 + x\ln a + o(x) \\
    (1 + x)^\alpha &= 1 + \alpha x + o(x) & &
    \end{aligned}
    $$

!!! warning "Attenzione"
    Nello sviluppo del coseno c'è il termine costante: $\cos x = 1 - \tfrac{x^2}{2} + o(x^2)$, perché $\cos 0 = 1$. Ciò che è asintotico a $-\tfrac{x^2}{2}$ è $\cos x - 1$, non $\cos x$.

Le formule valgono anche con un'espressione $\square(x) \to 0$ al posto di $x$: per esempio $\ln(1 + 3x^2) = 3x^2 + o(x^2)$ e $e^{\sin x} - 1 \sim \sin x \sim x$. È il [cambio di variabile](10-limiti-di-funzioni.md#33-limite-della-funzione-composta).

---

## 3. L'algebra degli o piccoli

Per $x \to 0$ e $h, k > 0$:

!!! tip "Da ricordare"
    1. $o(x^h) \pm o(x^h) = o(x^h)$;
    2. $c \cdot o(x^h) = o(x^h)$ per ogni costante $c \neq 0$;
    3. $x^k \cdot o(x^h) = o(x^{h+k})$;
    4. $o(x^h) \cdot o(x^k) = o(x^{h+k})$;
    5. $\big(o(x^h)\big)^k = o(x^{hk})$;
    6. $o(x^h) + o(x^k) = o(x^{\min\{h, k\}})$: **vince l'esponente più basso**;
    7. $o\big(o(x^h)\big) = o(x^h)$ e $o\big(x^h + o(x^h)\big) = o(x^h)$;
    8. una funzione limitata per $o(x^h)$ è $o(x^h)$.

    Per $x \to \pm\infty$ la regola 6 si rovescia: $o(x^h) + o(x^k) = o(x^{\max\{h, k\}})$.

Dimostrazioni di due regole. Ogni regola dice che una certa funzione è $o(x^p)$; per definizione bisogna mostrare che il suo rapporto con $x^p$ tende a 0.

- **Regola 3.** Sia $f = o(x^h)$, cioè $\frac{f}{x^h} \to 0$. Bisogna mostrare che $x^k f = o(x^{h+k})$. Il rapporto con $x^{h+k}$ si semplifica:

    $$
    \frac{x^k f}{x^{h+k}} = \frac{x^k}{x^k}\cdot\frac{f}{x^h} = \frac{f}{x^h} \to 0.
    $$

- **Regola 6** (con $h < k$, quindi $\min\{h, k\} = h$). Siano $f = o(x^h)$ e $g = o(x^k)$. Bisogna mostrare che $f + g = o(x^h)$. Si divide per $x^h$ e, nel secondo addendo, si moltiplica e si divide per $x^k$ per far comparire il rapporto che conosciamo:

    $$
    \frac{f + g}{x^h} = \frac{f}{x^h} + \frac{g}{x^k}\cdot\frac{x^k}{x^h} = \frac{f}{x^h} + \frac{g}{x^k}\cdot x^{k - h} \to 0 + 0 \cdot 0 = 0.
    $$

    Qui $x^{k-h} \to 0$ perché $k - h > 0$ e $x \to 0$.

Il senso della 6: vicino a 0, $x^2$ è molto più piccolo di $x$; quindi $o(x^2)$ è a maggior ragione $o(x)$. All'infinito succede il contrario.

---

## 4. Calcolo dei limiti con gli asintotici

!!! tip "Teorema (principio di sostituzione)"
    1. Se $f_1 \sim f_2$ e $g_1 \sim g_2$ per $x \to c$, allora

        $$
        \lim \frac{f_1}{g_1} = \lim\frac{f_2}{g_2}, \qquad \lim f_1 g_1 = \lim f_2 g_2
        $$

        (nel senso che se uno dei due limiti esiste, esiste anche l'altro ed è uguale).

    2. **Principio di trascurabilità**: se $f_2 = o(f_1)$ e $g_2 = o(g_1)$, allora

        $$
        \lim \frac{f_1 + f_2}{g_1 + g_2} = \lim\frac{f_1}{g_1}.
        $$

**Dimostrazione della 1.** Per ipotesi $\frac{f_1}{f_2} \to 1$ e $\frac{g_1}{g_2} \to 1$ (definizione di $\sim$); quindi anche i reciproci tendono a 1, in particolare $\frac{g_2}{g_1} \to 1$.

- *Quoziente.* Si moltiplica e si divide per $f_2$ e per $g_2$, in modo da far comparire $\frac{f_2}{g_2}$:

    $$
    \frac{f_1}{g_1} = \frac{f_1}{f_2}\cdot\frac{f_2}{g_2}\cdot\frac{g_2}{g_1}.
    $$

    (Semplificando $f_2$ e $g_2$ si ritrova il primo membro.) Il primo e il terzo fattore tendono a 1. Se $\frac{f_2}{g_2} \to L$, per l'algebra dei limiti $\frac{f_1}{g_1} \to 1 \cdot L \cdot 1 = L$. Viceversa, se esiste il limite di $\frac{f_1}{g_1}$, lo stesso ragionamento a ruoli scambiati dà quello di $\frac{f_2}{g_2}$.

- *Prodotto.* Allo stesso modo

    $$
    f_1 g_1 = \frac{f_1}{f_2}\cdot\frac{g_1}{g_2}\cdot f_2 g_2,
    $$

    e i primi due fattori tendono a 1, quindi $f_1 g_1$ e $f_2 g_2$ hanno lo stesso limite.

**Dimostrazione della 2.** Si raccolgono $f_1$ al numeratore e $g_1$ al denominatore:

$$
\frac{f_1 + f_2}{g_1 + g_2} = \frac{f_1}{g_1}\cdot\frac{1 + \frac{f_2}{f_1}}{1 + \frac{g_2}{g_1}}.
$$

(Per verificarlo basta moltiplicare: $f_1\left(1 + \frac{f_2}{f_1}\right) = f_1 + f_2$, e lo stesso al denominatore.) Per ipotesi $f_2 = o(f_1)$, cioè $\dfrac{f_2}{f_1} \to 0$, e $\dfrac{g_2}{g_1} \to 0$. Quindi il secondo fattore tende a $\frac{1 + 0}{1 + 0} = 1$, e per l'algebra dei limiti $\frac{f_1 + f_2}{g_1 + g_2}$ e $\frac{f_1}{g_1}$ hanno lo stesso limite.

In pratica: in un **prodotto** o in un **quoziente** ogni fattore si può sostituire con un suo asintotico; in una **somma** si possono buttare via i termini trascurabili rispetto agli altri.

!!! warning "Attenzione"
    Non si sostituiscono asintotici dentro una **somma** o una **differenza** quando i termini principali si cancellano. Esempio: $\lim_{x\to 0}\dfrac{\sin x - x}{x^3}$. Sostituendo $\sin x \sim x$ si otterrebbe $\tfrac{0}{x^3} = 0$, che è **sbagliato**: il limite vale $-\tfrac{1}{6}$. Quando il primo termine si cancella servono sviluppi più lunghi, che si ottengono con la [formula di Taylor](16-formula-di-taylor.md).

### Esempio svolto

**Testo.** Calcolare $\displaystyle\lim_{x \to 0}\frac{\sqrt{1 + 2x} - \sqrt[3]{1 + x}}{x + \sin x}$.

**Svolgimento.**

1. Numeratore: $(1 + 2x)^{1/2} = 1 + x + o(x)$ e $(1 + x)^{1/3} = 1 + \tfrac{x}{3} + o(x)$. La differenza è $\tfrac{2}{3}x + o(x)$: i termini costanti si cancellano, ma quelli di primo grado no.
2. Denominatore: $x + \sin x = x + x + o(x) = 2x + o(x)$.
3. Per la trascurabilità: $\dfrac{\frac{2}{3}x + o(x)}{2x + o(x)} \to \dfrac{2/3}{2}$.

**Risultato.** $\dfrac{1}{3}$.

### Esempio svolto: all'infinito

**Testo.** Calcolare $\displaystyle\lim_{x \to +\infty}\frac{x^3 + \ln^2 x - 2e^x}{e^{-x} + 4e^x - x^8}$.

**Svolgimento.** Per la gerarchia degli infiniti, al numeratore $x^3$ e $\ln^2 x$ sono $o(e^x)$; al denominatore $e^{-x} \to 0$ e $x^8 = o(e^x)$. Restano i termini dominanti: $\dfrac{-2e^x}{4e^x}$.

**Risultato.** $-\dfrac{1}{2}$.

!!! warning "Attenzione"
    Gli sviluppi della sezione 2 valgono **per $x \to 0$**. Per $x \to +\infty$ non si può scrivere $e^x = 1 + x + o(x)$: all'infinito si usa la gerarchia degli infiniti.

### Esempio svolto: una successione

**Testo.** Calcolare $\displaystyle\lim_{n\to\infty}\left(1 + \sin\frac{2}{n}\right)^n$.

**Svolgimento.** Si scrive come $e^{n\ln\left(1 + \sin\frac{2}{n}\right)}$. Poiché $\tfrac{2}{n} \to 0$: $\ln(1 + \square) \sim \square$ e $\sin\tfrac{2}{n} \sim \tfrac{2}{n}$, quindi l'esponente è asintotico a $n \cdot \tfrac{2}{n} = 2$.

**Risultato.** $e^2$.

---

## 5. Ordini di infinitesimo e di infinito

Siano $f$, $g$ **infinitesime** per $x \to c$. Il limite del rapporto $\tfrac{f}{g}$ dice chi va a zero più in fretta:

| $\lim \frac{f}{g}$ | conclusione |
| --- | --- |
| $l \neq 0$ finito | $f$ e $g$ sono infinitesimi dello **stesso ordine** |
| $0$ | $f$ è un infinitesimo di **ordine superiore** a $g$ ($f = o(g)$) |
| $\pm\infty$ | $f$ è di **ordine inferiore** a $g$ |
| non esiste | $f$ e $g$ **non sono confrontabili** |

Esempio di infinitesimi non confrontabili per $x \to 0$: $x^2$ e $x^2\left(2 + \sin\tfrac{1}{x}\right)$; il rapporto è $2 + \sin\frac{1}{x}$, che non ha limite.

Per le funzioni **infinite** le parole si scambiano: se $\tfrac{f}{g} \to \infty$, $f$ è un infinito di ordine superiore.

### 5.1 Ordine rispetto a un campione

Per misurare l'ordine si fissa un **infinitesimo campione** $\varphi$: $x - x_0$ per $x \to x_0$, $\tfrac{1}{x}$ per $x \to \pm\infty$. (Gli **infiniti campione** sono $\tfrac{1}{x - x_0}$ e $x$.)

!!! tip "Da ricordare"
    $f$ è infinitesima di **ordine $\alpha > 0$** rispetto a $\varphi$ se

    $$
    \lim_{x\to c}\frac{f(x)}{\varphi(x)^\alpha} = l \neq 0 \ \text{finito}.
    $$

    In tal caso $f \sim l\,\varphi^\alpha$, e $l\,\varphi^\alpha$ si chiama **parte principale** di $f$.

!!! warning "Attenzione"
    Se $\alpha$ non è intero, $(x - x_0)^\alpha$ in generale ha senso solo per $x > x_0$. In quel caso si considera solo il limite destro, oppure si prende come campione il valore assoluto: $|x - x_0|$ (e $\tfrac{1}{|x|}$ all'infinito). Con $\alpha$ intero il valore assoluto non va messo: per $x \to 0$ il rapporto $\tfrac{\sin x}{x}$ tende a 1, mentre $\tfrac{\sin x}{|x|}$ tende a 1 da destra e a $-1$ da sinistra, quindi non ha limite.

Esempi per $x \to 0$:

- $\sin^2 x$ ha ordine 2: $\sin^2 x \sim x^2$.
- $1 - \cos^2(3x) = \sin^2(3x) \sim 9x^2$: ordine 2, parte principale $9x^2$.
- $\sqrt{\cos x} - 1 = \left(1 - \tfrac{x^2}{2} + o(x^2)\right)^{1/2} - 1 \sim -\tfrac{x^2}{4}$: ordine 2.
- $e^{x^\alpha} - \cos x$ (con $\alpha > 0$ e $x \to 0^+$) è $x^\alpha + \tfrac{x^2}{2} + o(x^\alpha) + o(x^2)$: ordine $\alpha$ se $\alpha < 2$, ordine 2 se $\alpha > 2$; se $\alpha = 2$ la parte principale è $\tfrac{3}{2}x^2$.

---

## Esercizi

Tutti i limiti sono per $x \to 0$, salvo indicazione diversa.

1. $\displaystyle\lim \frac{x^2 + 2x}{e^{3x} - 1}$.

    ??? question "Soluzione"
        Numeratore $\sim 2x$, denominatore $\sim 3x$: limite $\tfrac{2}{3}$.

2. $\displaystyle\lim \frac{\ln(1 + 5x) - \tan(2x)}{x}$.

    ??? question "Soluzione"
        $\ln(1 + 5x) = 5x + o(x)$, $\tan 2x = 2x + o(x)$: numeratore $3x + o(x)$, limite $3$.

3. $\displaystyle\lim\frac{1 - \cos(4x)}{x\sin x}$.

    ??? question "Soluzione"
        $1 - \cos 4x \sim \tfrac{16x^2}{2} = 8x^2$, $x\sin x \sim x^2$: limite $8$.

4. $\displaystyle\lim\frac{\sqrt{1 + 2x^2} - 1}{1 - \cos x}$.

    ??? question "Soluzione"
        $\sqrt{1 + 2x^2} - 1 \sim \tfrac{1}{2}\cdot 2x^2 = x^2$, $1 - \cos x \sim \tfrac{x^2}{2}$: limite $2$.

5. $\displaystyle\lim\frac{\sqrt[3]{1 + 6x} - 1}{\sin(3x)}$.

    ??? question "Soluzione"
        $\sqrt[3]{1 + 6x} - 1 \sim \tfrac{6x}{3} = 2x$, $\sin 3x \sim 3x$: limite $\tfrac{2}{3}$.

6. $\displaystyle\lim\frac{e^{2x^2} - 1}{x\ln(1 + 3x)}$.

    ??? question "Soluzione"
        $e^{2x^2} - 1 \sim 2x^2$, $x\ln(1 + 3x) \sim 3x^2$: limite $\tfrac{2}{3}$.

7. $\displaystyle\lim\frac{x\sin(3x)}{1 - \cos(2x)}$.

    ??? question "Soluzione"
        Numeratore $\sim 3x^2$, denominatore $\sim 2x^2$: limite $\tfrac{3}{2}$.

8. $\displaystyle\lim\frac{\ln(1 + 3x^2)}{x^2 + \sin x}$.

    ??? question "Soluzione"
        Numeratore $\sim 3x^2$; denominatore $x^2 + x + o(x) \sim x$. Il rapporto è $\sim 3x \to 0$.

9. $\displaystyle\lim\frac{\ln(1 + \sin^3 x)}{e^{4\tan^3 x} - 1}$.

    ??? question "Soluzione"
        Numeratore $\sim \sin^3 x \sim x^3$, denominatore $\sim 4\tan^3 x \sim 4x^3$: limite $\tfrac{1}{4}$.

10. $\displaystyle\lim\frac{\ln(\cos 2x)}{x^2}$.

    ??? question "Soluzione"
        $\ln(\cos 2x) = \ln\big(1 + (\cos 2x - 1)\big) \sim \cos 2x - 1 \sim -\tfrac{(2x)^2}{2} = -2x^2$: limite $-2$.

11. $\displaystyle\lim\frac{3^x - 1}{x + \tan x}$.

    ??? question "Soluzione"
        $3^x - 1 \sim x\ln 3$, $x + \tan x \sim 2x$: limite $\tfrac{\ln 3}{2}$.

12. $\displaystyle\lim_{x\to 2}\frac{\sqrt{x + 7} - 3}{x - 2}$.

    ??? question "Soluzione"
        Con $t = x - 2 \to 0$: $\sqrt{9 + t} - 3 = 3\left(\sqrt{1 + \tfrac{t}{9}} - 1\right) \sim 3\cdot\tfrac{t}{18} = \tfrac{t}{6}$. Limite $\tfrac{1}{6}$.

13. Trovare ordine e parte principale per $x \to 0$ di $\sqrt{9 - 2x^2} - 3$ e di $(1 + x)^5 - \cos\big(\ln(1 + 3x)\big)$.

    ??? question "Soluzione"
        $\sqrt{9 - 2x^2} - 3 = 3\left(\sqrt{1 - \tfrac{2x^2}{9}} - 1\right) \sim -\tfrac{x^2}{3}$: ordine 2. Per la seconda: $(1 + x)^5 = 1 + 5x + o(x)$ e $\cos(\ln(1 + 3x)) = 1 + O(x^2)$, quindi la differenza è $5x + o(x)$: ordine 1, parte principale $5x$.

14. Trovare la parte principale per $x \to 1$ di $\ln\big(\sqrt{x + 3} - 1\big)$.

    ??? question "Soluzione"
        Con $t = x - 1$: $\sqrt{4 + t} - 1 = 1 + \left(\sqrt{4 + t} - 2\right)$ e $\sqrt{4 + t} - 2 \sim \tfrac{t}{4}$. Quindi $\ln(1 + \square) \sim \square \sim \tfrac{x - 1}{4}$: ordine 1.

15. Per $x \to +\infty$, trovare un asintotico di $\dfrac{\sqrt{x^2 + 3} - \sqrt{x^2 + 2x}}{x}$.

    ??? question "Soluzione"
        $\sqrt{x^2 + 3} - \sqrt{x^2 + 2x} = \dfrac{3 - 2x}{\sqrt{x^2 + 3} + \sqrt{x^2 + 2x}} \to \dfrac{-2}{2} = -1$. Quindi la funzione è $\sim -\tfrac{1}{x}$.

16. Siano $f = o(x)$ e $g = o(x^4)$ per $x \to +\infty$. Che cosa si può dire di $\displaystyle\lim_{x\to+\infty}\frac{f + 3g}{x^2}$?

    ??? question "Soluzione"
        $\tfrac{f}{x^2} = \tfrac{f}{x}\cdot\tfrac{1}{x} \to 0$. Ma $\tfrac{g}{x^2}$ non è determinato: con $g = x$ tende a 0, con $g = x^2$ a 1, con $g = x^3$ a $+\infty$ (e tutte sono $o(x^4)$). Il limite può essere $0$, $3$, $+\infty$...: non si può calcolare. In generale, per $x \to +\infty$, $f = o(x^k) \Rightarrow f = o(x^{k+1})$, ma non il viceversa.

17. $\displaystyle\lim_{x\to+\infty}\frac{2^x + x^4}{3^x\ln x}$.

    ??? question "Soluzione"
        Numeratore $\sim 2^x$. Il rapporto è $\sim\left(\tfrac{2}{3}\right)^x\dfrac{1}{\ln x} \to 0$.

---

!!! note "Vedi anche"
    [Formula di Taylor](16-formula-di-taylor.md) — sviluppi di ordine qualsiasi, per i limiti in cui i primi termini si cancellano.
