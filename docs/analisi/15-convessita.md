# Convessità e flessi

La derivata prima dice se una funzione sale o scende; la derivata seconda dice **come** sale o scende: se il grafico curva verso l'alto (convessità) o verso il basso (concavità). I punti in cui la curvatura cambia verso sono i flessi. Con monotonia e convessità si ha tutto il necessario per disegnare il grafico qualitativo di una funzione.

!!! note "Prerequisiti"
    [La derivata](13-derivata.md) · [Teoremi del calcolo differenziale](14-teoremi-del-calcolo-differenziale.md)

---

## 1. Funzioni convesse e concave

<figure>
<svg viewBox="0 0 420 220" width="420" role="img" aria-label="Grafico di logaritmo di 1 più x al quadrato con i due flessi" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="163.3" x2="402.0" y2="163.3" stroke-width="1"/>
    <line x1="210.0" y1="198.0" x2="210.0" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 396.0 159.3 L 402.0 163.3 L 396.0 167.3"/>
    <path stroke-width="1" d="M 206.0 24.0 L 210.0 18.0 L 214.0 24.0"/>
    <path stroke-width="2.2" d="M 30.0 33.3 L 31.8 34.2 L 33.6 35.0 L 35.4 35.9 L 37.2 36.7 L 39.0 37.6 L 40.8 38.5 L 42.6 39.4 L 44.4 40.3 L 46.2 41.2 L 48.0 42.1 L 49.8 43.1 L 51.6 44.0 L 53.4 44.9 L 55.2 45.9 L 57.0 46.9 L 58.8 47.8 L 60.6 48.8 L 62.4 49.8 L 64.2 50.8 L 66.0 51.8 L 67.8 52.9 L 69.6 53.9 L 71.4 54.9 L 73.2 56.0 L 75.0 57.1 L 76.8 58.2 L 78.6 59.3 L 80.4 60.4 L 82.2 61.5 L 84.0 62.6 L 85.8 63.8 L 87.6 64.9 L 89.4 66.1 L 91.2 67.3 L 93.0 68.5 L 94.8 69.7 L 96.6 70.9 L 98.4 72.1 L 100.2 73.4 L 102.0 74.7 L 103.8 76.0 L 105.6 77.3 L 107.4 78.6 L 109.2 79.9 L 111.0 81.3 L 112.8 82.6 L 114.6 84.0 L 116.4 85.4 L 118.2 86.9 L 120.0 88.3 L 121.8 89.8 L 123.6 91.2 L 125.4 92.7 L 127.2 94.2 L 129.0 95.8 L 130.8 97.3 L 132.6 98.9 L 134.4 100.5 L 136.2 102.1 L 138.0 103.7 L 139.8 105.4 L 141.6 107.1 L 143.4 108.7 L 145.2 110.5 L 147.0 112.2 L 148.8 113.9 L 150.6 115.7 L 152.4 117.5 L 154.2 119.3 L 156.0 121.1 L 157.8 122.9 L 159.6 124.7 L 161.4 126.6 L 163.2 128.4 L 165.0 130.3 L 166.8 132.2 L 168.6 134.0 L 170.4 135.9 L 172.2 137.8 L 174.0 139.6 L 175.8 141.4 L 177.6 143.2 L 179.4 145.0 L 181.2 146.8 L 183.0 148.5 L 184.8 150.1 L 186.6 151.7 L 188.4 153.3 L 190.2 154.7 L 192.0 156.1 L 193.8 157.4 L 195.6 158.6 L 197.4 159.6 L 199.2 160.6 L 201.0 161.4 L 202.8 162.1 L 204.6 162.6 L 206.4 163.0 L 208.2 163.3 L 210.0 163.3 L 211.8 163.3 L 213.6 163.0 L 215.4 162.6 L 217.2 162.1 L 219.0 161.4 L 220.8 160.6 L 222.6 159.6 L 224.4 158.6 L 226.2 157.4 L 228.0 156.1 L 229.8 154.7 L 231.6 153.3 L 233.4 151.7 L 235.2 150.1 L 237.0 148.5 L 238.8 146.8 L 240.6 145.0 L 242.4 143.2 L 244.2 141.4 L 246.0 139.6 L 247.8 137.8 L 249.6 135.9 L 251.4 134.0 L 253.2 132.2 L 255.0 130.3 L 256.8 128.4 L 258.6 126.6 L 260.4 124.7 L 262.2 122.9 L 264.0 121.1 L 265.8 119.3 L 267.6 117.5 L 269.4 115.7 L 271.2 113.9 L 273.0 112.2 L 274.8 110.5 L 276.6 108.7 L 278.4 107.1 L 280.2 105.4 L 282.0 103.7 L 283.8 102.1 L 285.6 100.5 L 287.4 98.9 L 289.2 97.3 L 291.0 95.8 L 292.8 94.2 L 294.6 92.7 L 296.4 91.2 L 298.2 89.8 L 300.0 88.3 L 301.8 86.9 L 303.6 85.4 L 305.4 84.0 L 307.2 82.6 L 309.0 81.3 L 310.8 79.9 L 312.6 78.6 L 314.4 77.3 L 316.2 76.0 L 318.0 74.7 L 319.8 73.4 L 321.6 72.1 L 323.4 70.9 L 325.2 69.7 L 327.0 68.5 L 328.8 67.3 L 330.6 66.1 L 332.4 64.9 L 334.2 63.8 L 336.0 62.6 L 337.8 61.5 L 339.6 60.4 L 341.4 59.3 L 343.2 58.2 L 345.0 57.1 L 346.8 56.0 L 348.6 54.9 L 350.4 53.9 L 352.2 52.9 L 354.0 51.8 L 355.8 50.8 L 357.6 49.8 L 359.4 48.8 L 361.2 47.8 L 363.0 46.9 L 364.8 45.9 L 366.6 44.9 L 368.4 44.0 L 370.2 43.1 L 372.0 42.1 L 373.8 41.2 L 375.6 40.3 L 377.4 39.4 L 379.2 38.5 L 381.0 37.6 L 382.8 36.7 L 384.6 35.9 L 386.4 35.0 L 388.2 34.2 L 390.0 33.3"/>
    <circle cx="167.1" cy="132.5" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <path stroke-width="1.2" stroke-dasharray="6 4" d="M 115.7 79.2 L 116.2 79.7 L 116.7 80.3 L 117.3 80.8 L 117.8 81.3 L 118.3 81.9 L 118.8 82.4 L 119.3 82.9 L 119.8 83.5 L 120.3 84.0 L 120.9 84.5 L 121.4 85.1 L 121.9 85.6 L 122.4 86.1 L 122.9 86.7 L 123.4 87.2 L 123.9 87.7 L 124.5 88.3 L 125.0 88.8 L 125.5 89.3 L 126.0 89.9 L 126.5 90.4 L 127.0 90.9 L 127.5 91.5 L 128.1 92.0 L 128.6 92.5 L 129.1 93.1 L 129.6 93.6 L 130.1 94.1 L 130.6 94.7 L 131.1 95.2 L 131.7 95.7 L 132.2 96.3 L 132.7 96.8 L 133.2 97.3 L 133.7 97.9 L 134.2 98.4 L 134.7 98.9 L 135.3 99.5 L 135.8 100.0 L 136.3 100.5 L 136.8 101.1 L 137.3 101.6 L 137.8 102.1 L 138.3 102.7 L 138.9 103.2 L 139.4 103.7 L 139.9 104.3 L 140.4 104.8 L 140.9 105.3 L 141.4 105.9 L 141.9 106.4 L 142.5 106.9 L 143.0 107.5 L 143.5 108.0 L 144.0 108.5 L 144.5 109.1 L 145.0 109.6 L 145.5 110.1 L 146.1 110.7 L 146.6 111.2 L 147.1 111.7 L 147.6 112.3 L 148.1 112.8 L 148.6 113.3 L 149.1 113.9 L 149.7 114.4 L 150.2 114.9 L 150.7 115.5 L 151.2 116.0 L 151.7 116.5 L 152.2 117.1 L 152.7 117.6 L 153.3 118.1 L 153.8 118.7 L 154.3 119.2 L 154.8 119.7 L 155.3 120.3 L 155.8 120.8 L 156.3 121.3 L 156.9 121.9 L 157.4 122.4 L 157.9 122.9 L 158.4 123.5 L 158.9 124.0 L 159.4 124.5 L 159.9 125.1 L 160.5 125.6 L 161.0 126.1 L 161.5 126.7 L 162.0 127.2 L 162.5 127.7 L 163.0 128.3 L 163.5 128.8 L 164.1 129.3 L 164.6 129.9 L 165.1 130.4 L 165.6 130.9 L 166.1 131.5 L 166.6 132.0 L 167.1 132.5 L 167.7 133.1 L 168.2 133.6 L 168.7 134.1 L 169.2 134.7 L 169.7 135.2 L 170.2 135.7 L 170.7 136.3 L 171.3 136.8 L 171.8 137.3 L 172.3 137.9 L 172.8 138.4 L 173.3 138.9 L 173.8 139.5 L 174.3 140.0 L 174.9 140.5 L 175.4 141.1 L 175.9 141.6 L 176.4 142.1 L 176.9 142.7 L 177.4 143.2 L 177.9 143.7 L 178.5 144.3 L 179.0 144.8 L 179.5 145.3 L 180.0 145.9 L 180.5 146.4 L 181.0 146.9 L 181.5 147.5 L 182.1 148.0 L 182.6 148.5 L 183.1 149.1 L 183.6 149.6 L 184.1 150.1 L 184.6 150.7 L 185.1 151.2 L 185.7 151.7 L 186.2 152.3 L 186.7 152.8 L 187.2 153.3 L 187.7 153.9 L 188.2 154.4 L 188.7 154.9 L 189.3 155.5 L 189.8 156.0 L 190.3 156.5 L 190.8 157.1 L 191.3 157.6 L 191.8 158.1 L 192.3 158.7 L 192.9 159.2 L 193.4 159.7 L 193.9 160.3 L 194.4 160.8 L 194.9 161.3 L 195.4 161.9 L 195.9 162.4 L 196.5 162.9 L 197.0 163.5 L 197.5 164.0 L 198.0 164.5 L 198.5 165.1 L 199.0 165.6 L 199.5 166.1 L 200.1 166.7 L 200.6 167.2 L 201.1 167.7 L 201.6 168.3 L 202.1 168.8 L 202.6 169.3 L 203.1 169.9 L 203.7 170.4 L 204.2 170.9 L 204.7 171.5 L 205.2 172.0 L 205.7 172.5 L 206.2 173.1 L 206.7 173.6 L 207.3 174.1 L 207.8 174.7 L 208.3 175.2 L 208.8 175.7 L 209.3 176.3 L 209.8 176.8 L 210.3 177.3 L 210.9 177.9 L 211.4 178.4 L 211.9 178.9 L 212.4 179.5 L 212.9 180.0 L 213.4 180.5 L 213.9 181.1 L 214.5 181.6 L 215.0 182.1 L 215.5 182.7 L 216.0 183.2 L 216.5 183.7 L 217.0 184.3 L 217.5 184.8 L 218.1 185.3 L 218.6 185.9"/>
    <line x1="167.1" y1="163.3" x2="167.1" y2="132.5" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="167.1" y1="160.3" x2="167.1" y2="166.3" stroke-width="1"/>
    <circle cx="252.9" cy="132.5" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <path stroke-width="1.2" stroke-dasharray="6 4" d="M 201.4 185.9 L 201.9 185.3 L 202.5 184.8 L 203.0 184.3 L 203.5 183.7 L 204.0 183.2 L 204.5 182.7 L 205.0 182.1 L 205.5 181.6 L 206.1 181.1 L 206.6 180.5 L 207.1 180.0 L 207.6 179.5 L 208.1 178.9 L 208.6 178.4 L 209.1 177.9 L 209.7 177.3 L 210.2 176.8 L 210.7 176.3 L 211.2 175.7 L 211.7 175.2 L 212.2 174.7 L 212.7 174.1 L 213.3 173.6 L 213.8 173.1 L 214.3 172.5 L 214.8 172.0 L 215.3 171.5 L 215.8 170.9 L 216.3 170.4 L 216.9 169.9 L 217.4 169.3 L 217.9 168.8 L 218.4 168.3 L 218.9 167.7 L 219.4 167.2 L 219.9 166.7 L 220.5 166.1 L 221.0 165.6 L 221.5 165.1 L 222.0 164.5 L 222.5 164.0 L 223.0 163.5 L 223.5 162.9 L 224.1 162.4 L 224.6 161.9 L 225.1 161.3 L 225.6 160.8 L 226.1 160.3 L 226.6 159.7 L 227.1 159.2 L 227.7 158.7 L 228.2 158.1 L 228.7 157.6 L 229.2 157.1 L 229.7 156.5 L 230.2 156.0 L 230.7 155.5 L 231.3 154.9 L 231.8 154.4 L 232.3 153.9 L 232.8 153.3 L 233.3 152.8 L 233.8 152.3 L 234.3 151.7 L 234.9 151.2 L 235.4 150.7 L 235.9 150.1 L 236.4 149.6 L 236.9 149.1 L 237.4 148.5 L 237.9 148.0 L 238.5 147.5 L 239.0 146.9 L 239.5 146.4 L 240.0 145.9 L 240.5 145.3 L 241.0 144.8 L 241.5 144.3 L 242.1 143.7 L 242.6 143.2 L 243.1 142.7 L 243.6 142.1 L 244.1 141.6 L 244.6 141.1 L 245.1 140.5 L 245.7 140.0 L 246.2 139.5 L 246.7 138.9 L 247.2 138.4 L 247.7 137.9 L 248.2 137.3 L 248.7 136.8 L 249.3 136.3 L 249.8 135.7 L 250.3 135.2 L 250.8 134.7 L 251.3 134.1 L 251.8 133.6 L 252.3 133.1 L 252.9 132.5 L 253.4 132.0 L 253.9 131.5 L 254.4 130.9 L 254.9 130.4 L 255.4 129.9 L 255.9 129.3 L 256.5 128.8 L 257.0 128.3 L 257.5 127.7 L 258.0 127.2 L 258.5 126.7 L 259.0 126.1 L 259.5 125.6 L 260.1 125.1 L 260.6 124.5 L 261.1 124.0 L 261.6 123.5 L 262.1 122.9 L 262.6 122.4 L 263.1 121.9 L 263.7 121.3 L 264.2 120.8 L 264.7 120.3 L 265.2 119.7 L 265.7 119.2 L 266.2 118.7 L 266.7 118.1 L 267.3 117.6 L 267.8 117.1 L 268.3 116.5 L 268.8 116.0 L 269.3 115.5 L 269.8 114.9 L 270.3 114.4 L 270.9 113.9 L 271.4 113.3 L 271.9 112.8 L 272.4 112.3 L 272.9 111.7 L 273.4 111.2 L 273.9 110.7 L 274.5 110.1 L 275.0 109.6 L 275.5 109.1 L 276.0 108.5 L 276.5 108.0 L 277.0 107.5 L 277.5 106.9 L 278.1 106.4 L 278.6 105.9 L 279.1 105.3 L 279.6 104.8 L 280.1 104.3 L 280.6 103.7 L 281.1 103.2 L 281.7 102.7 L 282.2 102.1 L 282.7 101.6 L 283.2 101.1 L 283.7 100.5 L 284.2 100.0 L 284.7 99.5 L 285.3 98.9 L 285.8 98.4 L 286.3 97.9 L 286.8 97.3 L 287.3 96.8 L 287.8 96.3 L 288.3 95.7 L 288.9 95.2 L 289.4 94.7 L 289.9 94.1 L 290.4 93.6 L 290.9 93.1 L 291.4 92.5 L 291.9 92.0 L 292.5 91.5 L 293.0 90.9 L 293.5 90.4 L 294.0 89.9 L 294.5 89.3 L 295.0 88.8 L 295.5 88.3 L 296.1 87.7 L 296.6 87.2 L 297.1 86.7 L 297.6 86.1 L 298.1 85.6 L 298.6 85.1 L 299.1 84.5 L 299.7 84.0 L 300.2 83.5 L 300.7 82.9 L 301.2 82.4 L 301.7 81.9 L 302.2 81.3 L 302.7 80.8 L 303.3 80.3 L 303.8 79.7 L 304.3 79.2"/>
    <line x1="252.9" y1="163.3" x2="252.9" y2="132.5" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="252.9" y1="160.3" x2="252.9" y2="166.3" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="394.0" y="179.3">x</text>
    <text x="216.0" y="22.0">y</text>
    <text x="167.1" y="179.3" text-anchor="middle">−1</text>
    <text x="252.9" y="179.3" text-anchor="middle">1</text>
    <text x="215.0" y="118.0" text-anchor="start" font-size="11">convessa</text>
    <text x="347.1" y="110.0" text-anchor="middle" font-size="11">concava</text>
    <text x="72.9" y="110.0" text-anchor="middle" font-size="11">concava</text>
  </g>
