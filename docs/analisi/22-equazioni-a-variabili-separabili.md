# Equazioni a variabili separabili

Sono le equazioni del primo ordine in cui la derivata si spezza nel prodotto di un pezzo che dipende solo da $x$ e di uno che dipende solo da $y$. Si risolvono riducendole a due integrazioni, e sono anche il punto di partenza per le equazioni lineari del capitolo successivo.

!!! note "Prerequisiti"
    [Equazioni differenziali: introduzione](21-equazioni-differenziali.md) · [Primitive e metodi di integrazione](17-primitive.md) · [Integrazione delle funzioni razionali](18-integrazione-funzioni-razionali.md)

---

## 1. Definizione

!!! tip "Da ricordare"
    Un'equazione **a variabili separabili** è un'equazione del primo ordine della forma

    $$
    y' = h(x)\,g(y),
    $$

    con $h \in C(I)$ e $g \in C(J)$, dove $I$ e $J$ sono intervalli contenuti rispettivamente nel dominio di $h$ e in quello di $g$.

Le ipotesi dicono solo che $h$ e $g$ sono continue su quegli intervalli. Per l'unicità della soluzione (sezione 4) servirà qualcosa in più su $g$.

**Come riconoscerle.** Bisogna riuscire a scrivere il secondo membro come prodotto «funzione di $x$ per funzione di $y$».

- $y' = e^{2x + y}$: sì, perché $e^{2x + y} = e^{2x}\,e^{y}$.
- $y' = xy + x$: sì, perché $xy + x = x\,(y + 1)$.
- $y' = \cos(xy)$ e $y' = x + y$: no, non si spezzano in un prodotto di questo tipo.

---

## 2. Il metodo e perché funziona

### 2.1 Primo passo: le soluzioni costanti

Se $\bar y \in J$ è uno zero di $g$, cioè $g(\bar y) = 0$, la funzione costante $y(x) = \bar y$ ha derivata nulla e rende nullo anche il secondo membro: è una soluzione su tutto $I$. Si chiama **soluzione stazionaria** (o costante).

!!! tip "Da ricordare"
    Ogni zero $\bar y$ di $g$ dà una soluzione costante $y(x) = \bar y$, $x \in I$. Vanno cercate **prima** di dividere per $g(y)$, altrimenti si perdono.

**Esempio.** $y' = (y^2 - 4)\ln(x + 2)$, con $h(x) = \ln(x + 2)$ continua su $I = (-2, +\infty)$ e $g(y) = y^2 - 4$ continua su $J = \mathbb{R}$. Da $y^2 - 4 = 0$ si ottengono le soluzioni costanti $y(x) = 2$ e $y(x) = -2$ per ogni $x \in I$.

### 2.2 Secondo passo: dove $g$ non si annulla

Si sceglie un intervallo $J' \subseteq J$ che non contiene zeri di $g$. Nell'esempio le scelte possibili sono $(-\infty, -2)$, $(-2, 2)$ e $(2, +\infty)$: gli zeri di $g$ restano fuori.

Su $J'$ la funzione $\frac{1}{g}$ è continua (rapporto di funzioni continue con denominatore mai nullo), quindi ha una primitiva $G$:

$$
G'(y) = \frac{1}{g(y)} \qquad \forall y \in J'.
$$

!!! tip "Da ricordare"
    $G$ è **strettamente monotona** su $J'$, quindi invertibile.

*Dimostrazione.* $G'= \frac{1}{g}$ è continua e non si annulla mai su $J'$. Se cambiasse segno, per il teorema degli zeri si annullerebbe in qualche punto fra un valore positivo e uno negativo, contro l'ipotesi. Quindi $G'$ ha segno costante su $J'$, e $G$ è strettamente crescente o strettamente decrescente. $\square$

### 2.3 Terzo passo: integrare

Sia $y(x)$ una soluzione con valori in $J'$ per $x$ in un intervallo $I' \subseteq I$. Per la derivata della funzione composta

$$
\frac{d}{dx}\,G\big(y(x)\big) = G'\big(y(x)\big)\,y'(x) = \frac{y'(x)}{g\big(y(x)\big)} = h(x) \qquad \forall x \in I'.
$$

Se $H$ è una primitiva di $h$ (esiste perché $h$ è continua), le funzioni $G(y(x))$ e $H(x)$ hanno la stessa derivata sull'intervallo $I'$, quindi differiscono per una costante:

$$
G\big(y(x)\big) = H(x) + C.
$$

Poiché $G$ è invertibile:

!!! tip "Da ricordare"
    $$
    y(x) = G^{-1}\big(H(x) + C\big), \qquad x \in I' \subseteq I,
    $$

    dove $G$ è una primitiva di $\frac{1}{g}$ su $J'$, $H$ una primitiva di $h$ e $C$ una costante. Viceversa, derivando si verifica che ogni funzione di questa forma è soluzione, finché $H(x) + C$ resta nell'immagine di $G$.

### 2.4 In pratica

Il ragionamento si riassume in uno schema veloce, scrivendo $y' = \frac{dy}{dx}$ e trattando $dy$ e $dx$ come se si potessero separare:

1. si cercano le soluzioni costanti, risolvendo $g(y) = 0$;
2. per $g(y) \neq 0$ si dividono le variabili:

    $$
    \frac{dy}{dx} = h(x)\,g(y) \quad\Longrightarrow\quad \frac{dy}{g(y)} = h(x)\,dx;
    $$

3. si integra a sinistra in $y$ e a destra in $x$, con **una sola** costante:

    $$
    \int\frac{dy}{g(y)} = \int h(x)\,dx \quad\Longrightarrow\quad G(y) = H(x) + C;
    $$

4. se possibile, si ricava $y$ in funzione di $x$.

!!! warning "Attenzione"
    Il passaggio con $dy$ e $dx$ «separati» è solo una scorciatoia di scrittura: quello che lo giustifica è la derivata della funzione composta della sezione 2.3.

### Esempio svolto: integrale generale

**Testo.** Trovare tutte le soluzioni di $y' = y^2\,(1 + \ln x)$.

**Svolgimento.**

1. $h(x) = 1 + \ln x$ è continua su $I = (0, +\infty)$; $g(y) = y^2$ è continua su $\mathbb{R}$.
2. Soluzione costante: $y^2 = 0$, cioè $y(x) = 0$ per ogni $x > 0$.
3. Per $y \neq 0$, cioè con $J' = (-\infty, 0)$ oppure $J' = (0, +\infty)$:

    $$
    \int\frac{dy}{y^2} = \int(1 + \ln x)\,dx \quad\Longrightarrow\quad -\frac{1}{y} = x\ln x + C,
    $$

    perché $\frac{d}{dx}(x\ln x) = \ln x + 1$.

4. Ricavando $y$:

    $$
    y(x) = -\frac{1}{x\ln x + C}, \qquad C \in \mathbb{R}.
    $$

**Risultato.** Le soluzioni sono $y = 0$ e le funzioni $y = -\dfrac{1}{x\ln x + C}$, ciascuna considerata su un intervallo contenuto in $(0, +\infty)$ in cui $x\ln x + C \neq 0$.

!!! warning "Attenzione"
    Una soluzione vive su un **intervallo**. Il dominio della formula finale può essere più grande (o fatto di più pezzi): per esempio con $C = 0$ la formula $-\frac{1}{x\ln x}$ ha senso su $(0, 1) \cup (1, +\infty)$, che non è un intervallo, e ci sono due soluzioni diverse, una su $(0, 1)$ e una su $(1, +\infty)$. Inoltre $x$ non può uscire da $I = (0, +\infty)$, dove l'equazione stessa ha senso.

---

## 3. Il problema di Cauchy

Aggiungendo una condizione iniziale si ottiene

$$
\begin{cases}
y' = h(x)\,g(y) \\
y(x_0) = y_0
\end{cases}
\qquad h \in C(I),\ g \in C(J),\ x_0 \in I,\ y_0 \in J.
$$

La costante $C$ si fissa imponendo $y(x_0) = y_0$. Se $g(y_0) = 0$, una soluzione è quella costante $y = y_0$; se $g$ è di classe $C^1$ è anche l'unica (si veda il paragrafo seguente).

---

## 4. Esistenza e unicità

!!! tip "Teorema di esistenza e unicità locale"
    Se $h \in C(I)$, $g \in C^1(J)$, $x_0 \in I$ e $y_0 \in J$, allora esiste un intervallo $I' \subseteq I$ contenente $x_0$ su cui il problema di Cauchy ha **una e una sola** soluzione.

L'ipotesi in più rispetto alla sezione 1 è che $g$ sia **derivabile con derivata continua**. La soluzione esiste solo **vicino a** $x_0$: può smettere di esistere prima della fine di $I$ (per esempio perché va all'infinito).

