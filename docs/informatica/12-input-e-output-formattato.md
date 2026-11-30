# Input e output formattato

Un programma diventa davvero utile quando chiede i dati a chi lo usa invece di averli scritti dentro, e quando presenta i risultati in modo ordinato: numeri con il giusto numero di decimali, colonne allineate. Questo capitolo spiega come leggere dalla tastiera con `input` e come costruire stringhe formattate con le **f-string**.

!!! note "Prerequisiti"
    [Variabili e aritmetica](10-variabili-e-aritmetica.md) · [Stringhe](11-stringhe.md)

---

## 1. Leggere dalla tastiera

Quando un programma gira nel terminale (o nella finestra di output dell'IDE), l'utente legge ciò che il programma stampa e scrive le risposte nella stessa finestra.

La funzione `input`:

1. stampa il messaggio che riceve come argomento (il **prompt**), senza andare a capo;
2. aspetta che l'utente scriva qualcosa e prema Invio;
3. restituisce ciò che l'utente ha scritto, **come stringa** (senza l'Invio finale).

```python
nome = input("Come ti chiami? ")
print("Piacere,", nome)
```

```text
Come ti chiami? Lina
Piacere, Lina
```

Lo spazio alla fine del prompt serve a separare la domanda dalla risposta.

### 1.1 Leggere numeri

`input` restituisce **sempre** una stringa, anche se l'utente scrive delle cifre. Per fare dei conti bisogna convertirla:

```python
testo = input("Quanti anni hai? ")     # per esempio "19": una stringa
eta = int(testo)                       # 19: un intero
print("Fra dieci anni ne avrai", eta + 10)
```

Di solito lettura e conversione si fanno in un'unica riga:

```python
eta = int(input("Quanti anni hai? "))
altezza = float(input("Altezza in metri: "))
```

!!! warning "Attenzione"
    Dimenticare la conversione produce errori sorprendenti. Se `eta` è la stringa `"19"`, allora `eta + 10` è un `TypeError`, e `eta * 2` non dà errore ma vale `"1919"`.

Se l'utente scrive qualcosa che non è un numero, `int` e `float` si fermano con un `ValueError`. Come gestire questo caso senza far crollare il programma è spiegato nel [capitolo 25](25-eccezioni.md).

---

## 2. Perché formattare l'output

`print` mostra i float con tutte le cifre che ha:

```python
prezzo_litro = 1.899
litri = 41.3
print("Spesa:", prezzo_litro * litri, "€")
```

```text
Spesa: 78.42869999999999 €
```

Si vorrebbe `78.43`. Per un singolo numero basterebbe `round`, ma per impaginare tabelle, allineare colonne, aggiungere zeri o separatori delle migliaia serve un controllo più fine.

Python offre più strumenti: la concatenazione con `+` e `str`, le **f-string**, l'operatore `%` e il metodo `format`. Le f-string sono le più comode e leggibili, e sono quelle usate in tutti questi appunti.

---

## 3. Le f-string

Una **f-string** è una stringa preceduta dalla lettera `f`. Dentro può contenere, fra parentesi graffe, delle **espressioni**: quando l'istruzione viene eseguita, ogni espressione è calcolata e il suo valore, convertito in testo, prende il posto delle graffe.

```python
nome = "Lina"
voti = 3
media = 27.6667
print(f"{nome} ha sostenuto {voti} esami")
print(f"Media: {media}, doppio: {media * 2}")
```

```text
Lina ha sostenuto 3 esami
Media: 27.6667, doppio: 55.3334
```

Fra le graffe si può mettere qualunque espressione: una variabile, un calcolo, una chiamata di funzione.

!!! info "Approfondimento"
    Con il segno `=` dopo l'espressione, la f-string stampa anche l'espressione stessa: `f"{voti=}"` produce `voti=3`. È comodissimo per controllare i valori delle variabili mentre si cerca un errore.

### 3.1 Gli specificatori di formato

Dopo l'espressione, separato da `:`, si può indicare **come** stamparla:

```text
{ espressione : specificatore }
```

Il caso più frequente è un float con un numero fisso di decimali:

```python
print(f"Spesa: {prezzo_litro * litri:.2f} €")    # Spesa: 78.43 €
```

