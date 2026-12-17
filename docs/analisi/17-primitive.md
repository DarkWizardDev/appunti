# Primitive e metodi di integrazione

Derivare è un'operazione meccanica; il problema inverso, trovare una funzione di cui si conosce la derivata, è più difficile e a volte senza soluzione elementare. Le funzioni che risolvono questo problema si chiamano primitive. Il capitolo dà la definizione, la tabella delle primitive immediate e i due metodi generali: per parti e per sostituzione.

!!! note "Prerequisiti"
    [La derivata](13-derivata.md) · [Teoremi del calcolo differenziale](14-teoremi-del-calcolo-differenziale.md)

---

## 1. Definizione

!!! tip "Da ricordare"
    Sia $f$ definita su un intervallo $I$. Una funzione $F$ derivabile su $I$ è una **primitiva** di $f$ su $I$ se

    $$
    F'(x) = f(x) \qquad \text{per ogni } x \in I.
    $$

Esempi:

- $F(x) = \dfrac{x^3}{3}$ è una primitiva di $f(x) = x^2$ su $\mathbb{R}$;
- anche $\dfrac{x^3}{3} + 18$ lo è: le costanti hanno derivata nulla;
- $F(x) = \ln x$ è una primitiva di $\dfrac{1}{x}$ su $(0, +\infty)$; su $(-\infty, 0)$ una primitiva è $\ln(-x)$, perché $D\ln(-x) = \dfrac{-1}{-x} = \dfrac{1}{x}$. Entrambe si scrivono $\ln|x|$.

