# Integrazione delle funzioni razionali

Le funzioni razionali, quozienti di polinomi, sono l'unica grande classe di funzioni per cui esiste un procedimento che calcola **sempre** la primitiva. Il metodo ha tre passi: divisione fra polinomi, scomposizione in fratti semplici, integrazione dei fratti. Molti integrali con esponenziali e funzioni trigonometriche si riconducono a questo caso con le sostituzioni notevoli.

!!! note "Prerequisiti"
    [Primitive e metodi di integrazione](17-primitive.md) · [Valore assoluto e disequazioni](05-valore-assoluto-e-disequazioni.md) (scomposizione e divisione di polinomi)

---

## 1. Frazioni proprie e improprie

Si vuole calcolare

$$
\int\frac{P(x)}{S(x)}\,dx, \qquad \deg P = n, \quad \deg S = m.
$$

Come per le frazioni numeriche, la frazione si dice **propria** se $n < m$ e **impropria** se $n \geq m$. Una frazione impropria si riduce a un numero intero più una frazione propria: $\tfrac{15}{4} = 3 + \tfrac{3}{4}$. Per i polinomi si fa la **divisione**:

$$
P(x) = Q(x)\,S(x) + R(x), \quad \deg R < \deg S \qquad \Longrightarrow \qquad \frac{P(x)}{S(x)} = Q(x) + \frac{R(x)}{S(x)}.
$$

Il quoziente $Q$ è un polinomio, che si integra subito; resta la frazione propria $\tfrac{R}{S}$.

### Esempio svolto

**Testo.** Calcolare $\displaystyle\int\frac{x^3 + 2x^2 + 4}{x^2 + 1}\,dx$.

**Svolgimento.**

1. La frazione è impropria (grado 3 su grado 2). Dividendo: $x^3 + 2x^2 + 4 = (x^2 + 1)(x + 2) + (-x + 2)$.
2. Quindi $\dfrac{x^3 + 2x^2 + 4}{x^2 + 1} = x + 2 + \dfrac{2 - x}{x^2 + 1} = x + 2 + \dfrac{2}{x^2 + 1} - \dfrac{1}{2}\cdot\dfrac{2x}{x^2 + 1}$.
3. Si integra termine a termine.

**Risultato.** $\dfrac{x^2}{2} + 2x + 2\arctan x - \dfrac{1}{2}\ln(1 + x^2) + c$.

---

## 2. La scomposizione in fratti semplici

D'ora in poi $\tfrac{P}{S}$ è propria. Si fattorizza il denominatore in fattori di primo grado (radici reali, eventualmente multiple) e fattori di secondo grado **irriducibili** (con discriminante $\Delta < 0$):

$$
S(x) = (x - x_1)^{a}\,(x - x_2)^{b}\cdots(x^2 + p_1x + q_1)\,(x^2 + p_2 x + q_2)\cdots
$$

!!! tip "Da ricordare"
    A ogni fattore del denominatore corrispondono dei **fratti semplici**:

    | Fattore di $S$ | Fratti corrispondenti |
    | --- | --- |
    | $x - x_1$ (radice semplice) | $\dfrac{A}{x - x_1}$ |
    | $(x - x_1)^a$ (radice multipla) | $\dfrac{A_1}{x - x_1} + \dfrac{A_2}{(x - x_1)^2} + \dots + \dfrac{A_a}{(x - x_1)^a}$ |
    | $x^2 + px + q$, $\Delta < 0$ | $\dfrac{Cx + D}{x^2 + px + q}$ |

    La frazione è la somma di tutti i fratti, con costanti $A$, $C$, $D$... da determinare.

Esempio di impostazione:

$$
\frac{5x^2 + 1}{x^2(x - 1)^3(x^2 + 1)} = \frac{A_1}{x} + \frac{A_2}{x^2} + \frac{B_1}{x - 1} + \frac{B_2}{(x - 1)^2} + \frac{B_3}{(x - 1)^3} + \frac{Cx + D}{x^2 + 1}.
$$

