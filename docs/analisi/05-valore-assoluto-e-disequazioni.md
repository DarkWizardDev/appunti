# Valore assoluto e disequazioni

Risolvere una disequazione vuol dire descrivere un insieme di numeri reali, quasi sempre come unione di intervalli. Il capitolo raccoglie le proprietà del valore assoluto e i metodi per tutti i tipi di disequazioni che servono nei capitoli successivi: polinomiali, fratte, con valori assoluti, irrazionali, esponenziali e logaritmiche.

!!! note "Prerequisiti"
    [Insiemi numerici e numeri reali](03-numeri-reali.md) · [Intervalli, estremo superiore e inferiore](04-estremo-superiore.md)

---

## 1. Il valore assoluto

!!! tip "Da ricordare"
    $$
    |x| = \begin{cases} x & \text{se } x \geq 0 \\ -x & \text{se } x < 0 \end{cases}
    \qquad\qquad |x| = \max\{x, -x\} = \sqrt{x^2}
    $$

Geometricamente $|x|$ è la **distanza** di $x$ da $0$ sulla retta, e $|x - y|$ la distanza fra $x$ e $y$.

!!! warning "Attenzione"
    $\sqrt{x^2} = |x|$, non $x$: per esempio $\sqrt{(-3)^2} = \sqrt{9} = 3$.

### 1.1 Proprietà

Per ogni $x, y \in \mathbb{R}$ e $k \geq 0$:

1. $|x| \geq 0$, e $|x| = 0$ se e solo se $x = 0$;
2. $-|x| \leq x \leq |x|$;
3. $|x y| = |x|\,|y|$;
4. $|x| \leq k \iff -k \leq x \leq k$;
5. $|x| \geq k \iff x \leq -k \ \lor \ x \geq k$.

La 4 dice che i punti a distanza al più $k$ da 0 formano l'intervallo $[-k, k]$; più in generale $|x - x_0| < r \iff x_0 - r < x < x_0 + r$, l'intervallo di centro $x_0$ e raggio $r$.

### 1.2 Disuguaglianza triangolare

!!! tip "Da ricordare"
    $$
    |x + y| \leq |x| + |y| \qquad\qquad \big|\,|x| - |y|\,\big| \leq |x - y|
    $$

Il nome viene dalla geometria: in un triangolo un lato non supera la somma degli altri due. Sulla retta, $|x + y| = |x| + |y|$ quando $x$ e $y$ hanno lo stesso segno (o uno dei due è nullo); quando hanno segni opposti si compensano in parte e $|x + y|$ è strettamente più piccolo. Per esempio $|3 + (-5)| = 2$, mentre $|3| + |-5| = 8$.

Le dimostrazioni usano solo le proprietà 2 e 4. Conviene prima vedere perché queste due sono vere.

**Perché vale la proprietà 2.** Si separano i due casi della definizione.

- Se $x \geq 0$, allora $|x| = x$. La disuguaglianza $x \leq |x|$ diventa $x \leq x$, che è vera. Inoltre $-|x| = -x \leq 0 \leq x$, quindi anche $-|x| \leq x$.
- Se $x < 0$, allora $|x| = -x$, cioè $-|x| = x$. La disuguaglianza $-|x| \leq x$ diventa $x \leq x$, che è vera. Inoltre $x < 0 < -x = |x|$, quindi anche $x \leq |x|$.

In parole: $x$ coincide con uno dei due numeri $|x|$ e $-|x|$, e quindi sta sempre fra i due.

**Perché vale la proprietà 4.** Si dimostrano le due frecce separatamente.

- ($\Rightarrow$) Sia $|x| \leq k$. Per la proprietà 2, $x \leq |x|$, e quindi $x \leq k$. Sempre per la proprietà 2, $x \geq -|x|$; e da $|x| \leq k$, cambiando segno a entrambi i membri (il verso si rovescia), si ha $-|x| \geq -k$. Quindi $x \geq -k$.
- ($\Leftarrow$) Sia $-k \leq x \leq k$. Se $x \geq 0$, allora $|x| = x \leq k$. Se $x < 0$, allora $|x| = -x$; da $-k \leq x$, cambiando segno, si ha $-x \leq k$, cioè $|x| \leq k$.

**Dimostrazione della prima disuguaglianza.**

1. Si scrive la proprietà 2 per $x$ e per $y$:

    $$
    -|x| \leq x \leq |x|, \qquad\qquad -|y| \leq y \leq |y|.
    $$

2. Due disuguaglianze con lo stesso verso si possono sommare membro a membro: se $a \leq b$ e $c \leq d$, allora $a + c \leq b + d$. Si sommano fra loro le parti di sinistra, quelle centrali e quelle di destra:

    $$
    -|x| - |y| \leq x + y \leq |x| + |y|, \qquad\text{cioè}\qquad -\big(|x| + |y|\big) \leq x + y \leq |x| + |y|.
    $$

