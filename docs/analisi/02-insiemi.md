# Insiemi

Gli insiemi sono il linguaggio in cui si descrivono domini, immagini, soluzioni di disequazioni. Questo capitolo fissa le notazioni, le relazioni fra insiemi e le operazioni, che sono la traduzione insiemistica dei connettivi logici.

!!! note "Prerequisiti"
    [Logica e linguaggio matematico](01-logica.md)

---

## 1. Insiemi ed elementi

Il concetto di **insieme** è *primitivo*: non si definisce a partire da concetti più semplici. Intuitivamente un insieme è una collezione di oggetti, gli **elementi**, per la quale è sempre possibile stabilire senza ambiguità se un oggetto ne fa parte oppure no.

Notazioni:

- gli insiemi si indicano con lettere maiuscole ($A$, $B$, $E$), gli elementi con lettere minuscole;
- $x \in A$ si legge « $x$ appartiene ad $A$»; $x \notin A$ « $x$ non appartiene ad $A$».

Un insieme si può descrivere in due modi.

1. **Per elencazione**: si scrivono gli elementi fra graffe. $A = \{2, 3, 5, 7\}$. L'ordine e le ripetizioni non contano: $\{2, 3\} = \{3, 2, 2\}$.
2. **Con una proprietà caratteristica**: $B = \{n \in \mathbb{N} : n^2 > 30\}$, cioè l'insieme dei naturali il cui quadrato supera 30. Questo insieme è $\{6, 7, 8, \dots\}$ ed è **infinito**; $A$ invece è **finito**.

!!! tip "Da ricordare"
    L'**insieme vuoto** $\varnothing$ è l'insieme privo di elementi. Per esempio $\{x \in \mathbb{R} : x^2 = -1\} = \varnothing$.

Gli insiemi si rappresentano spesso con i **diagrammi di Venn**: una linea chiusa che racchiude gli elementi.

---

## 2. Relazioni fra insiemi

### 2.1 Inclusione e uguaglianza

!!! tip "Da ricordare"
    - $A \subseteq B$ ( $A$ è **sottoinsieme** di $B$) se ogni elemento di $A$ è anche elemento di $B$:
    $\ \forall x: \ x \in A \Rightarrow x \in B$.
    - $A \subset B$ (inclusione **stretta**, o $A$ sottoinsieme **proprio** di $B$) se $A \subseteq B$ e in più $B$ ha almeno un elemento che non sta in $A$: $\ \exists y \in B: y \notin A$.
    - $A = B$ se $A \subseteq B$ e $B \subseteq A$.

L'ultima riga è il modo standard di dimostrare che due insiemi sono uguali: si dimostrano le due inclusioni, come per un «se e solo se».

Per ogni insieme $A$ valgono $\varnothing \subseteq A$ e $A \subseteq A$.

!!! warning "Attenzione"
    $\in$ e $\subseteq$ non sono intercambiabili. Con $A = \{1, 2\}$: $1 \in A$ ma $1 \not\subseteq A$ (1 non è un insieme); $\{1\} \subseteq A$ ma $\{1\} \notin A$.

### 2.2 Insieme delle parti

L'**insieme delle parti** di $E$ è l'insieme di tutti i sottoinsiemi di $E$:

$$
\mathcal{P}(E) = \{ G : G \subseteq E \}.
$$

Esempio: se $E = \{a, b, c\}$, allora

$$
\mathcal{P}(E) = \big\{ \varnothing,\ \{a\},\ \{b\},\ \{c\},\ \{a,b\},\ \{a,c\},\ \{b,c\},\ E \big\}.
$$

!!! tip "Da ricordare"
    Se $E$ ha $n$ elementi, $\mathcal{P}(E)$ ne ha $2^n$: per costruire un sottoinsieme si decide, per ciascuno degli $n$ elementi, se prenderlo o no (due scelte, $n$ volte).

---

## 3. Operazioni fra insiemi

Si lavora dentro un insieme **universo** $U$ che contiene tutti gli insiemi considerati (per esempio $U = \mathbb{R}$).

