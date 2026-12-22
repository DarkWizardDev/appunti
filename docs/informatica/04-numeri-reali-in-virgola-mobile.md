# Numeri reali in virgola mobile

I numeri con la virgola sono infiniti anche in un intervallo piccolissimo, mentre un calcolatore ha a disposizione un numero finito di bit. Ogni rappresentazione è quindi un compromesso. Questo capitolo spiega le due strategie, virgola fissa e virgola mobile, lo standard IEEE 754 usato da tutti i processori moderni e le conseguenze pratiche per chi programma: perché `0.1 + 0.2` non dà esattamente `0.3`.

!!! note "Prerequisiti"
    [Numeri interi in binario](02-numeri-interi-in-binario.md) · [Numeri con segno](03-numeri-con-segno.md)

---

## 1. Frazioni in binario

La notazione posizionale vale anche a destra della virgola: le cifre dopo la virgola pesano $B^{-1}, B^{-2}, \dots$ In base 10 $0{,}25 = 2 \cdot 10^{-1} + 5 \cdot 10^{-2}$; in base 2 i pesi sono $\tfrac12, \tfrac14, \tfrac18, \dots$

$$
101{,}011_2 = 4 + 1 + \tfrac14 + \tfrac18 = 5{,}375 .
$$

### 1.1 Da decimale a binario: moltiplicazioni successive

Per la parte frazionaria si moltiplica per 2: la parte intera del prodotto (0 o 1) è la cifra successiva, la parte frazionaria si moltiplica di nuovo.

$0{,}625$:

| prodotto | cifra | resta |
| --- | --- | --- |
| $0{,}625 \times 2 = 1{,}25$ | 1 | 0,25 |
| $0{,}25 \times 2 = 0{,}5$ | 0 | 0,5 |
| $0{,}5 \times 2 = 1{,}0$ | 1 | 0 → fine |

Quindi $0{,}625 = 0{,}101_2$.

Con $0{,}1$, invece:

| prodotto | cifra |
| --- | --- |
| $0{,}1 \times 2 = 0{,}2$ | 0 |
| $0{,}2 \times 2 = 0{,}4$ | 0 |
| $0{,}4 \times 2 = 0{,}8$ | 0 |
| $0{,}8 \times 2 = 1{,}6$ | 1 |
| $0{,}6 \times 2 = 1{,}2$ | 1 |
| $0{,}2 \times 2 = 0{,}4$ | 0 ← si ripete |

$$
0{,}1_{10} = 0{,}0\overline{0011}_2
$$

!!! tip "Da ricordare"
    Un numero con un numero finito di cifre decimali può avere infinite cifre binarie. In base 2 sono esatti solo i numeri della forma $\dfrac{k}{2^n}$, come 0,5, 0,25, 0,375. Numeri come 0,1, 0,2, 0,3 vengono necessariamente **approssimati**.

È lo stesso fenomeno per cui $1/3$ in base 10 diventa $0{,}333\ldots$: dipende dalla base, non dal numero.

---

## 2. Virgola fissa e virgola mobile

### 2.1 Virgola fissa

Con $N$ bit se ne riservano $M$ alla parte frazionaria e $N - M$ alla parte intera, con una virgola «immaginaria» in posizione fissa. Su 8 bit con 4 bit frazionari, $0101\,1000$ vale $0101{,}1000_2 = 5{,}5$.

È semplice e le operazioni sono quelle degli interi. Il limite è che la **precisione è fissa**: con 4 bit frazionari il passo minimo è $1/16$ ovunque, sia per numeri vicini a zero (dove sarebbe troppo grossolano) sia per numeri grandi. E l'intervallo è ridotto: su 8 bit si arriva a poco meno di 16.

### 2.2 Virgola mobile

È la notazione scientifica, in base 2. Ogni numero si scrive come

$$
x = \pm\, M \times 2^{E}
$$

e in memoria si conservano tre campi: il **segno**, l'**esponente** $E$ (con il suo segno) e la **mantissa** $M$. La virgola «si sposta» in base all'esponente, da cui il nome.

Il vantaggio è che la precisione è **relativa**: si hanno sempre circa le stesse cifre significative, sia per numeri enormi (esponente grande) sia per numeri piccolissimi (esponente molto negativo). È la scelta giusta per le grandezze fisiche, dove interessa l'errore percentuale.

---

## 3. Lo standard IEEE 754

Tutti i processori moderni seguono lo standard IEEE 754, che fissa i formati e il modo di arrotondare.

