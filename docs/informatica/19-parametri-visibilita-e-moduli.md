# Parametri, visibilità e moduli

Questo capitolo completa il discorso sulle funzioni: come gli argomenti arrivano ai parametri (per posizione o per nome, con valori di default, in numero variabile), come si restituiscono più valori, in quale parte del programma è visibile una variabile, come si scompone un problema grande in funzioni sempre più semplici e come si divide un programma in più file.

!!! note "Prerequisiti"
    [Funzioni](18-funzioni.md)

---

## 1. Il passaggio dei parametri

Quando si chiama una funzione, ogni parametro diventa una variabile **nuova**, locale alla funzione, che riceve il valore dell'argomento corrispondente. L'argomento può essere un letterale, una variabile o un'espressione qualunque: viene valutato prima della chiamata.

```python
def incrementa(x):
    x = x + 1
    return x

a = 5
b = incrementa(a)
print(a, b)     # 5 6
```

Dentro la funzione `x` riceve il valore 5; `x = x + 1` cambia `x`, non `a`. Quando la funzione termina, `x` sparisce e `a` vale ancora 5.

!!! tip "Da ricordare"
    Riassegnare un parametro dentro una funzione non modifica la variabile usata come argomento. Per far arrivare un risultato a chi chiama, lo si **restituisce** con `return`.

Per chiarezza conviene **non modificare** i parametri: se serve una variabile di lavoro, se ne crea una nuova (`risultato = x + 1`). Il parametro conserva così il valore ricevuto per tutta la funzione, e il codice si legge meglio.

!!! info "Approfondimento"
    Precisamente, Python passa alla funzione un **riferimento** allo stesso oggetto dell'argomento. Per numeri e stringhe, che sono immutabili, il risultato è identico a passare una copia. Con le liste, che si possono modificare, una funzione può invece cambiare il contenuto della lista ricevuta: è il caso trattato nel [capitolo 21](21-algoritmi-sulle-liste.md).

### 1.1 Argomenti per posizione e per nome

Normalmente gli argomenti si associano ai parametri **per posizione**: il primo al primo, il secondo al secondo. Si possono anche passare **per nome**, scrivendo `parametro=valore`; in questo caso l'ordine non conta.

```python
def rettangolo(base, altezza):
    return base * altezza

rettangolo(3, 5)                  # per posizione: base=3, altezza=5
rettangolo(altezza=5, base=3)     # per nome: stesso risultato
rettangolo(3, altezza=5)          # misto
```

Nelle chiamate miste, gli argomenti per posizione vanno **prima** di quelli per nome. Gli argomenti per nome rendono la chiamata più leggibile quando i parametri sono molti o il loro significato non è ovvio.

### 1.2 Valori di default

Un parametro può avere un **valore di default**, usato quando l'argomento non viene passato:

```python
def saluta(nome, saluto="Ciao", punteggiatura="!"):
    return f"{saluto}, {nome}{punteggiatura}"

print(saluta("Ada"))                        # Ciao, Ada!
print(saluta("Ada", "Buongiorno"))          # Buongiorno, Ada!
print(saluta("Ada", punteggiatura="."))     # Ciao, Ada.
```

I parametri con default vanno dopo quelli senza. Le funzioni predefinite ne fanno grande uso: `round(x)` e `round(x, 2)` sono la stessa funzione, con il secondo parametro di default `None`; `print` ha i parametri `sep` ed `end`, di default `" "` e `"\n"`.

### 1.3 Un numero variabile di argomenti

Un parametro preceduto da `*` raccoglie tutti gli argomenti posizionali rimasti, in una tupla ([capitolo 22](22-tuple-e-comprehension.md)):

```python
def somma(*numeri):
    totale = 0
    for n in numeri:
        totale = totale + n
    return totale

print(somma())           # 0
print(somma(4))          # 4
print(somma(1, 2, 3))    # 6
```

È il meccanismo con cui `print` e `max` accettano quanti argomenti si vuole.