L'intervallo più grande su cui la soluzione è definita si chiama **intervallo massimale**.

Conseguenza importante: i grafici di due soluzioni diverse della stessa equazione **non si intersecano mai**. Se si toccassero in un punto $(x_1, y_1)$, sarebbero due soluzioni distinte dello stesso problema di Cauchy con dato $y(x_1) = y_1$.

!!! tip "Da ricordare"
    Se $g \in C^1$, una soluzione che parte fra due soluzioni costanti resta sempre strettamente fra esse; una che parte sopra (o sotto) tutte le soluzioni costanti resta sopra (o sotto). Le soluzioni costanti fanno da **barriere**.

!!! info "Approfondimento"
    Senza l'ipotesi $g \in C^1$ l'unicità può mancare. Il problema $y' = 2\sqrt{|y|}$, $y(0) = 0$ ha $g(y) = 2\sqrt{|y|}$ continua ma non derivabile in $0$, e ha almeno due soluzioni su $\mathbb{R}$: $y(x) = 0$ e $y(x) = x\,|x|$ (infatti $\frac{d}{dx}\,x|x| = 2|x| = 2\sqrt{|x\,|x||}$).

### Esempio svolto 1

**Testo.** Risolvere

$$
\begin{cases}
y' = \dfrac{2\,(y - y^2)}{x} \\[2mm]
y(1) = 2
\end{cases}
$$

**Svolgimento.**

1. **Ipotesi.** $h(x) = \frac{2}{x}$ è continua su $(-\infty, 0) \cup (0, +\infty)$; serve un intervallo che contenga $x_0 = 1$, quindi $I = (0, +\infty)$. $g(y) = y - y^2$ è un polinomio, quindi $g \in C^1(\mathbb{R})$. Il teorema garantisce una e una sola soluzione su un intervallo $I' \subseteq I$ che contiene $1$.
2. **Soluzioni costanti.** $y - y^2 = y(1 - y) = 0$ dà $y = 0$ e $y = 1$. Sono soluzioni dell'equazione, **non** del problema di Cauchy, perché non valgono $2$ in $x = 1$.
3. **Dove sta la soluzione.** Il punto iniziale $(1, 2)$ è sopra la retta $y = 1$, e il grafico non può attraversare quella retta: la soluzione resta sempre maggiore di $1$. Si lavora quindi con $J' = (1, +\infty)$. In più, per $x > 0$ e $y > 1$ si ha $y' < 0$: la soluzione è decrescente.
4. **Separazione.** Con i fratti semplici $\frac{1}{y(1 - y)} = \frac{1}{y} + \frac{1}{1 - y}$:

    $$
    \int\left(\frac{1}{y} + \frac{1}{1 - y}\right)dy = \int\frac{2}{x}\,dx
    \quad\Longrightarrow\quad
    \ln|y| - \ln|1 - y| = 2\ln|x| + C_1.
    $$

    Su $I$ vale $x > 0$, quindi $\ln|x| = \ln x$.

5. **Togliere i logaritmi.** $\ln\left|\dfrac{y}{y - 1}\right| = \ln x^2 + C_1$, e passando agli esponenziali

    $$
    \frac{y}{y - 1} = k\,x^2, \qquad k = \pm e^{C_1} \neq 0.
    $$

    Per $y > 1$ il primo membro è positivo, quindi $k > 0$.

6. **Condizione iniziale.** In $x = 1$: $\frac{2}{1} = k$, cioè $k = 2$.
7. **Ricavare $y$.** $y = 2x^2(y - 1)$, cioè $y\,(2x^2 - 1) = 2x^2$:

    $$
    y(x) = \frac{2x^2}{2x^2 - 1}.
    $$

8. **Intervallo massimale.** La formula ha senso per $x \neq \pm\frac{1}{\sqrt 2}$. Dentro $I = (0, +\infty)$, l'intervallo che contiene $1$ è $\left(\frac{1}{\sqrt 2}, +\infty\right)$.

**Risultato.** $y(x) = \dfrac{2x^2}{2x^2 - 1}$ su $\left(\dfrac{1}{\sqrt 2}, +\infty\right)$. È decrescente, tende a $+\infty$ per $x \to \frac{1}{\sqrt 2}^{\,+}$ e a $1$ per $x \to +\infty$, sempre sopra la barriera $y = 1$.

