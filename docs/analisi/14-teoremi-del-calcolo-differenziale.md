# Teoremi del calcolo differenziale

Che cosa dice la derivata sulla funzione? Nei punti di massimo e minimo interni si annulla (Fermat); fra due punti con lo stesso valore c'è una tangente orizzontale (Rolle); su un intervallo c'è sempre una tangente parallela alla corda (Lagrange). Da questi tre teoremi discendono il test di monotonia con il segno della derivata e la regola di de l'Hôpital per i limiti.

!!! note "Prerequisiti"
    [La derivata](13-derivata.md) · [Continuità](11-continuita.md)

---

## 1. Massimi e minimi

!!! tip "Da ricordare"
    Sia $f: X \to \mathbb{R}$ e $x_0 \in X$.

    - $x_0$ è punto di **massimo assoluto** (globale) se $f(x) \leq f(x_0)$ per ogni $x \in X$.
    - $x_0$ è punto di **massimo relativo** (locale) se esiste un intorno $U$ di $x_0$ con $f(x) \leq f(x_0)$ per ogni $x \in U \cap X$.
    - Analogamente per i minimi. Massimi e minimi si chiamano **estremi**.
    - $x_0$ è un **punto stazionario** (o critico) se $f'(x_0) = 0$.

Un massimo assoluto è anche relativo; il viceversa è falso. Una funzione può avere molti massimi relativi con valori diversi.

---

## 2. Il teorema di Fermat

!!! tip "Teorema di Fermat"
    Se $x_0$ è un punto di massimo o di minimo relativo **interno** al dominio e $f$ è derivabile in $x_0$, allora $f'(x_0) = 0$.

**Dimostrazione (massimo).** Si studia il segno del rapporto incrementale $\dfrac{f(x_0 + h) - f(x_0)}{h}$ separatamente per $h > 0$ e per $h < 0$.

1. **Il numeratore.** $x_0$ è un massimo relativo, quindi $f(x_0 + h) \leq f(x_0)$ per $h$ abbastanza piccolo. Poiché $x_0$ è **interno**, questo vale sia per $h > 0$ sia per $h < 0$ (i punti $x_0 + h$ sono nel dominio da entrambi i lati). Quindi il numeratore $f(x_0 + h) - f(x_0)$ è sempre $\leq 0$.
2. **Caso $h > 0$.** Numeratore $\leq 0$ e denominatore $> 0$: il rapporto è $\leq 0$. Una funzione $\leq 0$ non può avere limite positivo (permanenza del segno nella forma contronominale), quindi la derivata destra è $f'_+(x_0) \leq 0$.
3. **Caso $h < 0$.** Numeratore $\leq 0$ e denominatore $< 0$: il rapporto è $\geq 0$. Allo stesso modo la derivata sinistra è $f'_-(x_0) \geq 0$.
4. **Conclusione.** $f$ è derivabile in $x_0$, quindi le due derivate laterali coincidono con $f'(x_0)$. Questo numero è insieme $\leq 0$ (punto 2) e $\geq 0$ (punto 3): vale $0$.

Per un minimo il ragionamento è lo stesso con i segni rovesciati.

!!! warning "Attenzione"
    - Il viceversa è falso: $f(x) = x^3$ ha $f'(0) = 0$ ma $0$ non è né massimo né minimo.
    - Serve che il punto sia **interno**: $f(x) = x$ su $[0, 1]$ ha massimo in $1$ con $f'(1) = 1 \neq 0$.
    - Serve la derivabilità: $|x|$ ha minimo in $0$, dove non è derivabile.

!!! tip "Da ricordare: dove cercare massimi e minimi"
    Gli estremi di una funzione vanno cercati fra:

    1. i punti stazionari interni;
    2. i punti interni in cui $f$ non è derivabile;
    3. gli estremi del dominio.

### Esempio svolto

**Testo.** Trovare massimo e minimo assoluti di $f(x) = x^3 - 3x$ su $[-2, 3]$.

**Svolgimento.**

1. $f$ è continua su un intervallo chiuso e limitato: per Weierstrass massimo e minimo esistono.
2. $f'(x) = 3x^2 - 3 = 0$ per $x = \pm 1$, entrambi interni. $f$ è derivabile ovunque.
3. Si confrontano i valori: $f(-2) = -2$, $f(-1) = 2$, $f(1) = -2$, $f(3) = 18$.

**Risultato.** Massimo $18$ in $x = 3$; minimo $-2$, assunto in $x = -2$ e in $x = 1$.

---

## 3. Il teorema di Rolle

