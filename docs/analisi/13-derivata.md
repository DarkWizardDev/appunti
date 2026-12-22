# La derivata

La derivata misura quanto rapidamente cambia una funzione: geometricamente è la pendenza della retta tangente al grafico, fisicamente è una velocità. Il capitolo dà la definizione, calcola le derivate delle funzioni elementari, ricava le regole di derivazione e classifica i punti in cui una funzione continua non è derivabile.

!!! note "Prerequisiti"
    [Limiti di funzioni](10-limiti-di-funzioni.md) · [Continuità](11-continuita.md) · [Simboli di Landau e calcolo dei limiti](12-simboli-di-landau.md)

---

## 1. Rapporto incrementale e derivata

<figure>
<svg viewBox="0 0 400 280" width="400" role="img" aria-label="Grafico di x al quadrato meno 2x con una retta secante e la retta tangente nel punto di ascissa 3" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="214.8" x2="382.0" y2="214.8" stroke-width="1"/>
    <line x1="65.2" y1="258.0" x2="65.2" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 376.0 210.8 L 382.0 214.8 L 376.0 218.8"/>
    <path stroke-width="1" d="M 61.2 24.0 L 65.2 18.0 L 69.2 24.0"/>
    <path stroke-width="2.2" d="M 30.0 187.3 L 31.5 188.8 L 33.0 190.2 L 34.6 191.6 L 36.1 193.0 L 37.6 194.4 L 39.1 195.7 L 40.7 197.0 L 42.2 198.3 L 43.7 199.6 L 45.2 200.8 L 46.8 202.0 L 48.3 203.2 L 49.8 204.4 L 51.3 205.5 L 52.9 206.6 L 54.4 207.7 L 55.9 208.8 L 57.4 209.8 L 59.0 210.9 L 60.5 211.9 L 62.0 212.8 L 63.5 213.8 L 65.1 214.7 L 66.6 215.6 L 68.1 216.5 L 69.6 217.4 L 71.2 218.2 L 72.7 219.0 L 74.2 219.8 L 75.7 220.6 L 77.2 221.3 L 78.8 222.0 L 80.3 222.7 L 81.8 223.4 L 83.3 224.0 L 84.9 224.6 L 86.4 225.2 L 87.9 225.8 L 89.4 226.4 L 91.0 226.9 L 92.5 227.4 L 94.0 227.9 L 95.5 228.3 L 97.1 228.7 L 98.6 229.1 L 100.1 229.5 L 101.6 229.9 L 103.2 230.2 L 104.7 230.5 L 106.2 230.8 L 107.7 231.1 L 109.3 231.3 L 110.8 231.5 L 112.3 231.7 L 113.8 231.9 L 115.4 232.0 L 116.9 232.2 L 118.4 232.3 L 119.9 232.3 L 121.4 232.4 L 123.0 232.4 L 124.5 232.4 L 126.0 232.4 L 127.5 232.3 L 129.1 232.3 L 130.6 232.2 L 132.1 232.0 L 133.6 231.9 L 135.2 231.7 L 136.7 231.5 L 138.2 231.3 L 139.7 231.1 L 141.3 230.8 L 142.8 230.6 L 144.3 230.2 L 145.8 229.9 L 147.4 229.6 L 148.9 229.2 L 150.4 228.8 L 151.9 228.3 L 153.5 227.9 L 155.0 227.4 L 156.5 226.9 L 158.0 226.4 L 159.6 225.9 L 161.1 225.3 L 162.6 224.7 L 164.1 224.1 L 165.6 223.4 L 167.2 222.8 L 168.7 222.1 L 170.2 221.4 L 171.7 220.6 L 173.3 219.9 L 174.8 219.1 L 176.3 218.3 L 177.8 217.4 L 179.4 216.6 L 180.9 215.7 L 182.4 214.8 L 183.9 213.9 L 185.5 212.9 L 187.0 211.9 L 188.5 210.9 L 190.0 209.9 L 191.6 208.9 L 193.1 207.8 L 194.6 206.7 L 196.1 205.6 L 197.7 204.5 L 199.2 203.3 L 200.7 202.1 L 202.2 200.9 L 203.8 199.7 L 205.3 198.4 L 206.8 197.1 L 208.3 195.8 L 209.8 194.5 L 211.4 193.1 L 212.9 191.7 L 214.4 190.3 L 215.9 188.9 L 217.5 187.5 L 219.0 186.0 L 220.5 184.5 L 222.0 183.0 L 223.6 181.4 L 225.1 179.8 L 226.6 178.3 L 228.1 176.6 L 229.7 175.0 L 231.2 173.3 L 232.7 171.6 L 234.2 169.9 L 235.8 168.2 L 237.3 166.4 L 238.8 164.6 L 240.3 162.8 L 241.9 161.0 L 243.4 159.2 L 244.9 157.3 L 246.4 155.4 L 248.0 153.4 L 249.5 151.5 L 251.0 149.5 L 252.5 147.5 L 254.0 145.5 L 255.6 143.5 L 257.1 141.4 L 258.6 139.3 L 260.1 137.2 L 261.7 135.0 L 263.2 132.9 L 264.7 130.7 L 266.2 128.5 L 267.8 126.2 L 269.3 124.0 L 270.8 121.7 L 272.3 119.4 L 273.9 117.1 L 275.4 114.7 L 276.9 112.3 L 278.4 109.9 L 280.0 107.5 L 281.5 105.0 L 283.0 102.6 L 284.5 100.1 L 286.1 97.6 L 287.6 95.0 L 289.1 92.4 L 290.6 89.8 L 292.2 87.2 L 293.7 84.6 L 295.2 81.9 L 296.7 79.2 L 298.2 76.5 L 299.8 73.8 L 301.3 71.0 L 302.8 68.2 L 304.3 65.4 L 305.9 62.6 L 307.4 59.8 L 308.9 56.9 L 310.4 54.0 L 312.0 51.0 L 313.5 48.1 L 315.0 45.1 L 316.5 42.1 L 318.1 39.1 L 319.6 36.1 L 321.1 33.0 L 322.6 29.9 L 324.2 26.8 L 325.7 23.6 L 327.2 20.5 L 328.7 17.3 L 330.3 14.1 L 331.8 12.4"/>
    <path stroke-width="1.3" stroke-dasharray="6 4" d="M 175.8 267.6 L 176.9 266.0 L 178.0 264.3 L 179.0 262.6 L 180.1 260.8 L 181.1 259.1 L 182.2 257.4 L 183.2 255.7 L 184.3 254.0 L 185.3 252.3 L 186.4 250.6 L 187.5 248.9 L 188.5 247.2 L 189.6 245.4 L 190.6 243.7 L 191.7 242.0 L 192.7 240.3 L 193.8 238.6 L 194.8 236.9 L 195.9 235.2 L 197.0 233.5 L 198.0 231.8 L 199.1 230.0 L 200.1 228.3 L 201.2 226.6 L 202.2 224.9 L 203.3 223.2 L 204.3 221.5 L 205.4 219.8 L 206.4 218.1 L 207.5 216.4 L 208.6 214.7 L 209.6 212.9 L 210.7 211.2 L 211.7 209.5 L 212.8 207.8 L 213.8 206.1 L 214.9 204.4 L 215.9 202.7 L 217.0 201.0 L 218.1 199.3 L 219.1 197.5 L 220.2 195.8 L 221.2 194.1 L 222.3 192.4 L 223.3 190.7 L 224.4 189.0 L 225.4 187.3 L 226.5 185.6 L 227.6 183.9 L 228.6 182.1 L 229.7 180.4 L 230.7 178.7 L 231.8 177.0 L 232.8 175.3 L 233.9 173.6 L 234.9 171.9 L 236.0 170.2 L 237.0 168.5 L 238.1 166.8 L 239.2 165.0 L 240.2 163.3 L 241.3 161.6 L 242.3 159.9 L 243.4 158.2 L 244.4 156.5 L 245.5 154.8 L 246.5 153.1 L 247.6 151.4 L 248.7 149.6 L 249.7 147.9 L 250.8 146.2 L 251.8 144.5 L 252.9 142.8 L 253.9 141.1 L 255.0 139.4 L 256.0 137.7 L 257.1 136.0 L 258.2 134.2 L 259.2 132.5 L 260.3 130.8 L 261.3 129.1 L 262.4 127.4 L 263.4 125.7 L 264.5 124.0 L 265.5 122.3 L 266.6 120.6 L 267.6 118.9 L 268.7 117.1 L 269.8 115.4 L 270.8 113.7 L 271.9 112.0 L 272.9 110.3 L 274.0 108.6 L 275.0 106.9 L 276.1 105.2 L 277.1 103.5 L 278.2 101.7 L 279.3 100.0 L 280.3 98.3 L 281.4 96.6 L 282.4 94.9 L 283.5 93.2 L 284.5 91.5 L 285.6 89.8 L 286.6 88.1 L 287.7 86.3 L 288.8 84.6 L 289.8 82.9 L 290.9 81.2 L 291.9 79.5 L 293.0 77.8 L 294.0 76.1 L 295.1 74.4 L 296.1 72.7 L 297.2 71.0 L 298.2 69.2 L 299.3 67.5 L 300.4 65.8 L 301.4 64.1 L 302.5 62.4 L 303.5 60.7 L 304.6 59.0 L 305.6 57.3 L 306.7 55.6 L 307.7 53.8 L 308.8 52.1 L 309.9 50.4 L 310.9 48.7 L 312.0 47.0 L 313.0 45.3 L 314.1 43.6 L 315.1 41.9 L 316.2 40.2 L 317.2 38.4 L 318.3 36.7 L 319.4 35.0 L 320.4 33.3 L 321.5 31.6 L 322.5 29.9 L 323.6 28.2 L 324.6 26.5 L 325.7 24.8 L 326.7 23.1 L 327.8 21.3 L 328.8 19.6 L 329.9 17.9 L 331.0 16.2 L 332.0 14.5 L 333.1 12.8 L 334.1 12.4"/>
    <path stroke-width="1.6" d="M 152.5 267.6 L 153.6 267.0 L 154.6 265.8 L 155.7 264.5 L 156.7 263.2 L 157.8 262.0 L 158.8 260.7 L 159.9 259.4 L 161.0 258.2 L 162.0 256.9 L 163.1 255.6 L 164.1 254.4 L 165.2 253.1 L 166.2 251.8 L 167.3 250.6 L 168.3 249.3 L 169.4 248.0 L 170.5 246.8 L 171.5 245.5 L 172.6 244.2 L 173.6 243.0 L 174.7 241.7 L 175.7 240.4 L 176.8 239.2 L 177.8 237.9 L 178.9 236.6 L 180.0 235.4 L 181.0 234.1 L 182.1 232.8 L 183.1 231.6 L 184.2 230.3 L 185.2 229.0 L 186.3 227.8 L 187.3 226.5 L 188.4 225.2 L 189.4 224.0 L 190.5 222.7 L 191.6 221.4 L 192.6 220.2 L 193.7 218.9 L 194.7 217.6 L 195.8 216.3 L 196.8 215.1 L 197.9 213.8 L 198.9 212.5 L 200.0 211.3 L 201.1 210.0 L 202.1 208.7 L 203.2 207.5 L 204.2 206.2 L 205.3 204.9 L 206.3 203.7 L 207.4 202.4 L 208.4 201.1 L 209.5 199.9 L 210.6 198.6 L 211.6 197.3 L 212.7 196.1 L 213.7 194.8 L 214.8 193.5 L 215.8 192.3 L 216.9 191.0 L 217.9 189.7 L 219.0 188.5 L 220.0 187.2 L 221.1 185.9 L 222.2 184.7 L 223.2 183.4 L 224.3 182.1 L 225.3 180.9 L 226.4 179.6 L 227.4 178.3 L 228.5 177.1 L 229.5 175.8 L 230.6 174.5 L 231.7 173.3 L 232.7 172.0 L 233.8 170.7 L 234.8 169.5 L 235.9 168.2 L 236.9 166.9 L 238.0 165.7 L 239.0 164.4 L 240.1 163.1 L 241.2 161.9 L 242.2 160.6 L 243.3 159.3 L 244.3 158.1 L 245.4 156.8 L 246.4 155.5 L 247.5 154.3 L 248.5 153.0 L 249.6 151.7 L 250.6 150.5 L 251.7 149.2 L 252.8 147.9 L 253.8 146.7 L 254.9 145.4 L 255.9 144.1 L 257.0 142.9 L 258.0 141.6 L 259.1 140.3 L 260.1 139.0 L 261.2 137.8 L 262.3 136.5 L 263.3 135.2 L 264.4 134.0 L 265.4 132.7 L 266.5 131.4 L 267.5 130.2 L 268.6 128.9 L 269.6 127.6 L 270.7 126.4 L 271.8 125.1 L 272.8 123.8 L 273.9 122.6 L 274.9 121.3 L 276.0 120.0 L 277.0 118.8 L 278.1 117.5 L 279.1 116.2 L 280.2 115.0 L 281.2 113.7 L 282.3 112.4 L 283.4 111.2 L 284.4 109.9 L 285.5 108.6 L 286.5 107.4 L 287.6 106.1 L 288.6 104.8 L 289.7 103.6 L 290.7 102.3 L 291.8 101.0 L 292.9 99.8 L 293.9 98.5 L 295.0 97.2 L 296.0 96.0 L 297.1 94.7 L 298.1 93.4 L 299.2 92.2 L 300.2 90.9 L 301.3 89.6 L 302.4 88.4 L 303.4 87.1 L 304.5 85.8 L 305.5 84.6 L 306.6 83.3 L 307.6 82.0 L 308.7 80.8 L 309.7 79.5 L 310.8 78.2 L 311.8 77.0 L 312.9 75.7 L 314.0 74.4 L 315.0 73.2 L 316.1 71.9 L 317.1 70.6 L 318.2 69.4 L 319.2 68.1 L 320.3 66.8 L 321.3 65.6 L 322.4 64.3 L 323.5 63.0 L 324.5 61.8 L 325.6 60.5 L 326.6 59.2 L 327.7 57.9 L 328.7 56.7 L 329.8 55.4 L 330.8 54.1 L 331.9 52.9 L 333.0 51.6 L 334.0 50.3 L 335.1 49.1 L 336.1 47.8 L 337.2 46.5 L 338.2 45.3 L 339.3 44.0 L 340.3 42.7 L 341.4 41.5 L 342.4 40.2 L 343.5 38.9 L 344.6 37.7 L 345.6 36.4 L 346.7 35.1 L 347.7 33.9 L 348.8 32.6 L 349.8 31.3 L 350.9 30.1 L 351.9 28.8 L 353.0 27.5 L 354.1 26.3 L 355.1 25.0 L 356.2 23.7 L 357.2 22.5 L 358.3 21.2"/>
    <circle cx="241.0" cy="162.0" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="323.1" cy="28.9" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="241.0" y1="214.8" x2="241.0" y2="162.0" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="323.1" y1="214.8" x2="323.1" y2="28.9" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="241.0" y1="162.0" x2="323.1" y2="162.0" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="323.1" y1="162.0" x2="323.1" y2="28.9" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="241.0" y1="211.8" x2="241.0" y2="217.8" stroke-width="1"/>
    <line x1="323.1" y1="211.8" x2="323.1" y2="217.8" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="374.0" y="230.8">x</text>
    <text x="71.2" y="22.0">y</text>
    <text x="241.0" y="230.8" text-anchor="middle">x₀</text>
    <text x="323.1" y="230.8" text-anchor="middle">x</text>
    <text x="232.2" y="153.2" text-anchor="end">P</text>
    <text x="314.3" y="21.9" text-anchor="end">Q</text>
    <text x="282.1" y="176.1" text-anchor="middle" font-size="11">Δx</text>
    <text x="329.0" y="95.5" text-anchor="start" font-size="11">Δf</text>
    <text x="345.0" y="53.0" text-anchor="start" font-size="11">tangente</text>
    <text x="272.0" y="95.0" text-anchor="end" font-size="11">secante</text>
  </g>