<figure>
<svg viewBox="0 0 380 260" width="380" role="img" aria-label="Tre primitive della stessa funzione, traslate verticalmente, con tangenti parallele nello stesso punto" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="139.7" x2="362.0" y2="139.7" stroke-width="1"/>
    <line x1="184.1" y1="238.0" x2="184.1" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 356.0 135.7 L 362.0 139.7 L 356.0 143.7"/>
    <path stroke-width="1" d="M 180.1 24.0 L 184.1 18.0 L 188.1 24.0"/>
    <path stroke-width="2.2" stroke-dasharray="7 4" d="M 41.9 243.2 L 43.3 239.4 L 44.8 235.7 L 46.3 232.1 L 47.8 228.6 L 49.3 225.2 L 50.7 221.8 L 52.2 218.6 L 53.7 215.5 L 55.2 212.4 L 56.7 209.4 L 58.1 206.6 L 59.6 203.8 L 61.1 201.1 L 62.6 198.4 L 64.1 195.9 L 65.6 193.4 L 67.0 191.1 L 68.5 188.8 L 70.0 186.5 L 71.5 184.4 L 73.0 182.3 L 74.4 180.3 L 75.9 178.4 L 77.4 176.6 L 78.9 174.8 L 80.4 173.1 L 81.9 171.5 L 83.3 169.9 L 84.8 168.4 L 86.3 167.0 L 87.8 165.7 L 89.3 164.4 L 90.7 163.1 L 92.2 162.0 L 93.7 160.9 L 95.2 159.8 L 96.7 158.9 L 98.1 157.9 L 99.6 157.1 L 101.1 156.3 L 102.6 155.5 L 104.1 154.8 L 105.6 154.2 L 107.0 153.6 L 108.5 153.1 L 110.0 152.6 L 111.5 152.2 L 113.0 151.8 L 114.4 151.5 L 115.9 151.2 L 117.4 151.0 L 118.9 150.8 L 120.4 150.6 L 121.9 150.5 L 123.3 150.5 L 124.8 150.4 L 126.3 150.5 L 127.8 150.5 L 129.3 150.6 L 130.7 150.7 L 132.2 150.9 L 133.7 151.1 L 135.2 151.4 L 136.7 151.6 L 138.1 151.9 L 139.6 152.3 L 141.1 152.6 L 142.6 153.0 L 144.1 153.5 L 145.6 153.9 L 147.0 154.4 L 148.5 154.9 L 150.0 155.4 L 151.5 156.0 L 153.0 156.6 L 154.4 157.2 L 155.9 157.8 L 157.4 158.4 L 158.9 159.1 L 160.4 159.7 L 161.9 160.4 L 163.3 161.1 L 164.8 161.8 L 166.3 162.5 L 167.8 163.3 L 169.3 164.0 L 170.7 164.8 L 172.2 165.6 L 173.7 166.3 L 175.2 167.1 L 176.7 167.9 L 178.1 168.7 L 179.6 169.5 L 181.1 170.3 L 182.6 171.1 L 184.1 171.9 L 185.6 172.7 L 187.0 173.5 L 188.5 174.4 L 190.0 175.2 L 191.5 175.9 L 193.0 176.7 L 194.4 177.5 L 195.9 178.3 L 197.4 179.1 L 198.9 179.8 L 200.4 180.6 L 201.9 181.3 L 203.3 182.1 L 204.8 182.8 L 206.3 183.5 L 207.8 184.2 L 209.3 184.8 L 210.7 185.5 L 212.2 186.1 L 213.7 186.7 L 215.2 187.3 L 216.7 187.9 L 218.1 188.4 L 219.6 189.0 L 221.1 189.5 L 222.6 190.0 L 224.1 190.4 L 225.6 190.8 L 227.0 191.2 L 228.5 191.6 L 230.0 191.9 L 231.5 192.2 L 233.0 192.5 L 234.4 192.8 L 235.9 193.0 L 237.4 193.1 L 238.9 193.3 L 240.4 193.4 L 241.9 193.4 L 243.3 193.4 L 244.8 193.4 L 246.3 193.4 L 247.8 193.3 L 249.3 193.1 L 250.7 192.9 L 252.2 192.7 L 253.7 192.4 L 255.2 192.1 L 256.7 191.7 L 258.1 191.3 L 259.6 190.8 L 261.1 190.2 L 262.6 189.7 L 264.1 189.0 L 265.6 188.3 L 267.0 187.6 L 268.5 186.8 L 270.0 185.9 L 271.5 185.0 L 273.0 184.0 L 274.4 183.0 L 275.9 181.9 L 277.4 180.7 L 278.9 179.5 L 280.4 178.2 L 281.9 176.9 L 283.3 175.4 L 284.8 173.9 L 286.3 172.4 L 287.8 170.8 L 289.3 169.1 L 290.7 167.3 L 292.2 165.4 L 293.7 163.5 L 295.2 161.5 L 296.7 159.5 L 298.1 157.3 L 299.6 155.1 L 301.1 152.8 L 302.6 150.4 L 304.1 148.0 L 305.6 145.4 L 307.0 142.8 L 308.5 140.1 L 310.0 137.3 L 311.5 134.4 L 313.0 131.5 L 314.4 128.4 L 315.9 125.3 L 317.4 122.0 L 318.9 118.7 L 320.4 115.3 L 321.9 111.8 L 323.3 108.2 L 324.8 104.5 L 326.3 100.7 L 327.8 96.8 L 329.3 92.8 L 330.7 88.8 L 332.2 84.6 L 333.7 80.3 L 335.2 75.9 L 336.7 71.4 L 338.1 66.8"/>
    <path stroke-width="1" d="M 252.2 202.2 L 252.5 201.9 L 252.8 201.7 L 253.0 201.5 L 253.3 201.2 L 253.6 201.0 L 253.8 200.8 L 254.1 200.6 L 254.4 200.3 L 254.6 200.1 L 254.9 199.9 L 255.2 199.7 L 255.4 199.4 L 255.7 199.2 L 256.0 199.0 L 256.2 198.8 L 256.5 198.5 L 256.8 198.3 L 257.0 198.1 L 257.3 197.8 L 257.6 197.6 L 257.8 197.4 L 258.1 197.2 L 258.4 196.9 L 258.6 196.7 L 258.9 196.5 L 259.2 196.3 L 259.4 196.0 L 259.7 195.8 L 260.0 195.6 L 260.2 195.4 L 260.5 195.1 L 260.8 194.9 L 261.0 194.7 L 261.3 194.5 L 261.6 194.2 L 261.8 194.0 L 262.1 193.8 L 262.4 193.5 L 262.6 193.3 L 262.9 193.1 L 263.2 192.9 L 263.4 192.6 L 263.7 192.4 L 264.0 192.2 L 264.2 192.0 L 264.5 191.7 L 264.8 191.5 L 265.0 191.3 L 265.3 191.1 L 265.6 190.8 L 265.8 190.6 L 266.1 190.4 L 266.4 190.1 L 266.6 189.9 L 266.9 189.7 L 267.2 189.5 L 267.4 189.2 L 267.7 189.0 L 268.0 188.8 L 268.2 188.6 L 268.5 188.3 L 268.8 188.1 L 269.0 187.9 L 269.3 187.7 L 269.6 187.4 L 269.8 187.2 L 270.1 187.0 L 270.4 186.8 L 270.6 186.5 L 270.9 186.3 L 271.2 186.1 L 271.4 185.8 L 271.7 185.6 L 272.0 185.4 L 272.2 185.2 L 272.5 184.9 L 272.8 184.7 L 273.0 184.5 L 273.3 184.3 L 273.6 184.0 L 273.8 183.8 L 274.1 183.6 L 274.4 183.4 L 274.6 183.1 L 274.9 182.9 L 275.2 182.7 L 275.4 182.4 L 275.7 182.2 L 276.0 182.0 L 276.2 181.8 L 276.5 181.5 L 276.8 181.3 L 277.0 181.1 L 277.3 180.9 L 277.6 180.6 L 277.8 180.4 L 278.1 180.2 L 278.4 180.0 L 278.6 179.7 L 278.9 179.5 L 279.2 179.3 L 279.4 179.1 L 279.7 178.8 L 280.0 178.6 L 280.2 178.4 L 280.5 178.1 L 280.8 177.9 L 281.0 177.7 L 281.3 177.5 L 281.6 177.2 L 281.8 177.0 L 282.1 176.8 L 282.4 176.6 L 282.6 176.3 L 282.9 176.1 L 283.2 175.9 L 283.4 175.7 L 283.7 175.4 L 284.0 175.2 L 284.2 175.0 L 284.5 174.7 L 284.8 174.5 L 285.0 174.3 L 285.3 174.1 L 285.6 173.8 L 285.8 173.6 L 286.1 173.4 L 286.4 173.2 L 286.6 172.9 L 286.9 172.7 L 287.2 172.5 L 287.4 172.3 L 287.7 172.0 L 288.0 171.8 L 288.2 171.6 L 288.5 171.4 L 288.8 171.1 L 289.0 170.9 L 289.3 170.7 L 289.6 170.4 L 289.8 170.2 L 290.1 170.0 L 290.4 169.8 L 290.6 169.5 L 290.9 169.3 L 291.2 169.1 L 291.4 168.9 L 291.7 168.6 L 292.0 168.4 L 292.2 168.2 L 292.5 168.0 L 292.8 167.7 L 293.0 167.5 L 293.3 167.3 L 293.6 167.1 L 293.8 166.8 L 294.1 166.6 L 294.4 166.4 L 294.6 166.1 L 294.9 165.9 L 295.2 165.7 L 295.4 165.5 L 295.7 165.2 L 296.0 165.0 L 296.2 164.8 L 296.5 164.6 L 296.8 164.3 L 297.0 164.1 L 297.3 163.9 L 297.6 163.7 L 297.8 163.4 L 298.1 163.2 L 298.4 163.0 L 298.6 162.7 L 298.9 162.5 L 299.2 162.3 L 299.4 162.1 L 299.7 161.8 L 300.0 161.6 L 300.2 161.4 L 300.5 161.2 L 300.8 160.9 L 301.0 160.7 L 301.3 160.5 L 301.6 160.3 L 301.8 160.0 L 302.1 159.8 L 302.4 159.6 L 302.6 159.4 L 302.9 159.1 L 303.2 158.9 L 303.4 158.7 L 303.7 158.4 L 304.0 158.2 L 304.2 158.0 L 304.5 157.8 L 304.8 157.5 L 305.0 157.3 L 305.3 157.1 L 305.6 156.9"/>
    <circle cx="278.9" cy="179.5" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <path stroke-width="2.2" d="M 41.9 210.9 L 43.3 207.1 L 44.8 203.4 L 46.3 199.8 L 47.8 196.3 L 49.3 192.9 L 50.7 189.6 L 52.2 186.3 L 53.7 183.2 L 55.2 180.2 L 56.7 177.2 L 58.1 174.3 L 59.6 171.5 L 61.1 168.8 L 62.6 166.2 L 64.1 163.6 L 65.6 161.2 L 67.0 158.8 L 68.5 156.5 L 70.0 154.3 L 71.5 152.1 L 73.0 150.1 L 74.4 148.1 L 75.9 146.2 L 77.4 144.3 L 78.9 142.6 L 80.4 140.9 L 81.9 139.2 L 83.3 137.7 L 84.8 136.2 L 86.3 134.8 L 87.8 133.4 L 89.3 132.1 L 90.7 130.9 L 92.2 129.7 L 93.7 128.6 L 95.2 127.6 L 96.7 126.6 L 98.1 125.7 L 99.6 124.8 L 101.1 124.0 L 102.6 123.3 L 104.1 122.6 L 105.6 121.9 L 107.0 121.4 L 108.5 120.8 L 110.0 120.4 L 111.5 119.9 L 113.0 119.5 L 114.4 119.2 L 115.9 118.9 L 117.4 118.7 L 118.9 118.5 L 120.4 118.4 L 121.9 118.3 L 123.3 118.2 L 124.8 118.2 L 126.3 118.2 L 127.8 118.3 L 129.3 118.3 L 130.7 118.5 L 132.2 118.7 L 133.7 118.9 L 135.2 119.1 L 136.7 119.4 L 138.1 119.7 L 139.6 120.0 L 141.1 120.4 L 142.6 120.8 L 144.1 121.2 L 145.6 121.7 L 147.0 122.1 L 148.5 122.6 L 150.0 123.2 L 151.5 123.7 L 153.0 124.3 L 154.4 124.9 L 155.9 125.5 L 157.4 126.1 L 158.9 126.8 L 160.4 127.5 L 161.9 128.1 L 163.3 128.8 L 164.8 129.6 L 166.3 130.3 L 167.8 131.0 L 169.3 131.8 L 170.7 132.5 L 172.2 133.3 L 173.7 134.1 L 175.2 134.9 L 176.7 135.7 L 178.1 136.5 L 179.6 137.3 L 181.1 138.1 L 182.6 138.9 L 184.1 139.7 L 185.6 140.5 L 187.0 141.3 L 188.5 142.1 L 190.0 142.9 L 191.5 143.7 L 193.0 144.5 L 194.4 145.3 L 195.9 146.0 L 197.4 146.8 L 198.9 147.6 L 200.4 148.3 L 201.9 149.1 L 203.3 149.8 L 204.8 150.5 L 206.3 151.2 L 207.8 151.9 L 209.3 152.6 L 210.7 153.2 L 212.2 153.8 L 213.7 154.5 L 215.2 155.1 L 216.7 155.6 L 218.1 156.2 L 219.6 156.7 L 221.1 157.2 L 222.6 157.7 L 224.1 158.1 L 225.6 158.6 L 227.0 159.0 L 228.5 159.3 L 230.0 159.7 L 231.5 160.0 L 233.0 160.3 L 234.4 160.5 L 235.9 160.7 L 237.4 160.9 L 238.9 161.0 L 240.4 161.1 L 241.9 161.2 L 243.3 161.2 L 244.8 161.2 L 246.3 161.1 L 247.8 161.0 L 249.3 160.8 L 250.7 160.7 L 252.2 160.4 L 253.7 160.1 L 255.2 159.8 L 256.7 159.4 L 258.1 159.0 L 259.6 158.5 L 261.1 158.0 L 262.6 157.4 L 264.1 156.8 L 265.6 156.1 L 267.0 155.3 L 268.5 154.5 L 270.0 153.7 L 271.5 152.8 L 273.0 151.8 L 274.4 150.7 L 275.9 149.6 L 277.4 148.5 L 278.9 147.2 L 280.4 146.0 L 281.9 144.6 L 283.3 143.2 L 284.8 141.7 L 286.3 140.1 L 287.8 138.5 L 289.3 136.8 L 290.7 135.0 L 292.2 133.2 L 293.7 131.3 L 295.2 129.3 L 296.7 127.2 L 298.1 125.1 L 299.6 122.9 L 301.1 120.6 L 302.6 118.2 L 304.1 115.7 L 305.6 113.2 L 307.0 110.5 L 308.5 107.8 L 310.0 105.0 L 311.5 102.2 L 313.0 99.2 L 314.4 96.2 L 315.9 93.0 L 317.4 89.8 L 318.9 86.5 L 320.4 83.0 L 321.9 79.5 L 323.3 75.9 L 324.8 72.2 L 326.3 68.5 L 327.8 64.6 L 329.3 60.6 L 330.7 56.5 L 332.2 52.3 L 333.7 48.0 L 335.2 43.6 L 336.7 39.2 L 338.1 34.6"/>
    <path stroke-width="1" d="M 252.2 169.9 L 252.5 169.7 L 252.8 169.4 L 253.0 169.2 L 253.3 169.0 L 253.6 168.8 L 253.8 168.5 L 254.1 168.3 L 254.4 168.1 L 254.6 167.9 L 254.9 167.6 L 255.2 167.4 L 255.4 167.2 L 255.7 166.9 L 256.0 166.7 L 256.2 166.5 L 256.5 166.3 L 256.8 166.0 L 257.0 165.8 L 257.3 165.6 L 257.6 165.4 L 257.8 165.1 L 258.1 164.9 L 258.4 164.7 L 258.6 164.5 L 258.9 164.2 L 259.2 164.0 L 259.4 163.8 L 259.7 163.6 L 260.0 163.3 L 260.2 163.1 L 260.5 162.9 L 260.8 162.6 L 261.0 162.4 L 261.3 162.2 L 261.6 162.0 L 261.8 161.7 L 262.1 161.5 L 262.4 161.3 L 262.6 161.1 L 262.9 160.8 L 263.2 160.6 L 263.4 160.4 L 263.7 160.2 L 264.0 159.9 L 264.2 159.7 L 264.5 159.5 L 264.8 159.2 L 265.0 159.0 L 265.3 158.8 L 265.6 158.6 L 265.8 158.3 L 266.1 158.1 L 266.4 157.9 L 266.6 157.7 L 266.9 157.4 L 267.2 157.2 L 267.4 157.0 L 267.7 156.8 L 268.0 156.5 L 268.2 156.3 L 268.5 156.1 L 268.8 155.9 L 269.0 155.6 L 269.3 155.4 L 269.6 155.2 L 269.8 154.9 L 270.1 154.7 L 270.4 154.5 L 270.6 154.3 L 270.9 154.0 L 271.2 153.8 L 271.4 153.6 L 271.7 153.4 L 272.0 153.1 L 272.2 152.9 L 272.5 152.7 L 272.8 152.5 L 273.0 152.2 L 273.3 152.0 L 273.6 151.8 L 273.8 151.5 L 274.1 151.3 L 274.4 151.1 L 274.6 150.9 L 274.9 150.6 L 275.2 150.4 L 275.4 150.2 L 275.7 150.0 L 276.0 149.7 L 276.2 149.5 L 276.5 149.3 L 276.8 149.1 L 277.0 148.8 L 277.3 148.6 L 277.6 148.4 L 277.8 148.2 L 278.1 147.9 L 278.4 147.7 L 278.6 147.5 L 278.9 147.2 L 279.2 147.0 L 279.4 146.8 L 279.7 146.6 L 280.0 146.3 L 280.2 146.1 L 280.5 145.9 L 280.8 145.7 L 281.0 145.4 L 281.3 145.2 L 281.6 145.0 L 281.8 144.8 L 282.1 144.5 L 282.4 144.3 L 282.6 144.1 L 282.9 143.9 L 283.2 143.6 L 283.4 143.4 L 283.7 143.2 L 284.0 142.9 L 284.2 142.7 L 284.5 142.5 L 284.8 142.3 L 285.0 142.0 L 285.3 141.8 L 285.6 141.6 L 285.8 141.4 L 286.1 141.1 L 286.4 140.9 L 286.6 140.7 L 286.9 140.5 L 287.2 140.2 L 287.4 140.0 L 287.7 139.8 L 288.0 139.5 L 288.2 139.3 L 288.5 139.1 L 288.8 138.9 L 289.0 138.6 L 289.3 138.4 L 289.6 138.2 L 289.8 138.0 L 290.1 137.7 L 290.4 137.5 L 290.6 137.3 L 290.9 137.1 L 291.2 136.8 L 291.4 136.6 L 291.7 136.4 L 292.0 136.2 L 292.2 135.9 L 292.5 135.7 L 292.8 135.5 L 293.0 135.2 L 293.3 135.0 L 293.6 134.8 L 293.8 134.6 L 294.1 134.3 L 294.4 134.1 L 294.6 133.9 L 294.9 133.7 L 295.2 133.4 L 295.4 133.2 L 295.7 133.0 L 296.0 132.8 L 296.2 132.5 L 296.5 132.3 L 296.8 132.1 L 297.0 131.8 L 297.3 131.6 L 297.6 131.4 L 297.8 131.2 L 298.1 130.9 L 298.4 130.7 L 298.6 130.5 L 298.9 130.3 L 299.2 130.0 L 299.4 129.8 L 299.7 129.6 L 300.0 129.4 L 300.2 129.1 L 300.5 128.9 L 300.8 128.7 L 301.0 128.5 L 301.3 128.2 L 301.6 128.0 L 301.8 127.8 L 302.1 127.5 L 302.4 127.3 L 302.6 127.1 L 302.9 126.9 L 303.2 126.6 L 303.4 126.4 L 303.7 126.2 L 304.0 126.0 L 304.2 125.7 L 304.5 125.5 L 304.8 125.3 L 305.0 125.1 L 305.3 124.8 L 305.6 124.6"/>
    <circle cx="278.9" cy="147.2" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <path stroke-width="2.2" stroke-dasharray="2 3" d="M 41.9 172.2 L 43.3 168.4 L 44.8 164.7 L 46.3 161.1 L 47.8 157.6 L 49.3 154.2 L 50.7 150.9 L 52.2 147.6 L 53.7 144.5 L 55.2 141.4 L 56.7 138.5 L 58.1 135.6 L 59.6 132.8 L 61.1 130.1 L 62.6 127.5 L 64.1 124.9 L 65.6 122.5 L 67.0 120.1 L 68.5 117.8 L 70.0 115.6 L 71.5 113.4 L 73.0 111.4 L 74.4 109.4 L 75.9 107.5 L 77.4 105.6 L 78.9 103.8 L 80.4 102.1 L 81.9 100.5 L 83.3 99.0 L 84.8 97.5 L 86.3 96.0 L 87.8 94.7 L 89.3 93.4 L 90.7 92.2 L 92.2 91.0 L 93.7 89.9 L 95.2 88.9 L 96.7 87.9 L 98.1 87.0 L 99.6 86.1 L 101.1 85.3 L 102.6 84.6 L 104.1 83.9 L 105.6 83.2 L 107.0 82.7 L 108.5 82.1 L 110.0 81.6 L 111.5 81.2 L 113.0 80.8 L 114.4 80.5 L 115.9 80.2 L 117.4 80.0 L 118.9 79.8 L 120.4 79.6 L 121.9 79.5 L 123.3 79.5 L 124.8 79.5 L 126.3 79.5 L 127.8 79.5 L 129.3 79.6 L 130.7 79.8 L 132.2 79.9 L 133.7 80.2 L 135.2 80.4 L 136.7 80.7 L 138.1 81.0 L 139.6 81.3 L 141.1 81.7 L 142.6 82.1 L 144.1 82.5 L 145.6 83.0 L 147.0 83.4 L 148.5 83.9 L 150.0 84.5 L 151.5 85.0 L 153.0 85.6 L 154.4 86.2 L 155.9 86.8 L 157.4 87.4 L 158.9 88.1 L 160.4 88.8 L 161.9 89.4 L 163.3 90.1 L 164.8 90.9 L 166.3 91.6 L 167.8 92.3 L 169.3 93.1 L 170.7 93.8 L 172.2 94.6 L 173.7 95.4 L 175.2 96.2 L 176.7 97.0 L 178.1 97.8 L 179.6 98.6 L 181.1 99.4 L 182.6 100.2 L 184.1 101.0 L 185.6 101.8 L 187.0 102.6 L 188.5 103.4 L 190.0 104.2 L 191.5 105.0 L 193.0 105.8 L 194.4 106.6 L 195.9 107.3 L 197.4 108.1 L 198.9 108.9 L 200.4 109.6 L 201.9 110.4 L 203.3 111.1 L 204.8 111.8 L 206.3 112.5 L 207.8 113.2 L 209.3 113.9 L 210.7 114.5 L 212.2 115.1 L 213.7 115.8 L 215.2 116.3 L 216.7 116.9 L 218.1 117.5 L 219.6 118.0 L 221.1 118.5 L 222.6 119.0 L 224.1 119.4 L 225.6 119.9 L 227.0 120.3 L 228.5 120.6 L 230.0 121.0 L 231.5 121.3 L 233.0 121.5 L 234.4 121.8 L 235.9 122.0 L 237.4 122.2 L 238.9 122.3 L 240.4 122.4 L 241.9 122.5 L 243.3 122.5 L 244.8 122.5 L 246.3 122.4 L 247.8 122.3 L 249.3 122.1 L 250.7 121.9 L 252.2 121.7 L 253.7 121.4 L 255.2 121.1 L 256.7 120.7 L 258.1 120.3 L 259.6 119.8 L 261.1 119.3 L 262.6 118.7 L 264.1 118.1 L 265.6 117.4 L 267.0 116.6 L 268.5 115.8 L 270.0 115.0 L 271.5 114.0 L 273.0 113.1 L 274.4 112.0 L 275.9 110.9 L 277.4 109.8 L 278.9 108.5 L 280.4 107.2 L 281.9 105.9 L 283.3 104.5 L 284.8 103.0 L 286.3 101.4 L 287.8 99.8 L 289.3 98.1 L 290.7 96.3 L 292.2 94.5 L 293.7 92.6 L 295.2 90.6 L 296.7 88.5 L 298.1 86.4 L 299.6 84.1 L 301.1 81.8 L 302.6 79.5 L 304.1 77.0 L 305.6 74.5 L 307.0 71.8 L 308.5 69.1 L 310.0 66.3 L 311.5 63.5 L 313.0 60.5 L 314.4 57.4 L 315.9 54.3 L 317.4 51.1 L 318.9 47.7 L 320.4 44.3 L 321.9 40.8 L 323.3 37.2 L 324.8 33.5 L 326.3 29.7 L 327.8 25.9 L 329.3 21.9 L 330.7 17.8 L 332.2 14.0"/>
    <path stroke-width="1" d="M 252.2 131.2 L 252.5 131.0 L 252.8 130.7 L 253.0 130.5 L 253.3 130.3 L 253.6 130.1 L 253.8 129.8 L 254.1 129.6 L 254.4 129.4 L 254.6 129.1 L 254.9 128.9 L 255.2 128.7 L 255.4 128.5 L 255.7 128.2 L 256.0 128.0 L 256.2 127.8 L 256.5 127.6 L 256.8 127.3 L 257.0 127.1 L 257.3 126.9 L 257.6 126.7 L 257.8 126.4 L 258.1 126.2 L 258.4 126.0 L 258.6 125.7 L 258.9 125.5 L 259.2 125.3 L 259.4 125.1 L 259.7 124.8 L 260.0 124.6 L 260.2 124.4 L 260.5 124.2 L 260.8 123.9 L 261.0 123.7 L 261.3 123.5 L 261.6 123.3 L 261.8 123.0 L 262.1 122.8 L 262.4 122.6 L 262.6 122.4 L 262.9 122.1 L 263.2 121.9 L 263.4 121.7 L 263.7 121.4 L 264.0 121.2 L 264.2 121.0 L 264.5 120.8 L 264.8 120.5 L 265.0 120.3 L 265.3 120.1 L 265.6 119.9 L 265.8 119.6 L 266.1 119.4 L 266.4 119.2 L 266.6 119.0 L 266.9 118.7 L 267.2 118.5 L 267.4 118.3 L 267.7 118.0 L 268.0 117.8 L 268.2 117.6 L 268.5 117.4 L 268.8 117.1 L 269.0 116.9 L 269.3 116.7 L 269.6 116.5 L 269.8 116.2 L 270.1 116.0 L 270.4 115.8 L 270.6 115.6 L 270.9 115.3 L 271.2 115.1 L 271.4 114.9 L 271.7 114.7 L 272.0 114.4 L 272.2 114.2 L 272.5 114.0 L 272.8 113.7 L 273.0 113.5 L 273.3 113.3 L 273.6 113.1 L 273.8 112.8 L 274.1 112.6 L 274.4 112.4 L 274.6 112.2 L 274.9 111.9 L 275.2 111.7 L 275.4 111.5 L 275.7 111.3 L 276.0 111.0 L 276.2 110.8 L 276.5 110.6 L 276.8 110.3 L 277.0 110.1 L 277.3 109.9 L 277.6 109.7 L 277.8 109.4 L 278.1 109.2 L 278.4 109.0 L 278.6 108.8 L 278.9 108.5 L 279.2 108.3 L 279.4 108.1 L 279.7 107.9 L 280.0 107.6 L 280.2 107.4 L 280.5 107.2 L 280.8 107.0 L 281.0 106.7 L 281.3 106.5 L 281.6 106.3 L 281.8 106.0 L 282.1 105.8 L 282.4 105.6 L 282.6 105.4 L 282.9 105.1 L 283.2 104.9 L 283.4 104.7 L 283.7 104.5 L 284.0 104.2 L 284.2 104.0 L 284.5 103.8 L 284.8 103.6 L 285.0 103.3 L 285.3 103.1 L 285.6 102.9 L 285.8 102.6 L 286.1 102.4 L 286.4 102.2 L 286.6 102.0 L 286.9 101.7 L 287.2 101.5 L 287.4 101.3 L 287.7 101.1 L 288.0 100.8 L 288.2 100.6 L 288.5 100.4 L 288.8 100.2 L 289.0 99.9 L 289.3 99.7 L 289.6 99.5 L 289.8 99.3 L 290.1 99.0 L 290.4 98.8 L 290.6 98.6 L 290.9 98.3 L 291.2 98.1 L 291.4 97.9 L 291.7 97.7 L 292.0 97.4 L 292.2 97.2 L 292.5 97.0 L 292.8 96.8 L 293.0 96.5 L 293.3 96.3 L 293.6 96.1 L 293.8 95.9 L 294.1 95.6 L 294.4 95.4 L 294.6 95.2 L 294.9 95.0 L 295.2 94.7 L 295.4 94.5 L 295.7 94.3 L 296.0 94.0 L 296.2 93.8 L 296.5 93.6 L 296.8 93.4 L 297.0 93.1 L 297.3 92.9 L 297.6 92.7 L 297.8 92.5 L 298.1 92.2 L 298.4 92.0 L 298.6 91.8 L 298.9 91.6 L 299.2 91.3 L 299.4 91.1 L 299.7 90.9 L 300.0 90.6 L 300.2 90.4 L 300.5 90.2 L 300.8 90.0 L 301.0 89.7 L 301.3 89.5 L 301.6 89.3 L 301.8 89.1 L 302.1 88.8 L 302.4 88.6 L 302.6 88.4 L 302.9 88.2 L 303.2 87.9 L 303.4 87.7 L 303.7 87.5 L 304.0 87.3 L 304.2 87.0 L 304.5 86.8 L 304.8 86.6 L 305.0 86.3 L 305.3 86.1 L 305.6 85.9"/>
    <circle cx="278.9" cy="108.5" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <line x1="278.9" y1="230.0" x2="278.9" y2="30.0" stroke-width="0.8" stroke-dasharray="2 4"/>
    <line x1="278.9" y1="136.7" x2="278.9" y2="142.7" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="354.0" y="155.7">x</text>
    <text x="190.1" y="22.0">y</text>
    <text x="278.9" y="155.7" text-anchor="middle">x₀</text>
  </g>
