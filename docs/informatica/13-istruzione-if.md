# L'istruzione if

Finora i programmi eseguivano sempre tutte le istruzioni, nell'ordine. L'istruzione `if` permette di fare cose diverse a seconda dei dati: è la traduzione in Python del rombo dei diagrammi di flusso. Questo capitolo presenta `if` ed `else`, gli operatori di confronto (con le insidie dei float e delle stringhe), le decisioni annidate e le scelte fra molte alternative con `elif`.

!!! note "Prerequisiti"
    [Input e output formattato](12-input-e-output-formattato.md) · [Algoritmi e diagrammi di flusso](08-algoritmi-e-diagrammi-di-flusso.md)

---

## 1. `if` ed `else`

Un negozio online spedisce gratis gli ordini da 49 € in su; sotto, la spedizione costa 5,90 €.

```python
SOGLIA_GRATIS = 49.0
COSTO_SPEDIZIONE = 5.90

totale = float(input("Totale del carrello (€): "))

if totale >= SOGLIA_GRATIS:
    spedizione = 0.0
else:
    spedizione = COSTO_SPEDIZIONE

print(f"Da pagare: {totale + spedizione:.2f} €")
```

```mermaid
flowchart TD
    A{"totale ≥ 49?"} -- vero --> B["spedizione ← 0"]
    A -- falso --> C["spedizione ← 5,90"]
    B --> D[/"Stampa totale + spedizione"/]
    C --> D
```

L'istruzione `if` valuta una **condizione**. Se è vera esegue il primo blocco, altrimenti il blocco dopo `else`. **Uno solo** dei due blocchi viene eseguito; poi il programma prosegue con l'istruzione che segue l'`if`.

Il ramo `else` è facoltativo. Senza, se la condizione è falsa non si fa nulla:

```python
sconto = 0
if totale > 100:
    sconto = 10
```

### 1.1 Istruzioni composte e blocchi

`if` è un'**istruzione composta**: occupa più righe ed è fatta di un'**intestazione** e di un **blocco** di istruzioni.

!!! tip "Da ricordare"
    - L'intestazione finisce con i **due punti** `:`.
    - Il blocco è formato da una o più istruzioni **indentate** (rientrate) rispetto all'intestazione, tutte della stessa quantità. La convenzione è 4 spazi.
    - Il blocco finisce alla prima riga con un'indentazione minore.

In Python l'indentazione **è** la sintassi: non ci sono parentesi o parole chiave che chiudono il blocco. Un errore di indentazione cambia il significato del programma o produce un `IndentationError`. Gli IDE indentano automaticamente dopo i due punti; conviene lasciarli fare e non mescolare spazi e tabulazioni.

```python
if totale >= SOGLIA_GRATIS:
    spedizione = 0.0
    print("Spedizione gratuita!")   # fa parte del blocco: eseguita solo se vero
print("Grazie dell'ordine")         # fuori dal blocco: eseguita sempre
```

I blocchi possono contenere altre istruzioni composte, e così via (§4).

### 1.2 Non duplicare il codice nei rami

Se un'istruzione compare in entrambi i rami, va spostata fuori dall'`if`:

```python
# Da evitare
if totale >= SOGLIA_GRATIS:
    spedizione = 0.0
    print(f"Da pagare: {totale + spedizione:.2f} €")
else:
    spedizione = COSTO_SPEDIZIONE
    print(f"Da pagare: {totale + spedizione:.2f} €")
```

La versione del §1 è più corta e, soprattutto, se il formato della stampa cambia va modificato in un solo punto.

### 1.3 L'espressione condizionale

Python ha anche una forma compatta, che sceglie fra due **valori**:

```python
spedizione = 0.0 if totale >= SOGLIA_GRATIS else COSTO_SPEDIZIONE
```

Si legge «0 se il totale supera la soglia, altrimenti 5,90». È comoda per scelte brevi; per qualunque cosa più complicata la forma estesa è più leggibile.

---

## 2. Operatori di confronto