Il numero di costanti è sempre uguale al grado del denominatore (qui 7).

!!! info "Approfondimento"
    Qui si considerano solo fattori quadratici irriducibili **semplici**. Se un fattore quadratico compare con un esponente $r > 1$ servono anche fratti $\dfrac{C_k x + D_k}{(x^2 + px + q)^k}$ con $k = 2, \dots, r$, che si integrano con formule ricorsive.

### 2.1 Come si trovano le costanti

**Metodo generale (principio di identità dei polinomi).** Si riducono i fratti allo stesso denominatore $S$ e si uguagliano i coefficienti delle stesse potenze di $x$ nei numeratori: si ottiene un sistema lineare.

**Metodo della copertura (radici semplici).** Per il coefficiente $A$ di $\tfrac{A}{x - x_1}$, si moltiplica tutto per $(x - x_1)$ e si pone $x = x_1$: tutti gli altri fratti si annullano. In pratica: si «copre» il fattore $(x - x_1)$ nella frazione e si calcola il resto in $x_1$.

**Radici multiple.** La copertura dà solo il coefficiente della potenza più alta. Gli altri si trovano sostituendo valori particolari di $x$, oppure con un limite: moltiplicando per $x$ e facendo tendere $x \to +\infty$.

---

## 3. Integrazione dei fratti semplici

!!! tip "Da ricordare"
    1. $\displaystyle\int\frac{A}{x - x_0}\,dx = A\ln|x - x_0| + c$.
    2. $\displaystyle\int\frac{A}{(x - x_0)^h}\,dx = \frac{A}{(1 - h)(x - x_0)^{h - 1}} + c$ per $h \geq 2$ (potenza con esponente $-h$).
    3. $\displaystyle\int\frac{2x + p}{x^2 + px + q}\,dx = \ln(x^2 + px + q) + c$ (numeratore = derivata del denominatore; con $\Delta < 0$ il denominatore è sempre positivo).
    4. $\displaystyle\int\frac{dx}{x^2 + px + q}$ con $\Delta < 0$: si **completa il quadrato**, $x^2 + px + q = \left(x + \tfrac{p}{2}\right)^2 + k^2$ con $k^2 = q - \tfrac{p^2}{4} > 0$, e

        $$
        \int\frac{dx}{\left(x + \frac{p}{2}\right)^2 + k^2} = \frac{1}{k}\arctan\frac{x + \frac{p}{2}}{k} + c.
        $$

    5. $\displaystyle\int\frac{Cx + D}{x^2 + px + q}\,dx$: si scrive il numeratore come $\tfrac{C}{2}(2x + p) + \left(D - \tfrac{Cp}{2}\right)$ e si spezza nei casi 3 e 4.

**Esempio (caso 4).** $\displaystyle\int\frac{dx}{x^2 + 2x + 5}$: $x^2 + 2x + 5 = (x + 1)^2 + 4$, quindi il risultato è $\dfrac{1}{2}\arctan\dfrac{x + 1}{2} + c$.

**Esempio (caso 5).** $\displaystyle\int\frac{x + 1}{x^2 + 4x + 8}\,dx$. Si scrive $x + 1 = \tfrac{1}{2}(2x + 4) - 1$ e $x^2 + 4x + 8 = (x + 2)^2 + 4$:

$$
\frac{1}{2}\ln(x^2 + 4x + 8) - \frac{1}{2}\arctan\frac{x + 2}{2} + c.
$$

**Esempio (caso 2, con traslazione).** $\displaystyle\int\frac{2x + 3}{(x + 1)^3}\,dx$. Con $t = x + 1$: $\dfrac{2(t - 1) + 3}{t^3} = \dfrac{2}{t^2} + \dfrac{1}{t^3}$, quindi