</svg>
<figcaption>Quando Q si avvicina a P lungo la curva, la secante PQ (tratteggio) ruota fino alla tangente in P; la pendenza Δf/Δx tende alla derivata f′(x₀).</figcaption>
</figure>

Sia $f$ definita in un intorno di $x_0$. Dati i punti $P = (x_0, f(x_0))$ e $Q = (x, f(x))$ del grafico, la pendenza della retta secante $PQ$ è il **rapporto incrementale**

$$
\frac{\Delta f}{\Delta x} = \frac{f(x) - f(x_0)}{x - x_0} = \frac{f(x_0 + h) - f(x_0)}{h}, \qquad h = x - x_0.
$$

Quando $x \to x_0$, il punto $Q$ scorre verso $P$ e la secante tende a una posizione limite, la **tangente**.

!!! tip "Da ricordare"
    $f$ è **derivabile** in $x_0$ se esiste **finito**

    $$
    f'(x_0) = \lim_{h\to 0}\frac{f(x_0 + h) - f(x_0)}{h}.
    $$

    Il numero $f'(x_0)$ è la **derivata** di $f$ in $x_0$ e la retta tangente al grafico in $P$ è

    $$
    y = f(x_0) + f'(x_0)(x - x_0).
    $$

Altre notazioni: $Df(x_0)$, $\dfrac{df}{dx}(x_0)$, $\dot f(x_0)$ (in fisica, per derivate rispetto al tempo).

