# Logica e linguaggio matematico

Prima di parlare di numeri e funzioni serve un linguaggio preciso: che cosa vuol dire che un enunciato è vero, come si combinano gli enunciati, come si nega un «per ogni». Queste regole sono gli attrezzi con cui si leggono e si scrivono tutte le definizioni e le dimostrazioni dei capitoli successivi.

!!! note "Prerequisiti"
    Nessuno.

---

## 1. Proposizioni

!!! tip "Da ricordare"
    Una **proposizione** è un enunciato a cui si può attribuire in modo univoco un valore di verità: **vero** (V) oppure **falso** (F).

Esempi:

- $p$: «7 è un numero primo» è una proposizione (vera).
- $q$: «ogni numero pari è maggiore di 10» è una proposizione (falsa: 4 è pari e minore di 10).
- «Il gelato al pistacchio è il più buono» **non** è una proposizione: è un giudizio soggettivo, non ha un valore di verità oggettivo.
- «Che ore sono?» non è una proposizione: è una domanda.

---

## 2. Predicati e quantificatori

### 2.1 Predicati

Un **predicato** è un enunciato che contiene uno o più parametri (variabili): il suo valore di verità dipende dai valori dati ai parametri. Quando i parametri sono fissati, il predicato diventa una proposizione.

Esempio: $p(x)$: «$x^2 > 4$», con $x$ numero reale. Allora $p(3)$ è vera e $p(1)$ è falsa.

I parametri possono essere più di uno e di natura diversa. Per esempio $r(x, y)$: «lo studente $x$ ha letto il libro $y$», dove $x$ varia fra gli studenti di una classe e $y$ fra i libri di una biblioteca.

### 2.2 I quantificatori

Un predicato si trasforma in proposizione anche **quantificando** le variabili:

| Simbolo | Nome | Si legge |
| --- | --- | --- |
| $\forall$ | quantificatore universale | «per ogni» |
| $\exists$ | quantificatore esistenziale | «esiste (almeno un)» |
| $\exists!$ | — | «esiste ed è unico» |

Per esempio $\forall x \in \mathbb{R}: x^2 \geq 0$ è una proposizione vera; $\exists x \in \mathbb{R}: x^2 = -1$ è una proposizione falsa.

### 2.3 L'ordine dei quantificatori conta

!!! warning "Attenzione"
    Scambiare un $\forall$ con un $\exists$ cambia il significato della frase. Quantificatori dello stesso tipo si possono scambiare ($\forall x \forall y$ equivale a $\forall y \forall x$); quantificatori di tipo diverso no.

Sia $c(x, y)$: «lo studente $x$ conosce il significato della parola $y$», con $x$ fra gli studenti di una classe e $y$ fra le parole di un dizionario.

| Proposizione | Significato | Valore plausibile |
| --- | --- | --- |
| $\forall x\ \exists y: c(x,y)$ | ogni studente conosce almeno una parola | V |
| $\exists y\ \forall x: c(x,y)$ | c'è una parola che tutti gli studenti conoscono | V (per esempio «casa») |
| $\exists x\ \exists y: c(x,y)$ | almeno uno studente conosce almeno una parola | V |
| $\exists x\ \forall y: c(x,y)$ | c'è uno studente che conosce tutte le parole del dizionario | F |
| $\forall y\ \exists x: c(x,y)$ | ogni parola è conosciuta da almeno uno studente | F (parole rarissime) |

Nella seconda riga la parola è la stessa per tutti; nella prima ognuno può avere la sua. Per questo $\exists y\ \forall x$ è più forte di $\forall x\ \exists y$: la prima implica la seconda, ma non viceversa.

---

## 3. Connettivi logici

I connettivi costruiscono proposizioni nuove a partire da altre. Il valore di verità del risultato si legge nella **tavola di verità**.

### 3.1 Negazione, disgiunzione, congiunzione

- **Negazione** $\lnot p$ («non $p$»): è vera quando $p$ è falsa, e viceversa.
- **Disgiunzione** $p \lor q$ («$p$ o $q$», dal latino *vel*): è vera quando almeno una delle due è vera.
- **Congiunzione** $p \land q$ («$p$ e $q$», dal latino *et*): è vera solo quando entrambe sono vere.

| $p$ | $q$ | $\lnot p$ | $p \lor q$ | $p \land q$ |
| --- | --- | --- | --- | --- |
| V | V | F | V | V |
| V | F | F | V | F |
| F | V | V | V | F |
| F | F | V | F | F |