<figure>
<svg viewBox="0 0 360 240" width="360" role="img" aria-label="Teorema di Rolle: funzione con valori uguali agli estremi e tangente orizzontale in un punto interno" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="197.8" x2="342.0" y2="197.8" stroke-width="1"/>
    <line x1="49.6" y1="218.0" x2="49.6" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 336.0 193.8 L 342.0 197.8 L 336.0 201.8"/>
    <path stroke-width="1" d="M 45.6 24.0 L 49.6 18.0 L 53.6 24.0"/>
    <path stroke-width="2.2" d="M 82.2 136.8 L 83.2 135.8 L 84.1 134.8 L 85.1 133.8 L 86.1 132.8 L 87.1 131.8 L 88.0 130.8 L 89.0 129.8 L 90.0 128.8 L 91.0 127.8 L 92.0 126.8 L 92.9 125.8 L 93.9 124.9 L 94.9 123.9 L 95.9 122.9 L 96.8 121.9 L 97.8 120.9 L 98.8 119.9 L 99.8 119.0 L 100.8 118.0 L 101.7 117.0 L 102.7 116.0 L 103.7 115.1 L 104.7 114.1 L 105.7 113.1 L 106.6 112.2 L 107.6 111.2 L 108.6 110.3 L 109.6 109.3 L 110.5 108.4 L 111.5 107.5 L 112.5 106.5 L 113.5 105.6 L 114.5 104.7 L 115.4 103.8 L 116.4 102.8 L 117.4 101.9 L 118.4 101.0 L 119.3 100.1 L 120.3 99.2 L 121.3 98.3 L 122.3 97.5 L 123.3 96.6 L 124.2 95.7 L 125.2 94.8 L 126.2 94.0 L 127.2 93.1 L 128.2 92.3 L 129.1 91.5 L 130.1 90.6 L 131.1 89.8 L 132.1 89.0 L 133.0 88.2 L 134.0 87.4 L 135.0 86.6 L 136.0 85.8 L 137.0 85.0 L 137.9 84.3 L 138.9 83.5 L 139.9 82.7 L 140.9 82.0 L 141.8 81.3 L 142.8 80.5 L 143.8 79.8 L 144.8 79.1 L 145.8 78.4 L 146.7 77.7 L 147.7 77.1 L 148.7 76.4 L 149.7 75.7 L 150.7 75.1 L 151.6 74.5 L 152.6 73.8 L 153.6 73.2 L 154.6 72.6 L 155.5 72.0 L 156.5 71.4 L 157.5 70.9 L 158.5 70.3 L 159.5 69.8 L 160.4 69.2 L 161.4 68.7 L 162.4 68.2 L 163.4 67.7 L 164.3 67.2 L 165.3 66.7 L 166.3 66.3 L 167.3 65.8 L 168.3 65.4 L 169.2 65.0 L 170.2 64.6 L 171.2 64.2 L 172.2 63.8 L 173.2 63.4 L 174.1 63.1 L 175.1 62.7 L 176.1 62.4 L 177.1 62.1 L 178.0 61.8 L 179.0 61.5 L 180.0 61.3 L 181.0 61.0 L 182.0 60.8 L 182.9 60.6 L 183.9 60.4 L 184.9 60.2 L 185.9 60.0 L 186.8 59.8 L 187.8 59.7 L 188.8 59.6 L 189.8 59.5 L 190.8 59.4 L 191.7 59.3 L 192.7 59.3 L 193.7 59.2 L 194.7 59.2 L 195.7 59.2 L 196.6 59.2 L 197.6 59.2 L 198.6 59.3 L 199.6 59.3 L 200.5 59.4 L 201.5 59.5 L 202.5 59.7 L 203.5 59.8 L 204.5 60.0 L 205.4 60.1 L 206.4 60.3 L 207.4 60.5 L 208.4 60.8 L 209.3 61.0 L 210.3 61.3 L 211.3 61.6 L 212.3 61.9 L 213.3 62.3 L 214.2 62.6 L 215.2 63.0 L 216.2 63.4 L 217.2 63.8 L 218.2 64.2 L 219.1 64.7 L 220.1 65.2 L 221.1 65.7 L 222.1 66.2 L 223.0 66.8 L 224.0 67.3 L 225.0 67.9 L 226.0 68.5 L 227.0 69.2 L 227.9 69.8 L 228.9 70.5 L 229.9 71.2 L 230.9 71.9 L 231.8 72.7 L 232.8 73.4 L 233.8 74.2 L 234.8 75.1 L 235.8 75.9 L 236.7 76.8 L 237.7 77.7 L 238.7 78.6 L 239.7 79.5 L 240.7 80.5 L 241.6 81.5 L 242.6 82.5 L 243.6 83.5 L 244.6 84.6 L 245.5 85.7 L 246.5 86.8 L 247.5 87.9 L 248.5 89.1 L 249.5 90.3 L 250.4 91.5 L 251.4 92.7 L 252.4 94.0 L 253.4 95.3 L 254.3 96.6 L 255.3 98.0 L 256.3 99.3 L 257.3 100.8 L 258.3 102.2 L 259.2 103.6 L 260.2 105.1 L 261.2 106.6 L 262.2 108.2 L 263.2 109.8 L 264.1 111.4 L 265.1 113.0 L 266.1 114.6 L 267.1 116.3 L 268.0 118.0 L 269.0 119.8 L 270.0 121.5 L 271.0 123.3 L 272.0 125.2 L 272.9 127.0 L 273.9 128.9 L 274.9 130.8 L 275.9 132.8 L 276.8 134.8 L 277.8 136.8"/>
    <path stroke-width="1.3" stroke-dasharray="6 4" d="M 136.7 59.2 L 137.3 59.2 L 137.9 59.2 L 138.5 59.2 L 139.1 59.2 L 139.7 59.2 L 140.3 59.2 L 140.8 59.2 L 141.4 59.2 L 142.0 59.2 L 142.6 59.2 L 143.2 59.2 L 143.8 59.2 L 144.4 59.2 L 144.9 59.2 L 145.5 59.2 L 146.1 59.2 L 146.7 59.2 L 147.3 59.2 L 147.9 59.2 L 148.5 59.2 L 149.1 59.2 L 149.6 59.2 L 150.2 59.2 L 150.8 59.2 L 151.4 59.2 L 152.0 59.2 L 152.6 59.2 L 153.2 59.2 L 153.8 59.2 L 154.3 59.2 L 154.9 59.2 L 155.5 59.2 L 156.1 59.2 L 156.7 59.2 L 157.3 59.2 L 157.9 59.2 L 158.4 59.2 L 159.0 59.2 L 159.6 59.2 L 160.2 59.2 L 160.8 59.2 L 161.4 59.2 L 162.0 59.2 L 162.6 59.2 L 163.1 59.2 L 163.7 59.2 L 164.3 59.2 L 164.9 59.2 L 165.5 59.2 L 166.1 59.2 L 166.7 59.2 L 167.3 59.2 L 167.8 59.2 L 168.4 59.2 L 169.0 59.2 L 169.6 59.2 L 170.2 59.2 L 170.8 59.2 L 171.4 59.2 L 171.9 59.2 L 172.5 59.2 L 173.1 59.2 L 173.7 59.2 L 174.3 59.2 L 174.9 59.2 L 175.5 59.2 L 176.1 59.2 L 176.6 59.2 L 177.2 59.2 L 177.8 59.2 L 178.4 59.2 L 179.0 59.2 L 179.6 59.2 L 180.2 59.2 L 180.8 59.2 L 181.3 59.2 L 181.9 59.2 L 182.5 59.2 L 183.1 59.2 L 183.7 59.2 L 184.3 59.2 L 184.9 59.2 L 185.4 59.2 L 186.0 59.2 L 186.6 59.2 L 187.2 59.2 L 187.8 59.2 L 188.4 59.2 L 189.0 59.2 L 189.6 59.2 L 190.1 59.2 L 190.7 59.2 L 191.3 59.2 L 191.9 59.2 L 192.5 59.2 L 193.1 59.2 L 193.7 59.2 L 194.3 59.2 L 194.8 59.2 L 195.4 59.2 L 196.0 59.2 L 196.6 59.2 L 197.2 59.2 L 197.8 59.2 L 198.4 59.2 L 198.9 59.2 L 199.5 59.2 L 200.1 59.2 L 200.7 59.2 L 201.3 59.2 L 201.9 59.2 L 202.5 59.2 L 203.1 59.2 L 203.6 59.2 L 204.2 59.2 L 204.8 59.2 L 205.4 59.2 L 206.0 59.2 L 206.6 59.2 L 207.2 59.2 L 207.8 59.2 L 208.3 59.2 L 208.9 59.2 L 209.5 59.2 L 210.1 59.2 L 210.7 59.2 L 211.3 59.2 L 211.9 59.2 L 212.4 59.2 L 213.0 59.2 L 213.6 59.2 L 214.2 59.2 L 214.8 59.2 L 215.4 59.2 L 216.0 59.2 L 216.6 59.2 L 217.1 59.2 L 217.7 59.2 L 218.3 59.2 L 218.9 59.2 L 219.5 59.2 L 220.1 59.2 L 220.7 59.2 L 221.3 59.2 L 221.8 59.2 L 222.4 59.2 L 223.0 59.2 L 223.6 59.2 L 224.2 59.2 L 224.8 59.2 L 225.4 59.2 L 225.9 59.2 L 226.5 59.2 L 227.1 59.2 L 227.7 59.2 L 228.3 59.2 L 228.9 59.2 L 229.5 59.2 L 230.1 59.2 L 230.6 59.2 L 231.2 59.2 L 231.8 59.2 L 232.4 59.2 L 233.0 59.2 L 233.6 59.2 L 234.2 59.2 L 234.8 59.2 L 235.3 59.2 L 235.9 59.2 L 236.5 59.2 L 237.1 59.2 L 237.7 59.2 L 238.3 59.2 L 238.9 59.2 L 239.4 59.2 L 240.0 59.2 L 240.6 59.2 L 241.2 59.2 L 241.8 59.2 L 242.4 59.2 L 243.0 59.2 L 243.6 59.2 L 244.1 59.2 L 244.7 59.2 L 245.3 59.2 L 245.9 59.2 L 246.5 59.2 L 247.1 59.2 L 247.7 59.2 L 248.3 59.2 L 248.8 59.2 L 249.4 59.2 L 250.0 59.2 L 250.6 59.2 L 251.2 59.2 L 251.8 59.2 L 252.4 59.2 L 252.9 59.2 L 253.5 59.2 L 254.1 59.2"/>
    <circle cx="82.2" cy="136.8" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="277.8" cy="136.8" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="195.4" cy="59.2" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="82.2" y1="197.8" x2="82.2" y2="136.8" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="277.8" y1="197.8" x2="277.8" y2="136.8" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="195.4" y1="197.8" x2="195.4" y2="59.2" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="82.2" y1="194.8" x2="82.2" y2="200.8" stroke-width="1"/>
    <line x1="277.8" y1="194.8" x2="277.8" y2="200.8" stroke-width="1"/>
    <line x1="195.4" y1="194.8" x2="195.4" y2="200.8" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="334.0" y="213.8">x</text>
    <text x="55.6" y="22.0">y</text>
    <text x="82.2" y="213.8" text-anchor="middle">a</text>
    <text x="277.8" y="213.8" text-anchor="middle">b</text>
    <text x="195.4" y="213.8" text-anchor="middle">c</text>
  </g>
