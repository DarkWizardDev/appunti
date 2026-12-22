# Numeri interi in binario

Un calcolatore scrive tutti i numeri con due sole cifre, 0 e 1. Questo capitolo spiega come funziona un sistema di numerazione posizionale, come si passa dalla base 10 alla base 2 e viceversa, perché si usano anche le basi 8 e 16, e come si fanno somma e sottrazione in binario. Qui si parla solo di numeri **naturali** (interi senza segno); i negativi sono nel [capitolo 3](03-numeri-con-segno.md).

!!! note "Prerequisiti"
    [Calcolatori e programmi](01-calcolatori-e-programmi.md)

---

## 1. Sistemi posizionali

Nel sistema che usiamo tutti i giorni il valore di una cifra dipende da **dove** si trova. In 307 il 3 vale trecento perché è in terza posizione da destra:

$$
307 = 3 \times 10^2 + 0 \times 10^1 + 7 \times 10^0 .
$$

Un sistema così si dice **posizionale**. Il numero romano CCCVII, invece, si legge sommando i valori dei simboli (C = 100, V = 5, I = 1) indipendentemente dalla posizione, salvo eccezioni come IV: è un sistema **additivo**. Gli additivi sono comodi per contare ma pessimi per calcolare; i posizionali rendono semplici tutte le operazioni, ed è per questo che si sono imposti.

Un sistema posizionale è definito dalla sua **base** $B$:

- le cifre disponibili sono $0, 1, \dots, B-1$;
- la cifra in posizione $i$ (contando da destra e partendo da 0) pesa $B^i$.

!!! tip "Da ricordare"
    Un numero di $N$ cifre $a_{N-1} \dots a_1 a_0$ in base $B$ vale

    $$
    A = \sum_{i=0}^{N-1} a_i \, B^i = a_{N-1}B^{N-1} + \dots + a_1 B + a_0 .
    $$

Quando la base non è chiara dal contesto si scrive come pedice: $307_{10}$, $101_2$.

---

## 2. Il sistema binario