!!! warning "Attenzione"
    La «o» della matematica è **inclusiva**: $p \lor q$ è vera anche quando $p$ e $q$ sono vere entrambe. Corrisponde alla «o» di «si entra mostrando la carta d'identità o il passaporto», dove chi li ha tutti e due entra lo stesso; non a quella di «la moneta cade su testa o su croce», dove i due casi non possono capitare insieme (la «o» **esclusiva**).

Due fatti che seguono subito dalle tavole: $p \lor \lnot p$ è sempre vera (principio del terzo escluso), $p \land \lnot p$ è sempre falsa (principio di non contraddizione).

### 3.2 Implicazione

L'**implicazione** $p \Rightarrow q$ («se $p$ allora $q$») è falsa in un solo caso: quando $p$ è vera e $q$ è falsa.

| $p$ | $q$ | $p \Rightarrow q$ |
| --- | --- | --- |
| V | V | V |
| V | F | F |
| F | V | V |
| F | F | V |

$p$ si chiama **antecedente** (o ipotesi), $q$ **conseguente** (o tesi). La stessa implicazione si legge in molti modi equivalenti:

- se $p$, allora $q$;
- $p$ è **condizione sufficiente** per $q$;
- $q$ è **condizione necessaria** per $p$;
- $p$ solo se $q$.

!!! warning "Attenzione"
    Quando l'antecedente è falso, l'implicazione è **vera**, qualunque sia il conseguente. Esempio: «se domani piove, porto l'ombrello». Se domani non piove, la promessa non è stata violata, sia che io porti l'ombrello sia che non lo porti. L'unico modo di smentirla è che piova e io esca senza ombrello.

### 3.3 Equivalenza

L'**equivalenza** $p \Leftrightarrow q$ («$p$ se e solo se $q$») è vera quando $p$ e $q$ hanno lo stesso valore di verità.

| $p$ | $q$ | $p \Leftrightarrow q$ |
| --- | --- | --- |
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | V |

Si legge anche: $p$ è **condizione necessaria e sufficiente** per $q$. Un'equivalenza è la congiunzione di due implicazioni:

$$
(p \Leftrightarrow q) \quad \text{equivale a} \quad (p \Rightarrow q) \land (q \Rightarrow p).
$$

Per questo, per dimostrare un «se e solo se» si dimostrano separatamente le due frecce.

---

## 4. Equivalenze notevoli

Due proposizioni composte sono **logicamente equivalenti** se hanno la stessa tavola di verità.

### 4.1 Implicazione come disgiunzione

$$
(p \Rightarrow q) \quad \Leftrightarrow \quad (\lnot p \lor q)
$$

| $p$ | $q$ | $\lnot p$ | $\lnot p \lor q$ | $p \Rightarrow q$ |
| --- | --- | --- | --- | --- |
| V | V | F | V | V |
| V | F | F | F | F |
| F | V | V | V | V |
| F | F | V | V | V |

Le ultime due colonne coincidono.

### 4.2 La contronominale

!!! tip "Da ricordare"
    $$
    (p \Rightarrow q) \quad \Leftrightarrow \quad (\lnot q \Rightarrow \lnot p)
    $$

    L'implicazione $\lnot q \Rightarrow \lnot p$ si chiama **contronominale** (o contrapposta) di $p \Rightarrow q$.

| $p$ | $q$ | $\lnot q$ | $\lnot p$ | $\lnot q \Rightarrow \lnot p$ | $p \Rightarrow q$ |
| --- | --- | --- | --- | --- | --- |
| V | V | F | F | V | V |
| V | F | V | F | F | F |
| F | V | F | V | V | V |
| F | F | V | V | V | V |

Esempio: «se un numero è divisibile per 6, allora è pari» equivale a «se un numero è dispari, allora non è divisibile per 6».

!!! warning "Attenzione"
    La contronominale **non** è l'inversa. Da $p \Rightarrow q$ non segue $q \Rightarrow p$: «se è divisibile per 6 è pari» è vera, «se è pari è divisibile per 6» è falsa (basta 4). E non segue nemmeno $\lnot p \Rightarrow \lnot q$.

### 4.3 Leggi di De Morgan

!!! tip "Da ricordare"
    $$
    \lnot (p \lor q) \Leftrightarrow (\lnot p \land \lnot q)
    \qquad\qquad
    \lnot (p \land q) \Leftrightarrow (\lnot p \lor \lnot q)
    $$

    Negando, la «o» diventa «e» e la «e» diventa «o».

