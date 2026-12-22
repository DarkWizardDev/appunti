# Integrale di Riemann e teorema fondamentale

L'integrale definito nasce da un problema geometrico: calcolare l'area di una regione delimitata da un grafico. Si approssima la regione con rettangoli sempre più sottili, e l'integrale è il valore a cui tendono queste approssimazioni. Il teorema fondamentale del calcolo integrale collega questo problema alle primitive: per calcolare un'area basta conoscere una primitiva.

!!! note "Prerequisiti"
    [Intervalli, estremo superiore e inferiore](04-estremo-superiore.md) · [Continuità](11-continuita.md) · [Primitive e metodi di integrazione](17-primitive.md)

---

## 1. Somme inferiori e superiori

Sia $f: [a, b] \to \mathbb{R}$ **limitata** sull'intervallo **chiuso e limitato** $[a, b]$.

Una **partizione** di $[a, b]$ è un insieme finito di punti

$$
P = \{x_0, x_1, \dots, x_n\}, \qquad a = x_0 < x_1 < \dots < x_n = b,
$$

che divide $[a, b]$ negli intervalli $[x_{k-1}, x_k]$. Su ciascuno si considerano

$$
m_k = \inf_{[x_{k-1}, x_k]} f, \qquad M_k = \sup_{[x_{k-1}, x_k]} f,
$$

che esistono perché $f$ è limitata.

!!! tip "Da ricordare"
    - **Somma inferiore**: $\displaystyle s(P) = \sum_{k=1}^{n} m_k\,(x_k - x_{k-1})$.
    - **Somma superiore**: $\displaystyle S(P) = \sum_{k=1}^{n} M_k\,(x_k - x_{k-1})$.

<figure>
<svg viewBox="0 0 420 250" width="420" role="img" aria-label="Somme inferiori e superiori di Riemann per una partizione in otto intervalli" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="200.0" x2="402.0" y2="200.0" stroke-width="1"/>
    <line x1="51.2" y1="228.0" x2="51.2" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 396.0 196.0 L 402.0 200.0 L 396.0 204.0"/>
    <path stroke-width="1" d="M 47.2 24.0 L 51.2 18.0 L 55.2 24.0"/>
    <path d="M 72.4 200.0 L 107.6 200.0 L 107.6 150.0 L 72.4 150.0 Z" fill="currentColor" fill-opacity="0.28" stroke="none"/>
    <path d="M 72.4 150.0 L 107.6 150.0 L 107.6 120.6 L 72.4 120.6 Z" fill="currentColor" fill-opacity="0.1" stroke="none"/>
    <line x1="72.4" y1="200.0" x2="72.4" y2="120.6" stroke-width="0.8"/>
    <line x1="107.6" y1="200.0" x2="107.6" y2="120.6" stroke-width="0.8"/>
    <line x1="72.4" y1="120.6" x2="107.6" y2="120.6" stroke-width="0.8"/>
    <path d="M 107.6 200.0 L 142.9 200.0 L 142.9 120.6 L 107.6 120.6 Z" fill="currentColor" fill-opacity="0.28" stroke="none"/>
    <path d="M 107.6 120.6 L 142.9 120.6 L 142.9 102.0 L 107.6 102.0 Z" fill="currentColor" fill-opacity="0.1" stroke="none"/>
    <line x1="107.6" y1="200.0" x2="107.6" y2="102.0" stroke-width="0.8"/>
    <line x1="142.9" y1="200.0" x2="142.9" y2="102.0" stroke-width="0.8"/>
    <line x1="107.6" y1="102.0" x2="142.9" y2="102.0" stroke-width="0.8"/>
    <path d="M 142.9 200.0 L 178.2 200.0 L 178.2 102.0 L 142.9 102.0 Z" fill="currentColor" fill-opacity="0.28" stroke="none"/>
    <path d="M 142.9 102.0 L 178.2 102.0 L 178.2 97.0 L 142.9 97.0 Z" fill="currentColor" fill-opacity="0.1" stroke="none"/>
    <line x1="142.9" y1="200.0" x2="142.9" y2="97.0" stroke-width="0.8"/>
    <line x1="178.2" y1="200.0" x2="178.2" y2="97.0" stroke-width="0.8"/>
    <line x1="142.9" y1="97.0" x2="178.2" y2="97.0" stroke-width="0.8"/>
    <path d="M 178.2 200.0 L 213.5 200.0 L 213.5 103.3 L 178.2 103.3 Z" fill="currentColor" fill-opacity="0.28" stroke="none"/>
    <path d="M 178.2 103.3 L 213.5 103.3 L 213.5 97.1 L 178.2 97.1 Z" fill="currentColor" fill-opacity="0.1" stroke="none"/>
    <line x1="178.2" y1="200.0" x2="178.2" y2="97.1" stroke-width="0.8"/>
    <line x1="213.5" y1="200.0" x2="213.5" y2="97.1" stroke-width="0.8"/>
    <line x1="178.2" y1="97.1" x2="213.5" y2="97.1" stroke-width="0.8"/>
    <path d="M 213.5 200.0 L 248.8 200.0 L 248.8 113.4 L 213.5 113.4 Z" fill="currentColor" fill-opacity="0.28" stroke="none"/>
    <path d="M 213.5 113.4 L 248.8 113.4 L 248.8 103.3 L 213.5 103.3 Z" fill="currentColor" fill-opacity="0.1" stroke="none"/>
    <line x1="213.5" y1="200.0" x2="213.5" y2="103.3" stroke-width="0.8"/>
    <line x1="248.8" y1="200.0" x2="248.8" y2="103.3" stroke-width="0.8"/>
    <line x1="213.5" y1="103.3" x2="248.8" y2="103.3" stroke-width="0.8"/>
    <path d="M 248.8 200.0 L 284.1 200.0 L 284.1 118.1 L 248.8 118.1 Z" fill="currentColor" fill-opacity="0.28" stroke="none"/>
    <path d="M 248.8 118.1 L 284.1 118.1 L 284.1 113.4 L 248.8 113.4 Z" fill="currentColor" fill-opacity="0.1" stroke="none"/>
    <line x1="248.8" y1="200.0" x2="248.8" y2="113.4" stroke-width="0.8"/>
    <line x1="284.1" y1="200.0" x2="284.1" y2="113.4" stroke-width="0.8"/>
    <line x1="248.8" y1="113.4" x2="284.1" y2="113.4" stroke-width="0.8"/>
    <path d="M 284.1 200.0 L 319.4 200.0 L 319.4 118.0 L 284.1 118.0 Z" fill="currentColor" fill-opacity="0.28" stroke="none"/>
    <path d="M 284.1 118.0 L 319.4 118.0 L 319.4 109.2 L 284.1 109.2 Z" fill="currentColor" fill-opacity="0.1" stroke="none"/>
    <line x1="284.1" y1="200.0" x2="284.1" y2="109.2" stroke-width="0.8"/>
    <line x1="319.4" y1="200.0" x2="319.4" y2="109.2" stroke-width="0.8"/>
    <line x1="284.1" y1="109.2" x2="319.4" y2="109.2" stroke-width="0.8"/>
    <path d="M 319.4 200.0 L 354.7 200.0 L 354.7 109.2 L 319.4 109.2 Z" fill="currentColor" fill-opacity="0.28" stroke="none"/>
    <path d="M 319.4 109.2 L 354.7 109.2 L 354.7 82.9 L 319.4 82.9 Z" fill="currentColor" fill-opacity="0.1" stroke="none"/>
    <line x1="319.4" y1="200.0" x2="319.4" y2="82.9" stroke-width="0.8"/>
    <line x1="354.7" y1="200.0" x2="354.7" y2="82.9" stroke-width="0.8"/>
    <line x1="319.4" y1="82.9" x2="354.7" y2="82.9" stroke-width="0.8"/>
    <path stroke-width="2.2" d="M 65.3 156.6 L 66.8 155.2 L 68.3 153.9 L 69.7 152.5 L 71.2 151.1 L 72.7 149.7 L 74.2 148.3 L 75.7 147.0 L 77.2 145.6 L 78.6 144.3 L 80.1 142.9 L 81.6 141.6 L 83.1 140.3 L 84.6 139.0 L 86.0 137.7 L 87.5 136.4 L 89.0 135.2 L 90.5 133.9 L 92.0 132.7 L 93.5 131.4 L 94.9 130.2 L 96.4 129.0 L 97.9 127.9 L 99.4 126.7 L 100.9 125.6 L 102.4 124.4 L 103.8 123.3 L 105.3 122.2 L 106.8 121.2 L 108.3 120.1 L 109.8 119.1 L 111.2 118.1 L 112.7 117.1 L 114.2 116.1 L 115.7 115.2 L 117.2 114.3 L 118.7 113.4 L 120.1 112.5 L 121.6 111.6 L 123.1 110.8 L 124.6 110.0 L 126.1 109.2 L 127.6 108.5 L 129.0 107.7 L 130.5 107.0 L 132.0 106.3 L 133.5 105.6 L 135.0 105.0 L 136.4 104.4 L 137.9 103.8 L 139.4 103.2 L 140.9 102.7 L 142.4 102.2 L 143.9 101.7 L 145.3 101.2 L 146.8 100.8 L 148.3 100.4 L 149.8 100.0 L 151.3 99.6 L 152.8 99.3 L 154.2 99.0 L 155.7 98.7 L 157.2 98.4 L 158.7 98.2 L 160.2 97.9 L 161.6 97.7 L 163.1 97.6 L 164.6 97.4 L 166.1 97.3 L 167.6 97.2 L 169.1 97.1 L 170.5 97.1 L 172.0 97.0 L 173.5 97.0 L 175.0 97.0 L 176.5 97.1 L 178.0 97.1 L 179.4 97.2 L 180.9 97.3 L 182.4 97.4 L 183.9 97.5 L 185.4 97.7 L 186.8 97.8 L 188.3 98.0 L 189.8 98.2 L 191.3 98.4 L 192.8 98.7 L 194.3 98.9 L 195.7 99.2 L 197.2 99.5 L 198.7 99.8 L 200.2 100.1 L 201.7 100.4 L 203.2 100.7 L 204.6 101.1 L 206.1 101.4 L 207.6 101.8 L 209.1 102.2 L 210.6 102.5 L 212.0 102.9 L 213.5 103.3 L 215.0 103.7 L 216.5 104.2 L 218.0 104.6 L 219.5 105.0 L 220.9 105.4 L 222.4 105.9 L 223.9 106.3 L 225.4 106.7 L 226.9 107.2 L 228.4 107.6 L 229.8 108.0 L 231.3 108.5 L 232.8 108.9 L 234.3 109.4 L 235.8 109.8 L 237.2 110.2 L 238.7 110.7 L 240.2 111.1 L 241.7 111.5 L 243.2 111.9 L 244.7 112.3 L 246.1 112.7 L 247.6 113.1 L 249.1 113.5 L 250.6 113.8 L 252.1 114.2 L 253.6 114.5 L 255.0 114.9 L 256.5 115.2 L 258.0 115.5 L 259.5 115.8 L 261.0 116.1 L 262.4 116.3 L 263.9 116.6 L 265.4 116.8 L 266.9 117.0 L 268.4 117.2 L 269.9 117.4 L 271.3 117.6 L 272.8 117.7 L 274.3 117.8 L 275.8 117.9 L 277.3 118.0 L 278.8 118.0 L 280.2 118.1 L 281.7 118.1 L 283.2 118.1 L 284.7 118.0 L 286.2 118.0 L 287.6 117.9 L 289.1 117.8 L 290.6 117.6 L 292.1 117.5 L 293.6 117.3 L 295.1 117.0 L 296.5 116.8 L 298.0 116.5 L 299.5 116.2 L 301.0 115.9 L 302.5 115.5 L 304.0 115.1 L 305.4 114.7 L 306.9 114.2 L 308.4 113.8 L 309.9 113.3 L 311.4 112.7 L 312.8 112.1 L 314.3 111.5 L 315.8 110.9 L 317.3 110.2 L 318.8 109.5 L 320.3 108.8 L 321.7 108.0 L 323.2 107.2 L 324.7 106.4 L 326.2 105.6 L 327.7 104.7 L 329.2 103.7 L 330.6 102.8 L 332.1 101.8 L 333.6 100.8 L 335.1 99.7 L 336.6 98.6 L 338.0 97.5 L 339.5 96.4 L 341.0 95.2 L 342.5 94.0 L 344.0 92.8 L 345.5 91.5 L 346.9 90.2 L 348.4 88.8 L 349.9 87.5 L 351.4 86.1 L 352.9 84.7 L 354.4 83.2 L 355.8 81.7 L 357.3 80.2 L 358.8 78.7 L 360.3 77.1 L 361.8 75.5"/>
    <line x1="72.4" y1="197.0" x2="72.4" y2="203.0" stroke-width="1"/>
    <line x1="354.7" y1="197.0" x2="354.7" y2="203.0" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="394.0" y="216.0">x</text>
    <text x="57.2" y="22.0">y</text>
    <text x="72.4" y="216.0" text-anchor="middle">a</text>
    <text x="354.7" y="216.0" text-anchor="middle">b</text>
  </g>