### Esempio svolto

**Testo.** Calcolare con la definizione la derivata di $f(x) = x^2 - 2x$ in $x_0 = 3$ e scrivere la tangente.

**Svolgimento.**

1. $f(3 + h) - f(3) = (9 + 6h + h^2 - 6 - 2h) - 3 = 4h + h^2$.
2. Rapporto incrementale: $\dfrac{4h + h^2}{h} = 4 + h \to 4$.
3. Tangente: $y = 3 + 4(x - 3)$.

**Risultato.** $f'(3) = 4$, tangente $y = 4x - 9$.

### 1.1 La funzione derivata

L'insieme dei punti in cui $f$ è derivabile è il dominio di una nuova funzione, la **funzione derivata** $f': x \mapsto f'(x)$. Derivando ancora si ottengono la derivata seconda $f''$, la terza $f'''$ e in generale la derivata $n$-esima $f^{(n)}$.

### 1.2 Tangente verticale

Se il rapporto incrementale tende a $+\infty$ o $-\infty$, la funzione **non** è derivabile (la derivata deve essere finita), ma il grafico ha tangente verticale. Esempio: $f(x) = \sqrt[3]{x - 5}$ in $x_0 = 5$:

$$
\frac{\sqrt[3]{h}}{h} = \frac{1}{h^{2/3}} \to +\infty.
$$