| Python | matematica | significato |
| --- | --- | --- |
| `>` | $>$ | maggiore |
| `>=` | $\ge$ | maggiore o uguale |
| `<` | $<$ | minore |
| `<=` | $\le$ | minore o uguale |
| `==` | $=$ | uguale |
| `!=` | $\ne$ | diverso |

Un confronto produce un valore **booleano**: `True` (vero) o `False` (falso). Il tipo booleano è approfondito nel [capitolo 14](14-condizioni-booleane-e-validazione.md).

!!! warning "Attenzione"
    `=` è l'**assegnazione**, `==` è il **confronto**. `if x = 5:` è un errore di sintassi; `x == 5` su una riga da solo non dà errore ma non fa nulla.

Gli operatori aritmetici hanno la precedenza su quelli di confronto, quindi `if punti > max_punti - 10:` confronta `punti` con il risultato della sottrazione, senza bisogno di parentesi.

### 2.1 Confrontare float

I float sono approssimati ([capitolo 4](04-numeri-reali-in-virgola-mobile.md)), quindi due calcoli che in matematica danno lo stesso risultato possono differire nell'ultima cifra:

```python
from math import sqrt
r = sqrt(3)
print(r * r)          # 2.9999999999999996
print(r * r == 3)     # False
```

Si confronta allora la **differenza** con una piccola tolleranza, spesso chiamata `EPSILON`:

```python
EPSILON = 1e-12
if abs(r * r - 3) < EPSILON:
    print("r * r vale 3, a meno degli errori di arrotondamento")
```

oppure si usa `math.isclose`, che di default ammette una differenza **relativa** di $10^{-9}$:

```python
from math import isclose
if isclose(r * r, 3):
    ...
```

Precisamente, `isclose(a, b, rel_tol=…, abs_tol=…)` è vero se

$$
|a - b| \le \max\left(\text{rel\_tol} \cdot \max(|a|, |b|),\ \text{abs\_tol}\right).
$$

La tolleranza relativa non funziona per confronti con lo zero (`isclose(1e-10, 0)` è falso): in quel caso va indicata una tolleranza assoluta, `isclose(x, 0, abs_tol=1e-9)`.

!!! tip "Da ricordare"
    Mai usare `==` fra float calcolati. Per gli interi `==` va benissimo.

### 2.2 Confrontare stringhe

`==` e `!=` controllano se due stringhe sono identiche, carattere per carattere: basta una differenza (anche una maiuscola o uno spazio finale) e sono diverse.

`<`, `>`, `<=`, `>=` confrontano in **ordine lessicografico**: si confrontano i primi caratteri; se sono uguali, i secondi; e così via. Al primo carattere diverso vince quello con il code point minore. Se una stringa è l'inizio dell'altra, la più corta viene prima.

```python
print("casa" < "casale")    # True: la più corta viene prima
print("mela" < "pera")      # True
print("Roma" < "roma")      # True: le maiuscole vengono prima delle minuscole
print("zucca" < "Zucca")    # False
print("10" < "9")           # True: confronta i caratteri '1' e '9', non i numeri
```

L'ordine dei code point non coincide con quello del dizionario: tutte le maiuscole (A–Z) vengono prima di tutte le minuscole (a–z), le cifre prima delle lettere, lo spazio prima di tutto, le lettere accentate dopo la `z`. Per confronti «da dizionario» conviene portare entrambe le stringhe in minuscolo con `lower()`.

---

## 3. Esempio: lo sconto a soglia

**Problema.** Un negozio di ferramenta sconta del 5 % gli articoli che costano meno di 80 € e del 12 % quelli da 80 € in su. Scrivere un programma che, dato il prezzo, stampi il prezzo scontato.

Il procedimento consigliato:

1. **la condizione**: `prezzo < 80` (il caso «esattamente 80» va nel secondo ramo);
2. **il ramo vero**: tasso 5 %;
3. **il ramo falso**: tasso 12 %;
4. **ricontrollare l'operatore**: `<` e non `<=`, perché 80 € deve avere il 12 %;
5. **eliminare le duplicazioni**: i due rami calcolano solo il tasso, il prezzo finale si calcola una volta sola dopo;
6. **casi di prova**: uno per ramo e il confine. 50 € → 47,50; 120 € → 105,60; 80 € → 70,40; 79,99 € → 75,99;
7. solo ora, il codice.