$$
-\frac{2}{t} - \frac{1}{2t^2} + c = -\frac{2}{x + 1} - \frac{1}{2(x + 1)^2} + c.
$$

---

## 4. Esempi completi

### Esempio svolto: radici semplici

**Testo.** $\displaystyle\int\frac{x + 5}{x^2 - 1}\,dx$.

**Svolgimento.**

1. $x^2 - 1 = (x - 1)(x + 1)$: $\dfrac{x + 5}{x^2 - 1} = \dfrac{A}{x - 1} + \dfrac{B}{x + 1}$.
2. Con l'identità dei polinomi: $x + 5 = A(x + 1) + B(x - 1) = (A + B)x + (A - B)$, quindi $A + B = 1$ e $A - B = 5$, da cui $A = 3$, $B = -2$. (Con la copertura: $A = \tfrac{1 + 5}{1 + 1} = 3$, $B = \tfrac{-1 + 5}{-1 - 1} = -2$.)

**Risultato.** $3\ln|x - 1| - 2\ln|x + 1| + c$.

### Esempio svolto: tre radici semplici

**Testo.** $\displaystyle\int\frac{x + 2}{x(x - 2)(x + 1)}\,dx$.

**Svolgimento.** Con la copertura:

- $A$ (fattore $x$): $\dfrac{0 + 2}{(0 - 2)(0 + 1)} = -1$;
- $B$ (fattore $x - 2$): $\dfrac{2 + 2}{2\cdot 3} = \dfrac{2}{3}$;
- $C$ (fattore $x + 1$): $\dfrac{-1 + 2}{(-1)(-3)} = \dfrac{1}{3}$.

Controllo: il numeratore ha grado 1, due in meno del denominatore, quindi la somma $A + B + C$ (coefficiente di $x^2$ nel numeratore ricostruito) deve essere 0: $-1 + \tfrac{2}{3} + \tfrac{1}{3} = 0$.

**Risultato.** $-\ln|x| + \dfrac{2}{3}\ln|x - 2| + \dfrac{1}{3}\ln|x + 1| + c$.

### Esempio svolto: una radice doppia

**Testo.** $\displaystyle\int\frac{x + 1}{(x - 2)^2(x + 2)}\,dx$.

**Svolgimento.**