</svg>
<figcaption>y = ln(1 + x²): convessa su [−1, 1], concava fuori. Nei flessi x = ±1 la tangente (tratteggio) attraversa il grafico.</figcaption>
</figure>

!!! tip "Da ricordare"
    Sia $f$ derivabile su un intervallo $I$.

    - $f$ è **convessa** su $I$ se il grafico sta **sopra** ogni sua retta tangente:

        $$
        f(x) \geq f(x_0) + f'(x_0)(x - x_0) \qquad \text{per ogni } x, x_0 \in I.
        $$

    - È **strettamente convessa** se la disuguaglianza è stretta per $x \neq x_0$.
    - $f$ è **concava** (strettamente concava) se vale la disuguaglianza opposta, cioè se $-f$ è convessa.

    Si dice anche che $f$ è convessa **in un punto** $x_0$ se la disuguaglianza vale per gli $x$ di un intorno di $x_0$.

Basta quindi studiare la convessità: la concavità è la stessa cosa per $-f$. Esempi: $x^2$, $e^x$, $|x|$ sono convesse su $\mathbb{R}$; $\ln x$ e $\sqrt{x}$ sono concave su $(0, +\infty)$. Una retta è sia convessa sia concava, ma non strettamente: coincide con la propria tangente.

!!! info "Approfondimento"
    Esiste una definizione equivalente che non richiede la derivabilità: $f$ è convessa su $I$ se per ogni $x_1, x_2 \in I$ il segmento (la **corda**) che unisce $(x_1, f(x_1))$ e $(x_2, f(x_2))$ sta sopra il grafico. Con questa definizione $|x|$ è convessa anche se non è derivabile in $0$.