</svg>
<figcaption>Teorema di Rolle: se f(a) = f(b), in un punto interno c la tangente è orizzontale.</figcaption>
</figure>

!!! tip "Teorema di Rolle"
    Sia $f$ continua su $[a, b]$, derivabile su $(a, b)$, con $f(a) = f(b)$. Allora esiste $c \in (a, b)$ con $f'(c) = 0$.

**Dimostrazione.** L'obiettivo è trovare un massimo o un minimo **interno**, per poter usare Fermat.

1. $f$ è continua sull'intervallo chiuso e limitato $[a, b]$: per Weierstrass ha un massimo $M$ e un minimo $m$.
2. **Caso $M = m$.** Tutti i valori di $f$ stanno fra $m$ e $M$, che coincidono: $f$ è costante, e $f'(c) = 0$ per ogni $c \in (a, b)$.
3. **Caso $M > m$.** Chiamiamo $k = f(a) = f(b)$ il valore agli estremi. I due numeri $m$ e $M$ sono diversi, quindi non possono essere entrambi uguali a $k$: almeno uno dei due è diverso da $k$. Supponiamo sia $M$ (per $m$ è lo stesso). Il massimo $M$ è assunto in un punto $c$; poiché $f(c) = M \neq k$, il punto $c$ non è né $a$ né $b$, quindi è interno.
4. In $c$ c'è un massimo (assoluto, quindi anche relativo), $c$ è interno e $f$ è derivabile in $c$: per il teorema di Fermat, $f'(c) = 0$.

!!! tip "Corollario"
    Se $f$ è derivabile su un intervallo, fra due zeri di $f$ c'è almeno uno zero di $f'$.

**Esempio.** $f(x) = e^{x^2}\sin x$ si annulla in $x = k\pi$. Quindi $f'$ ha almeno uno zero in ogni intervallo $(k\pi, (k+1)\pi)$, senza bisogno di calcolarla.

---

## 4. Il teorema di Lagrange