```python
prezzo = float(input("Prezzo (€): "))

if prezzo < 80:
    tasso = 0.05
else:
    tasso = 0.12

prezzo_scontato = prezzo * (1 - tasso)
print(f"Prezzo scontato: {prezzo_scontato:.2f} €")
```

---

## 4. Decisioni annidate

Un blocco di un `if` può contenere un altro `if`. Si usa quando una seconda domanda ha senso solo in uno dei due casi della prima.

Un noleggio di biciclette: le bici normali si danno a chiunque; per quelle elettriche serve avere almeno 14 anni.

```python
tipo = input("Bici normale o elettrica? ")
if tipo == "elettrica":
    eta = int(input("Età: "))
    if eta >= 14:
        print("Ecco la bici elettrica.")
    else:
        print("Le bici elettriche si noleggiano dai 14 anni.")
else:
    print("Ecco la bici normale.")
```

```mermaid
flowchart TD
    A{"elettrica?"} -- vero --> B[/Leggi età/]
    B --> C{"età ≥ 14?"}
    C -- vero --> D["Consegna la bici elettrica"]
    C -- falso --> E["Spiega il limite di età"]
    A -- falso --> F["Consegna la bici normale"]
```

L'età si chiede solo se serve: la domanda interna sta nel ramo vero di quella esterna. L'indentazione rende visibile la struttura.

### 4.1 Tracciare a mano

Per controllare un programma con molte decisioni conviene **tracciarlo a mano**: una tabella con una colonna per ogni variabile importante, e si eseguono le istruzioni una per una, aggiornando la tabella, come farebbe il calcolatore. Si sceglie un input per ogni percorso possibile.

Per il noleggio, con l'input `elettrica` e `12`:

| riga eseguita | `tipo` | `eta` | output |
| --- | --- | --- | --- |
| `tipo = input(...)` | `"elettrica"` | | |
| `if tipo == "elettrica"` → vero | | | |
| `eta = int(input(...))` | | 12 | |
| `if eta >= 14` → falso | | | |
| `print(...)` del ramo `else` | | | Le bici elettriche si noleggiano dai 14 anni. |

Altri percorsi da tracciare: `elettrica` con 14 (il confine), `elettrica` con 30, `normale`. E un input imprevisto: `Elettrica` con la maiuscola finisce nel ramo «normale». È un difetto da correggere, per esempio confrontando `tipo.lower()`.

---

## 5. Molte alternative: `elif`

Quando le alternative sono più di due si usa `elif` (contrazione di *else if*). Un esempio con una scala semplificata del vento, in km/h:

```python
velocita = float(input("Velocità del vento (km/h): "))

if velocita >= 75:
    descrizione = "tempesta"
elif velocita >= 39:
    descrizione = "vento forte"
elif velocita >= 12:
    descrizione = "vento moderato"
elif velocita >= 1:
    descrizione = "brezza"
else:
    descrizione = "calma"

print(descrizione)
```

Le condizioni si controllano **dall'alto in basso**: appena una è vera si esegue il suo blocco e si **salta tutto il resto**. Se nessuna è vera si esegue l'`else` finale (che è facoltativo).

!!! tip "Da ricordare"
    In una catena di `elif`, ogni condizione viene controllata solo se tutte le precedenti sono false. Per questo l'**ordine conta**: le condizioni più restrittive vanno prima, il caso generale per ultimo.

Se si invertisse l'ordine, mettendo prima `velocita >= 1`, una tempesta da 90 km/h verrebbe classificata come «brezza», perché $90 \ge 1$ è la prima condizione vera.

!!! warning "Attenzione"
    Una sequenza di `if` separati non è una catena di `elif`:
    ```python
    if velocita >= 75:
        print("tempesta")
    if velocita >= 39:
        print("vento forte")
    if velocita >= 12:
        print("vento moderato")
    ```
    Qui ogni `if` è indipendente: con 90 km/h vengono stampate tre righe. Con `elif`, una sola.