<figure>
<svg viewBox="0 0 420 260" width="420" role="img" aria-label="Soluzione del problema di Cauchy y' = 2(y − y²)/x, y(1) = 2" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="214.9" x2="400.0" y2="214.9" stroke-width="1"/>
    <line x1="56.2" y1="240.0" x2="56.2" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 394.0 210.9 L 400.0 214.9 L 394.0 218.9"/>
    <path stroke-width="1" d="M 52.2 24.0 L 56.2 18.0 L 60.2 24.0"/>
    <line x1="22.0" y1="176.3" x2="398.0" y2="176.3" stroke-width="1.2" stroke-dasharray="6 4"/>
    <line x1="116.6" y1="22.0" x2="116.6" y2="238.0" stroke-width="1" stroke-dasharray="2 3"/>
    <path stroke-width="2.2" d="M 124.4 34.9 L 125.1 47.4 L 125.8 57.9 L 126.5 67.0 L 127.2 74.8 L 127.9 81.6 L 128.6 87.7 L 129.3 93.0 L 130.0 97.8 L 130.7 102.1 L 131.4 106.0 L 132.1 109.6 L 132.8 112.8 L 133.5 115.8 L 134.2 118.5 L 134.9 121.0 L 135.6 123.3 L 136.3 125.4 L 137.0 127.4 L 137.7 129.3 L 138.4 131.0 L 139.1 132.7 L 139.8 134.2 L 140.5 135.6 L 141.2 137.0 L 141.9 138.3 L 142.6 139.5 L 143.3 140.6 L 144.1 141.7 L 144.8 142.7 L 145.5 143.7 L 146.2 144.6 L 146.9 145.5 L 147.6 146.3 L 148.3 147.1 L 149.0 147.9 L 149.7 148.6 L 150.4 149.3 L 151.1 150.0 L 151.8 150.6 L 152.5 151.2 L 153.2 151.8 L 153.9 152.4 L 154.6 153.0 L 155.3 153.5 L 156.0 154.0 L 156.7 154.5 L 157.4 154.9 L 158.1 155.4 L 158.8 155.8 L 159.5 156.2 L 160.2 156.7 L 160.9 157.1 L 161.6 157.4 L 162.3 157.8 L 163.0 158.2 L 163.7 158.5 L 164.5 158.8 L 165.2 159.2 L 165.9 159.5 L 166.6 159.8 L 167.3 160.1 L 168.0 160.4 L 168.7 160.6 L 169.4 160.9 L 170.1 161.2 L 170.8 161.4 L 171.5 161.7 L 172.2 161.9 L 172.9 162.2 L 173.6 162.4 L 174.3 162.6 L 175.0 162.8 L 175.7 163.0 L 176.4 163.2 L 177.1 163.5 L 177.8 163.6 L 178.5 163.8 L 179.2 164.0 L 179.9 164.2 L 180.6 164.4 L 181.3 164.6 L 182.0 164.7 L 182.7 164.9 L 183.4 165.1 L 184.1 165.2 L 184.9 165.4 L 185.6 165.5 L 186.3 165.7 L 187.0 165.8 L 187.7 166.0 L 188.4 166.1 L 189.1 166.2 L 189.8 166.4 L 190.5 166.5 L 191.2 166.6 L 191.9 166.7 L 192.6 166.9 L 193.3 167.0 L 194.0 167.1 L 194.7 167.2 L 195.4 167.3 L 196.1 167.4 L 196.8 167.6 L 197.5 167.7 L 198.2 167.8 L 198.9 167.9 L 199.6 168.0 L 200.3 168.1 L 201.0 168.2 L 201.7 168.3 L 202.4 168.3 L 203.1 168.4 L 203.8 168.5 L 204.5 168.6 L 205.3 168.7 L 206.0 168.8 L 206.7 168.9 L 207.4 169.0 L 208.1 169.0 L 208.8 169.1 L 209.5 169.2 L 210.2 169.3 L 210.9 169.3 L 211.6 169.4 L 212.3 169.5 L 213.0 169.6 L 213.7 169.6 L 214.4 169.7 L 215.1 169.8 L 215.8 169.8 L 216.5 169.9 L 217.2 170.0 L 217.9 170.0 L 218.6 170.1 L 219.3 170.2 L 220.0 170.2 L 220.7 170.3 L 221.4 170.3 L 222.1 170.4 L 222.8 170.4 L 223.5 170.5 L 224.2 170.6 L 224.9 170.6 L 225.7 170.7 L 226.4 170.7 L 227.1 170.8 L 227.8 170.8 L 228.5 170.9 L 229.2 170.9 L 229.9 171.0 L 230.6 171.0 L 231.3 171.1 L 232.0 171.1 L 232.7 171.2 L 233.4 171.2 L 234.1 171.3 L 234.8 171.3 L 235.5 171.3 L 236.2 171.4 L 236.9 171.4 L 237.6 171.5 L 238.3 171.5 L 239.0 171.6 L 239.7 171.6 L 240.4 171.6 L 241.1 171.7 L 241.8 171.7 L 242.5 171.8 L 243.2 171.8 L 243.9 171.8 L 244.6 171.9 L 245.3 171.9 L 246.1 171.9 L 246.8 172.0 L 247.5 172.0 L 248.2 172.0 L 248.9 172.1 L 249.6 172.1 L 250.3 172.1 L 251.0 172.2 L 251.7 172.2 L 252.4 172.2 L 253.1 172.3 L 253.8 172.3 L 254.5 172.3 L 255.2 172.4 L 255.9 172.4 L 256.6 172.4 L 257.3 172.5 L 258.0 172.5 L 258.7 172.5 L 259.4 172.5 L 260.1 172.6 L 260.8 172.6 L 261.5 172.6 L 262.2 172.7 L 262.9 172.7 L 263.6 172.7 L 264.3 172.7 L 265.0 172.8 L 265.7 172.8 L 266.5 172.8 L 267.2 172.8 L 267.9 172.9 L 268.6 172.9 L 269.3 172.9 L 270.0 172.9 L 270.7 173.0 L 271.4 173.0 L 272.1 173.0 L 272.8 173.0 L 273.5 173.1 L 274.2 173.1 L 274.9 173.1 L 275.6 173.1 L 276.3 173.1 L 277.0 173.2 L 277.7 173.2 L 278.4 173.2 L 279.1 173.2 L 279.8 173.2 L 280.5 173.3 L 281.2 173.3 L 281.9 173.3 L 282.6 173.3 L 283.3 173.3 L 284.0 173.4 L 284.7 173.4 L 285.4 173.4 L 286.1 173.4 L 286.9 173.4 L 287.6 173.5 L 288.3 173.5 L 289.0 173.5 L 289.7 173.5 L 290.4 173.5 L 291.1 173.6 L 291.8 173.6 L 292.5 173.6 L 293.2 173.6 L 293.9 173.6 L 294.6 173.6 L 295.3 173.7 L 296.0 173.7 L 296.7 173.7 L 297.4 173.7 L 298.1 173.7 L 298.8 173.7 L 299.5 173.8 L 300.2 173.8 L 300.9 173.8 L 301.6 173.8 L 302.3 173.8 L 303.0 173.8 L 303.7 173.8 L 304.4 173.9 L 305.1 173.9 L 305.8 173.9 L 306.6 173.9 L 307.3 173.9 L 308.0 173.9 L 308.7 173.9 L 309.4 174.0 L 310.1 174.0 L 310.8 174.0 L 311.5 174.0 L 312.2 174.0 L 312.9 174.0 L 313.6 174.0 L 314.3 174.0 L 315.0 174.1 L 315.7 174.1 L 316.4 174.1 L 317.1 174.1 L 317.8 174.1 L 318.5 174.1 L 319.2 174.1 L 319.9 174.1 L 320.6 174.2 L 321.3 174.2 L 322.0 174.2 L 322.7 174.2 L 323.4 174.2 L 324.1 174.2 L 324.8 174.2 L 325.5 174.2 L 326.2 174.3 L 327.0 174.3 L 327.7 174.3 L 328.4 174.3 L 329.1 174.3 L 329.8 174.3 L 330.5 174.3 L 331.2 174.3 L 331.9 174.3 L 332.6 174.3 L 333.3 174.4 L 334.0 174.4 L 334.7 174.4 L 335.4 174.4 L 336.1 174.4 L 336.8 174.4 L 337.5 174.4 L 338.2 174.4 L 338.9 174.4 L 339.6 174.4 L 340.3 174.5 L 341.0 174.5 L 341.7 174.5 L 342.4 174.5 L 343.1 174.5 L 343.8 174.5 L 344.5 174.5 L 345.2 174.5 L 345.9 174.5 L 346.6 174.5 L 347.4 174.5 L 348.1 174.6 L 348.8 174.6 L 349.5 174.6 L 350.2 174.6 L 350.9 174.6 L 351.6 174.6 L 352.3 174.6 L 353.0 174.6 L 353.7 174.6 L 354.4 174.6 L 355.1 174.6 L 355.8 174.7 L 356.5 174.7 L 357.2 174.7 L 357.9 174.7 L 358.6 174.7 L 359.3 174.7 L 360.0 174.7 L 360.7 174.7 L 361.4 174.7 L 362.1 174.7 L 362.8 174.7 L 363.5 174.7 L 364.2 174.7 L 364.9 174.7 L 365.6 174.8 L 366.3 174.8 L 367.0 174.8 L 367.8 174.8 L 368.5 174.8 L 369.2 174.8 L 369.9 174.8 L 370.6 174.8 L 371.3 174.8 L 372.0 174.8 L 372.7 174.8 L 373.4 174.8 L 374.1 174.8 L 374.8 174.8 L 375.5 174.9 L 376.2 174.9 L 376.9 174.9 L 377.6 174.9 L 378.3 174.9 L 379.0 174.9 L 379.7 174.9 L 380.4 174.9 L 381.1 174.9 L 381.8 174.9 L 382.5 174.9 L 383.2 174.9 L 383.9 174.9 L 384.6 174.9 L 385.3 174.9 L 386.0 174.9 L 386.7 175.0 L 387.4 175.0 L 388.2 175.0 L 388.9 175.0 L 389.6 175.0 L 390.3 175.0 L 391.0 175.0 L 391.7 175.0 L 392.4 175.0 L 393.1 175.0 L 393.8 175.0 L 394.5 175.0 L 395.2 175.0 L 395.9 175.0 L 396.6 175.0 L 397.3 175.0 L 398.0 175.0"/>
    <circle cx="141.6" cy="137.7" r="3.5" fill="currentColor" stroke-width="1.5"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="392.0" y="230.9">x</text>
    <text x="62.2" y="24.0">y</text>
    <text x="141.6" y="228.9" text-anchor="middle" font-size="11">1</text>
    <text x="113.6" y="228.9" text-anchor="end" font-size="11">1/√2</text>
    <text x="50.2" y="173.3" text-anchor="end" font-size="11">1</text>
    <text x="50.2" y="141.7" text-anchor="end" font-size="11">2</text>
    <text x="363.8" y="170.3" text-anchor="middle" font-size="11">y = 1</text>
    <text x="363.8" y="208.9" text-anchor="middle" font-size="11">y = 0</text>
    <text x="149.6" y="133.7" text-anchor="start" font-size="11">(1, 2)</text>
  </g>