<figure>
<svg viewBox="0 0 360 240" width="360" role="img" aria-label="Teorema di Lagrange: la tangente in c è parallela alla corda AB" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="196.2" x2="342.0" y2="196.2" stroke-width="1"/>
    <line x1="66.7" y1="218.0" x2="66.7" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 336.0 192.2 L 342.0 196.2 L 336.0 200.2"/>
    <path stroke-width="1" d="M 62.7 24.0 L 66.7 18.0 L 70.7 24.0"/>
    <path stroke-width="2.2" d="M 54.5 172.2 L 55.7 170.2 L 56.9 168.3 L 58.2 166.4 L 59.4 164.6 L 60.6 162.8 L 61.8 161.1 L 63.1 159.4 L 64.3 157.8 L 65.5 156.2 L 66.7 154.6 L 68.0 153.1 L 69.2 151.7 L 70.4 150.2 L 71.6 148.9 L 72.9 147.5 L 74.1 146.3 L 75.3 145.0 L 76.5 143.8 L 77.8 142.6 L 79.0 141.5 L 80.2 140.4 L 81.4 139.4 L 82.7 138.3 L 83.9 137.4 L 85.1 136.4 L 86.3 135.5 L 87.6 134.6 L 88.8 133.8 L 90.0 133.0 L 91.2 132.2 L 92.4 131.5 L 93.7 130.8 L 94.9 130.1 L 96.1 129.5 L 97.3 128.9 L 98.6 128.3 L 99.8 127.7 L 101.0 127.2 L 102.2 126.7 L 103.5 126.2 L 104.7 125.8 L 105.9 125.4 L 107.1 125.0 L 108.4 124.6 L 109.6 124.3 L 110.8 124.0 L 112.0 123.7 L 113.3 123.4 L 114.5 123.2 L 115.7 122.9 L 116.9 122.7 L 118.2 122.5 L 119.4 122.4 L 120.6 122.2 L 121.8 122.1 L 123.1 122.0 L 124.3 121.9 L 125.5 121.8 L 126.7 121.8 L 128.0 121.7 L 129.2 121.7 L 130.4 121.7 L 131.6 121.7 L 132.9 121.7 L 134.1 121.7 L 135.3 121.8 L 136.5 121.8 L 137.8 121.9 L 139.0 122.0 L 140.2 122.0 L 141.4 122.1 L 142.7 122.2 L 143.9 122.4 L 145.1 122.5 L 146.3 122.6 L 147.6 122.7 L 148.8 122.9 L 150.0 123.0 L 151.2 123.2 L 152.4 123.3 L 153.7 123.5 L 154.9 123.6 L 156.1 123.8 L 157.3 123.9 L 158.6 124.1 L 159.8 124.3 L 161.0 124.4 L 162.2 124.6 L 163.5 124.8 L 164.7 124.9 L 165.9 125.1 L 167.1 125.2 L 168.4 125.4 L 169.6 125.5 L 170.8 125.7 L 172.0 125.8 L 173.3 126.0 L 174.5 126.1 L 175.7 126.2 L 176.9 126.3 L 178.2 126.4 L 179.4 126.5 L 180.6 126.6 L 181.8 126.7 L 183.1 126.8 L 184.3 126.8 L 185.5 126.9 L 186.7 126.9 L 188.0 126.9 L 189.2 126.9 L 190.4 126.9 L 191.6 126.9 L 192.9 126.9 L 194.1 126.8 L 195.3 126.7 L 196.5 126.7 L 197.8 126.6 L 199.0 126.4 L 200.2 126.3 L 201.4 126.1 L 202.7 126.0 L 203.9 125.8 L 205.1 125.5 L 206.3 125.3 L 207.6 125.0 L 208.8 124.8 L 210.0 124.4 L 211.2 124.1 L 212.4 123.8 L 213.7 123.4 L 214.9 123.0 L 216.1 122.5 L 217.3 122.1 L 218.6 121.6 L 219.8 121.1 L 221.0 120.5 L 222.2 120.0 L 223.5 119.4 L 224.7 118.7 L 225.9 118.1 L 227.1 117.4 L 228.4 116.7 L 229.6 115.9 L 230.8 115.1 L 232.0 114.3 L 233.3 113.4 L 234.5 112.5 L 235.7 111.6 L 236.9 110.6 L 238.2 109.6 L 239.4 108.6 L 240.6 107.5 L 241.8 106.4 L 243.1 105.3 L 244.3 104.1 L 245.5 102.8 L 246.7 101.6 L 248.0 100.3 L 249.2 98.9 L 250.4 97.5 L 251.6 96.1 L 252.9 94.6 L 254.1 93.0 L 255.3 91.5 L 256.5 89.9 L 257.8 88.2 L 259.0 86.5 L 260.2 84.7 L 261.4 82.9 L 262.7 81.1 L 263.9 79.2 L 265.1 77.2 L 266.3 75.2 L 267.6 73.2 L 268.8 71.1 L 270.0 68.9 L 271.2 66.7 L 272.4 64.4 L 273.7 62.1 L 274.9 59.8 L 276.1 57.3 L 277.3 54.9 L 278.6 52.3 L 279.8 49.7 L 281.0 47.1 L 282.2 44.4 L 283.5 41.6 L 284.7 38.8 L 285.9 35.9 L 287.1 33.0 L 288.4 30.0 L 289.6 26.9 L 290.8 23.8 L 292.0 20.6 L 293.3 17.4 L 294.5 15.6"/>
    <line x1="54.5" y1="172.2" x2="293.3" y2="17.4" stroke-width="1.4"/>
    <path stroke-width="1.3" stroke-dasharray="6 4" d="M 28.5 172.9 L 29.1 172.5 L 29.7 172.1 L 30.3 171.7 L 30.9 171.3 L 31.6 170.9 L 32.2 170.5 L 32.8 170.1 L 33.4 169.7 L 34.0 169.3 L 34.6 168.9 L 35.2 168.5 L 35.8 168.1 L 36.5 167.7 L 37.1 167.3 L 37.7 166.9 L 38.3 166.5 L 38.9 166.1 L 39.5 165.7 L 40.1 165.3 L 40.7 164.9 L 41.4 164.5 L 42.0 164.1 L 42.6 163.7 L 43.2 163.3 L 43.8 163.0 L 44.4 162.6 L 45.0 162.2 L 45.6 161.8 L 46.3 161.4 L 46.9 161.0 L 47.5 160.6 L 48.1 160.2 L 48.7 159.8 L 49.3 159.4 L 49.9 159.0 L 50.5 158.6 L 51.2 158.2 L 51.8 157.8 L 52.4 157.4 L 53.0 157.0 L 53.6 156.6 L 54.2 156.2 L 54.8 155.8 L 55.4 155.4 L 56.0 155.0 L 56.7 154.6 L 57.3 154.2 L 57.9 153.8 L 58.5 153.4 L 59.1 153.0 L 59.7 152.6 L 60.3 152.2 L 60.9 151.8 L 61.6 151.4 L 62.2 151.0 L 62.8 150.7 L 63.4 150.3 L 64.0 149.9 L 64.6 149.5 L 65.2 149.1 L 65.8 148.7 L 66.5 148.3 L 67.1 147.9 L 67.7 147.5 L 68.3 147.1 L 68.9 146.7 L 69.5 146.3 L 70.1 145.9 L 70.7 145.5 L 71.4 145.1 L 72.0 144.7 L 72.6 144.3 L 73.2 143.9 L 73.8 143.5 L 74.4 143.1 L 75.0 142.7 L 75.6 142.3 L 76.3 141.9 L 76.9 141.5 L 77.5 141.1 L 78.1 140.7 L 78.7 140.3 L 79.3 139.9 L 79.9 139.5 L 80.5 139.1 L 81.2 138.7 L 81.8 138.3 L 82.4 138.0 L 83.0 137.6 L 83.6 137.2 L 84.2 136.8 L 84.8 136.4 L 85.4 136.0 L 86.0 135.6 L 86.7 135.2 L 87.3 134.8 L 87.9 134.4 L 88.5 134.0 L 89.1 133.6 L 89.7 133.2 L 90.3 132.8 L 90.9 132.4 L 91.6 132.0 L 92.2 131.6 L 92.8 131.2 L 93.4 130.8 L 94.0 130.4 L 94.6 130.0 L 95.2 129.6 L 95.8 129.2 L 96.5 128.8 L 97.1 128.4 L 97.7 128.0 L 98.3 127.6 L 98.9 127.2 L 99.5 126.8 L 100.1 126.4 L 100.7 126.0 L 101.4 125.6 L 102.0 125.3 L 102.6 124.9 L 103.2 124.5 L 103.8 124.1 L 104.4 123.7 L 105.0 123.3 L 105.6 122.9 L 106.3 122.5 L 106.9 122.1 L 107.5 121.7 L 108.1 121.3 L 108.7 120.9 L 109.3 120.5 L 109.9 120.1 L 110.5 119.7 L 111.2 119.3 L 111.8 118.9 L 112.4 118.5 L 113.0 118.1 L 113.6 117.7 L 114.2 117.3 L 114.8 116.9 L 115.4 116.5 L 116.0 116.1 L 116.7 115.7 L 117.3 115.3 L 117.9 114.9 L 118.5 114.5 L 119.1 114.1 L 119.7 113.7 L 120.3 113.3 L 120.9 112.9 L 121.6 112.6 L 122.2 112.2 L 122.8 111.8 L 123.4 111.4 L 124.0 111.0 L 124.6 110.6 L 125.2 110.2 L 125.8 109.8 L 126.5 109.4 L 127.1 109.0 L 127.7 108.6 L 128.3 108.2 L 128.9 107.8 L 129.5 107.4 L 130.1 107.0 L 130.7 106.6 L 131.4 106.2 L 132.0 105.8 L 132.6 105.4 L 133.2 105.0 L 133.8 104.6 L 134.4 104.2 L 135.0 103.8 L 135.6 103.4 L 136.3 103.0 L 136.9 102.6 L 137.5 102.2 L 138.1 101.8 L 138.7 101.4 L 139.3 101.0 L 139.9 100.6 L 140.5 100.2 L 141.2 99.9 L 141.8 99.5 L 142.4 99.1 L 143.0 98.7 L 143.6 98.3 L 144.2 97.9 L 144.8 97.5 L 145.4 97.1 L 146.0 96.7 L 146.7 96.3 L 147.3 95.9 L 147.9 95.5 L 148.5 95.1 L 149.1 94.7 L 149.7 94.3 L 150.3 93.9 L 150.9 93.5"/>
    <circle cx="89.7" cy="133.2" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="89.7" y1="196.2" x2="89.7" y2="133.2" stroke-width="1" stroke-dasharray="2 3"/>
    <path stroke-width="1.3" stroke-dasharray="6 4" d="M 169.1 155.1 L 169.7 154.7 L 170.3 154.3 L 170.9 153.9 L 171.6 153.5 L 172.2 153.1 L 172.8 152.7 L 173.4 152.3 L 174.0 151.9 L 174.6 151.5 L 175.2 151.1 L 175.8 150.7 L 176.5 150.3 L 177.1 150.0 L 177.7 149.6 L 178.3 149.2 L 178.9 148.8 L 179.5 148.4 L 180.1 148.0 L 180.7 147.6 L 181.4 147.2 L 182.0 146.8 L 182.6 146.4 L 183.2 146.0 L 183.8 145.6 L 184.4 145.2 L 185.0 144.8 L 185.6 144.4 L 186.3 144.0 L 186.9 143.6 L 187.5 143.2 L 188.1 142.8 L 188.7 142.4 L 189.3 142.0 L 189.9 141.6 L 190.5 141.2 L 191.2 140.8 L 191.8 140.4 L 192.4 140.0 L 193.0 139.6 L 193.6 139.2 L 194.2 138.8 L 194.8 138.4 L 195.4 138.0 L 196.0 137.6 L 196.7 137.3 L 197.3 136.9 L 197.9 136.5 L 198.5 136.1 L 199.1 135.7 L 199.7 135.3 L 200.3 134.9 L 200.9 134.5 L 201.6 134.1 L 202.2 133.7 L 202.8 133.3 L 203.4 132.9 L 204.0 132.5 L 204.6 132.1 L 205.2 131.7 L 205.8 131.3 L 206.5 130.9 L 207.1 130.5 L 207.7 130.1 L 208.3 129.7 L 208.9 129.3 L 209.5 128.9 L 210.1 128.5 L 210.7 128.1 L 211.4 127.7 L 212.0 127.3 L 212.6 126.9 L 213.2 126.5 L 213.8 126.1 L 214.4 125.7 L 215.0 125.3 L 215.6 124.9 L 216.3 124.6 L 216.9 124.2 L 217.5 123.8 L 218.1 123.4 L 218.7 123.0 L 219.3 122.6 L 219.9 122.2 L 220.5 121.8 L 221.2 121.4 L 221.8 121.0 L 222.4 120.6 L 223.0 120.2 L 223.6 119.8 L 224.2 119.4 L 224.8 119.0 L 225.4 118.6 L 226.0 118.2 L 226.7 117.8 L 227.3 117.4 L 227.9 117.0 L 228.5 116.6 L 229.1 116.2 L 229.7 115.8 L 230.3 115.4 L 230.9 115.0 L 231.6 114.6 L 232.2 114.2 L 232.8 113.8 L 233.4 113.4 L 234.0 113.0 L 234.6 112.6 L 235.2 112.3 L 235.8 111.9 L 236.5 111.5 L 237.1 111.1 L 237.7 110.7 L 238.3 110.3 L 238.9 109.9 L 239.5 109.5 L 240.1 109.1 L 240.7 108.7 L 241.4 108.3 L 242.0 107.9 L 242.6 107.5 L 243.2 107.1 L 243.8 106.7 L 244.4 106.3 L 245.0 105.9 L 245.6 105.5 L 246.3 105.1 L 246.9 104.7 L 247.5 104.3 L 248.1 103.9 L 248.7 103.5 L 249.3 103.1 L 249.9 102.7 L 250.5 102.3 L 251.2 101.9 L 251.8 101.5 L 252.4 101.1 L 253.0 100.7 L 253.6 100.3 L 254.2 99.9 L 254.8 99.6 L 255.4 99.2 L 256.0 98.8 L 256.7 98.4 L 257.3 98.0 L 257.9 97.6 L 258.5 97.2 L 259.1 96.8 L 259.7 96.4 L 260.3 96.0 L 260.9 95.6 L 261.6 95.2 L 262.2 94.8 L 262.8 94.4 L 263.4 94.0 L 264.0 93.6 L 264.6 93.2 L 265.2 92.8 L 265.8 92.4 L 266.5 92.0 L 267.1 91.6 L 267.7 91.2 L 268.3 90.8 L 268.9 90.4 L 269.5 90.0 L 270.1 89.6 L 270.7 89.2 L 271.4 88.8 L 272.0 88.4 L 272.6 88.0 L 273.2 87.6 L 273.8 87.2 L 274.4 86.9 L 275.0 86.5 L 275.6 86.1 L 276.3 85.7 L 276.9 85.3 L 277.5 84.9 L 278.1 84.5 L 278.7 84.1 L 279.3 83.7 L 279.9 83.3 L 280.5 82.9 L 281.2 82.5 L 281.8 82.1 L 282.4 81.7 L 283.0 81.3 L 283.6 80.9 L 284.2 80.5 L 284.8 80.1 L 285.4 79.7 L 286.0 79.3 L 286.7 78.9 L 287.3 78.5 L 287.9 78.1 L 288.5 77.7 L 289.1 77.3 L 289.7 76.9 L 290.3 76.5 L 290.9 76.1 L 291.6 75.7"/>
    <circle cx="230.3" cy="115.4" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="230.3" y1="196.2" x2="230.3" y2="115.4" stroke-width="1" stroke-dasharray="2 3"/>
    <circle cx="54.5" cy="172.2" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="293.3" cy="17.4" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="293.3" y1="193.2" x2="293.3" y2="199.2" stroke-width="1"/>
    <line x1="89.7" y1="193.2" x2="89.7" y2="199.2" stroke-width="1"/>
    <line x1="230.3" y1="193.2" x2="230.3" y2="199.2" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="334.0" y="212.2">x</text>
    <text x="72.7" y="22.0">y</text>
    <text x="48.0" y="187.0" text-anchor="end">A</text>
    <text x="298.2" y="13.9" text-anchor="start">B</text>
    <text x="293.3" y="212.2" text-anchor="middle">b</text>
    <text x="89.7" y="212.2" text-anchor="middle">c₁</text>
    <text x="230.3" y="212.2" text-anchor="middle">c₂</text>
    <text x="54.5" y="208.3" text-anchor="middle">a</text>
  </g>