La funzione è continua in 5 ma non derivabile; la tangente è la retta $x = 5$.

---

## 2. Derivabilità e continuità

!!! tip "Teorema"
    Se $f$ è derivabile in $x_0$, allora è continua in $x_0$.

**Dimostrazione.** Continua in $x_0$ vuol dire $f(x) \to f(x_0)$, cioè $f(x) - f(x_0) \to 0$. L'unica informazione è che il rapporto incrementale ha limite finito; il trucco è farlo comparire moltiplicando e dividendo per $x - x_0$, che è diverso da 0 per $x \neq x_0$:

$$
f(x) - f(x_0) = \frac{f(x) - f(x_0)}{x - x_0}\cdot(x - x_0).
$$

Per $x \to x_0$ il primo fattore tende a $f'(x_0)$, che è un numero finito, e il secondo tende a 0. Per l'algebra dei limiti il prodotto tende a $f'(x_0) \cdot 0 = 0$. Quindi $f(x) \to f(x_0)$.

Il fatto che $f'(x_0)$ sia **finito** è essenziale: con una tangente verticale il prodotto sarebbe una forma $\infty \cdot 0$.

!!! warning "Attenzione"
    Il viceversa è falso: $|x|$ e $\sqrt[3]{x}$ sono continue in $0$ ma non derivabili.

### 2.1 Derivata e approssimazione lineare

La definizione di derivata si riscrive con i [simboli di Landau](12-simboli-di-landau.md): $\tfrac{f(x) - f(x_0)}{x - x_0} = f'(x_0) + o(1)$, cioè

!!! tip "Da ricordare"
    $f$ è derivabile in $x_0$ se e solo se esiste un numero $m$ tale che

    $$
    f(x) = f(x_0) + m(x - x_0) + o(x - x_0) \qquad (x \to x_0),
    $$

    e in tal caso $m = f'(x_0)$.

La tangente è quindi la retta che **meglio approssima** il grafico vicino a $x_0$: l'errore che si commette sostituendo $f$ con la tangente è trascurabile rispetto alla distanza $x - x_0$. Gli sviluppi della sezione 2 del capitolo sui simboli di Landau ($e^x = 1 + x + o(x)$, $\sin x = x + o(x)$...) sono le tangenti nell'origine.

---

## 3. Derivate delle funzioni elementari

**Potenze.** Per $\alpha \in \mathbb{R}$ e $x > 0$ (o dove la potenza è definita):

$$
\frac{(x + h)^\alpha - x^\alpha}{h} = x^\alpha\cdot\frac{\left(1 + \frac{h}{x}\right)^\alpha - 1}{h} = x^\alpha\cdot\frac{\alpha\frac{h}{x} + o(h)}{h} \to \alpha x^{\alpha - 1}.
$$

Per esempio $D x^7 = 7x^6$, $\ D\sqrt{x} = \dfrac{1}{2\sqrt{x}}$ ($x > 0$), $\ D x^{2/3} = \dfrac{2}{3\sqrt[3]{x}}$ ($x \neq 0$).

**Seno.** Con la prostaferesi:

$$
\frac{\sin(x + h) - \sin x}{h} = \frac{2\sin\frac{h}{2}\cos\left(x + \frac{h}{2}\right)}{h} = \frac{\sin\frac{h}{2}}{\frac{h}{2}}\cos\left(x + \frac{h}{2}\right) \to \cos x.
$$