</svg>
<figcaption>Tre primitive F(x) + c della stessa funzione: sono traslate in verticale e nello stesso punto x₀ hanno tangenti parallele, perché la derivata è la stessa.</figcaption>
</figure>

!!! tip "Teorema (struttura delle primitive)"
    Sia $F$ una primitiva di $f$ sull'intervallo $I$. Allora:

    1. per ogni costante $c$, anche $F + c$ è una primitiva di $f$ su $I$;
    2. ogni primitiva di $f$ su $I$ è di questa forma: se $G$ è un'altra primitiva, esiste $c$ con $G(x) = F(x) + c$ per ogni $x \in I$.

**Dimostrazione.**

1. La derivata di una costante è 0, quindi $(F + c)' = F' + 0 = f$: anche $F + c$ è una primitiva.
2. Sia $G$ un'altra primitiva. Si considera la differenza $H = G - F$: è derivabile su $I$, con $H' = G' - F' = f - f = 0$. Su un **intervallo** una funzione con derivata nulla è [costante](14-teoremi-del-calcolo-differenziale.md#5-conseguenze-derivata-e-monotonia): $H(x) = c$ per ogni $x \in I$. Cioè $G(x) - F(x) = c$, ossia $G(x) = F(x) + c$.

**Esempio.** $\arctan x$ e $-\operatorname{arccot} x$ sono entrambe primitive di $\dfrac{1}{1 + x^2}$ su $\mathbb{R}$. Infatti differiscono per una costante: $\arctan x - (-\operatorname{arccot} x) = \dfrac{\pi}{2}$.

!!! warning "Attenzione"
    Il punto 2 vale **su un intervallo**. Su $\mathbb{R} \setminus \{0\}$ le funzioni $\ln|x|$ e $\ln|x| + \operatorname{sgn} x$ hanno entrambe derivata $\tfrac{1}{x}$, ma la loro differenza $\operatorname{sgn} x$ non è costante: vale $-1$ a sinistra e $1$ a destra. Su un dominio fatto di più intervalli la costante può essere diversa su ciascun pezzo: le primitive di $\tfrac{1}{x}$ sono

    $$
    F(x) = \begin{cases} \ln x + c_1 & x > 0 \\ \ln(-x) + c_2 & x < 0 \end{cases} \qquad c_1, c_2 \in \mathbb{R} \text{ indipendenti}.
    $$

### 1.1 L'integrale indefinito

L'insieme di tutte le primitive di $f$ su $I$ si chiama **integrale indefinito** e si scrive

$$
\int f(x)\,dx = F(x) + c, \qquad c \in \mathbb{R}.
$$

La funzione $f$ si chiama **integranda**, $dx$ indica la variabile di integrazione.

### 1.2 Esistenza

- **Condizione sufficiente**: ogni funzione **continua** su un intervallo ammette primitive. È una conseguenza del [teorema fondamentale del calcolo integrale](19-integrale-definito.md#5-il-teorema-fondamentale-del-calcolo-integrale).
- Non tutte le funzioni hanno primitive: $\operatorname{sgn} x$ non ha primitive su $\mathbb{R}$. Una derivata non può avere salti (si veda il [teorema del limite della derivata](13-derivata.md#6-il-teorema-del-limite-della-derivata)).
- Esistono funzioni continue le cui primitive **non si esprimono** con funzioni elementari, per esempio $e^{-x^2}$ e $\dfrac{\sin x}{x}$. Le primitive esistono, ma non hanno una formula finita.

---

## 2. Primitive immediate

Leggendo al contrario la tabella delle derivate:

!!! tip "Da ricordare"
    | $f(x)$ | $\int f(x)\,dx$ |
    | --- | --- |
    | $x^\alpha$ ($\alpha \neq -1$) | $\dfrac{x^{\alpha + 1}}{\alpha + 1} + c$ |
    | $\dfrac{1}{x}$ | $\ln\lvert x\rvert + c$ |
    | $e^x$ | $e^x + c$ |
    | $a^x$ | $\dfrac{a^x}{\ln a} + c$ |
    | $\sin x$ | $-\cos x + c$ |
    | $\cos x$ | $\sin x + c$ |
    | $\dfrac{1}{\cos^2 x} = 1 + \tan^2 x$ | $\tan x + c$ |
    | $\dfrac{1}{\sqrt{1 - x^2}}$ | $\arcsin x + c$ |
    | $\dfrac{1}{1 + x^2}$ | $\arctan x + c$ |
    | $\sinh x$ | $\cosh x + c$ |
    | $\cosh x$ | $\sinh x + c$ |

Più in generale, per la regola della catena, se al posto di $x$ c'è una funzione $g(x)$ **e** compare la sua derivata come fattore:

$$
\int g(x)^\alpha g'(x)\,dx = \frac{g(x)^{\alpha+1}}{\alpha + 1} + c, \qquad \int\frac{g'(x)}{g(x)}\,dx = \ln|g(x)| + c, \qquad \int e^{g(x)}g'(x)\,dx = e^{g(x)} + c,
$$

e così via. Esempi: $\displaystyle\int\tan x\,dx = -\int\frac{-\sin x}{\cos x}\,dx = -\ln|\cos x| + c$; $\ \displaystyle\int x\sqrt{1 + x^2}\,dx = \frac{1}{2}\int 2x(1 + x^2)^{1/2}\,dx = \frac{(1 + x^2)^{3/2}}{3} + c$.

### 2.1 Linearità

Se $f$ e $g$ hanno primitive su $I$ e $\alpha, \beta \in \mathbb{R}$:

$$
\int\big(\alpha f(x) + \beta g(x)\big)\,dx = \alpha\int f(x)\,dx + \beta\int g(x)\,dx.
$$

**Esempio.** $\displaystyle\int(2x^5 - 3 + \cos x)\,dx = \frac{x^6}{3} - 3x + \sin x + c$.

!!! warning "Attenzione"
    Non esiste una regola per il prodotto: $\int f g\,dx \neq \int f\,dx\cdot\int g\,dx$. Per i prodotti si usa l'integrazione per parti.

---

## 3. Integrazione per parti

!!! tip "Teorema"
    Se $f, g \in C^1(I)$:

    $$
    \int f'(x)\,g(x)\,dx = f(x)\,g(x) - \int f(x)\,g'(x)\,dx.
    $$

**Dimostrazione.**

1. Dalla regola di derivazione del prodotto, $(fg)' = f'g + fg'$. Portando $fg'$ a sinistra:

    $$
    f'g = (fg)' - fg'.
    $$

2. Due funzioni uguali hanno le stesse primitive, e una primitiva di una differenza è la differenza delle primitive. Si prendono quindi le primitive di entrambi i membri.
3. A sinistra si ottiene $\int f'g\,dx$. A destra, una primitiva di $(fg)'$ è $fg$ stessa (per definizione di primitiva), e resta $-\int fg'\,dx$. Le funzioni sono $C^1$, quindi tutte quelle coinvolte sono continue e hanno primitive. Si ottiene la formula.

Nella notazione classica, con $u = g(x)$ e $dv = f'(x)\,dx$: $\ \int u\,dv = uv - \int v\,du$. Il fattore $u$ si chiama **fattore finito** (quello che si deriva), $dv$ **fattore differenziale** (quello che si integra). La scelta va fatta in modo che $\int v\,du$ sia più semplice di quello di partenza.

!!! tip "Da ricordare: come scegliere"
    - $x^n$ per $e^x$, $\sin x$, $\cos x$: si deriva la potenza (scende di grado).
    - $x^n$ per $\ln x$, $\arctan x$: si deriva il logaritmo o l'arcotangente (diventano razionali).
    - $\ln x$, $\arctan x$ da soli: si scrivono come $1\cdot\ln x$ e si integra il fattore $1$.

### Esempi svolti

**1.** $\displaystyle\int x e^x\,dx$: con $u = x$, $dv = e^x\,dx$ si ha $du = dx$, $v = e^x$:

$$
\int x e^x\,dx = x e^x - \int e^x\,dx = (x - 1)e^x + c.
$$

**2.** $\displaystyle\int\ln x\,dx$ ($x > 0$): con $u = \ln x$, $dv = dx$ si ha $du = \tfrac{1}{x}dx$, $v = x$:

$$
\int\ln x\,dx = x\ln x - \int x\cdot\frac{1}{x}\,dx = x\ln x - x + c.
$$

**3.** $\displaystyle\int x^2e^x\,dx$: due volte per parti, abbassando ogni volta il grado.

$$
\int x^2 e^x\,dx = x^2e^x - 2\int x e^x\,dx = x^2e^x - 2(x - 1)e^x + c = (x^2 - 2x + 2)e^x + c.
$$

**4. Integrale che ritorna.** $I = \displaystyle\int e^x\sin x\,dx$. Per parti con $dv = e^x\,dx$:

$$
I = e^x\sin x - \int e^x\cos x\,dx = e^x\sin x - \left(e^x\cos x + \int e^x\sin x\,dx\right) = e^x(\sin x - \cos x) - I.
$$

Si ritrova $I$ a secondo membro: si porta a sinistra, $2I = e^x(\sin x - \cos x)$, e

$$
\int e^x\sin x\,dx = \frac{e^x(\sin x - \cos x)}{2} + c.
$$

**5.** $I = \displaystyle\int|\sin x|\cos x\,dx$. Con $u = |\sin x|$ e $dv = \cos x\,dx$ (dove $\sin x \neq 0$, $du = \operatorname{sgn}(\sin x)\cos x\,dx$ e $v = \sin x$):

$$
I = |\sin x|\sin x - \int\sin x\operatorname{sgn}(\sin x)\cos x\,dx = |\sin x|\sin x - I,
$$

perché $\sin x\operatorname{sgn}(\sin x) = |\sin x|$. Quindi $I = \tfrac{1}{2}|\sin x|\sin x + c$.

---

## 4. Integrazione per sostituzione

!!! tip "Teorema"
    Sia $f$ con primitiva $F$ sull'intervallo $J$ e sia $\varphi: I \to J$ derivabile sull'intervallo $I$. Allora

    $$
    \int f\big(\varphi(x)\big)\,\varphi'(x)\,dx = F\big(\varphi(x)\big) + c.
    $$

**Dimostrazione.** Per la regola della catena, $D\,F(\varphi(x)) = F'(\varphi(x))\,\varphi'(x) = f(\varphi(x))\,\varphi'(x)$.

In pratica si pone $t = \varphi(x)$, si sostituisce $dt = \varphi'(x)\,dx$, si integra in $t$ e alla fine si torna alla variabile $x$.

### Esempio svolto

**Testo.** Calcolare $\displaystyle\int\frac{3 + e^{\sqrt{x}}}{\sqrt{x}}\,dx$ su $(0, +\infty)$.

**Svolgimento.**

1. Si pone $t = \sqrt{x}$; allora $dt = \dfrac{1}{2\sqrt{x}}\,dx$, cioè $\dfrac{dx}{\sqrt{x}} = 2\,dt$.
2. $\displaystyle\int(3 + e^t)\cdot 2\,dt = 6t + 2e^t + c$.
3. Si torna a $x$.

**Risultato.** $6\sqrt{x} + 2e^{\sqrt{x}} + c$, per $x > 0$.

### 4.1 Sostituzioni notevoli

Alcune sostituzioni trasformano intere classi di integrali in integrali di **funzioni razionali** (quozienti di polinomi), che si sanno sempre calcolare con il metodo del [capitolo successivo](18-integrazione-funzioni-razionali.md). Con $R(\dots)$ si indica un'espressione razionale negli argomenti.

!!! tip "Da ricordare"
    | Integrale | Sostituzione | Formule |
    | --- | --- | --- |
    | $\int R(e^x)\,dx$ | $t = e^x$ | $dx = \dfrac{dt}{t}$ |
    | $\int R(\sin x, \cos x)\,dx$ | $t = \tan\dfrac{x}{2}$ | $\sin x = \dfrac{2t}{1 + t^2}$, $\ \cos x = \dfrac{1 - t^2}{1 + t^2}$, $\ dx = \dfrac{2\,dt}{1 + t^2}$ |
    | $\int R(\sin^2 x, \cos^2 x, \sin x\cos x)\,dx$ | $t = \tan x$ | $\sin^2 x = \dfrac{t^2}{1 + t^2}$, $\ \cos^2 x = \dfrac{1}{1 + t^2}$, $\ \sin x\cos x = \dfrac{t}{1 + t^2}$, $\ dx = \dfrac{dt}{1 + t^2}$ |

Le formule con $\tan\tfrac{x}{2}$ vengono dalle formule di duplicazione divise per $\sin^2\frac{x}{2} + \cos^2\frac{x}{2} = 1$; per esempio $\sin x = \dfrac{2\sin\frac{x}{2}\cos\frac{x}{2}}{\sin^2\frac{x}{2} + \cos^2\frac{x}{2}}$ e si divide sopra e sotto per $\cos^2\frac{x}{2}$. Per la terza riga si divide per $\sin^2 x + \cos^2 x$ e poi per $\cos^2 x$. Le funzioni iperboliche, essendo espressioni in $e^x$, rientrano nella prima riga.

**Esempio ($t = e^x$).** $\displaystyle\int\frac{e^x}{4 + e^{2x}}\,dx = \int\frac{t}{4 + t^2}\cdot\frac{dt}{t} = \int\frac{dt}{4 + t^2} = \frac{1}{2}\arctan\frac{t}{2} + c = \frac{1}{2}\arctan\frac{e^x}{2} + c.$

**Esempio ($t = \tan\frac{x}{2}$).** $\displaystyle\int\frac{dx}{1 + \cos x} = \int\frac{1}{1 + \frac{1 - t^2}{1 + t^2}}\cdot\frac{2\,dt}{1 + t^2} = \int\frac{2\,dt}{2} = t + c = \tan\frac{x}{2} + c.$

**Esempio ($t = \tan x$).** $\displaystyle\int\frac{dx}{\sin^2 x + 3\cos^2 x} = \int\frac{1}{\frac{t^2 + 3}{1 + t^2}}\cdot\frac{dt}{1 + t^2} = \int\frac{dt}{t^2 + 3} = \frac{1}{\sqrt{3}}\arctan\frac{\tan x}{\sqrt{3}} + c$, su ogni intervallo in cui $\cos x \neq 0$.

Negli ultimi due esempi si è usato $\displaystyle\int\frac{dt}{t^2 + a^2} = \frac{1}{a}\arctan\frac{t}{a} + c$, che si ottiene dalla tabella con la sostituzione $t = a s$.

---

## Esercizi

1. $\displaystyle\int\left(\frac{3}{x} - \frac{2}{\sqrt{x}} + 5e^x\right)dx$.

    ??? question "Soluzione"
        $3\ln|x| - 4\sqrt{x} + 5e^x + c$ (su $(0, +\infty)$, dove è definito $\sqrt{x}$).

2. $\displaystyle\int x\cos(2x)\,dx$ e $\displaystyle\int x\ln x\,dx$.

    ??? question "Soluzione"
        Primo, con $u = x$: $\dfrac{x\sin 2x}{2} - \displaystyle\int\frac{\sin 2x}{2}dx = \dfrac{x\sin 2x}{2} + \dfrac{\cos 2x}{4} + c$. Secondo, con $u = \ln x$, $dv = x\,dx$: $\dfrac{x^2}{2}\ln x - \displaystyle\int\frac{x}{2}dx = \dfrac{x^2\ln x}{2} - \dfrac{x^2}{4} + c$.

3. $\displaystyle\int\arctan x\,dx$.

    ??? question "Soluzione"
        $u = \arctan x$, $dv = dx$: $x\arctan x - \displaystyle\int\frac{x}{1 + x^2}dx = x\arctan x - \dfrac{1}{2}\ln(1 + x^2) + c$.

4. $\displaystyle\int\sin^2 x\,dx$ (per parti, oppure con la formula di duplicazione).

    ??? question "Soluzione"
        $\sin^2 x = \dfrac{1 - \cos 2x}{2}$, quindi $\dfrac{x}{2} - \dfrac{\sin 2x}{4} + c = \dfrac{x - \sin x\cos x}{2} + c$.

5. $\displaystyle\int\frac{\ln x}{x}\,dx$ e $\displaystyle\int\frac{dx}{\sin x\cos x}$.

    ??? question "Soluzione"
        Primo: $t = \ln x$, $dt = \tfrac{dx}{x}$: $\dfrac{\ln^2 x}{2} + c$. Secondo, con $t = \tan x$: $\displaystyle\int\frac{1 + t^2}{t}\cdot\frac{dt}{1 + t^2} = \ln|t| + c = \ln|\tan x| + c$.

6. $\displaystyle\int\frac{dx}{e^x + 2e^{-x}}$.

    ??? question "Soluzione"
        $t = e^x$: $\displaystyle\int\frac{dt/t}{t + 2/t} = \int\frac{dt}{t^2 + 2} = \frac{1}{\sqrt{2}}\arctan\frac{e^x}{\sqrt{2}} + c$.

7. $\displaystyle\int\frac{dx}{3 + \cosh x}$.

    ??? question "Soluzione"
        $t = e^x$, $\cosh x = \dfrac{t^2 + 1}{2t}$: $\displaystyle\int\frac{2\,dt}{t^2 + 6t + 1}$. Il denominatore ha radici $-3 \pm 2\sqrt{2}$; con i fratti semplici (capitolo successivo) si ottiene $\dfrac{1}{2\sqrt{2}}\ln\left|\dfrac{e^x + 3 - 2\sqrt{2}}{e^x + 3 + 2\sqrt{2}}\right| + c$.

8. Trovare la primitiva di $f(x) = x e^{-x^2}$ che vale $1$ in $x = 0$.

    ??? question "Soluzione"
        $\displaystyle\int x e^{-x^2}dx = -\frac{1}{2}e^{-x^2} + c$. In $0$: $-\tfrac{1}{2} + c = 1$, $c = \tfrac{3}{2}$. $F(x) = \tfrac{3}{2} - \tfrac{1}{2}e^{-x^2}$.

---

!!! note "Vedi anche"
    [Integrazione delle funzioni razionali](18-integrazione-funzioni-razionali.md) — il metodo che conclude le sostituzioni notevoli.