**Normalizzazione.** La mantissa si scrive sempre nella forma $1{,}\text{xxx}_2$, cioè con $1 \le M < 2$. Visto che la prima cifra è sempre 1, non si memorizza: si conservano solo le cifre dopo la virgola, guadagnando un bit di precisione gratis.

**Esponente con eccesso.** L'esponente non si memorizza in complemento a due ma sommandogli una costante, l'**eccesso** (*bias*), così che il campo sia sempre un naturale.

| formato | totale | segno | esponente | mantissa | eccesso | cifre decimali significative |
| --- | --- | --- | --- | --- | --- | --- |
| singola precisione | 32 bit | 1 | 8 | 23 | 127 | circa 7 |
| doppia precisione | 64 bit | 1 | 11 | 52 | 1023 | circa 15–16 |

Il valore di un numero normalizzato è

$$
x = (-1)^{s} \times 1{,}m \times 2^{\,e - \text{eccesso}} .
$$

### 3.1 Esempio: $-6{,}75$ in singola precisione

1. In binario: $6{,}75 = 110{,}11_2$ (perché $0{,}75 = \tfrac12 + \tfrac14$).
2. Normalizzato: $110{,}11 = 1{,}1011 \times 2^{2}$.
3. Segno: negativo, $s = 1$.
4. Esponente: $2 + 127 = 129 = 10000001_2$.
5. Mantissa (senza l'1 iniziale): $1011$ seguito da 19 zeri.

```text
1 | 10000001 | 10110000000000000000000
```

In esadecimale, a gruppi di 4 bit: `C0D80000`.

### 3.2 Valori speciali

Alcune combinazioni del campo esponente sono riservate:

- esponente e mantissa tutti a 0: lo **zero** (con il suo segno, quindi esistono $+0$ e $-0$);
- esponente tutto a 1 e mantissa a 0: **infinito**, $\pm\infty$, il risultato di un overflow;
- esponente tutto a 1 e mantissa diversa da 0: **NaN** (*not a number*), il risultato di operazioni senza senso come $\infty - \infty$.

!!! info "Approfondimento"
    Con l'esponente tutto a 0 e mantissa non nulla si hanno i numeri **denormalizzati**: la mantissa diventa $0{,}m$ invece di $1{,}m$. Servono a riempire con gradualità lo spazio fra il più piccolo numero normalizzato e lo zero, perdendo precisione.

### 3.3 Intervallo, overflow e underflow

In singola precisione i valori assoluti normalizzati vanno da circa $1{,}2 \times 10^{-38}$ a circa $3{,}4 \times 10^{38}$.

```text
  −∞ ◄── overflow ──┤ −3,4·10³⁸ … −1,2·10⁻³⁸ ├── underflow (≈ 0) ──┤ 1,2·10⁻³⁸ … 3,4·10³⁸ ├── overflow ──► +∞
```

- Un risultato troppo grande in valore assoluto va in **overflow** e diventa $\pm\infty$.
- Un risultato troppo vicino a zero va in **underflow** e diventa 0 (passando prima per i denormalizzati).

---

## 4. Conseguenze per chi programma

### 4.1 Errori di arrotondamento

I numeri «normali» del mondo decimale sono approssimati, e gli errori si vedono:

```python
print(0.1 + 0.2)          # 0.30000000000000004
print(0.1 + 0.2 == 0.3)   # False
print(f"{0.1:.20f}")      # 0.10000000000000000555: prime 20 cifre del valore memorizzato
```

Gli errori si accumulano con le operazioni:

```python
totale = 0.0
for _ in range(10):
    totale = totale + 0.1
print(totale)             # 0.9999999999999999
```

### 4.2 La somma non è associativa

In aritmetica esatta $(a + b) + c = a + (b + c)$. In virgola mobile no, perché ogni operazione arrotonda il suo risultato.

```python
a = 1e16
print((a + 1.0) - a)      # 0.0
print((a - a) + 1.0)      # 1.0
```

Vicino a $10^{16}$ due numeri double consecutivi distano 2: $10^{16} + 1$ non è rappresentabile e viene arrotondato a $10^{16}$, così l'1 si perde. Facendo prima la sottrazione, l'1 sopravvive.

!!! warning "Attenzione"
    Sommare un numero molto piccolo a uno molto grande può non avere alcun effetto. Quando si sommano molti valori di ordini di grandezza diversi, conviene sommare prima i più piccoli.

### 4.3 Confrontare due float

Il test `x == y` fra numeri calcolati è quasi sempre una cattiva idea. Si controlla invece che siano **abbastanza vicini**:

```python
import math

x = 0.1 + 0.2
print(abs(x - 0.3) < 1e-9)      # True: tolleranza assoluta scelta da noi
print(math.isclose(x, 0.3))     # True: tolleranza relativa, di default 1e-9
```

`math.isclose` usa una tolleranza **relativa**, che funziona sia per numeri grandi sia per numeri piccoli. Se uno dei due numeri può essere zero, va aggiunta una tolleranza assoluta: `math.isclose(x, 0.0, abs_tol=1e-12)`.

### 4.4 I float di Python

In Python il tipo `float` è sempre un **double** (64 bit). I limiti si leggono in `sys.float_info`:

```python
import sys
print(sys.float_info.max)   # 1.7976931348623157e+308
print(sys.float_info.min)   # 2.2250738585072014e-308 (il più piccolo normalizzato)
print(1e308 * 10)           # inf
print(1e-330)               # 0.0
```

A differenza degli interi, che non vanno mai in overflow ([capitolo 2](02-numeri-interi-in-binario.md)), i float rispettano i limiti dello standard come in tutti gli altri linguaggi.

!!! tip "Da ricordare"
    Per le somme di denaro non si usano i float: si lavora in **centesimi interi**, oppure con il modulo `decimal`, che fa i conti in base 10.

---

## Esercizi

1. Convertire in binario $12{,}375$ e $0{,}3$ (quest'ultimo fino a 8 cifre dopo la virgola).

    ??? question "Soluzione"
        $12 = 1100_2$; $0{,}375 = \tfrac14 + \tfrac18 = 0{,}011_2$. Quindi $12{,}375 = 1100{,}011_2$.
        $0{,}3$: $0{,}6 \to 0$; $1{,}2 \to 1$; $0{,}4 \to 0$; $0{,}8 \to 0$; $1{,}6 \to 1$; $1{,}2 \to 1$; $0{,}4 \to 0$; $0{,}8 \to 0$… Si ottiene $0{,}01001100\ldots_2 = 0{,}0\overline{1001}_2$, periodico.

2. Con 8 bit in virgola fissa, 4 per la parte intera e 4 per quella frazionaria, quanto vale $1011\,0110$? Qual è il massimo rappresentabile?

    ??? question "Soluzione"
        $1011{,}0110_2 = 8 + 2 + 1 + \tfrac14 + \tfrac18 = 11{,}375$. Il massimo è $1111{,}1111_2 = 16 - \tfrac1{16} = 15{,}9375$.

3. Scrivere $+10{,}5$ in IEEE 754 singola precisione (campi in binario ed esadecimale).

    ??? question "Soluzione"
        $10{,}5 = 1010{,}1_2 = 1{,}0101 \times 2^3$. Segno 0, esponente $3 + 127 = 130 = 10000010_2$, mantissa $0101$ seguito da zeri.
        `0 | 10000010 | 01010000000000000000000` → `41280000`.

4. Il numero in singola precisione `C1200000` quanto vale?

    ??? question "Soluzione"
        In binario: `1100 0001 0010 0000 …`. Segno 1; esponente $10000010_2 = 130$, cioè $2^{3}$; mantissa $0100\ldots$, cioè $1{,}01_2 = 1{,}25$. Valore: $-1{,}25 \times 8 = -10$.

5. Spiegare perché il seguente ciclo non termina mai, e correggerlo.

    ```python
    x = 0.0
    while x != 1.0:
        x = x + 0.1
    ```

    ??? question "Soluzione"
        Dopo dieci somme `x` vale `0.9999999999999999`, non `1.0`, e alla somma successiva lo supera: la condizione `x != 1.0` resta sempre vera. La soluzione migliore è contare le iterazioni con un intero (`while i < 10:`) e calcolare `x = i / 10`. Con un confronto d'ordine, `while x < 1.0:`, il ciclo termina, ma fa un'iterazione di troppo: dopo dieci somme `x` è ancora appena sotto 1, quindi ne fa un'undicesima e arriva a circa 1,1.

6. Perché `(1e16 + 1.0) - 1e16` dà `0.0` mentre `(1e15 + 1.0) - 1e15` dà `1.0`?

    ??? question "Soluzione"
        Un double ha 53 bit di mantissa, cioè rappresenta esattamente tutti gli interi fino a $2^{53} \approx 9 \times 10^{15}$. $10^{15} + 1$ è sotto questa soglia ed è esatto; $10^{16} + 1$ è sopra, dove i double consecutivi distano 2, e viene arrotondato a $10^{16}$.

---

!!! note "Vedi anche"
    [Variabili e aritmetica](10-variabili-e-aritmetica.md) — interi e float in Python, conversioni e arrotondamenti.