---

## 2. Convessità e derivate

!!! tip "Teorema"
    Sia $f$ derivabile su un intervallo $I$. Allora:

    1. $f$ è convessa su $I$ $\iff$ $f'$ è crescente su $I$;
    2. se $f'$ è strettamente crescente, $f$ è strettamente convessa.

**Dimostrazione di $(\Rightarrow)$ nel punto 1.** Sia $f$ convessa e siano $x_1 < x_2$ in $I$. Bisogna mostrare che $f'(x_1) \leq f'(x_2)$. Si usa la definizione due volte, scambiando i ruoli dei due punti.

1. **Tangente in $x_1$, calcolata in $x_2$** (definizione con $x_0 = x_1$ e $x = x_2$):

    $$
    f(x_2) \geq f(x_1) + f'(x_1)(x_2 - x_1).
    $$

    Portando $f(x_1)$ a sinistra e dividendo per $x_2 - x_1 > 0$ (il verso resta):

    $$
    \frac{f(x_2) - f(x_1)}{x_2 - x_1} \geq f'(x_1).
    $$

2. **Tangente in $x_2$, calcolata in $x_1$** (definizione con $x_0 = x_2$ e $x = x_1$):

    $$
    f(x_1) \geq f(x_2) + f'(x_2)(x_1 - x_2).
    $$

    Portando $f(x_2)$ a sinistra si ha $f(x_1) - f(x_2) \geq -f'(x_2)(x_2 - x_1)$; cambiando segno (il verso si rovescia), $f(x_2) - f(x_1) \leq f'(x_2)(x_2 - x_1)$; dividendo per $x_2 - x_1 > 0$:

    $$
    \frac{f(x_2) - f(x_1)}{x_2 - x_1} \leq f'(x_2).
    $$