---

## 2. Restituire più valori

Una funzione restituisce un solo valore, ma quel valore può essere una **tupla**, cioè più valori separati da virgole. Chi chiama può spacchettarla in più variabili:

```python
def ordina_coppia(a, b):
    """Restituisce i due numeri in ordine crescente."""
    if a < b:
        return a, b
    return b, a

minore, maggiore = ordina_coppia(8, 3)
print(minore, maggiore)      # 3 8
```

Le tuple sono trattate nel [capitolo 22](22-tuple-e-comprehension.md).

---

## 3. Ambito di visibilità

L'**ambito di visibilità** (*scope*) di una variabile è la parte del programma in cui la si può usare.

- Una variabile creata **dentro una funzione** (parametri compresi) è **locale**: esiste solo durante l'esecuzione di quella funzione ed è visibile solo lì.
- Una variabile creata **fuori da tutte le funzioni** è **globale**: è visibile in tutto il file, funzioni comprese.

```python
def calcola():
    risultato = 42       # locale
    return risultato

calcola()
print(risultato)         # NameError: risultato non esiste qui
```

Due funzioni possono usare lo stesso nome per variabili locali diverse, senza interferire: ciascuna ha la sua.

```python
def area_quadrato(lato):
    risultato = lato ** 2
    return risultato

def perimetro_quadrato(lato):
    risultato = 4 * lato        # un'altra variabile, con lo stesso nome
    return risultato
```

### 3.1 Variabili globali

Una funzione può **leggere** una variabile globale. Ma se le **assegna** un valore, Python crea una variabile locale con lo stesso nome, che copre quella globale:

```python
saldo = 100

def preleva(importo):
    saldo = saldo - importo     # UnboundLocalError
```

Python vede l'assegnazione e decide che `saldo` è locale; poi, calcolando `saldo - importo`, scopre che la variabile locale non ha ancora un valore. Per modificare davvero la globale bisogna dichiararlo:

```python
def preleva(importo):
    global saldo
    saldo = saldo - importo
```

!!! warning "Attenzione"
    Le variabili globali modificate dalle funzioni rendono i programmi difficili da capire e da collaudare: per sapere che cosa fa una funzione bisogna conoscere lo stato di tutto il programma. Vanno usate solo per costanti (come `PI` o `ALIQUOTA_IVA`). Per tutto il resto, i dati entrano con i **parametri** ed escono con il **`return`**:
    ```python
    def preleva(saldo, importo):
        return saldo - importo

    saldo = preleva(saldo, 30)
    ```

---

## 4. Raffinamenti successivi

Un problema grande non si risolve tutto in una volta. Lo si scompone in **sotto-problemi** più semplici, e ciascuno, se è ancora troppo complicato, in sotto-problemi ancora più semplici, finché ogni pezzo è abbastanza piccolo da scriverlo direttamente. Questo modo di procedere si chiama **raffinamenti successivi** (*stepwise refinement*), e ogni sotto-problema diventa di solito una funzione.

### 4.1 Esempio: numeri romani

**Problema.** Scrivere una funzione che converta un intero da 1 a 3999 in numero romano (1994 → MCMXCIV).

**Primo livello.** Un numero romano si scrive cifra decimale per cifra decimale: migliaia, centinaia, decine, unità, una dopo l'altra. 1994 = 1000 + 900 + 90 + 4 = M + CM + XC + IV.

```text
in_romano(n):
    separa n in migliaia, centinaia, decine, unità
    restituisci romano(migliaia) + romano(centinaia) + romano(decine) + romano(unità)
```

**Secondo livello: una cifra.** Si osserva che centinaia, decine e unità seguono **la stessa regola**, cambiano solo i simboli:

| cifra | unità (I, V, X) | decine (X, L, C) | centinaia (C, D, M) |
| --- | --- | --- | --- |
| 1, 2, 3 | I, II, III | X, XX, XXX | C, CC, CCC |
| 4 | IV | XL | CD |
| 5 | V | L | D |
| 6, 7, 8 | VI, VII, VIII | LX, LXX, LXXX | DC, DCC, DCCC |
| 9 | IX | XC | CM |