In base 2 le cifre sono solo 0 e 1, e ciascuna si chiama **bit** (dall'inglese *binary digit*). I pesi sono le potenze di 2.

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $2^i$ | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 65 536 |

Conviene ricordare le potenze fino a $2^{10} = 1024$: si usano di continuo.

I primi numeri binari:

| decimale | binario | decimale | binario |
| --- | --- | --- | --- |
| 0 | 0 | 8 | 1000 |
| 1 | 1 | 9 | 1001 |
| 2 | 10 | 10 | 1010 |
| 3 | 11 | 11 | 1011 |
| 4 | 100 | 12 | 1100 |
| 5 | 101 | 13 | 1101 |
| 6 | 110 | 14 | 1110 |
| 7 | 111 | 15 | 1111 |

### 2.1 Da binario a decimale

Si applica la definizione: si sommano i pesi delle posizioni in cui c'è un 1.

$$
110101_2 = 1 \cdot 32 + 1 \cdot 16 + 0 \cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = 53_{10}.
$$

### 2.2 Da decimale a binario: divisioni successive

Si divide il numero per 2, poi si divide il quoziente per 2, e così via finché il quoziente diventa 0. I **resti**, letti dall'ultimo al primo, sono le cifre binarie.

Esempio: $45_{10}$.

| divisione | quoziente | resto |
| --- | --- | --- |
| 45 : 2 | 22 | **1** ← cifra meno significativa |
| 22 : 2 | 11 | **0** |
| 11 : 2 | 5 | **1** |
| 5 : 2 | 2 | **1** |
| 2 : 2 | 1 | **0** |
| 1 : 2 | 0 | **1** ← cifra più significativa |

Leggendo i resti dal basso verso l'alto: $45_{10} = 101101_2$. Verifica: $32 + 8 + 4 + 1 = 45$.

Perché funziona? Il resto della divisione per 2 dice se il numero è pari o dispari, cioè proprio la cifra $a_0$ (l'unica che non è moltiplicata per una potenza di 2 maggiore di 1). Il quoziente è il numero «spostato a destra» di una posizione, e il procedimento si ripete per le cifre successive.

!!! info "Approfondimento"
    Per numeri piccoli c'è un metodo più rapido a mente: si cerca la potenza di 2 più grande che ci sta, la si sottrae e si ripete. Per 200: $200 - 128 = 72$, $72 - 64 = 8$, $8 - 8 = 0$. Le potenze usate sono 128, 64 e 8, quindi $200 = 11001000_2$.

---

## 3. Quanti numeri con N bit

Con 1 bit si scrivono 2 numeri (0, 1); con 2 bit 4 numeri (00, 01, 10, 11); ogni bit in più raddoppia le combinazioni.

!!! tip "Da ricordare"
    Con $N$ bit si hanno $2^N$ combinazioni diverse. Usate per i naturali, rappresentano i valori

    $$
    0 \le x \le 2^N - 1 .
    $$

| bit | combinazioni | minimo | massimo |
| --- | --- | --- | --- |
| 4 | 16 | 0 | 15 |
| 8 | 256 | 0 | 255 |
| 16 | 65 536 | 0 | 65 535 |
| 32 | 4 294 967 296 | 0 | 4 294 967 295 |

Al contrario, per scrivere un numero $x \ge 1$ servono almeno $\lceil \log_2 (x+1) \rceil$ bit. Per esempio 1000 richiede 10 bit, perché $2^9 = 512 \le 1000 < 1024 = 2^{10}$.

### 3.1 Bit, byte, word

- Il **bit** è la singola cifra binaria.
- Il **byte** è un gruppo di 8 bit, l'unità con cui si misurano memorie e file.
- La **word** (parola) è il gruppo di byte che il processore tratta in un colpo solo: tipicamente 1, 2, 4 o 8 byte.

In un numero binario il bit più a sinistra, che ha il peso maggiore, si chiama **MSB** (*most significant bit*, bit più significativo); quello più a destra è l'**LSB** (*least significant bit*).

!!! warning "Attenzione"
    Per le dimensioni di memorie e file si usano due famiglie di prefissi. Quelli del Sistema Internazionale sono potenze di 10: 1 kB = 1000 byte, 1 MB = $10^6$ byte, 1 GB = $10^9$ byte. Quelli binari sono potenze di 2: 1 KiB = 1024 byte, 1 MiB = $2^{20}$ byte, 1 GiB = $2^{30}$ byte. Nell'uso comune «KB» e «MB» indicano spesso le potenze di 2: controlla sempre quale convenzione usa il testo.

---

## 4. Basi 8 e 16

Una fila di 32 bit è illeggibile per una persona. Le basi **8** (ottale) e **16** (esadecimale) servono a scrivere lo stesso numero in modo compatto, perché si convertono da e verso il binario **senza fare conti**.

- In base 8 le cifre sono 0…7, e ogni cifra ottale corrisponde esattamente a **3 bit** ($8 = 2^3$).
- In base 16 servono 16 cifre: 0…9 e poi A = 10, B = 11, C = 12, D = 13, E = 14, F = 15. Ogni cifra esadecimale corrisponde a **4 bit** ($16 = 2^4$).

| esadecimale | binario | esadecimale | binario |
| --- | --- | --- | --- |
| 0 | 0000 | 8 | 1000 |
| 1 | 0001 | 9 | 1001 |
| 2 | 0010 | A | 1010 |
| 3 | 0011 | B | 1011 |
| 4 | 0100 | C | 1100 |
| 5 | 0101 | D | 1101 |
| 6 | 0110 | E | 1110 |
| 7 | 0111 | F | 1111 |

**Da binario a base 16 (o 8):** si raggruppano i bit da destra a gruppi di 4 (o 3), aggiungendo zeri a sinistra se serve, e si sostituisce ogni gruppo con la sua cifra.

$$
200_{10} = 1100\,1000_2 = \mathrm{C8}_{16}, \qquad 200_{10} = 011\,001\,000_2 = 310_8 .
$$

**Da base 16 a binario:** ogni cifra diventa 4 bit.

$$
\mathrm{3F7}_{16} = 0011\;1111\;0111_2 = 1015_{10}.
$$

L'esadecimale si incontra spesso: nei codici dei colori delle pagine web (`#FF8800`), negli indirizzi di memoria, nei codici dei caratteri Unicode ([capitolo 5](05-codifica-dei-caratteri.md)).

### 4.1 Le basi in Python

```python
print(0b101101, 0o55, 0x2D)   # tre modi di scrivere 45: stampa 45 45 45
print(bin(45), oct(45), hex(45))   # 0b101101 0o55 0x2d
print(int("101101", 2))       # da stringa in base 2 a intero: 45
print(int("C8", 16))          # 200
```

I prefissi `0b`, `0o`, `0x` indicano un numero scritto in base 2, 8 o 16; `bin`, `oct` e `hex` fanno il contrario e restituiscono una stringa; `int(testo, base)` interpreta un testo in una base qualsiasi.

---

## 5. Somma in binario

Si procede come in colonna in base 10, da destra verso sinistra, con le regole:

| | | somma | riporto |
| --- | --- | --- | --- |
| 0 + 0 | | 0 | 0 |
| 0 + 1 = 1 + 0 | | 1 | 0 |
| 1 + 1 | | 0 | 1 |
| 1 + 1 + 1 (con riporto) | | 1 | 1 |

Il riporto si chiama anche **carry**. Esempio, $5 + 3$ su 4 bit:

```text
riporti   1 1 1
          0 1 0 1     (5)
        + 0 0 1 1     (3)
        ---------
          1 0 0 0     (8)
```

Esempio su 8 bit, $91 + 54$:

```text
riporti   1 1 1 1 1 1
          0 1 0 1 1 0 1 1     (91)
        + 0 0 1 1 0 1 1 0     (54)
        -----------------
          1 0 0 1 0 0 0 1     (145)
```

## 6. Sottrazione in binario

Anche qui si procede in colonna. Quando si deve fare $0 - 1$ si prende in **prestito** (*borrow*) un 1 dalla colonna a sinistra, che in questa colonna vale 2: $2 - 1 = 1$.

| | differenza | prestito |
| --- | --- | --- |
| 0 − 0 | 0 | 0 |
| 1 − 0 | 1 | 0 |
| 1 − 1 | 0 | 0 |
| 0 − 1 | 1 | 1 |

Esempio, $12 - 5$ su 4 bit:

```text
prestiti  1 1 1
          1 1 0 0     (12)
        - 0 1 0 1     (5)
        ---------
          0 1 1 1     (7)
```

Nella pratica i calcolatori non sottraggono così: usano il complemento a due e trasformano ogni sottrazione in una somma ([capitolo 3](03-numeri-con-segno.md)).

---

## 7. Overflow

!!! tip "Da ricordare"
    Si ha **overflow** quando il risultato di un'operazione non è rappresentabile con lo stesso numero di bit degli operandi. Per i naturali in binario: c'è overflow se la somma produce un riporto oltre l'MSB (o la sottrazione un prestito oltre l'MSB).

L'overflow non è una proprietà di un numero ma di un'**operazione**: 11 e 6 stanno benissimo su 4 bit, la loro somma 17 no.

```text
riporti 1 1 1
          1 0 1 1     (11)
        + 0 1 1 0     (6)
        ---------
        1 0 0 0 1     → su 4 bit resta 0001, cioè 1 invece di 17
```

Il riporto finale «cade fuori» e il risultato è sbagliato.

### 7.1 Overflow nei linguaggi di programmazione

In molti linguaggi gli interi hanno un numero fisso di bit, spesso 32. In quei linguaggi, sommando 1 al massimo valore rappresentabile si ottiene un risultato che «riparte» dal fondo dell'intervallo, senza alcun messaggio di errore. È un difetto pericoloso, che ha causato guasti reali.

Python si comporta diversamente: i suoi interi hanno **precisione arbitraria**, cioè usano tutti i bit che servono. Una somma fra interi Python non va mai in overflow.

```python
print(2 ** 100)        # 1267650600228229401496703205376
print(2 ** 64 + 1)     # 18446744073709551617, senza problemi
```

!!! warning "Attenzione"
    La precisione arbitraria vale solo per gli interi (`int`). I numeri con la virgola (`float`) hanno un numero fisso di bit e un intervallo limitato ([capitolo 4](04-numeri-reali-in-virgola-mobile.md)).

---

## Esercizi

1. Convertire $77_{10}$ in binario, ottale ed esadecimale.

    ??? question "Soluzione"
        Divisioni successive: 77 → 38 r 1 → 19 r 0 → 9 r 1 → 4 r 1 → 2 r 0 → 1 r 0 → 0 r 1. Resti dal basso: $1001101_2$ (verifica: $64 + 8 + 4 + 1 = 77$). A gruppi di 3: $001\,001\,101 = 115_8$. A gruppi di 4: $0100\,1101 = \mathrm{4D}_{16}$.

2. Convertire $11100110_2$ in decimale e in esadecimale.

    ??? question "Soluzione"
        $128 + 64 + 32 + 4 + 2 = 230$. A gruppi di 4: $1110\,0110 = \mathrm{E6}_{16}$. Verifica: $14 \cdot 16 + 6 = 230$.

3. Convertire $\mathrm{1A3}_{16}$ in binario e in decimale.

    ??? question "Soluzione"
        $0001\;1010\;0011_2$. In decimale: $1 \cdot 256 + 10 \cdot 16 + 3 = 419$.

4. Quanti bit servono per dare un codice diverso a ciascuno di 1000 studenti? E a 1024? E a 1025?

    ??? question "Soluzione"
        Servono $N$ bit con $2^N \ge$ numero di studenti. $2^{10} = 1024$, quindi 10 bit bastano per 1000 e per 1024; per 1025 ne servono 11.

5. Eseguire su 8 bit la somma $10110100_2 + 01101100_2$. C'è overflow? Verificare in decimale.

    ??? question "Soluzione"
        ```text
        riporti 1 1 1 1 1 1
                  1 0 1 1 0 1 0 0     (180)
                + 0 1 1 0 1 1 0 0     (108)
                -----------------
                1 0 0 1 0 0 0 0 0
        ```
        C'è un riporto oltre l'MSB: overflow. Su 8 bit resta $00100000_2 = 32$, mentre il risultato vero è $288 > 255$. Infatti $288 - 256 = 32$.

6. Eseguire su 8 bit $01010010_2 - 00011011_2$ e verificare in decimale.

    ??? question "Soluzione"
        In decimale: $82 - 27 = 55$. In colonna si ottiene $00110111_2$, cioè $32 + 16 + 4 + 2 + 1 = 55$. Nessun prestito oltre l'MSB, quindi niente overflow.

7. Il massimo valore di un intero naturale su 16 bit, scritto in esadecimale, è FFFF. Quanto vale in decimale? Che cosa si ottiene, su 16 bit, sommandogli 1?

    ??? question "Soluzione"
        $\mathrm{FFFF}_{16} = 2^{16} - 1 = 65\,535$. Sommando 1 si ottiene $1\,0000_{16}$, che ha 17 bit: su 16 bit resta 0, con overflow.

---

!!! note "Vedi anche"
    [Numeri con segno](03-numeri-con-segno.md) — come si rappresentano gli interi negativi e perché il complemento a due semplifica le sottrazioni.