</svg>
<figcaption>La soluzione y = 2x²/(2x² − 1) sull'intervallo massimale (1/√2, +∞): parte da +∞ vicino a 1/√2, passa per (1, 2) e scende verso la soluzione costante y = 1 senza mai toccarla. Anche y = 0 è una soluzione costante (coincide con l'asse x).</figcaption>
</figure>

### Esempio svolto 2

**Testo.** Risolvere

$$
\begin{cases}
y' = x\,(y - 1)(y - 3) \\
y(0) = 4
\end{cases}
$$

**Svolgimento.**

1. **Ipotesi.** $h(x) = x$ è continua su $I = \mathbb{R}$; $g(y) = (y - 1)(y - 3)$ è un polinomio, quindi $g \in C^1(\mathbb{R})$. Esiste una e una sola soluzione vicino a $x_0 = 0$.
2. **Soluzioni costanti.** $y = 1$ e $y = 3$.
3. **Studio qualitativo.** Il dato $y(0) = 4$ è sopra la barriera $y = 3$, quindi la soluzione resta maggiore di $3$ e lì $(y - 1)(y - 3) > 0$. Il segno di $y'$ è quindi quello di $x$: la soluzione **decresce** per $x < 0$ e **cresce** per $x > 0$, con minimo $4$ in $x = 0$. Si lavora con $J' = (3, +\infty)$.

    Con un dato diverso il comportamento cambia: per esempio con $y(0) = 2$ la soluzione resta fra $1$ e $3$, dove $(y - 1)(y - 3) < 0$, e quindi cresce per $x < 0$ e decresce per $x > 0$.

4. **Separazione.** Fratti semplici: $\dfrac{1}{(y - 1)(y - 3)} = \dfrac{1}{2}\left(\dfrac{1}{y - 3} - \dfrac{1}{y - 1}\right)$, quindi

    $$
    \frac{1}{2}\ln\left|\frac{y - 3}{y - 1}\right| = \frac{x^2}{2} + C_1
    \quad\Longrightarrow\quad
    \ln\left|\frac{y - 3}{y - 1}\right| = x^2 + C_2, \qquad C_2 = 2C_1.
    $$

5. **Togliere i logaritmi.**

    $$
    \frac{y - 3}{y - 1} = k\,e^{x^2}, \qquad k = \pm e^{C_2} \neq 0.
    $$

6. **Integrale generale.** Da $y - 3 = k\,e^{x^2}(y - 1)$ si ricava $y\,(1 - k\,e^{x^2}) = 3 - k\,e^{x^2}$:

    $$
    y(x) = \frac{3 - k\,e^{x^2}}{1 - k\,e^{x^2}}.
    $$

7. **Condizione iniziale.** $y(0) = \dfrac{3 - k}{1 - k} = 4$ dà $3 - k = 4 - 4k$, cioè $k = \dfrac{1}{3}$. Moltiplicando numeratore e denominatore per $3$:

    $$
    y(x) = \frac{9 - e^{x^2}}{3 - e^{x^2}}.
    $$

8. **Intervallo massimale.** Il denominatore si annulla per $e^{x^2} = 3$, cioè $x^2 = \ln 3$, $x = \pm\sqrt{\ln 3}$. L'intervallo che contiene $0$ è $I' = \left(-\sqrt{\ln 3},\ \sqrt{\ln 3}\right)$.

**Risultato.** $y(x) = \dfrac{9 - e^{x^2}}{3 - e^{x^2}}$ su $\left(-\sqrt{\ln 3},\ \sqrt{\ln 3}\right)$, con valori in $[4, +\infty)$: vale $4$ in $0$ e tende a $+\infty$ agli estremi.

!!! info "Approfondimento"
    La stessa equazione con il dato $y(0) = 0$ (sotto entrambe le barriere) dà $\frac{3 - k}{1 - k} = 0$, cioè $k = 3$:

    $$
    y(x) = \frac{3 - 3e^{x^2}}{1 - 3e^{x^2}} = \frac{3\,(e^{x^2} - 1)}{3e^{x^2} - 1}.
    $$

    Ora il denominatore è sempre almeno $2$, quindi l'intervallo massimale è **tutto** $\mathbb{R}$, e la soluzione resta in $[0, 1)$, avvicinandosi a $1$ per $x \to \pm\infty$. Cambiando il dato iniziale cambiano la costante $k$, l'intervallo di esistenza e l'insieme dei valori.

    Nella formula dell'integrale generale, $k = 0$ restituisce la soluzione costante $y = 3$, che quindi non va persa; la soluzione $y = 1$ invece non corrisponde a nessun valore di $k$ e va ricordata a parte.