### 5.1 L'istruzione `pass`

Un blocco non può essere vuoto. Mentre si scrive un programma può però servire lo scheletro delle decisioni prima del contenuto. L'istruzione `pass` non fa nulla e riempie il posto:

```python
if saldo > 0:
    pass        # TODO: gestire il saldo positivo
elif saldo < 0:
    pass        # TODO: gestire il debito
else:
    print("Saldo nullo")
```

Prima o poi ogni `pass` va sostituito con il codice vero.

---

## Esercizi

1. Che cosa stampa il programma con `x = 7`? E con `x = 12`? E con `x = 20`?

    ```python
    if x > 10:
        if x > 15:
            print("A")
        else:
            print("B")
    else:
        print("C")
    print("D")
    ```

    ??? question "Soluzione"
        Con 7: `C` e `D`. Con 12: `B` e `D`. Con 20: `A` e `D`. `D` è fuori da tutti i blocchi e viene stampata sempre.

2. Scrivere un programma che legga due numeri interi e stampi il maggiore, oppure «sono uguali».

    ??? question "Soluzione"
        ```python
        a = int(input("Primo numero: "))
        b = int(input("Secondo numero: "))
        if a > b:
            print(a)
        elif b > a:
            print(b)
        else:
            print("Sono uguali")
        ```

3. Un parcheggio costa 2 € per la prima ora e 1,50 € per ogni ora successiva (anche iniziata), con un massimo di 15 € al giorno. Scrivere un programma che, letti i minuti di sosta, stampi la tariffa. Quali casi di prova si sceglierebbero?

    ??? question "Soluzione"
        ```python
        import math

        minuti = int(input("Minuti di sosta: "))
        ore = math.ceil(minuti / 60)
        if ore <= 1:
            tariffa = 2.0
        else:
            tariffa = 2.0 + 1.5 * (ore - 1)
        if tariffa > 15:
            tariffa = 15.0
        print(f"Tariffa: {tariffa:.2f} €")
        ```
        Casi di prova: 30 (2 €), 60 (2 €), 61 (3,50 €), 150 (5 €), 600 (15 € con il tetto: senza sarebbe 15,50 €), 0 (la tariffa minima, ma va deciso se ha senso).

4. Trovare l'errore e correggerlo.

    ```python
    voto = int(input("Voto (0-30): "))
    if voto >= 18:
        print("sufficiente")
    elif voto >= 27:
        print("ottimo")
    else:
        print("insufficiente")
    ```

    ??? question "Soluzione"
        Un voto da 27 in su soddisfa già la prima condizione, quindi «ottimo» non viene mai stampato. Va controllata prima la condizione più restrittiva: `if voto >= 27` … `elif voto >= 18` … `else`.

5. Una bolletta dell'acqua costa 0,80 €/m³ per i primi 50 m³, 1,20 €/m³ per quelli dal 51° al 120° e 2,00 €/m³ oltre. Scrivere il programma che, letto il consumo, calcola l'importo. Tracciarlo a mano con 130 m³.

    ??? question "Soluzione"
        ```python
        consumo = float(input("Consumo (m³): "))
        if consumo <= 50:
            importo = consumo * 0.80
        elif consumo <= 120:
            importo = 50 * 0.80 + (consumo - 50) * 1.20
        else:
            importo = 50 * 0.80 + 70 * 1.20 + (consumo - 120) * 2.00
        print(f"Importo: {importo:.2f} €")
        ```
        Con 130: le prime due condizioni sono false; $40 + 84 + 20 = 144$ €.

6. Che cosa stampano? `print("Zeta" < "alfa")`, `print("100" < "25")`, `print("Ciao" == "ciao")`, `print("ciao" == "ciao ")`.

    ??? question "Soluzione"
        `True` (le maiuscole vengono prima), `True` (si confronta `'1'` con `'2'`), `False` (maiuscola diversa), `False` (spazio finale).

---

!!! note "Vedi anche"
    [Condizioni booleane e validazione](14-condizioni-booleane-e-validazione.md) — combinare più condizioni con `and`, `or` e `not`, e controllare i dati in ingresso.
