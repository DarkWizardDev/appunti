# Numeri casuali e simulazioni

Giochi, test e modelli di fenomeni reali hanno bisogno del caso: un dado, una carta pescata, l'arrivo di un cliente. Questo capitolo presenta il modulo `random` di Python e mostra come, ripetendo un esperimento casuale migliaia di volte in un ciclo, si stimano probabilità e grandezze difficili da calcolare: è il **metodo Monte Carlo**.

!!! note "Prerequisiti"
    [Il ciclo for e gli algoritmi con i cicli](16-ciclo-for-e-algoritmi-con-cicli.md)

---

## 1. Numeri pseudocasuali

Un calcolatore esegue istruzioni deterministiche: non può «tirare a sorte». Usa invece un **generatore di numeri pseudocasuali**, un algoritmo che a partire da un valore iniziale, il **seme** (*seed*), produce una sequenza di numeri che *sembrano* casuali: non hanno regolarità evidenti, sono distribuiti uniformemente e la sequenza si ripete solo dopo un numero enorme di valori.

Lo stesso seme produce sempre la stessa sequenza. Di solito Python sceglie il seme da solo (dall'orologio o da altre fonti del sistema), quindi ogni esecuzione è diversa. Fissarlo con `random.seed` rende invece i risultati **riproducibili**, cosa utilissima per controllare un programma:

```python
import random

random.seed(42)
print(random.randint(1, 6), random.randint(1, 6))   # sempre gli stessi due numeri
```

!!! warning "Attenzione"
    I numeri del modulo `random` vanno bene per giochi e simulazioni, non per la sicurezza (password, chiavi crittografiche): conoscendo un po' di valori si può ricostruire la sequenza. Per quegli usi c'è il modulo `secrets`.

---

## 2. Il modulo `random`

| funzione | risultato |
| --- | --- |
| `random()` | un float in $[0, 1)$: può valere 0, mai 1 |
| `uniform(a, b)` | un float fra `a` e `b` |
| `randint(a, b)` | un intero fra `a` e `b`, **entrambi inclusi** |
| `randrange(a, b)` | un intero fra `a` incluso e `b` escluso, come `range` |
| `choice(s)` | un elemento a caso della sequenza `s` (una stringa, una lista…) |
| `shuffle(lista)` | mescola una lista sul posto ([capitolo 21](21-algoritmi-sulle-liste.md)) |
| `seed(n)` | fissa il seme |

```python
import random

dado = random.randint(1, 6)
moneta = random.choice("TC")          # 'T' o 'C'
temperatura = random.uniform(18.0, 24.0)
```

!!! warning "Attenzione"
    `randint(1, 6)` include il 6, a differenza di `range(1, 6)` e `randrange(1, 6)` che si fermano a 5. È una delle poche eccezioni alla regola «fine esclusa».

### 2.1 Da `random()` a un intervallo qualsiasi

Ogni funzione si può ricavare da `random()`. Un float uniforme fra $a$ e $b$:

$$
x = a + (b - a) \cdot r, \qquad r \in [0, 1).
$$

Per esempio `-1 + 2 * random.random()` è uniforme fra −1 e 1. Un intero da 1 a 6: `1 + int(6 * random.random())`.

---

## 3. Simulare un esperimento

Con due dadi, qual è la probabilità che la somma sia 7? Si può calcolare ($6$ casi favorevoli su $36$, cioè $1/6$), ma si può anche **stimare** lanciando i dadi molte volte e contando:

```python
import random

LANCI = 100_000
successi = 0
for i in range(LANCI):
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    if d1 + d2 == 7:
        successi = successi + 1

print(f"Frequenza stimata: {successi / LANCI:.4f}")
print(f"Probabilità teorica: {1 / 6:.4f}")
```

```text
Frequenza stimata: 0.1662
Probabilità teorica: 0.1667
```

(Il primo numero cambia leggermente da un'esecuzione all'altra.) Più lanci si fanno, più la frequenza si avvicina alla probabilità: con 100 lanci l'errore tipico è di qualche punto percentuale, con 100 000 lanci di qualche millesimo. In generale l'errore di una stima di questo tipo decresce come $1/\sqrt{N}$: per dimezzarlo servono quattro volte tanti tentativi.

!!! warning "Attenzione"
    I due dadi vanno lanciati con **due chiamate** distinte. `d = random.randint(1, 6)` seguito da `d + d` simula un dado lanciato una volta e contato due volte: la somma sarebbe sempre pari.

---

## 4. Il metodo Monte Carlo

Il **metodo Monte Carlo** stima una grandezza attraverso molti esperimenti casuali. Si usa quando il calcolo esatto è difficile o impossibile, e in fisica, ingegneria e finanza è uno strumento quotidiano.

### 4.1 Stimare un'area

Quanto vale l'area sotto la parabola $y = x^2$ fra $x = 0$ e $x = 1$? (L'integrale dà $1/3$.)

L'idea: si lanciano a caso molti punti nel quadrato $[0,1] \times [0,1]$, che ha area 1, e si conta quale frazione cade **sotto** la curva. Quella frazione approssima il rapporto fra l'area cercata e l'area del quadrato.