3. **Si uniscono le due.** La pendenza della corda sta fra le pendenze delle due tangenti:

    $$
    f'(x_1) \leq \frac{f(x_2) - f(x_1)}{x_2 - x_1} \leq f'(x_2).
    $$

    In particolare $f'(x_1) \leq f'(x_2)$: $f'$ è crescente.

**Dimostrazione di $(\Leftarrow)$ nel punto 1.** Sia $f'$ crescente. Fissati $x_0, x \in I$, bisogna mostrare $f(x) \geq f(x_0) + f'(x_0)(x - x_0)$, cioè

$$
f(x) - f(x_0) \geq f'(x_0)(x - x_0).
$$

Se $x = x_0$ i due membri sono 0. Altrimenti, per Lagrange sull'intervallo di estremi $x_0$ e $x$, esiste $c$ strettamente compreso fra $x_0$ e $x$ con $f(x) - f(x_0) = f'(c)(x - x_0)$. Basta quindi mostrare che $f'(c)(x - x_0) \geq f'(x_0)(x - x_0)$. Si separano due casi.

- **$x > x_0$.** Allora $c > x_0$ e, poiché $f'$ è crescente, $f'(c) \geq f'(x_0)$. Moltiplicando per $x - x_0 > 0$ il verso resta: $f'(c)(x - x_0) \geq f'(x_0)(x - x_0)$.
- **$x < x_0$.** Allora $c < x_0$ e $f'(c) \leq f'(x_0)$. Moltiplicando per $x - x_0 < 0$ il verso si rovescia: $f'(c)(x - x_0) \geq f'(x_0)(x - x_0)$.