</svg>
<figcaption>Teorema di Lagrange: esiste almeno un punto c in cui la tangente (tratteggio) è parallela alla corda AB; qui i punti sono due.</figcaption>
</figure>

!!! tip "Teorema di Lagrange (del valor medio)"
    Sia $f$ continua su $[a, b]$ e derivabile su $(a, b)$. Allora esiste $c \in (a, b)$ con

    $$
    f'(c) = \frac{f(b) - f(a)}{b - a}.
    $$

Geometricamente: c'è un punto in cui la tangente è **parallela alla corda** che unisce gli estremi del grafico. In termini di moto: se in 2 ore si percorrono 200 km, in almeno un istante la velocità è stata esattamente 100 km/h.

**Dimostrazione.** L'idea è «raddrizzare» la corda: togliendo a $f$ una retta parallela alla corda si ottiene una funzione con valori uguali agli estremi, a cui si applica Rolle.

1. Sia $m = \dfrac{f(b) - f(a)}{b - a}$ la pendenza della corda, e sia

    $$
    g(x) = f(x) - m(x - a).
    $$

    È la differenza fra $f$ e la retta $y = m(x - a)$, che ha la stessa pendenza della corda.

2. **Ipotesi di Rolle.** $g$ è continua su $[a, b]$ e derivabile su $(a, b)$, perché lo sono $f$ e la retta. Agli estremi:

    $$
    g(a) = f(a) - m \cdot 0 = f(a), \qquad g(b) = f(b) - m(b - a) = f(b) - \big(f(b) - f(a)\big) = f(a),
    $$

    dove si è usato $m(b - a) = f(b) - f(a)$, che è la definizione di $m$. Quindi $g(a) = g(b)$.