3. Questa è la forma $-k \leq t \leq k$ della proprietà 4, con $t = x + y$ e $k = |x| + |y|$ (che è $\geq 0$). La proprietà 4 dice che equivale a $|t| \leq k$, cioè

    $$
    |x + y| \leq |x| + |y|. \qquad\square
    $$

**Dimostrazione della seconda disuguaglianza.** La tesi $\big|\,|x| - |y|\,\big| \leq |x - y|$ ha la forma $|t| \leq k$, con $t = |x| - |y|$ e $k = |x - y|$. Per la proprietà 4 equivale a una coppia di disuguaglianze:

$$
\text{(a)}\ \ |x| - |y| \leq |x - y| \qquad\text{e}\qquad \text{(b)}\ \ -|x - y| \leq |x| - |y|.
$$

Si dimostrano una alla volta, usando la prima disuguaglianza.

1. *Disuguaglianza (a).* Il trucco è scrivere $x$ come somma di due numeri: $x = (x - y) + y$. Applicando la prima disuguaglianza ai due numeri $x - y$ e $y$:

    $$
    |x| = \big|(x - y) + y\big| \leq |x - y| + |y|.
    $$

    Sottraendo $|y|$ a entrambi i membri si ottiene $|x| - |y| \leq |x - y|$, che è la (a).

2. *Disuguaglianza (b).* Si ripete lo stesso ragionamento scambiando i ruoli di $x$ e $y$. Da $y = (y - x) + x$:

    $$
    |y| = \big|(y - x) + x\big| \leq |y - x| + |x|, \qquad\text{cioè}\qquad |y| - |x| \leq |y - x|.
    $$

    Ora $|y - x| = |x - y|$, perché $y - x = -(x - y)$ e per la proprietà 3 $|-(x - y)| = |-1|\,|x - y| = |x - y|$. Quindi $|y| - |x| \leq |x - y|$. Cambiando segno a entrambi i membri (il verso si rovescia) si ottiene $|x| - |y| \geq -|x - y|$, che è la (b).

3. Le due disuguaglianze insieme dicono che $-|x - y| \leq |x| - |y| \leq |x - y|$, e per la proprietà 4 questo è proprio $\big|\,|x| - |y|\,\big| \leq |x - y|$. $\square$