**Coseno.** Analogamente $\dfrac{\cos(x + h) - \cos x}{h} = -\dfrac{\sin\frac{h}{2}}{\frac{h}{2}}\sin\left(x + \frac{h}{2}\right) \to -\sin x$.

**Esponenziale.** $\dfrac{e^{x + h} - e^x}{h} = e^x\cdot\dfrac{e^h - 1}{h} \to e^x$. Per una base qualsiasi, da $a^x = e^{x\ln a}$: $D a^x = a^x\ln a$.

**Logaritmo.** $\dfrac{\ln(x + h) - \ln x}{h} = \dfrac{\ln\left(1 + \frac{h}{x}\right)}{h} \to \dfrac{1}{x}$.

!!! info "Approfondimento"
    $D e^x = e^x$ ha un significato geometrico: in ogni punto la pendenza della tangente al grafico di $e^x$ è uguale all'ordinata. È la proprietà che rende $e$ la base «naturale».

!!! tip "Da ricordare: tabella delle derivate"
    | $f(x)$ | $f'(x)$ | | $f(x)$ | $f'(x)$ |
    | --- | --- | --- | --- | --- |
    | $c$ (costante) | $0$ | | $\tan x$ | $1 + \tan^2 x = \dfrac{1}{\cos^2 x}$ |
    | $x^\alpha$ | $\alpha x^{\alpha - 1}$ | | $\arcsin x$ | $\dfrac{1}{\sqrt{1 - x^2}}$ |
    | $e^x$ | $e^x$ | | $\arccos x$ | $-\dfrac{1}{\sqrt{1 - x^2}}$ |
    | $a^x$ | $a^x\ln a$ | | $\arctan x$ | $\dfrac{1}{1 + x^2}$ |
    | $\ln\lvert x\rvert$ | $\dfrac{1}{x}$ | | $\sinh x$ | $\cosh x$ |
    | $\log_a x$ | $\dfrac{1}{x\ln a}$ | | $\cosh x$ | $\sinh x$ |
    | $\sin x$ | $\cos x$ | | $\lvert x\rvert$ | $\operatorname{sgn} x$ ($x \neq 0$) |
    | $\cos x$ | $-\sin x$ | | $\operatorname{arccot} x$ | $-\dfrac{1}{1 + x^2}$ |

---

## 4. Regole di derivazione

!!! tip "Da ricordare"
    Se $f$ e $g$ sono derivabili in $x$:

    $$
    \begin{aligned}
    (f \pm g)' &= f' \pm g' & (c f)' &= c f' \\
    (f g)' &= f' g + f g' & \left(\frac{1}{g}\right)' &= -\frac{g'}{g^2} \\
    \left(\frac{f}{g}\right)' &= \frac{f' g - f g'}{g^2} & (f g h)' &= f' g h + f g' h + f g h'
    \end{aligned}
    $$

    (quelle di $\frac{1}{g}$ e $\frac{f}{g}$ dove $g \neq 0$).

**Dimostrazione del prodotto.** Bisogna calcolare il limite del rapporto incrementale di $fg$. Nel numeratore cambiano insieme sia $f$ sia $g$; il trucco è farle cambiare una alla volta, aggiungendo e togliendo il termine «misto» $f(x + h)g(x)$:

$$
f(x + h)g(x + h) - f(x)g(x) = \underbrace{f(x + h)g(x + h) - f(x + h)g(x)}_{\text{cambia solo } g} + \underbrace{f(x + h)g(x) - f(x)g(x)}_{\text{cambia solo } f}.
$$

Raccogliendo $f(x + h)$ nel primo gruppo e $g(x)$ nel secondo, e dividendo per $h$:

$$
\frac{f(x + h)g(x + h) - f(x)g(x)}{h} = f(x + h)\,\frac{g(x + h) - g(x)}{h} + g(x)\,\frac{f(x + h) - f(x)}{h}.
$$

Per $h \to 0$:

- $f(x + h) \to f(x)$, perché $f$ è derivabile e quindi continua in $x$;
- $\frac{g(x + h) - g(x)}{h} \to g'(x)$ e $\frac{f(x + h) - f(x)}{h} \to f'(x)$, per definizione di derivata;
- $g(x)$ non dipende da $h$.

Per l'algebra dei limiti il secondo membro tende a $f(x)g'(x) + g(x)f'(x)$.

**Dimostrazione del reciproco.** Sia $g(x) \neq 0$.

1. Perché $\frac{1}{g(x + h)}$ abbia senso serve $g(x + h) \neq 0$. Poiché $g$ è continua in $x$ e $g(x) \neq 0$, per la permanenza del segno $g(x + h)$ ha lo stesso segno di $g(x)$ per $h$ abbastanza piccolo: in particolare non è nullo.
2. Si riduce allo stesso denominatore la differenza fra i due reciproci:

    $$
    \frac{1}{g(x + h)} - \frac{1}{g(x)} = \frac{g(x) - g(x + h)}{g(x + h)\,g(x)} = -\frac{g(x + h) - g(x)}{g(x + h)\,g(x)}.
    $$

3. Dividendo per $h$ compare il rapporto incrementale di $g$:

    $$
    \frac{1}{h}\left(\frac{1}{g(x + h)} - \frac{1}{g(x)}\right) = -\frac{g(x + h) - g(x)}{h}\cdot\frac{1}{g(x + h)\,g(x)}.
    $$

4. Per $h \to 0$ il rapporto incrementale tende a $g'(x)$ e, per la continuità, $g(x + h)\,g(x) \to g(x)^2$. Quindi il limite è $-\dfrac{g'(x)}{g(x)^2}$.