<figure>
<svg viewBox="0 0 420 280" width="420" role="img" aria-label="Soluzioni di y' = x(y − 1)(y − 3) con y(0) = 4 e y(0) = 0" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="22.0" y1="238.7" x2="400.0" y2="238.7" stroke-width="1"/>
    <line x1="210.0" y1="260.0" x2="210.0" y2="18.0" stroke-width="1"/>
    <path stroke-width="1" d="M 394.0 234.7 L 400.0 238.7 L 394.0 242.7"/>
    <path stroke-width="1" d="M 206.0 24.0 L 210.0 18.0 L 214.0 24.0"/>
    <line x1="22.0" y1="214.7" x2="398.0" y2="214.7" stroke-width="1.2" stroke-dasharray="6 4"/>
    <line x1="22.0" y1="166.5" x2="398.0" y2="166.5" stroke-width="1.2" stroke-dasharray="6 4"/>
    <line x1="134.2" y1="22.0" x2="134.2" y2="258.0" stroke-width="1" stroke-dasharray="2 3"/>
    <line x1="285.8" y1="22.0" x2="285.8" y2="258.0" stroke-width="1" stroke-dasharray="2 3"/>
    <path stroke-width="2.2" d="M 145.1 24.7 L 145.3 28.2 L 145.6 31.4 L 145.8 34.6 L 146.1 37.6 L 146.3 40.4 L 146.6 43.2 L 146.8 45.8 L 147.1 48.3 L 147.4 50.8 L 147.6 53.1 L 147.9 55.4 L 148.1 57.5 L 148.4 59.6 L 148.6 61.6 L 148.9 63.6 L 149.1 65.4 L 149.4 67.3 L 149.6 69.0 L 149.9 70.7 L 150.1 72.3 L 150.4 73.9 L 150.6 75.4 L 150.9 76.9 L 151.1 78.4 L 151.4 79.8 L 151.6 81.1 L 151.9 82.4 L 152.2 83.7 L 152.4 85.0 L 152.7 86.2 L 152.9 87.3 L 153.2 88.5 L 153.4 89.6 L 153.7 90.7 L 153.9 91.7 L 154.2 92.7 L 154.4 93.7 L 154.7 94.7 L 154.9 95.6 L 155.2 96.5 L 155.4 97.4 L 155.7 98.3 L 155.9 99.2 L 156.2 100.0 L 156.4 100.8 L 156.7 101.6 L 157.0 102.4 L 157.2 103.1 L 157.5 103.9 L 157.7 104.6 L 158.0 105.3 L 158.2 106.0 L 158.5 106.7 L 158.7 107.3 L 159.0 108.0 L 159.2 108.6 L 159.5 109.2 L 159.7 109.8 L 160.0 110.4 L 160.2 111.0 L 160.5 111.6 L 160.7 112.1 L 161.0 112.7 L 161.2 113.2 L 161.5 113.7 L 161.8 114.3 L 162.0 114.8 L 162.3 115.2 L 162.5 115.7 L 162.8 116.2 L 163.0 116.7 L 163.3 117.1 L 163.5 117.6 L 163.8 118.0 L 164.0 118.4 L 164.3 118.9 L 164.5 119.3 L 164.8 119.7 L 165.0 120.1 L 165.3 120.5 L 165.5 120.9 L 165.8 121.2 L 166.0 121.6 L 166.3 122.0 L 166.6 122.3 L 166.8 122.7 L 167.1 123.0 L 167.3 123.4 L 167.6 123.7 L 167.8 124.0 L 168.1 124.4 L 168.3 124.7 L 168.6 125.0 L 168.8 125.3 L 169.1 125.6 L 169.3 125.9 L 169.6 126.2 L 169.8 126.5 L 170.1 126.8 L 170.3 127.0 L 170.6 127.3 L 170.8 127.6 L 171.1 127.8 L 171.4 128.1 L 171.6 128.4 L 171.9 128.6 L 172.1 128.9 L 172.4 129.1 L 172.6 129.3 L 172.9 129.6 L 173.1 129.8 L 173.4 130.0 L 173.6 130.3 L 173.9 130.5 L 174.1 130.7 L 174.4 130.9 L 174.6 131.1 L 174.9 131.3 L 175.1 131.5 L 175.4 131.7 L 175.6 131.9 L 175.9 132.1 L 176.2 132.3 L 176.4 132.5 L 176.7 132.7 L 176.9 132.9 L 177.2 133.1 L 177.4 133.2 L 177.7 133.4 L 177.9 133.6 L 178.2 133.8 L 178.4 133.9 L 178.7 134.1 L 178.9 134.3 L 179.2 134.4 L 179.4 134.6 L 179.7 134.7 L 179.9 134.9 L 180.2 135.0 L 180.4 135.2 L 180.7 135.3 L 181.0 135.5 L 181.2 135.6 L 181.5 135.8 L 181.7 135.9 L 182.0 136.0 L 182.2 136.2 L 182.5 136.3 L 182.7 136.4 L 183.0 136.6 L 183.2 136.7 L 183.5 136.8 L 183.7 136.9 L 184.0 137.0 L 184.2 137.2 L 184.5 137.3 L 184.7 137.4 L 185.0 137.5 L 185.2 137.6 L 185.5 137.7 L 185.7 137.8 L 186.0 137.9 L 186.3 138.0 L 186.5 138.1 L 186.8 138.3 L 187.0 138.4 L 187.3 138.4 L 187.5 138.5 L 187.8 138.6 L 188.0 138.7 L 188.3 138.8 L 188.5 138.9 L 188.8 139.0 L 189.0 139.1 L 189.3 139.2 L 189.5 139.3 L 189.8 139.3 L 190.0 139.4 L 190.3 139.5 L 190.5 139.6 L 190.8 139.7 L 191.1 139.7 L 191.3 139.8 L 191.6 139.9 L 191.8 140.0 L 192.1 140.0 L 192.3 140.1 L 192.6 140.2 L 192.8 140.2 L 193.1 140.3 L 193.3 140.4 L 193.6 140.4 L 193.8 140.5 L 194.1 140.6 L 194.3 140.6 L 194.6 140.7 L 194.8 140.7 L 195.1 140.8 L 195.3 140.9 L 195.6 140.9 L 195.9 141.0 L 196.1 141.0 L 196.4 141.1 L 196.6 141.1 L 196.9 141.2 L 197.1 141.2 L 197.4 141.3 L 197.6 141.3 L 197.9 141.4 L 198.1 141.4 L 198.4 141.5 L 198.6 141.5 L 198.9 141.5 L 199.1 141.6 L 199.4 141.6 L 199.6 141.7 L 199.9 141.7 L 200.1 141.7 L 200.4 141.8 L 200.7 141.8 L 200.9 141.8 L 201.2 141.9 L 201.4 141.9 L 201.7 141.9 L 201.9 142.0 L 202.2 142.0 L 202.4 142.0 L 202.7 142.0 L 202.9 142.1 L 203.2 142.1 L 203.4 142.1 L 203.7 142.1 L 203.9 142.2 L 204.2 142.2 L 204.4 142.2 L 204.7 142.2 L 204.9 142.2 L 205.2 142.2 L 205.5 142.3 L 205.7 142.3 L 206.0 142.3 L 206.2 142.3 L 206.5 142.3 L 206.7 142.3 L 207.0 142.3 L 207.2 142.4 L 207.5 142.4 L 207.7 142.4 L 208.0 142.4 L 208.2 142.4 L 208.5 142.4 L 208.7 142.4 L 209.0 142.4 L 209.2 142.4 L 209.5 142.4 L 209.7 142.4 L 210.0 142.4 L 210.3 142.4 L 210.5 142.4 L 210.8 142.4 L 211.0 142.4 L 211.3 142.4 L 211.5 142.4 L 211.8 142.4 L 212.0 142.4 L 212.3 142.4 L 212.5 142.4 L 212.8 142.4 L 213.0 142.3 L 213.3 142.3 L 213.5 142.3 L 213.8 142.3 L 214.0 142.3 L 214.3 142.3 L 214.5 142.3 L 214.8 142.2 L 215.1 142.2 L 215.3 142.2 L 215.6 142.2 L 215.8 142.2 L 216.1 142.2 L 216.3 142.1 L 216.6 142.1 L 216.8 142.1 L 217.1 142.1 L 217.3 142.0 L 217.6 142.0 L 217.8 142.0 L 218.1 142.0 L 218.3 141.9 L 218.6 141.9 L 218.8 141.9 L 219.1 141.8 L 219.3 141.8 L 219.6 141.8 L 219.9 141.7 L 220.1 141.7 L 220.4 141.7 L 220.6 141.6 L 220.9 141.6 L 221.1 141.5 L 221.4 141.5 L 221.6 141.5 L 221.9 141.4 L 222.1 141.4 L 222.4 141.3 L 222.6 141.3 L 222.9 141.2 L 223.1 141.2 L 223.4 141.1 L 223.6 141.1 L 223.9 141.0 L 224.1 141.0 L 224.4 140.9 L 224.7 140.9 L 224.9 140.8 L 225.2 140.7 L 225.4 140.7 L 225.7 140.6 L 225.9 140.6 L 226.2 140.5 L 226.4 140.4 L 226.7 140.4 L 226.9 140.3 L 227.2 140.2 L 227.4 140.2 L 227.7 140.1 L 227.9 140.0 L 228.2 140.0 L 228.4 139.9 L 228.7 139.8 L 228.9 139.7 L 229.2 139.7 L 229.5 139.6 L 229.7 139.5 L 230.0 139.4 L 230.2 139.3 L 230.5 139.3 L 230.7 139.2 L 231.0 139.1 L 231.2 139.0 L 231.5 138.9 L 231.7 138.8 L 232.0 138.7 L 232.2 138.6 L 232.5 138.5 L 232.7 138.4 L 233.0 138.4 L 233.2 138.3 L 233.5 138.1 L 233.7 138.0 L 234.0 137.9 L 234.3 137.8 L 234.5 137.7 L 234.8 137.6 L 235.0 137.5 L 235.3 137.4 L 235.5 137.3 L 235.8 137.2 L 236.0 137.0 L 236.3 136.9 L 236.5 136.8 L 236.8 136.7 L 237.0 136.6 L 237.3 136.4 L 237.5 136.3 L 237.8 136.2 L 238.0 136.0 L 238.3 135.9 L 238.5 135.8 L 238.8 135.6 L 239.0 135.5 L 239.3 135.3 L 239.6 135.2 L 239.8 135.0 L 240.1 134.9 L 240.3 134.7 L 240.6 134.6 L 240.8 134.4 L 241.1 134.3 L 241.3 134.1 L 241.6 133.9 L 241.8 133.8 L 242.1 133.6 L 242.3 133.4 L 242.6 133.2 L 242.8 133.1 L 243.1 132.9 L 243.3 132.7 L 243.6 132.5 L 243.8 132.3 L 244.1 132.1 L 244.4 131.9 L 244.6 131.7 L 244.9 131.5 L 245.1 131.3 L 245.4 131.1 L 245.6 130.9 L 245.9 130.7 L 246.1 130.5 L 246.4 130.3 L 246.6 130.0 L 246.9 129.8 L 247.1 129.6 L 247.4 129.3 L 247.6 129.1 L 247.9 128.9 L 248.1 128.6 L 248.4 128.4 L 248.6 128.1 L 248.9 127.8 L 249.2 127.6 L 249.4 127.3 L 249.7 127.0 L 249.9 126.8 L 250.2 126.5 L 250.4 126.2 L 250.7 125.9 L 250.9 125.6 L 251.2 125.3 L 251.4 125.0 L 251.7 124.7 L 251.9 124.4 L 252.2 124.0 L 252.4 123.7 L 252.7 123.4 L 252.9 123.0 L 253.2 122.7 L 253.4 122.3 L 253.7 122.0 L 254.0 121.6 L 254.2 121.2 L 254.5 120.9 L 254.7 120.5 L 255.0 120.1 L 255.2 119.7 L 255.5 119.3 L 255.7 118.9 L 256.0 118.4 L 256.2 118.0 L 256.5 117.6 L 256.7 117.1 L 257.0 116.7 L 257.2 116.2 L 257.5 115.7 L 257.7 115.2 L 258.0 114.8 L 258.2 114.3 L 258.5 113.7 L 258.8 113.2 L 259.0 112.7 L 259.3 112.1 L 259.5 111.6 L 259.8 111.0 L 260.0 110.4 L 260.3 109.8 L 260.5 109.2 L 260.8 108.6 L 261.0 108.0 L 261.3 107.3 L 261.5 106.7 L 261.8 106.0 L 262.0 105.3 L 262.3 104.6 L 262.5 103.9 L 262.8 103.1 L 263.0 102.4 L 263.3 101.6 L 263.6 100.8 L 263.8 100.0 L 264.1 99.2 L 264.3 98.3 L 264.6 97.4 L 264.8 96.5 L 265.1 95.6 L 265.3 94.7 L 265.6 93.7 L 265.8 92.7 L 266.1 91.7 L 266.3 90.7 L 266.6 89.6 L 266.8 88.5 L 267.1 87.3 L 267.3 86.2 L 267.6 85.0 L 267.8 83.7 L 268.1 82.4 L 268.4 81.1 L 268.6 79.8 L 268.9 78.4 L 269.1 76.9 L 269.4 75.4 L 269.6 73.9 L 269.9 72.3 L 270.1 70.7 L 270.4 69.0 L 270.6 67.3 L 270.9 65.4 L 271.1 63.6 L 271.4 61.6 L 271.6 59.6 L 271.9 57.5 L 272.1 55.4 L 272.4 53.1 L 272.6 50.8 L 272.9 48.3 L 273.2 45.8 L 273.4 43.2 L 273.7 40.4 L 273.9 37.6 L 274.2 34.6 L 274.4 31.4 L 274.7 28.2 L 274.9 24.7"/>
    <path stroke-width="2.2" d="M 22.0 214.7 L 22.9 214.7 L 23.9 214.7 L 24.8 214.7 L 25.8 214.7 L 26.7 214.7 L 27.6 214.7 L 28.6 214.7 L 29.5 214.7 L 30.5 214.7 L 31.4 214.7 L 32.3 214.7 L 33.3 214.7 L 34.2 214.7 L 35.2 214.7 L 36.1 214.7 L 37.0 214.7 L 38.0 214.7 L 38.9 214.7 L 39.9 214.7 L 40.8 214.7 L 41.7 214.7 L 42.7 214.7 L 43.6 214.7 L 44.6 214.7 L 45.5 214.7 L 46.4 214.7 L 47.4 214.8 L 48.3 214.8 L 49.3 214.8 L 50.2 214.8 L 51.1 214.8 L 52.1 214.8 L 53.0 214.8 L 54.0 214.8 L 54.9 214.8 L 55.8 214.8 L 56.8 214.8 L 57.7 214.8 L 58.7 214.9 L 59.6 214.9 L 60.5 214.9 L 61.5 214.9 L 62.4 214.9 L 63.4 214.9 L 64.3 214.9 L 65.2 214.9 L 66.2 215.0 L 67.1 215.0 L 68.1 215.0 L 69.0 215.0 L 69.9 215.0 L 70.9 215.1 L 71.8 215.1 L 72.8 215.1 L 73.7 215.1 L 74.6 215.1 L 75.6 215.2 L 76.5 215.2 L 77.5 215.2 L 78.4 215.2 L 79.3 215.3 L 80.3 215.3 L 81.2 215.3 L 82.2 215.4 L 83.1 215.4 L 84.0 215.4 L 85.0 215.5 L 85.9 215.5 L 86.9 215.6 L 87.8 215.6 L 88.7 215.6 L 89.7 215.7 L 90.6 215.7 L 91.6 215.8 L 92.5 215.8 L 93.4 215.9 L 94.4 215.9 L 95.3 216.0 L 96.3 216.0 L 97.2 216.1 L 98.1 216.2 L 99.1 216.2 L 100.0 216.3 L 101.0 216.4 L 101.9 216.4 L 102.8 216.5 L 103.8 216.6 L 104.7 216.7 L 105.7 216.7 L 106.6 216.8 L 107.5 216.9 L 108.5 217.0 L 109.4 217.1 L 110.4 217.2 L 111.3 217.3 L 112.2 217.4 L 113.2 217.5 L 114.1 217.6 L 115.1 217.7 L 116.0 217.8 L 116.9 217.9 L 117.9 218.0 L 118.8 218.2 L 119.8 218.3 L 120.7 218.4 L 121.6 218.6 L 122.6 218.7 L 123.5 218.8 L 124.5 219.0 L 125.4 219.1 L 126.3 219.3 L 127.3 219.4 L 128.2 219.6 L 129.2 219.7 L 130.1 219.9 L 131.0 220.1 L 132.0 220.2 L 132.9 220.4 L 133.9 220.6 L 134.8 220.8 L 135.7 221.0 L 136.7 221.2 L 137.6 221.4 L 138.6 221.6 L 139.5 221.8 L 140.4 222.0 L 141.4 222.2 L 142.3 222.4 L 143.3 222.6 L 144.2 222.9 L 145.1 223.1 L 146.1 223.3 L 147.0 223.6 L 148.0 223.8 L 148.9 224.0 L 149.8 224.3 L 150.8 224.5 L 151.7 224.8 L 152.7 225.1 L 153.6 225.3 L 154.5 225.6 L 155.5 225.9 L 156.4 226.1 L 157.4 226.4 L 158.3 226.7 L 159.2 227.0 L 160.2 227.3 L 161.1 227.5 L 162.1 227.8 L 163.0 228.1 L 163.9 228.4 L 164.9 228.7 L 165.8 229.0 L 166.8 229.3 L 167.7 229.6 L 168.6 229.9 L 169.6 230.2 L 170.5 230.5 L 171.5 230.8 L 172.4 231.1 L 173.3 231.4 L 174.3 231.7 L 175.2 232.0 L 176.2 232.3 L 177.1 232.6 L 178.0 232.8 L 179.0 233.1 L 179.9 233.4 L 180.9 233.7 L 181.8 234.0 L 182.7 234.2 L 183.7 234.5 L 184.6 234.8 L 185.6 235.0 L 186.5 235.3 L 187.4 235.5 L 188.4 235.8 L 189.3 236.0 L 190.3 236.2 L 191.2 236.4 L 192.1 236.7 L 193.1 236.9 L 194.0 237.1 L 195.0 237.2 L 195.9 237.4 L 196.8 237.6 L 197.8 237.7 L 198.7 237.9 L 199.7 238.0 L 200.6 238.1 L 201.5 238.2 L 202.5 238.3 L 203.4 238.4 L 204.4 238.5 L 205.3 238.6 L 206.2 238.6 L 207.2 238.7 L 208.1 238.7 L 209.1 238.7 L 210.0 238.7 L 210.9 238.7 L 211.9 238.7 L 212.8 238.7 L 213.8 238.6 L 214.7 238.6 L 215.6 238.5 L 216.6 238.4 L 217.5 238.3 L 218.5 238.2 L 219.4 238.1 L 220.3 238.0 L 221.3 237.9 L 222.2 237.7 L 223.2 237.6 L 224.1 237.4 L 225.0 237.2 L 226.0 237.1 L 226.9 236.9 L 227.9 236.7 L 228.8 236.4 L 229.7 236.2 L 230.7 236.0 L 231.6 235.8 L 232.6 235.5 L 233.5 235.3 L 234.4 235.0 L 235.4 234.8 L 236.3 234.5 L 237.3 234.2 L 238.2 234.0 L 239.1 233.7 L 240.1 233.4 L 241.0 233.1 L 242.0 232.8 L 242.9 232.6 L 243.8 232.3 L 244.8 232.0 L 245.7 231.7 L 246.7 231.4 L 247.6 231.1 L 248.5 230.8 L 249.5 230.5 L 250.4 230.2 L 251.4 229.9 L 252.3 229.6 L 253.2 229.3 L 254.2 229.0 L 255.1 228.7 L 256.1 228.4 L 257.0 228.1 L 257.9 227.8 L 258.9 227.5 L 259.8 227.3 L 260.8 227.0 L 261.7 226.7 L 262.6 226.4 L 263.6 226.1 L 264.5 225.9 L 265.5 225.6 L 266.4 225.3 L 267.3 225.1 L 268.3 224.8 L 269.2 224.5 L 270.2 224.3 L 271.1 224.0 L 272.0 223.8 L 273.0 223.6 L 273.9 223.3 L 274.9 223.1 L 275.8 222.9 L 276.7 222.6 L 277.7 222.4 L 278.6 222.2 L 279.6 222.0 L 280.5 221.8 L 281.4 221.6 L 282.4 221.4 L 283.3 221.2 L 284.3 221.0 L 285.2 220.8 L 286.1 220.6 L 287.1 220.4 L 288.0 220.2 L 289.0 220.1 L 289.9 219.9 L 290.8 219.7 L 291.8 219.6 L 292.7 219.4 L 293.7 219.3 L 294.6 219.1 L 295.5 219.0 L 296.5 218.8 L 297.4 218.7 L 298.4 218.6 L 299.3 218.4 L 300.2 218.3 L 301.2 218.2 L 302.1 218.0 L 303.1 217.9 L 304.0 217.8 L 304.9 217.7 L 305.9 217.6 L 306.8 217.5 L 307.8 217.4 L 308.7 217.3 L 309.6 217.2 L 310.6 217.1 L 311.5 217.0 L 312.5 216.9 L 313.4 216.8 L 314.3 216.7 L 315.3 216.7 L 316.2 216.6 L 317.2 216.5 L 318.1 216.4 L 319.0 216.4 L 320.0 216.3 L 320.9 216.2 L 321.9 216.2 L 322.8 216.1 L 323.7 216.0 L 324.7 216.0 L 325.6 215.9 L 326.6 215.9 L 327.5 215.8 L 328.4 215.8 L 329.4 215.7 L 330.3 215.7 L 331.3 215.6 L 332.2 215.6 L 333.1 215.6 L 334.1 215.5 L 335.0 215.5 L 336.0 215.4 L 336.9 215.4 L 337.8 215.4 L 338.8 215.3 L 339.7 215.3 L 340.7 215.3 L 341.6 215.2 L 342.5 215.2 L 343.5 215.2 L 344.4 215.2 L 345.4 215.1 L 346.3 215.1 L 347.2 215.1 L 348.2 215.1 L 349.1 215.1 L 350.1 215.0 L 351.0 215.0 L 351.9 215.0 L 352.9 215.0 L 353.8 215.0 L 354.8 214.9 L 355.7 214.9 L 356.6 214.9 L 357.6 214.9 L 358.5 214.9 L 359.5 214.9 L 360.4 214.9 L 361.3 214.9 L 362.3 214.8 L 363.2 214.8 L 364.2 214.8 L 365.1 214.8 L 366.0 214.8 L 367.0 214.8 L 367.9 214.8 L 368.9 214.8 L 369.8 214.8 L 370.7 214.8 L 371.7 214.8 L 372.6 214.8 L 373.6 214.7 L 374.5 214.7 L 375.4 214.7 L 376.4 214.7 L 377.3 214.7 L 378.3 214.7 L 379.2 214.7 L 380.1 214.7 L 381.1 214.7 L 382.0 214.7 L 383.0 214.7 L 383.9 214.7 L 384.8 214.7 L 385.8 214.7 L 386.7 214.7 L 387.7 214.7 L 388.6 214.7 L 389.5 214.7 L 390.5 214.7 L 391.4 214.7 L 392.4 214.7 L 393.3 214.7 L 394.2 214.7 L 395.2 214.7 L 396.1 214.7 L 397.1 214.7 L 398.0 214.7"/>
    <circle cx="210.0" cy="142.4" r="3.5" fill="currentColor" stroke-width="1.5"/>
    <circle cx="210.0" cy="238.7" r="3.5" fill="currentColor" stroke-width="1.5"/>
  </g>
  <g fill="currentColor" font-size="12" font-family="sans-serif">
    <text x="392.0" y="254.7">x</text>
    <text x="216.0" y="24.0">y</text>
    <text x="204.0" y="211.7" text-anchor="end" font-size="11">1</text>
    <text x="204.0" y="163.5" text-anchor="end" font-size="11">3</text>
    <text x="217.0" y="157.0" text-anchor="start" font-size="11">4</text>
    <text x="288.8" y="252.7" text-anchor="start" font-size="11">√ln 3</text>
    <text x="131.2" y="252.7" text-anchor="end" font-size="11">−√ln 3</text>
    <text x="376.3" y="160.5" text-anchor="middle" font-size="11">y = 3</text>
    <text x="376.3" y="226.7" text-anchor="middle" font-size="11">y = 1</text>
  </g>