3. **Applicazione.** Per Rolle esiste $c \in (a, b)$ con $g'(c) = 0$. Poiché $g'(x) = f'(x) - m$, questo vuol dire $f'(c) = m$, che è la tesi.

Rolle è il caso particolare di Lagrange in cui la corda è orizzontale.

---

## 5. Conseguenze: derivata e monotonia

!!! tip "Teorema (derivata nulla)"
    Se $f$ è derivabile su un **intervallo** $I$ e $f'(x) = 0$ per ogni $x \in I$, allora $f$ è costante su $I$.

**Dimostrazione.** Costante vuol dire che due punti qualsiasi hanno lo stesso valore. Presi due punti qualsiasi $x_1 < x_2$ in $I$:

1. l'intervallo $[x_1, x_2]$ è contenuto in $I$ (qui serve che $I$ sia un intervallo), quindi $f$ è continua su $[x_1, x_2]$ e derivabile su $(x_1, x_2)$;
2. per Lagrange esiste $c \in (x_1, x_2)$ con $f(x_2) - f(x_1) = f'(c)(x_2 - x_1)$;
3. per ipotesi $f'(c) = 0$, quindi $f(x_2) - f(x_1) = 0$, cioè $f(x_1) = f(x_2)$.

Poiché $x_1$ e $x_2$ erano qualsiasi, $f$ è costante su $I$.

Di conseguenza, due funzioni con la stessa derivata su un intervallo differiscono per una costante. Questo fatto è la base del calcolo delle [primitive](17-primitive.md).

!!! warning "Attenzione"
    Serve un **intervallo**. La funzione $\operatorname{sgn} x$ su $\mathbb{R}\setminus\{0\}$ ha derivata nulla ovunque ma non è costante: vale $-1$ a sinistra e $1$ a destra.

!!! tip "Teorema (test di monotonia)"
    Sia $f$ derivabile su un intervallo $I$. Allora:

    - $f$ è crescente su $I$ $\iff$ $f'(x) \geq 0$ per ogni $x \in I$;
    - $f$ è decrescente su $I$ $\iff$ $f'(x) \leq 0$ per ogni $x \in I$;
    - se $f'(x) > 0$ per ogni $x \in I$, $f$ è **strettamente** crescente (e analogamente per $<$).

**Dimostrazione (crescente; il caso decrescente è simmetrico).**

($\Leftarrow$) Sia $f' \geq 0$ su $I$. Presi $x_1 < x_2$ in $I$, per Lagrange su $[x_1, x_2]$ esiste $c \in (x_1, x_2)$ con

$$
f(x_2) - f(x_1) = f'(c)\,(x_2 - x_1).
$$

Il secondo fattore è $> 0$ perché $x_1 < x_2$. Se $f'(c) \geq 0$ il prodotto è $\geq 0$, cioè $f(x_1) \leq f(x_2)$: $f$ è crescente. Se $f' > 0$ su tutto $I$, il prodotto è $> 0$ e $f(x_1) < f(x_2)$: $f$ è strettamente crescente.

($\Rightarrow$) Sia $f$ crescente e $x \in I$. Si guarda il segno del rapporto incrementale $\dfrac{f(x + h) - f(x)}{h}$:

- per $h > 0$, $x + h > x$ e quindi $f(x + h) \geq f(x)$: numeratore $\geq 0$, denominatore $> 0$, rapporto $\geq 0$;
- per $h < 0$, $x + h < x$ e quindi $f(x + h) \leq f(x)$: numeratore $\leq 0$, denominatore $< 0$, rapporto $\geq 0$.

Il rapporto è $\geq 0$ in entrambi i casi, quindi il suo limite, $f'(x)$, non può essere negativo: $f'(x) \geq 0$.

!!! warning "Attenzione"
    L'ultimo punto non si inverte: $x^3$ è strettamente crescente su $\mathbb{R}$ ma $f'(0) = 0$. Una funzione può essere strettamente crescente con derivata nulla in punti isolati.

In pratica, studiando il **segno di $f'$** si trovano gli intervalli di monotonia e quindi i massimi e minimi relativi: in un punto stazionario in cui $f'$ passa da $+$ a $-$ c'è un massimo relativo, da $-$ a $+$ un minimo relativo.

### Esempio svolto: un'applicazione di Lagrange

**Testo.** Esiste una funzione derivabile due volte su $\mathbb{R}$ con $f(0) = 2$, $f(3) = 11$, $f'(0) = 2$ e $f''(x) \leq 0$ per ogni $x$?

**Svolgimento.**

1. Per Lagrange su $[0, 3]$ esiste $c \in (0, 3)$ con $f'(c) = \dfrac{11 - 2}{3} = 3$.
2. Da $f'' \leq 0$ segue che $f'$ è decrescente, quindi $f'(c) \leq f'(0) = 2$.
3. Ma $f'(c) = 3 > 2$: contraddizione.

**Risultato.** Una tale funzione non esiste.

---

## 6. La regola di de l'Hôpital

Il teorema di Lagrange ha una versione per due funzioni, da cui segue un metodo per le forme indeterminate.

!!! tip "Teorema di Cauchy"
    Se $f$ e $g$ sono continue su $[a, b]$, derivabili su $(a, b)$ e $g'(x) \neq 0$ per ogni $x \in (a, b)$, allora $g(b) \neq g(a)$ ed esiste $c \in (a, b)$ con

    $$
    \frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)}.
    $$

**Dimostrazione.**