1. Impostazione: $\dfrac{A}{x - 2} + \dfrac{B}{(x - 2)^2} + \dfrac{C}{x + 2}$.
2. Copertura per $C$: $\dfrac{-2 + 1}{(-2 - 2)^2} = -\dfrac{1}{16}$. Copertura per $B$ (si copre l'intero $(x - 2)^2$): $\dfrac{2 + 1}{2 + 2} = \dfrac{3}{4}$.
3. Per $A$: si moltiplica l'identità per $x$ e si fa tendere $x \to +\infty$. A sinistra $\dfrac{x(x + 1)}{(x - 2)^2(x + 2)} \to 0$; a destra restano $A + 0 + C$. Quindi $A = -C = \tfrac{1}{16}$.
4. Si integra: il fratto con $(x - 2)^2$ dà $-\dfrac{3}{4(x - 2)}$.

**Risultato.** $\dfrac{1}{16}\ln\left|\dfrac{x - 2}{x + 2}\right| - \dfrac{3}{4(x - 2)} + c$.

### Esempio svolto: dopo una sostituzione

**Testo.** $\displaystyle\int\frac{dx}{\sin x + 2\cos x}$.

**Svolgimento.**

1. Con $t = \tan\tfrac{x}{2}$: $\displaystyle\int\frac{1}{\frac{2t}{1 + t^2} + \frac{2(1 - t^2)}{1 + t^2}}\cdot\frac{2\,dt}{1 + t^2} = \int\frac{dt}{1 + t - t^2}$.
2. $1 + t - t^2 = -(t - t_1)(t - t_2)$ con $t_{1,2} = \dfrac{1 \mp \sqrt{5}}{2}$. Scomponendo con la copertura: $\dfrac{1}{1 + t - t^2} = \dfrac{1}{\sqrt{5}}\left(\dfrac{1}{t - t_1} - \dfrac{1}{t - t_2}\right)$.
3. Integrando: $\dfrac{1}{\sqrt{5}}\ln\left|\dfrac{t - t_1}{t - t_2}\right| + c$.

**Risultato.** $\dfrac{1}{\sqrt{5}}\ln\left|\dfrac{2\tan\frac{x}{2} - 1 + \sqrt{5}}{2\tan\frac{x}{2} - 1 - \sqrt{5}}\right| + c$, su ogni intervallo in cui il denominatore dell'integranda non si annulla.

---

## Esercizi

1. $\displaystyle\int\frac{3x^2 + 2}{x^3 + x}\,dx$.

    ??? question "Soluzione"
        $x^3 + x = x(x^2 + 1)$: $\dfrac{3x^2 + 2}{x(x^2 + 1)} = \dfrac{2}{x} + \dfrac{x}{x^2 + 1}$. Integrale: $2\ln|x| + \dfrac{1}{2}\ln(x^2 + 1) + c$.

2. $\displaystyle\int\frac{x^2 + 1}{x(x - 1)^2}\,dx$.

    ??? question "Soluzione"
        $\dfrac{A}{x} + \dfrac{B}{x - 1} + \dfrac{C}{(x - 1)^2}$: $A = \tfrac{1}{1} = 1$, $C = \tfrac{2}{1} = 2$, e (moltiplicando per $x$, $x \to +\infty$) $1 = A + B$, $B = 0$. Integrale: $\ln|x| - \dfrac{2}{x - 1} + c$.

3. $\displaystyle\int\frac{2x^2 + x + 3}{(x + 1)(x^2 + 1)}\,dx$.

    ??? question "Soluzione"
        $\dfrac{A}{x + 1} + \dfrac{Cx + D}{x^2 + 1}$: $A = \tfrac{2 - 1 + 3}{2} = 2$; confrontando i coefficienti di $x^2$: $A + C = 2$, $C = 0$; termine noto: $A + D = 3$, $D = 1$. Integrale: $2\ln|x + 1| + \arctan x + c$.

4. $\displaystyle\int\frac{x^4}{x^2 + 1}\,dx$.

    ??? question "Soluzione"
        Divisione: $x^4 = (x^2 + 1)(x^2 - 1) + 1$. Integrale: $\dfrac{x^3}{3} - x + \arctan x + c$.

5. $\displaystyle\int\frac{dx}{x^2 - 6x + 13}$.

    ??? question "Soluzione"
        $\Delta < 0$; $x^2 - 6x + 13 = (x - 3)^2 + 4$: $\dfrac{1}{2}\arctan\dfrac{x - 3}{2} + c$.

6. $\displaystyle\int\frac{2x + 7}{x^2 + 2x + 2}\,dx$.

    ??? question "Soluzione"
        $2x + 7 = (2x + 2) + 5$ e $x^2 + 2x + 2 = (x + 1)^2 + 1$: $\ln(x^2 + 2x + 2) + 5\arctan(x + 1) + c$.

7. $\displaystyle\int\frac{e^{2x}}{e^{2x} - 3e^x + 2}\,dx$.

    ??? question "Soluzione"
        $t = e^x$, $dx = \tfrac{dt}{t}$: $\displaystyle\int\frac{t}{(t - 1)(t - 2)}dt = \int\left(\frac{-1}{t - 1} + \frac{2}{t - 2}\right)dt$. Risultato: $2\ln|e^x - 2| - \ln|e^x - 1| + c$.

---

!!! note "Vedi anche"
    [Integrale di Riemann e teorema fondamentale](19-integrale-definito.md) — a che cosa servono le primitive: calcolare aree.