!!! info "Approfondimento"
    La prima disuguaglianza si può dimostrare anche con i quadrati. I due membri sono non negativi, quindi stanno nello stesso ordine dei loro quadrati (lo stesso fatto usato nel [paragrafo 4.2](#42-confronto-fra-due-valori-assoluti)). Usando $|a|^2 = a^2$:

    $$
    |x + y|^2 = x^2 + 2xy + y^2, \qquad \big(|x| + |y|\big)^2 = x^2 + 2|x|\,|y| + y^2.
    $$

    La differenza fra il secondo e il primo è $2\big(|xy| - xy\big)$, che è $\geq 0$ per la proprietà 2 applicata al numero $xy$. Si vede anche quando vale l'uguaglianza: esattamente quando $xy = |xy|$, cioè quando $xy \geq 0$, ossia $x$ e $y$ hanno lo stesso segno (o almeno uno dei due è nullo).

---

## 2. Disequazioni polinomiali

Il metodo generale: si porta tutto a primo membro, si **scompone** il polinomio in fattori di primo e secondo grado e si studia il **segno di ciascun fattore**. Il segno del prodotto si legge in una tabella.

### Esempio svolto: raccoglimento parziale

**Testo.** Risolvere $3x^3 - 2x^2 - 3x + 2 < 0$.

**Svolgimento.**

1. Raccoglimento parziale: $x^2(3x - 2) - (3x - 2) = (3x - 2)(x^2 - 1) = (3x - 2)(x - 1)(x + 1)$.
2. Zeri dei fattori: $x = -1$, $x = \tfrac{2}{3}$, $x = 1$.
3. Tabella dei segni:

    | | $x < -1$ | $-1 < x < \tfrac{2}{3}$ | $\tfrac{2}{3} < x < 1$ | $x > 1$ |
    | --- | --- | --- | --- | --- |
    | $x + 1$ | − | + | + | + |
    | $3x - 2$ | − | − | + | + |
    | $x - 1$ | − | − | − | + |
    | prodotto | − | + | − | + |

**Risultato.** $x < -1$ oppure $\tfrac{2}{3} < x < 1$, cioè $S = (-\infty, -1) \cup (\tfrac{2}{3}, 1)$.

!!! tip "Da ricordare"
    Controllo rapido: un polinomio di grado $n$ con coefficiente direttivo positivo è positivo per $x$ molto grande; procedendo verso sinistra il segno cambia a ogni zero semplice. Il valore in $x = 0$ (qui $+2$) è un secondo controllo: $0 \in (-1, \tfrac{2}{3})$ e lì il polinomio è positivo.

!!! warning "Attenzione"
    La soluzione è un'unione di intervalli, non un intervallo: fra $-1$ e $\tfrac{2}{3}$ c'è un «buco».

### 2.1 Biquadratiche

Si pone $t = x^2$.

**Esempio.** $x^4 - 13x^2 + 36 > 0$. Con $t = x^2$: $t^2 - 13t + 36 > 0$, cioè $(t - 4)(t - 9) > 0$, che dà $t < 4$ oppure $t > 9$. Tornando a $x$: $x^2 < 4 \iff -2 < x < 2$; $x^2 > 9 \iff x < -3 \lor x > 3$.

$$
S = (-\infty, -3) \cup (-2, 2) \cup (3, +\infty).
$$

### 2.2 Raccogliere una potenza di x

**Esempio.** $-x^4 + 2x^3 + 8x^2 \leq 0$. Si raccoglie $-x^2$: $-x^2(x^2 - 2x - 8) \leq 0$, cioè, cambiando segno e verso,

$$
x^2 (x - 4)(x + 2) \geq 0.
$$

Il fattore $x^2$ è sempre $\geq 0$ e si annulla solo in $0$. Quindi la disuguaglianza vale dove $(x - 4)(x + 2) \geq 0$, cioè $x \leq -2$ o $x \geq 4$, **e inoltre** in $x = 0$, dove il prodotto è $0$.

$$
S = (-\infty, -2] \cup \{0\} \cup [4, +\infty).
$$

!!! warning "Attenzione"
    Nelle disequazioni con $\geq$ o $\leq$, un fattore al quadrato non si può semplicemente «buttare via»: si perderebbero i punti in cui si annulla. Conviene annotare subito $x = 0$ fra le soluzioni.

### 2.3 Divisione fra polinomi

Se non si vedono raccoglimenti, si cerca un divisore (con la regola di Ruffini o con la divisione).

**Esempio.** $x^4 + 2x^3 - 14x^2 + 2x - 15 > 0$. Dividendo per $x^2 + 1$ il resto è nullo:

$$
x^4 + 2x^3 - 14x^2 + 2x - 15 = (x^2 + 1)(x^2 + 2x - 15) = (x^2 + 1)(x + 5)(x - 3).
$$

Il fattore $x^2 + 1$ è sempre positivo, quindi conta solo $(x + 5)(x - 3) > 0$: $S = (-\infty, -5) \cup (3, +\infty)$.

---

## 3. Disequazioni fratte e sistemi

Per $\dfrac{N(x)}{D(x)} \geq 0$:

1. si impone $D(x) \neq 0$ (**campo di esistenza**);
2. si studiano separatamente il segno del numeratore e del denominatore;
3. si combinano i segni nella tabella.

!!! warning "Attenzione"
    Non si moltiplica per il denominatore come in un'equazione: il suo segno non è noto, e moltiplicando per un numero negativo il verso si inverte.

**Esempio.** $\dfrac{x^2 - 1}{x^2 - 4x} \geq 0$. Numeratore $\geq 0$ per $x \leq -1$ o $x \geq 1$; denominatore $x(x - 4) > 0$ per $x < 0$ o $x > 4$, nullo in $0$ e $4$ (esclusi).

| | $x < -1$ | $-1 < x < 0$ | $0 < x < 1$ | $1 < x < 4$ | $x > 4$ |
| --- | --- | --- | --- | --- | --- |
| $N$ | + | − | − | + | + |
| $D$ | + | + | − | − | + |
| $N/D$ | + | − | + | − | + |

$S = (-\infty, -1] \cup (0, 1] \cup (4, +\infty)$: gli zeri del numeratore sono inclusi, quelli del denominatore no.

In un **sistema** di disequazioni si risolve ciascuna e si fa l'**intersezione** delle soluzioni.

---

## 4. Disequazioni con valori assoluti

### 4.1 I casi base

Con $B$ espressione qualsiasi:

!!! tip "Da ricordare"
    - $|A| < B \iff -B < A < B$ (se $B \leq 0$ non ci sono soluzioni, e il sistema lo dice da solo);
    - $|A| > B \iff A < -B \ \lor\ A > B$ (se $B < 0$ è sempre vera dove $A$ esiste).

**Esempio.** $|3x - 2| \leq x + 4 \iff -x - 4 \leq 3x - 2 \leq x + 4$. Dalla prima $4x \geq -2$, cioè $x \geq -\tfrac{1}{2}$; dalla seconda $2x \leq 6$, cioè $x \leq 3$. $\ S = [-\tfrac{1}{2}, 3]$.

### 4.2 Confronto fra due valori assoluti

Due quantità non negative stanno nello stesso ordine dei loro quadrati, quindi si può elevare al quadrato.

**Esempio.** $|x - 2| > |2x + 1|$. Elevando al quadrato:

$$
x^2 - 4x + 4 > 4x^2 + 4x + 1 \iff 3x^2 + 8x - 3 < 0 \iff (3x - 1)(x + 3) < 0,
$$

quindi $S = (-3, \tfrac{1}{3})$. In alternativa si possono disegnare i due grafici a «V» e vedere dove il primo sta sopra il secondo.

### 4.3 Discussione grafica

<figure>
<svg viewBox="0 0 440 240" width="440" role="img" aria-label="Grafico di y uguale al valore assoluto di valore assoluto di x meno 2, con le rette y = 1 e y = 2" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="175.4" x2="422.0" y2="175.4" stroke-width="1"/>
    <line x1="220.0" y1="218.0" x2="220.0" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 416.0 171.4 L 422.0 175.4 L 416.0 179.4"/>
    <path stroke-width="1" d="M 216.0 24.0 L 220.0 18.0 L 224.0 24.0"/>
    <path stroke-width="2.2" d="M 30.0 64.6 L 30.9 65.5 L 31.9 66.4 L 32.9 67.3 L 33.8 68.2 L 34.7 69.1 L 35.7 70.0 L 36.7 70.9 L 37.6 71.8 L 38.5 72.7 L 39.5 73.6 L 40.5 74.5 L 41.4 75.4 L 42.4 76.3 L 43.3 77.2 L 44.2 78.1 L 45.2 79.0 L 46.2 79.9 L 47.1 80.8 L 48.0 81.7 L 49.0 82.6 L 50.0 83.5 L 50.9 84.4 L 51.8 85.3 L 52.8 86.2 L 53.8 87.1 L 54.7 88.0 L 55.6 88.9 L 56.6 89.8 L 57.6 90.7 L 58.5 91.6 L 59.5 92.5 L 60.4 93.4 L 61.3 94.3 L 62.3 95.2 L 63.2 96.1 L 64.2 97.0 L 65.1 97.9 L 66.1 98.8 L 67.1 99.7 L 68.0 100.6 L 68.9 101.5 L 69.9 102.4 L 70.8 103.3 L 71.8 104.2 L 72.8 105.1 L 73.7 106.0 L 74.7 106.9 L 75.6 107.8 L 76.5 108.7 L 77.5 109.6 L 78.4 110.5 L 79.4 111.4 L 80.3 112.3 L 81.3 113.2 L 82.2 114.1 L 83.2 115.0 L 84.2 115.9 L 85.1 116.8 L 86.0 117.7 L 87.0 118.6 L 87.9 119.5 L 88.9 120.4 L 89.8 121.3 L 90.8 122.2 L 91.8 123.1 L 92.7 124.0 L 93.6 124.9 L 94.6 125.8 L 95.5 126.7 L 96.5 127.6 L 97.5 128.5 L 98.4 129.4 L 99.3 130.3 L 100.3 131.2 L 101.2 132.1 L 102.2 133.0 L 103.2 133.9 L 104.1 134.8 L 105.0 135.7 L 106.0 136.6 L 106.9 137.5 L 107.9 138.4 L 108.8 139.3 L 109.8 140.2 L 110.8 141.1 L 111.7 142.0 L 112.7 142.9 L 113.6 143.8 L 114.5 144.7 L 115.5 145.6 L 116.5 146.5 L 117.4 147.4 L 118.4 148.3 L 119.3 149.2 L 120.2 150.1 L 121.2 151.0 L 122.2 151.9 L 123.1 152.8 L 124.1 153.7 L 125.0 154.6 L 126.0 155.5 L 126.9 156.4 L 127.9 157.3 L 128.8 158.2 L 129.8 159.1 L 130.7 160.0 L 131.7 160.9 L 132.6 161.8 L 133.6 162.7 L 134.5 163.6 L 135.4 164.5 L 136.4 165.4 L 137.4 166.3 L 138.3 167.2 L 139.2 168.1 L 140.2 169.0 L 141.1 169.9 L 142.1 170.8 L 143.1 171.7 L 144.0 172.6 L 145.0 173.5 L 145.9 174.4 L 146.8 175.3 L 147.8 174.6 L 148.8 173.7 L 149.7 172.8 L 150.7 171.9 L 151.6 171.0 L 152.6 170.1 L 153.5 169.2 L 154.4 168.3 L 155.4 167.4 L 156.4 166.5 L 157.3 165.6 L 158.2 164.7 L 159.2 163.8 L 160.1 162.9 L 161.1 162.0 L 162.1 161.1 L 163.0 160.2 L 164.0 159.3 L 164.9 158.4 L 165.8 157.5 L 166.8 156.6 L 167.8 155.7 L 168.7 154.8 L 169.7 153.9 L 170.6 153.0 L 171.6 152.1 L 172.5 151.2 L 173.4 150.3 L 174.4 149.4 L 175.3 148.5 L 176.3 147.6 L 177.2 146.7 L 178.2 145.8 L 179.1 144.9 L 180.1 144.0 L 181.1 143.1 L 182.0 142.2 L 182.9 141.3 L 183.9 140.4 L 184.9 139.5 L 185.8 138.6 L 186.8 137.7 L 187.7 136.8 L 188.6 135.9 L 189.6 135.0 L 190.5 134.1 L 191.5 133.2 L 192.5 132.3 L 193.4 131.4 L 194.3 130.5 L 195.3 129.6 L 196.2 128.7 L 197.2 127.8 L 198.2 126.9 L 199.1 126.0 L 200.0 125.1 L 201.0 124.2 L 202.0 123.3 L 202.9 122.4 L 203.8 121.5 L 204.8 120.6 L 205.8 119.7 L 206.7 118.8 L 207.6 117.9 L 208.6 117.0 L 209.6 116.1 L 210.5 115.2 L 211.4 114.3 L 212.4 113.4 L 213.3 112.5 L 214.3 111.6 L 215.2 110.7 L 216.2 109.8 L 217.2 108.9 L 218.1 108.0 L 219.0 107.1 L 220.0 106.2 L 220.9 107.1 L 221.9 108.0 L 222.9 108.9 L 223.8 109.8 L 224.7 110.7 L 225.7 111.6 L 226.7 112.5 L 227.6 113.4 L 228.5 114.3 L 229.5 115.2 L 230.5 116.1 L 231.4 117.0 L 232.3 117.9 L 233.3 118.8 L 234.2 119.7 L 235.2 120.6 L 236.2 121.5 L 237.1 122.4 L 238.0 123.3 L 239.0 124.2 L 239.9 125.1 L 240.9 126.0 L 241.9 126.9 L 242.8 127.8 L 243.8 128.7 L 244.7 129.6 L 245.7 130.5 L 246.6 131.4 L 247.6 132.3 L 248.5 133.2 L 249.5 134.1 L 250.4 135.0 L 251.3 135.9 L 252.3 136.8 L 253.2 137.7 L 254.2 138.6 L 255.2 139.5 L 256.1 140.4 L 257.0 141.3 L 258.0 142.2 L 259.0 143.1 L 259.9 144.0 L 260.9 144.9 L 261.8 145.8 L 262.8 146.7 L 263.7 147.6 L 264.6 148.5 L 265.6 149.4 L 266.6 150.3 L 267.5 151.2 L 268.4 152.1 L 269.4 153.0 L 270.4 153.9 L 271.3 154.8 L 272.2 155.7 L 273.2 156.6 L 274.1 157.5 L 275.1 158.4 L 276.0 159.3 L 277.0 160.2 L 277.9 161.1 L 278.9 162.0 L 279.9 162.9 L 280.8 163.8 L 281.8 164.7 L 282.7 165.6 L 283.6 166.5 L 284.6 167.4 L 285.5 168.3 L 286.5 169.2 L 287.4 170.1 L 288.4 171.0 L 289.4 171.9 L 290.3 172.8 L 291.2 173.7 L 292.2 174.6 L 293.1 175.3 L 294.1 174.4 L 295.0 173.5 L 296.0 172.6 L 296.9 171.7 L 297.9 170.8 L 298.9 169.9 L 299.8 169.0 L 300.8 168.1 L 301.7 167.2 L 302.7 166.3 L 303.6 165.4 L 304.5 164.5 L 305.5 163.6 L 306.4 162.7 L 307.4 161.8 L 308.4 160.9 L 309.3 160.0 L 310.2 159.1 L 311.2 158.2 L 312.2 157.3 L 313.1 156.4 L 314.0 155.5 L 315.0 154.6 L 316.0 153.7 L 316.9 152.8 L 317.9 151.9 L 318.8 151.0 L 319.8 150.1 L 320.7 149.2 L 321.6 148.3 L 322.6 147.4 L 323.5 146.5 L 324.5 145.6 L 325.4 144.7 L 326.4 143.8 L 327.3 142.9 L 328.3 142.0 L 329.2 141.1 L 330.2 140.2 L 331.2 139.3 L 332.1 138.4 L 333.1 137.5 L 334.0 136.6 L 334.9 135.7 L 335.9 134.8 L 336.9 133.9 L 337.8 133.0 L 338.7 132.1 L 339.7 131.2 L 340.6 130.3 L 341.6 129.4 L 342.6 128.5 L 343.5 127.6 L 344.4 126.7 L 345.4 125.8 L 346.4 124.9 L 347.3 124.0 L 348.2 123.1 L 349.2 122.2 L 350.2 121.3 L 351.1 120.4 L 352.1 119.5 L 353.0 118.6 L 353.9 117.7 L 354.9 116.8 L 355.9 115.9 L 356.8 115.0 L 357.8 114.1 L 358.7 113.2 L 359.7 112.3 L 360.6 111.4 L 361.5 110.5 L 362.5 109.6 L 363.4 108.7 L 364.4 107.8 L 365.4 106.9 L 366.3 106.0 L 367.2 105.1 L 368.2 104.2 L 369.1 103.3 L 370.1 102.4 L 371.1 101.5 L 372.0 100.6 L 373.0 99.7 L 373.9 98.8 L 374.8 97.9 L 375.8 97.0 L 376.8 96.1 L 377.7 95.2 L 378.6 94.3 L 379.6 93.4 L 380.5 92.5 L 381.5 91.6 L 382.4 90.7 L 383.4 89.8 L 384.4 88.9 L 385.3 88.0 L 386.2 87.1 L 387.2 86.2 L 388.1 85.3 L 389.1 84.4 L 390.0 83.5 L 391.0 82.6 L 391.9 81.7 L 392.9 80.8 L 393.9 79.9 L 394.8 79.0 L 395.7 78.1 L 396.7 77.2 L 397.7 76.3 L 398.6 75.4 L 399.6 74.5 L 400.5 73.6 L 401.4 72.7 L 402.4 71.8 L 403.3 70.9 L 404.3 70.0 L 405.2 69.1 L 406.2 68.2 L 407.2 67.3 L 408.1 66.4 L 409.1 65.5 L 410.0 64.6"/>
    <line x1="30.0" y1="140.8" x2="410.0" y2="140.8" stroke-width="1" stroke-dasharray="5 4"/>
    <line x1="30.0" y1="106.2" x2="410.0" y2="106.2" stroke-width="1" stroke-dasharray="5 4"/>
    <line x1="73.8" y1="172.4" x2="73.8" y2="178.4" stroke-width="1"/>
    <line x1="146.9" y1="172.4" x2="146.9" y2="178.4" stroke-width="1"/>
    <line x1="293.1" y1="172.4" x2="293.1" y2="178.4" stroke-width="1"/>
    <line x1="366.2" y1="172.4" x2="366.2" y2="178.4" stroke-width="1"/>
    <line x1="217.0" y1="140.8" x2="223.0" y2="140.8" stroke-width="1"/>
    <line x1="217.0" y1="106.2" x2="223.0" y2="106.2" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="414.0" y="191.4">x</text>
    <text x="226.0" y="22.0">y</text>
    <text x="73.8" y="191.4" text-anchor="middle">-4</text>
    <text x="146.9" y="191.4" text-anchor="middle">-2</text>
    <text x="293.1" y="191.4" text-anchor="middle">2</text>
    <text x="366.2" y="191.4" text-anchor="middle">4</text>
    <text x="214.0" y="136.0" text-anchor="end">1</text>
    <text x="214.0" y="101.0" text-anchor="end">2</text>
  </g>
</svg>
<figcaption>Il grafico di y = ||x| − 2| e due rette orizzontali: la retta y = 1 lo taglia in quattro punti, la retta y = 2 in tre.</figcaption>
</figure>

**Esempio.** Quante soluzioni ha $\big|\,|x| - 2\,\big| = \alpha$, al variare di $\alpha \in \mathbb{R}$?

Il grafico di $y = \big||x| - 2\big|$ si ottiene da $y = x - 2$ in due passi: valore assoluto dell'argomento (si ribalta la parte per $x \geq 0$ rispetto all'asse $y$), poi valore assoluto del risultato (si ribalta sopra l'asse $x$ la parte negativa). Ha una «W» con minimi in $x = \pm 2$ (valore 0) e un massimo relativo in $x = 0$ (valore 2). Le soluzioni sono le intersezioni con la retta orizzontale $y = \alpha$:

| $\alpha$ | soluzioni |
| --- | --- |
| $\alpha < 0$ | nessuna |
| $\alpha = 0$ | due ($x = \pm 2$) |
| $0 < \alpha < 2$ | quattro |
| $\alpha = 2$ | tre ($x = 0, \pm 4$) |
| $\alpha > 2$ | due |

---

## 5. Disequazioni irrazionali

Una radice quadrata esiste solo se il radicando è $\geq 0$ ed è sempre $\geq 0$. Si può elevare al quadrato solo quando **entrambi i membri sono non negativi**.

!!! tip "Da ricordare"
    $$
    \sqrt{A} < B \iff \begin{cases} A \geq 0 \\ B > 0 \\ A < B^2 \end{cases}
    \qquad\qquad
    \sqrt{A} > B \iff \begin{cases} A \geq 0 \\ B < 0 \end{cases} \ \cup \ \begin{cases} B \geq 0 \\ A > B^2 \end{cases}
    $$

Nel secondo caso, se $B < 0$ la disuguaglianza è automaticamente vera (una radice è sempre maggiore di un numero negativo); nel secondo sistema la condizione $A \geq 0$ è già implicata da $A > B^2 \geq 0$.

### Esempio svolto

**Testo.** Risolvere $\sqrt{x + 5} > x - 1$.

**Svolgimento.**

1. Primo sistema, $x - 1 < 0$: serve solo $x + 5 \geq 0$. Soluzioni: $-5 \leq x < 1$.
2. Secondo sistema, $x - 1 \geq 0$: si eleva al quadrato, $x + 5 > x^2 - 2x + 1$, cioè $x^2 - 3x - 4 < 0$, $(x - 4)(x + 1) < 0$, $-1 < x < 4$. Con $x \geq 1$: $1 \leq x < 4$.
3. Si uniscono le soluzioni dei due sistemi.

**Risultato.** $S = [-5, 4)$.

!!! warning "Attenzione"
    Elevare al quadrato senza controllare i segni introduce soluzioni false: $\sqrt{x + 5} > x - 1$ elevata «a occhi chiusi» darebbe solo $(-1, 4)$ e perderebbe $[-5, -1]$, dove il secondo membro è negativo.

### 5.1 Radici cubiche

Una radice cubica esiste per ogni reale e la funzione $t \mapsto t^3$ è strettamente crescente, quindi si può elevare al cubo senza condizioni.

**Esempio.** $\sqrt[3]{x^3 - 4x} \geq |x|$.

- Se $x \geq 0$: $x^3 - 4x \geq x^3 \iff x \leq 0$, quindi solo $x = 0$.
- Se $x < 0$: $x^3 - 4x \geq -x^3 \iff 2x(x^2 - 2) \geq 0$. Con $x < 0$ serve $x^2 \leq 2$: $-\sqrt{2} \leq x < 0$.

$S = [-\sqrt{2}, 0]$.

---

## 6. Disequazioni esponenziali e logaritmiche

Si usa la **monotonia**: per $a > 1$ le funzioni $a^x$ e $\log_a x$ sono strettamente crescenti e conservano il verso; per $0 < a < 1$ sono strettamente decrescenti e lo invertono. I grafici sono nel capitolo sulle [funzioni elementari](08-funzioni-elementari.md).

!!! tip "Da ricordare"
    - $a^0 = 1$, $\ a^{-n} = \dfrac{1}{a^n}$, $\ a^{1/n} = \sqrt[n]{a}$, $\ a^x a^y = a^{x+y}$, $\ (a^x)^y = a^{xy}$.
    - $\log_a c$ (con $a > 0$, $a \neq 1$, $c > 0$) è l'esponente da dare ad $a$ per ottenere $c$: $a^{\log_a c} = c$.
    - $\log_a(bc) = \log_a b + \log_a c$, $\ \log_a(b^n) = n \log_a b$, valide quando i logaritmi esistono ($b, c > 0$).
    - Si scrive $\ln$ (o $\log$ senza base) per il logaritmo in base $e$.

### 6.1 Esponenziali con sostituzione

**Esempio.** $9^x - 4 \cdot 3^x + 3 \leq 0$. Con $t = 3^x > 0$: $t^2 - 4t + 3 \leq 0$, $(t - 1)(t - 3) \leq 0$, $1 \leq t \leq 3$. Quindi $3^0 \leq 3^x \leq 3^1$ e, poiché $3^x$ è crescente, $S = [0, 1]$.

**Esempio.** $\dfrac{e^x + e^{-x}}{2} < 2$. Con $t = e^x > 0$: $t + \tfrac{1}{t} < 4$; moltiplicando per $t > 0$, $t^2 - 4t + 1 < 0$, cioè $2 - \sqrt{3} < t < 2 + \sqrt{3}$. Passando ai logaritmi:

$$
S = \big(\ln(2 - \sqrt{3}),\ \ln(2 + \sqrt{3})\big),
$$

e poiché $(2 - \sqrt{3})(2 + \sqrt{3}) = 1$, l'intervallo è simmetrico: $\ln(2 - \sqrt{3}) = -\ln(2 + \sqrt{3})$.

### 6.2 Logaritmi: prima il dominio

!!! warning "Attenzione"
    Le proprietà dei logaritmi valgono solo dove gli argomenti sono positivi. Il primo passo è **sempre** il dominio; le soluzioni finali vanno intersecate con esso.

**Esempio.** $\log_2(x + 1) + \log_2(x - 1) < 3$.

1. Dominio: $x + 1 > 0$ e $x - 1 > 0$, cioè $x > 1$.
2. Nel dominio: $\log_2\big((x + 1)(x - 1)\big) < 3 \iff x^2 - 1 < 8 \iff -3 < x < 3$.
3. Intersezione con il dominio: $S = (1, 3)$.

---

## Esercizi

1. $5x - 3 < 2x + 9$.

    ??? question "Soluzione"
        $3x < 12$, $x < 4$.

2. $x^2 - 7x + 10 > 0$.

    ??? question "Soluzione"
        $(x - 2)(x - 5) > 0$: $x < 2$ oppure $x > 5$.

3. $\dfrac{3x - 2}{x + 4} \leq 0$.

    ??? question "Soluzione"
        Numeratore $\geq 0$ per $x \geq \tfrac{2}{3}$, denominatore $> 0$ per $x > -4$. Il quoziente è $\leq 0$ per $-4 < x \leq \tfrac{2}{3}$.

4. $x^3 - 4x > 0$.

    ??? question "Soluzione"
        $x(x - 2)(x + 2) > 0$: $-2 < x < 0$ oppure $x > 2$.

5. $\dfrac{x^2 - 1}{x^2 - 16} \leq 0$.

    ??? question "Soluzione"
        Numeratore $\leq 0$ per $-1 \leq x \leq 1$; denominatore $< 0$ per $-4 < x < 4$. Quoziente $\leq 0$: $(-4, -1] \cup [1, 4)$.

6. Risolvere il sistema $\begin{cases} x^2 - 5x + 4 > 0 \\ \dfrac{x - 3}{x + 2} \geq 0 \end{cases}$

    ??? question "Soluzione"
        Prima: $x < 1$ o $x > 4$. Seconda: $x < -2$ o $x \geq 3$. Intersezione: $x < -2$ oppure $x > 4$.

7. $|x^2 - 1| \geq 3x$.

    ??? question "Soluzione"
        Se $x \leq 0$ è sempre vera (primo membro $\geq 0 \geq 3x$). Se $x > 0$: $x^2 - 1 \geq 3x$ oppure $x^2 - 1 \leq -3x$. La prima dà $x \geq \tfrac{3 + \sqrt{13}}{2}$, la seconda $0 < x \leq \tfrac{\sqrt{13} - 3}{2}$. In tutto: $x \leq \tfrac{\sqrt{13} - 3}{2}$ oppure $x \geq \tfrac{3 + \sqrt{13}}{2}$.

8. $\sqrt{x} < 2 - x$.

    ??? question "Soluzione"
        Sistema: $x \geq 0$, $2 - x > 0$, $x < (2 - x)^2$. L'ultima: $x^2 - 5x + 4 > 0$, cioè $x < 1$ o $x > 4$. Con $0 \leq x < 2$: $S = [0, 1)$.

9. $\sqrt{9 - x^2} > x$.

    ??? question "Soluzione"
        Primo sistema ($x < 0$, $9 - x^2 \geq 0$): $-3 \leq x < 0$. Secondo ($x \geq 0$, $9 - x^2 > x^2$): $x^2 < \tfrac{9}{2}$, $0 \leq x < \tfrac{3}{\sqrt{2}}$. $S = [-3, \tfrac{3\sqrt{2}}{2})$.

10. $\sqrt{x^2 + 3x + 2} > 2 - x$.

    ??? question "Soluzione"
        Dominio: $x \leq -2$ o $x \geq -1$. Se $2 - x < 0$, cioè $x > 2$: vera (e $x > 2$ sta nel dominio). Se $x \leq 2$: $x^2 + 3x + 2 > 4 - 4x + x^2$, $7x > 2$, $x > \tfrac{2}{7}$; quindi $\tfrac{2}{7} < x \leq 2$. Unione: $x > \tfrac{2}{7}$.

11. $\big|x^2 - 6|x| + 5\big| > 3$.

    ??? question "Soluzione"
        La funzione è pari: si risolve per $x \geq 0$ e si riflette. Per $x \geq 0$: $|x^2 - 6x + 5| > 3$, cioè $x^2 - 6x + 2 > 0$ (dà $x < 3 - \sqrt{7}$ o $x > 3 + \sqrt{7}$) oppure $x^2 - 6x + 8 < 0$ (dà $2 < x < 4$). Per simmetria:

        $S = (-\infty, -3 - \sqrt{7}) \cup (-4, -2) \cup (\sqrt{7} - 3, 3 - \sqrt{7}) \cup (2, 4) \cup (3 + \sqrt{7}, +\infty)$.

12. $\log_2 x + \log_2(x - 6) > 4$.

    ??? question "Soluzione"
        Dominio $x > 6$. Poi $x(x - 6) > 16$, $x^2 - 6x - 16 > 0$, $(x - 8)(x + 2) > 0$: $x < -2$ o $x > 8$. Con il dominio: $x > 8$.

13. $4^x - 5 \cdot 2^x + 4 > 0$.

    ??? question "Soluzione"
        $t = 2^x$: $(t - 1)(t - 4) > 0$, $t < 1$ o $t > 4$, cioè $x < 0$ oppure $x > 2$.

---

!!! note "Vedi anche"
    [Funzioni: definizioni e proprietà](06-funzioni.md) — domini e immagini si calcolano risolvendo disequazioni.
