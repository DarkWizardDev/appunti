# Continuità

Una funzione è continua in un punto quando il limite coincide con il valore: il grafico non ha strappi. Le funzioni continue su un intervallo hanno proprietà forti e intuitive, che si usano di continuo: se cambiano segno si annullano, su un intervallo chiuso e limitato hanno massimo e minimo, assumono tutti i valori intermedi.

!!! note "Prerequisiti"
    [Limiti di funzioni](10-limiti-di-funzioni.md) · [Intervalli, estremo superiore e inferiore](04-estremo-superiore.md)

---

## 1. Definizione

!!! tip "Da ricordare"
    $f$ è **continua in $x_0$** (punto del dominio) se

    $$
    \forall \varepsilon > 0 \ \ \exists \delta > 0: \ \ |x - x_0| < \delta \Rightarrow |f(x) - f(x_0)| < \varepsilon.
    $$

    Se $x_0$ non è isolato, questo equivale a

    $$
    \lim_{x\to x_0} f(x) = f(x_0).
    $$

    $f$ è **continua su un insieme** $A$ se è continua in ogni punto di $A$.

A parole: **se $x$ si avvicina abbastanza a $x_0$, $f(x)$ si avvicina quanto si vuole a $f(x_0)$**. Piccole variazioni di $x$ attorno a $x_0$ producono piccole variazioni di $f(x)$: in $x_0$ il grafico non fa salti. Come per il [limite](10-limiti-di-funzioni.md#11-per-x-che-tende-a-un-punto-finito), $\varepsilon$ è la tolleranza sui valori e $\delta$ la distanza da $x_0$ che la garantisce.

Rispetto alla definizione di limite, qui $x = x_0$ non è escluso e il limite deve essere proprio $f(x_0)$. In un punto **isolato** del dominio la condizione è soddisfatta automaticamente (per $\delta$ piccolo l'unico $x$ è $x_0$): per convenzione $f$ è continua nei punti isolati.

### Esempio svolto: verifica

**Testo.** Verificare con la definizione che $f(x) = x^2 - 4$ è continua in $x_0 = 2$.

**Svolgimento.**

1. $|f(x) - f(2)| = |x^2 - 4| = |x - 2|\,|x + 2|$.
2. Si limita il fattore scomodo: se $|x - 2| < 1$, cioè $1 < x < 3$, allora $|x + 2| < 5$.
3. In tal caso $|x^2 - 4| < 5|x - 2|$, che è minore di $\varepsilon$ se $|x - 2| < \tfrac{\varepsilon}{5}$.

**Risultato.** Con $\delta = \min\left\{1, \tfrac{\varepsilon}{5}\right\}$ la definizione è verificata.

### 1.1 Quali funzioni sono continue

!!! tip "Da ricordare"
    - Tutte le **funzioni elementari** (polinomi, potenze, radici, esponenziali, logaritmi, funzioni trigonometriche e loro inverse, iperboliche) sono continue nel loro dominio. Fanno eccezione le funzioni «a gradini»: segno, parte intera, mantissa.
    - Somme, prodotti e quozienti (con denominatore non nullo) di funzioni continue sono continui (dall'[algebra dei limiti](10-limiti-di-funzioni.md#32-algebra-dei-limiti)).
    - La **composta** di funzioni continue è continua: se $f$ è continua in $x_0$ e $g$ è continua in $f(x_0)$, allora $g \circ f$ è continua in $x_0$.

Per questo motivo il limite di una funzione costruita con funzioni elementari, in un punto del suo dominio, si calcola **sostituendo**: $\lim_{x\to 1}\dfrac{e^x + x}{x^2 + 1} = \dfrac{e + 1}{2}$.

### 1.2 Continuità da destra e da sinistra

$f$ è **continua da destra** in $x_0$ se $\lim_{x\to x_0^+} f(x) = f(x_0)$, da sinistra se $\lim_{x\to x_0^-}f(x) = f(x_0)$. Continua significa continua da entrambi i lati.

Esempio: la parte intera e la mantissa sono continue da destra, ma non da sinistra, in ogni intero.

---

## 2. Punti di discontinuità

<figure>
<svg viewBox="0 0 200 160" width="200" role="img" aria-label="Discontinuità eliminabile" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="12.0" y1="102.1" x2="192.0" y2="102.1" stroke-width="1"/>
    <line x1="81.0" y1="148.0" x2="81.0" y2="8.0" stroke-width="1"/>
    <path stroke-width="1" d="M 186.0 98.1 L 192.0 102.1 L 186.0 106.1"/>
    <path stroke-width="1" d="M 77.0 14.0 L 81.0 8.0 L 85.0 14.0"/>
    <path stroke-width="2.2" d="M 20.0 108.4 L 36.0 101.8 L 52.0 95.2 L 68.0 88.5 L 84.0 81.9 L 100.0 75.3 L 116.0 68.6 L 132.0 62.0 L 148.0 55.4 L 164.0 48.7 L 180.0 42.1"/>
    <circle cx="119.0" cy="67.4" r="3.5" fill="none" stroke-width="1.5"/>
    <circle cx="119.0" cy="38.9" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="119.0" y1="99.1" x2="119.0" y2="105.1" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="184.0" y="118.1">x</text>
    <text x="87.0" y="12.0">y</text>
    <text x="119.0" y="118.1" text-anchor="middle">x₀</text>
  </g>
</svg>
<svg viewBox="0 0 200 160" width="200" role="img" aria-label="Discontinuità di prima specie" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="12.0" y1="102.1" x2="192.0" y2="102.1" stroke-width="1"/>
    <line x1="81.0" y1="148.0" x2="81.0" y2="8.0" stroke-width="1"/>
    <path stroke-width="1" d="M 186.0 98.1 L 192.0 102.1 L 186.0 106.1"/>
    <path stroke-width="1" d="M 77.0 14.0 L 81.0 8.0 L 85.0 14.0"/>
    <path stroke-width="2.2" d="M 20.0 122.3 L 29.9 119.0 L 39.8 115.7 L 49.7 112.5 L 59.6 109.2 L 69.5 105.9 L 79.4 102.6 L 89.3 99.3 L 99.2 96.0 L 109.1 92.8 L 119.0 89.5"/>
    <path stroke-width="2.2" d="M 119.0 51.6 L 125.1 49.6 L 131.2 47.5 L 137.3 45.5 L 143.4 43.5 L 149.5 41.5 L 155.6 39.5 L 161.7 37.4 L 167.8 35.4 L 173.9 33.4 L 180.0 31.4"/>
    <circle cx="119.0" cy="89.5" r="3.5" fill="none" stroke-width="1.5"/>
    <circle cx="119.0" cy="51.6" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="119.0" y1="99.1" x2="119.0" y2="105.1" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="184.0" y="118.1">x</text>
    <text x="87.0" y="12.0">y</text>
    <text x="119.0" y="118.1" text-anchor="middle">x₀</text>
  </g>
</svg>
<svg viewBox="0 0 200 160" width="200" role="img" aria-label="Discontinuità di seconda specie" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="12.0" y1="102.1" x2="192.0" y2="102.1" stroke-width="1"/>
    <line x1="81.0" y1="148.0" x2="81.0" y2="8.0" stroke-width="1"/>
    <path stroke-width="1" d="M 186.0 98.1 L 192.0 102.1 L 186.0 106.1"/>
    <path stroke-width="1" d="M 77.0 14.0 L 81.0 8.0 L 85.0 14.0"/>
    <path stroke-width="2.2" d="M 20.0 80.6 L 20.2 80.6 L 20.4 80.6 L 20.6 80.7 L 20.8 80.7 L 21.0 80.7 L 21.2 80.7 L 21.4 80.7 L 21.6 80.7 L 21.8 80.8 L 22.0 80.8 L 22.2 80.8 L 22.4 80.8 L 22.6 80.8 L 22.8 80.8 L 23.0 80.9 L 23.2 80.9 L 23.4 80.9 L 23.6 80.9 L 23.8 80.9 L 24.0 81.0 L 24.2 81.0 L 24.4 81.0 L 24.6 81.0 L 24.8 81.0 L 25.0 81.0 L 25.2 81.1 L 25.4 81.1 L 25.6 81.1 L 25.8 81.1 L 26.0 81.1 L 26.2 81.2 L 26.4 81.2 L 26.6 81.2 L 26.8 81.2 L 27.0 81.2 L 27.2 81.2 L 27.4 81.3 L 27.6 81.3 L 27.8 81.3 L 28.0 81.3 L 28.2 81.3 L 28.4 81.4 L 28.6 81.4 L 28.8 81.4 L 29.0 81.4 L 29.2 81.4 L 29.4 81.5 L 29.6 81.5 L 29.8 81.5 L 30.0 81.5 L 30.2 81.5 L 30.4 81.6 L 30.6 81.6 L 30.8 81.6 L 31.0 81.6 L 31.2 81.6 L 31.4 81.7 L 31.6 81.7 L 31.8 81.7 L 32.0 81.7 L 32.2 81.7 L 32.4 81.8 L 32.6 81.8 L 32.8 81.8 L 33.0 81.8 L 33.2 81.8 L 33.4 81.9 L 33.6 81.9 L 33.8 81.9 L 34.0 81.9 L 34.2 81.9 L 34.4 82.0 L 34.6 82.0 L 34.8 82.0 L 35.0 82.0 L 35.2 82.1 L 35.4 82.1 L 35.6 82.1 L 35.8 82.1 L 36.0 82.1 L 36.2 82.2 L 36.4 82.2 L 36.6 82.2 L 36.8 82.2 L 37.0 82.3 L 37.2 82.3 L 37.4 82.3 L 37.6 82.3 L 37.8 82.3 L 38.0 82.4 L 38.2 82.4 L 38.4 82.4 L 38.6 82.4 L 38.8 82.5 L 39.0 82.5 L 39.2 82.5 L 39.4 82.5 L 39.6 82.6 L 39.8 82.6 L 40.0 82.6 L 40.2 82.6 L 40.4 82.7 L 40.6 82.7 L 40.8 82.7 L 41.0 82.7 L 41.2 82.7 L 41.4 82.8 L 41.6 82.8 L 41.8 82.8 L 42.0 82.8 L 42.2 82.9 L 42.4 82.9 L 42.6 82.9 L 42.8 82.9 L 43.0 83.0 L 43.2 83.0 L 43.4 83.0 L 43.6 83.0 L 43.8 83.1 L 44.0 83.1 L 44.2 83.1 L 44.4 83.1 L 44.6 83.2 L 44.8 83.2 L 45.0 83.2 L 45.2 83.3 L 45.4 83.3 L 45.6 83.3 L 45.8 83.3 L 46.0 83.4 L 46.2 83.4 L 46.4 83.4 L 46.6 83.4 L 46.8 83.5 L 47.0 83.5 L 47.2 83.5 L 47.4 83.5 L 47.6 83.6 L 47.8 83.6 L 48.0 83.6 L 48.2 83.7 L 48.4 83.7 L 48.6 83.7 L 48.8 83.7 L 49.0 83.8 L 49.2 83.8 L 49.4 83.8 L 49.6 83.9 L 49.8 83.9 L 50.0 83.9 L 50.2 83.9 L 50.4 84.0 L 50.6 84.0 L 50.8 84.0 L 51.0 84.1 L 51.2 84.1 L 51.4 84.1 L 51.6 84.2 L 51.8 84.2 L 52.0 84.2 L 52.2 84.2 L 52.4 84.3 L 52.6 84.3 L 52.8 84.3 L 53.0 84.4 L 53.2 84.4 L 53.4 84.4 L 53.6 84.5 L 53.8 84.5 L 54.0 84.5 L 54.2 84.6 L 54.4 84.6 L 54.6 84.6 L 54.8 84.7 L 55.0 84.7 L 55.2 84.7 L 55.4 84.7 L 55.6 84.8 L 55.8 84.8 L 56.0 84.8 L 56.2 84.9 L 56.4 84.9 L 56.6 84.9 L 56.8 85.0 L 57.0 85.0 L 57.2 85.0 L 57.4 85.1 L 57.6 85.1 L 57.8 85.2 L 58.0 85.2 L 58.2 85.2 L 58.4 85.3 L 58.6 85.3 L 58.8 85.3 L 59.0 85.4 L 59.2 85.4 L 59.4 85.4 L 59.6 85.5 L 59.8 85.5 L 60.0 85.5 L 60.2 85.6 L 60.4 85.6 L 60.6 85.6 L 60.8 85.7 L 61.0 85.7 L 61.2 85.8 L 61.4 85.8 L 61.6 85.8 L 61.8 85.9 L 62.0 85.9 L 62.2 85.9 L 62.4 86.0 L 62.6 86.0 L 62.8 86.1 L 63.0 86.1 L 63.2 86.1 L 63.4 86.2 L 63.6 86.2 L 63.8 86.3 L 64.0 86.3 L 64.2 86.3 L 64.4 86.4 L 64.6 86.4 L 64.8 86.5 L 65.0 86.5 L 65.2 86.5 L 65.4 86.6 L 65.6 86.6 L 65.8 86.7 L 66.0 86.7 L 66.2 86.7 L 66.4 86.8 L 66.6 86.8 L 66.8 86.9 L 67.0 86.9 L 67.2 87.0 L 67.4 87.0 L 67.6 87.0 L 67.8 87.1 L 68.0 87.1 L 68.2 87.2 L 68.4 87.2 L 68.6 87.3 L 68.8 87.3 L 69.0 87.4 L 69.2 87.4 L 69.4 87.4 L 69.6 87.5 L 69.8 87.5 L 70.0 87.6 L 70.2 87.6 L 70.4 87.7 L 70.6 87.7 L 70.8 87.8 L 71.0 87.8 L 71.2 87.9 L 71.4 87.9 L 71.6 88.0 L 71.8 88.0 L 72.0 88.1 L 72.2 88.1 L 72.4 88.2 L 72.6 88.2 L 72.8 88.2 L 73.0 88.3 L 73.2 88.3 L 73.4 88.4 L 73.6 88.4 L 73.8 88.5 L 74.0 88.5 L 74.2 88.6 L 74.4 88.7 L 74.6 88.7 L 74.8 88.8 L 75.0 88.8 L 75.2 88.9 L 75.4 88.9 L 75.6 89.0 L 75.8 89.0 L 76.0 89.1 L 76.2 89.1 L 76.4 89.2 L 76.6 89.2 L 76.8 89.3 L 77.0 89.3 L 77.2 89.4 L 77.4 89.5 L 77.6 89.5 L 77.8 89.6 L 78.0 89.6 L 78.2 89.7 L 78.4 89.7 L 78.6 89.8 L 78.8 89.8 L 79.0 89.9 L 79.2 90.0 L 79.4 90.0 L 79.6 90.1 L 79.8 90.1 L 80.0 90.2 L 80.2 90.3 L 80.4 90.3 L 80.6 90.4 L 80.8 90.4 L 81.0 90.5 L 81.2 90.6 L 81.4 90.6 L 81.6 90.7 L 81.8 90.7 L 82.0 90.8 L 82.2 90.9 L 82.4 90.9 L 82.6 91.0 L 82.8 91.1 L 83.0 91.1 L 83.2 91.2 L 83.4 91.3 L 83.6 91.3 L 83.8 91.4 L 84.0 91.5 L 84.2 91.5 L 84.4 91.6 L 84.6 91.7 L 84.8 91.7 L 85.0 91.8 L 85.2 91.9 L 85.4 91.9 L 85.6 92.0 L 85.8 92.1 L 86.0 92.1 L 86.2 92.2 L 86.4 92.3 L 86.6 92.3 L 86.8 92.4 L 87.0 92.5 L 87.2 92.6 L 87.4 92.6 L 87.6 92.7 L 87.8 92.8 L 88.0 92.8 L 88.2 92.9 L 88.4 93.0 L 88.6 93.1 L 88.8 93.1 L 89.0 93.2 L 89.2 93.3 L 89.4 93.4 L 89.6 93.4 L 89.8 93.5 L 90.0 93.6 L 90.2 93.7 L 90.4 93.8 L 90.6 93.8 L 90.8 93.9 L 91.0 94.0 L 91.2 94.1 L 91.4 94.1 L 91.6 94.2 L 91.8 94.3 L 92.0 94.4 L 92.2 94.5 L 92.4 94.5 L 92.6 94.6 L 92.8 94.7 L 93.0 94.8 L 93.2 94.9 L 93.4 95.0 L 93.6 95.0 L 93.8 95.1 L 94.0 95.2 L 94.2 95.3 L 94.4 95.4 L 94.6 95.5 L 94.8 95.5 L 95.0 95.6 L 95.2 95.7 L 95.4 95.8 L 95.6 95.9 L 95.8 96.0 L 96.0 96.1 L 96.2 96.1 L 96.4 96.2 L 96.6 96.3 L 96.8 96.4 L 97.0 96.5 L 97.2 96.6 L 97.4 96.7 L 97.6 96.8 L 97.8 96.8 L 98.0 96.9 L 98.2 97.0 L 98.4 97.1 L 98.6 97.2 L 98.8 97.3 L 99.0 97.4 L 99.2 97.5 L 99.4 97.6 L 99.6 97.7 L 99.8 97.7 L 100.0 97.8 L 100.2 97.9 L 100.4 98.0 L 100.6 98.1 L 100.8 98.2 L 101.0 98.3 L 101.2 98.4 L 101.4 98.5 L 101.6 98.5 L 101.8 98.6 L 102.0 98.7 L 102.2 98.8 L 102.4 98.9 L 102.6 99.0 L 102.8 99.1 L 103.0 99.2 L 103.2 99.3 L 103.4 99.3 L 103.6 99.4 L 103.8 99.5 L 104.0 99.6 L 104.2 99.7 L 104.4 99.8 L 104.6 99.8 L 104.8 99.9 L 105.0 100.0 L 105.2 100.1 L 105.4 100.2 L 105.6 100.2 L 105.8 100.3 L 106.0 100.4 L 106.2 100.5 L 106.4 100.6 L 106.6 100.6 L 106.8 100.7 L 107.0 100.8 L 107.2 100.8 L 107.4 100.9 L 107.6 101.0 L 107.8 101.0 L 108.0 101.1 L 108.2 101.2 L 108.4 101.2 L 108.6 101.3 L 108.8 101.3 L 109.0 101.4 L 109.2 101.4 L 109.4 101.5 L 109.6 101.5 L 109.8 101.6 L 110.0 101.6 L 110.2 101.7 L 110.4 101.7 L 110.6 101.8 L 110.8 101.8 L 111.0 101.8 L 111.2 101.9 L 111.4 101.9 L 111.6 101.9 L 111.8 101.9 L 112.0 102.0 L 112.2 102.0 L 112.4 102.0 L 112.6 102.0 L 112.8 102.0 L 113.0 102.0 L 113.2 102.1 L 113.4 102.1 L 113.6 102.1 L 113.8 102.1 L 114.0 102.1 L 114.2 102.1 L 114.4 102.1 L 114.6 102.1 L 114.8 102.1 L 115.0 102.1 L 115.2 102.1 L 115.4 102.1 L 115.6 102.1 L 115.8 102.1 L 116.0 102.1 L 116.2 102.1 L 116.4 102.1 L 116.6 102.1 L 116.8 102.1 L 117.0 102.1 L 117.2 102.1 L 117.4 102.1 L 117.6 102.1 L 117.8 102.1 L 118.0 102.1 L 118.2 102.1 L 118.4 102.1 L 118.6 102.1 L 118.8 102.1 L 119.0 102.1 L 119.2 10.4 M 154.6 10.4 L 154.8 10.5 L 155.0 11.0 L 155.2 11.5 L 155.4 12.0 L 155.6 12.6 L 155.8 13.1 L 156.0 13.6 L 156.2 14.1 L 156.4 14.5 L 156.6 15.0 L 156.8 15.5 L 157.0 15.9 L 157.2 16.4 L 157.4 16.8 L 157.6 17.3 L 157.8 17.7 L 158.0 18.1 L 158.2 18.6 L 158.4 19.0 L 158.6 19.4 L 158.8 19.8 L 159.0 20.2 L 159.2 20.6 L 159.4 20.9 L 159.6 21.3 L 159.8 21.7 L 160.0 22.0 L 160.2 22.4 L 160.4 22.8 L 160.6 23.1 L 160.8 23.5 L 161.0 23.8 L 161.2 24.1 L 161.4 24.5 L 161.6 24.8 L 161.8 25.1 L 162.0 25.4 L 162.2 25.8 L 162.4 26.1 L 162.6 26.4 L 162.8 26.7 L 163.0 27.0 L 163.2 27.3 L 163.4 27.6 L 163.6 27.8 L 163.8 28.1 L 164.0 28.4 L 164.2 28.7 L 164.4 29.0 L 164.6 29.2 L 164.8 29.5 L 165.0 29.8 L 165.2 30.0 L 165.4 30.3 L 165.6 30.5 L 165.8 30.8 L 166.0 31.0 L 166.2 31.3 L 166.4 31.5 L 166.6 31.7 L 166.8 32.0 L 167.0 32.2 L 167.2 32.4 L 167.4 32.7 L 167.6 32.9 L 167.8 33.1 L 168.0 33.3 L 168.2 33.6 L 168.4 33.8 L 168.6 34.0 L 168.8 34.2 L 169.0 34.4 L 169.2 34.6 L 169.4 34.8 L 169.6 35.0 L 169.8 35.2 L 170.0 35.4 L 170.2 35.6 L 170.4 35.8 L 170.6 36.0 L 170.8 36.2 L 171.0 36.4 L 171.2 36.5 L 171.4 36.7 L 171.6 36.9 L 171.8 37.1 L 172.0 37.3 L 172.2 37.4 L 172.4 37.6 L 172.6 37.8 L 172.8 38.0 L 173.0 38.1 L 173.2 38.3 L 173.4 38.5 L 173.6 38.6 L 173.8 38.8 L 174.0 38.9 L 174.2 39.1 L 174.4 39.3 L 174.6 39.4 L 174.8 39.6 L 175.0 39.7 L 175.2 39.9 L 175.4 40.0 L 175.6 40.2 L 175.8 40.3 L 176.0 40.5 L 176.2 40.6 L 176.4 40.7 L 176.6 40.9 L 176.8 41.0 L 177.0 41.2 L 177.2 41.3 L 177.4 41.4 L 177.6 41.6 L 177.8 41.7 L 178.0 41.8 L 178.2 42.0 L 178.4 42.1 L 178.6 42.2 L 178.8 42.4 L 179.0 42.5 L 179.2 42.6 L 179.4 42.7 L 179.6 42.9 L 179.8 43.0 L 180.0 43.1"/>
    <line x1="119.0" y1="140.0" x2="119.0" y2="20.0" stroke-width="0.8" stroke-dasharray="3 3"/>
    <line x1="119.0" y1="99.1" x2="119.0" y2="105.1" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="184.0" y="118.1">x</text>
    <text x="87.0" y="12.0">y</text>
    <text x="119.0" y="118.1" text-anchor="middle">x₀</text>
  </g>
</svg>
<figcaption>Da sinistra: discontinuità eliminabile (il limite esiste ma è diverso dal valore), di prima specie (salto fra i limiti laterali), di seconda specie (qui il limite destro è infinito).</figcaption>
</figure>

Sia $x_0$ un punto in cui $f$ non è continua (o in cui non è definita, ma che è punto di accumulazione del dominio).

!!! tip "Da ricordare"
    | Tipo | Che cosa succede | Esempio |
    | --- | --- | --- |
    | **eliminabile** | $\lim_{x\to x_0} f$ esiste finito, ma è diverso da $f(x_0)$ o $f$ non è definita in $x_0$ | $\dfrac{\sin x}{x}$ in $0$ |
    | **prima specie** (salto) | i limiti laterali esistono finiti ma sono diversi; il **salto** è la loro differenza | $\operatorname{sgn} x$ in $0$, $[x]$ negli interi |
    | **seconda specie** | almeno un limite laterale non esiste o è infinito | $\sin\frac{1}{x}$ in $0$, $e^{1/x}$ in $0$ |

Una discontinuità eliminabile si «ripara» con il **prolungamento per continuità**: si ridefinisce la funzione nel punto con il valore del limite. Per esempio

$$
\tilde f(x) = \begin{cases} \dfrac{\sin x}{x} & x \neq 0 \\ 1 & x = 0 \end{cases}
$$

è continua su tutto $\mathbb{R}$.

### 2.1 Funzioni monotone

!!! tip "Teorema"
    Se $f$ è crescente in un intorno di $x_0$, i limiti laterali esistono finiti e

    $$
    \lim_{x\to x_0^-} f(x) = \sup_{x < x_0} f(x) \ \leq \ f(x_0) \ \leq \ \inf_{x > x_0} f(x) = \lim_{x\to x_0^+} f(x).
    $$

    Di conseguenza una funzione monotona può avere **solo discontinuità di prima specie** (salti).

L'idea della dimostrazione è la stessa del teorema sulle [successioni monotone](09-successioni.md#4-successioni-monotone): l'insieme dei valori a sinistra di $x_0$ è limitato da $f(x_0)$ e il suo sup è il limite sinistro.

**Dimostrazione (limite sinistro).** Sia $f$ crescente in $(x_0 - r, x_0 + r)$.

1. Per ogni $x$ con $x_0 - r < x < x_0$ si ha $f(x) \leq f(x_0)$. Quindi l'insieme dei valori $\{f(x) : x_0 - r < x < x_0\}$ è limitato superiormente da $f(x_0)$, e per la completezza ha un sup finito $l^-$. Poiché $l^-$ è il più piccolo dei maggioranti e $f(x_0)$ è un maggiorante, $l^- \leq f(x_0)$.
2. Fissato $\varepsilon > 0$, il numero $l^- - \varepsilon$ non è un maggiorante: esiste $x_1 < x_0$ (nell'intorno) con $f(x_1) > l^- - \varepsilon$.
3. Per la crescenza, per ogni $x \in (x_1, x_0)$ si ha $f(x) \geq f(x_1) > l^- - \varepsilon$; e $f(x) \leq l^-$ perché $l^-$ è un maggiorante. Quindi $|f(x) - l^-| < \varepsilon$ per $x_0 - \delta < x < x_0$, con $\delta = x_0 - x_1$. Questo è $\lim_{x \to x_0^-} f(x) = l^-$.

Il limite destro si tratta allo stesso modo con l'inf dei valori a destra di $x_0$, che è $\geq f(x_0)$. Avendo limiti laterali finiti, in $x_0$ la funzione o è continua o ha un salto: niente discontinuità di seconda specie.

---

## 3. Il teorema degli zeri

<figure>
<svg viewBox="0 0 360 240" width="360" role="img" aria-label="Funzione continua negativa in a e positiva in b che si annulla in un punto c" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="170.0" x2="342.0" y2="170.0" stroke-width="1"/>
    <line x1="30.0" y1="218.0" x2="30.0" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 336.0 166.0 L 342.0 170.0 L 336.0 174.0"/>
    <path stroke-width="1" d="M 26.0 24.0 L 30.0 18.0 L 34.0 24.0"/>
    <path stroke-width="2.2" d="M 68.7 202.2 L 69.9 202.1 L 71.1 201.9 L 72.3 201.7 L 73.5 201.6 L 74.8 201.4 L 76.0 201.3 L 77.2 201.1 L 78.4 200.9 L 79.6 200.7 L 80.8 200.5 L 82.0 200.3 L 83.2 200.1 L 84.4 199.9 L 85.6 199.7 L 86.9 199.5 L 88.1 199.3 L 89.3 199.0 L 90.5 198.8 L 91.7 198.6 L 92.9 198.3 L 94.1 198.1 L 95.3 197.8 L 96.5 197.6 L 97.7 197.3 L 99.0 197.0 L 100.2 196.8 L 101.4 196.5 L 102.6 196.2 L 103.8 195.9 L 105.0 195.6 L 106.2 195.3 L 107.4 195.0 L 108.6 194.7 L 109.8 194.4 L 111.0 194.0 L 112.3 193.7 L 113.5 193.4 L 114.7 193.0 L 115.9 192.7 L 117.1 192.3 L 118.3 191.9 L 119.5 191.6 L 120.7 191.2 L 121.9 190.8 L 123.1 190.4 L 124.4 190.0 L 125.6 189.6 L 126.8 189.2 L 128.0 188.8 L 129.2 188.4 L 130.4 188.0 L 131.6 187.5 L 132.8 187.1 L 134.0 186.6 L 135.2 186.2 L 136.5 185.7 L 137.7 185.3 L 138.9 184.8 L 140.1 184.3 L 141.3 183.8 L 142.5 183.3 L 143.7 182.8 L 144.9 182.3 L 146.1 181.8 L 147.3 181.3 L 148.5 180.7 L 149.8 180.2 L 151.0 179.7 L 152.2 179.1 L 153.4 178.6 L 154.6 178.0 L 155.8 177.4 L 157.0 176.8 L 158.2 176.3 L 159.4 175.7 L 160.6 175.1 L 161.9 174.4 L 163.1 173.8 L 164.3 173.2 L 165.5 172.6 L 166.7 171.9 L 167.9 171.3 L 169.1 170.6 L 170.3 170.0 L 171.5 169.3 L 172.7 168.6 L 174.0 167.9 L 175.2 167.2 L 176.4 166.5 L 177.6 165.8 L 178.8 165.1 L 180.0 164.4 L 181.2 163.7 L 182.4 162.9 L 183.6 162.2 L 184.8 161.4 L 186.0 160.6 L 187.3 159.9 L 188.5 159.1 L 189.7 158.3 L 190.9 157.5 L 192.1 156.7 L 193.3 155.9 L 194.5 155.0 L 195.7 154.2 L 196.9 153.4 L 198.1 152.5 L 199.4 151.6 L 200.6 150.8 L 201.8 149.9 L 203.0 149.0 L 204.2 148.1 L 205.4 147.2 L 206.6 146.3 L 207.8 145.4 L 209.0 144.5 L 210.2 143.5 L 211.5 142.6 L 212.7 141.6 L 213.9 140.7 L 215.1 139.7 L 216.3 138.7 L 217.5 137.7 L 218.7 136.7 L 219.9 135.7 L 221.1 134.7 L 222.3 133.6 L 223.5 132.6 L 224.8 131.6 L 226.0 130.5 L 227.2 129.4 L 228.4 128.3 L 229.6 127.3 L 230.8 126.2 L 232.0 125.1 L 233.2 123.9 L 234.4 122.8 L 235.6 121.7 L 236.9 120.5 L 238.1 119.4 L 239.3 118.2 L 240.5 117.1 L 241.7 115.9 L 242.9 114.7 L 244.1 113.5 L 245.3 112.3 L 246.5 111.0 L 247.7 109.8 L 249.0 108.6 L 250.2 107.3 L 251.4 106.0 L 252.6 104.8 L 253.8 103.5 L 255.0 102.2 L 256.2 100.9 L 257.4 99.6 L 258.6 98.2 L 259.8 96.9 L 261.0 95.6 L 262.3 94.2 L 263.5 92.8 L 264.7 91.5 L 265.9 90.1 L 267.1 88.7 L 268.3 87.3 L 269.5 85.8 L 270.7 84.4 L 271.9 83.0 L 273.1 81.5 L 274.4 80.0 L 275.6 78.6 L 276.8 77.1 L 278.0 75.6 L 279.2 74.1 L 280.4 72.6 L 281.6 71.0 L 282.8 69.5 L 284.0 67.9 L 285.2 66.4 L 286.5 64.8 L 287.7 63.2 L 288.9 61.6 L 290.1 60.0 L 291.3 58.4 L 292.5 56.7 L 293.7 55.1 L 294.9 53.4 L 296.1 51.8 L 297.3 50.1 L 298.5 48.4 L 299.8 46.7 L 301.0 45.0 L 302.2 43.3 L 303.4 41.5 L 304.6 39.8 L 305.8 38.0 L 307.0 36.3 L 308.2 34.5 L 309.4 32.7 L 310.6 30.9"/>
    <circle cx="107.4" cy="195.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="301.0" cy="45.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="170.3" cy="170.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="107.4" y1="170.0" x2="107.4" y2="195.0" stroke-width="1" stroke-dasharray="3 3"/>
    <line x1="301.0" y1="170.0" x2="301.0" y2="45.0" stroke-width="1" stroke-dasharray="3 3"/>
    <line x1="107.4" y1="167.0" x2="107.4" y2="173.0" stroke-width="1"/>
    <line x1="301.0" y1="167.0" x2="301.0" y2="173.0" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="334.0" y="186.0">x</text>
    <text x="36.0" y="22.0">y</text>
    <text x="107.4" y="163.0" text-anchor="middle">a</text>
    <text x="301.0" y="186.0" text-anchor="middle">b</text>
    <text x="170.3" y="190.0" text-anchor="middle">c</text>
  </g>
</svg>
<figcaption>Teorema degli zeri: f è continua su [a, b], f(a) &lt; 0 &lt; f(b), quindi il grafico attraversa l'asse x in almeno un punto c.</figcaption>
</figure>

!!! tip "Teorema degli zeri (Bolzano)"
    Sia $f$ continua su $[a, b]$ con $f(a)\,f(b) < 0$ (valori agli estremi di segno opposto). Allora esiste almeno un $c \in (a, b)$ con $f(c) = 0$. Se inoltre $f$ è strettamente monotona, lo zero è unico.

**Dimostrazione (per bisezione).** Sia per esempio $f(a) < 0 < f(b)$. Poniamo $a_0 = a$, $b_0 = b$.

1. Si considera il punto medio $m = \tfrac{a_0 + b_0}{2}$. Se $f(m) = 0$ abbiamo finito. Se $f(m) < 0$ si prende $[a_1, b_1] = [m, b_0]$, se $f(m) > 0$ si prende $[a_1, b_1] = [a_0, m]$. In ogni caso $f(a_1) < 0 < f(b_1)$.
2. Ripetendo si costruiscono intervalli $[a_n, b_n]$ uno dentro l'altro, con $f(a_n) < 0 < f(b_n)$ e lunghezza $b_n - a_n = \dfrac{b - a}{2^n} \to 0$.
3. Gli estremi sinistri $a_n$ possono solo spostarsi a destra, quelli destri $b_n$ solo a sinistra: $(a_n)$ è crescente e limitata superiormente da $b$, $(b_n)$ è decrescente e limitata inferiormente da $a$. Per il teorema sulle [successioni monotone](09-successioni.md#4-successioni-monotone) convergono: $a_n \to \alpha$ e $b_n \to \beta$. Per l'algebra dei limiti $\beta - \alpha = \lim (b_n - a_n) = 0$, quindi $\alpha = \beta$; chiamiamo $c$ questo limite comune. Poiché $a \leq a_n \leq b$ per ogni $n$, anche $c \in [a, b]$.
4. $f$ è continua in $c$ e $a_n \to c$, quindi $f(a_n) \to f(c)$ (collegamento fra limiti di funzioni e successioni). Ogni $f(a_n)$ è negativo, e una successione di numeri negativi non può avere limite positivo (permanenza del segno nella forma contronominale): $f(c) \leq 0$.
5. Allo stesso modo $b_n \to c$, quindi $f(b_n) \to f(c)$; ogni $f(b_n)$ è positivo, quindi $f(c) \geq 0$.
6. Da $f(c) \leq 0$ e $f(c) \geq 0$ segue $f(c) = 0$. Infine $c$ non è un estremo, perché $f(a) < 0$ e $f(b) > 0$: quindi $c \in (a, b)$.

**Unicità.** Se $f$ è strettamente monotona è [iniettiva](06-funzioni.md#41-monotonia-e-iniettivita): punti diversi hanno immagini diverse, quindi non possono esserci due punti in cui $f$ vale 0.

!!! info "Approfondimento"
    La dimostrazione è anche un algoritmo: il metodo di bisezione. A ogni passo l'intervallo che contiene lo zero si dimezza, quindi dopo 10 passi la sua lunghezza è circa un millesimo di quella iniziale.

!!! warning "Attenzione"
    La continuità serve: $f(x) = -1$ per $x < 0$ e $f(x) = 1$ per $x \geq 0$ cambia segno su $[-1, 1]$ ma non si annulla mai. E il teorema garantisce l'esistenza, non dice dove sia lo zero né quanti siano.

### 3.1 Conseguenze

!!! tip "Corollario (intervalli aperti)"
    Se $f$ è continua su $(a, b)$, con $a, b \in \overline{\mathbb{R}}$, e i limiti agli estremi esistono e hanno segno opposto, allora $f$ ha almeno uno zero in $(a, b)$.

**Esempio.** $f(x) = \dfrac{1}{x^3} - 3^x$ su $(0, +\infty)$: per $x \to 0^+$ tende a $+\infty$, per $x \to +\infty$ tende a $-\infty$. Ha almeno uno zero; ed è unico perché $f$ è strettamente decrescente (somma di due strettamente decrescenti).

**Esempio.** Ogni polinomio di grado dispari ha almeno uno zero reale: per $x \to \pm\infty$ tende a infiniti di segno opposto.

!!! tip "Corollario (intersezione di due grafici)"
    Se $f$ e $g$ sono continue su $[a, b]$, con $f(a) < g(a)$ e $f(b) > g(b)$, allora esiste $c \in (a, b)$ con $f(c) = g(c)$. Basta applicare il teorema degli zeri a $f - g$.

---

## 4. Il teorema di Weierstrass

!!! tip "Teorema di Weierstrass"
    Una funzione continua su un intervallo **chiuso e limitato** $[a, b]$ ha massimo e minimo assoluti.

Ogni ipotesi è necessaria:

| Ipotesi che manca | Controesempio |
| --- | --- |
| intervallo chiuso | $f(x) = x$ su $(0, 1)$: né massimo né minimo |
| intervallo limitato | $f(x) = x$ su $[0, +\infty)$: nessun massimo |
| continuità | $f(x) = M(x)$ (mantissa) su $[0, 1]$: vale $x$ su $[0, 1)$ e $0$ in $1$; il sup è 1 ma non è assunto, quindi non c'è massimo |

!!! tip "Corollario"
    Se $f$ è continua su $(a, b)$ (anche con $a = -\infty$ o $b = +\infty$) e tende a $+\infty$ a entrambi gli estremi, allora $f$ ha minimo assoluto.

**Dimostrazione.** L'idea: vicino agli estremi la funzione è grande, quindi il minimo va cercato in un intervallo chiuso e limitato interno, dove si può usare Weierstrass.

1. Si fissa un punto qualsiasi $x_1 \in (a, b)$.
2. Poiché $f \to +\infty$ per $x \to a^+$, esiste $\alpha \in (a, x_1)$ tale che $f(x) > f(x_1)$ per ogni $x \in (a, \alpha)$. Allo stesso modo, poiché $f \to +\infty$ per $x \to b^-$, esiste $\beta \in (x_1, b)$ tale che $f(x) > f(x_1)$ per ogni $x \in (\beta, b)$.
3. Su $[\alpha, \beta]$, chiuso e limitato, $f$ è continua: per Weierstrass ha un punto di minimo $x_m$. Poiché $x_1 \in [\alpha, \beta]$, si ha $f(x_m) \leq f(x_1)$.
4. Fuori da $[\alpha, \beta]$ vale $f(x) > f(x_1) \geq f(x_m)$. Dentro vale $f(x) \geq f(x_m)$ per il punto 3. Quindi $f(x) \geq f(x_m)$ per ogni $x \in (a, b)$: $x_m$ è un punto di minimo assoluto.

Esempio: $x^2 + \dfrac{1}{x^2}$ su $(0, +\infty)$ ha minimo (vale 2, in $x = 1$).

---

## 5. Il teorema dei valori intermedi

!!! tip "Teorema dei valori intermedi"
    Se $f$ è continua su $[a, b]$, assume tutti i valori compresi fra il minimo $m$ e il massimo $M$:

    $$
    f([a, b]) = [m, M].
    $$

**Dimostrazione.** Bisogna mostrare due inclusioni: i valori di $f$ stanno in $[m, M]$, e ogni numero di $[m, M]$ è un valore di $f$.

1. Per Weierstrass esistono $x_1, x_2 \in [a, b]$ con $f(x_1) = m$ (minimo) e $f(x_2) = M$ (massimo). Per definizione di minimo e massimo, $m \leq f(x) \leq M$ per ogni $x$: quindi $f([a, b]) \subseteq [m, M]$.
2. Viceversa sia $\lambda \in [m, M]$. Se $\lambda = m$ o $\lambda = M$ è assunto in $x_1$ o in $x_2$. Resta il caso $m < \lambda < M$.
3. Si sposta il problema su uno zero: la funzione $g(x) = f(x) - \lambda$ si annulla esattamente dove $f$ vale $\lambda$. È continua, e agli estremi dell'intervallo di estremi $x_1$ e $x_2$ (in qualunque ordine siano) vale $g(x_1) = m - \lambda < 0$ e $g(x_2) = M - \lambda > 0$.
4. Per il teorema degli zeri esiste $c$ fra $x_1$ e $x_2$ con $g(c) = 0$, cioè $f(c) = \lambda$. Quindi $[m, M] \subseteq f([a, b])$.

Più in generale:

!!! tip "Da ricordare"
    L'immagine di un **intervallo** tramite una funzione continua è un **intervallo**, di estremi $\inf f$ e $\sup f$ (inclusi o no a seconda che siano assunti).

Esempi:

- $\cos x$ su $[0, 4\pi]$ ha immagine $[-1, 1]$;
- $\sin x$ su $(0, 6\pi)$ ha ancora immagine $[-1, 1]$ (massimo e minimo sono assunti all'interno);
- $\tan x$ su $\left(-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right)$ ha immagine $\mathbb{R}$;
- $\arctan x$ su $\mathbb{R}$ ha immagine $\left(-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right)$: gli estremi non sono assunti.

### 5.1 Continuità, monotonia e inversa

!!! tip "Teorema"
    Sia $f$ continua su un intervallo $I$. Allora:

    1. $f$ è iniettiva **se e solo se** è strettamente monotona;
    2. in tal caso l'inversa $f^{-1}: f(I) \to I$ è anch'essa continua.

In generale strettamente monotona implica iniettiva, ma non il viceversa (si pensi a $\tfrac{1}{x}$); il viceversa vale per le funzioni continue **su un intervallo**, grazie ai valori intermedi. Dal punto 2 segue che $\sqrt[n]{x}$, $\log_a x$, $\arcsin x$, $\arccos x$, $\arctan x$ sono continue: sono inverse di funzioni continue e strettamente monotone su intervalli.

---

## Esercizi

1. Per quali valori di $a$ la funzione $f(x) = \begin{cases} x^2 + a & x \leq 1 \\ 3x - 1 & x > 1 \end{cases}$ è continua su $\mathbb{R}$?

    ??? question "Soluzione"
        I tratti sono continui; in $1$: limite sinistro $= f(1) = 1 + a$, limite destro $= 2$. Continua se $a = 1$.

2. Classificare i punti di discontinuità di $f(x) = \dfrac{x^2 - 1}{x^2 - x}$.

    ??? question "Soluzione"
        $f = \dfrac{(x - 1)(x + 1)}{x(x - 1)}$, dominio $x \neq 0, 1$. In $1$: $\lim = \tfrac{x + 1}{x} \to 2$, eliminabile. In $0$: $\tfrac{x + 1}{x} \to \pm\infty$ dai due lati, seconda specie.

3. Per quali $a$, $b$ la funzione $f(x) = \begin{cases} a + bx & x \leq 0 \\ \dfrac{1 - \cos(2x)}{x} & x > 0 \end{cases}$ è continua?

    ??? question "Soluzione"
        Limite destro in 0: $\dfrac{1 - \cos 2x}{(2x)^2}\cdot 4x \to \tfrac{1}{2}\cdot 0 = 0$. Serve $f(0) = a = 0$; $b$ è libero.

4. Dimostrare che l'equazione $x^5 + 2x - 1 = 0$ ha una e una sola soluzione reale, e che sta in $(0, 1)$.

    ??? question "Soluzione"
        $f(x) = x^5 + 2x - 1$ è continua e strettamente crescente (somma di crescenti). $f(0) = -1 < 0$, $f(1) = 2 > 0$: per il teorema degli zeri c'è una soluzione in $(0, 1)$, unica per la stretta monotonia.

5. Dimostrare che $e^{-x} = x$ ha una soluzione in $(0, 1)$.

    ??? question "Soluzione"
        $g(x) = e^{-x} - x$ è continua, $g(0) = 1 > 0$, $g(1) = e^{-1} - 1 < 0$. Per il teorema degli zeri esiste $c \in (0, 1)$ con $g(c) = 0$.

6. Determinare l'immagine di $f(x) = \dfrac{x^2}{1 + x^2}$ su $\mathbb{R}$ e di $g(x) = |\ln(|x| + 1)|$ sul suo dominio.

    ??? question "Soluzione"
        $f$ è continua, pari, $f(0) = 0$, $0 \leq f < 1$ e $f \to 1$ all'infinito: immagine $[0, 1)$. $g$ è definita su $\mathbb{R}$, $|x| + 1 \geq 1$ quindi $\ln(|x| + 1) \geq 0$ e $g = \ln(|x| + 1)$, continua con $g(0) = 0$ e $g \to +\infty$: immagine $[0, +\infty)$.

7. Dare un esempio di funzione strettamente crescente su $\mathbb{R}$ ma non continua.

    ??? question "Soluzione"
        $f(x) = x$ per $x < 0$, $f(x) = x + 1$ per $x \geq 0$: strettamente crescente, con un salto di ampiezza 1 in $0$ (discontinuità di prima specie, l'unico tipo possibile per una monotona).

8. Una funzione continua su $[0, 2]$ con $f(0) = f(2)$. Dimostrare che esiste $c \in [0, 1]$ con $f(c) = f(c + 1)$.

    ??? question "Soluzione"
        $g(x) = f(x + 1) - f(x)$ è continua su $[0, 1]$, con $g(0) + g(1) = f(2) - f(0) = 0$. Se $g(0) = 0$ si prende $c = 0$; altrimenti $g(0)$ e $g(1)$ hanno segno opposto e il teorema degli zeri dà $c \in (0, 1)$.

---

!!! note "Vedi anche"
    [Simboli di Landau e calcolo dei limiti](12-simboli-di-landau.md) — il metodo pratico per le forme indeterminate.
