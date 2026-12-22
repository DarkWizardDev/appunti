# Composizione e funzione inversa

Due funzioni si possono applicare una dopo l'altra: è la composizione, con cui si costruiscono quasi tutte le funzioni che si incontrano negli esercizi. Una funzione iniettiva si può anche «percorrere al contrario»: è la funzione inversa, da cui nascono il logaritmo, le radici e le funzioni trigonometriche inverse.

!!! note "Prerequisiti"
    [Funzioni: definizioni e proprietà](06-funzioni.md)

---

## 1. Funzione composta

!!! tip "Da ricordare"
    Date $f: X \to Y$ e $g: Z \to W$, la **funzione composta** $g \circ f$ («$g$ composto $f$», o «$g$ dopo $f$») è

    $$
    (g \circ f)(x) = g\big(f(x)\big).
    $$

    Ha senso nei punti $x \in X$ per cui $f(x)$ sta nel dominio di $g$:

    $$
    \operatorname{dom}(g \circ f) = \{x \in X : f(x) \in Z\} = f^{-1}\big(\operatorname{Im} f \cap Z\big).
    $$

    Perché la composizione non sia vuota serve $\operatorname{Im} f \cap Z \neq \varnothing$.

!!! note "A parole"
    Comporre vuol dire mettere due macchine in fila: $x$ entra in $f$, esce $f(x)$, e questo risultato entra in $g$. Quello che esce alla fine è $g(f(x))$. Prima si applica $f$, poi $g$: la funzione scritta a destra agisce per prima.

    Il dominio della composta risponde alla domanda «quali $x$ arrivano fino in fondo?». Un $x$ va bene se:

    1. si può calcolare $f(x)$, cioè $x$ sta nel dominio $X$ di $f$;
    2. il risultato $f(x)$ è un numero su cui $g$ si può calcolare, cioè $f(x)$ sta nel dominio $Z$ di $g$.

    La scrittura $f^{-1}(\operatorname{Im} f \cap Z)$ dice la stessa cosa con la controimmagine: fra i valori che $f$ produce si tengono quelli che $g$ accetta, e si torna indietro ai punti che li producono. La condizione $\operatorname{Im} f \cap Z \neq \varnothing$ dice che almeno qualche uscita di $f$ deve essere accettata da $g$, altrimenti nessun $x$ arriva in fondo.

    **Esempio.** $f(x) = x - 5$ e $g(t) = \sqrt{t}$. Il numero $x = 9$ arriva in fondo: $f(9) = 4$ e $g(4) = 2$. Il numero $x = 1$ no: $f(1) = -4$, e $\sqrt{-4}$ non si può calcolare. Il dominio di $g \circ f$ è fatto degli $x$ con $x - 5 \geq 0$, cioè $[5, +\infty)$.

**Esempio.** $f(x) = x^2 - 1$, $g(x) = \sqrt{x}$. Allora $(g \circ f)(x) = \sqrt{x^2 - 1}$, definita per $x^2 - 1 \geq 0$, cioè $x \leq -1$ o $x \geq 1$; mentre $(f \circ g)(x) = (\sqrt{x})^2 - 1 = x - 1$, definita solo per $x \geq 0$.

!!! warning "Attenzione"
    La composizione **non è commutativa**: in generale $g \circ f \neq f \circ g$. È invece **associativa**: $h \circ (g \circ f) = (h \circ g) \circ f$.

!!! warning "Attenzione"
    Il dominio di una composta si calcola **prima** di semplificare. Nell'esempio, $f \circ g$ ha l'espressione $x - 1$, ma è definita solo su $[0, +\infty)$, perché $g(x) = \sqrt{x}$ va calcolata per prima.

### Esempio svolto

**Testo.** Siano $f(x) = \sqrt{16 - x^2}$ e $g(x) = \sqrt{x}$. Determinare $g \circ f$ e $f \circ g$ con dominio e immagine.

**Svolgimento.**