</svg>
<figcaption>Per una partizione di [a, b] in 8 intervalli: i rettangoli scuri hanno altezza uguale all'inf di f sull'intervallo (somma inferiore); aggiungendo le parti chiare si arriva al sup (somma superiore).</figcaption>
</figure>

Se $f \geq 0$, $s(P)$ è l'area di un'unione di rettangoli contenuta nella regione sotto il grafico, $S(P)$ l'area di un'unione di rettangoli che la contiene. Per ogni partizione $s(P) \leq S(P)$.

Proprietà fondamentale: se si **raffina** la partizione (si aggiungono punti), le somme inferiori aumentano e quelle superiori diminuiscono. Ne segue che **ogni somma inferiore è minore o uguale a ogni somma superiore**, anche per partizioni diverse: date $P$ e $P'$, con la partizione unione $P \cup P'$ si ha $s(P) \leq s(P \cup P') \leq S(P \cup P') \leq S(P')$.

---

## 2. L'integrale di Riemann

L'insieme delle somme inferiori è limitato superiormente (da qualunque somma superiore), e quello delle somme superiori è limitato inferiormente. Per la [completezza](04-estremo-superiore.md#4-la-completezza-di-r) esistono

$$
\sup_P s(P) \leq \inf_P S(P).
$$

!!! tip "Da ricordare"
    $f$ è **integrabile secondo Riemann** su $[a, b]$ se

    $$
    \sup_P s(P) = \inf_P S(P).
    $$

    Il valore comune è l'**integrale definito** di $f$ su $[a, b]$:

    $$
    \int_a^b f(x)\,dx.
    $$

    L'insieme delle funzioni integrabili su $[a, b]$ si indica con $\mathcal{R}([a, b])$.

Equivalentemente: $f \in \mathcal{R}([a, b])$ se per ogni $\varepsilon > 0$ esiste una partizione $P$ con $S(P) - s(P) < \varepsilon$.

!!! tip "Da ricordare: funzioni integrabili"
    Sono integrabili su $[a, b]$:

    - le funzioni **continue** su $[a, b]$;
    - le funzioni **monotone** su $[a, b]$;
    - le funzioni **limitate** con un numero finito di punti di discontinuità.

!!! warning "Attenzione"
    Non tutte le funzioni limitate sono integrabili. La funzione di Dirichlet, che vale $1$ sui razionali e $0$ sugli irrazionali, su $[0, 1]$ ha $m_k = 0$ e $M_k = 1$ in ogni intervallo (in ogni intervallo ci sono sia razionali sia irrazionali): $s(P) = 0$ e $S(P) = 1$ per ogni $P$.

### 2.1 Significato geometrico

Se $f \geq 0$, $\int_a^b f(x)\,dx$ è l'**area** della regione compresa fra il grafico, l'asse $x$ e le rette $x = a$, $x = b$. Se $f$ cambia segno, l'integrale è un'**area con segno**: le parti sotto l'asse $x$ contano negativamente.

**Esempio.** $\displaystyle\int_0^{2\pi}\sin x\,dx = 0$: l'area dell'arco positivo fra $0$ e $\pi$ è compensata da quella dell'arco negativo fra $\pi$ e $2\pi$. L'area geometrica della regione fra il grafico e l'asse è invece $\int_0^{2\pi}|\sin x|\,dx = 4$.

---

## 3. Proprietà dell'integrale

Per $f, g \in \mathcal{R}([a, b])$:

!!! tip "Da ricordare"
    1. **Linearità**: $\displaystyle\int_a^b(\alpha f + \beta g)\,dx = \alpha\int_a^b f\,dx + \beta\int_a^b g\,dx$.
    2. **Additività rispetto all'intervallo**: per $a < c < b$, $\displaystyle\int_a^b f\,dx = \int_a^c f\,dx + \int_c^b f\,dx$.
    3. **Monotonia**: se $f \leq g$ su $[a, b]$, allora $\displaystyle\int_a^b f\,dx \leq \int_a^b g\,dx$. In particolare $f \geq 0 \Rightarrow \int_a^b f \geq 0$.
    4. $|f|$ è integrabile e $\displaystyle\left|\int_a^b f\,dx\right| \leq \int_a^b|f|\,dx$.

Convenzioni: $\displaystyle\int_a^a f\,dx = 0$ e $\displaystyle\int_b^a f\,dx = -\int_a^b f\,dx$. Con queste, l'additività vale per $a$, $b$, $c$ in qualunque ordine.

La variabile di integrazione è «muta»: $\int_a^b f(x)\,dx = \int_a^b f(t)\,dt$.

---

## 4. Il teorema della media integrale

<figure>
<svg viewBox="0 0 400 220" width="400" role="img" aria-label="Teorema della media integrale: il rettangolo di altezza f(c) ha la stessa area del sottografico" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="173.4" x2="382.0" y2="173.4" stroke-width="1"/>
    <line x1="51.2" y1="198.0" x2="51.2" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 376.0 169.4 L 382.0 173.4 L 376.0 177.4"/>
    <path stroke-width="1" d="M 47.2 24.0 L 51.2 18.0 L 55.2 24.0"/>
    <path d="M 72.5 85.6 L 74.7 83.5 L 76.9 81.5 L 79.1 79.5 L 81.2 77.6 L 83.4 75.7 L 85.6 73.9 L 87.8 72.1 L 90.0 70.4 L 92.2 68.8 L 94.3 67.3 L 96.5 65.8 L 98.7 64.4 L 100.9 63.1 L 103.1 61.9 L 105.3 60.8 L 107.4 59.7 L 109.6 58.7 L 111.8 57.8 L 114.0 57.1 L 116.2 56.4 L 118.4 55.8 L 120.5 55.2 L 122.7 54.8 L 124.9 54.5 L 127.1 54.3 L 129.3 54.1 L 131.5 54.1 L 133.7 54.1 L 135.8 54.3 L 138.0 54.5 L 140.2 54.9 L 142.4 55.3 L 144.6 55.8 L 146.8 56.4 L 148.9 57.0 L 151.1 57.8 L 153.3 58.7 L 155.5 59.6 L 157.7 60.6 L 159.9 61.6 L 162.0 62.8 L 164.2 64.0 L 166.4 65.3 L 168.6 66.6 L 170.8 68.0 L 173.0 69.4 L 175.1 70.9 L 177.3 72.5 L 179.5 74.0 L 181.7 75.7 L 183.9 77.3 L 186.1 79.0 L 188.3 80.7 L 190.4 82.5 L 192.6 84.2 L 194.8 86.0 L 197.0 87.8 L 199.2 89.6 L 201.4 91.3 L 203.5 93.1 L 205.7 94.9 L 207.9 96.7 L 210.1 98.4 L 212.3 100.1 L 214.5 101.8 L 216.6 103.5 L 218.8 105.1 L 221.0 106.7 L 223.2 108.3 L 225.4 109.8 L 227.6 111.3 L 229.8 112.7 L 231.9 114.0 L 234.1 115.3 L 236.3 116.6 L 238.5 117.7 L 240.7 118.8 L 242.9 119.9 L 245.0 120.8 L 247.2 121.7 L 249.4 122.5 L 251.6 123.2 L 253.8 123.8 L 256.0 124.4 L 258.1 124.8 L 260.3 125.2 L 262.5 125.4 L 264.7 125.6 L 266.9 125.7 L 269.1 125.7 L 271.2 125.6 L 273.4 125.4 L 275.6 125.1 L 277.8 124.8 L 280.0 124.3 L 282.2 123.7 L 284.4 123.0 L 286.5 122.3 L 288.7 121.4 L 290.9 120.5 L 293.1 119.5 L 295.3 118.4 L 297.5 117.2 L 299.6 115.9 L 301.8 114.5 L 304.0 113.1 L 306.2 111.6 L 308.4 110.0 L 310.6 108.4 L 312.7 106.6 L 314.9 104.8 L 317.1 103.0 L 319.3 101.1 L 321.5 99.1 L 323.7 97.1 L 325.8 95.1 L 328.0 93.0 L 330.2 90.8 L 332.4 88.7 L 334.6 86.5 L 334.6 173.4 L 332.4 173.4 L 330.2 173.4 L 328.0 173.4 L 325.8 173.4 L 323.7 173.4 L 321.5 173.4 L 319.3 173.4 L 317.1 173.4 L 314.9 173.4 L 312.7 173.4 L 310.6 173.4 L 308.4 173.4 L 306.2 173.4 L 304.0 173.4 L 301.8 173.4 L 299.6 173.4 L 297.5 173.4 L 295.3 173.4 L 293.1 173.4 L 290.9 173.4 L 288.7 173.4 L 286.5 173.4 L 284.4 173.4 L 282.2 173.4 L 280.0 173.4 L 277.8 173.4 L 275.6 173.4 L 273.4 173.4 L 271.2 173.4 L 269.1 173.4 L 266.9 173.4 L 264.7 173.4 L 262.5 173.4 L 260.3 173.4 L 258.1 173.4 L 256.0 173.4 L 253.8 173.4 L 251.6 173.4 L 249.4 173.4 L 247.2 173.4 L 245.0 173.4 L 242.9 173.4 L 240.7 173.4 L 238.5 173.4 L 236.3 173.4 L 234.1 173.4 L 231.9 173.4 L 229.7 173.4 L 227.6 173.4 L 225.4 173.4 L 223.2 173.4 L 221.0 173.4 L 218.8 173.4 L 216.6 173.4 L 214.5 173.4 L 212.3 173.4 L 210.1 173.4 L 207.9 173.4 L 205.7 173.4 L 203.5 173.4 L 201.4 173.4 L 199.2 173.4 L 197.0 173.4 L 194.8 173.4 L 192.6 173.4 L 190.4 173.4 L 188.3 173.4 L 186.1 173.4 L 183.9 173.4 L 181.7 173.4 L 179.5 173.4 L 177.3 173.4 L 175.1 173.4 L 173.0 173.4 L 170.8 173.4 L 168.6 173.4 L 166.4 173.4 L 164.2 173.4 L 162.0 173.4 L 159.9 173.4 L 157.7 173.4 L 155.5 173.4 L 153.3 173.4 L 151.1 173.4 L 148.9 173.4 L 146.8 173.4 L 144.6 173.4 L 142.4 173.4 L 140.2 173.4 L 138.0 173.4 L 135.8 173.4 L 133.7 173.4 L 131.5 173.4 L 129.3 173.4 L 127.1 173.4 L 124.9 173.4 L 122.7 173.4 L 120.5 173.4 L 118.4 173.4 L 116.2 173.4 L 114.0 173.4 L 111.8 173.4 L 109.6 173.4 L 107.4 173.4 L 105.3 173.4 L 103.1 173.4 L 100.9 173.4 L 98.7 173.4 L 96.5 173.4 L 94.3 173.4 L 92.2 173.4 L 90.0 173.4 L 87.8 173.4 L 85.6 173.4 L 83.4 173.4 L 81.2 173.4 L 79.1 173.4 L 76.9 173.4 L 74.7 173.4 L 72.5 173.4 Z" fill="currentColor" fill-opacity="0.18" stroke="none"/>
    <line x1="72.5" y1="89.9" x2="334.6" y2="89.9" stroke-width="1.4" stroke-dasharray="6 4"/>
    <line x1="72.5" y1="173.4" x2="72.5" y2="85.6" stroke-width="0.8"/>
    <line x1="334.6" y1="173.4" x2="334.6" y2="86.5" stroke-width="0.8"/>
    <path stroke-width="2.2" d="M 65.4 92.5 L 66.8 91.2 L 68.2 89.8 L 69.6 88.4 L 70.9 87.1 L 72.3 85.7 L 73.7 84.4 L 75.1 83.1 L 76.5 81.8 L 77.8 80.6 L 79.2 79.3 L 80.6 78.1 L 82.0 76.9 L 83.4 75.7 L 84.8 74.6 L 86.1 73.4 L 87.5 72.3 L 88.9 71.3 L 90.3 70.2 L 91.7 69.2 L 93.0 68.2 L 94.4 67.2 L 95.8 66.3 L 97.2 65.4 L 98.6 64.5 L 99.9 63.7 L 101.3 62.9 L 102.7 62.1 L 104.1 61.4 L 105.5 60.7 L 106.9 60.0 L 108.2 59.3 L 109.6 58.7 L 111.0 58.2 L 112.4 57.6 L 113.8 57.1 L 115.1 56.7 L 116.5 56.3 L 117.9 55.9 L 119.3 55.5 L 120.7 55.2 L 122.0 54.9 L 123.4 54.7 L 124.8 54.5 L 126.2 54.4 L 127.6 54.2 L 129.0 54.1 L 130.3 54.1 L 131.7 54.1 L 133.1 54.1 L 134.5 54.2 L 135.9 54.3 L 137.2 54.4 L 138.6 54.6 L 140.0 54.8 L 141.4 55.1 L 142.8 55.4 L 144.1 55.7 L 145.5 56.0 L 146.9 56.4 L 148.3 56.8 L 149.7 57.3 L 151.1 57.8 L 152.4 58.3 L 153.8 58.9 L 155.2 59.4 L 156.6 60.1 L 158.0 60.7 L 159.3 61.4 L 160.7 62.1 L 162.1 62.8 L 163.5 63.6 L 164.9 64.3 L 166.2 65.2 L 167.6 66.0 L 169.0 66.8 L 170.4 67.7 L 171.8 68.6 L 173.2 69.5 L 174.5 70.5 L 175.9 71.5 L 177.3 72.4 L 178.7 73.4 L 180.1 74.4 L 181.4 75.5 L 182.8 76.5 L 184.2 77.6 L 185.6 78.6 L 187.0 79.7 L 188.3 80.8 L 189.7 81.9 L 191.1 83.0 L 192.5 84.1 L 193.9 85.2 L 195.3 86.4 L 196.6 87.5 L 198.0 88.6 L 199.4 89.7 L 200.8 90.9 L 202.2 92.0 L 203.5 93.1 L 204.9 94.2 L 206.3 95.4 L 207.7 96.5 L 209.1 97.6 L 210.4 98.7 L 211.8 99.8 L 213.2 100.9 L 214.6 101.9 L 216.0 103.0 L 217.4 104.0 L 218.7 105.1 L 220.1 106.1 L 221.5 107.1 L 222.9 108.1 L 224.3 109.0 L 225.6 110.0 L 227.0 110.9 L 228.4 111.8 L 229.8 112.7 L 231.2 113.6 L 232.5 114.4 L 233.9 115.2 L 235.3 116.0 L 236.7 116.8 L 238.1 117.5 L 239.5 118.2 L 240.8 118.9 L 242.2 119.6 L 243.6 120.2 L 245.0 120.8 L 246.4 121.3 L 247.7 121.9 L 249.1 122.4 L 250.5 122.8 L 251.9 123.3 L 253.3 123.7 L 254.6 124.0 L 256.0 124.4 L 257.4 124.7 L 258.8 124.9 L 260.2 125.2 L 261.6 125.3 L 262.9 125.5 L 264.3 125.6 L 265.7 125.7 L 267.1 125.7 L 268.5 125.7 L 269.8 125.7 L 271.2 125.6 L 272.6 125.5 L 274.0 125.4 L 275.4 125.2 L 276.7 124.9 L 278.1 124.7 L 279.5 124.4 L 280.9 124.0 L 282.3 123.7 L 283.7 123.3 L 285.0 122.8 L 286.4 122.3 L 287.8 121.8 L 289.2 121.3 L 290.6 120.7 L 291.9 120.0 L 293.3 119.4 L 294.7 118.7 L 296.1 117.9 L 297.5 117.2 L 298.8 116.4 L 300.2 115.5 L 301.6 114.7 L 303.0 113.8 L 304.4 112.9 L 305.8 111.9 L 307.1 110.9 L 308.5 109.9 L 309.9 108.9 L 311.3 107.8 L 312.7 106.7 L 314.0 105.6 L 315.4 104.4 L 316.8 103.3 L 318.2 102.1 L 319.6 100.9 L 320.9 99.6 L 322.3 98.4 L 323.7 97.1 L 325.1 95.8 L 326.5 94.5 L 327.9 93.2 L 329.2 91.8 L 330.6 90.4 L 332.0 89.1 L 333.4 87.7 L 334.8 86.3 L 336.1 84.9 L 337.5 83.5 L 338.9 82.0 L 340.3 80.6 L 341.7 79.2"/>
    <circle cx="199.4" cy="89.9" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="199.4" y1="173.4" x2="199.4" y2="89.9" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="72.5" y1="170.4" x2="72.5" y2="176.4" stroke-width="1"/>
    <line x1="334.6" y1="170.4" x2="334.6" y2="176.4" stroke-width="1"/>
    <line x1="199.4" y1="170.4" x2="199.4" y2="176.4" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="374.0" y="189.4">x</text>
    <text x="57.2" y="22.0">y</text>
    <text x="72.5" y="189.4" text-anchor="middle">a</text>
    <text x="334.6" y="189.4" text-anchor="middle">b</text>
    <text x="199.4" y="189.4" text-anchor="middle">c</text>
    <text x="345.0" y="98.0" text-anchor="start" font-size="11">f(c)</text>
  </g>
</svg>
<figcaption>Teorema della media: esiste c in cui il valore f(c) è la media integrale; il rettangolo di base [a, b] e altezza f(c) (tratteggio) ha la stessa area della regione sotto il grafico.</figcaption>
</figure>

!!! tip "Teorema della media integrale"
    Sia $f \in \mathcal{R}([a, b])$, con $m = \inf_{[a, b]} f$ e $M = \sup_{[a, b]} f$. Allora

    $$
    m \leq \frac{1}{b - a}\int_a^b f(x)\,dx \leq M.
    $$

    Se inoltre $f$ è **continua**, esiste $c \in [a, b]$ con

    $$
    \int_a^b f(x)\,dx = (b - a)\,f(c).
    $$

Il numero $\frac{1}{b - a}\int_a^b f$ si chiama **media integrale** di $f$ su $[a, b]$.

**Dimostrazione.**

1. **Una somma inferiore e una superiore.** Si usa la partizione più semplice, $P = \{a, b\}$, con un solo intervallo. Su di esso l'inf di $f$ è $m$ e il sup è $M$, quindi

    $$
    s(P) = m(b - a), \qquad S(P) = M(b - a).
    $$

2. **L'integrale sta in mezzo.** L'integrale è compreso fra ogni somma inferiore e ogni somma superiore, in particolare fra queste due:

    $$
    m(b - a) \leq \int_a^b f(x)\,dx \leq M(b - a).
    $$

    Dividendo per $b - a > 0$ si ottiene la prima tesi.

3. **Caso continuo.** Sia $\mu = \frac{1}{b - a}\int_a^b f(x)\,dx$ la media, che per il punto 2 sta in $[m, M]$. Se $f$ è continua, per Weierstrass $m$ e $M$ sono il minimo e il massimo di $f$, e per il [teorema dei valori intermedi](11-continuita.md#5-il-teorema-dei-valori-intermedi) $f$ assume ogni valore fra $m$ e $M$. In particolare esiste $c \in [a, b]$ con $f(c) = \mu$; moltiplicando per $b - a$ si ha $\int_a^b f(x)\,dx = (b - a)\,f(c)$.

Geometricamente, per $f \geq 0$: il rettangolo di base $[a, b]$ e altezza $f(c)$ ha la stessa area della regione sotto il grafico; le parti del sottografico che sporgono sopra il rettangolo compensano esattamente i vuoti sotto.

---

## 5. Il teorema fondamentale del calcolo integrale

### 5.1 La funzione integrale

!!! tip "Da ricordare"
    Sia $f$ integrabile su ogni intervallo chiuso contenuto nell'intervallo $I$, e sia $x_0 \in I$. La **funzione integrale** di $f$ con punto iniziale $x_0$ è

    $$
    F(x) = \int_{x_0}^{x} f(t)\,dt, \qquad x \in I.
    $$

Per $f \geq 0$ e $x > x_0$, $F(x)$ è l'area sotto il grafico fra $x_0$ e $x$, che «cresce» al crescere di $x$. Vale sempre $F(x_0) = 0$. La variabile di integrazione si chiama $t$ per non confonderla con l'estremo $x$.

### 5.2 Il teorema

!!! tip "Teorema fondamentale del calcolo integrale"
    Sia $f$ **continua** sull'intervallo $I$ e $x_0 \in I$. Allora la funzione integrale $F(x) = \int_{x_0}^x f(t)\,dt$ è derivabile in ogni punto di $I$ e

    $$
    F'(x) = f(x) \qquad \text{per ogni } x \in I.
    $$

    In altre parole, $F$ è una **primitiva** di $f$ su $I$.

**Dimostrazione.** Fissato $x \in I$, bisogna mostrare che il rapporto incrementale $\frac{F(x + h) - F(x)}{h}$ tende a $f(x)$ per $h \to 0$ (con $h \neq 0$ e $x + h \in I$).

1. **Il numeratore è un integrale solo.** Per l'additività, $\int_{x_0}^{x + h} = \int_{x_0}^{x} + \int_{x}^{x + h}$ (con le convenzioni sugli estremi vale in qualunque ordine). Quindi

    $$
    \frac{F(x + h) - F(x)}{h} = \frac{1}{h}\left(\int_{x_0}^{x + h}f(t)\,dt - \int_{x_0}^{x}f(t)\,dt\right) = \frac{1}{h}\int_x^{x + h}f(t)\,dt.
    $$

2. **Media integrale.** L'ultimo termine è la media di $f$ sull'intervallo di estremi $x$ e $x + h$. Per $h > 0$ è proprio la media su $[x, x + h]$, di lunghezza $h$. Per $h < 0$ l'intervallo è $[x + h, x]$, di lunghezza $-h$, e $\frac{1}{h}\int_x^{x+h} f = \frac{1}{-h}\int_{x+h}^{x} f$ (si cambia segno due volte): è di nuovo la media. Poiché $f$ è continua, per il teorema della media esiste $c_h$ nell'intervallo di estremi $x$ e $x + h$ con

    $$
    \frac{1}{h}\int_x^{x + h}f(t)\,dt = f(c_h).
    $$

3. **Limite.** $c_h$ sta fra $x$ e $x + h$, quindi $|c_h - x| \leq |h|$: per $h \to 0$ si ha $c_h \to x$. Per la continuità di $f$ in $x$, $f(c_h) \to f(x)$. Quindi il rapporto incrementale tende a $f(x)$, cioè $F'(x) = f(x)$.

Conseguenze:

- ogni funzione continua su un intervallo **ha primitive** (la funzione integrale è una di esse);
- l'integrale indefinito e la funzione integrale sono legati da $\displaystyle\int f(x)\,dx = \int_{x_0}^x f(t)\,dt + c$: la teoria delle primitive e la teoria di Riemann si incontrano.

!!! warning "Attenzione"
    La continuità è una condizione **sufficiente**, non necessaria, perché la funzione integrale sia una primitiva.

### 5.3 La formula fondamentale

!!! tip "Corollario (formula fondamentale del calcolo integrale)"
    Se $f$ è continua su un intervallo $I$, $a, b \in I$, e $G$ è una **qualsiasi** primitiva di $f$ su $I$, allora

    $$
    \int_a^b f(x)\,dx = G(b) - G(a) = \Big[G(x)\Big]_a^b.
    $$

**Dimostrazione.** Sia $F_a(x) = \int_a^x f(t)\,dt$. Per il teorema fondamentale $F_a$ è una primitiva di $f$; anche $G$ lo è. Su un intervallo due primitive differiscono per una costante: $G(x) - F_a(x) = k$ per ogni $x \in I$.

- Per $x = a$: $F_a(a) = 0$, quindi $k = G(a)$.
- Per $x = b$: $G(b) - F_a(b) = G(a)$, cioè $\int_a^b f(t)\,dt = F_a(b) = G(b) - G(a)$.

**Esempio.** $\displaystyle\int_0^1 x^2\,dx = \left[\frac{x^3}{3}\right]_0^1 = \frac{1}{3}$: la regione sotto la parabola fra $0$ e $1$ ha area $\tfrac{1}{3}$.

**Esempio.** $\displaystyle\int_0^\pi\sin x\,dx = \big[-\cos x\big]_0^\pi = 1 + 1 = 2$.

!!! tip "Da ricordare: sostituzione nell'integrale definito"
    Sia $\varphi$ di classe $C^1$ su $[a, b]$ e $f$ continua su un intervallo che contiene i valori di $\varphi$. Con $t = \varphi(x)$, anche gli **estremi** si trasformano:

    $$
    \int_a^b f\big(\varphi(x)\big)\varphi'(x)\,dx = \int_{\varphi(a)}^{\varphi(b)}f(t)\,dt.
    $$

    Così non serve tornare alla variabile $x$. Per parti: $\int_a^b f'g\,dx = \big[fg\big]_a^b - \int_a^b fg'\,dx$.

**Esempio.** $\displaystyle\int_0^{2} x e^{x^2}dx$: con $t = x^2$, $dt = 2x\,dx$, gli estremi diventano $0$ e $4$: $\displaystyle\frac{1}{2}\int_0^4 e^t\,dt = \frac{e^4 - 1}{2}$.

---

## 6. Calcolo di aree

!!! tip "Da ricordare"
    Se $g(x) \leq f(x)$ su $[a, b]$, l'area della regione compresa fra i due grafici è

    $$
    A = \int_a^b\big(f(x) - g(x)\big)\,dx.
    $$

    Se i grafici si incrociano, si divide l'intervallo nei punti di intersezione e in ogni tratto si sottrae la funzione che sta sotto da quella che sta sopra. In generale $A = \int_a^b|f - g|\,dx$.

<figure>
<svg viewBox="0 0 360 260" width="360" role="img" aria-label="Regione compresa fra la parabola y = x al quadrato e la retta y = x + 2" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="202.4" x2="342.0" y2="202.4" stroke-width="1"/>
    <line x1="147.4" y1="238.0" x2="147.4" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 336.0 198.4 L 342.0 202.4 L 336.0 206.4"/>
    <path stroke-width="1" d="M 143.4 24.0 L 147.4 18.0 L 151.4 24.0"/>
    <path d="M 82.2 167.9 L 83.8 167.1 L 85.4 166.2 L 87.1 165.3 L 88.7 164.5 L 90.3 163.6 L 92.0 162.8 L 93.6 161.9 L 95.2 161.0 L 96.8 160.2 L 98.5 159.3 L 100.1 158.4 L 101.7 157.6 L 103.4 156.7 L 105.0 155.9 L 106.6 155.0 L 108.3 154.1 L 109.9 153.3 L 111.5 152.4 L 113.2 151.6 L 114.8 150.7 L 116.4 149.8 L 118.0 149.0 L 119.7 148.1 L 121.3 147.2 L 122.9 146.4 L 124.6 145.5 L 126.2 144.7 L 127.8 143.8 L 129.5 142.9 L 131.1 142.1 L 132.7 141.2 L 134.3 140.3 L 136.0 139.5 L 137.6 138.6 L 139.2 137.8 L 140.9 136.9 L 142.5 136.0 L 144.1 135.2 L 145.8 134.3 L 147.4 133.4 L 149.0 132.6 L 150.7 131.7 L 152.3 130.9 L 153.9 130.0 L 155.5 129.1 L 157.2 128.3 L 158.8 127.4 L 160.4 126.6 L 162.1 125.7 L 163.7 124.8 L 165.3 124.0 L 167.0 123.1 L 168.6 122.2 L 170.2 121.4 L 171.8 120.5 L 173.5 119.7 L 175.1 118.8 L 176.7 117.9 L 178.4 117.1 L 180.0 116.2 L 181.6 115.3 L 183.3 114.5 L 184.9 113.6 L 186.5 112.8 L 188.2 111.9 L 189.8 111.0 L 191.4 110.2 L 193.0 109.3 L 194.7 108.4 L 196.3 107.6 L 197.9 106.7 L 199.6 105.9 L 201.2 105.0 L 202.8 104.1 L 204.5 103.3 L 206.1 102.4 L 207.7 101.6 L 209.3 100.7 L 211.0 99.8 L 212.6 99.0 L 214.2 98.1 L 215.9 97.2 L 217.5 96.4 L 219.1 95.5 L 220.8 94.7 L 222.4 93.8 L 224.0 92.9 L 225.7 92.1 L 227.3 91.2 L 228.9 90.3 L 230.5 89.5 L 232.2 88.6 L 233.8 87.8 L 235.4 86.9 L 237.1 86.0 L 238.7 85.2 L 240.3 84.3 L 242.0 83.4 L 243.6 82.6 L 245.2 81.7 L 246.8 80.9 L 248.5 80.0 L 250.1 79.1 L 251.7 78.3 L 253.4 77.4 L 255.0 76.6 L 256.6 75.7 L 258.3 74.8 L 259.9 74.0 L 261.5 73.1 L 263.2 72.2 L 264.8 71.4 L 266.4 70.5 L 268.0 69.7 L 269.7 68.8 L 271.3 67.9 L 272.9 67.1 L 274.6 66.2 L 276.2 65.3 L 277.8 64.5 L 277.8 64.5 L 276.2 67.9 L 274.6 71.3 L 272.9 74.6 L 271.3 77.9 L 269.7 81.2 L 268.0 84.4 L 266.4 87.6 L 264.8 90.7 L 263.2 93.8 L 261.5 96.8 L 259.9 99.8 L 258.3 102.8 L 256.6 105.7 L 255.0 108.5 L 253.4 111.4 L 251.7 114.1 L 250.1 116.9 L 248.5 119.6 L 246.8 122.2 L 245.2 124.8 L 243.6 127.4 L 242.0 129.9 L 240.3 132.4 L 238.7 134.8 L 237.1 137.2 L 235.4 139.6 L 233.8 141.9 L 232.2 144.1 L 230.5 146.4 L 228.9 148.5 L 227.3 150.7 L 225.7 152.8 L 224.0 154.8 L 222.4 156.8 L 220.8 158.8 L 219.1 160.7 L 217.5 162.6 L 215.9 164.4 L 214.2 166.2 L 212.6 167.9 L 211.0 169.6 L 209.3 171.3 L 207.7 172.9 L 206.1 174.5 L 204.5 176.0 L 202.8 177.5 L 201.2 178.9 L 199.6 180.3 L 197.9 181.7 L 196.3 183.0 L 194.7 184.3 L 193.0 185.5 L 191.4 186.7 L 189.8 187.8 L 188.2 188.9 L 186.5 190.0 L 184.9 191.0 L 183.3 192.0 L 181.6 192.9 L 180.0 193.8 L 178.4 194.6 L 176.7 195.4 L 175.1 196.2 L 173.5 196.9 L 171.8 197.6 L 170.2 198.2 L 168.6 198.8 L 167.0 199.3 L 165.3 199.8 L 163.7 200.3 L 162.1 200.7 L 160.4 201.0 L 158.8 201.4 L 157.2 201.6 L 155.5 201.9 L 153.9 202.1 L 152.3 202.2 L 150.7 202.3 L 149.0 202.4 L 147.4 202.4 L 145.8 202.4 L 144.1 202.3 L 142.5 202.2 L 140.9 202.1 L 139.2 201.9 L 137.6 201.6 L 136.0 201.4 L 134.3 201.0 L 132.7 200.7 L 131.1 200.3 L 129.5 199.8 L 127.8 199.3 L 126.2 198.8 L 124.6 198.2 L 122.9 197.6 L 121.3 196.9 L 119.7 196.2 L 118.0 195.4 L 116.4 194.6 L 114.8 193.8 L 113.2 192.9 L 111.5 192.0 L 109.9 191.0 L 108.3 190.0 L 106.6 188.9 L 105.0 187.8 L 103.4 186.7 L 101.7 185.5 L 100.1 184.3 L 98.5 183.0 L 96.8 181.7 L 95.2 180.3 L 93.6 178.9 L 92.0 177.5 L 90.3 176.0 L 88.7 174.5 L 87.1 172.9 L 85.4 171.3 L 83.8 169.6 L 82.2 167.9 Z" fill="currentColor" fill-opacity="0.22" stroke="none"/>
    <path stroke-width="2.2" d="M 30.0 90.7 L 31.3 93.2 L 32.7 95.7 L 34.0 98.2 L 35.3 100.6 L 36.7 103.1 L 38.0 105.4 L 39.4 107.8 L 40.7 110.1 L 42.0 112.4 L 43.4 114.7 L 44.7 116.9 L 46.0 119.1 L 47.4 121.3 L 48.7 123.5 L 50.1 125.6 L 51.4 127.7 L 52.7 129.8 L 54.1 131.8 L 55.4 133.8 L 56.7 135.8 L 58.1 137.7 L 59.4 139.7 L 60.8 141.6 L 62.1 143.4 L 63.4 145.3 L 64.8 147.1 L 66.1 148.8 L 67.4 150.6 L 68.8 152.3 L 70.1 154.0 L 71.4 155.7 L 72.8 157.3 L 74.1 158.9 L 75.5 160.5 L 76.8 162.0 L 78.1 163.5 L 79.5 165.0 L 80.8 166.5 L 82.1 167.9 L 83.5 169.3 L 84.8 170.7 L 86.2 172.0 L 87.5 173.3 L 88.8 174.6 L 90.2 175.9 L 91.5 177.1 L 92.8 178.3 L 94.2 179.5 L 95.5 180.6 L 96.8 181.7 L 98.2 182.8 L 99.5 183.8 L 100.9 184.9 L 102.2 185.9 L 103.5 186.8 L 104.9 187.8 L 106.2 188.7 L 107.5 189.5 L 108.9 190.4 L 110.2 191.2 L 111.6 192.0 L 112.9 192.8 L 114.2 193.5 L 115.6 194.2 L 116.9 194.9 L 118.2 195.5 L 119.6 196.1 L 120.9 196.7 L 122.2 197.3 L 123.6 197.8 L 124.9 198.3 L 126.3 198.8 L 127.6 199.2 L 128.9 199.7 L 130.3 200.0 L 131.6 200.4 L 132.9 200.7 L 134.3 201.0 L 135.6 201.3 L 137.0 201.5 L 138.3 201.7 L 139.6 201.9 L 141.0 202.1 L 142.3 202.2 L 143.6 202.3 L 145.0 202.4 L 146.3 202.4 L 147.7 202.4 L 149.0 202.4 L 150.3 202.3 L 151.7 202.3 L 153.0 202.2 L 154.3 202.0 L 155.7 201.9 L 157.0 201.7 L 158.3 201.4 L 159.7 201.2 L 161.0 200.9 L 162.4 200.6 L 163.7 200.3 L 165.0 199.9 L 166.4 199.5 L 167.7 199.1 L 169.0 198.6 L 170.4 198.1 L 171.7 197.6 L 173.1 197.1 L 174.4 196.5 L 175.7 195.9 L 177.1 195.3 L 178.4 194.6 L 179.7 193.9 L 181.1 193.2 L 182.4 192.5 L 183.8 191.7 L 185.1 190.9 L 186.4 190.1 L 187.8 189.2 L 189.1 188.3 L 190.4 187.4 L 191.8 186.4 L 193.1 185.5 L 194.4 184.5 L 195.8 183.4 L 197.1 182.4 L 198.5 181.3 L 199.8 180.2 L 201.1 179.0 L 202.5 177.8 L 203.8 176.6 L 205.1 175.4 L 206.5 174.1 L 207.8 172.8 L 209.2 171.5 L 210.5 170.1 L 211.8 168.8 L 213.2 167.3 L 214.5 165.9 L 215.8 164.4 L 217.2 162.9 L 218.5 161.4 L 219.8 159.9 L 221.2 158.3 L 222.5 156.7 L 223.9 155.0 L 225.2 153.3 L 226.5 151.6 L 227.9 149.9 L 229.2 148.1 L 230.5 146.4 L 231.9 144.5 L 233.2 142.7 L 234.6 140.8 L 235.9 138.9 L 237.2 137.0 L 238.6 135.0 L 239.9 133.0 L 241.2 131.0 L 242.6 129.0 L 243.9 126.9 L 245.2 124.8 L 246.6 122.6 L 247.9 120.5 L 249.3 118.3 L 250.6 116.1 L 251.9 113.8 L 253.3 111.5 L 254.6 109.2 L 255.9 106.9 L 257.3 104.5 L 258.6 102.1 L 260.0 99.7 L 261.3 97.2 L 262.6 94.7 L 264.0 92.2 L 265.3 89.7 L 266.6 87.1 L 268.0 84.5 L 269.3 81.9 L 270.7 79.2 L 272.0 76.6 L 273.3 73.8 L 274.7 71.1 L 276.0 68.3 L 277.3 65.5 L 278.7 62.7 L 280.0 59.8 L 281.3 56.9 L 282.7 54.0 L 284.0 51.1 L 285.4 48.1 L 286.7 45.1 L 288.0 42.1 L 289.4 39.0 L 290.7 35.9 L 292.0 32.8 L 293.4 29.6 L 294.7 26.4 L 296.1 23.2 L 297.4 20.0"/>
    <path stroke-width="2.2" stroke-dasharray="7 4" d="M 30.0 195.5 L 31.5 194.7 L 33.0 193.9 L 34.5 193.1 L 36.0 192.3 L 37.5 191.6 L 39.0 190.8 L 40.5 190.0 L 42.0 189.2 L 43.5 188.4 L 45.0 187.6 L 46.5 186.8 L 48.0 186.0 L 49.5 185.2 L 51.0 184.4 L 52.5 183.6 L 54.0 182.8 L 55.5 182.0 L 57.0 181.2 L 58.5 180.4 L 60.0 179.7 L 61.5 178.9 L 63.0 178.1 L 64.5 177.3 L 66.0 176.5 L 67.5 175.7 L 69.0 174.9 L 70.5 174.1 L 72.0 173.3 L 73.5 172.5 L 75.0 171.7 L 76.5 170.9 L 78.0 170.1 L 79.5 169.3 L 81.0 168.6 L 82.5 167.8 L 84.0 167.0 L 85.5 166.2 L 87.0 165.4 L 88.5 164.6 L 90.0 163.8 L 91.5 163.0 L 93.0 162.2 L 94.5 161.4 L 96.0 160.6 L 97.5 159.8 L 99.0 159.0 L 100.5 158.2 L 102.0 157.4 L 103.5 156.7 L 105.0 155.9 L 106.5 155.1 L 108.0 154.3 L 109.5 153.5 L 111.0 152.7 L 112.5 151.9 L 114.0 151.1 L 115.5 150.3 L 117.0 149.5 L 118.5 148.7 L 120.0 147.9 L 121.5 147.1 L 123.0 146.3 L 124.5 145.6 L 126.0 144.8 L 127.5 144.0 L 129.0 143.2 L 130.5 142.4 L 132.0 141.6 L 133.5 140.8 L 135.0 140.0 L 136.5 139.2 L 138.0 138.4 L 139.5 137.6 L 141.0 136.8 L 142.5 136.0 L 144.0 135.2 L 145.5 134.4 L 147.0 133.7 L 148.5 132.9 L 150.0 132.1 L 151.5 131.3 L 153.0 130.5 L 154.5 129.7 L 156.0 128.9 L 157.5 128.1 L 159.0 127.3 L 160.5 126.5 L 162.0 125.7 L 163.5 124.9 L 165.0 124.1 L 166.5 123.3 L 168.0 122.6 L 169.5 121.8 L 171.0 121.0 L 172.5 120.2 L 174.0 119.4 L 175.5 118.6 L 177.0 117.8 L 178.5 117.0 L 180.0 116.2 L 181.5 115.4 L 183.0 114.6 L 184.5 113.8 L 186.0 113.0 L 187.5 112.2 L 189.0 111.4 L 190.5 110.7 L 192.0 109.9 L 193.5 109.1 L 195.0 108.3 L 196.5 107.5 L 198.0 106.7 L 199.5 105.9 L 201.0 105.1 L 202.5 104.3 L 204.0 103.5 L 205.5 102.7 L 207.0 101.9 L 208.5 101.1 L 210.0 100.3 L 211.5 99.6 L 213.0 98.8 L 214.5 98.0 L 216.0 97.2 L 217.5 96.4 L 219.0 95.6 L 220.5 94.8 L 222.0 94.0 L 223.5 93.2 L 225.0 92.4 L 226.5 91.6 L 228.0 90.8 L 229.5 90.0 L 231.0 89.2 L 232.5 88.4 L 234.0 87.7 L 235.5 86.9 L 237.0 86.1 L 238.5 85.3 L 240.0 84.5 L 241.5 83.7 L 243.0 82.9 L 244.5 82.1 L 246.0 81.3 L 247.5 80.5 L 249.0 79.7 L 250.5 78.9 L 252.0 78.1 L 253.5 77.3 L 255.0 76.6 L 256.5 75.8 L 258.0 75.0 L 259.5 74.2 L 261.0 73.4 L 262.5 72.6 L 264.0 71.8 L 265.5 71.0 L 267.0 70.2 L 268.5 69.4 L 270.0 68.6 L 271.5 67.8 L 273.0 67.0 L 274.5 66.2 L 276.0 65.4 L 277.5 64.7 L 279.0 63.9 L 280.5 63.1 L 282.0 62.3 L 283.5 61.5 L 285.0 60.7 L 286.5 59.9 L 288.0 59.1 L 289.5 58.3 L 291.0 57.5 L 292.5 56.7 L 294.0 55.9 L 295.5 55.1 L 297.0 54.3 L 298.5 53.6 L 300.0 52.8 L 301.5 52.0 L 303.0 51.2 L 304.5 50.4 L 306.0 49.6 L 307.5 48.8 L 309.0 48.0 L 310.5 47.2 L 312.0 46.4 L 313.5 45.6 L 315.0 44.8 L 316.5 44.0 L 318.0 43.2 L 319.5 42.4 L 321.0 41.7 L 322.5 40.9 L 324.0 40.1 L 325.5 39.3 L 327.0 38.5 L 328.5 37.7 L 330.0 36.9"/>
    <circle cx="82.2" cy="167.9" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="277.8" cy="64.5" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="82.2" y1="199.4" x2="82.2" y2="205.4" stroke-width="1"/>
    <line x1="277.8" y1="199.4" x2="277.8" y2="205.4" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="334.0" y="218.4">x</text>
    <text x="153.4" y="22.0">y</text>
    <text x="82.2" y="218.4" text-anchor="middle">−1</text>
    <text x="277.8" y="218.4" text-anchor="middle">2</text>
    <text x="299.0" y="29.0" text-anchor="start" font-size="11">y = x²</text>
    <text x="292.0" y="74.0" text-anchor="start" font-size="11">y = x + 2</text>
  </g>
</svg>
<figcaption>La regione fra y = x + 2 (sopra) e y = x² (sotto), per x fra −1 e 2: la sua area è 9/2.</figcaption>
</figure>

### Esempio svolto

**Testo.** Calcolare l'area della regione compresa fra la parabola $y = x^2$ e la retta $y = x + 2$.

**Svolgimento.**

1. Intersezioni: $x^2 = x + 2 \iff x^2 - x - 2 = 0 \iff x = -1$ o $x = 2$.
2. Fra $-1$ e $2$ la retta sta sopra la parabola (per esempio in $x = 0$: $2 > 0$).
3. L'area è l'integrale della differenza fra la funzione sopra e quella sotto:

    $$
    A = \int_{-1}^{2}(x + 2 - x^2)\,dx = \left[\frac{x^2}{2} + 2x - \frac{x^3}{3}\right]_{-1}^{2}.
    $$

4. Si valuta la primitiva agli estremi:

    $$
    A = \left(2 + 4 - \frac{8}{3}\right) - \left(\frac{1}{2} - 2 + \frac{1}{3}\right) = \frac{10}{3} + \frac{7}{6} = \frac{9}{2}.
    $$

**Risultato.** $A = \dfrac{9}{2}$.

---

## 7. Regolarità della funzione integrale

La funzione integrale è sempre «più regolare» della funzione integranda. Tre esempi con punto iniziale $0$:

| $f$ | $F(x) = \int_0^x f(t)\,dt$ | Osservazione |
| --- | --- | --- |
| $\operatorname{sgn} x$ (discontinua in 0) | $\lvert x\rvert$ | continua, non derivabile in 0 |
| $\lvert x\rvert$ (continua, non derivabile in 0) | $\dfrac{x\lvert x\rvert}{2}$ | derivabile, con derivata $\lvert x\rvert$ continua: $C^1$ |
| $\dfrac{1}{\sqrt[3]{x}}$ (illimitata vicino a 0) | $\dfrac{3}{2}\sqrt[3]{x^2}$ | continua, non derivabile in 0 (cuspide) |

Nel primo caso $|x|$ è una **primitiva generalizzata** di $\operatorname{sgn} x$: ha derivata $\operatorname{sgn} x$ in tutti i punti tranne uno. (Il terzo caso è un integrale improprio, perché la funzione non è limitata vicino a 0; si veda il [capitolo successivo](20-integrali-impropri.md).)

!!! tip "Da ricordare"
    - $f$ integrabile $\Rightarrow$ $F$ continua;
    - $f$ continua $\Rightarrow$ $F \in C^1$ (teorema fondamentale);
    - $f \in C^1$ $\Rightarrow$ $F \in C^2$, e così via.

---

## Esercizi

1. Calcolare $\displaystyle\int_1^e\frac{\ln x}{x}\,dx$ e $\displaystyle\int_0^{\pi/2}\cos x\,\sin^2 x\,dx$.

    ??? question "Soluzione"
        Primo: primitiva $\tfrac{\ln^2 x}{2}$, valore $\tfrac{1}{2} - 0 = \tfrac{1}{2}$. Secondo: con $t = \sin x$, $\displaystyle\int_0^1 t^2\,dt = \frac{1}{3}$.

2. Calcolare $\displaystyle\int_0^1 x e^{x}\,dx$ e $\displaystyle\int_1^{e}\ln x\,dx$.

    ??? question "Soluzione"
        $\big[(x - 1)e^x\big]_0^1 = 0 - (-1) = 1$. $\ \big[x\ln x - x\big]_1^e = (e - e) - (0 - 1) = 1$.

3. Calcolare l'area della regione delimitata dal grafico di $y = x^3 - x$ e dall'asse $x$ fra $-1$ e $1$.

    ??? question "Soluzione"
        La funzione è dispari: $\int_{-1}^1(x^3 - x)\,dx = 0$, ma l'area no. Su $[-1, 0]$ $f \geq 0$, su $[0, 1]$ $f \leq 0$. Area $= 2\int_{-1}^0(x^3 - x)\,dx = 2\left[\tfrac{x^4}{4} - \tfrac{x^2}{2}\right]_{-1}^0 = 2\cdot\tfrac{1}{4} = \tfrac{1}{2}$.

4. Calcolare l'area fra $y = \sqrt{x}$ e $y = x^2$.

    ??? question "Soluzione"
        Si incontrano in $0$ e $1$, e lì $\sqrt{x} \geq x^2$. $\displaystyle\int_0^1(\sqrt{x} - x^2)\,dx = \frac{2}{3} - \frac{1}{3} = \frac{1}{3}$.

5. Trovare la media integrale di $f(x) = x^2$ su $[0, 3]$ e il punto $c$ del teorema della media.

    ??? question "Soluzione"
        $\tfrac{1}{3}\int_0^3 x^2\,dx = \tfrac{1}{3}\cdot 9 = 3$. $c^2 = 3$, $c = \sqrt{3} \in [0, 3]$.

6. Calcolare la derivata di $G(x) = \displaystyle\int_0^{x^2} e^{-t^2}\,dt$.

    ??? question "Soluzione"
        $G(x) = F(x^2)$ con $F(y) = \int_0^y e^{-t^2}dt$, $F'(y) = e^{-y^2}$. Per la regola della catena $G'(x) = e^{-x^4}\cdot 2x$.

7. Sia $F(x) = \displaystyle\int_1^x\frac{e^t}{t}\,dt$ per $x > 0$. Dire dove $F$ è crescente e se è convessa.

    ??? question "Soluzione"
        $F'(x) = \tfrac{e^x}{x} > 0$: strettamente crescente su $(0, +\infty)$. $F''(x) = \tfrac{e^x(x - 1)}{x^2}$: concava su $(0, 1]$, convessa su $[1, +\infty)$, flesso in $x = 1$ (dove $F(1) = 0$).

---

!!! note "Vedi anche"
    [Integrali impropri](20-integrali-impropri.md) — integrali su intervalli illimitati o di funzioni illimitate.