La regola si scrive una volta sola, con i tre simboli come parametri: `uno`, `cinque`, `dieci`.

```text
cifra_romana(cifra, uno, cinque, dieci):
    se cifra = 9: restituisci uno + dieci
    se cifra ≥ 5: restituisci cinque + uno ripetuto (cifra − 5) volte
    se cifra = 4: restituisci uno + cinque
    altrimenti:   restituisci uno ripetuto cifra volte
```

Le migliaia (da 0 a 3) sono solo `M` ripetuta.

**Codice.**

```python
def cifra_romana(cifra, uno, cinque, dieci):
    """Converte una cifra da 0 a 9 usando i simboli dati per 1, 5 e 10."""
    if cifra == 9:
        return uno + dieci
    elif cifra >= 5:
        return cinque + uno * (cifra - 5)
    elif cifra == 4:
        return uno + cinque
    else:
        return uno * cifra


def in_romano(n):
    """Converte un intero da 1 a 3999 in numero romano."""
    migliaia = n // 1000
    centinaia = (n // 100) % 10
    decine = (n // 10) % 10
    unita = n % 10
    return ("M" * migliaia
            + cifra_romana(centinaia, "C", "D", "M")
            + cifra_romana(decine, "X", "L", "C")
            + cifra_romana(unita, "I", "V", "X"))


print(in_romano(1994))    # MCMXCIV
print(in_romano(2024))    # MMXXIV
print(in_romano(3999))    # MMMCMXCIX
```

Casi di prova: ogni tipo di cifra (1, 4, 5, 6, 9) in ogni posizione, lo zero in mezzo (`in_romano(2024)`, dove le centinaia sono 0 e `cifra_romana` restituisce la stringa vuota), gli estremi 1 e 3999.

### 4.2 Consigli

- **Funzioni brevi.** Una funzione che non sta in una schermata va quasi sempre spezzata.
- **Tracciare le chiamate.** Per seguire un programma fatto di funzioni, si traccia a mano ogni chiamata con la sua tabella di variabili, come per i cicli.
- **Usare gli stub.** In un programma grande si possono scrivere prima le funzioni di alto livello, sostituendo quelle non ancora pronte con uno **stub**: una funzione finta che restituisce un valore fisso o stampa un messaggio. Così si può già provare la struttura generale.

    ```python
    def cifra_romana(cifra, uno, cinque, dieci):
        return "?"          # stub: da completare
    ```

---

## 5. Moduli

Un programma piccolo sta bene in un solo file. Quando cresce, o quando ci lavorano più persone, conviene dividerlo in più file sorgente, detti **moduli**:

- funzioni affini stanno insieme, e si collaudano e correggono più facilmente;
- più persone possono lavorare in parallelo, ciascuna sui propri file;
- le funzioni di un modulo si possono riusare in altri programmi.

Un modulo è semplicemente un file `.py`. Di solito un programma ha un **modulo principale**, che contiene `main` ed è quello che si esegue, e uno o più **moduli di supporto**, con funzioni, costanti e altre definizioni.

### 5.1 Esempio

Il file `romani.py` contiene le funzioni `cifra_romana` e `in_romano` del §4. Il programma principale, `converti.py`, nella stessa cartella:

```python
# converti.py
from romani import in_romano

def main():
    n = int(input("Numero da 1 a 3999: "))
    print(in_romano(n))

main()
```

Si importa da un proprio modulo esattamente come dalla libreria standard: `import romani` (e poi `romani.in_romano(n)`) oppure `from romani import in_romano`. Il nome del modulo è il nome del file senza `.py`.

### 5.2 `if __name__ == "__main__":`