1. $f: [-4, 4] \to \mathbb{R}$ ha immagine $[0, 4]$; $g$ ha dominio $[0, +\infty)$.
2. $g \circ f$: $\operatorname{Im} f = [0, 4] \subseteq \operatorname{dom} g$, quindi il dominio è tutto $[-4, 4]$ e $(g \circ f)(x) = \sqrt[4]{16 - x^2}$. L'immagine è $g([0, 4]) = [0, 2]$.
3. $f \circ g$: serve $g(x) = \sqrt{x} \in [-4, 4]$, cioè $0 \leq \sqrt{x} \leq 4$, cioè $x \in [0, 16]$. Su questo dominio $(f \circ g)(x) = \sqrt{16 - x}$. L'immagine è $[0, 4]$.

**Risultato.** $g \circ f = \sqrt[4]{16 - x^2}$ su $[-4, 4]$, immagine $[0, 2]$; $\ f \circ g = \sqrt{16 - x}$ su $[0, 16]$, immagine $[0, 4]$.

!!! warning "Attenzione"
    L'espressione $\sqrt{16 - x}$ «da sola» avrebbe dominio $(-\infty, 16]$. Ma la composta $f \circ g$ non è definita per $x < 0$, dove $\sqrt{x}$ non esiste.

### 1.1 Composte di funzioni definite a tratti

Si sostituisce l'espressione di $f$ in $g$ (o viceversa) e si traducono le condizioni dei tratti.

**Esempio.** $f(x) = \begin{cases} 2x + 1 & x \leq 0 \\ x^2 + 1 & x > 0 \end{cases}$ e $g(x) = 1 - x$.

- $(g \circ f)(x) = 1 - f(x) = \begin{cases} -2x & x \leq 0 \\ -x^2 & x > 0 \end{cases}$
- $(f \circ g)(x) = f(1 - x)$: il primo tratto si usa quando $1 - x \leq 0$, cioè $x \geq 1$. Quindi

$$
(f \circ g)(x) = \begin{cases} 2(1 - x) + 1 = 3 - 2x & x \geq 1 \\ (1 - x)^2 + 1 & x < 1 \end{cases}
$$

### 1.2 Monotonia della composta

!!! tip "Da ricordare"
    Se $f$ e $g$ sono monotone, $g \circ f$ è monotona con la **regola dei segni**:

    | $f$ | $g$ | $g \circ f$ |
    | --- | --- | --- |
    | crescente | crescente | crescente |
    | crescente | decrescente | decrescente |
    | decrescente | crescente | decrescente |
    | decrescente | decrescente | crescente |

    Se entrambe sono strettamente monotone, la composta lo è strettamente.

Per esempio, se $f$ e $g$ sono crescenti e $x_1 < x_2$, allora $f(x_1) \leq f(x_2)$ e quindi $g(f(x_1)) \leq g(f(x_2))$.

A parole: una funzione crescente **conserva** l'ordine (il più piccolo resta il più piccolo), una decrescente lo **rovescia**. Due rovesciamenti si annullano, come due segni meno in una moltiplicazione: da qui il nome «regola dei segni».

**Esempi.**

- $\ln(1 + x^2)$: $1 + x^2$ decresce su $(-\infty, 0]$ e cresce su $[0, +\infty)$, il logaritmo è crescente. Quindi la composta decresce su $(-\infty, 0]$ e cresce su $[0, +\infty)$.
- $e^{-x^2}$: $-x^2$ cresce su $(-\infty, 0]$ e decresce dopo; $e^t$ è crescente. La composta ha massimo in $0$.
- $e^{[x]}$, dove $[x]$ è la parte intera: è crescente ma non strettamente (costante su ogni $[k, k+1)$).

---

## 2. Funzione inversa

!!! tip "Da ricordare"
    Sia $f: X \to Y$ **iniettiva**. La **funzione inversa** $f^{-1}: f(X) \to X$ associa a ogni $y \in f(X)$ l'unico $x \in X$ con $f(x) = y$:

    $$
    f^{-1}(y) = x \iff f(x) = y.
    $$

    Valgono $f^{-1}\big(f(x)\big) = x$ per ogni $x \in X$ e $f\big(f^{-1}(y)\big) = y$ per ogni $y \in f(X)$: le due composte sono l'**identità**.