`.2f` significa: formato a virgola fissa (`f`), con 2 cifre dopo il punto. Il valore viene **arrotondato** solo nella stampa; la variabile resta intatta.

### 3.2 Ampiezza e allineamento

Un numero prima del punto indica l'**ampiezza** minima del campo, cioè quanti caratteri occupa in tutto (segno, cifre, punto compresi). Lo spazio in più viene riempito con spazi.

```python
from math import pi
print(f"[{pi:10.3f}]")    # [     3.142]  10 caratteri, 3 decimali
print(f"[{7:8.2f}]")      # [    7.00]
print(f"[{pi:.2f}]")      # [3.14]        senza ampiezza: lo stretto necessario
```

I numeri sono allineati a destra, i testi a sinistra. Per cambiare si usano `<` (sinistra), `>` (destra), `^` (centro), eventualmente preceduti da un carattere di riempimento:

```python
print(f"[{42:<6d}]")        # [42    ]
print(f"[{42:^6d}]")        # [  42  ]
print(f"[{42:06d}]")        # [000042]  zeri a sinistra
print(f"[{'rosa':>8}]")     # [    rosa]
print(f"[{'rosa':*^10}]")   # [***rosa***]
```

### 3.3 Tipi di conversione

| tipo | per | significato | esempio | risultato |
| --- | --- | --- | --- | --- |
| `d` | interi | decimale | `f"{42:d}"` | `42` |
| `b`, `o`, `x`, `X` | interi | binario, ottale, esadecimale | `f"{255:x}"` | `ff` |
| `c` | interi | il carattere con quel code point | `f"{65:c}"` | `A` |
| `f` | float | virgola fissa (6 decimali se non indicati) | `f"{2/3:f}"` | `0.666667` |
| `e`, `E` | float | notazione esponenziale | `f"{12345.678:.3e}"` | `1.235e+04` |
| `g` | float | sceglie fra `f` ed `e` in base alla grandezza | `f"{0.000012345:g}"` | `1.2345e-05` |
| `%` | float | percentuale: moltiplica per 100 e aggiunge `%` | `f"{0.256:.1%}"` | `25.6%` |
| `s` | stringhe | testo (il default) | `f"{'ok':s}"` | `ok` |

Altre opzioni utili:

- il **segno**: `+` lo mostra sempre (`f"{5:+d}"` → `+5`);
- il **separatore delle migliaia**: `,` oppure `_` (`f"{1234567.891:,.2f}"` → `1,234,567.89`).

!!! tip "Da ricordare"
    Lo schema completo, nell'ordine: `{valore:[riempimento][allineamento][segno][0][ampiezza][,][.precisione][tipo]}`. Tutte le parti sono facoltative. La forma più usata in assoluto è `{x:ampiezza.precisionef}`, per esempio `{x:8.2f}`.

### 3.4 `round` o formato?

Servono a cose diverse.

- `round(x, 2)` produce un **nuovo numero**, arrotondato: va usato quando il valore arrotondato serve in un calcolo successivo. In stampa, però, gli zeri finali spariscono: `round(7, 3)` stampa `7`, `round(2.50, 2)` stampa `2.5`.
- `f"{x:.2f}"` produce una **stringa**, con esattamente 2 decimali e l'ampiezza voluta: va usato per presentare un risultato.

---

## 4. Esempio: costo di un viaggio

```python
# Calcola il costo del carburante per un viaggio.

distanza = float(input("Distanza da percorrere (km): "))
consumo = float(input("Consumo dell'auto (km con un litro): "))
prezzo = float(input("Prezzo del carburante (€/l): "))

litri = distanza / consumo
costo = litri * prezzo
costo_km = costo / distanza

print(f"Carburante necessario: {litri:8.2f} l")
print(f"Costo del viaggio:     {costo:8.2f} €")
print(f"Costo al chilometro:   {costo_km:8.3f} €")
```

```text
Distanza da percorrere (km): 412
Consumo dell'auto (km con un litro): 16.5
Prezzo del carburante (€/l): 1.849
Carburante necessario:    24.97 l
Costo del viaggio:        46.17 €
Costo al chilometro:      0.112 €
```

L'ampiezza fissa (8 caratteri) allinea i numeri in colonna.

### 4.1 Una piccola tabella