1. **$g(b) \neq g(a)$.** Se fosse $g(a) = g(b)$, la funzione $g$ soddisferebbe le ipotesi di Rolle e $g'$ si annullerebbe in un punto di $(a, b)$, contro l'ipotesi $g' \neq 0$. Quindi $g(b) - g(a) \neq 0$, e il primo membro della tesi ha senso.
2. **Funzione ausiliaria.** Come per Lagrange, si costruisce una funzione con valori uguali agli estremi:

    $$
    h(x) = f(x)\big(g(b) - g(a)\big) - g(x)\big(f(b) - f(a)\big).
    $$

    Le parentesi sono numeri fissi, quindi $h$ è continua su $[a, b]$ e derivabile su $(a, b)$.

3. **Valori agli estremi.** Sviluppando i prodotti:

    $$
    h(a) = f(a)g(b) - f(a)g(a) - g(a)f(b) + g(a)f(a) = f(a)g(b) - g(a)f(b),
    $$

    $$
    h(b) = f(b)g(b) - f(b)g(a) - g(b)f(b) + g(b)f(a) = f(a)g(b) - g(a)f(b).
    $$

    Quindi $h(a) = h(b)$.

4. **Rolle.** Esiste $c \in (a, b)$ con $h'(c) = 0$. Poiché $h'(x) = f'(x)\big(g(b) - g(a)\big) - g'(x)\big(f(b) - f(a)\big)$, questo vuol dire

    $$
    f'(c)\big(g(b) - g(a)\big) = g'(c)\big(f(b) - f(a)\big).
    $$

5. Si divide per $g'(c)\big(g(b) - g(a)\big)$, che è diverso da 0 per l'ipotesi e per il punto 1, e si ottiene la tesi.

Con $g(x) = x$ il teorema di Cauchy diventa il teorema di Lagrange.

!!! tip "Teorema di de l'Hôpital"
    Siano $f$ e $g$ derivabili in un intorno bucato di $c \in \overline{\mathbb{R}}$, con $g'(x) \neq 0$, e supponiamo che $\tfrac{f}{g}$ sia una forma $\tfrac{0}{0}$ oppure $\tfrac{\infty}{\infty}$ per $x \to c$. Se esiste

    $$
    \lim_{x\to c}\frac{f'(x)}{g'(x)} = L \in \overline{\mathbb{R}},
    $$

    allora esiste anche $\lim_{x\to c}\dfrac{f(x)}{g(x)}$ ed è uguale a $L$.

**Dimostrazione (forma $\tfrac{0}{0}$, $c = x_0^+$ con $x_0 \in \mathbb{R}$).** Poniamo $f(x_0) = g(x_0) = 0$: così $f$ e $g$ diventano continue in $x_0$ da destra, e per ogni $x$ abbastanza vicino a $x_0$ (con $x > x_0$) sono continue su $[x_0, x]$ e derivabili su $(x_0, x)$. Per il teorema di Cauchy su $[x_0, x]$ si ha $g(x) \neq g(x_0) = 0$ ed esiste $\xi_x \in (x_0, x)$ con

$$
\frac{f(x)}{g(x)} = \frac{f(x) - f(x_0)}{g(x) - g(x_0)} = \frac{f'(\xi_x)}{g'(\xi_x)}.
$$

Sia $V$ un intorno di $L$. Per ipotesi esiste $\delta > 0$ tale che $\dfrac{f'(t)}{g'(t)} \in V$ per ogni $t \in (x_0, x_0 + \delta)$. Se $x_0 < x < x_0 + \delta$, anche $\xi_x$ sta in $(x_0, x_0 + \delta)$, quindi $\dfrac{f(x)}{g(x)} = \dfrac{f'(\xi_x)}{g'(\xi_x)} \in V$. Per la definizione di limite, $\dfrac{f}{g} \to L$.

Gli altri casi si riconducono a questo:

- per $x \to x_0^-$ il ragionamento è identico su $[x, x_0]$, e per $x \to x_0$ basta unire i due limiti laterali;
- per $x \to +\infty$ si pone $x = \tfrac{1}{t}$ con $t \to 0^+$. Le funzioni $F(t) = f\big(\tfrac{1}{t}\big)$ e $G(t) = g\big(\tfrac{1}{t}\big)$ danno ancora una forma $\tfrac{0}{0}$ e

    $$
    \frac{F'(t)}{G'(t)} = \frac{-\frac{1}{t^2}f'\big(\frac{1}{t}\big)}{-\frac{1}{t^2}g'\big(\frac{1}{t}\big)} = \frac{f'\big(\frac{1}{t}\big)}{g'\big(\frac{1}{t}\big)} \to L,
    $$

    quindi per il caso già dimostrato $\dfrac{f(x)}{g(x)} = \dfrac{F(t)}{G(t)} \to L$. Per $x \to -\infty$ è lo stesso con $t \to 0^-$.

!!! info "Approfondimento: la forma $\tfrac{\infty}{\infty}$"
    Sia $|g(x)| \to +\infty$ per $x \to x_0^+$ e $L$ finito. Fissato $\varepsilon > 0$, per ipotesi esiste $y > x_0$ tale che $\left|\dfrac{f'(t)}{g'(t)} - L\right| < \varepsilon$ per ogni $t \in (x_0, y)$. Per $x \in (x_0, y)$ il teorema di Cauchy su $[x, y]$ dà

    $$
    Q(x) = \frac{f(x) - f(y)}{g(x) - g(y)} = \frac{f'(\xi)}{g'(\xi)}, \quad \xi \in (x, y), \qquad \text{quindi} \quad |Q(x) - L| < \varepsilon.
    $$

    Vale l'identità

    $$
    \frac{f(x)}{g(x)} = \frac{f(y)}{g(x)} + \left(1 - \frac{g(y)}{g(x)}\right) Q(x).
    $$

    Per verificarla: $1 - \frac{g(y)}{g(x)} = \frac{g(x) - g(y)}{g(x)}$, e moltiplicando per $Q(x)$ il fattore $g(x) - g(y)$ si semplifica, lasciando $\frac{f(x) - f(y)}{g(x)}$; aggiungendo $\frac{f(y)}{g(x)}$ resta $\frac{f(x)}{g(x)}$. Sottraendo $L$ a entrambi i membri e scrivendo $Q(x) = \big(Q(x) - L\big) + L$:

    $$
    \frac{f(x)}{g(x)} - L = \frac{f(y)}{g(x)} + \left(1 - \frac{g(y)}{g(x)}\right)\big(Q(x) - L\big) - \frac{g(y)}{g(x)}\,L.
    $$

    Con $y$ fissato e $x \to x_0^+$, si ha $\dfrac{f(y)}{g(x)} \to 0$ e $\dfrac{g(y)}{g(x)} \to 0$, perché i numeratori sono numeri fissi e $|g(x)| \to +\infty$. Quindi, per $x$ abbastanza vicino a $x_0$: $\left|\frac{f(y)}{g(x)}\right| < \varepsilon$, $\ \left|\frac{g(y)}{g(x)}\right|\,|L| < \varepsilon$ e $\left|\frac{g(y)}{g(x)}\right| < 1$, da cui $\left|1 - \frac{g(y)}{g(x)}\right| < 2$. Con la disuguaglianza triangolare,

    $$
    \left|\frac{f(x)}{g(x)} - L\right| \leq \left|\frac{f(y)}{g(x)}\right| + \left|1 - \frac{g(y)}{g(x)}\right|\,|Q(x) - L| + \left|\frac{g(y)}{g(x)}\right|\,|L| < \varepsilon + 2\varepsilon + \varepsilon = 4\varepsilon.
    $$

    Poiché $\varepsilon$ è arbitrario, $\dfrac{f}{g} \to L$. Il caso $L = \pm\infty$ e gli altri valori di $c$ si trattano allo stesso modo. Si noti che non serve sapere che $f$ tende a infinito: basta che lo faccia $g$.