!!! note "A parole"
    L'inversa **fa il percorso al contrario**: se $f$ porta $x$ in $y$, $f^{-1}$ riporta $y$ in $x$. Nel disegno a frecce basta girare tutte le frecce.

    - **Perché serve l'iniettività.** Se due punti diversi $x_1$ e $x_2$ arrivassero nello stesso $y$, girando le frecce da $y$ ne partirebbero due: l'inversa non saprebbe quale valore dare, e non sarebbe una funzione.
    - **Perché è definita solo su $f(X)$.** Da un valore $y$ che $f$ non raggiunge non arriva nessuna freccia, quindi girandole non ne parte nessuna: in quel $y$ l'inversa non ha niente da restituire.
    - **Le due composte sono l'identità.** Andare con $f$ e tornare con $f^{-1}$ (o viceversa) riporta al punto di partenza.

    **Esempio.** $f(x) = 2x + 1$ vuol dire «raddoppia, poi aggiungi 1». Per tornare indietro si disfano le operazioni in ordine opposto: «togli 1, poi dividi per 2», cioè $f^{-1}(y) = \dfrac{y - 1}{2}$. Controllo: $f(3) = 7$ e $f^{-1}(7) = \dfrac{7 - 1}{2} = 3$.

    **Controesempio.** $f(x) = x^2$ su $\mathbb{R}$ non è invertibile: $f^{-1}(4)$ dovrebbe essere $2$ o $-2$? Restringendo il dominio a $[0, +\infty)$ la scelta diventa unica ($2$), e l'inversa è $\sqrt{y}$.

Una funzione iniettiva si dice anche **invertibile**; se è anche suriettiva, cioè biiettiva, $f^{-1}$ è definita su tutto $Y$.

### 2.1 Il grafico dell'inversa

Se $(x, y) \in G_f$, allora $(y, x) \in G_{f^{-1}}$: il grafico dell'inversa si ottiene scambiando le coordinate, cioè facendo il **simmetrico rispetto alla bisettrice** $y = x$.