```python
print(f"{'Articolo':<12}{'Qtà':>5}{'Prezzo':>10}")
print("-" * 27)
print(f"{'Quaderno':<12}{3:>5}{2.5:>10.2f}")
print(f"{'Penna':<12}{10:>5}{0.8:>10.2f}")
print(f"{'Zaino':<12}{1:>5}{34.9:>10.2f}")
```

```text
Articolo      Qtà    Prezzo
---------------------------
Quaderno        3      2.50
Penna          10      0.80
Zaino           1     34.90
```

Le intestazioni usano le stesse ampiezze dei dati, così le colonne restano allineate.

---

## 5. Altri metodi di formattazione

Nel codice scritto da altri si incontrano altri due stili, più vecchi delle f-string. Producono gli stessi risultati.

**L'operatore `%`.** La stringa contiene dei segnaposto che iniziano con `%`; dopo la stringa, l'operatore `%` e i valori fra parentesi, nell'ordine.

```python
print("Totale: %8.2f €" % 3.14159)            # Totale:     3.14 €
print("%-10s|%5d" % ("mele", 12))             # mele      |   12
```

I segnaposto principali sono `%d` (intero), `%f` (float, anche `%.2f`, `%8.2f`), `%s` (stringa), `%x` (esadecimale); il flag `-` allinea a sinistra. È lo stesso stile della funzione `printf` del linguaggio C, ed è utile conoscerlo per chi lo userà.

**Il metodo `format`.** I segnaposto sono graffe vuote (o con un nome), e i valori si passano al metodo:

```python
print("{} e {}".format("pane", "burro"))      # pane e burro
print("{:.2f}".format(2 / 3))                 # 0.67
```

Gli specificatori dopo i due punti sono gli stessi delle f-string.

---

## Esercizi

1. Che cosa stampano queste istruzioni? (Indicare gli spazi con `·`.)

    ```python
    x = 3.14159
    print(f"{x:.1f}|{x:7.3f}|{x:<7.2f}|{x:e}")
    print(f"{12:4d}|{12:04d}|{12:b}|{12:x}")
    ```

    ??? question "Soluzione"
        ```text
        3.1|··3.142|3.14···|3.141590e+00
        ··12|0012|1100|c
        ```

2. Scrivere un programma che chieda il prezzo di un prodotto e la percentuale di sconto, e stampi il prezzo scontato con due decimali e il risparmio in euro.

    ??? question "Soluzione"
        ```python
        prezzo = float(input("Prezzo (€): "))
        sconto = float(input("Sconto (%): "))
        risparmio = prezzo * sconto / 100
        finale = prezzo - risparmio
        print(f"Prezzo scontato: {finale:.2f} €")
        print(f"Risparmio: {risparmio:.2f} €")
        ```

3. Che cosa succede se in questo programma l'utente scrive `5`? Correggerlo.

    ```python
    n = input("Numero: ")
    print("Il doppio è", n * 2)
    print("Il successivo è", n + 1)
    ```

    ??? question "Soluzione"
        `n` è la stringa `"5"`: la prima stampa mostra `55` (ripetizione di stringhe), la seconda si ferma con un `TypeError`. Si corregge convertendo: `n = int(input("Numero: "))`.

4. Scrivere un programma che legga una temperatura in gradi Celsius e la stampi in Celsius, Fahrenheit ($F = \frac95 C + 32$) e kelvin ($K = C + 273{,}15$), su tre righe allineate, con un decimale.

    ??? question "Soluzione"
        ```python
        c = float(input("Temperatura (°C): "))
        f = 9 / 5 * c + 32
        k = c + 273.15
        print(f"Celsius:    {c:8.1f}")
        print(f"Fahrenheit: {f:8.1f}")
        print(f"Kelvin:     {k:8.1f}")
        ```
        Con 21,5 °C: 21.5, 70.7, 294.6.

5. Scrivere un programma che legga un numero intero fra 0 e 255 e lo stampi in decimale, binario su 8 cifre, esadecimale maiuscolo su 2 cifre e come carattere.

    ??? question "Soluzione"
        ```python
        n = int(input("Numero (0-255): "))
        print(f"{n:d} {n:08b} {n:02X} {n:c}")
        ```
        Con 77: `77 01001101 4D M`.

---

!!! note "Vedi anche"
    [L'istruzione if](13-istruzione-if.md) — far fare al programma cose diverse a seconda dei dati letti.