</svg>
<figcaption>Con y(0) = 4 la soluzione (sopra) ha minimo in 0, sta sempre sopra y = 3 ed esplode in ±√ln 3. Con y(0) = 0 la soluzione (sotto) è definita su tutto ℝ e tende a 1 senza raggiungerlo. Le rette tratteggiate y = 1 e y = 3 sono le soluzioni costanti.</figcaption>
</figure>

---

## Esercizi

1. Quali equazioni sono a variabili separabili? $\ y' = \dfrac{x^2}{y^2 + 1}$; $\ y' = \sin x + \sin y$; $\ y' = 3^{x - y}$; $\ y' = xy - 2y + x - 2$.

    ??? question "Soluzione"
        Prima: sì, $h(x) = x^2$, $g(y) = \frac{1}{y^2 + 1}$. Seconda: no, è una somma. Terza: sì, $3^{x - y} = 3^x \cdot 3^{-y}$. Quarta: sì, raccogliendo $xy - 2y + x - 2 = y(x - 2) + (x - 2) = (x - 2)(y + 1)$.

2. Risolvere $y' = 2x\,(1 + y^2)$, $y(0) = 1$, e trovare l'intervallo massimale.

    ??? question "Soluzione"
        $g(y) = 1 + y^2$ non si annulla mai: niente soluzioni costanti. $\int\frac{dy}{1 + y^2} = \int 2x\,dx$ dà $\arctan y = x^2 + C$; in $x = 0$: $\arctan 1 = \frac{\pi}{4} = C$. Quindi $y = \tan\!\left(x^2 + \frac{\pi}{4}\right)$, che ha senso finché $x^2 + \frac{\pi}{4} < \frac{\pi}{2}$, cioè $|x| < \frac{\sqrt\pi}{2}$. Intervallo massimale: $\left(-\frac{\sqrt\pi}{2}, \frac{\sqrt\pi}{2}\right)$.