<figure>
<svg viewBox="0 0 300 300" width="300" role="img" aria-label="Grafici di e alla x e del logaritmo naturale, simmetrici rispetto alla bisettrice y = x" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="166.2" x2="282.0" y2="166.2" stroke-width="1"/>
    <line x1="133.8" y1="278.0" x2="133.8" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 276.0 162.2 L 282.0 166.2 L 276.0 170.2"/>
    <path stroke-width="1" d="M 129.8 24.0 L 133.8 18.0 L 137.8 24.0"/>
    <path stroke-width="1" stroke-dasharray="4 4" d="M 30.0 270.0 L 90.0 210.0 L 150.0 150.0 L 210.0 90.0 L 270.0 30.0"/>
    <path stroke-width="2.2" d="M 30.0 164.9 L 30.8 164.9 L 31.5 164.8 L 32.3 164.8 L 33.0 164.8 L 33.8 164.7 L 34.5 164.7 L 35.3 164.7 L 36.0 164.6 L 36.8 164.6 L 37.5 164.5 L 38.3 164.5 L 39.0 164.5 L 39.8 164.4 L 40.6 164.4 L 41.3 164.3 L 42.1 164.3 L 42.8 164.3 L 43.6 164.2 L 44.3 164.2 L 45.1 164.1 L 45.8 164.1 L 46.6 164.0 L 47.3 164.0 L 48.1 163.9 L 48.9 163.9 L 49.6 163.8 L 50.4 163.7 L 51.1 163.7 L 51.9 163.6 L 52.6 163.6 L 53.4 163.5 L 54.1 163.4 L 54.9 163.4 L 55.6 163.3 L 56.4 163.2 L 57.1 163.2 L 57.9 163.1 L 58.7 163.0 L 59.4 162.9 L 60.2 162.9 L 60.9 162.8 L 61.7 162.7 L 62.4 162.6 L 63.2 162.5 L 63.9 162.5 L 64.7 162.4 L 65.4 162.3 L 66.2 162.2 L 66.9 162.1 L 67.7 162.0 L 68.5 161.9 L 69.2 161.8 L 70.0 161.7 L 70.7 161.6 L 71.5 161.5 L 72.2 161.4 L 73.0 161.2 L 73.7 161.1 L 74.5 161.0 L 75.2 160.9 L 76.0 160.8 L 76.8 160.6 L 77.5 160.5 L 78.3 160.4 L 79.0 160.2 L 79.8 160.1 L 80.5 159.9 L 81.3 159.8 L 82.0 159.6 L 82.8 159.5 L 83.5 159.3 L 84.3 159.2 L 85.0 159.0 L 85.8 158.8 L 86.6 158.7 L 87.3 158.5 L 88.1 158.3 L 88.8 158.1 L 89.6 157.9 L 90.3 157.7 L 91.1 157.5 L 91.8 157.3 L 92.6 157.1 L 93.3 156.9 L 94.1 156.7 L 94.8 156.5 L 95.6 156.2 L 96.4 156.0 L 97.1 155.7 L 97.9 155.5 L 98.6 155.2 L 99.4 155.0 L 100.1 154.7 L 100.9 154.5 L 101.6 154.2 L 102.4 153.9 L 103.1 153.6 L 103.9 153.3 L 104.7 153.0 L 105.4 152.7 L 106.2 152.4 L 106.9 152.1 L 107.7 151.7 L 108.4 151.4 L 109.2 151.0 L 109.9 150.7 L 110.7 150.3 L 111.4 149.9 L 112.2 149.5 L 112.9 149.2 L 113.7 148.8 L 114.5 148.3 L 115.2 147.9 L 116.0 147.5 L 116.7 147.1 L 117.5 146.6 L 118.2 146.1 L 119.0 145.7 L 119.7 145.2 L 120.5 144.7 L 121.2 144.2 L 122.0 143.7 L 122.7 143.1 L 123.5 142.6 L 124.3 142.0 L 125.0 141.5 L 125.8 140.9 L 126.5 140.3 L 127.3 139.7 L 128.0 139.1 L 128.8 138.4 L 129.5 137.8 L 130.3 137.1 L 131.0 136.4 L 131.8 135.7 L 132.6 135.0 L 133.3 134.3 L 134.1 133.5 L 134.8 132.7 L 135.6 132.0 L 136.3 131.1 L 137.1 130.3 L 137.8 129.5 L 138.6 128.6 L 139.3 127.7 L 140.1 126.8 L 140.8 125.9 L 141.6 124.9 L 142.4 124.0 L 143.1 123.0 L 143.9 122.0 L 144.6 120.9 L 145.4 119.9 L 146.1 118.8 L 146.9 117.7 L 147.6 116.5 L 148.4 115.3 L 149.1 114.1 L 149.9 112.9 L 150.6 111.7 L 151.4 110.4 L 152.2 109.1 L 152.9 107.7 L 153.7 106.3 L 154.4 104.9 L 155.2 103.5 L 155.9 102.0 L 156.7 100.5 L 157.4 99.0 L 158.2 97.4 L 158.9 95.8 L 159.7 94.1 L 160.5 92.4 L 161.2 90.7 L 162.0 88.9 L 162.7 87.1 L 163.5 85.2 L 164.2 83.3 L 165.0 81.4 L 165.7 79.4 L 166.5 77.3 L 167.2 75.2 L 168.0 73.1 L 168.7 70.9 L 169.5 68.7 L 170.3 66.4 L 171.0 64.0 L 171.8 61.6 L 172.5 59.2 L 173.3 56.6 L 174.0 54.1 L 174.8 51.4 L 175.5 48.7 L 176.3 46.0 L 177.0 43.1 L 177.8 40.2 L 178.5 37.3 L 179.3 34.2 L 180.1 31.1 L 180.8 28.0"/>
    <path stroke-width="2.2" stroke-dasharray="7 4" d="M 134.9 274.9 L 135.4 264.1 L 135.8 256.0 L 136.3 249.5 L 136.7 244.1 L 137.2 239.5 L 137.6 235.4 L 138.1 231.8 L 138.5 228.6 L 139.0 225.7 L 139.4 223.0 L 139.9 220.5 L 140.3 218.2 L 140.8 216.0 L 141.2 214.0 L 141.7 212.1 L 142.1 210.3 L 142.6 208.6 L 143.0 206.9 L 143.5 205.4 L 143.9 203.9 L 144.4 202.5 L 144.8 201.2 L 145.3 199.9 L 145.7 198.6 L 146.2 197.4 L 146.6 196.3 L 147.1 195.1 L 147.5 194.1 L 148.0 193.0 L 148.4 192.0 L 148.9 191.0 L 149.3 190.1 L 149.8 189.1 L 150.2 188.2 L 150.7 187.4 L 151.1 186.5 L 151.6 185.7 L 152.0 184.9 L 152.5 184.1 L 152.9 183.3 L 153.4 182.6 L 153.8 181.8 L 154.3 181.1 L 154.7 180.4 L 155.2 179.7 L 155.6 179.0 L 156.1 178.4 L 156.5 177.7 L 157.0 177.1 L 157.4 176.5 L 157.9 175.8 L 158.3 175.2 L 158.8 174.7 L 159.2 174.1 L 159.7 173.5 L 160.1 173.0 L 160.6 172.4 L 161.0 171.9 L 161.5 171.3 L 161.9 170.8 L 162.4 170.3 L 162.8 169.8 L 163.3 169.3 L 163.7 168.8 L 164.2 168.3 L 164.6 167.8 L 165.1 167.4 L 165.5 166.9 L 166.0 166.4 L 166.4 166.0 L 166.9 165.6 L 167.3 165.1 L 167.8 164.7 L 168.2 164.3 L 168.7 163.8 L 169.1 163.4 L 169.6 163.0 L 170.0 162.6 L 170.5 162.2 L 170.9 161.8 L 171.4 161.4 L 171.8 161.0 L 172.3 160.6 L 172.7 160.3 L 173.2 159.9 L 173.6 159.5 L 174.1 159.2 L 174.5 158.8 L 175.0 158.4 L 175.4 158.1 L 175.9 157.7 L 176.3 157.4 L 176.8 157.1 L 177.2 156.7 L 177.7 156.4 L 178.1 156.1 L 178.6 155.7 L 179.0 155.4 L 179.5 155.1 L 179.9 154.8 L 180.4 154.5 L 180.8 154.1 L 181.3 153.8 L 181.7 153.5 L 182.2 153.2 L 182.6 152.9 L 183.1 152.6 L 183.5 152.3 L 184.0 152.0 L 184.4 151.7 L 184.9 151.5 L 185.3 151.2 L 185.8 150.9 L 186.2 150.6 L 186.7 150.3 L 187.2 150.1 L 187.6 149.8 L 188.1 149.5 L 188.5 149.3 L 189.0 149.0 L 189.4 148.7 L 189.9 148.5 L 190.3 148.2 L 190.8 147.9 L 191.2 147.7 L 191.7 147.4 L 192.1 147.2 L 192.6 146.9 L 193.0 146.7 L 193.5 146.4 L 193.9 146.2 L 194.4 146.0 L 194.8 145.7 L 195.3 145.5 L 195.7 145.2 L 196.2 145.0 L 196.6 144.8 L 197.1 144.5 L 197.5 144.3 L 198.0 144.1 L 198.4 143.9 L 198.9 143.6 L 199.3 143.4 L 199.8 143.2 L 200.2 143.0 L 200.7 142.7 L 201.1 142.5 L 201.6 142.3 L 202.0 142.1 L 202.5 141.9 L 202.9 141.7 L 203.4 141.5 L 203.8 141.3 L 204.3 141.0 L 204.7 140.8 L 205.2 140.6 L 205.6 140.4 L 206.1 140.2 L 206.5 140.0 L 207.0 139.8 L 207.4 139.6 L 207.9 139.4 L 208.3 139.2 L 208.8 139.0 L 209.2 138.8 L 209.7 138.6 L 210.1 138.5 L 210.6 138.3 L 211.0 138.1 L 211.5 137.9 L 211.9 137.7 L 212.4 137.5 L 212.8 137.3 L 213.3 137.1 L 213.7 137.0 L 214.2 136.8 L 214.6 136.6 L 215.1 136.4 L 215.5 136.2 L 216.0 136.1 L 216.4 135.9 L 216.9 135.7 L 217.3 135.5 L 217.8 135.4 L 218.2 135.2 L 218.7 135.0 L 219.1 134.8 L 219.6 134.7 L 220.0 134.5 L 220.5 134.3 L 220.9 134.2 L 221.4 134.0 L 221.8 133.8 L 222.3 133.7 L 222.7 133.5 L 223.2 133.3 L 223.6 133.2 L 224.1 133.0 L 224.5 132.8 L 225.0 132.7 L 225.4 132.5 L 225.9 132.4 L 226.3 132.2 L 226.8 132.1 L 227.2 131.9 L 227.7 131.7 L 228.1 131.6 L 228.6 131.4 L 229.0 131.3 L 229.5 131.1 L 229.9 131.0 L 230.4 130.8 L 230.8 130.7 L 231.3 130.5 L 231.7 130.4 L 232.2 130.2 L 232.6 130.1 L 233.1 129.9 L 233.5 129.8 L 234.0 129.6 L 234.4 129.5 L 234.9 129.3 L 235.3 129.2 L 235.8 129.1 L 236.2 128.9 L 236.7 128.8 L 237.1 128.6 L 237.6 128.5 L 238.0 128.3 L 238.5 128.2 L 238.9 128.1 L 239.4 127.9 L 239.8 127.8 L 240.3 127.7 L 240.7 127.5 L 241.2 127.4 L 241.6 127.2 L 242.1 127.1 L 242.5 127.0 L 243.0 126.8 L 243.4 126.7 L 243.9 126.6 L 244.3 126.4 L 244.8 126.3 L 245.2 126.2 L 245.7 126.0 L 246.1 125.9 L 246.6 125.8 L 247.0 125.7 L 247.5 125.5 L 247.9 125.4 L 248.4 125.3 L 248.8 125.1 L 249.3 125.0 L 249.7 124.9 L 250.2 124.8 L 250.6 124.6 L 251.1 124.5 L 251.5 124.4 L 252.0 124.3 L 252.4 124.1 L 252.9 124.0 L 253.3 123.9 L 253.8 123.8 L 254.2 123.7 L 254.7 123.5 L 255.1 123.4 L 255.6 123.3 L 256.0 123.2 L 256.5 123.1 L 256.9 122.9 L 257.4 122.8 L 257.8 122.7 L 258.3 122.6 L 258.7 122.5 L 259.2 122.4 L 259.6 122.2 L 260.1 122.1 L 260.5 122.0 L 261.0 121.9 L 261.4 121.8 L 261.9 121.7 L 262.3 121.5 L 262.8 121.4 L 263.2 121.3 L 263.7 121.2 L 264.1 121.1 L 264.6 121.0 L 265.0 120.9 L 265.5 120.8 L 265.9 120.7 L 266.4 120.5 L 266.8 120.4 L 267.3 120.3 L 267.7 120.2 L 268.2 120.1 L 268.6 120.0 L 269.1 119.9 L 269.5 119.8 L 270.0 119.7"/>
    <line x1="166.2" y1="163.2" x2="166.2" y2="169.2" stroke-width="1"/>
    <line x1="130.8" y1="133.8" x2="136.8" y2="133.8" stroke-width="1"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="274.0" y="182.2">x</text>
    <text x="139.8" y="22.0">y</text>
    <text x="166.2" y="182.2" text-anchor="middle">1</text>
    <text x="127.8" y="137.8" text-anchor="end">1</text>
    <text x="182.4" y="39.7" text-anchor="start" font-size="12">y = eˣ</text>
    <text x="231.1" y="145.1" text-anchor="start" font-size="12">y = ln x</text>
    <text x="222.0" y="92.0" text-anchor="start" font-size="11">y = x</text>
  </g>
