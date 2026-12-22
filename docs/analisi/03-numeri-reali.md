# Insiemi numerici e numeri reali

Dai numeri naturali ai reali, ogni ampliamento nasce da un'operazione che nel vecchio insieme non si può sempre fare. Questo capitolo raccoglie le regole di calcolo che valgono nei reali (gli assiomi di campo ordinato) e mostra perché i razionali non bastano a descrivere tutti i punti di una retta.

!!! note "Prerequisiti"
    [Logica e linguaggio matematico](01-logica.md) · [Insiemi](02-insiemi.md)

---

## 1. Naturali, interi, razionali

- **Naturali**: $\mathbb{N} = \{0, 1, 2, 3, \dots\}$. Somma e prodotto di naturali sono naturali, la differenza no ($2 - 5 \notin \mathbb{N}$).
- **Interi**: $\mathbb{Z} = \{\dots, -2, -1, 0, 1, 2, \dots\}$. Qui la differenza si può sempre fare, la divisione no ($1 : 3 \notin \mathbb{Z}$).
- **Razionali**: le frazioni

$$
\mathbb{Q} = \left\{ \frac{m}{n} : m, n \in \mathbb{Z},\ n \neq 0 \right\}.
$$

Frazioni diverse possono rappresentare lo stesso numero ($\tfrac{2}{4} = \tfrac{1}{2}$); per avere una scrittura unica si sceglie $n > 0$ e $m$, $n$ **primi fra loro** (senza divisori comuni oltre a 1): è la frazione ridotta ai minimi termini.

!!! tip "Da ricordare"
    $$
    \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}
    $$

### 1.1 I razionali sulla retta

Fissati su una retta un punto $O$ (lo zero), un verso e un'unità di misura, a ogni razionale corrisponde uno e un solo punto. Per segnare $\tfrac{m}{n}$ si divide il segmento unitario in $n$ parti uguali (per esempio con il teorema di Talete, tracciando rette parallele) e se ne prendono $m$.

La domanda naturale è il viceversa: **ogni** punto della retta corrisponde a un razionale? La risposta è no.

---

## 2. I numeri irrazionali

### 2.1 La diagonale del quadrato

<figure>
<svg viewBox="0 0 330 185" width="330" role="img" aria-label="Diagonale del quadrato di lato 1 riportata sulla retta con il compasso" style="max-width:100%;height:auto">
  <g fill="none" stroke="currentColor">
    <line x1="10" y1="150" x2="320" y2="150" stroke-width="1.2"/>
    <path stroke-width="1.2" d="M 314 146 L 320 150 L 314 154"/>
    <rect x="60" y="30" width="120" height="120" stroke-width="1.5"/>
    <line x1="60" y1="150" x2="180" y2="30" stroke-width="2.2"/>
    <path d="M 180 30 A 169.7 169.7 0 0 1 229.7 150" stroke-width="1.2" stroke-dasharray="5 4"/>
    <line x1="60" y1="145" x2="60" y2="155" stroke-width="1.2"/>
    <line x1="180" y1="145" x2="180" y2="155" stroke-width="1.2"/>
    <line x1="300" y1="145" x2="300" y2="155" stroke-width="1.2"/>
  </g>
  <g fill="currentColor" stroke="none"><circle cx="229.7" cy="150" r="3.5"/></g>
  <g fill="currentColor" font-size="12" font-family="sans-serif" text-anchor="middle">
    <text x="60" y="170">0</text>
    <text x="180" y="170">1</text>
    <text x="300" y="170">2</text>
    <text x="232" y="170">√2</text>
    <text x="108" y="82">√2</text>
  </g>
</svg>
<figcaption>La diagonale del quadrato di lato 1, riportata sulla retta con il compasso centrato in 0, individua il punto √2.</figcaption>
</figure>

Il quadrato di lato 1 ha diagonale $d$ con $d^2 = 1^2 + 1^2 = 2$ (teorema di Pitagora). Riportando la diagonale sulla retta si ottiene un punto ben preciso, che indichiamo con $\sqrt{2}$. Questo punto **non** corrisponde a nessun razionale.

!!! tip "Teorema"
    Non esiste alcun numero razionale $q$ tale che $q^2 = 2$.

**Dimostrazione (per assurdo).** Supponiamo che esista $q = \tfrac{m}{n}$, ridotta ai minimi termini ($m$ e $n$ primi fra loro), con $q^2 = 2$. Allora

$$
\frac{m^2}{n^2} = 2 \quad \Longrightarrow \quad m^2 = 2n^2.
$$