Quando si importa un modulo, Python **esegue** tutto il file. Se `romani.py` contiene, in fondo, delle istruzioni di prova come `print(in_romano(1994))`, queste verrebbero eseguite anche quando `converti.py` importa il modulo.

La soluzione è racchiuderle in questo `if`:

```python
# in fondo a romani.py
if __name__ == "__main__":
    print(in_romano(1994))
    print(in_romano(3999))
```

La variabile speciale `__name__` vale `"__main__"` quando il file viene **eseguito direttamente**, e vale il nome del modulo (`"romani"`) quando il file viene **importato**. Così le prove girano solo eseguendo `romani.py`, e l'import è silenzioso. Per la stessa ragione, nel modulo principale si scrive spesso `if __name__ == "__main__": main()`.

---

## Esercizi

1. Che cosa stampa il programma?

    ```python
    def f(a, b=2, c=3):
        return a + 10 * b + 100 * c

    print(f(1))
    print(f(1, 5))
    print(f(1, c=0))
    print(f(c=1, a=4))
    ```

    ??? question "Soluzione"
        `321` (a=1, b=2, c=3), `351`, `21` (b resta 2), `124` (a=4, b=2, c=1).

2. Che cosa stampa? Spiegare.

    ```python
    x = 10

    def g(x):
        x = x * 2
        return x

    y = g(x)
    print(x, y)
    ```

    ??? question "Soluzione"
        `10 20`. Il parametro `x` di `g` è una variabile locale diversa dalla `x` globale: raddoppiarla non cambia la globale.

3. Scrivere una funzione `statistiche(*valori)` che restituisca minimo, massimo e media di un numero qualsiasi di valori (almeno uno), e mostrare come si usa.

    ??? question "Soluzione"
        ```python
        def statistiche(*valori):
            minimo = valori[0]
            massimo = valori[0]
            totale = 0
            for v in valori:
                if v < minimo:
                    minimo = v
                if v > massimo:
                    massimo = v
                totale = totale + v
            return minimo, massimo, totale / len(valori)

        lo, hi, media = statistiche(4, 9, 2, 7)
        print(lo, hi, media)      # 2 9 5.5
        ```

4. Riscrivere senza la variabile globale:

    ```python
    contatore = 0

    def registra_accesso():
        global contatore
        contatore = contatore + 1
    ```

    ??? question "Soluzione"
        ```python
        def registra_accesso(contatore):
            return contatore + 1

        contatore = 0
        contatore = registra_accesso(contatore)
        ```

5. Con il metodo dei raffinamenti successivi, scrivere un programma che stampi il calendario di un mese, dati il numero di giorni e il giorno della settimana del primo (0 = lunedì). Indicare le funzioni scelte prima di scrivere il codice.

    ??? question "Soluzione"
        Scomposizione: `stampa_intestazione()` stampa i nomi dei giorni; `stampa_mese(giorni, primo)` stampa gli spazi iniziali e poi i numeri, andando a capo dopo la domenica.
        ```python
        def stampa_intestazione():
            print(" Lu Ma Me Gi Ve Sa Do")

        def stampa_mese(giorni, primo):
            print("   " * primo, end="")
            colonna = primo
            for g in range(1, giorni + 1):
                print(f"{g:3d}", end="")
                colonna = colonna + 1
                if colonna == 7:
                    print()
                    colonna = 0
            if colonna != 0:
                print()

        stampa_intestazione()
        stampa_mese(30, 2)
        ```

6. Un file `geometria.py` contiene la funzione `area_cerchio(r)` e, in fondo, la riga `print(area_cerchio(1))`. Che cosa succede quando un altro programma fa `import geometria`? Come si corregge?

    ??? question "Soluzione"
        All'import viene eseguito tutto il file, quindi viene stampato 3.14159… anche se il programma non l'ha chiesto. Si racchiude la prova in `if __name__ == "__main__":`.

---

!!! note "Vedi anche"
    [Liste](20-liste.md) — il primo contenitore vero e proprio: una sequenza di valori qualsiasi, modificabile.