</svg>
<figcaption>Il grafico di y = ln x (tratteggio) è il simmetrico del grafico di y = eˣ rispetto alla bisettrice y = x.</figcaption>
</figure>

Coppie di funzioni inverse:

| $f$ | $f^{-1}$ |
| --- | --- |
| $x^3$ su $\mathbb{R}$ | $\sqrt[3]{x}$ su $\mathbb{R}$ |
| $x^2$ su $[0, +\infty)$ | $\sqrt{x}$ su $[0, +\infty)$ |
| $a^x$ su $\mathbb{R}$ | $\log_a x$ su $(0, +\infty)$ |
| $\sin x$ su $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$ | $\arcsin x$ su $[-1, 1]$ |

Le ultime due righe sono il motivo per cui logaritmo e arcoseno esistono: sono le inverse di funzioni rese iniettive (le funzioni trigonometriche inverse sono nel capitolo sulle [funzioni elementari](08-funzioni-elementari.md#7-funzioni-trigonometriche-inverse)).

!!! tip "Da ricordare"
    Se $f$ è strettamente crescente (decrescente), anche $f^{-1}$ è strettamente crescente (decrescente).

A parole: se $f$ manda i numeri più grandi in valori più grandi, tornando indietro i valori più grandi vengono da numeri più grandi. Graficamente, il simmetrico rispetto alla bisettrice di un grafico che sale è ancora un grafico che sale.

### 2.2 Come si calcola l'inversa

Si scrive $y = f(x)$ e si **risolve rispetto a $x$**; poi, se si vuole, si rinominano le variabili.

### Esempio svolto: inversa per restrizione

**Testo.** La funzione $f(x) = |x - 2|(x - 4)$ non è iniettiva su $\mathbb{R}$. Trovare intervalli su cui è invertibile e calcolare l'inversa sul primo.

**Svolgimento.**

1. Si tolgono i valori assoluti:

    $$
    f(x) = \begin{cases} -(x - 2)(x - 4) = -x^2 + 6x - 8 & x < 2 \\ (x - 2)(x - 4) = x^2 - 6x + 8 & x \geq 2 \end{cases}
    $$

2. Il primo tratto è un arco di parabola con vertice in $x = 3$, quindi su $(-\infty, 2]$ è strettamente crescente, da $-\infty$ a $f(2) = 0$. Il secondo ha vertice in $(3, -1)$: decresce su $[2, 3]$ da $0$ a $-1$, poi cresce.
3. Restrizioni invertibili:
    - $f_1: (-\infty, 2] \to (-\infty, 0]$, strettamente crescente;
    - $f_2: [2, 3] \to [-1, 0]$, strettamente decrescente;
    - $f_3: [3, +\infty) \to [-1, +\infty)$, strettamente crescente.
4. Inversa di $f_1$: da $y = -x^2 + 6x - 8$ si ottiene $x^2 - 6x + (8 + y) = 0$, $x = 3 \pm \sqrt{1 - y}$. Poiché $x \leq 2 < 3$, si sceglie il segno meno.

**Risultato.** $f_1^{-1}(y) = 3 - \sqrt{1 - y}$, per $y \leq 0$. Controllo: $f_1^{-1}(0) = 2$ e $f_1^{-1}(-3) = 1$; in effetti $f(1) = |{-1}| \cdot (-3) = -3$.

### Esempio svolto: una funzione inversa di sé stessa

**Testo.** Sia $f(x) = \dfrac{2 - x}{1 + x}$. Calcolare $f \circ f$.

**Svolgimento.**

1. Dividendo: $f(x) = -1 + \dfrac{3}{x + 1}$. È un'iperbole, traslata di $1$ a sinistra e $1$ in basso rispetto a $\tfrac{3}{x}$; il dominio è $x \neq -1$ e l'immagine è $y \neq -1$ (il termine $\tfrac{3}{x+1}$ non si annulla mai).
2. Poiché $f(x) \neq -1$ sempre, $f \circ f$ è definita su tutto $\mathbb{R} \setminus \{-1\}$.
3. Calcolo:

    $$
    f\big(f(x)\big) = \frac{2 - \frac{2 - x}{1 + x}}{1 + \frac{2 - x}{1 + x}} = \frac{2 + 2x - 2 + x}{1 + x + 2 - x} = \frac{3x}{3} = x.
    $$

**Risultato.** $f \circ f$ è l'identità su $\mathbb{R} \setminus \{-1\}$: $f$ è l'inversa di sé stessa, e il suo grafico è simmetrico rispetto alla bisettrice.

---

## Esercizi

1. Con $f(x) = 2x - 3$ e $g(x) = x^2$, calcolare $g \circ f$, $f \circ g$ e verificare che sono diverse.

    ??? question "Soluzione"
        $(g \circ f)(x) = (2x - 3)^2 = 4x^2 - 12x + 9$; $(f \circ g)(x) = 2x^2 - 3$. In $x = 0$ valgono $9$ e $-3$.

2. Siano $f(x) = \sqrt{x}$ e $g(x) = \sqrt{9 - x^2}$. Trovare dominio ed espressione di $g \circ f$.

    ??? question "Soluzione"
        Serve $x \geq 0$ e $9 - (\sqrt{x})^2 = 9 - x \geq 0$: dominio $[0, 9]$, $(g \circ f)(x) = \sqrt{9 - x}$ ristretta a $[0, 9]$ (non tutto $(-\infty, 9]$).

3. Trovare il dominio di $f(x) = \dfrac{x^2}{\ln(x + 2) - 1}$.

    ??? question "Soluzione"
        $x + 2 > 0$ e $\ln(x + 2) \neq 1$, cioè $x \neq e - 2$. Dominio $(-2, e - 2) \cup (e - 2, +\infty)$.

4. Trovare il dominio di $f(x) = \ln\big(6 - x - \sqrt{x}\big)$.

    ??? question "Soluzione"
        $x \geq 0$ e $\sqrt{x} < 6 - x$. Con $t = \sqrt{x} \geq 0$: $t^2 + t - 6 < 0$, $(t + 3)(t - 2) < 0$, quindi $0 \leq t < 2$, $0 \leq x < 4$. Dominio $[0, 4)$.

5. Trovare il dominio di $f(x) = \arcsin\big(x - \sqrt{x}\big)$.

    ??? question "Soluzione"
        Serve $x \geq 0$ e $-1 \leq x - \sqrt{x} \leq 1$. Con $t = \sqrt{x}$: $t^2 - t + 1 \geq 0$ è sempre vera; $t^2 - t - 1 \leq 0$ dà $t \leq \tfrac{1 + \sqrt{5}}{2}$. Quindi $x \leq \left(\tfrac{1 + \sqrt{5}}{2}\right)^2 = \tfrac{3 + \sqrt{5}}{2}$. Dominio $\left[0, \tfrac{3 + \sqrt{5}}{2}\right]$.

6. Calcolare la controimmagine di $[1, 2)$ tramite $f(x) = |x - 3|$.

    ??? question "Soluzione"
        $1 \leq |x - 3| < 2$. $|x - 3| < 2 \iff 1 < x < 5$; $|x - 3| \geq 1 \iff x \leq 2 \lor x \geq 4$. Intersezione: $(1, 2] \cup [4, 5)$.

7. Studiare la monotonia di $h(x) = \arctan\big(\cosh x\big)$, sapendo che $\cosh x$ decresce su $(-\infty, 0]$ e cresce su $[0, +\infty)$.

    ??? question "Soluzione"
        $\arctan$ è strettamente crescente: $h$ è strettamente decrescente su $(-\infty, 0]$ e strettamente crescente su $[0, +\infty)$, con minimo $h(0) = \arctan 1 = \tfrac{\pi}{4}$.

8. Calcolare l'inversa di $f(x) = \dfrac{e^x - 1}{e^x + 2}$ e precisarne il dominio.

    ??? question "Soluzione"
        Da $y(e^x + 2) = e^x - 1$: $e^x(y - 1) = -1 - 2y$, $e^x = \dfrac{1 + 2y}{1 - y}$. Serve $\dfrac{1 + 2y}{1 - y} > 0$, cioè $-\tfrac{1}{2} < y < 1$: è l'immagine di $f$. Quindi $f^{-1}(y) = \ln\dfrac{1 + 2y}{1 - y}$ su $\left(-\tfrac{1}{2}, 1\right)$.

---

!!! note "Vedi anche"
    [Funzioni elementari](08-funzioni-elementari.md) — logaritmi, radici e funzioni trigonometriche inverse come inverse di funzioni rese iniettive.
