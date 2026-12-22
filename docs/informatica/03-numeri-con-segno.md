# Numeri con segno

Per i numeri negativi serve un modo di scrivere il segno con i soli bit 0 e 1. L'idea più ovvia, un bit per il segno, funziona male nei calcoli. Quella usata da quasi tutti i processori, il **complemento a due**, è meno intuitiva ma rende somma e sottrazione la stessa operazione.

!!! note "Prerequisiti"
    [Numeri interi in binario](02-numeri-interi-in-binario.md)

---

## 1. Modulo e segno

La soluzione più naturale imita quello che facciamo a mano: un bit per il segno e gli altri per il valore assoluto.

!!! tip "Da ricordare"
    Nella codifica **modulo e segno** su $N$ bit:

    - il primo bit (l'MSB) è il segno: 0 per positivo, 1 per negativo;
    - gli altri $N-1$ bit contengono il valore assoluto (il **modulo**) in binario.

Su 4 bit:

| decimale | modulo e segno |
| --- | --- |
| +5 | 0101 |
| −5 | 1101 |
| +0 | 0000 |
| −0 | 1000 |

Con $N-1$ bit di modulo si arriva a $2^{N-1} - 1$, quindi l'intervallo è

$$
-(2^{N-1} - 1) \le x \le +(2^{N-1} - 1).
$$

Su 8 bit si va da −127 a +127; su 16 bit da −32 767 a +32 767.

### Somma in modulo e segno

Per sommare due numeri in modulo e segno si fa quello che si fa a mano con i numeri relativi: si guardano prima i segni, poi si lavora sui soli moduli.

!!! tip "Da ricordare"
    Somma $A + B$ in modulo e segno su $N$ bit:

    - **segni uguali**: si sommano i moduli (gli ultimi $N-1$ bit) e il risultato prende quel segno. Se la somma dei moduli non sta in $N-1$ bit c'è **overflow**;
    - **segni diversi**: si sottrae il modulo minore dal maggiore e il risultato prende il segno di quello con il modulo maggiore. Qui l'overflow è impossibile, perché il modulo del risultato non supera il maggiore dei due moduli. Se i moduli sono uguali il risultato è zero, che si scrive con il segno 0.

Tre esempi su 8 bit (1 bit di segno e 7 di modulo):

| somma | codifiche | segni | conto sui moduli | risultato |
| --- | --- | --- | --- | --- |
| $(+45) + (-28)$ | $00101101$, $10011100$ | diversi | $0101101 - 0011100 = 0010001$ | $00010001 = +17$ |
| $(-50) + (-40)$ | $10110010$, $10101000$ | uguali | $0110010 + 0101000 = 1011010$ | $11011010 = -90$ |
| $(+100) + (+30)$ | $01100100$, $00011110$ | uguali | $1100100 + 0011110 = 10000010$ | 8 bit di modulo: overflow |

Nell'ultimo caso il risultato vero, 130, supera il massimo $+127$.

### Perché non basta

- **Lo zero è doppio**: 0000 e 1000 rappresentano lo stesso numero. Si spreca una combinazione e ogni confronto con zero deve controllarne due.
- **Le operazioni dipendono dai segni**: come si è visto, per sommare bisogna prima confrontare i segni e poi decidere se sommare o sottrarre i moduli, e quale dei due sottrarre dall'altro. Un circuito che fa tutto questo è complicato e lento.

Modulo e segno si usa ancora dove serve la sola rappresentazione, per esempio per il segno dei numeri in virgola mobile ([capitolo 4](04-numeri-reali-in-virgola-mobile.md)), ma non per fare conti sugli interi.

---

## 2. Complemento a due

L'idea è tenere il numero **interamente posizionale**, come per i naturali, e mettere il segno nel peso dell'MSB.

!!! tip "Da ricordare"
    Nella codifica in **complemento a due** (C2) su $N$ bit, l'MSB ha peso **negativo** $-2^{N-1}$; tutti gli altri bit hanno il solito peso positivo $2^i$.

    $$
    x = -a_{N-1}\, 2^{N-1} + \sum_{i=0}^{N-2} a_i \, 2^i
    $$

Su 6 bit i pesi sono $-32, 16, 8, 4, 2, 1$. Quindi

$$
110010_{C2} = -32 + 16 + 2 = -14, \qquad 010010_{C2} = 16 + 2 = 18 .
$$

Conseguenze immediate:

- l'MSB indica ancora il segno: se vale 1 il numero è negativo, perché $-2^{N-1}$ è più grande in valore assoluto della somma di tutti gli altri pesi;
- i numeri positivi si scrivono come in binario naturale, con lo 0 davanti;
- lo zero è uno solo: $00\dots0$;
- $11\dots1$ vale sempre $-1$ (per esempio su 4 bit: $-8 + 4 + 2 + 1 = -1$).

### 2.1 Intervallo

Il valore più negativo è $10\dots0 = -2^{N-1}$; il più grande è $01\dots1 = 2^{N-1} - 1$.

$$
-2^{N-1} \le x \le 2^{N-1} - 1
$$

| bit | minimo | massimo |
| --- | --- | --- |
| 4 | −8 | +7 |
| 8 | −128 | +127 |
| 16 | −32 768 | +32 767 |
| 32 | −2 147 483 648 | +2 147 483 647 |

L'intervallo è asimmetrico: c'è un negativo in più, perché lo zero occupa una delle combinazioni «non negative».

### 2.2 Da decimale a complemento a due

- Se il numero è **positivo** (o zero), si converte in binario e si completa con zeri a sinistra fino a $N$ bit.
- Se è **negativo**:
    1. si converte in binario il valore assoluto, su $N$ bit;
    2. si invertono tutti i bit (0 → 1, 1 → 0);
    3. si somma 1, sempre su $N$ bit.

Esempio: $-22$ su 6 bit.

1. $22 = 010110$
2. bit invertiti: $101001$
3. più 1: $101010$

Verifica: $-32 + 8 + 2 = -22$.

Lo stesso procedimento, applicato a un numero negativo, dà il suo opposto positivo: invertire e sommare 1 è il modo per **cambiare segno** in complemento a due.

!!! info "Approfondimento"
    Due scorciatoie equivalenti.

    - Il complemento a due di $-x$ su $N$ bit è il binario naturale di $2^N - x$. Per $-22$ su 6 bit: $64 - 22 = 42 = 101010_2$.
    - A mano: si copiano i bit da destra fino al primo 1 compreso, poi si invertono tutti gli altri. $010110$ → si copiano «10», si invertono «0101» in «1010» → $101010$.

### 2.3 Estendere a più bit

Per passare da $N$ a più bit senza cambiare valore si ripete l'MSB a sinistra (**estensione del segno**): $-3$ su 4 bit è $1101$, su 8 bit è $11111101$; $+3$ è $0011$ e diventa $00000011$.

---

## 3. Operazioni in complemento a due

Il vantaggio decisivo: **le regole della somma binaria si applicano a tutti i bit, segno compreso**, senza guardare i segni degli operandi. Il riporto oltre l'MSB si scarta sempre.

E la sottrazione non serve: $A - B = A + (-B)$, e $-B$ si ottiene invertendo i bit di $B$ e sommando 1. Un solo circuito, il sommatore, fa entrambe le operazioni.

### 3.1 Somma

$45 + (-70)$ su 8 bit. $45 = 00101101$; $70 = 01000110$, quindi $-70 = 10111001 + 1 = 10111010$.

```text
          0 0 1 0 1 1 0 1     (+45)
        + 1 0 1 1 1 0 1 0     (−70)
        -----------------
          1 1 1 0 0 1 1 1     (−25)
```

Verifica: $-128 + 64 + 32 + 4 + 2 + 1 = -25$.

### 3.2 Sottrazione come somma

$45 - (-70)$: si somma a 45 l'opposto di $-70$, cioè $+70 = 01000110$.

```text
          0 0 1 0 1 1 0 1     (+45)
        + 0 1 0 0 0 1 1 0     (+70)
        -----------------
          0 1 1 1 0 0 1 1     (+115)
```

### 3.3 Il riporto finale si scarta

$-1 + (-1)$ su 4 bit:

```text
          1 1 1 1     (−1)
        + 1 1 1 1     (−1)
        ---------
        1 1 1 1 0     → si scarta il riporto: 1110 = −2
```

Il riporto oltre l'MSB **non** indica un errore: il risultato su 4 bit è giusto.

### 3.4 Overflow

In complemento a due l'overflow si riconosce dai segni, non dal riporto.

!!! tip "Da ricordare"
    - Se gli addendi hanno **segni diversi**, l'overflow è impossibile: il risultato sta fra i due.
    - Se gli addendi hanno lo **stesso segno**, c'è overflow quando il risultato ha il **segno opposto**.

Esempio: $100 + 50$ su 8 bit, dove il massimo è 127.

```text
          0 1 1 0 0 1 0 0     (+100)
        + 0 0 1 1 0 0 1 0     (+50)
        -----------------
          1 0 0 1 0 1 1 0     → −106
```

Due positivi danno un risultato con MSB 1, cioè negativo: overflow. Il valore vero, 150, non è rappresentabile su 8 bit.

!!! warning "Attenzione"
    Non confondere riporto e overflow. Per i **naturali** l'overflow è il riporto oltre l'MSB. In **complemento a due** quel riporto si ignora, e l'overflow si legge dalla coerenza dei segni.

!!! info "Approfondimento"
    Perché funziona? Su $N$ bit il sommatore calcola sempre il risultato **modulo $2^N$**, cioè butta via tutto ciò che supera $2^N$. Il complemento a due rappresenta $-x$ proprio come $2^N - x$, e $(2^N - x)$ si comporta, modulo $2^N$, esattamente come $-x$. Così il circuito non ha bisogno di sapere quali numeri sono negativi.

---

## 4. Riepilogo

| codifica | minimo | massimo | −1 | 0 | +1 | come si vede l'overflow |
| --- | --- | --- | --- | --- | --- | --- |
| binario naturale | 0 | $2^N - 1$ | non esiste | 00…0 | 00…01 | riporto (o prestito) oltre l'MSB |
| modulo e segno | $-(2^{N-1}-1)$ | $2^{N-1}-1$ | 10…01 | 00…0 e 10…0 | 00…01 | con segni uguali, la somma dei moduli non sta in $N-1$ bit |
| complemento a due | $-2^{N-1}$ | $2^{N-1}-1$ | 11…1 | 00…0 | 00…01 | segno del risultato opposto a quello di due addendi concordi |

Gli interi `int` di Python, come detto nel [capitolo 2](02-numeri-interi-in-binario.md), non hanno un numero fisso di bit e non vanno in overflow; il complemento a due resta però il modo in cui il processore lavora sotto, e lo si ritrova in tutti i linguaggi con interi di dimensione fissa.

---

## Esercizi

1. Scrivere $-37$ su 8 bit in modulo e segno e in complemento a due.

    ??? question "Soluzione"
        $37 = 00100101$. Modulo e segno: $10100101$. Complemento a due: inversione $11011010$, più 1: $11011011$. Verifica: $-128 + 64 + 16 + 8 + 2 + 1 = -37$.

2. La sequenza $10011100$ quanto vale se letta come naturale, come modulo e segno e come complemento a due?

    ??? question "Soluzione"
        Naturale: $128 + 16 + 8 + 4 = 156$. Modulo e segno: segno negativo, modulo $0011100 = 28$, quindi $-28$. Complemento a due: $-128 + 28 = -100$.

3. Qual è l'intervallo dei numeri rappresentabili in complemento a due su 12 bit? E in modulo e segno?

    ??? question "Soluzione"
        Complemento a due: da $-2^{11} = -2048$ a $2^{11} - 1 = 2047$. Modulo e segno: da $-2047$ a $+2047$.

4. Eseguire in complemento a due su 4 bit, indicando se c'è overflow: (a) $0110 + 0011$; (b) $1100 + 1110$; (c) $0111 + 1001$.

    ??? question "Soluzione"
        (a) $6 + 3$: risultato $1001$, che vale $-7$. Due positivi danno un negativo: overflow (9 non sta in $[-8, 7]$).
        (b) $-4 + (-2)$: $1\,1010$, si scarta il riporto: $1010 = -6$. Due negativi, risultato negativo: niente overflow.
        (c) $7 + (-7)$: $1\,0000$, si scarta il riporto: $0000 = 0$. Segni diversi: l'overflow è impossibile.

5. Calcolare $23 - 41$ su 8 bit trasformando la sottrazione in una somma.

    ??? question "Soluzione"
        $23 = 00010111$. $41 = 00101001$, quindi $-41 = 11010110 + 1 = 11010111$. Somma: $00010111 + 11010111 = 11101110$. Verifica: $-128 + 64 + 32 + 8 + 4 + 2 = -18$.

6. Perché in complemento a due su $N$ bit il numero $-2^{N-1}$ non ha un opposto rappresentabile? Che cosa si ottiene applicando la regola «inverti e somma 1» a $1000$ su 4 bit?

    ??? question "Soluzione"
        L'opposto sarebbe $+2^{N-1}$, che supera il massimo $2^{N-1} - 1$. Su 4 bit: $1000$ invertito dà $0111$, più 1 dà $1000$ di nuovo, cioè ancora $-8$. È un caso di overflow.

---

!!! note "Vedi anche"
    [Numeri reali in virgola mobile](04-numeri-reali-in-virgola-mobile.md) — come si scrivono i numeri con la virgola, dove ricompare il bit di segno.