3. Risolvere $y' = y\,(1 - y)$, $y(0) = \frac{1}{2}$.

    ??? question "Soluzione"
        Soluzioni costanti $y = 0$ e $y = 1$: la soluzione resta in $(0, 1)$. $\int\left(\frac{1}{y} + \frac{1}{1 - y}\right)dy = \int dx$ dà $\ln\frac{y}{1 - y} = x + C$, quindi $\frac{y}{1 - y} = k\,e^x$. In $0$: $k = 1$. Ricavando $y$: $y = \dfrac{e^x}{1 + e^x} = \dfrac{1}{1 + e^{-x}}$, definita su tutto $\mathbb{R}$, crescente da $0$ a $1$.

4. Risolvere $y' = y^2$, $y(0) = 1$. Perché la soluzione non è definita su tutto $\mathbb{R}$, anche se $f(x, y) = y^2$ è un polinomio?

    ??? question "Soluzione"
        $-\frac{1}{y} = x + C$, in $0$: $C = -1$, quindi $y = \dfrac{1}{1 - x}$ su $(-\infty, 1)$. La soluzione cresce così in fretta da andare all'infinito in un tempo finito: il teorema garantisce l'esistenza solo vicino a $x_0$, e qui l'intervallo massimale si ferma a $1$.

5. Usando l'integrale generale dell'esempio della sezione 2.4, risolvere $y' = y^2(1 + \ln x)$ con $y(1) = 1$ e descrivere l'intervallo massimale.

    ??? question "Soluzione"
        Da $y = -\frac{1}{x\ln x + C}$ e $y(1) = -\frac{1}{C} = 1$ si ha $C = -1$: $y = \dfrac{1}{1 - x\ln x}$. Il denominatore si annulla dove $x\ln x = 1$; per $0 < x \leq 1$ si ha $x\ln x \leq 0$, e per $x > 1$ la funzione $x\ln x$ è crescente, quindi c'è un solo punto $x^* \approx 1{,}763$. L'intervallo massimale è $(0, x^*)$.

---

!!! note "Vedi anche"
    [Equazioni lineari del primo ordine](23-equazioni-lineari-del-primo-ordine.md) — l'equazione omogenea associata si risolve proprio separando le variabili.