```python
import random

PUNTI = 200_000
sotto = 0
for i in range(PUNTI):
    x = random.random()
    y = random.random()
    if y <= x ** 2:
        sotto = sotto + 1

area = sotto / PUNTI          # l'area del quadrato è 1
print(f"Area stimata: {area:.4f} (esatta: {1/3:.4f})")
```

Le coordinate `x` e `y` devono essere generate **indipendentemente**, con due chiamate: se fossero uguali, tutti i punti cadrebbero sulla diagonale.

Lo stesso schema, con un cerchio inscritto in un quadrato, dà una stima di $\pi$ (esercizio 4).

### 4.2 Un cammino casuale

Una pedina parte dalla casella 0 di una fila e a ogni passo si sposta a caso di una casella a destra o a sinistra. In media, quanti passi servono perché arrivi a distanza 10 dal punto di partenza?

Un esperimento è un ciclo `while`; la stima della media richiede di ripeterlo molte volte con un `for`.

```python
import random

DISTANZA = 10
PROVE = 2000

passi_totali = 0
for prova in range(PROVE):
    posizione = 0
    passi = 0
    while abs(posizione) < DISTANZA:
        posizione = posizione + random.choice([-1, 1])
        passi = passi + 1
    passi_totali = passi_totali + passi

print(f"Passi medi: {passi_totali / PROVE:.1f}")
```

Il risultato si aggira attorno a 100. Si può dimostrare che il valore esatto è $\text{DISTANZA}^2$: una pedina che si muove a caso, per allontanarsi di $d$ caselle, fa in media $d^2$ passi. Cambiando `DISTANZA` in 20 la simulazione dà circa 400.

---

## Esercizi

1. Scrivere le istruzioni che generano: (a) un numero intero a caso fra −5 e 5 compresi; (b) un float a caso fra 10 e 20; (c) una lettera minuscola a caso; (d) un numero pari a caso fra 0 e 100.

    ??? question "Soluzione"
        (a) `random.randint(-5, 5)`; (b) `random.uniform(10, 20)`; (c) `random.choice("abcdefghijklmnopqrstuvwxyz")`, oppure `chr(random.randint(ord("a"), ord("z")))`; (d) `2 * random.randint(0, 50)`, oppure `random.randrange(0, 101, 2)`.

2. Simulare 10 000 lanci di una moneta e stampare la percentuale di teste e la serie di teste consecutive più lunga.

    ??? question "Soluzione"
        ```python
        import random

        LANCI = 10_000
        teste = 0
        serie = 0
        serie_max = 0
        for i in range(LANCI):
            if random.random() < 0.5:
                teste = teste + 1
                serie = serie + 1
                if serie > serie_max:
                    serie_max = serie
            else:
                serie = 0
        print(f"Teste: {teste / LANCI:.1%}, serie più lunga: {serie_max}")
        ```
        La percentuale è vicina al 50 %; la serie più lunga è tipicamente fra 11 e 15, molto più di quanto ci si aspetti a intuito.

3. Un gioco: si lanciano tre dadi e si vince se escono almeno due numeri uguali. Stimare con una simulazione la probabilità di vincere e confrontarla con il valore esatto $1 - \frac{6 \cdot 5 \cdot 4}{6^3} = \frac{4}{9}$.

    ??? question "Soluzione"
        ```python
        import random

        PROVE = 100_000
        vinte = 0
        for i in range(PROVE):
            a = random.randint(1, 6)
            b = random.randint(1, 6)
            c = random.randint(1, 6)
            if a == b or b == c or a == c:
                vinte = vinte + 1
        print(f"{vinte / PROVE:.4f} contro {4 / 9:.4f}")
        ```
        Il risultato è circa 0,444.

4. Stimare $\pi$ con il metodo Monte Carlo: si generano punti uniformi nel quadrato $[-1, 1] \times [-1, 1]$ e si conta la frazione che cade nel cerchio di raggio 1 centrato nell'origine.

    ??? question "Soluzione"
        Il cerchio ha area $\pi$, il quadrato 4: la frazione dei punti interni approssima $\pi/4$.
        ```python
        import random

        PUNTI = 1_000_000
        dentro = 0
        for i in range(PUNTI):
            x = random.uniform(-1, 1)
            y = random.uniform(-1, 1)
            if x * x + y * y <= 1:
                dentro = dentro + 1
        print(4 * dentro / PUNTI)
        ```
        Con un milione di punti l'errore è dell'ordine di $10^{-3}$: il metodo converge lentamente.

5. Perché questo programma stampa sempre lo stesso numero a ogni esecuzione? È un errore?

    ```python
    import random
    random.seed(7)
    print(random.randint(1, 100))
    ```

    ??? question "Soluzione"
        Il seme è fissato, quindi la sequenza pseudocasuale è sempre la stessa. Non è un errore se lo scopo è avere risultati riproducibili (per esempio per collaudare un programma); lo è in un gioco, dove la riga `random.seed(7)` va tolta.

---

!!! note "Vedi anche"
    [Funzioni](18-funzioni.md) — dare un nome a un blocco di istruzioni, per esempio «lancia un dado», e riusarlo.