1. $m^2 = 2n^2$ è il doppio di un intero, quindi $m^2$ è pari. Se $m^2$ è pari anche $m$ è pari (lo si è dimostrato nel capitolo di [logica](01-logica.md#6-come-si-dimostra-unimplicazione)). Quindi $m = 2k$ per qualche intero $k$.
2. Si sostituisce $m = 2k$ in $m^2 = 2n^2$: $(2k)^2 = 4k^2 = 2n^2$. Dividendo per 2, $n^2 = 2k^2$. Quindi anche $n^2$ è il doppio di un intero, cioè è pari, e per lo stesso motivo del punto 1 anche $n$ è pari.
3. $m$ e $n$ sono entrambi pari, quindi hanno il divisore comune 2. Ma avevamo scelto la frazione ridotta ai minimi termini, con $m$ e $n$ senza divisori comuni: contraddizione.

La contraddizione mostra che l'ipotesi è falsa: $\sqrt{2} \notin \mathbb{Q}$. $\square$

### 2.2 La rappresentazione decimale

Ogni numero si può scrivere come **allineamento decimale**. Dividendo $m$ per $n$ i resti possibili sono solo $0, 1, \dots, n-1$; prima o poi un resto si ripete e da lì le cifre si ripetono. Per questo:

!!! tip "Da ricordare"
    - Un numero è **razionale** se e solo se il suo allineamento decimale è **finito** o **periodico**.
    - Un allineamento decimale **illimitato non periodico** rappresenta un numero **irrazionale**.

Esempi: $\tfrac{3}{8} = 0{,}375$ (finito); $\tfrac{2}{3} = 0{,}\overline{6}$; $\tfrac{5}{7} = 0{,}\overline{714285}$ (periodo di 6 cifre); $\sqrt{2} = 1{,}41421356\ldots$ e $\pi = 3{,}14159265\ldots$ non hanno periodo.

!!! warning "Attenzione"
    La scrittura decimale non è sempre unica: $0{,}\overline{9} = 1$. Infatti, posto $x = 0{,}\overline{9}$, si ha $10x = 9{,}\overline{9}$ e sottraendo $9x = 9$, cioè $x = 1$. Lo stesso vale per ogni numero diverso da 0 con scrittura finita: $2{,}5 = 2{,}4\overline{9}$.

### 2.3 I numeri reali

L'unione dei razionali e degli irrazionali è l'insieme dei **numeri reali** $\mathbb{R}$. I reali sono in corrispondenza biunivoca con i punti della retta: a ogni reale corrisponde un punto e a ogni punto un reale. Per questo si parla di **retta reale**. La proprietà che garantisce che la retta «non ha buchi» è la **completezza**, trattata nel [capitolo successivo](04-estremo-superiore.md#4-la-completezza-di-r).

---

## 3. Gli assiomi dei numeri reali

Tutte le regole di calcolo che si usano con i reali seguono da un piccolo elenco di proprietà fondamentali, gli **assiomi**. In $\mathbb{R}$ sono definite due operazioni, somma $+$ e prodotto $\cdot$, e una relazione d'ordine $\leq$.

### 3.1 Assiomi della somma e del prodotto

Per ogni $a, b, c \in \mathbb{R}$:

| | Somma | Prodotto |
| --- | --- | --- |
| Commutativa | $a + b = b + a$ | $a \cdot b = b \cdot a$ |
| Associativa | $(a + b) + c = a + (b + c)$ | $(a b) c = a (b c)$ |
| Elemento neutro | $a + 0 = a$ | $a \cdot 1 = a$ |
| Inverso | esiste $-a$ con $a + (-a) = 0$ (opposto) | se $a \neq 0$ esiste $a^{-1}$ con $a \cdot a^{-1} = 1$ (reciproco) |

e la proprietà **distributiva**, che lega le due operazioni: $a(b + c) = ab + ac$.

La sottrazione e la divisione non sono operazioni nuove: $a - b = a + (-b)$ e, per $b \neq 0$, $\tfrac{a}{b} = a \cdot b^{-1}$.

### 3.2 Assiomi dell'ordine

La relazione $\leq$ è un **ordine totale**: per ogni $a, b, c$:

- riflessiva: $a \leq a$;
- antisimmetrica: se $a \leq b$ e $b \leq a$, allora $a = b$;
- transitiva: se $a \leq b$ e $b \leq c$, allora $a \leq c$;
- totale: vale sempre $a \leq b$ oppure $b \leq a$ (due numeri sono sempre confrontabili).

L'ordine è compatibile con le operazioni:

- **(O1)** se $a \leq b$, allora $a + c \leq b + c$ per ogni $c$;
- **(O2)** se $a \leq b$ e $c > 0$, allora $a c \leq b c$.

!!! tip "Da ricordare"
    Un insieme con due operazioni che soddisfano gli assiomi della tabella e la distributiva si chiama **campo**; se ha anche un ordine totale con (O1) e (O2) è un **campo ordinato**. Sia $\mathbb{Q}$ sia $\mathbb{R}$ sono campi ordinati: quello che li distingue è la completezza.

Dalle regole (O1) e (O2) discendono le regole sulle disequazioni. Per esempio, moltiplicando per un numero negativo il verso si inverte: se $a \leq b$ e $c < 0$, allora $-c > 0$, quindi $-ac \leq -bc$ per (O2), cioè $ac \geq bc$.

!!! info "Approfondimento"
    Non tutte le strutture «con una somma e un prodotto» sono campi. I polinomi a coefficienti reali hanno somma e prodotto con quasi tutte le proprietà, ma manca il reciproco: $x$ non ha un inverso polinomiale. Gli spazi vettoriali soddisfano gli assiomi della somma, ma il prodotto è fra un numero e un vettore. Gli ampliamenti dopo $\mathbb{R}$, come i complessi $\mathbb{C}$, sono ancora campi ma perdono l'ordine compatibile con le operazioni.

---

## Esercizi

1. Scrivere come frazione ridotta i numeri $0{,}\overline{27}$ e $1{,}2\overline{3}$.

    ??? question "Soluzione"
        $x = 0{,}\overline{27}$: $100x - x = 27$, $x = \tfrac{27}{99} = \tfrac{3}{11}$.
        $y = 1{,}2\overline{3}$: $100y = 123{,}\overline{3}$ e $10y = 12{,}\overline{3}$; sottraendo $90y = 111$, $y = \tfrac{111}{90} = \tfrac{37}{30}$.

2. Dimostrare che $\sqrt{3}$ non è razionale. (Si usi il fatto che, se $3$ divide $m^2$, allora $3$ divide $m$.)

    ??? question "Soluzione"
        Per assurdo $\sqrt{3} = \tfrac{m}{n}$ ridotta. Allora $m^2 = 3n^2$: 3 divide $m^2$, quindi $m = 3k$. Sostituendo, $9k^2 = 3n^2$, cioè $n^2 = 3k^2$: anche $n$ è multiplo di 3. Contraddizione con $m$, $n$ primi fra loro.

3. Dimostrare che, se $q \in \mathbb{Q}$ e $x \notin \mathbb{Q}$, allora $q + x \notin \mathbb{Q}$.

    ??? question "Soluzione"
        Per assurdo $q + x = r \in \mathbb{Q}$. Allora $x = r - q$ è differenza di razionali, quindi razionale: contraddizione. Per esempio $1 + \sqrt{2}$ è irrazionale.

4. La somma di due irrazionali è sempre irrazionale?

    ??? question "Soluzione"
        No: $\sqrt{2}$ e $-\sqrt{2}$ sono irrazionali ma la somma è $0$. Anche il prodotto può essere razionale: $\sqrt{2} \cdot \sqrt{2} = 2$.

5. Usando gli assiomi dell'ordine, dimostrare che $a^2 \geq 0$ per ogni $a \in \mathbb{R}$.

    ??? question "Soluzione"
        Se $a \geq 0$, da (O2) con $c = a$ (o direttamente se $a = 0$) si ha $a \cdot a \geq 0 \cdot a = 0$. Se $a < 0$, allora $-a > 0$ e $a^2 = (-a)(-a) \geq 0$ per il caso precedente.

6. Fra i numeri $\tfrac{13}{20}$, $\tfrac{1}{6}$, $\tfrac{4}{11}$, quali hanno allineamento decimale finito?

    ??? question "Soluzione"
        Una frazione ridotta ha scrittura finita se e solo se il denominatore ha come fattori primi solo 2 e 5. $\tfrac{13}{20} = 0{,}65$ (finito, $20 = 2^2 \cdot 5$); $\tfrac{1}{6} = 0{,}1\overline{6}$ e $\tfrac{4}{11} = 0{,}\overline{36}$ sono periodici.

---

!!! note "Vedi anche"
    [Intervalli, estremo superiore e inferiore](04-estremo-superiore.md) — la completezza, la proprietà che i reali hanno e i razionali no.