In entrambi i casi vale la disuguaglianza della tangente.

**Dimostrazione del punto 2.** È lo stesso ragionamento: se $f'$ è strettamente crescente, nei due casi si ha $f'(c) > f'(x_0)$ oppure $f'(c) < f'(x_0)$, e le disuguaglianze diventano strette per $x \neq x_0$.

Unendo il teorema con il [test di monotonia](14-teoremi-del-calcolo-differenziale.md#5-conseguenze-derivata-e-monotonia) applicato a $f'$:

!!! tip "Da ricordare"
    Se $f$ è derivabile due volte su un intervallo $I$:

    - $f''(x) \geq 0$ su $I$ $\iff$ $f$ convessa su $I$;
    - $f''(x) > 0$ su $I$ $\Rightarrow$ $f$ strettamente convessa su $I$;
    - lo stesso con $\leq$ e $<$ per la concavità.

!!! warning "Attenzione"
    La seconda implicazione non si inverte: $f(x) = x^4$ è strettamente convessa su $\mathbb{R}$, ma $f''(0) = 0$.

---

## 3. Punti di flesso

!!! tip "Da ricordare"
    $x_0$ è un **punto di flesso** di $f$ se $f$ è continua in $x_0$, ha tangente (anche verticale) in $x_0$, e in $x_0$ la funzione **cambia concavità**: convessa da una parte e concava dall'altra.

Nei flessi la tangente **attraversa** il grafico. Si distinguono:

- **flesso ascendente**: $f$ sta sotto la tangente a sinistra e sopra a destra (il grafico «sale» attraversando la tangente);
- **flesso discendente**: il contrario;
- **flesso a tangente orizzontale**: se inoltre $f'(x_0) = 0$ (per esempio $x^3$ in $0$);
- **flesso a tangente verticale**: se $f$ non è derivabile e la tangente è verticale (per esempio $\sqrt[3]{x}$ in $0$).

!!! tip "Corollario"
    1. Se $x_0$ è un flesso e $f''(x_0)$ esiste, allora $f''(x_0) = 0$.
    2. Se $f''(x_0) = 0$ e $f''$ **cambia segno** in $x_0$, allora $x_0$ è un flesso. Se $f''$ non cambia segno, non è un flesso.

!!! warning "Attenzione"
    $f''(x_0) = 0$ non basta: $x^4$ ha $f''(0) = 0$ ma in $0$ ha un minimo, non un flesso, perché $f'' = 12x^2$ non cambia segno. Viceversa un flesso può esserci anche dove $f''$ non esiste.

**Esempio.** $f(x) = \sqrt[3]{(x - 1)^5} = (x - 1)^{5/3}$.

$$
f'(x) = \tfrac{5}{3}(x - 1)^{2/3}, \qquad f''(x) = \tfrac{10}{9}(x - 1)^{-1/3} \quad (x \neq 1).
$$

$f''$ non esiste in $1$, ma è negativa per $x < 1$ e positiva per $x > 1$: c'è un cambio di concavità. Poiché $f'(1) = 0$, in $x = 1$ c'è un **flesso ascendente a tangente orizzontale**.

---

## 4. Lo studio di funzione

Monotonia e convessità permettono di tracciare il grafico qualitativo di una funzione. Uno schema di lavoro:

1. **dominio**, eventuali simmetrie (pari, dispari) e periodicità;
2. intersezioni con gli assi e **segno** di $f$;
3. **limiti** agli estremi del dominio e **asintoti** (verticali, orizzontali, obliqui);
4. **derivata prima**: punti di non derivabilità, segno di $f'$, intervalli di monotonia, massimi e minimi;
5. **derivata seconda**: segno di $f''$, intervalli di convessità e concavità, flessi;
6. grafico.

Per gli asintoti obliqui: la retta $y = mx + q$ è asintoto per $x \to +\infty$ se $m = \lim \dfrac{f(x)}{x}$ e $q = \lim\big(f(x) - mx\big)$ esistono finiti. Se $m = 0$ la retta è $y = q$, cioè un asintoto orizzontale: si parla di asintoto obliquo quando $m \neq 0$.

### Esempio svolto

**Testo.** Studiare $f(x) = \ln(1 + x^2)$.

**Svolgimento.**

1. Dominio $\mathbb{R}$ ($1 + x^2 > 0$ sempre); $f$ è pari.
2. $f(x) \geq 0$, con $f = 0$ solo in $x = 0$.
3. $f \to +\infty$ per $x \to \pm\infty$; nessun asintoto orizzontale. Asintoto obliquo? $\tfrac{f(x)}{x} \to 0$ ma $f(x) - 0\cdot x \to +\infty$: no.
4. $f'(x) = \dfrac{2x}{1 + x^2}$: negativa per $x < 0$, positiva per $x > 0$. Minimo assoluto in $0$, $f(0) = 0$.
5. $f''(x) = \dfrac{2(1 + x^2) - 2x\cdot 2x}{(1 + x^2)^2} = \dfrac{2(1 - x^2)}{(1 + x^2)^2}$: positiva per $|x| < 1$, negativa per $|x| > 1$.

**Risultato.** $f$ è convessa su $[-1, 1]$ e concava su $(-\infty, -1]$ e su $[1, +\infty)$; i punti $x = \pm 1$, con $f(\pm 1) = \ln 2$, sono flessi (il grafico è nella figura all'inizio del capitolo).

---

## Esercizi

1. Studiare la convessità di $f(x) = x^3 - 6x^2 + 5$ e trovarne i flessi.

    ??? question "Soluzione"
        $f'' = 6x - 12$: negativa per $x < 2$, positiva per $x > 2$. Concava su $(-\infty, 2]$, convessa su $[2, +\infty)$, flesso in $x = 2$ con $f(2) = 8 - 24 + 5 = -11$. Poiché $f'(2) = 12 - 24 = -12 \neq 0$, è un flesso a tangente obliqua.

2. Studiare la convessità di $f(x) = e^{-x^2}$.

    ??? question "Soluzione"
        $f' = -2xe^{-x^2}$, $f'' = (4x^2 - 2)e^{-x^2}$. Convessa per $|x| \geq \tfrac{1}{\sqrt{2}}$, concava su $\left[-\tfrac{1}{\sqrt{2}}, \tfrac{1}{\sqrt{2}}\right]$; flessi in $x = \pm\tfrac{1}{\sqrt{2}}$.

3. $f(x) = x^4 - 4x^3$: trovare i punti con $f'' = 0$ e dire quali sono flessi.

    ??? question "Soluzione"
        $f'' = 12x^2 - 24x = 12x(x - 2)$: si annulla in $0$ e $2$ e cambia segno in entrambi. Sono flessi tutti e due. In $0$ anche $f'(0) = 0$: flesso a tangente orizzontale (discendente, perché $f' = 4x^2(x - 3) \leq 0$ vicino a 0).

4. Dimostrare con la convessità che $e^x \geq 1 + x$ per ogni $x$.

    ??? question "Soluzione"
        $e^x$ è convessa ($f'' = e^x > 0$), quindi sta sopra ogni tangente; la tangente in $0$ è $y = 1 + x$.

5. Trovare gli asintoti di $f(x) = \dfrac{x^2 + 1}{x - 1}$.

    ??? question "Soluzione"
        Verticale $x = 1$ ($f \to \pm\infty$). Obliquo: $m = \lim\dfrac{x^2 + 1}{x^2 - x} = 1$; $q = \lim\left(\dfrac{x^2 + 1}{x - 1} - x\right) = \lim\dfrac{x + 1}{x - 1} = 1$. Asintoto $y = x + 1$ per $x \to \pm\infty$.

6. Studiare $f(x) = x e^{1/x}$ limitatamente a dominio, limiti e asintoti.

    ??? question "Soluzione"
        Dominio $x \neq 0$. Per $x \to 0^+$: con $t = \tfrac{1}{x} \to +\infty$, $f = \tfrac{e^t}{t} \to +\infty$ (asintoto verticale da destra). Per $x \to 0^-$: $e^{1/x} \to 0$ e $f \to 0$. Per $x \to \pm\infty$: $m = \lim e^{1/x} = 1$, $q = \lim x(e^{1/x} - 1) = \lim\dfrac{e^{1/x} - 1}{1/x} = 1$. Asintoto obliquo $y = x + 1$.

---

!!! note "Vedi anche"
    [Formula di Taylor](16-formula-di-taylor.md) — un criterio con le derivate successive per classificare i punti stazionari e i flessi.