Verifica della prima:

| $p$ | $q$ | $p \lor q$ | $\lnot(p \lor q)$ | $\lnot p$ | $\lnot q$ | $\lnot p \land \lnot q$ |
| --- | --- | --- | --- | --- | --- | --- |
| V | V | V | F | F | F | F |
| V | F | V | F | F | V | F |
| F | V | V | F | V | F | F |
| F | F | F | V | V | V | V |

La seconda si verifica allo stesso modo (è un esercizio in fondo al capitolo).

Esempio: la negazione di «studio oppure lavoro» è «non studio e non lavoro».

---

## 5. Negare una proposizione con quantificatori

!!! tip "Da ricordare"
    $$
    \lnot\big(\forall x: p(x)\big) \Leftrightarrow \exists x: \lnot p(x)
    \qquad\qquad
    \lnot\big(\exists x: p(x)\big) \Leftrightarrow \forall x: \lnot p(x)
    $$

    Per negare si scambia ogni $\forall$ con $\exists$ (e viceversa), mantenendo l'ordine, e si nega il predicato finale.

Il motivo è intuitivo: «non è vero che tutti i cigni sono bianchi» vuol dire «esiste almeno un cigno non bianco». Un solo esempio contrario, un **controesempio**, basta a smentire un «per ogni».

### Esempi svolti

**Testo.** Negare le proposizioni:

1. $\forall x\ \exists y: p(x, y)$
2. $\forall a\ \exists b\ \forall c: \ p(a) \land q(b, c)$
3. $\forall x: \ p(x) \Rightarrow q(x)$

**Svolgimento.**

1. $\exists x\ \forall y: \lnot p(x, y)$.
2. Si scambiano i quantificatori e si nega la congiunzione con De Morgan: $\exists a\ \forall b\ \exists c: \ \lnot p(a) \lor \lnot q(b, c)$.
3. La negazione di $p \Rightarrow q$ è $\lnot(\lnot p \lor q)$, cioè $p \land \lnot q$. Quindi: $\exists x: \ p(x) \land \lnot q(x)$.

**Risultato.** L'ultimo caso dice come si smentisce un enunciato del tipo «ogni $x$ con la proprietà $p$ ha la proprietà $q$»: si trova un $x$ che ha $p$ ma non $q$. Per esempio «ogni numero primo è dispari» è falsa perché 2 è primo e pari.

!!! warning "Attenzione"
    La negazione di un'implicazione **non** è un'implicazione: $\lnot(p \Rightarrow q)$ è $p \land \lnot q$, non $p \Rightarrow \lnot q$.

---

## 6. Come si dimostra un'implicazione

Un **teorema** è quasi sempre un'implicazione: dall'ipotesi $p$ si deduce la tesi $q$. Ci sono tre strade principali.

1. **Dimostrazione diretta**: si parte da $p$ e con passaggi logici si arriva a $q$.
2. **Per contronominale**: si dimostra $\lnot q \Rightarrow \lnot p$, che è equivalente.
3. **Per assurdo**: si suppone $p$ vera e $q$ falsa e si arriva a una contraddizione. Così si dimostra che $p \land \lnot q$ è falsa, cioè che $p \Rightarrow q$ è vera. Un esempio classico è l'irrazionalità di $\sqrt{2}$, nel capitolo sui [numeri reali](03-numeri-reali.md).

### Esempio svolto: dimostrazione diretta

**Testo.** Dimostrare che, se $n$ è un intero dispari, anche $n^2$ è dispari.

**Svolgimento.** Se $n$ è dispari, esiste un intero $k$ con $n = 2k + 1$. Allora

$$
n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1,
$$

che è della forma $2h + 1$ con $h = 2k^2 + 2k$ intero.

**Risultato.** $n^2$ è dispari.

### Esempio svolto: per contronominale

**Testo.** Dimostrare che, se $n^2$ è pari, allora $n$ è pari.

**Svolgimento.** La via diretta non è comoda: da $n^2 = 2h$ non si vede subito come scrivere $n$. La contronominale è «se $n$ è dispari, allora $n^2$ è dispari», che è proprio l'esempio precedente.

**Risultato.** L'enunciato è vero, perché è equivalente a uno già dimostrato.

Mettendo insieme i due esempi (con il caso analogo « $n$ pari $\Rightarrow n^2$ pari», che si dimostra scrivendo $n = 2k$): $n$ è pari **se e solo se** $n^2$ è pari.