**Quoziente.** Si scrive $\frac{f}{g} = f\cdot\frac{1}{g}$ e si applicano le due regole appena dimostrate:

$$
\left(\frac{f}{g}\right)' = f'\cdot\frac{1}{g} + f\cdot\left(-\frac{g'}{g^2}\right) = \frac{f'g}{g^2} - \frac{fg'}{g^2} = \frac{f'g - fg'}{g^2}.
$$

Esempio: $D\tan x = D\dfrac{\sin x}{\cos x} = \dfrac{\cos^2 x + \sin^2 x}{\cos^2 x} = \dfrac{1}{\cos^2 x}$.

### 4.1 Derivata della funzione composta

!!! tip "Teorema (regola della catena)"
    Se $g$ è derivabile in $x$ e $f$ è derivabile in $g(x)$, allora $f \circ g$ è derivabile in $x$ e

    $$
    \big(f(g(x))\big)' = f'\big(g(x)\big)\cdot g'(x).
    $$

Si deriva la funzione «esterna» calcolata nella «interna», e si moltiplica per la derivata della interna.

Esempi:

- $D\ln(x^2 + x + 1) = \dfrac{2x + 1}{x^2 + x + 1}$;
- $D e^{\sin x} = e^{\sin x}\cos x$;
- $D\sqrt{1 + \cos^2 x} = \dfrac{-2\cos x\sin x}{2\sqrt{1 + \cos^2 x}} = -\dfrac{\sin 2x}{2\sqrt{1 + \cos^2 x}}$;
- $D f(x)^{g(x)} = D e^{g\ln f} = f^g\left(g'\ln f + g\dfrac{f'}{f}\right)$. Per esempio $D x^x = x^x(\ln x + 1)$.

### 4.2 Derivata della funzione inversa

!!! tip "Teorema"
    Sia $f$ continua e strettamente monotona su un intervallo, derivabile in $x_0$ con $f'(x_0) \neq 0$. Allora $f^{-1}$ è derivabile in $y_0 = f(x_0)$ e

    $$
    (f^{-1})'(y_0) = \frac{1}{f'(x_0)} = \frac{1}{f'\big(f^{-1}(y_0)\big)}.
    $$

Geometricamente: il grafico di $f^{-1}$ è il simmetrico di quello di $f$ rispetto alla bisettrice, e la simmetria trasforma una retta di pendenza $m$ in una di pendenza $\tfrac{1}{m}$. Se $f'(x_0) = 0$, la tangente orizzontale diventa verticale e l'inversa non è derivabile.

Esempi:

- $y = \arctan x$, cioè $x = \tan y$: $\ D\arctan x = \dfrac{1}{1 + \tan^2 y} = \dfrac{1}{1 + x^2}$.
- $y = \arcsin x$, cioè $x = \sin y$ con $y \in (-\tfrac{\pi}{2}, \tfrac{\pi}{2})$: $\ D\arcsin x = \dfrac{1}{\cos y} = \dfrac{1}{\sqrt{1 - x^2}}$ (il coseno è positivo in quell'intervallo).

### Esempio svolto

**Testo.** Sia $f(x) = x^3 + x + 2$. Verificare che è invertibile e calcolare $(f^{-1})'(4)$.

**Svolgimento.**

1. $f'(x) = 3x^2 + 1 > 0$: $f$ è strettamente crescente, quindi invertibile.
2. Si cerca $x_0$ con $f(x_0) = 4$: $x_0 = 1$ (infatti $1 + 1 + 2 = 4$).
3. $f'(1) = 4$.

**Risultato.** $(f^{-1})'(4) = \dfrac{1}{4}$, senza bisogno di conoscere l'espressione di $f^{-1}$.

---

## 5. Punti di non derivabilità

### 5.1 Derivate destra e sinistra

$$
f'_+(x_0) = \lim_{h\to 0^+}\frac{f(x_0 + h) - f(x_0)}{h}, \qquad f'_-(x_0) = \lim_{h\to 0^-}\frac{f(x_0 + h) - f(x_0)}{h}.
$$

$f$ è derivabile in $x_0$ se e solo se le derivate destra e sinistra esistono finite e sono uguali.

### 5.2 Classificazione

<figure>
<svg viewBox="0 0 200 150" width="200" role="img" aria-label="Punto angoloso" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="10" y1="120" x2="190" y2="120" stroke-width="1"/>
    <line x1="100" y1="130" x2="100" y2="10" stroke-width="1"/>
    <path d="M 20 40 L 100 110 Q 140 50 185 30" stroke-width="2.2"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif" text-anchor="middle"><text x="100" y="146">punto angoloso</text></g>
</svg>
<svg viewBox="0 0 200 150" width="200" role="img" aria-label="Cuspide" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="10" y1="120" x2="190" y2="120" stroke-width="1"/>
    <line x1="100" y1="130" x2="100" y2="10" stroke-width="1"/>
    <path d="M 20 30 Q 90 40 100 110 Q 110 40 180 30" stroke-width="2.2"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif" text-anchor="middle"><text x="100" y="146">cuspide</text></g>
</svg>
<svg viewBox="0 0 200 150" width="200" role="img" aria-label="Flesso a tangente verticale" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="10" y1="120" x2="190" y2="120" stroke-width="1"/>
    <line x1="100" y1="130" x2="100" y2="10" stroke-width="1"/>
    <path d="M 20 105 Q 92 100 100 70 Q 108 40 180 35" stroke-width="2.2"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif" text-anchor="middle"><text x="100" y="146">flesso a tangente verticale</text></g>
</svg>
<figcaption>I tre casi più comuni di punti in cui una funzione continua non è derivabile.</figcaption>
</figure>

Sia $f$ continua in $x_0$ ma non derivabile.

!!! tip "Da ricordare"
    | Tipo | Derivate laterali | Esempio |
    | --- | --- | --- |
    | **punto angoloso** | diverse, almeno una finita | $\lvert x - 2\rvert$ in $2$: $f'_- = -1$, $f'_+ = 1$ |
    | **cuspide** | infinite di segno opposto | $\sqrt{\lvert x\rvert}$ in $0$: $f'_- = -\infty$, $f'_+ = +\infty$ |
    | **flesso a tangente verticale** | infinite dello stesso segno | $\sqrt[3]{x}$ in $0$: entrambe $+\infty$ |

Questi tre casi coprono tutte le situazioni in cui le derivate laterali esistono, finite o infinite. Può anche succedere che una derivata laterale non esista affatto: $f(x) = x\sin\frac{1}{x}$, con $f(0) = 0$, è continua in $0$, ma il rapporto incrementale $\frac{f(h) - f(0)}{h} = \sin\frac{1}{h}$ oscilla fra $-1$ e $1$ e non ha limite.

**Esempio.** $f(x) = e^{\sqrt{|x|}}$ in $0$. Per $h \to 0^+$, usando $e^t = 1 + t + o(t)$:

$$
\frac{e^{\sqrt{h}} - 1}{h} = \frac{\sqrt{h} + o(\sqrt{h})}{h} \sim \frac{1}{\sqrt{h}} \to +\infty,
$$

e per simmetria (la funzione è pari) la derivata sinistra è $-\infty$: cuspide.

### 5.3 Simmetrie

!!! tip "Da ricordare"
    Se $f$ è derivabile e **pari**, $f'$ è **dispari**; se $f$ è **dispari**, $f'$ è **pari**.

Infatti, derivando $f(-x) = f(x)$ con la regola della catena: $-f'(-x) = f'(x)$.

---

## 6. Il teorema del limite della derivata

Per decidere se una funzione definita a tratti è derivabile nel punto di raccordo, spesso conviene calcolare il limite della derivata.

!!! tip "Teorema"
    Sia $f$ continua in $x_0$ e derivabile in un intorno bucato di $x_0$. Se esiste finito $\lim_{x\to x_0} f'(x) = l$, allora $f$ è derivabile in $x_0$ e $f'(x_0) = l$. (Lo stesso vale per i limiti laterali e le derivate laterali.)

**Esempio.** $f(x) = \begin{cases} 2 - x^2 & x \leq 1 \\ 1 - 2\ln x & x > 1 \end{cases}$

1. Continuità in $1$: da sinistra $2 - 1 = 1$, da destra $1 - 0 = 1$, e $f(1) = 1$.
2. $f'(x) = -2x \to -2$ per $x \to 1^-$; $f'(x) = -\dfrac{2}{x} \to -2$ per $x \to 1^+$.
3. Per il teorema, $f$ è derivabile in $1$ con $f'(1) = -2$.

!!! warning "Attenzione"
    La condizione è sufficiente, non necessaria. La funzione

    $$
    f(x) = \begin{cases} x^2\sin\frac{1}{x} & x \neq 0 \\ 0 & x = 0 \end{cases}
    $$

    è derivabile in $0$: il rapporto incrementale è $h\sin\frac{1}{h} \to 0$, quindi $f'(0) = 0$. Ma per $x \neq 0$, $f'(x) = 2x\sin\frac{1}{x} - \cos\frac{1}{x}$, che non ha limite per $x \to 0$. Inoltre il teorema va applicato solo dopo aver verificato la **continuità**: senza di essa le derivate dei due tratti possono coincidere anche se la funzione ha un salto.

!!! info "Approfondimento"
    Una conseguenza del teorema: la derivata di una funzione derivabile su un intervallo non può avere discontinuità eliminabili né di prima specie. Può però avere discontinuità di seconda specie, come nell'esempio di $x^2\sin\frac{1}{x}$.

---

## 7. Classi di regolarità

!!! tip "Da ricordare"
    - $C^0(I)$: funzioni continue su $I$;
    - $C^1(I)$: funzioni derivabili su $I$ con derivata continua;
    - $C^k(I)$: derivabili $k$ volte con $f^{(k)}$ continua;
    - $C^\infty(I)$: derivabili infinite volte (tutte le funzioni elementari, all'interno del dominio, tranne nei punti problematici di radici e valori assoluti).

    $C^\infty \subset \dots \subset C^2 \subset C^1 \subset C^0$.

**Esempio.** $f(x) = x^2\sqrt[3]{x} = x^{7/3}$.

$$
f'(x) = \tfrac{7}{3}x^{4/3}, \qquad f''(x) = \tfrac{28}{9}x^{1/3}, \qquad f'''(x) = \tfrac{28}{27}x^{-2/3} \ \ (x \neq 0).
$$

$f''$ è continua su $\mathbb{R}$ ma non derivabile in $0$ (tangente verticale): $f \in C^2(\mathbb{R})$ ma $f \notin C^3(\mathbb{R})$.

---

## Esercizi

1. Calcolare le derivate di: $x^3e^{-2x}$; $\ \ln(\sin x)$; $\ \dfrac{x + 2}{x^2 + 3}$; $\ \arctan\dfrac{2}{x}$; $\ e^x\cos 2x$.

    ??? question "Soluzione"
        $x^2e^{-2x}(3 - 2x)$; $\ \dfrac{\cos x}{\sin x} = \cot x$; $\ \dfrac{-x^2 - 4x + 3}{(x^2 + 3)^2}$; $\ \dfrac{1}{1 + 4/x^2}\cdot\left(-\dfrac{2}{x^2}\right) = -\dfrac{2}{x^2 + 4}$; $\ e^x(\cos 2x - 2\sin 2x)$.

2. Scrivere la retta tangente al grafico di $f(x) = \ln(1 + x^2)$ nel punto di ascissa $1$.

    ??? question "Soluzione"
        $f(1) = \ln 2$, $f'(x) = \dfrac{2x}{1 + x^2}$, $f'(1) = 1$. Tangente: $y = \ln 2 + (x - 1)$.

3. Verificare che $D\ln\big(x + \sqrt{x^2 + 1}\big) = \dfrac{1}{\sqrt{x^2 + 1}}$.

    ??? question "Soluzione"
        $\dfrac{1}{x + \sqrt{x^2 + 1}}\left(1 + \dfrac{x}{\sqrt{x^2 + 1}}\right) = \dfrac{1}{x + \sqrt{x^2 + 1}}\cdot\dfrac{\sqrt{x^2 + 1} + x}{\sqrt{x^2 + 1}} = \dfrac{1}{\sqrt{x^2 + 1}}$.

4. Studiare la derivabilità di $f(x) = |2 - \ln x|$.

    ??? question "Soluzione"
        Dominio $x > 0$. Il punto critico è dove $\ln x = 2$, cioè $x = e^2$. Per $x < e^2$, $f = 2 - \ln x$, $f' = -\tfrac{1}{x} \to -\tfrac{1}{e^2}$; per $x > e^2$, $f' = \tfrac{1}{x} \to \tfrac{1}{e^2}$. $f$ è continua: punto angoloso in $e^2$, derivabile altrove.

5. Studiare $f(x) = \arccos(1 - |x|)$: dominio, simmetria, derivabilità.

    ??? question "Soluzione"
        Serve $-1 \leq 1 - |x| \leq 1$, cioè $|x| \leq 2$: dominio $[-2, 2]$; $f$ è pari. Per $0 < x < 2$: $f'(x) = -\dfrac{1}{\sqrt{1 - (1 - x)^2}}\cdot(-1) = \dfrac{1}{\sqrt{x(2 - x)}}$. Per $x \to 0^+$, $f' \to +\infty$, e per parità $f'_- = -\infty$: cuspide in $0$ (dove $f(0) = 0$). In $x = \pm 2$, estremi del dominio, la derivata laterale è infinita: tangente verticale, $f(\pm 2) = \pi$.

6. Determinare $\alpha$ e $\beta$ in modo che $f(x) = \begin{cases} e^{2x} + \beta & x \leq 0 \\ \alpha\sin x & x > 0 \end{cases}$ sia derivabile su $\mathbb{R}$.

    ??? question "Soluzione"
        Continuità in 0: $1 + \beta = 0$, $\beta = -1$. Derivate: $2e^{2x} \to 2$ a sinistra, $\alpha\cos x \to \alpha$ a destra. Per il teorema del limite della derivata serve $\alpha = 2$.

7. Determinare $a$ e $b$ in modo che $f(x) = \begin{cases} a + bx & x \leq 0 \\ \dfrac{1 - \cos(3x)}{x} & x > 0 \end{cases}$ sia derivabile in $0$.

    ??? question "Soluzione"
        Limite destro di $f$: $\dfrac{1 - \cos 3x}{x} \sim \dfrac{9x^2/2}{x} \to 0$, quindi $a = 0$. Derivata destra: $\lim_{h\to 0^+}\dfrac{1 - \cos 3h}{h^2} = \dfrac{9}{2}$; derivata sinistra $b$. Serve $b = \tfrac{9}{2}$.

8. Determinare $\alpha$ e $\beta$ in modo che $f(x) = \begin{cases} e^{1/x} + \alpha x & x < 0 \\ \beta & x = 0 \\ \dfrac{\cos(4x) - 1}{4x} & x > 0 \end{cases}$ sia derivabile in $0$.

    ??? question "Soluzione"
        Per $x \to 0^-$, $e^{1/x} \to 0$; per $x \to 0^+$, $\dfrac{\cos 4x - 1}{4x} \sim \dfrac{-8x^2}{4x} \to 0$. Continuità: $\beta = 0$. Derivata destra: $\lim \dfrac{\cos 4h - 1}{4h^2} = -2$. Derivata sinistra: $\dfrac{e^{1/h}}{h} + \alpha \to \alpha$ (con $t = \tfrac{1}{h} \to -\infty$, $\tfrac{e^{1/h}}{h} = t e^t \to 0$). Serve $\alpha = -2$.

9. Sia $f(x) = x + e^x$. Calcolare $(f^{-1})'(1)$.

    ??? question "Soluzione"
        $f$ è strettamente crescente. $f(0) = 1$, $f'(x) = 1 + e^x$, $f'(0) = 2$: $(f^{-1})'(1) = \tfrac{1}{2}$.

10. Dire a quale classe $C^k(\mathbb{R})$ appartiene $f(x) = x|x|$.

    ??? question "Soluzione"
        $f = x^2$ per $x \geq 0$, $-x^2$ per $x < 0$. $f'(x) = 2|x|$ (anche in 0, dove il rapporto incrementale $|h| \to 0$): continua. $f'$ non è derivabile in $0$ (punto angoloso). Quindi $f \in C^1(\mathbb{R})$, $f \notin C^2(\mathbb{R})$.

---

!!! note "Vedi anche"
    [Teoremi del calcolo differenziale](14-teoremi-del-calcolo-differenziale.md) — che cosa dice il segno della derivata sulla funzione.