<figure>
<svg viewBox="0 0 520 170" width="520" role="img" aria-label="Diagrammi di Venn di unione, intersezione e differenza" style="max-width:100%;height:auto">
  <defs>
    <clipPath id="venn-a1"><circle cx="65" cy="80" r="45"/></clipPath>
    <clipPath id="venn-a2"><circle cx="245" cy="80" r="45"/></clipPath>
    <clipPath id="venn-a3"><circle cx="425" cy="80" r="45"/></clipPath>
    <mask id="venn-m3"><rect x="340" y="0" width="180" height="170" fill="white"/><circle cx="475" cy="80" r="45" fill="black"/></mask>
  </defs>
  <g fill="currentColor" opacity="0.25" stroke="none">
    <circle cx="65" cy="80" r="45"/>
    <circle cx="115" cy="80" r="45"/>
  </g>
  <g fill="currentColor" fill-opacity="0.25" stroke="none">
    <circle cx="295" cy="80" r="45" clip-path="url(#venn-a2)"/>
    <circle cx="425" cy="80" r="45" mask="url(#venn-m3)"/>
  </g>
  <g fill="none" stroke="currentColor" stroke-width="1.5">
    <circle cx="65" cy="80" r="45"/>
    <circle cx="115" cy="80" r="45"/>
    <circle cx="245" cy="80" r="45"/>
    <circle cx="295" cy="80" r="45"/>
    <circle cx="425" cy="80" r="45"/>
    <circle cx="475" cy="80" r="45"/>
  </g>
  <g fill="currentColor" font-size="13" font-family="sans-serif" text-anchor="middle">
    <text x="45" y="84">A</text><text x="135" y="84">B</text>
    <text x="225" y="84">A</text><text x="315" y="84">B</text>
    <text x="405" y="84">A</text><text x="495" y="84">B</text>
    <text x="90" y="150">A ∪ B</text>
    <text x="270" y="150">A ∩ B</text>
    <text x="450" y="150">A ∖ B</text>
  </g>
</svg>
<figcaption>In grigio, da sinistra: l'unione, l'intersezione e la differenza di due insiemi A e B.</figcaption>
</figure>

!!! tip "Da ricordare"
    | Operazione | Definizione | Connettivo |
    | --- | --- | --- |
    | Unione | $A \cup B = \{x : x \in A \lor x \in B\}$ | «o» |
    | Intersezione | $A \cap B = \{x : x \in A \land x \in B\}$ | «e» |
    | Differenza | $A \setminus B = \{x : x \in A \land x \notin B\}$ | «e non» |
    | Complementare | $\complement_U A = U \setminus A = \{x \in U : x \notin A\}$ | «non» |

Due insiemi con $A \cap B = \varnothing$ si dicono **disgiunti**.

Esempio con $U = \{1, 2, \dots, 10\}$, $A = \{1, 2, 3, 4\}$, $B = \{3, 4, 5, 6\}$:

- $A \cup B = \{1, 2, 3, 4, 5, 6\}$;
- $A \cap B = \{3, 4\}$;
- $A \setminus B = \{1, 2\}$ e $B \setminus A = \{5, 6\}$: la differenza non è commutativa;
- $\complement_U A = \{5, 6, 7, 8, 9, 10\}$.

Esempio con intervalli di $\mathbb{R}$ (si vedano gli [intervalli](04-estremo-superiore.md)): se $A = [0, 3]$ e $B = (2, 5)$, allora $A \cup B = [0, 5)$, $A \cap B = (2, 3]$, $A \setminus B = [0, 2]$.

### 3.1 Proprietà

Le proprietà delle operazioni discendono da quelle dei connettivi.

- Commutativa: $A \cup B = B \cup A$, $\ A \cap B = B \cap A$.
- Associativa: $(A \cup B) \cup C = A \cup (B \cup C)$, e lo stesso per $\cap$.
- Distributive: $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ e $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$.
- $A \cup \varnothing = A$, $\ A \cap \varnothing = \varnothing$, $\ A \cup \complement A = U$, $\ A \cap \complement A = \varnothing$.

!!! tip "Da ricordare: leggi di De Morgan per gli insiemi"
    $$
    \complement (A \cup B) = \complement A \cap \complement B
    \qquad\qquad
    \complement (A \cap B) = \complement A \cup \complement B
    $$

**Dimostrazione della prima.** Due insiemi sono uguali quando hanno gli stessi elementi. Si prende quindi un elemento qualsiasi $x \in U$ e si traduce l'appartenenza a ciascun membro in un enunciato logico, un passaggio alla volta:

1. $x \in \complement(A \cup B)$ vuol dire, per definizione di complementare, che $x$ **non** sta in $A \cup B$: $\ \lnot(x \in A \cup B)$.
2. Per definizione di unione, $x \in A \cup B$ vuol dire $x \in A \lor x \in B$. Quindi il punto 1 è $\lnot(x \in A \lor x \in B)$.
3. Per la legge di De Morgan della [logica](01-logica.md#43-leggi-di-de-morgan), la negazione di un «o» è l'«e» delle negazioni: $(x \notin A) \land (x \notin B)$.
4. $x \notin A$ vuol dire $x \in \complement A$, e $x \notin B$ vuol dire $x \in \complement B$. L'«e» delle due è, per definizione di intersezione, $x \in \complement A \cap \complement B$.

In formule:

$$
x \in \complement(A \cup B) \iff \lnot(x \in A \lor x \in B) \iff (x \notin A) \land (x \notin B) \iff x \in \complement A \cap \complement B.
$$

Ogni passaggio è un «se e solo se», quindi la catena si legge in entrambi i versi: da sinistra a destra dà $\complement(A \cup B) \subseteq \complement A \cap \complement B$, da destra a sinistra l'inclusione opposta. Le due inclusioni insieme sono l'uguaglianza. $\square$

---

## 4. Prodotto cartesiano

!!! tip "Da ricordare"
    Il **prodotto cartesiano** di $A$ e $B$ è l'insieme delle **coppie ordinate** con primo elemento in $A$ e secondo in $B$:

    $$
    A \times B = \{ (x, y) : x \in A,\ y \in B \}.
    $$

Esempio: $A = \{0, 5\}$, $B = \{p, q, r\}$:

$$
A \times B = \{ (0,p), (0,q), (0,r), (5,p), (5,q), (5,r) \}.
$$

Se $A$ ha $m$ elementi e $B$ ne ha $n$, $A \times B$ ne ha $m \cdot n$.

!!! warning "Attenzione"
    Le coppie sono **ordinate**: $(0, p) \neq (p, 0)$. Per questo in generale $A \times B \neq B \times A$: il prodotto cartesiano non è commutativo.

Il caso più importante è $\mathbb{R} \times \mathbb{R} = \mathbb{R}^2$, l'insieme delle coppie di numeri reali, che si identifica con i punti del piano cartesiano. Un sottoinsieme di $A \times B$ si chiama **relazione** fra $A$ e $B$; le [funzioni](06-funzioni.md) sono relazioni particolari.

---

## Esercizi

1. Scrivere per elencazione $A = \{n \in \mathbb{N} : n \text{ divide } 12\}$ e $B = \{n \in \mathbb{N} : n \text{ è pari e } n < 10\}$. Calcolare $A \cup B$, $A \cap B$, $A \setminus B$, $B \setminus A$.

    ??? question "Soluzione"
        $A = \{1, 2, 3, 4, 6, 12\}$, $B = \{0, 2, 4, 6, 8\}$ (con $0 \in \mathbb{N}$).
        $A \cup B = \{0, 1, 2, 3, 4, 6, 8, 12\}$, $A \cap B = \{2, 4, 6\}$, $A \setminus B = \{1, 3, 12\}$, $B \setminus A = \{0, 8\}$.

2. Elencare gli elementi di $\mathcal{P}(\{1, 2\})$ e di $\mathcal{P}(\varnothing)$. Quanti sono?

    ??? question "Soluzione"
        $\mathcal{P}(\{1,2\}) = \{\varnothing, \{1\}, \{2\}, \{1,2\}\}$: 4 elementi $= 2^2$. $\mathcal{P}(\varnothing) = \{\varnothing\}$: un elemento ($2^0 = 1$). Attenzione: $\{\varnothing\}$ non è vuoto, contiene un elemento.

3. In $U = \mathbb{R}$, con $A = (-\infty, 2]$ e $B = (-1, 4)$, calcolare $A \cap B$, $A \cup B$, $\complement A$, $B \setminus A$.

    ??? question "Soluzione"
        $A \cap B = (-1, 2]$, $A \cup B = (-\infty, 4)$, $\complement A = (2, +\infty)$, $B \setminus A = (2, 4)$.

4. Dimostrare che $A \setminus B = A \cap \complement B$.

    ??? question "Soluzione"
        $x \in A \setminus B \iff x \in A \land x \notin B \iff x \in A \land x \in \complement B \iff x \in A \cap \complement B$.

5. Dimostrare la seconda legge di De Morgan, $\complement(A \cap B) = \complement A \cup \complement B$.

    ??? question "Soluzione"
        $x \in \complement(A \cap B) \iff \lnot(x \in A \land x \in B) \iff x \notin A \lor x \notin B \iff x \in \complement A \cup \complement B$.

6. Scrivere $\{1, 2\} \times \{1, 3\}$ e $\{1, 3\} \times \{1, 2\}$. Sono uguali?

    ??? question "Soluzione"
        $\{1,2\} \times \{1,3\} = \{(1,1), (1,3), (2,1), (2,3)\}$; $\{1,3\} \times \{1,2\} = \{(1,1), (1,2), (3,1), (3,2)\}$. Non sono uguali: hanno in comune solo $(1,1)$.

---

!!! note "Vedi anche"
    [Insiemi numerici e numeri reali](03-numeri-reali.md) — gli insiemi su cui si costruisce tutta l'analisi.