!!! info "Approfondimento"
    La matematica si inventa o si scopre? I **formalisti** la vedono come un gioco di simboli governato da regole scelte da noi; i **platonisti** pensano che gli oggetti matematici esistano indipendentemente da noi e che il matematico li scopra. La questione resta aperta; per lo studio pratico conta che le regole logiche di questo capitolo valgano in entrambe le visioni.

    C'è anche una differenza tra chi la studia. Alcuni sono **centometristi**: colgono un'idea al volo e passano subito alla successiva. Altri sono più **lenti**: hanno bisogno di rigirarla, provarla sugli esempi e scriverla in simboli prima di sentirla propria. Nessuno dei due stili è sbagliato. Il primo dà velocità, il secondo solidità, e chi va piano arriva spesso a capire più a fondo. Questi appunti sono pensati per entrambi: le definizioni sono precise per chi vuole verificare ogni passo, i riquadri «Da ricordare» servono a chi vuole l'essenziale.

---

## Esercizi

1. Quali dei seguenti enunciati sono proposizioni? a) «12 è divisibile per 5»; b) «studia!»; c) «$x + 1 = 3$»; d) «esiste un numero reale $x$ con $x + 1 = 3$».

    ??? question "Soluzione"
        a) Sì, falsa. b) No, è un ordine. c) No, è un predicato: il valore di verità dipende da $x$. d) Sì, vera ($x = 2$).

2. Verificare con la tavola di verità la seconda legge di De Morgan, $\lnot(p \land q) \Leftrightarrow (\lnot p \lor \lnot q)$.

    ??? question "Soluzione"
        | $p$ | $q$ | $p \land q$ | $\lnot(p \land q)$ | $\lnot p \lor \lnot q$ |
        | --- | --- | --- | --- | --- |
        | V | V | V | F | F |
        | V | F | F | V | V |
        | F | V | F | V | V |
        | F | F | F | V | V |

        Le ultime due colonne coincidono.

3. Costruire la tavola di verità di $(p \land \lnot q) \Rightarrow \lnot p$. A quale implicazione semplice è equivalente?

    ??? question "Soluzione"
        | $p$ | $q$ | $p \land \lnot q$ | $\lnot p$ | $(p \land \lnot q) \Rightarrow \lnot p$ |
        | --- | --- | --- | --- | --- |
        | V | V | F | F | V |
        | V | F | V | F | F |
        | F | V | F | V | V |
        | F | F | F | V | V |

        La colonna finale è V, F, V, V: la stessa di $p \Rightarrow q$. Infatti l'enunciato dice che non può succedere $p$ vera e $q$ falsa.

4. Scrivere la negazione di: «per ogni $\varepsilon > 0$ esiste $n_0$ tale che per ogni $n > n_0$ si ha $|a_n| < \varepsilon$».

    ??? question "Soluzione"
        «Esiste $\varepsilon > 0$ tale che per ogni $n_0$ esiste $n > n_0$ con $|a_n| \geq \varepsilon$». La disuguaglianza stretta $<$ negata diventa $\geq$.

5. Dire se è vera e poi negare: «$\forall x \in \mathbb{R}\ \exists y \in \mathbb{R}: y > x^2$». È vera anche scambiando i quantificatori?

    ??? question "Soluzione"
        È vera: dato $x$, basta $y = x^2 + 1$. Negazione: $\exists x \in \mathbb{R}\ \forall y \in \mathbb{R}: y \leq x^2$. Scambiando si ottiene $\exists y\ \forall x: y > x^2$, che è falsa: per ogni $y$ fissato basta prendere $x$ con $x^2 \geq y$ (per esempio $x = |y| + 1$).

6. Smentire con un controesempio: «per ogni intero $n$, il numero $n^2 + n + 11$ è primo».

    ??? question "Soluzione"
        Per $n = 10$ si ottiene $100 + 10 + 11 = 121 = 11^2$, che non è primo. In generale $n = 11$ dà $11 \cdot 13$. Un solo controesempio basta a rendere falsa la proposizione.

7. Dimostrare per contronominale: se $n^2$ è dispari, allora $n$ è dispari.

    ??? question "Soluzione"
        Contronominale: se $n$ è pari, $n^2$ è pari. Se $n = 2k$, $n^2 = 4k^2 = 2(2k^2)$, che è pari.

---

!!! note "Vedi anche"
    [Insiemi](02-insiemi.md) — le operazioni fra insiemi sono la traduzione dei connettivi «o», «e», «non».