**Esempi.**

- $\displaystyle\lim_{x\to 1}\frac{\ln x - x + 1}{(x - 1)^2}$: forma $\tfrac{0}{0}$. Derivando: $\dfrac{\frac{1}{x} - 1}{2(x - 1)} = \dfrac{1 - x}{2x(x - 1)} = -\dfrac{1}{2x} \to -\dfrac{1}{2}$.
- $\displaystyle\lim_{x\to+\infty}\frac{x^\alpha}{e^{\beta x}}$ con $\alpha, \beta > 0$: scrivendolo come $\left(\dfrac{x}{e^{(\beta/\alpha)x}}\right)^\alpha$ e applicando la regola a $\dfrac{x}{e^{\gamma x}}$, si ottiene $\dfrac{1}{\gamma e^{\gamma x}} \to 0$. Quindi il limite è $0$.
- $\displaystyle\lim_{x\to 0^+} x\ln x$: forma $0\cdot\infty$, che si riscrive $\dfrac{\ln x}{1/x}$ ($\tfrac{\infty}{\infty}$). Derivando: $\dfrac{1/x}{-1/x^2} = -x \to 0$.

!!! warning "Attenzione"
    1. Si applica **solo** alle forme $\tfrac{0}{0}$ e $\tfrac{\infty}{\infty}$: le altre vanno prima riscritte.
    2. Si derivano numeratore e denominatore **separatamente**, non il quoziente.
    3. Se il limite di $\tfrac{f'}{g'}$ **non esiste**, la regola non dice nulla: il limite di $\tfrac{f}{g}$ può esistere lo stesso. Esempio: $\displaystyle\lim_{x\to+\infty}\frac{2x + \sin x}{3x + \cos x}$. Il rapporto delle derivate $\dfrac{2 + \cos x}{3 - \sin x}$ oscilla senza limite, ma raccogliendo $x$: $\dfrac{2 + \frac{\sin x}{x}}{3 + \frac{\cos x}{x}} \to \dfrac{2}{3}$.

---

## Esercizi

1. Trovare massimi e minimi relativi e intervalli di monotonia di $f(x) = x e^{-x}$.

    ??? question "Soluzione"
        $f'(x) = (1 - x)e^{-x}$: positiva per $x < 1$, negativa per $x > 1$. $f$ cresce su $(-\infty, 1]$ e decresce su $[1, +\infty)$; massimo (assoluto) in $x = 1$, $f(1) = \tfrac{1}{e}$. Nessun minimo.

2. Quante soluzioni reali ha $x^3 - 3x + 1 = 0$?

    ??? question "Soluzione"
        $f(x) = x^3 - 3x + 1$: $f' = 3(x^2 - 1)$. $f$ cresce su $(-\infty, -1]$, decresce su $[-1, 1]$, cresce su $[1, +\infty)$. $f(-1) = 3 > 0$, $f(1) = -1 < 0$, e $f \to \mp\infty$ per $x \to \mp\infty$. Su ciascuno dei tre intervalli di monotonia $f$ cambia segno una volta: tre soluzioni.

3. Dimostrare che $\ln(1 + x) \leq x$ per ogni $x > -1$.

    ??? question "Soluzione"
        $g(x) = x - \ln(1 + x)$: $g'(x) = 1 - \tfrac{1}{1 + x} = \tfrac{x}{1 + x}$, negativa su $(-1, 0)$, positiva su $(0, +\infty)$. Minimo assoluto in $0$, dove $g(0) = 0$. Quindi $g \geq 0$.

4. Dimostrare che $\arctan x + \arctan\dfrac{1}{x} = \dfrac{\pi}{2}$ per ogni $x > 0$. Che cosa succede per $x < 0$?

    ??? question "Soluzione"
        $h(x) = \arctan x + \arctan\tfrac{1}{x}$: $h'(x) = \dfrac{1}{1 + x^2} + \dfrac{1}{1 + 1/x^2}\cdot\left(-\dfrac{1}{x^2}\right) = 0$. Sull'intervallo $(0, +\infty)$ $h$ è costante, $h(1) = \tfrac{\pi}{4} + \tfrac{\pi}{4} = \tfrac{\pi}{2}$. Su $(-\infty, 0)$ è costante anch'essa, ma vale $h(-1) = -\tfrac{\pi}{2}$: il dominio non è un intervallo.

5. Verificare che $f(x) = \begin{cases} x^2 - 2x & x \leq 2 \\ 2x - 4 - (x - 2)^2 & x > 2 \end{cases}$ soddisfa le ipotesi di Rolle su $[0, 4]$ e trovare i punti $c$.

    ??? question "Soluzione"
        Continuità in 2: entrambi i tratti valgono $0$. Derivate: $2x - 2 \to 2$ a sinistra, $2 - 2(x - 2) \to 2$ a destra: derivabile. $f(0) = 0$, $f(4) = 4 - 4 = 0$. $f' = 0$: nel primo tratto $x = 1$; nel secondo $2 - 2(x - 2) = 0$, $x = 3$. I punti sono $c = 1$ e $c = 3$.

6. Calcolare con de l'Hôpital: $\displaystyle\lim_{x\to 0}\frac{x - \sin x}{x^3}$, $\ \displaystyle\lim_{x\to 0}\frac{e^x - 1 - x}{x^2}$, $\ \displaystyle\lim_{x\to+\infty} x^3e^{-x}$.

    ??? question "Soluzione"
        Primo: $\dfrac{1 - \cos x}{3x^2} \to \dfrac{1}{6}$. Secondo: $\dfrac{e^x - 1}{2x} \to \dfrac{1}{2}$. Terzo: $\dfrac{x^3}{e^x}$, tre applicazioni danno $\dfrac{6}{e^x} \to 0$.

7. Dimostrare che, se $f'(x) = f(x)$ per ogni $x \in \mathbb{R}$, allora $f(x) = c\,e^x$.

    ??? question "Soluzione"
        $g(x) = f(x)e^{-x}$ ha $g' = (f' - f)e^{-x} = 0$ su $\mathbb{R}$, quindi $g = c$ costante e $f = c e^x$.

---

!!! note "Vedi anche"
    [Convessità e flessi](15-convessita.md) — che cosa dice la derivata seconda.
